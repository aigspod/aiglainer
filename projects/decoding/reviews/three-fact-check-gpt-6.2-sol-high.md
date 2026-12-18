1. **Misleading simplification — ColdOpen.** All three use two weather snapshots and auxiliary inputs. ArchesWeather’s snapshots are farther apart (§2a). Say “Each model uses two snapshots of the weather to predict what comes next.”

2. **Wrong — ColdOpen and Funnel.** Aurora has 48 blocks across six stages. Aurora and ArchesWeather both shrink and expand their internal grids (§2a, Fig. 2). Say “Aurora processes the weather in forty-eight blocks as its internal map shrinks and expands.”

3. **Misleading simplification — Net.** Standard GraphCast has 40,962 mesh nodes and 16 rounds of messaging, including long-range links (§2a). Say “GraphCast passes messages across its global mesh sixteen times, using short and long links.”

4. **Dropped hedge — Small and Short 1.** Six times the grid spacing is right. The hundredfold compute comparison is approximate across different hardware. ArchesWeather has more weights than GraphCast (§2a). Say “ArchesWeather uses a coarser grid and took roughly a hundredth as much training compute.”

5. **Widened scope — Small, Caution, Short 2.** The paper confirms ERA5 training or pretraining and Aurora’s additional fine-tuning. It gives no training spans and describes data-driven architectures, with explicit radiative forcing in GraphCast (§§1, 2a). Say “All three learned from past weather data, where this wind pattern already appears.”

6. **Misleading simplification — WayIn.** Direct decoding can run and yields artifacts. Learned readouts sometimes chain translators through native upsampling and skip paths. The final state needs no translator (§§2b, 3b). Say “The authors use trained translators to help each model draw a map partway through.”

7. **Misleading simplification — WayIn maps.** Six and 24 hours are right. The plotted maps show changes from the latest input, and consecutive readouts can use different translators (Figs. 6–8, Notes). Say “For each model, the maps show how its forecast for one future moment takes shape.”

8. **Dropped hedge — BigFirst and Short 1.** Corrections generally shift toward finer scales. Fronts appear early, and Aurora briefly shifts back toward larger patterns at its coarsest stage (§3d, Figs. 7–8). Say “Early changes tend to be broader, and later changes tend to be finer.”

9. **Widened scope — Draining.** Figure 5 averages error over space and 48 runs. Sea-level pressure and midlevel geopotential improve early, and humidity gains are stronger late. The supplied notes support about 58% of persistence error removed for humidity at block eight. They give no midpoint value to verify nine tenths for geopotential. Say “Pressure forecasts improve early, while humidity improves most near the end.”

10. **Misleading simplification — WindRule and Short 2.** Pressure differences push air toward lower pressure. The Coriolis effect acts sideways to moving air. In geostrophic balance, it opposes the pressure push (§3e and textbook physics). Say “When the pressure push and the effect of Earth’s spin balance, wind runs along the pressure lines.”

11. **Widened scope — Short 2’s storm.** Height alone does not guarantee balance. Curved flow around lows needs inward acceleration, and surface friction allows inward flow. Say “Away from the equator, broad winds above the surface often flow roughly along pressure lines.”

12. **Dropped hedge — Balance and Short 2.** The wind test averages 48 forecasts at 500 hPa outside 20° latitude. ArchesWeather’s large-scale imbalance falls from 0.30 to 0.20. Fine-scale ratios fall roughly 30% overall, with uneven changes across blocks (Fig. 10). Say “In the midlatitude tests, broad winds start fairly balanced, and finer winds tend to get closer.”

13. **Misleading simplification — “Tidier than real weather.”** ArchesWeather looks more balanced against full-resolution ERA5. Most differences shrink when ERA5 is smoothed to match each model (Figs. 9–10). Say “All three finish close to the weather reference once its detail matches theirs.”

14. **Widened scope — Caution and ending.** Similar readout trends suggest shared behavior. They cannot establish shared internal mechanisms or explain the similarity (§4). Say “Why do these three models refine their forecasts in a similar order?”

15. **Misleading simplification — Short 1’s “biggest leap.”** The final four of 32 blocks show a particularly large drop in forecast loss (§3b, Fig. 5). Say “Forecast error drops sharply over its last four blocks.”

The LMU attribution, Aurora’s midcourse reversal, and the do-nothing baseline check out. Video runtime and description links require checking the finished publication.
