# Dry-mass hindcast: Brunei tropical peat-swamp wood blocks

A retrospective check on fixed heterogeneous decay rates, **not** a carbon inventory, biochar experiment, or test of population-level rejection. Sources: [Clarice Perryman, eight-year Shorea albida field dataset, CC BY 4.0](https://doi.org/10.5281/zenodo.14805773) and [Perryman et al., Global Biogeochemical Cycles](https://doi.org/10.1029/2025GB008821). The site is not a proposed source of biochar feedstock. The authors' companion workbook has no year-two carbon assays, so this check uses reported block dry-mass fractions. No carbon flux, treatment benefit or inventory beyond blocks is inferred.

## Result

Use the 731- and 2,192-day dry-mass fractions to bound the 2,895-day holdout using [the unequal-time moment bounds](UNEQUAL_TIMES.md). All seven unwrapped position strata have feasible calibration point estimates, but their seven delayed point estimates fall outside the model envelopes (four below and three above). The equal-position-weight unwrapped mean is **70.07%** vs. an envelope of **79.23–81.17%** (9.16 percentage points below its lower bound). The three harvests contribute 17/25/22 usable blocks on 3/4/4 sticks. Of six complete wrapped position strata, four calibration pairs are infeasible and the two feasible pairs have holdouts above the envelope; the six-year wrapped observations come from one stick. Substituting nominal 2/6/8 years leaves the verdicts unchanged.

The bounds apply to exact underlying group stocks under a fixed-rate mixture. These misses are **descriptive, not statistical rejections**. Harvests use different destructive cohorts; positions share sticks; there are very few independent groups. Different initial material, shifts in hydrology, sample variability, and some observed mass gains can affect the comparison. These data advise against extrapolating the point means under fixed rates without modeling sampling uncertainty and checking held-out time points. They neither reject all such models in the population nor determine century-scale carbon retention.

## Reproduce

Install openpyxl (tested with 3.x), then from the repository root:

    python3 validation/brunei_hindcast.py > validation/brunei_hindcast.csv

The script downloads the authors' open workbook or reads it from an optional local path, checks the archived MD5, and reproduces the [derived table](brunei_hindcast.csv). It uses Plain and Wrapped treatments separately and uses only treatment/position strata present at all three times. Within each stratum and harvest, divide summed retrieved dry mass by summed original dry mass. The aggregate averages the same position strata equally at all three times. Collapse exact duplicate blocks on the included dry-mass fields, skip missing masses, retain values over 100%, and never treat a block as a longitudinal repeat. Use the first two harvest stocks as model inputs. The delayed harvest selects complete-case availability, but its stock values do not enter either bound. Other harvests are not used. This is a retrospective exploratory analysis, not a preregistered prospective test.
