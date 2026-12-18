1. **“Pull out the weather map it has so far” (script and notes).** §§2b, 4 describe a readout trained to match later model states. The intermediate state contains latent features, and the readout can miss information. **Use:** “A trained translator and the model’s decoder turn intermediate states into forecast maps.”

2. **“The machine still makes a forecast” / “a six-hour forecast doesn’t need anyone to talk to anyone.”** §§2b, 3c bypass GraphCast’s processor using a trained translator. The encoder and decoder still mix nearby information, and the translator can use that information. **Use:** “With the processor bypassed, the encoder, translator and decoder still produce a useful forecast using local context.”

3. **“What that one painter changed” / “find the room where it went wrong.”** §§2b, 3d, 4 compare maps made with different depth-specific translators. Their differences can reflect the readouts as well as the blocks. **Use:** “Comparing consecutive readouts shows where a feature changes in the decoded maps.”

4. **“Trained and tested on 2020” (script and notes).** §2b and Fig. 5 describe a translator training/validation split and 48 evaluation times from the same year. The paper gives no assurance that those times were held out from fitting. **Use:** “The translators were fitted on 2020 samples and evaluated on 48 forecasts from that year. The paper leaves their overlap unspecified.”

5. **“Point nine four. Nearly the whole thing.”** §3c reports a mean centered spatial correlation between the two maps of predicted temperature change. It measures pattern agreement, with no direct measure of amplitude agreement or accuracy against ERA5. **Use:** “The temperature-change pattern correlated 0.94 with the full GraphCast forecast. For 500 hPa geopotential, it was 0.82.”

6. **“Closer to the finished forecast. Closer to the weather that really came.”** §3b and Fig. 5 show that average forecast loss against ERA5 generally fell with depth. **Use:** “Across 48 forecasts, average error against the ERA5 reanalysis generally fell as blocks were added.”

7. **“Halfway down the corridor, humidity was still mostly wrong” (also quoted in the notes).** §3b and Fig. 5d measure mean squared error relative to persistence. Even accepting the notes’ 42% figure, that score represents a 58% reduction in baseline error. **Use:** “Halfway through GraphCast, midlevel humidity lagged behind geopotential and still had substantial room to improve.”

8. **“The pressure, a few kilometres up” / “the pattern of the first version has swells roughly fifteen hundred kilometres across.”** §3d and Fig. 8 analyze geopotential on a fixed pressure surface. The sizes describe increments relative to the latest input or preceding readout. **Use:** “For the height of the 500 hPa surface, the characteristic half-wavelength of the changes shrank from about 1,500 to 280 km.”

9. **“It keeps turning until it’s blowing around the low” / “that’s why storms … are great spirals.”** §3e tests approximate geostrophic balance, where the pressure-gradient and Coriolis forces nearly offset each other. It does not explain spiral storm structure. **Use:** “On large scales away from the equator, winds tend to flow nearly along the contours.”

10. **“For the big patterns, yes. Almost from the very first room” / “room by room they tighten up.”** §3e and Fig. 10 show early large-scale balance, with ArchesWeather starting less balanced. Small-scale ratios fall about 30% overall, with jumps. Comparisons depend on effective resolution. **Use:** “Large scales were already close to balance, especially in GraphCast and Aurora. Small-scale balance generally improved with depth.”

11. **“With the corridor empty … between a third and two thirds of that lazy error is left.”** §3b gives about 30–70% for most variables, using mean squared error against ERA5. **Use:** “With the translator and no processor blocks, GraphCast had about 30–70% of persistence’s mean squared error for most variables.”

12. **“Sixteen stages” / “about thirty-five times the size” / “the little one saves a lot for the end.”** §2a distinguishes blocks, stages, parameters and compute. §3b finds a particularly large loss reduction in ArchesWeather’s last four blocks. **Use:** “GraphCast has 16 blocks in one stage. Aurora has about 35 times as many parameters. ArchesWeather is cheaper to train and makes a large gain in its last four blocks.”

13. **“They’ve also put their code and data online.”** The Data Availability statement reports archived figure code, diagnostics, translators and one example forecast. The full 17 TB dataset was withheld. **Use:** “The authors provide figure code, diagnostics, translators and data for one example forecast.”

14. **“Rival the best weather services” / “nobody can tell you” (echoed in the notes).** §1 reports competitiveness on standard benchmarks and cites prior interpretability work. **Use:** “AI models can rival conventional forecasts on standard benchmarks, and their internal calculations remain hard to interpret.”

**Could not check from the supplied paper:** A forecast happening “right now,” sub-minute runtime, the original models’ exact training objectives or the claim that they “never get the laws,” current review status or the receiving journal, live archive access, the exact figure-only readings in the notes, or the episode’s production and AI-review claims.
