# Erdős 831 · Research log

## 21 December 2026 · Starting point

[Problem of the day](https://erdosproblemaday.com/problem/831) and
[the catalogue](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml)
list this problem as open. We take the full target to be matching
bounds for the [original question](https://www.erdosproblems.com/831)
under both restrictions in the README.

* [Fleischmann et al., Proposition 2.1](https://arxiv.org/pdf/2206.04367#page=2)
  count congruence classes using lattice points on a sphere and projection.
  Their construction also bounds the number of radii.
* [SamKorsky, 16 June 2026](https://www.erdosproblems.com/forum/thread/831#post-7017)
  ([archived text](https://github.com/erichou1/erdos-open-problems/blob/4b4ec96f1c81492af02f814c65825a5106e0af60/forum_threads/831.json))
  uses a Euclidean ball with a paraboloid lift and obtains
  $\log(h(n)/n^2)\le(4\sqrt{\log(3\sqrt3/2)}+o(1))\sqrt{\log n}$.
  We checked the full post. Recovering that constant is insufficient
  to claim an improvement. Its unspecified remainder permits savings
  by powers of the logarithm.
* [Vander Galien, growth section](https://github.com/CraigVG/erdos-831-general-position-circles/blob/a4b95dc983c282a2bddf2a63a685a5a67eb6a6bc/note.tex#L671-L736)
  discusses a limitation of counting translation classes. His version
  with a box omits the optimized ball constant. The
  [examples of sallerk](https://github.com/sallerk/erdos-notes/tree/main/p831)
  and the [formal five-point variant](https://github.com/google-deepmind/formal-conjectures/commit/477aa813a552b697c2643eaec02bcf46c18aa402)
  address small cardinalities. We have no dependency on those computations.
  GitHub searches included “Erdos 831” and “circumradii” with “erdos”.
  They cannot establish priority or exclude all other work.
* Our [earlier application, §4](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/thresholds.md)
  gives $\sum_R m_R^2\le n^{6-79/75+o(1)}$ for the triangle counts by
  radius. Cauchy–Schwarz with $\sum_R m_R=\binom n3$ yields the lower
  bound in the README. This uses the earlier incidence results, currently
  awaiting review, and is logically separate from the construction here.

## 21 December 2026 · Construction and attempts

The ordinary integer sphere recovers the leading upper exponent.
To control the next term, use a thicker shell with a random lattice as in
[the 827 project](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/projection.md).
The shortest vector alone is unnecessarily restrictive. Instead we
remove possible middle points locally in narrow angular bands and audit the optimization, including the cost of those deletions.

The [proof](radii.md) gives the upper estimate in the README. An
ellipsoid first bounds the possible differences. It overcounts by a
factor tending to $3/2$. Computing the minimal enclosing radius on
the Frobenius sphere recovers the factor $2/3$. An initial plan to
count all height differences independently for the paraboloid lost
a factor of order $d^2$. The available squared-norm deficit fixes
the upper estimate. A congruence count using four coordinates gives
the matching lower estimate for that construction. A common random
rounding shift proves stability after arbitrary deletions of a
vanishing fraction of the points.

Four independent adversarial reviews of the upper-bound work covered
§§1–4, two reviews of §§1–5, and a final review of §§1–6. We clarified
the three centered columns in §2, the meaning of generic projection,
the domain of the comparison and the explicit choice $c=1/32$.
The reviews found no outstanding mathematical objection to (1), (4)
or §6. They were internal AI reviews. Priority and correctness remain
subject to external assessment.

### Reproducible checks

* [Exact arithmetic](experiments/exact.py) checked all 24,804 triples
  and 316,251 quadruples on a projection of 54 shell survivors.
  Its 22,552 signed translation classes were in bijection with the
  squared radii. The lifted 33-point ball gave 3,670 and its trimmed
  31-point subset gave 2,969. The examples test the proof mechanics.
  None is claimed to minimize the radius count.
* [Volume experiment](experiments/volume.py) at dimension 1,024 gave
  0.666571 with an estimated standard error of 0.001181 over 40,000
  samples. The limiting value $2/3$ follows from the proof. The
  computed volume guarantee at dimension 32 is below one after
  normalization by $n$. The slack calculation applies asymptotically.

## Remaining obstacle and next step

The lower exponent $79/75$ and upper exponent $2$ still differ.
Translation classes can merge in exceptional projections. Our
construction gives no control over such mergers for arbitrary planar
sets. A separate line of work attempts to use comparisons at seven
meetings of algebraic curves to improve the previous incidence bound.
The first task is to verify the third derivative comparison under
incompatible local scales. No such improvement is used in this paper.

## 21 December 2026 · Lower bound after the first submission

The upper result was submitted as [6zu3bg](SUBMISSION.md).
The [comparison proof](comparison.md) and
[incidence application](incidence.md) now give a proposed lower
exponent $242/229$ using the [earlier machinery](https://github.com/srfahd/erdos-827/tree/24fa5f07db7bd5513108485e98fcbe7063153bac).
The applications of the [Agarwal et al. partition](https://arxiv.org/pdf/1812.10269#page=6)
use the one-dimensional case of Proposition 2.5 in dimensions 3–5.
The open-piece convention follows the
[earlier literature on cutting curves](https://arxiv.org/abs/1604.07877).
Additional GitHub commit searches for “third jets” with “incidences”
and “circumradii” with “242/229” found no matching alternative proof.

### Failed approaches and repairs

* Starting with four meetings leaves no allowance for shortening the
  interval after a residual comparison. The first replacement used
  seven. The two stages cannot both discard meetings, so six suffice.
  If one varying profile forced a discard at the first stage, its
  graph has additive scale on the retained interval and the next
  stage cannot discard again.
* An early draft asserted that relatively constant coefficients have
  representatives in either individual field. This need not hold on
  additive scales. Section 6 uses only the individual fields of graphs
  with multiplicative scales. The gap argument in §1 also rules out a
  new close field center on shortening the interval.
* The path argument now explicitly uses the real closure of $A(x)$.
  The analytic compactness argument bounds the total degree of a
  polynomial relation. A bound on the degree of the field extension
  alone would allow arbitrary powers of the argument.
* The two partitions count pairs and triples separately. Intersecting
  their terminal labels without a multiplicity estimate would lose
  the required saving. The proof uses the actual sum $B_0$ when
  counting neighbors, keeping small power losses separate.

Three independent adversarial reviews of the final six-point proof
included separate scrutiny of distinct scales, the common-scale
analytic limits and the joint application. An additional reviewer
checked the incidence argument assuming the comparison theorem.
The qualifications above are incorporated. These were AI reviews,
with no open objection recorded. The result requires external review,
including the earlier geometric inputs.

[Sign and perturbation tests](experiments/comparison.py) cover 1,458
perturbations, 30,030 alternation cases and 22,201 differential
inequalities. [Rational arithmetic](experiments/incidence.py) checks
the piecewise affine balances, the smaller components and 5,151 motion
parameters. None verifies the compactness or partition arguments.

The [lower-bound supplement phr8fb](SUBMISSION.md) was acknowledged
by the form and email. We asked for one review with 6zu3bg. Both
results remain in the queue. No new GPU was needed for these proofs
or experiments.

### Current obstacle and next step

The new lower exponent is about $1.05677$. Even at unit cost per
comparison the present group count involves the factor $D^3$ for a
planar partition of degree $D$. Paying separately for the roughly
$n^4/D^4$ comparisons at a budget of $n^3$ would still require
$D\gtrsim n^{1/4}$, yielding at most $5/4$ for the lower exponent by
this balance. This is a limitation of that accounting, not an upper
bound on the truth. A next step is to bound the number of anchor
quadruples admitting even one pivot, using the common list of radii
before counting incidences with the comparison curves.
