# Distinct circumradii in general position

For a set of $n$ points in the real Euclidean plane, assume that no three
are collinear and no four lie on a circle. Count the distinct radii of
the circumcircles of its unordered triples. The minimum over all such
sets is $h(n)$.

[Erdős problem 831](https://erdosproblemaday.com/problem/831) asks for
the growth of $h(n)$. **The order remains open.** See the
[research log](RESEARCH.md) for sources, checks and current work.

This project reuses [the earlier triangle multiplicity estimate](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/thresholds.md)
from the work on Erdős 827. Its proposed lower bound for this problem
is $h(n)\ge n^{79/75-o(1)}$. That argument awaits external review.

Fahd Afwallah · Research developed with OpenAI Codex and its agents.
