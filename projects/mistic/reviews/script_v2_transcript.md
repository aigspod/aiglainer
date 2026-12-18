# The Five-Day El Niño


## Cold open

[0:00] It's December 2026, and the tropical Pacific Ocean is running a fever.

[0:05] It's called El Niño. A huge patch of ocean, almost three degrees Celsius warmer than usual. By the usual measure, that's the highest autumn reading since the records began, in 1950.

[0:20] That took months to build.

[0:22] I want to tell you about a different El Niño. This one played out in a five-day forecast, inside an artificial intelligence that predicts the weather.

[0:32] It started from the same weather maps as always. But a team of scientists reached inside, while it was working, and pushed.

[0:41] And its ocean warmed. The moisture in its air shifted. Its trade winds weakened. A lot like the real thing.

[0:50] So here's the question for today. If you push one idea inside a machine, and the right weather follows, does the machine know how weather works?

[1:00] It matters, because we're starting to rely on these machines, and the weather ahead won't always look like the weather they learned from.


## Welcome

[1:15] Hi, and welcome.

[1:17] The paper is by Philine Bommer and colleagues. It came out this month, and it's still under review.

[1:24] It has two halves. In the first, the push works beautifully. In the second, the same approach fails. And I think the failure is the key to understanding the success.

[1:35] We went through their numbers.

[1:37] So I'll tell you what holds up, and where we have doubts of our own.


## The fever

[1:43] Let's start with the ocean.

[1:45] In a normal year, steady winds, the trade winds, blow west across the tropical Pacific. They pile up warm water on the Asian side. Warm water feeds rain, so that's where the big rains fall, around Indonesia.

[2:00] Every few years, those winds weaken. The warm water spreads back east. And the rain goes with it.

[2:08] That's El Niño. And because it moves so much heat and rain, it tugs on weather far beyond the Pacific. There's an opposite, too, when the middle of the ocean runs cool. That's La Niña.

[2:21] The thing to hold on to is this. El Niño is a package. Warm water, shifted rain, weaker winds. They come together, because each one pushes on the others.

[2:33] So if a machine really knew how El Niño works, you'd expect it to know the whole package.


## The forecaster nobody can read

[2:41] Now, the machine. It's called Aurora, and it was built by Microsoft.

[2:47] For decades, forecasts came from physics. People wrote down the laws of moving air and heat, and a supercomputer worked through them.

[2:56] Aurora wasn't given those laws. It was shown decades of past weather, rebuilt hour by hour from old observations, again and again. Here's the state of the world. Guess it six hours later. Wrong? Adjust. Try again.

[3:15] To look five days ahead, it takes its own six-hour guess, and guesses from that. Then again. Twenty little steps.

[3:24] Forecasters built this way are now among the best in the world. But they come with an odd problem. Ask a physics model why it said rain, and you can trace the laws. Ask Aurora, and what you have is more than a billion numbers, with no labels on them.

[3:42] That matters. A machine can be right for the wrong reasons. You'd want to know whether it learned how weather works, or only what usually comes next.

[3:52] So how do you look inside?


## The listener

[3:56] Picture an orchestra. An absurdly large one. One hundred and thirty-three million players.

[4:03] That's roughly how many numbers Aurora is juggling, partway through each six-hour guess, at the point where the scientists did most of this work. Each number is a player, and each one can go up or down.

[4:16] And this orchestra is seated like a map. The players for Peru sit in Peru. Some chairs belong to the surface. Others belong to the air above it.

[4:27] The orchestra is my picture. But the map is real. That's how Aurora keeps its numbers.

[4:35] Now bring in a listener. This listener knows nothing about weather. They hear the orchestra play for hundreds of different days, and each time, we tell them one thing. How warm Aurora expects the middle of the Pacific to be.

[4:49] After a while, they can do it by ear. Some players matter more, some less, and the listener learns the right mix. In research, a listener like that is called a probe.

[5:01] And it worked. On days it had never heard, the probe could tell how warm Aurora's Pacific was, with a typical error of about half a degree.

[5:11] So the idea is in there. Somewhere in all that sound, Aurora is keeping track of El Niño.

[5:18] But hearing it isn't the same as knowing that it matters. Maybe the rest of the orchestra ignores it. To find out, you have to touch something.


## The push

[5:29] Here's the clever part. The listener's recipe says which players to add up, and which to subtract, to get the warmth of the Pacific.

[5:38] So turn the recipe around. Write every player a slip of paper. You, a touch louder. You, a touch softer. A hundred and thirty-three million slips. They go to the surface, and to the air. Remember that. We'll come back to it.

