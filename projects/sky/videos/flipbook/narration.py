"""The Last Page Looks Like the First: what Bella says over each scene. Beats are (visual_time, text). Facts: projects/sky/AGENTS.md.
Times are set from the voiced lines (lines.json), so the pictures run at 1x.

AUDIENCE      knows that AIs make forecasts; pictures the inside, if at all, as one smooth process
PROBLEM       the step-by-step inside of a forecaster doesn't look the way you'd expect
QUESTION      what happens to the weather inside an AI, step by step?
MENTAL MODEL  a flipbook: each step is a page, and you compare pages
PAYOFF        it depends on how the AI was built: one keeps editing a drawing, one redraws it and keeps an early sketch

Prerequisites in order: 48 steps -> a page is a step -> small edits -> jumps -> the map shrinks -> a copy handed across -> another AI's copy -> handwriting or picture.
"""

VOICE = 'bella-nicole-heart'
SPEED = 0.96
PACE = dict(sentence=0.4, question=0.35, gap=0.5)
LANG = 'a'
SAY = {'ArchesWeather': 'Arches Weather',
       "Aurora's": "[Aurora's](/ʌɹˈɔːɹəz/)"}     # on its own, Kokoro says "Arara's"

SCENES = [
    dict(scene='ColdOpen', hold=0.9, beats=[
        (0.5, "This AI is working on a single forecast. Inside, it takes 48 steps to get there."),
        (7.8, "If you could watch, you might expect its picture of the weather to change a little with each step, until it's finished."),
        (15.6, "But it hardly changes at first. Then it jumps."),
        (20.0, "And near the end, it goes back to something like the beginning."),
    ]),
    dict(scene='Title', beats=[
        (0.5, "AIs like this are starting to be used for real forecasts. And even the people who build them can't fully say what goes on in between."),
        (10.3, "So a team in Munich looked at every step. Their study is new, and not yet peer reviewed."),
    ]),
    dict(scene='Flipbook', beats=[
        (0.5, "Think of a flipbook. Each step is one page."),
        (4.7, "The weather outside isn't moving. This is the AI, thinking about one moment."),
        (11.1, "And on each page, there's a drawing of the world's weather. Only it's drawn in numbers."),
        (17.5, "To compare two pages, you ask which places look alike on each one, and check if the answers match."),
        (25.0, "A hundred means the pages say the same thing. Zero means they match no better than two unrelated weather maps might, since those share cold poles and warm tropics, too."),
    ]),
    dict(scene='Edits', beats=[
        (0.5, "Start with an easy one. GraphCast, from Google DeepMind. 16 steps."),
        (7.2, "Nearly every page is almost the same as the one before it. 99 out of 100."),
        (14.6, "But small changes add up. By the last page, it's down to about 30, compared with the first."),
        (21.9, "A little at a time, with a bigger change right at the end."),
    ]),
    dict(scene='Jumps', beats=[
        (0.5, "Now the one with 48 steps. Aurora, from Microsoft."),
        (5.7, "Pages one to six, almost no change."),
        (9.4, "Then page seven. Compared with page six, it scores 22."),
        (15.1, "Some pages later, there's another jump, and that one scores 6."),
        (20.3, "There are four of these jumps in all. It isn't one long scene. It's a book with chapters."),
    ]),
    dict(scene='Shrink', beats=[
        (0.5, "So what happens at a jump? Nothing in the weather. It's how the AI is built."),
        (7.0, "At the first jump, Aurora shrinks its map, so that every square covers more of the world."),
        (13.8, "At the second, it shrinks it again."),
        (17.2, "Then at the third and the fourth, it blows the map back up."),
    ]),
    dict(scene='Wire', beats=[
        (0.5, "And that helps to explain the ending."),
        (3.7, "When you shrink a map, you can lose the fine detail. So it helps to keep a copy."),
        (9.9, "The last page of chapter one is saved, and handed over to the last chapter."),
        (15.9, "Then at the very end, it's joined on once more. Half of the last page is that copy."),
        (22.5, "That could be why it looks like the beginning. It scores about 66."),
    ]),
    dict(scene='OtherWire', beats=[
        (0.5, "Now compare that with another AI, ArchesWeather."),
        (4.9, "It also shrinks its map, and blows it up again. It hands a copy across, too."),
        (11.2, "But its copy goes in four steps before the end, and gets worked over."),
        (16.8, "And its last page scores 4 against its first."),
        (20.9, "That may be the reason. The paper doesn't say."),
    ]),
    dict(scene='Handwriting', beats=[
        (0.5, "But when a page changes, is it really the picture that changed, or only the handwriting?"),
        (7.1, "For each page, the team had a kind of translator, trained to rewrite it in the style of the last page."),
        (14.8, "After that, all of GraphCast's pages match at more than 80. Aurora's, at about 60 or more."),
        (22.5, "You'd expect some of that, since it's what the translators were trained for."),
        (27.6, "But it does mean that, for these two, a good part of the change was handwriting. Not all of it."),
    ]),
    dict(scene='Payoff', hold=1.2, beats=[
        (0.5, "So what happens to the weather inside? It depends on how the AI was built."),
        (6.7, "GraphCast keeps editing one drawing. Aurora redraws it at different sizes, and keeps an early sketch."),
        (14.4, "And both of them make good forecasts."),
    ]),
    dict(scene='End', hold=3.0, beats=[
        (0.5, "Here's a question to think about. When you work something out, do you keep fixing one draft? Or do you start over, and then go back to your first idea?"),
        (11.1, "The paper is linked in the description."),
    ]),
]
