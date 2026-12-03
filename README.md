# Two early measurements cannot always settle biochar additionality

**Research note | 3 December 2026 | Mathematical analysis and synthetic data**

A falsification screen for a single cohort of woody residue that would otherwise decay in place. Numerical examples are illustrative, not field data, removal credits, or a recommendation to remove residues.

**Result.** Exact observations of 75% of the original residue carbon remaining at year 5 and 60% at year 10 allow anything from **1.08% to 37.50%** remaining at year 100, even if every component follows first-order decay. Those same early observations can support opposite conclusions about a biochar pathway with a net century-scale stock of 21.7% of initial residue carbon. The ambiguity comes from an unknown slow-decaying fraction, not from noisy measurements.

## Sharp bounds

Assume nonnegative carbon-weighted fractions of independent subpools with fixed rates r ≥ 0, no additional inputs and a consistent stock boundary. Set X = exp(−r t) for spacing t, m = E[X] (fraction remaining at t), n = E[X²] (fraction at 2t). Feasible moments for X in [0,1] satisfy m² ≤ n ≤ m. The year-horizon H = k·t stock is E[Xᵏ], k an integer ≥ 3. For 0 < m < 1, set b = n/m, a = (m−n)/(1−m), and w = (m−a)/(1−a). Then:

    L = m b^(k−1)
    U = w + (1−w) a^k

The lower bound is attained by a distribution on {0,b} with mass m/b at b. The upper bound is attained on {a,1} with mass w at 1. At m = 0 or 1 the stock is fixed. X = 0 is the limit of arbitrarily fast decay; X = 1 is a zero-decay component. These are sharp bounds over the specified closed interval for X, not a claim that such extreme compartments are physically present. For interior moments the bounds can be approached under finite, strictly positive rates without fixed minimum or maximum rates. Independently justified bounds on rates can tighten the envelope.

**Proof.** For F(x) = xᵏ, the quadratic Hermite interpolant at 0 and at the double node b is a pointwise lower bound: the interpolation remainder is F‴(ξ)x(x−b)²/6 ≥ 0. The quadratic interpolant at 1 and the double node a has remainder F‴(ξ)(x−1)(x−a)²/6 ≤ 0. The expectations of both quadratics depend only on 1, m and n. Evaluate them on the matching support distributions for the endpoints. Mixtures of those distributions fill the interval. At interpolation nodes equality follows directly.

## Carbon decision

Use the same initial feedstock carbon, horizon and alternative management in both pathways. Let q = Y·P − E, where Y is the fraction of initial residue carbon in the biochar leaving the process, P is its retained fraction at H, and E is incremental process/transport emissions in units of carbon-equivalent per unit of initial carbon, excluding biogenic losses already reflected in measured stocks. Avoided baseline emissions other than stock changes, if soundly estimated, are a separate ledger. The project-minus-baseline interval is [q−U, q−L]. Positive or negative classification applies only to this stock-based screen and the specified emissions; it does not establish full climate benefit.

For synthetic inputs Y = 0.35, P = 0.72, E = 0.035, q = 0.217. At 75% and 60% early observations the modeled difference is **−579 to +756 kg CO₂-equivalent per tonne of initial feedstock carbon**. At 75% and 56.5%, the same project gives a positive interval of about +646 to +783 kg; at 97% and 95%, a negative interval. These cases illustrate all three decisions, not their frequency.

## What to measure next

1. Reserve matched no-project cohorts representative of the actual feedstock, using independent batches. Stratify by size, species, microclimate and disposition. Measure dry carbon stocks, not fresh mass. Track fragments, dissolved carbon, and transfer to soil to the extent needed to close the same stock boundary; disappearance of wood alone is not an emission measurement.
2. Measure project char yield, persistence bounds and incremental emissions. Propagate joint uncertainty over the feasible early moments and project inputs rather than treating point estimates as exact. If observed moments fall outside the feasible region with uncertainty accounted for, reject this mixture model or the inputs. The code gives exact-parameter scenarios, not statistical intervals.
3. Schedule later sampling where it can tell the explanations apart. In the 75%/60% example the two extremal models predict 38.4% vs. 45.6% at year 20, compared with a 3-point difference at year 15. A third exact observation outside the propagated envelope would falsify the model or its measured inputs. An observation inside it may shrink, but need not resolve, the long-tail uncertainty.

Lags, time-varying rates, fires, management changes, and changes in native soil carbon can violate this model. Competing residue uses, ecological effects, non-CO₂ greenhouse gases, and emission timing belong in a fuller assessment. This is a horizon ledger, not a radiative-forcing model or offset eligibility criterion.

## Prior work and reproducibility

[Campbell et al.](https://doi.org/10.1371/journal.pone.0203475) studied carbon compensation points for biochar made from logging residues, including baseline fates. [Woolf et al.](https://doi.org/10.1021/acs.est.1c02425) modeled century-scale biochar persistence and greenhouse-gas accounting. The [H.J. Andrews LTER experiment](https://andrewsforest.oregonstate.edu/data/datacatalog/TD014) contains long-term coarse-wood data that could stress-test the model; it is not a calibration of the synthetic residue examples. The proposed contribution is the application of standard moment bounds to a prospective early-data measurement decision, not a claim of mathematical or biochar priority.

Python 3.10+, standard library only:

    python3 bounds.py > scenarios.csv
    python3 bounds.py --test

[scenarios.csv](scenarios.csv) contains 81 synthetic scenarios. Tests verify the exact extremal distributions and cover 2,500 random-mixture inequalities.

## First check against field data

The [Brunei dry-mass hindcast](validation/README.md) used early measurements to predict an eight-year holdout. It missed the unwrapped site's equal-position-weight point estimate, an informative limit on extrapolating this model. The field data do not constitute a carbon inventory or statistical rejection. See the validation folder for the archived data reference, unequal-time proof, code and derived table.