[5:54] It's a trick from chatbot research, and it's called steering. In 2024, the company Anthropic turned up one idea inside its chatbot, the idea of the Golden Gate Bridge. And it kept bringing up the bridge, whatever you asked.

[6:10] Here, the idea is a warm Pacific. Hand out the slips at every one of the twenty steps, and let the orchestra play on.

[6:22] The ocean warmed. And it kept on warming, a bit more with every step.

[6:28] And the package came with it. Moisture gathered over the middle of the Pacific, and thinned out around Indonesia. The trade winds weakened. Air pressure shifted.

[6:38] The authors laid those changes next to the pattern from real El Niño days. For moisture, on a scale where one is a perfect match in shape, it scored almost zero point nine. And zero would be no match at all.

[6:52] Then they turned the slips over. Louder became softer. And a forecast that began in an El Niño slid into a La Niña. They tried it both ways, El Niño to La Niña, and La Niña to El Niño. Seventy-five forecasts. All of them flipped.

[7:11] Now, how big was this?

[7:14] By day five, the strongest push had warmed that patch of ocean by more than eight degrees. An ordinary El Niño, in the records they used, is a bit over one.

[7:25] So this is a cartoon El Niño. About six times life size. The right shape, drawn with a very thick pen. That's fine for a test. But keep in mind that the scores I just gave you judge the shape, not the size.


## Two checks

[7:43] You might be suspicious. Push a machine that hard, and surely something happens.

[7:49] So they tried random slips. At a gentler setting, the real recipe warmed the Pacific by about a degree and a half. Random slips, just as strong, moved it by less than a hundredth of a degree. So it isn't just the force. It's the recipe.

[8:07] Then they tried something more obvious. Forget the inside. Change the weather map you feed in. Paint that patch of ocean three degrees warmer, right at the start, and let the forecast run.

[8:22] Aurora shrugged it off. The patch ended up very slightly cooler than if they'd left it alone, and the moisture pattern came out wrong.

[8:31] I'd be a little careful with that comparison, though. The painted map was one change, at the start, to the sea surface alone. The slips went out twenty times. So it isn't quite a fair race.

[8:43] Still, that's the end of the first half, and it's a striking one. An idea you can find, and push, and the weather around it changes too. So the natural next thought is, could you use this to fix something?


## The weak hurricanes

[9:07] Aurora has a known weakness. Its hurricanes are too gentle.

[9:11] It can track a storm across an ocean. But in the strongest ones, the real winds are far fiercer than the winds it predicts. Other AI forecasters do this too. One likely reason is that the past weather they learned from is blurry, and it smooths the fiercest storms away.

[9:31] That's not a small thing. Whether you board up a window or leave town depends on how strong that wind will be.

[9:38] So, same plan. Bring in a listener. Have it learn the sound of a strong storm. Write the slips. Make the weak storms stronger.

[9:49] And it fell apart at the first step. The listener could barely hear it. Its guesses at a storm's strength were poor, in every ocean they tried.

[9:59] They pushed anyway. Across the storms they tested, a day ahead, it made essentially no difference.

[10:06] Why would El Niño be so easy, and a hurricane so hard?

[10:11] Remember how the orchestra is seated. Every chair is a spot on the map, and the chairs don't move.

[10:18] El Niño is enormous, and it stays put. The listener can attend to the same chairs every day. But a hurricane travels. In five days, it might cross a thousand kilometres of ocean. The tune passes from chair to chair to chair.

[10:35] So which players had the listener picked? When the authors looked, they found chairs picked from all over the world. In the two maps they show, most of the weight wasn't even in the storm's own ocean. It seems to have been guessing from distant clues.

[10:52] They tested that directly. Silence the listener's chosen players, and the storm's wind changed no more than if you'd silenced players at random.

[11:01] That's the lesson of the whole paper, for me.

[11:05] A player can be a good clue to the tune without being the one who's playing it.


## The coach

[11:11] So the authors tried something else, and this one worked. Partly. The question to keep in mind is whether it beats simply correcting the forecast once it's finished.

[11:23] Instead of fixed slips, think of a coach. A small add-on, at one stage inside Aurora, with a few thousand numbers of its own. It listens to what's being played right now, and answers. And it's trained. It practises on past storms, and gets corrected against the official record of how strong they really were.

[11:45] With the coach, the error in peak wind fell by about a quarter, a day ahead. Five days out, by about a sixth.

