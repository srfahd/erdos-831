# Erdős 831 · Submission record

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
