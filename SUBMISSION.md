# Erdős 831 · Submission record

## A lower bound from six shared points · phr8fb

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**phr8fb** on 21 December 2026 in the review queue. The confirmation
email gave the same reference. The indicated path if published is
`/submission/phr8fb`. We requested consolidated review with 6zu3bg.
The submission was signed Fahd Afwallah with permission to publish.
The private email field is omitted. All fifteen files matched the public
archive at [the submitted revision](https://github.com/srfahd/erdos-831/tree/1092aba7b0c9fafb96713b3b02df88429e8da0be).
All three PDFs rebuilt byte-for-byte, and all four Python scripts ran successfully.

### Submitted text

**Erdős 831. A lower bound from six shared points**

Please group this partial result with 6zu3bg for one review and publication decision. The present supplement is about the other direction of the problem. The shell upper bound in 6zu3bg stands independently of this supplement. The sharp order of h(n) remains open.

For any n points in the real Euclidean plane, no three collinear and no four concyclic, let $m_R$ count unordered triples with circumradius $R$. Our proposed estimates are
$$
 \sum_R m_R^2\le n^{1132/229+o(1)},\qquad h(n)\ge n^{242/229-o(1)}.
$$
This takes the lower exponent from $79/75$ in our previous work on problem 827 (8nyeek, §4 of thresholds.md) to $242/229=1.056768\ldots$. The result holds under the original hypotheses without assuming a generic projection.

Theorem 1 of comparison.pdf proposes a uniform third-derivative comparison for algebraic graphs sharing six points, with the wall polynomial in five coordinates. The main steps are a path argument in three dependent coordinates, ordering Laurent powers at different scales and controlling the losses of meetings when comparing successive derivatives. In particular §§6–8 explain why at least four meetings remain for the last comparison.

The application in incidence.pdf uses this theorem to cut bounded-degree curves to at most five shared points per pair of pieces at cost $O_\epsilon(N^{5/4+\epsilon})$. Two separate partitions by lower derivatives and a count with eleven marked points per block then give
$$
 I(r,w)\le r^{2/5}w^{19/20}(2+r+w)^{o(1)}
$$
for $r^{4/3}\le w\le r^8$ in the bounded-degree coefficient families of dimension at most eight specified in Theorem 2. Section 5 applies this bound to comparison sextics. For a list of L radii the ordered triangle count is at most $n^{2+108/229+o(1)}\sqrt L$, giving the energy estimate by ranking and the radius bound by Cauchy–Schwarz.

The application uses earlier research from the 827 project. The references in the notes pin those dependencies, especially the previous three-point comparison, coefficient partitions, factor classification and nested motion argument. Those inputs themselves await external review. The two new standard-library Python scripts check sign examples and exponent arithmetic. They do not prove the comparison theorem. The public revision reproduces all three PDFs byte-for-byte and all four experiments ran successfully. The new notes passed internal adversarial AI reviews. We make no claim of independent human validation, formal verification, priority or full resolution.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed, wrote and adversarially reviewed the arguments, searched the literature and GitHub, ran the exact and numerical checks and prepared this submission at Fahd Afwallah's request. No independent human verification is claimed.

### Links submitted

* [incidence.pdf](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/output/pdf/incidence.pdf)
* [comparison.pdf](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/output/pdf/comparison.pdf)
* [incidence.py](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/experiments/incidence.py)
* [comparison.py](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/experiments/comparison.py)
* [RESEARCH.md](https://github.com/srfahd/erdos-831/blob/1092aba7b0c9fafb96713b3b02df88429e8da0be/RESEARCH.md)
* [thresholds.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/thresholds.md)
* [neighbors.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/neighbors.md)
* [cutting.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/cutting.md)
* [triples.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/triples.md)
* [nested.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/nested.md)
* [incidences.md](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/incidences.md)

## A shell bound for distinct circumradii · 6zu3bg

The [submission form](https://erdosproblemaday.com/submit) acknowledged
**6zu3bg** on 21 December 2026 in the review queue. The confirmation
email gave the same reference. The indicated path if published is
`/submission/6zu3bg`. The submission was signed Fahd Afwallah with
permission to publish. The private email field is omitted. All eight
files matched the public archive at [the submitted revision](https://github.com/srfahd/erdos-831/tree/25bb11704a8df38acf5ac66db75cb25be3b15227).
The PDF rebuilt byte-for-byte, and both Python scripts ran successfully.

### Submitted text

**Erdős 831. A shell bound for distinct circumradii**

Partial result for external review. For n points of the real Euclidean plane with no three collinear and no four concyclic, let h(n) be the minimum possible number of distinct circumradii among their unordered triples. The asymptotic order remains open.

With natural logarithms put $L=\log n$, $M=3\sqrt3/2$, $b=\log M$. We propose
$$
 h(n)\le\left(\frac{M\sqrt\pi\, b^{3/4}}{18}+o(1)\right)
 n^2 L^{-3/4}\exp(4\sqrt{bL}).
$$
The identical upper estimate holds for the minimum number of congruence classes of triangles under these restrictions.

SamKorsky's post https://www.erdosproblems.com/forum/thread/831#post-7017 already obtains $4\sqrt b$ as the coefficient of $\sqrt L$ in the logarithmic upper bound for $h(n)/n^2$. The new refinement specifies the smaller term $-\tfrac34\log L+\log C+o(1)$ with $C=0.2471034553\ldots$. The note also credits the projected-sphere construction in Fleischmann et al. (arXiv:2206.04367, Proposition 2.1) and the related lattice arguments of Ranbaixin and Fernando Moreno Ruiz on problem 827.

Sections 1–4 give the proof. A random lattice and a shifted shell with local angular deletions eliminate all collinear triples. The volume of pairs of differences that fit in a ball is asymptotic to two thirds of the bounding ellipsoid volume. We count the feasible pairs modulo twelve symmetries and use generic linear projection.

Sections 5–6 give a separate two-sided comparison. At the specified parameters, the actual generic radius count of the paraboloid lift of the full integer ball has order $n^2 L^{1/4}\exp(4\sqrt{bL})$, even after arbitrary trimming from $m\sim n$ to $n$ points. The resulting factor of order $\log n$ is relative to that construction under generic linear projection. The comparison gives no lower bound for arbitrary point sets.

The upper result is independent of the lower estimate $h(n)\ge n^{79/75-o(1)}$ proposed in §4 of the earlier problem 827 submission 8nyeek. Please assess the present upper result on its own.

The six-page PDF and Markdown contain the proofs. The two Python scripts run with the standard library. The first checks rational circumradii and all relevant determinants on finite instances. The second gives a seeded Monte Carlo consistency check. They are supplementary. The PDF rebuilt byte-for-byte from the public revision. Internal adversarial AI reviews found no remaining objections. No claim of external validation, priority, or solution of the full problem is made.

### AI disclosure

OpenAI Codex (GPT-6) and its agents developed, wrote and adversarially reviewed the arguments, searched the literature and GitHub, ran the exact and numerical checks and prepared this submission at Fahd Afwallah's request. No independent human verification is claimed.

### Links submitted

* [radii.pdf](https://github.com/srfahd/erdos-831/blob/25bb11704a8df38acf5ac66db75cb25be3b15227/output/pdf/radii.pdf)
* [radii.md](https://github.com/srfahd/erdos-831/blob/25bb11704a8df38acf5ac66db75cb25be3b15227/radii.md)
* [exact.py](https://github.com/srfahd/erdos-831/blob/25bb11704a8df38acf5ac66db75cb25be3b15227/experiments/exact.py)
* [volume.py](https://github.com/srfahd/erdos-831/blob/25bb11704a8df38acf5ac66db75cb25be3b15227/experiments/volume.py)
* [RESEARCH.md](https://github.com/srfahd/erdos-831/blob/25bb11704a8df38acf5ac66db75cb25be3b15227/RESEARCH.md)