[11:54] That's a real gain. But two things in the paper take some of the shine off it.

[12:00] First. The coach was given a head start. It began with the listener's recipe. So the authors asked, what if it starts from random numbers instead? It ended up about as good, or better. The recipe gave it a faster start. It didn't make it smarter.

[12:17] Second, the humble rival. Forget the inside of the machine. Take Aurora's finished number, and correct it by a simple rule. If it usually comes in low, nudge it up by that much. Weather services have done this for half a century.

[12:33] On peak wind, in the Atlantic and the western Pacific, the simple rule clearly won. Everywhere else, it was too close to call.

[12:43] So why reach inside at all?

[12:45] Because a hurricane is a package, too. The fierce wind and the low pressure at its heart belong together. The simple rule changes one number and leaves everything else alone. You get a new wind, with the old storm around it.

[13:00] The coach works further back, before the forecast is finished. When it clearly strengthened the wind, the pressure usually fell as well, somewhere between seven and nine times out of ten, depending on the ocean.

[13:14] That's the best argument for fixing things on the inside.

[13:19] Then they brought in one last witness. Satellites with radar, that can see the wind on the sea surface right through the clouds.

[13:27] Compared with the radar, the peak wind did get closer. But the map of the wind, the shape of the storm, got worse. On that same scale, where one is a perfect match, it dropped from about zero point eight to about zero point six. The correction left rough, blocky marks on the storm.

[13:48] It had been trained on one number, the peak.

[13:52] And it found a way to please that number.


## Who got the slips?

[14:02] Let's go back to the Pacific.

[14:04] The hurricanes taught us to ask a question. Who, exactly, got the slips? I'd like to ask that about El Niño too. This part is our reading, not the paper's.

[14:17] Remember how the listener learned. It heard hundreds of days, warm ones and cool ones. And its recipe is built out of those days. It's a mix of how the whole orchestra sounded, some added, some taken away.

[14:32] But think about what an El Niño day sounds like. It isn't only the ocean that's different. The moisture is in a different place. The winds are weak. The whole orchestra sounds different.

[14:44] So when the slips went out, they didn't go only to the ocean. They went to the air as well.

[14:50] To be fair, the recipe does lean towards the surface. But most of this orchestra sits in the air, and by the paper's own numbers, so did more than half of the push.

[15:00] You see the problem.

[15:02] We pushed, and the moisture moved. It's tempting to say, look, it knows that a warm ocean moves the rain. But maybe the push changed the air directly.

[15:14] Did the machine work out the consequences? Or did we give it the answer along with the question?

[15:20] I don't think the paper settles that. There are hints both ways.

[15:25] Here's one reason to think the machine did some of the work. They also tried pushing much earlier in the calculation, close to the start, and a similar pattern came out at the end. Aurora had nearly all of its work still to do.

[15:39] And here's a reason for doubt. The match wasn't complete. When they pushed towards La Niña, the clouds over the tropical Pacific hardly followed the real pattern at all.

[15:50] Here's the test I'd love to see. Warm only the ocean's surface, gently, at every one of the twenty steps. Don't touch the air at all. Then sit back, and listen for whether the rain comes in by itself.

[16:05] If it does, that's a machine that has learned something about how the weather fits together.


## Verdict

[16:11] So. If you push one idea inside a machine, and the right weather follows, does the machine know how weather works?

[16:21] Here's where I've landed.

[16:23] El Niño is in there. You can find it, you can push it, and the weather around it changes in a pattern we recognise. You'd never learn that just by looking at forecasts.

[16:34] Whether Aurora knows why those things go together is still open. A push only tells you what the machine worked out if you know what you handed it.

[16:43] And as a repair kit, it isn't ready. The simple push couldn't fix a hurricane. The trained one could, partly, but it roughened the storm, and on peak wind alone, it never clearly beat the simple rule.

[16:57] I like this paper, though, and one reason is that I could tell you all of that. The authors tried the random start, and the simple rule, and the satellite. They published the parts where their own method loses. And the code is out there, so someone can go and run that test.


## A question to think about

[17:16] One question to take with you.

[17:20] If you could hand out slips to only one part of the orchestra, which part would you choose, and what would you listen for?


## Back to the Pacific

[17:29] Out in the real Pacific, the fever is still running. Forecasters expect this El Niño to peak in the next month or two.

[17:38] Nobody is pushing it. The ocean, the wind and the rain are changing one another.

[17:45] That's the thing we'd like to find inside the machine.

[17:48] The paper is linked in the show notes, with the details I skipped. Thanks for listening.
