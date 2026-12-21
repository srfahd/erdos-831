# Distinct circumradii from six shared points

**Fahd Afwallah · 21 December 2026 · Research note for review**

For $n$ points in the real Euclidean plane with no three collinear
and no four concyclic let $m_R$ count unordered triples of circumradius
$R$. Write $\lesssim$ for a bound allowing a factor $n^\epsilon$
for each $\epsilon>0$ with its own constant, or $(2+r+w)^\epsilon$
in incidence statements with parameters $r,w$.

**Theorem 1.** With $h(n)$ as in [Erdős 831](https://erdosproblemaday.com/problem/831),

$$
 \sum_R m_R^2\lesssim n^{6-242/229},\qquad h(n)\gtrsim n^{242/229}.
 \qquad (1)
$$

Here $242/229=1.056768\ldots$ replaces $79/75=1.053333\ldots$ in
[the previous application](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/thresholds.md), denoted by A.
The order of $h(n)$ remains unknown.

Our new geometric input is the **six-point comparison theorem**
(Theorem 1 of the accompanying note *Separating third jets at six
common points*). For a wall of bounded degree, the cuts into pieces
are uniform in the coefficients for any fixed bound on graph degree.
Sharing six points forces a common open chamber or two jets on the wall. We use the
[three-point comparison](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/triples.md),
[cutting argument](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/cutting.md) (C) and
[incidence paper](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/neighbors.md) (I) from the work on Erdős 827.
We give details of the modifications. In particular balancing
curves by the third jet alone would miss a saving coming from
the lower derivatives.

**Theorem 2.** Suppose $r$ and $w$ bound the numbers of distinct
planar points and distinct absolutely irreducible real plane curves
of a fixed bounded degree. Their projective coefficients lie on a
complex variety of bounded degree and dimension at most eight, as
in I. For $r^{4/3}\le w\le r^8$ and $r\ge1$ the incidence count satisfies

$$
 I(r,w)\lesssim r^{2/5}w^{19/20}. \qquad (2)
$$

## 1. Cuts and marks

First we can cut $N$ distinct such curves into
$O_\epsilon(N^{5/4+\epsilon})$ open graph pieces by removing at most
that many points, with at most five common points per pair of pieces.
No coefficient-family restriction is needed for this assertion.

Follow C §§1–2. Rotate and decompose into regular algebraic graphs
as there, and lift each curve to $(x,f,f',f'',f''')$. The extra
derivative is rational by implicit differentiation on the regular
graphs. Thus the lifts are still one-dimensional semialgebraic sets
of uniformly bounded complexity. At a node of size $m>1$, partition
the full corresponding lifts in five dimensions at large fixed
degree $b$ by [Agarwal et al., Proposition 2.5](https://arxiv.org/pdf/1812.10269#page=6).
There are $O(b^5)$ chambers of capacity $O(m/b^4)$ with constants
independent of $b$. The six-point comparison gives $O_b(1)$ cuts
on each full regular branch. Restrict these cuts to incoming pieces.
Two pieces with six common marks cannot separate into different
chambers, or a wall and a chamber.

For graphs identically on the partition wall, apply the wall argument
of C §1 with a strictly positive quartic perturbation $f\pm e q$.
At any fixed argument the four jet evaluations of $q$ have full rank
already on cubics. Thus one may choose the same quartic in the open
cone of positive definite binary quartics dehomogenized on the line,
avoiding finitely many proper equations as in C. For small $e>0$
the perturbed graphs are off the wall except at isolated points.
They have bounded degree by a triangular polynomial automorphism.
Take the interior limits of the cuts of the original and both
perturbations along a common subsequence as $e\downarrow0$, as in C.
Six meetings on two remaining pieces from distinct curves are
isolated. Each gives at least two nearby meetings summed over
the two signs when perturbing the first graph, by the sign-change
and tangency alternatives. One sign thus gives six meetings away
from cuts with the unperturbed second graph, contradicting comparison.
This finishes the wall with bounded additional cuts per branch.
For $\alpha=5/4+\epsilon$ the child sizes satisfy
$\sum_i m_i^\alpha\le C b^5(C'm/b^4)^\alpha\le m^\alpha/2$
for sufficiently large fixed $b$. This proves the claimed total cost.

Take now

$$
 T=(r^8/w)^{1/20},\qquad K=(w/T^4)^{1/8},
 \qquad B=r^2 K^6/T^2.
$$

Our range gives $1\le T\le w^{1/4}$, $1\le K\le w^{1/8}$ and
$r=KT^3$, $B=w$. Apply I §1 with blocks of **eleven** consecutive
marks instead of three, and coefficient leaf capacity $w/K^8=T^4$.
Specifically, first partition the $r$ points in the plane at degree
$O(T)$, remove wall incidences and decompose the curves into open
graphs in the chambers. Use disjoint blocks in horizontal order.
The cost including remainders is $O(r+wT)$. Each block uses all
pairs of its marks. The $O(r/T^2)$ points per chamber give
$O(r^2/T^2)$ distinct pairs. For each block keep its closed subarc
from the first mark through the last.

The coefficient recursion I §1 discards $\lesssim w+B$ blocks
and produces disjoint lists of curves of size at most $T^4$ with
at most $\lesssim B$ used pairs counted separately by list. Its
argument requires disjoint closed subarcs on a curve and boundedly
many chosen pairs per block. The tangent variation ratio there is
strictly monotone in its real or imaginary part over an uncut subarc,
so the rank-two argument applies to every pair of its eleven marks.
The bound $T^3$ used later in I is replaced here by $T^4$.
Our new cuts in each list of $m$ curves cost in total

$$
 \lesssim \sum m^{5/4}\le wT.
$$

Discard every block whose closed subarc touches a cut. Within
a list, **any six marks of a remaining block determine the block**,
since the pieces meet at most five times and blocks on one curve
are disjoint.

## 2. Two independent partitions of the curves

Use I §2 for the first derivatives and the same recursion with C
§§1–2 for the second derivatives. Run the two trees separately in
each list. After $\lesssim wT+B$ discards they have these properties.

* The first tree gives labels such that each used pair determines its
  label within the list. An open terminal label involves at most
  $\lesssim T^2$ curves. The first-derivative wall charges are
  included in the discards, as in I §2.
* The second tree gives labels such that each triple of marks of a
  surviving block determines its label within the list. An open
  terminal label involves at most $\lesssim T$ curves. In a terminal
  on a wall, each triple occurs in at most one surviving block by
  C §1. Keep these blocks for the next count.
* For each tree separately the sum of the curve counts of its
  open terminal labels is $\lesssim wT$.

Indeed use $\lfloor\log_b T\rfloor$ steps at fixed degree $b$,
taking $b$ large for each allowed power loss. For derivative order
$j=1,2$ there are $O(b^{j+2})$ children involving at most
$C b^{-(j+1)}$ times the parent curve count. Over all nodes at depth
$i$ the sum of curve counts is $O((C' b)^i w)$, giving the asserted
bounds with $C,C'$ independent of $b$. Stop singletons early.
At every node take cuts of the full incoming curves, charging
$O_b(1)$ blocks per curve by disjointness. For the second tree this
includes the cuts of the three-point comparison and of C §1 at
a wall. Two blocks sharing three marks stay together by comparison
until termination. For the first tree, I §2 uses ordered slope
sectors and charges the wall cases at bounded cost per pair per
depth. All trees are built before any use of degrees of marked points.
Discarding the union of the exceptions preserves the stated properties
without intersecting the two families of labels in the counts.

## 3. Counting six marks

Take any subset of the surviving blocks and any choice of six marks
in each. Let $U$ count the distinct triples among those sixes, counted
separately by coefficient list. We claim the number of chosen blocks is

$$
 \lesssim wT+T^{1/2} U . \qquad (3)
$$

Group the blocks by second labels. The summed counts of distinct
triples over the labels equal $U$ by uniqueness. The wall labels
therefore cost at most $U$. In each open label form the simple
hypergraph whose edges are the used triples of the chosen sixes.
At a vertex of degree $a$, the other five marks of an incident six
must form a five-clique in the link graph with $a$ edges. There are
$O(a^{5/2})$ such cliques. Indeed the number of closed walks of
length five is at most $(2a)^{5/2}$ by taking the sum of fifth
powers of the adjacency eigenvalues and bounding by the $5/2$
power of their squared sum. Each six determines the block.
Hence vertices of degree at most $T^{1/3}$ cost $O(T^{1/2}U)$
in total. The counts of remaining high-degree vertices sum to
at most $3U/T^{1/3}$.

In an open label with $p$ high-degree vertices and $q$ curves, the
number of chosen blocks with all six vertices high is

$$
 O(q+p q^{5/6}).
$$

For $p\le q^{1/6}$ count at most $p^6$ sixes. For $p\ge q^2$
charge incidences to points and pairs of curves by Bézout. In
between use a planar partition at degree $O(D)$ with
$D=(p^6/q)^{1/11}$, so $1\le D\le q$. The curves dividing the
wall polynomial give $O(p+D^2)$ incidences. On other curves at
most $O(qD)$ selected subarcs touch the wall. The blocks left
are in single chambers with $O(p/D^2)$ vertices each, so six-set
uniqueness gives $O(p^6/D^{10})$ blocks. The sum is
$O(p+p^{6/11}q^{10/11})=O(p q^{5/6})$ in this range. Using
$q\lesssim T$ and summing proves (3).

## 4. Using the pairs

In each first label use the simple graph of all pairs within the
eleven-mark blocks. Write $B_0\lesssim B$ for the sum of the edge
counts over labels. Put $M=T^{1/2}$. If at least six marks have
degree at most $M$, choose six of them. The triples used by these
choices are at most $O(M B_0)$, by summing neighbor pairs at
low-degree vertices. Equation (3) bounds these blocks by
$\lesssim wT+T B_0$.

Otherwise choose six marks of degree above $M$. The counts $p$ of
high-degree vertices in the first labels sum to at most $2B_0/M$.
Work in one such label with $q\lesssim T^2$ curves. When $p>T^{7/2}$
the cost is $O(p+q^2)\lesssim pT^{3/2}$ by charging incidences
to points and curve pairs. In the remaining labels use the planar
partition of these vertices at degree $O(D)$ where

$$
 D=\max\{1,(p^3 T^{-3/2})^{1/5}\}\le T^2.
$$

The wall cost is again $O(qD+p+D^2)\lesssim q+pT^{3/2}$.
For $D>1$ use $p>T^{1/2}$ and $T^2D=p^{3/5}T^{17/10}\le pT^{3/2}$.
The chosen sixes left in this label use at most $O(p^3/D^4)$
distinct triples by the point capacities of the chambers. Apply
(3) **once**, to all the remaining choices together. The sum
of the local triple counts bounds the required $U$ from above,
and $T^{1/2}p^3/D^4\le pT^{3/2}$ by the same inequalities.
The total cost is therefore

$$
 \lesssim wT+T^{3/2} B_0/M \lesssim wT .
$$

Together with the initial losses this gives
$I(r,w)\lesssim r+wT\lesssim r^{2/5}w^{19/20}$, proving (2).

## 5. Application to circumradii

Use the grouping and comparison curves of A §§1–3, with

$$
 d=72/229,\quad D=\lceil n^d\rceil,\quad S=D^{1/3},\quad
 W=n^4/D^4,\quad u_0=n^{59/229}.
$$

We summarize exactly which estimates are needed. For a list of
$L\ge D$ radii, remove at most $\lesssim n^2D^2$ ordered triangles
and group the rest into $\lesssim n L D^3$ classes by pivot,
partition leaves of the ordered base, radius and orientation as
in A §1 and [the nested partition argument](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/nested.md) §§2–5.
The sum of squared sizes costs $O(n^3)$ for comparisons sharing
a base point. Other comparisons use $\lesssim W$ ordered quadruples
of anchors and count pivots on the same degree-six loci as in A.
The grouping and motion estimates hold at this $D$ and $S$ before
the incidence bound is applied.

**Lower degrees.** Follow A §2 with its original incidence theorem I.
The components with fewer than $u_0$ pivots cost
$\lesssim W u_0\lesssim n^3$. For dyadic populations $u\ge u_0$
the [component classification](https://github.com/srfahd/erdos-827/blob/24fa5f07db7bd5513108485e98fcbe7063153bac/incidences.md) and A §2 give
coefficient dimension and multiplicity exponent $(s,j)$ among
$(7,0),(6,1),(5,2)$. I bounds the distinct component count by

$$
 \lesssim n/u+n^2/u^3+n^3/u^{11/2}
                  +n^s/u^{(17s-18)/6}.
$$

After multiplication by $u^{1+j}$ the first three terms still cost
$\lesssim n^3$, and the last gives an exponent at most

$$
 s-\left((17s-18)/6-1-j\right)\frac{59}{229}
 \in\left\{\frac{4013}{1374},\frac{666}{229},\frac{3979}{1374}\right\},
$$

each strictly below three.

**Sextics.** The absolutely irreducible sextics have bounded
multiplicity and coefficient dimension at most eight as in A §3.
For horizontal overlaps the curve bound is $\lesssim W/D$ with
exponent $556/229$, so (2) costs $\lesssim n^3$.
For the other comparisons use A §3 down to the application of
incidences. For each schedule its labels number $\lesssim H^7$,
the pivot bound per label is $\lesssim n/H$, and the total curve
weight over labels is $\lesssim WE$, where

$$
 H=P'2^{-u},\qquad E=2^{-u/2}(P'/S)^{1/6},\qquad 1\le H\le P'\le S.
$$

Here $u$ is now the nonnegative sum of the loss indices. Pad each
weight bound to at least $WE/H^7\ge W/S^7$, retaining the same
estimate on their sum. Fractional weights of bounded individual
size are handled by counting the curves of largest incidence
counts up to rounded mass with a constant multiplier, just as in A.
The curve bounds have exponents between $460/229$ and $628/229$
up to arbitrarily small losses. The pivot bounds have exponents
between $205/229$ and one. These lie strictly inside the range
of (2). Hölder over labels gives

$$
 \begin{aligned}
 \text{cost}
 &\lesssim n^{2/5} W^{19/20} H^{-1/20} E^{19/20}\\
 &= n^{2/5} W^{19/20} S^{-1/20}
       2^{-17u/40}(P'/S)^{13/120}\lesssim n^3,
 \end{aligned}
$$

since $2/5+(4-4d)19/20-d/60=3$. The exceptional pivots and
$n^{o(1)}$ schedules cost the same as in A. This proves an
$\lesssim n^3$ bound for the squared group count.

**Conclusion.** Cauchy–Schwarz bounds the ordered triangles on
the list by $\lesssim n^2D^2+n^2D^{3/2}\sqrt L\lesssim n^2D^{3/2}\sqrt L$.
For smaller lists the bound follows from $O(n^2L)$ since a fixed
pair and radius allow at most two circles and each allows at most
one other point. Applying this bound to the $i$ largest multiplicities
gives $m_{(i)}\lesssim n^2D^{3/2}/\sqrt i$. Summing squares and using
$4+3d=6-242/229$ gives the energy in (1). The distinct radius bound
follows by Cauchy–Schwarz and $\sum_R m_R=\binom n3$.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
checked this note at Fahd Afwallah's request. The comparison theorem,
its predecessors and this argument await external review.
