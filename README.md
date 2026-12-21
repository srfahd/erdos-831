# Distinct circumradii in general position

For a set of $n$ points in the real Euclidean plane, assume that no three
are collinear and no four lie on a circle. Count the distinct radii of
the circumcircles of its unordered triples. The minimum over all such
sets is $h(n)$.

[Erdős problem 831](https://erdosproblemaday.com/problem/831) asks for
the growth of $h(n)$. **The order remains open.** See the
[research log](RESEARCH.md) for sources, checks and current work.

**[Partial submissions 6zu3bg and phr8fb](SUBMISSION.md)** were
acknowledged by the form and by email on 21 December 2026. We requested
consolidated review. Both results await external assessment.

## A shell bound for distinct circumradii

[Six-page note](output/pdf/radii.pdf) · [Proof as text](radii.md) ·
[Exact checks](experiments/exact.py) · [Volume experiment](experiments/volume.py)

Set $L=\log n$, $M=3\sqrt3/2$ and $b=\log M$. Our partial upper bound is

$$
 h(n)\le \left(\frac{M\sqrt\pi\,b^{3/4}}{18}+o(1)\right)
 \frac{n^2\exp(4\sqrt{bL})}{L^{3/4}} .
$$

[SamKorsky](https://www.erdosproblems.com/forum/thread/831#post-7017)
already gave the coefficient $4\sqrt b$ of $\sqrt L$ in the exponent.
The new argument controls the smaller terms. Sections 5 and 6 show a
factor of order $\log n$ between this upper estimate and the number
of radii in a generic linear projection of his full lifted lattice
ball at the parameters given there. This comparison still holds after
deleting any $o(m)$ of its $m$ points. It gives no general lower bound.

## A lower bound using six shared points

[Comparison, PDF](output/pdf/comparison.pdf) · [Application, PDF](output/pdf/incidence.pdf) ·
[Comparison, text](comparison.md) · [Application, text](incidence.md)

For every configuration in the question let $m_R$ count unordered
triangles of radius $R$. The proposed estimates are

$$
 \sum_R m_R^2\le n^{1132/229+o(1)},\qquad h(n)\ge n^{242/229-o(1)} .
$$

This changes our [earlier lower exponent](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/thresholds.md)
from $79/75$ to $242/229$. The construction above is independent of
the lower bound. The lower bound builds on our previous research on
problem 827, which itself awaits external review.

The [comparison paper](comparison.md) treats the third derivatives
of two algebraic graphs meeting at six points. The
[application](incidence.md) uses this to cut curves into pieces and
count incidences using two separate partitions. Section 5 applies
the resulting bound to circumradii. Fixed links in the papers identify
the earlier results needed at each step.

Fahd Afwallah · Research developed with OpenAI Codex and its agents.

## Reproduction

The experiments require only standard Python 3. Run from the repository root.

```sh
python3 -B experiments/exact.py
python3 -B experiments/volume.py
python3 -B experiments/comparison.py
python3 -B experiments/incidence.py
```

The first checks finite instances exactly. The second uses a seeded
Monte Carlo sample and floating point to check the scale of the
formulas. The last two test signs, perturbations and exponent
arithmetic in the lower-bound argument. None of the numerical
results is used as a premise of a proof.

With Pandoc 3.15 on the executable path, rebuild the PDF with

```sh
uv run --with typst==0.15.2 --with reportlab==5.1.3 --with pypdf==7.4.2 python build_pdf.py
```
