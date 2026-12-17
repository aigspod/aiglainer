"""This AI Can't See the Ocean: what Bella says over each scene. Beats are (visual_time, text), pointed at the moment the
visual appears in the scene's authored timeline (scenes*.py). Facts: arXiv:2612.24319v1 (section / figure per scene); the
briefing room is our picture. See projects/climflow/AGENTS.md.

AUDIENCE      knows AI models learn from examples and that weather varies; not what a teleconnection is, not how a
              sequence model reads, not causal inference
PROBLEM       an AI forecaster, nudged, points from the Amazon to Tibet: scientists want to know how far-apart places are
              linked, but you can't experiment on the Earth, and a forecaster only has to predict, not to be right about causes
QUESTION      is the forecaster's map of who moves whom a picture of the Earth, or a picture of the room it was built in?
MENTAL MODEL  a briefing room: forty-six delegates (the land regions), a notebook passed one way down a row (the
              state-space scan), two seatings (distance; where the rain comes from), most connected first; no seat for the ocean
PAYOFF        three ways the map could fool us (the missing ocean, the one-way notebook, the missing yardstick), what would
              convince us, and why the map is still useful as a list of leads

Prerequisites in order: far-apart links (El Niño) -> three explanations -> the forecaster -> two copies, one nudge -> the
room (notebook, seatings, order matters) -> their own checks -> suspect one: the ocean -> two: the notebook -> three: the
yardstick -> verdict, what would convince us -> questions.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {}

SCENES = [
    # Fig. 4 left (Amazon leaf-area nudge -> T2M forecast response); Case Study
    dict(scene='ColdOpen', smax=1.4, hold=0.4, beats=[
        (0.6, "An AI forecaster was handed recent records for the world's land, with one small edit. The Amazon looked a little greener, in every month."),
        (11.0, "Its forecast for next month changed far away, as far as Central Africa, East Asia and the Tibetan Plateau."),
        (20.0, "Has it found how the planet is wired? Links like that matter. A climate shift far away can change the risk of extreme weather where you live."),
        (31.5, "Or is the forecaster just showing how it thinks? Today: is its map a picture of the Earth, or a picture of the room it was built in?"),
    ]),
    dict(scene='Title', hold=0.9, vend=8.0, beats=[
        (0.7, "The paper is by Kexuan Zhang and colleagues, in Shanghai, Valencia and Berlin, from December 2026."),
    ]),
    # Introduction; El Niño is background
    dict(scene='Linked', hold=0.5, beats=[
        (0.6, "First, what they're looking for. Some places far apart have linked climates. The famous case is El Niño."),
        (8.5, "Every few years, part of the tropical Pacific runs warm, and rainfall shifts far away. Droughts in some places, floods in others."),
        (17.0, "Scientists call links like that teleconnections."),
        (21.0, "They're hard to pin down. If two far-apart places turn warm together, the first might push the second, or the second the first. Or a third player pushes both."),
        (33.0, "Records alone struggle to tell those apart. And we can't rerun the Earth's climate with one edit."),
    ]),
    # Problem Formulation, Experimental Setup, Table 1, Eq. 12-14
    dict(scene='TwoCopies', hold=0.5, beats=[
        (0.6, "So the authors found a workaround. They built a forecaster, called ClimFlow. It reads monthly records for forty-six big land regions, like rain, soil water and leaf cover, and predicts how unusual next month's temperature and air dryness will be in each."),
        (16.5, "On five test years, it explained about nine-tenths of the swings, better than every rival in its main table."),
        (24.0, "Then the trick. Make two copies of the recent records. In one, nudge a single region, say, a slightly greener Amazon. Run both through the same forecaster, and compare."),
        (36.5, "Average the changes over many test months, and do it for every region, and you get a map of who moves whom, inside the forecaster."),
    ]),
    # Method: graph-guided sequentialization, Eq. 4-11; Table 2 (reverse ordering, trained separately: 0.7011 vs 0.8918)
    dict(scene='TheRoom', hold=0.5, beats=[
        (0.6, "To judge that map, picture how the forecaster reads the world. This picture is ours, not the paper's."),
        (7.5, "A briefing room. Forty-six delegates, one per region, each with a folder of recent months."),
        (14.0, "They pass a notebook down a row. Each reads the running summary so far, adds a note, and passes it on."),
        (23.0, "The same delegates sit twice, in two orders, each with its own notebook. One order comes from distances, the other from where each region's rain comes from. In both, the most connected sit first. At the end, the two notebooks are blended into one forecast."),
        (40.0, "The order matters. Train it with the seating reversed, and the score falls from about nine-tenths to about seven-tenths."),
    ]),
    # App. G + Fig. 2; App. I + Table 7; App. J + Table 8
    dict(scene='TheirChecks', hold=0.5, beats=[
        (0.6, "The authors tested their map three ways."),
        (4.0, "Randomize part of what the forecaster had learned, and many of the far-reaching patterns fade. So the map depends on what it learned."),
        (14.5, "Nudge related records together, and mostly the same regions still stand out, though the sizes change."),
        (22.0, "And its rankings partly agreed with two statistical checks on climate records. The authors call the overall agreement modest."),
        (32.0, "They call these links hypotheses. So: a picture of the Earth, or of the room? Three suspects."),
    ]),
    # Experimental Setup (land regions only); Case Study (ENSO-related pathways); the messenger is our reading
    dict(scene='SuspectOcean', hold=0.5, beats=[
        (0.6, "Suspect one. Look around the room. Every delegate is land. There's no seat for the ocean."),
        (8.0, "But El Niño lives in the Pacific, and it can shift rainfall in South America, Africa and Asia."),
        (15.0, "In our reading, the forecaster might use the Amazon's folder as a clue to what the Pacific is doing. And what the Pacific is doing says something about Asia next month."),
        (27.0, "The Amazon could be a messenger for an ocean that isn't in the room."),
        (32.5, "Nudge its folder, and Tibet's forecast moves. That change could fit either story: a real push from forest to plateau, or a messenger."),
    ]),
    # Eq. 8-9, App. E; Table 2 (orders scored for forecasts only); Table 6, App. L
    dict(scene='SuspectNotebook', hold=0.5, beats=[
        (0.6, "Suspect two: the notebook. As far as we can tell from the paper, each notebook travels one way."),
        (8.0, "In a one-way pass, earlier seats have more chances to shape later forecasts."),
        (14.0, "It's not strict. The rain seating lets delegates swap some notes first. But the map is made of arrows, and some of their direction could come from the seating, not the sky."),
        (27.0, "The authors compared forecast scores for other seating orders. We'd compare the arrows too."),
    ]),
    # Tables 1 and 3 (no persistence baseline); App. M (detrending and climatology over 1981-2021)
    dict(scene='SuspectYardstick', hold=0.5, beats=[
        (0.6, "Suspect three is the score the map stands on. Nine-tenths sounds great. But how hard was the test?"),
        (8.5, "The simplest yardstick is missing: just copy how unusual this month was into next month."),
        (15.0, "And the authors worked out the trend and what normal means using the whole record, including the five test years. They say so themselves."),
        (24.5, "We don't know how a stricter test would change the score, or the arrows."),
    ]),
    # App. M-N (hypotheses for further verification)
    dict(scene='Verdict', hold=0.5, beats=[
        (0.6, "So, Earth or room? What we have is a map of the forecaster's responses. Some line up with pathways scientists had already described."),
        (11.5, "That's still useful. It's a list of leads, not a map of the wiring."),
        (17.0, "What would we test next? Give the ocean a seat. Retrain with new seatings, and compare the arrows. And beat the simplest yardstick."),
    ]),
    dict(scene='Questions', hold=0.4, beats=[
        (0.6, "Two questions to think about."),
        (3.0, "If the ocean got a seat, what would you expect to happen to the Amazon's arrows?"),
        (11.0, "And where else could a forecaster's what-if experiments give a lead worth checking? Disease between cities? Supply chains?"),
    ]),
    dict(scene='End', hold=2.0, beats=[
        (0.5, "That's all for now. The paper is linked in the description."),
    ]),
]
