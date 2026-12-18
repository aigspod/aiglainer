## A. Errors

1. **“It does just as well. The head start only made it learn faster.”** The small adapters tied at one day, but the larger randomly initialized adapter scored higher at both leads. Table D7 gives point estimates, and Fig. D2 shows faster training for the small setup. **Use:** “The small versions tied at one day. The larger version scored higher with a random start. The probe helped the small version learn faster.” (Appendix D3, Table D7, Fig. D2)

2. **“Find the numbers that go along with a strong storm, and push them up while the forecast runs.”** The probe was fitted to Aurora’s own predicted peak wind. The edit shifts internal values in a fitted direction, which can raise some and lower others. **Use:** “Find a pattern linked to Aurora’s predicted peak wind, then nudge its internal numbers along that pattern.” (§§2.3, 3.1–3.2, 4.2.2)

3. **“Most aren't even in the right ocean.”** The reported percentages measure how much probe weight lies outside each basin box. They do not count dots or establish which ocean the dots are in. **Use:** “Most of the weight lies outside the basin these dots were picked for.” (Appendix B1, Fig. B1)

## B. Misleading simplifications

1. **“A lot depends on one thing: how hard the wind will blow.”** The opening implies that a peak-wind score can inform the stay-or-leave choice on its own. The experiment scored wind near recorded storm centers in historical cases. **Use:** “Wind is one risk. This study asks how well an AI predicts a storm’s strongest sustained wind.” (§§2.3, 3.3)

2. **“Across the test storms, a day ahead, the patch cut the miss in the strongest wind by about a quarter.”** The 24% is a pooled reduction in mean absolute error, measured near the observed storm track. It falls to 16% at five days. **Use:** “Near the recorded storm tracks, the patch cut average peak-wind error by about a quarter at one day and about a sixth at five days.” (§3.3, Table D2)

3. **“They gave the patch two rivals.”** Random initialization was a control. The straight line was one of four statistical baselines. The North Atlantic and western Pacific result comes from a comparison pooled across forecast leads. **Use:** “They tried a random start and four ways to correct the finished wind number. Across forecast times, the straight line clearly won in two regions.” (Appendix D3, Table D9a)

4. **“Then a satellite looked at the whole storm.” / “If one is a perfect match, it fell from about point eight to about point six.”** The comparison covers radar-observed areas. The score measures pattern agreement and can be high even when wind speeds are wrong. Fig. 8 uses the 99th percentile of radar winds for its peak proxy. **Use:** “Then they checked the wind maps against satellite radar. The pattern score fell from about 0.8 to 0.6.” (§§3.3, 4.3, Fig. 8)

5. **“The same trick had worked on El Niño.” / “On hurricanes, averaged over six ocean regions, it gained nothing.”** The ENSO experiment changed predicted phases in Aurora v1.5. The main cyclone test used v1.0, with some regional gains despite near-zero pooled skill. **Use:** “The same kind of nudge changed El Niño forecasts in a newer Aurora version. For storms, it helped in some regions and made little difference overall.” (§2.2, §4.1.3, Table D2)

## C. Dropped hedges and editorial claims

1. **“That sounds like a better storm.” / “a simple rule that gets the wind right”** Stronger winds and lower central pressure co-occurred in 71–86% of steps where the patch added at least 0.5 m/s. The patched pairs were closer to an empirical curve than with Weibull quantile mapping. Neither diagnostic establishes pressure accuracy, and the straight line reduced wind error. **Use:** “When peak wind rose by at least half a metre a second, central pressure fell in roughly eight out of ten forecast steps.” In the closing question, use “a simple rule with lower wind error.” (Appendix D5, Table D9)

2. **“They think it would take many more of them.” / “We now know what a real repair has to get right.”** More data and a larger learning rate were proposed, and the trial found little change. **Use:** “More radar data and a different training setting might help. These tests show why peak wind, pressure and storm shape all deserve a check.” (§5, Appendix D4, Table D8)

## D. Nits

1. **“Look at the world now, and guess the world six hours later.” / “Every spot on the globe has its own set.”** Aurora uses two weather snapshots and fixed surface inputs. Its internal grid groups locations into cells. **Use:** “It uses two recent weather maps to predict the next one. Inside, it stores numbers for each cell on a map.” (§2.1, Table A2)

2. **“The paper is by Philine Bommer and colleagues, from December 2026.”** **Use:** “The December 2026 preprint is by Philine Bommer and colleagues.” (Title page)

Keep **Florence in Fig. 7** and **Grace in Fig. 8** in the narration and on-screen labels.