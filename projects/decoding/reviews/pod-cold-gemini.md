**(1) After ~220 words:**
AI weather forecasters now rival top weather services, but nobody knows what happens inside between "weather now" and "six hours later." Researchers in Germany found a way to peek partway in and pull out an in-progress map—with a surprise twist where removing the main working part still produces a forecast.

**(2) After ~450 words:**
Unlike physics-based supercomputers, AI forecasters like DeepMind's GraphCast learn from decades of past examples. Inside is a 16-stage pipeline—pictured as 16 painters in closed rooms adding strokes to a canvas—all refining the same 6-hour-ahead map rather than stepping through time. Next, we'll try peeking at room eight.

**(3) Where I got lost, bored, or held too much in my head:**
- *"a simple translator... can't look next door"*: Juggling canvas, room-8 shorthand, translator, room-16 shorthand, and final map without visuals is heavy, and "can't look next door" lands oddly before we know the painters *can*.
- *"Newfoundland and Ireland... an eighth... fifteen hundred kilometres... south of Greenland"*: Too many map spots and scales to picture blind; my attention drifted.
- *"a third and two thirds of that lazy error is left... point eight... point nine four"*: Mental whiplash—flipping from remaining-error fractions (lower is better) to 0-to-1 scores (higher is better) on a "map of changes."
- *"only in those sixteen rooms that one spot can hear from another"* vs. *"A small patch of neighbourhood gets mixed in"*: Sounded like a direct contradiction on one listen.
- *"its corridor has a dip in it... ArchesWeather... full size again"*: Too many model specs at once, and you never said ArchesWeather shrank its canvas, so "full size again" broke my mental picture.
- *"start out too loose... tighten up, by about a third"*: Too vague—I couldn't imagine what "loose" wind-pressure balance means.

**(4) Where the corridor/painters picture helps or confuses:**
- *Helps:* Makes step-by-step refinement, "not moving through time," big-brush-to-small-brush, and "send all sixteen painters home" vivid and sticky.
- *Confuses:* Strains when paint strokes turn into "hundreds of numbers" and "drifting shorthand"; breaks when painters abruptly become "how news travels" across the globe; and clashes with "a corridor with a dip" for a shrinking canvas.

**(5) Main point in two sentences:**
By translating the hidden middle stages of AI weather models into maps, researchers found the models build a rough forecast before the main stages even start, then refine it from broad patterns to fine details while keeping wind and pressure physically in step. Seeing this same progression across three very different models hints it reflects weather itself and could help us debug bad forecasts or build leaner systems.

**(6) Five changes that would help most (most important first):**
1. **Fix the "isolated vs. neighbourhood" contradiction:** Say upfront that the entry/exit step sees only your immediate backyard, while the rooms pass news across oceans.
2. **Simplify the empty-corridor numbers:** Use one intuitive yardstick instead of flipping between remaining-error fractions and 0-to-1 scores.
3. **De-clutter "Three corridors" and fix "full size again":** Trim specs, drop the "dip" image, and state clearly if ArchesWeather also shrinks its canvas.
4. **Bridge the metaphor shifts:** Pause the painting picture during the numbers/translator explanation, and briefly clarify *why* rooms carry news between locations.
5. **Make late details easier to picture:** Trim extra places/scales in "Big brush," and illustrate what "loose" wind-pressure balance looks like.
