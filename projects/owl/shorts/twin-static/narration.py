"""Short: twin-static. Upload title: "It Learned to Read From Static". Long video: twin. Facts: Nature Ext. Data Fig. 2 and Methods."""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.35, question=0.3, gap=0.4)
SAY = {}

SCENES = [
    dict(scene='StaticHook', headline='It only ever saw *static*', hold=0.3, beats=[
        (0.5, "This little AI can read handwritten digits. It gets about nine in ten right. And it was never trained on one. In training, it only ever saw static."),
    ]),
    dict(scene='StaticTwins', headline='Same start, *same path*', hold=2.0, beats=[
        (0.5, "It had a teacher, who could read. Show the teacher static, and it gives out some spare numbers that don't mean anything. The student saw the same static, and learned to give the same numbers."),
        (12.7, "It worked because the two had started out identical. Give the same lessons to a student that started out different, and it's just guessing."),
        (22.2, "Why would the start matter so much? That's the five-minute video."),
    ]),
]
