"""Narration backends: Kokoro-82M (speech) and Whisper (checks), on Apple MLX or on PyTorch/CUDA;
VoxCPM2 for hosts that clone a Kokoro voice (MLX, or an NVIDIA GPU with `pip install voxcpm`; see tts.py).

On an Apple Silicon Mac with mlx-audio / mlx-whisper installed, this is exactly the original path
(mlx-community/Kokoro-82M-bf16, mlx-community/whisper-large-v3-turbo). Elsewhere (Linux, e.g. an NVIDIA GPU
node) it uses the reference PyTorch Kokoro (`pip install kokoro`, hexgrad/Kokoro-82M) and faster-whisper's
large-v3-turbo. Same voices, same 24 kHz output, same transcript format; audio is close to, not bit-identical
with, the Mac build. Force one with AIGLAINER_BACKEND=mlx|torch.
"""
import functools, os
import numpy as np

SAMPLE_RATE = 24000
MLX_KOKORO = 'mlx-community/Kokoro-82M-bf16'
MLX_WHISPER = 'mlx-community/whisper-large-v3-turbo'
TORCH_KOKORO = 'hexgrad/Kokoro-82M'
TORCH_WHISPER = os.environ.get('AIGLAINER_WHISPER', 'large-v3-turbo')

@functools.lru_cache(maxsize=1)
def name():
    forced = os.environ.get('AIGLAINER_BACKEND')
    if forced:
        return forced
    try:
        import mlx_audio, mlx_whisper  # noqa: F401
        return 'mlx'
    except ImportError:
        return 'torch'

def _device():
    import torch
    return 'cuda' if torch.cuda.is_available() else 'cpu'

# ---------------------------------------------------------------- speech
@functools.lru_cache(maxsize=1)
def _mlx_tts():
    from mlx_audio.tts.utils import load_model
    return load_model(MLX_KOKORO)

@functools.lru_cache(maxsize=4)
def _torch_tts(lang):
    from kokoro import KPipeline
    return KPipeline(lang_code=lang, repo_id=TORCH_KOKORO, device=_device())

def synth(text, voice, speed=1.0, lang='a'):
    """Speak text with a Kokoro voice; returns (float32 mono array, sample rate)."""
    if name() == 'mlx':
        m = _mlx_tts()
        a = np.concatenate([np.array(r.audio) for r in m.generate(text=text, voice=voice, speed=speed, lang_code=lang)])
        return a.astype(np.float32), m.sample_rate
    pipe = _torch_tts(lang)
    parts = [r.audio.detach().cpu().numpy() for r in pipe(text, voice=voice, speed=speed) if r.audio is not None]
    return np.concatenate(parts).astype(np.float32), SAMPLE_RATE

# ---------------------------------------------------------------- VoxCPM2 (opt-in hosts like 'bella-vox')
VOXCPM = 'mlx-community/VoxCPM2-bf16'
TORCH_VOXCPM = 'openbmb/VoxCPM2'
VOX_STEPS, VOX_CFG = 10, 2.0

def vox_model():
    """The VoxCPM2 weights in use; part of each clip's cache key, so a Mac's clips and a GPU node's never mix."""
    return VOXCPM if name() == 'mlx' else TORCH_VOXCPM

@functools.lru_cache(maxsize=1)
def _vox():
    if name() == 'mlx':
        from mlx_audio.tts.utils import load_model
        return load_model(VOXCPM)
    if _device() != 'cuda':
        raise SystemExit('VoxCPM2 hosts need Apple Silicon (MLX) or an NVIDIA GPU')
    from voxcpm import VoxCPM
    return VoxCPM.from_pretrained(TORCH_VOXCPM, load_denoiser=False, optimize=False, device='cuda')

def synth_vox(text, ref_wav, ref_text, seed):
    """Speak text with VoxCPM2, cloning the voice (and delivery) of a reference clip whose words are ref_text. Same text, reference
    and seed give the same audio. Returns (float32 mono at 24 kHz, like Kokoro, so everything downstream is unchanged)."""
    from scipy.signal import resample_poly
    from math import gcd
    m = _vox()
    cap = int(len(text.split()) * 5) + 50
    if name() == 'mlx':
        import mlx.core as mx
        mx.random.seed(seed)
        res = list(m.generate(text=text, inference_timesteps=VOX_STEPS, cfg_value=VOX_CFG, max_tokens=cap,
                              ref_audio=ref_wav, prompt_audio=ref_wav, prompt_text=ref_text + ' '))
        a = np.concatenate([np.array(r.audio, dtype=np.float32).reshape(-1) for r in res])
        sr = res[0].sample_rate
    else:
        import torch
        torch.manual_seed(seed); torch.cuda.manual_seed_all(seed)
        a = m.generate(text=text, inference_timesteps=VOX_STEPS, cfg_value=VOX_CFG, max_len=cap, retry_badcase=False,
                       reference_wav_path=ref_wav, prompt_wav_path=ref_wav, prompt_text=ref_text + ' ')
        a, sr = np.asarray(a, np.float32).reshape(-1), m.tts_model.sample_rate
    if sr != SAMPLE_RATE:
        g = gcd(SAMPLE_RATE, sr)
        a = resample_poly(a, SAMPLE_RATE // g, sr // g).astype(np.float32)
    return a, SAMPLE_RATE

# ---------------------------------------------------------------- listening
@functools.lru_cache(maxsize=1)
def _fw():
    from faster_whisper import WhisperModel
    dev = _device()
    return WhisperModel(TORCH_WHISPER, device=dev, compute_type='float16' if dev == 'cuda' else 'int8')

def transcribe(audio, word_timestamps=False, condition_on_previous_text=True):
    """Whisper a file path or a 16 kHz float32 array. Returns mlx_whisper's shape:
    {'text': str, 'segments': [{'start', 'end', 'text', 'words': [{'word', 'start', 'end'}]}]}."""
    if name() == 'mlx':
        import mlx_whisper
        return mlx_whisper.transcribe(audio, path_or_hf_repo=MLX_WHISPER, language='en',
                                      word_timestamps=word_timestamps, condition_on_previous_text=condition_on_previous_text)
    if isinstance(audio, str):      # load + resample ourselves (faster-whisper's PyAV loader is version-fragile)
        import soundfile as sf
        from math import gcd
        from scipy.signal import resample_poly
        a, sr = sf.read(audio, dtype='float32', always_2d=True)
        a = a.mean(1)
        if sr != 16000:
            g = gcd(16000, sr)
            a = resample_poly(a, 16000 // g, sr // g).astype(np.float32)
        audio = a
    segs, _ = _fw().transcribe(audio, language='en', beam_size=5, word_timestamps=word_timestamps,
                               condition_on_previous_text=condition_on_previous_text, vad_filter=False)
    out = []
    for s in segs:
        d = dict(start=s.start, end=s.end, text=s.text)
        if word_timestamps:
            d['words'] = [dict(word=w.word, start=w.start, end=w.end) for w in (s.words or [])]
        out.append(d)
    return dict(text=''.join(s['text'] for s in out), segments=out)
