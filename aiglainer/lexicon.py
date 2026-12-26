"""How the hosts say words Kokoro gets wrong, shared by every project, video or podcast.

SAY maps a written word or phrase to what is synthesized: a respelling, or inline phonemes in Kokoro's notation,
[word](/phonemes/) (misaki's alphabet: A = the "ay" in "plague", I = "eye", O = "oh", ː lengthens a vowel).
A project's own SAY (in narration.py / episode.py) is applied first and can override these.

HEARD maps what Whisper writes when it hears a word said our way back to the script's spelling, so the per-line
check compares like with like (Whisper has never seen "aigs" and writes "eggs" or "Ag's").
"""

SAY = {
    # the aigs pod: "aygs", the vowel of "plague" (rhymes with "plagues"); never spelled out letter by letter
    'aigs': '[aigs](/ˈAɡz/)',
    # NOAA (the US National Oceanic and Atmospheric Administration): said as one word, "Noah", never spelled out
    'NOAA': '[NOAA](/nˈOə/)',
}

# The same words for VoxCPM2 hosts (tts.py), which read ARPAbet in braces instead of Kokoro's phonemes. "aigs" is the shakiest:
# in a Dec 6, 2026 test '{EY1 G Z}' came out right 2 times in 3 (spelled "aygs" it often becomes "eggs"), so listen for it.
VOX_SAY = {
    'aigs': '{EY1 G Z}',
    'NOAA': '{N OW1 AH0}',
}

HEARD = {
    r"\b(?:a\.?i\.?g\.?s\.?|aigs|aegs|eggs|egg's|ags|ag's|agg?s)\s*-?\s*(pod(?:cast)?)\b": r'aigs \1',
    r"\b(?:Noah|Noa|NOAA)('s)?\b": r'NOAA\1',
    r"\bquen\b": 'Qwen',     # the AI model, said /kwˈɛn/ (each project sets that in its own SAY)
    r"\barch(?:es|'s|es')\s*weather\b": 'ArchesWeather',     # the AI weather model: one word in scripts, two when heard
    r"\bA\.I\.(?:'?s\b)": 'AIs',
    r"\bA\.I\.(?=\W|$)": 'AI',
}
