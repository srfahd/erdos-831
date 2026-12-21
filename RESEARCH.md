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

## Work in progress

The ordinary integer sphere recovers the leading upper exponent.
To control the next term, use a thicker shell with a random lattice as in
[the 827 project](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/projection.md).
Remove potential middle points using an angular band estimate. The next
step is to compute the volume of the feasible pairs of differences and
audit the optimization, including the cost of those deletions.
