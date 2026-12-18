"""They Switched On El Niño Inside an AI: what Bella says over each scene. Beats are (visual_time, text). Facts: arXiv:2612.16160v2
(section / table per scene) and NOAA's ONI table; see projects/mistic/AGENTS.md.

AUDIENCE      has heard of El Niño, knows AI learns from examples; not what's inside a network, nothing about probes or steering
PROBLEM       AI weather models forecast well, but nobody can simply read off what they learned; looking isn't enough, you have to touch
QUESTION      can you switch on El Niño inside an AI weather model, and what does the rest of its weather do?
MENTAL MODEL  a control desk with 133 million sliders, laid out like a map; a recipe for moving them all a little
PAYOFF        yes: the ocean warms and rain and winds follow in the right shape, at about six times life size; the recipe matters, and
              painting the input map doesn't do it

Prerequisites: El Niño is a package -> a forecaster that learned from past weather, six hours at a time -> numbers inside, laid out like a
map -> learning the recipe -> the push -> what followed -> how big -> two checks -> what it does and doesn't show.
"""
VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'Philine': '[Philine](/fɪlˈinə/)', 'Bommer': '[Bommer](/bˈɑməɹ/)'}

SCENES = [
    # NOAA ONI; Fig. 5c,d (same colour scale); App. C3
    dict(scene='ColdOpen', smax=1.5, hold=0.5, beats=[
        (0.6, "This autumn, the tropical Pacific ran almost three degrees Celsius warmer than normal. That took months to build."),
        (9.5, "This is the same ocean inside an artificial intelligence that forecasts the weather. And this is the same five-day forecast, after scientists reached in and pushed."),
        (22.0, "They switched on El Niño. So what did the rest of the weather do?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Philine Bommer and colleagues. It came out in December 2026, and it's still under review."),
    ]),
    dict(scene='Package', hold=0.5, beats=[
        (0.6, "First, the real thing. Normally, steady winds push warm water to the western side of the Pacific, and the big rains fall there."),
        (11.0, "Every few years, the winds weaken. Warm water spreads east, and the rain follows it. That's El Niño."),
        (20.5, "So El Niño is a package: warm water, shifted rain, weaker winds. Its cool opposite is called La Niña."),
    ]),
    # Sec. 2.1
    dict(scene='Forecaster', hold=0.5, beats=[
        (0.6, "Now the AI. It's called Aurora, and it was built by Microsoft. Nobody gave it the laws of physics. It studied decades of past weather and learned to guess the next six hours."),
        (14.5, "For a five-day forecast, it makes twenty of those guesses in a row, each one starting from the last."),
        (21.5, "It forecasts well. But did it learn that warm water brings rain? You can't just read that off. There are more than a billion numbers in there."),
    ]),
    # Sec. 2.1, 2.3, 4.1.1; App. B1, Fig. B1a
    dict(scene='Desk', hold=0.5, beats=[
        (0.6, "Think of the inside as a control desk, covered in sliders. Late in each six-hour guess, there are a hundred and thirty-three million of them."),
        (10.5, "Helpfully, the desk is laid out like a map. Each slider belongs to a spot on the globe, at the surface, or in the air above."),
        (17.5, "The authors showed a simple program hundreds of settings of that desk, and how warm Aurora's Pacific was each time. It learned which sliders matter. Darker here means more weight."),
        (29.5, "Mostly, it's the tropical Pacific. Scientists call a tool like this a probe. It reads the desk."),
    ]),
    # Sec. 3.2, 4.1.2; Fig. 5; Table C3
    dict(scene='Push', hold=0.5, beats=[
        (0.6, "Then they turned it around. Instead of reading the sliders, nudge them, using those same weights as a recipe. All of them, at each of the twenty steps."),
        (13.0, "Here's the forecast they started with. And here it is after the push. A long tongue of hot water along the equator."),
        (22.0, "Push the other way, and the water cools. At a gentler setting, they tried seventy-five forecasts, some from El Niño to La Niña, some the other way. All seventy-five flipped."),
    ]),
    # Fig. 6a,c; Tables C6, C7
    dict(scene='Follow', hold=0.5, beats=[
        (0.6, "But the recipe was only trained on ocean temperature. What about the weather above it?"),
        (6.0, "On the left, real El Niño days. Red means more moisture in the air than usual. Blue means less."),
        (13.5, "On the right, the AI after the push. Wetter over the middle of the Pacific. Drier around Indonesia. The wet and dry patches mostly line up."),
        (22.5, "Those steady winds weakened too, and the air pressure shifted. The authors made six checks around the tropics. All six went the right way."),
    ]),
    # App. C3; Table C6; Fig. 6 colour bars
    dict(scene='Size', hold=0.5, beats=[
        (0.6, "The same shape. Not the same size. Those two maps have different colour scales."),
        (7.0, "In the records they used, an ordinary El Niño warms this patch by a bit over one degree. By day five, the strongest push had warmed it by more than eight."),
        (18.0, "About six times life size. This is a lab experiment, not a forecast."),
    ]),
    # App. C5, C6; Table C7
    dict(scene='Checks', hold=0.5, beats=[
        (0.6, "Maybe any hard shove would do this? They checked. At a gentler setting, the recipe warmed the Pacific by a degree and a half. Random pushes, just as strong, did almost nothing."),
        (11.5, "So the recipe matters. And here's my favourite check. Leave the inside alone, and paint the ocean three degrees warmer on the map you feed in."),
        (21.0, "Aurora shrugs it off. The patch ends up slightly cooler than if you'd done nothing."),
        (26.5, "That was one change at the start, against twenty pushes, so it's not quite a fair race. But it shows how different a push on the inside is."),
    ]),
    dict(scene='Verdict', hold=0.5, beats=[
        (0.6, "So, can you switch on El Niño inside an AI? Yes. And moisture, winds and pressure in the tropics change along with it, in a shape we recognise."),
        (11.0, "Just looking at forecasts could never have shown that. You had to touch something."),
        (16.5, "What it doesn't settle is why. Did the machine work out that rain follows warm water? Or did the push change the air directly? That's the next video."),
    ]),
    dict(scene='Questions', hold=0.5, beats=[
        (0.6, "Two questions to think about."),
        (3.5, "If you could move the sliders over just one part of the world, which would you pick?"),
        (9.5, "And what would the rest of the map have to do, to convince you the AI knows some physics?"),
    ]),
    dict(scene='End', hold=2.2, beats=[
        (0.6, "The paper is linked in the description. Thank you for watching, and see you in the next one."),
    ]),
]
