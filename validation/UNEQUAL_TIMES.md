# Sharp unequal-time bounds for a fixed-rate decay mixture

Let a nonnegative mixture of fixed first-order rates have normalized stock S(t). Write X = exp(−r t₁), m = S(t₁) = E[X], n = S(t₂) = E[Xˢ] and u = t₃/t₁, with s = t₂/t₁ and 1 < s < u. The times need not be integer multiples. For X ∈ [0,1], feasible early observations obey mˢ ≤ n ≤ m. The cases m=0 and m=1 are trivial; equality n=mˢ gives X=m almost surely and n=m gives support in {0,1}.

For an interior pair, define b = (n/m)^(1/(s−1)). The sharp lower bound is

    L = m b^(u−1).

Proof: under the size-biased distribution dν = X dμ/m, Eν[X^(s−1)] = n/m. Jensen for z ↦ z^((u−1)/(s−1)) then gives E[Xᵘ] ≥ L. The distribution on {0,b} with mass m/b at b attains L.

For the sharp upper bound, solve for a ∈ (0,m) in

    n = 1 − (1−m)(1−aˢ)/(1−a).

The secant slope (1−aˢ)/(1−a) increases strictly with a, so the right side decreases continuously from m to mˢ. There is exactly one solution. Set w=(m−a)/(1−a). The claimed upper bound is

    U = w + (1−w) aᵘ.

To prove it, interpolate F(x)=xᵘ by a function P(x)=A+Bx+Cxˢ matching F and its derivative at a and F at 1. The interpolation conditions are nonsingular: a nonzero function A+Bx+Cxˢ cannot have zeros at a (double) and 1, by Rolle's theorem and the fixed sign of its second derivative when C≠0. Set G=F−P. Between a and 1, a second zero of G′ exists, hence a zero of G″ lies between those two zeros of G′. The expression G″(x)/x^(s−2) = u(u−1)x^(u−s) − Cs(s−1) increases strictly for x>0. Consequently G″ changes sign exactly once, from negative to positive, after a and before the second zero of G′. It follows that G increases up to a, decreases until the second zero of G′ and increases from there to 1. Since G(a)=G(1)=0, G≤0 throughout [0,1]. Therefore E[F]≤E[P], and E[P] depends only on the measured moments. The distribution on {a,1} with mass w at 1 matches both moments and attains the bound. Convex mixtures of the two extremizers attain every intermediate value.

X=0 and X=1 are mathematical boundary rates (arbitrarily fast decay and zero decay, respectively), not recommended fitted compartments. For a destructive cohort backtest, this is a deterministic envelope for the underlying stock model; it is not a sampling confidence interval. In particular, the empirical group means can land outside it even when some true group means are consistent with the model.
