# A shell bound for distinct circumradii

**Fahd Afwallah · 21 December 2026 · Research note for review**

Let $h(n)$ be the minimum number of distinct circumradii of triangles
on $n$ points of the real Euclidean plane, with no three points on
a line and no four on a circle. Use natural logarithms and put

$$
 L=\log n,\qquad M=\frac{3\sqrt3}{2},\qquad b=\log M .
$$

**Theorem.** As $n\to\infty$,

$$
 h(n)\le (C+o(1))\,\frac{n^2}{L^{3/4}}\exp(4\sqrt{bL}),
 \qquad C=\frac{M\sqrt\pi\, b^{3/4}}{18}=0.24710345\ldots . \qquad (1)
$$

The same bound holds for the minimum number of congruence classes
of triangles under these restrictions. This is a partial result for
[Erdős 831](https://erdosproblemaday.com/problem/831). The order of
$h(n)$ is open.

[Fleischmann et al., Proposition 2.1](https://arxiv.org/pdf/2206.04367#page=2)
used a lattice sphere and projection for congruent triangles.
[SamKorsky](https://www.erdosproblems.com/forum/thread/831#post-7017)
obtained $n^2\exp((4\sqrt b+o(1))\sqrt L)$ for radii with a
paraboloid over a ball. We retain his leading exponential coefficient.
The refinement is the term $-\tfrac34\log L+\log C+o(1)$ in the
logarithmic upper bound. The shell and random lattice build on
[Ranbaixin](https://github.com/Ranbaixin/distinct-circumradii-lower-bound/blob/5fe4bea576d09f87afb7f7a8319f263b048c546f/PAPER.md)
and [Fernando Moreno Ruiz](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex)
on the related problem 827. We remove possible middle points locally
and compute the asymptotic volume of the feasible pairs of differences.

## 1. Counting pairs up to symmetry

For compact $K\subset\mathbb R^d$ define

$$
 D(K)=\{(y-x,z-x):x,y,z\in K\}.
$$

Write $B_d$ for the closed unit ball, $V_d$ for its volume, and
$D_d=D(B_d)$. For a lattice $\Lambda$ let $N(\Lambda,R)$ count
linearly independent pairs $(u,v)\in\Lambda^2\cap R D_d$.

Suppose $S$ consists of $n$ points of a translate of $\Lambda$
in $R B_d$, with no three collinear. Then $h(n)\le N(\Lambda,R)/12$.
Throughout, generic projection means a linear map to the plane outside a finite union of proper algebraic subsets of the space of all such maps. It is injective on $S$, preserves
noncollinearity and avoids all concyclic quadruples. These are finitely
many polynomial exclusions. For the last one, four affinely independent
points can be prescribed arbitrary images up to translation. For a
coplanar quadruple with affine coordinates $0,e_1,e_2,(a,c)$ we have
$ac\ne0$. Concyclicity for a map inducing the Gram matrix $G$ on
this plane would give

$$
 a(a-1)G_{11}+2acG_{12}+c(c-1)G_{22}=0 .
$$

This cannot hold for all positive definite $G$.

Permuting $0,u,v$ and rebasing at the first point, with optional
simultaneous negation, acts freely on independent pairs. A finite
set has no nonzero translation period and a noncollinear triangle
has no central symmetry. These twelve pairs belong to the same
counting region by symmetry of the ball. All realized members of
an orbit project to congruent triangles, even if some of the pairs
are absent from the source set. This proves the claimed bound.

## 2. Volume of the difference body

We use the asymptotic formula

$$
 |D_d|=\left(\frac23+o(1)\right)\sqrt{\frac{\pi d}{2}}\, M^d V_d^2 .
 \qquad (2)
$$

Let $W$ be a $3\times2$ matrix with orthonormal columns spanning
the plane perpendicular to $(1,1,1)$. Write the three points after
centering at their centroid as the columns of $TW^\top$, where
$T\in\mathbb R^{d\times2}$. The linear change from $T$ to the two
differences has absolute determinant $3^{d/2}$. Indeed the two
coefficient vectors $W^\top(e_j-e_1)$ for $j=2,3$ have Gram matrix
with diagonal 2 and off-diagonal 1.

On the unit Frobenius sphere for $T$ let $\rho$ denote the radius
of the smallest enclosing ball of the columns of $TW^\top$. Then
$3\rho^2\ge1$ since the centroid minimizes the sum of squared
distances and this minimum is one. Polar integration gives

$$
 |D_d|=3^{3d/2} V_{2d}\,\mathbb E (3\rho^2)^{-d},
$$

where the expectation is for uniform $T$ on that sphere.

Write

$$
 T^\top T=\frac12\begin{pmatrix}1+x&y\\y&1-x\end{pmatrix},
 \qquad q=(x,y),\quad r=|q|.
$$

The three squared sides are $1+n_j\cdot q$ with unit vectors $n_j$
spaced at angles $2\pi/3$. In fact the three side vectors before
applying $T$ have length $\sqrt2$ and their arguments are doubled
in the quadratic form. For $r$ small the triangle is acute. Its
smallest enclosing disk is its circumdisk, since the circumcenter
is a convex combination of the vertices and hence minimizes the
corresponding weighted mean square distance. Four times the
squared area is $3\det(T^\top T)$. Consequently

$$
 3\rho^2=\frac{\prod_{j=1}^3(1+n_j\cdot q)}{1-r^2}
         =1+\tfrac14 r^2+O(r^3).
$$

For the expansion use $\sum n_j=0$ and $\sum n_j n_j^\top=3I/2$.
To sample $T$, normalize a matrix of independent standard normal
entries with rows $(g_i,h_i)$. Then $q$ is the sum of the vectors
$((g_i^2-h_i^2)/2,g_i h_i)$ divided by $\sum_i(g_i^2+h_i^2)/2$.
The vectors have mean zero and covariance $I$, so $\sqrt d\,q$
converges in law to a standard bivariate normal $Z$. In particular
$d r^3$ tends to zero in probability, and
$d\log(3\rho^2)$ converges in law to $|Z|^2/4$. Since the integrand
in the volume formula is bounded by one, the expectation tends to
$\mathbb E\exp(-|Z|^2/4)=2/3$. Finally Stirling's formula gives
$V_{2d}/V_d^2\sim 2^{-d}\sqrt{\pi d/2}$, proving (2).

## 3. A thick shell with local deletions

Take $d$ a nearest integer to $1+2\sqrt{L/b}$ and put

$$
 \begin{aligned}
 w&=V_d^{-1/d},\qquad \kappa=d-2+2/(d+1)=d(d-1)/(d+1),\\
 X&=\left(\frac{2n}{d}(1+d^{-1/4})\right)^{1/\kappa},
 \qquad R=wX,\qquad t=w(X/d^2)^{1/(d+1)} .
 \end{aligned}
$$

Here $\log X\sim bd/4$, so $t/w$ stays bounded and $t/R$
decays exponentially. Use the shell

$$
 A=\{y:R^2-t^2\le |y|^2\le R^2\}.
$$

For a lattice $\Lambda$, remove the set $F_\Lambda$ of $y\in A$
such that for some $v\in\Lambda$,

$$
 0<|v|\le t,\qquad |y\cdot v|\le t^2 .
$$

In any translate of the lattice the survivors have no three collinear.
Indeed write such a triple in the shell as $y-iv,y,y+jv$ with $v$
a primitive lattice vector and $i,j$ positive integers. The convex
combination of endpoint squared norms with weights $j/(i+j),i/(i+j)$
is $|y|^2+ij|v|^2$, so $ij|v|^2\le t^2$. The first endpoint gives
$2|y\cdot v|\le t^2/i+i|v|^2\le 2t^2$. Thus the middle point was removed.

For a fixed nonzero $v$ the fraction of $A$ in this band is at most

$$
 f(v)=\min\left(1,\frac{C_1\sqrt d\,t^2}{R|v|}\right)
$$

for an absolute $C_1$. Condition on the radius, which is at least
$R/2$ for large $d$. The first coordinate of a uniform unit vector
has density proportional to $(1-s^2)^{(d-3)/2}$ on $[-1,1]$, with
maximum $O(\sqrt d)$ by integration over $|s|\le1/\sqrt d$.
Consequently

$$
 \int_{0<|v|\le t} f(v)\,dv
 \ll \frac{\sqrt d\,V_d\,t^{d+1}}{R}
 =\frac{\sqrt d}{X}(t/w)^{d+1}=d^{-3/2}. \qquad (3)
$$

### Simultaneous lattice selection

For fixed $n$ and $d>2$, take primes $p\to\infty$ and a uniform
nonzero $a\in\mathbb F_p^d$. Use the covolume-one lattice

$$
 \Lambda=p^{-1/d}\{z\in\mathbb Z^d:a\cdot z=0\bmod p\}.
$$

In a fixed bounded region each nonzero mesh point corresponds to
a nonzero vector modulo $p$ for all large $p$. Each independent
pair remains independent modulo $p$, since a nonzero minor of the
integer pair has absolute value $O_{n,d}(p^{2/d})<p$. The probability
of inclusion for a tuple of rank $j=1,2$ is
$(p^{d-j}-1)/(p^d-1)\le p^{-j}$. Hence the union bound and Riemann
sums give

$$
 \limsup_{p\to\infty}\mathbb E\frac{|F_\Lambda|}{|A|}
 \ll d^{-3/2},\qquad
 \limsup_{p\to\infty}\mathbb E N(\Lambda,R)
 \le R^{2d}|D_d|.
$$

The first estimate uses (3). For the second, bound the mesh count of
independent pairs by that of all pairs after applying the probability
bound. The body $D_d$ is compact and convex with interior, hence has
boundary of measure zero.

Choose a sufficiently large prime for each $n$, allowing an extra
$d^{-2}$ in the first estimate and a factor $1+1/d$ in the second.
By Markov's inequality all but an $O(1/d)$ fraction of the lattices
lose at most $d^{-1/2}$ of the shell. Averaging over the good choices
gives one with

$$
 N(\Lambda,R)\le (1+o(1)) R^{2d}|D_d| .
$$

Averaging a shift of this lattice over a fundamental cell gives
expected survivor count $|A\setminus F_\Lambda|$, by tiling and
covolume one. This is at least

$$
 \begin{aligned}
 (1-d^{-1/2})|A|
 &= (1-d^{-1/2})(1+O(dt^2/R^2))\,\frac d2 X^\kappa d^{-4/(d+1)}\\
 &\ge n
 \end{aligned}
$$

eventually, by expansion of $1-(1-t^2/R^2)^{d/2}$ and the slack
$d^{-1/4}$ in $X^\kappa$. Keep any $n$ survivors of a suitable shift.

## 4. Optimization

Sections 1–3 give

$$
 \begin{aligned}
 h(n)&\le(1+o(1))\frac{\sqrt{\pi/2}}{18}\sqrt d\, M^d X^{2d}\\
 &=(1+o(1))\frac{2\sqrt{\pi/2}}9\,d^{-3/2} n^2
             \exp\left(bd+\frac{4L}{d-1}\right).
 \end{aligned}
$$

Indeed $2d/\kappa=2+4/(d-1)$ and $(2/d)^{4/(d-1)}\to1$.
For $s=d-1$ and $s_0=2\sqrt{L/b}$ the exponent is
$4\sqrt{bL}+b+b(s-s_0)^2/s$. Rounding thus costs $o(1)$ in the
exponent. Since $d^{-3/2}\sim (b/4)^{3/4}L^{-3/4}$, this gives (1).
The count in §1 proves the assertion about congruence classes as well.

## 5. How many radii does the paraboloid give?

Here we compare with the **full** lattice ball in SamKorsky's
construction, under generic linear projection. For $d\to\infty$ and
$\log H=\Theta(d)$, let

$$
 S_H=\{(x,|x|^2):x\in\mathbb Z^d,\ |x|\le H\},\qquad m=|S_H|.
$$

**Proposition.** The number of distinct radii in a generic projection
of $S_H$ to the plane is

$$
 \asymp \sqrt d\, M^d m^2\,\frac{H^4}{d^2}. \qquad (4)
$$

In particular for $d=2\sqrt{L/b}+O(1)$ and
$H=(1+d^{-2})(n/V_d)^{1/d}$ we have $m\ge n$, $m\sim n$, and (4)
has order $n^2 L^{1/4}\exp(4\sqrt{bL})$. Thus (1) saves a factor
of order $\log n$ compared with the actual generic count on that
lift, even for **every** $n$-point subset at these parameters by §6.
This comparison does not address exceptional projections. It supplies
no lower bound for $h(n)$.

### What generic projection preserves

Strict convexity of $|x|^2$ excludes collinear triples on the lift.
More generally, on any fixed finite set without collinear triples,
a generic projection identifies two circumradii precisely when the
triples agree up to translation and possible simultaneous negation.
See also [Moreno Ruiz](https://github.com/f3rnandomoreno/erdos-827-distinct-circumradii/blob/1cb87c4ea5cb0612ab1cfc87f582593e088e9c3c/circumradii.tex).
Here is a direct proof. With row variables $a,b'$ for the map $T$,
put $q_z=(a\cdot z)^2+(b'\cdot z)^2$. Four times the squared
radius for offsets $u,v$ is

$$
 \frac{q_u q_v q_{u-v}}{\det(Tu,Tv)^2}.
$$

Over the reals $q_z$ for $z\ne0$ is irreducible, being a sum of
squares of two independent linear forms. It cannot divide the nonzero
determinant, which has degree one in $a$. Two such factors are
associates precisely for parallel directions. An identity of rational
functions forces the same three directions by unique factorization.
After relabeling, the two offsets and their difference are respectively
parallel to their counterparts. Independence forces a common scalar,
which has absolute value one by the identity. Exclude the finitely
many proper polynomial zero sets of all remaining comparisons, along
with those of §1. Each radius thus accounts for at most twelve
realized ordered pairs of offsets.

### Upper estimate

Set $Q(u,v)=|u|^2+|v|^2+|u-v|^2$. For the base points $x,x+u,x+v$
the sum of the three squared norms equals
$Q(u,v)/3+3|x+(u+v)/3|^2$. Thus each nonnegative deficit from $H^2$
is at most $3H^2-Q(u,v)/3$. Both additional coordinates in the two
lifted differences are integers of absolute value at most this bound.

Put $s=\sqrt{Q(u,v)}/3$ and $E=\{(u,v):s\le1\}$.
Then $|E|=3^{3d/2} V_{2d}$ by the determinant $3^d$ of $Q$.
Over integer pairs with $s\le H$ we need to sum
$O((1+H^2-s^2)^2)$. On a unit cube centered at such a pair the
norm $s$ changes by at most $\sqrt d$. Hence the sum is bounded by
a constant times

$$
 \int_{s\le J}(1+J^2-s^2)^2\,du\,dv
 = |E| J^{2d}\left(1+\frac{2J^2}{d+1}
                   +\frac{2J^4}{(d+1)(d+2)}\right),
 \qquad J=H+\sqrt d,
$$

by radial integration. Indeed $J^2-(s+\sqrt d)^2\ge H^2-s^2$ for
$s\le H$. Unit cube comparison also gives
$V_d(H-\sqrt d)^d\le m\le V_d(H+\sqrt d)^d$.
Thus $m\sim V_d H^d$ and $J^{2d}\sim H^{2d}$. This proves the upper
estimate by Stirling's formula.

### A four-coordinate count

We need $\gg A^8$ ordered pairs of integer vectors
$U,V\in[-A,A]^4$ for which

$$
 z\longmapsto (z\cdot U,z\cdot V),\qquad
 z\in\{0,\ldots,\lfloor cA\rfloor\}^4,
$$

is injective for an absolute $c>0$ and all large integers $A$.
A collision yields a primitive common perpendicular integer vector
$w$ of maximum coordinate magnitude $j$ with $1\le j\le cA$.
For each such $w$ there are $O(A^3/j)$ choices of $U$. Indeed,
eliminate a coordinate where $|w_i|=j$. The other three coordinates
satisfy one congruence modulo $j$ with exactly $j^2$ residue triples
by primitivity. Each triple has $O((A/j)^3)$ representatives if
$c\le1$, and the eliminated coordinate is determined. Likewise for
$V$. There are $O(j^3)$ possible $w$ at this height. Summing gives
$O(c^2 A^8)$ bad pairs, as required on fixing a small enough $c$. Explicitly one may take $c=1/32$. Indeed there are at most $80j^3$ choices of $w$ and $27A^3/j$ choices for each of $U,V$, giving at most $58320 c^2 A^8$ bad pairs among $(2A+1)^8$.

### Lower estimate

Let $k=d-4$, $H'=H\sqrt{1-1/d}$ and
$A=\lfloor H/(10\sqrt d)\rfloor$. Use each integer pair
$(u',v')\in (H'-\sqrt d)D_k$. The number of these pairs is at least

$$
 (H'-2\sqrt d)^{2k}|D_k|\gg H^{2k}\sqrt k\,M^k V_k^2.
$$

Indeed $D_k$ is convex and contains the unit ball in $2k$ dimensions,
so rounding the smaller body to the nearest integer vectors suffices.
Use (2) and $(H'/H)^{2k}\to e^{-1}$. Choose a witness $x'$ so that
$x',x'+u',x'+v'$ lie in the $k$-ball of radius $H'-\sqrt d$ and
round $x'$ to a lattice point $x_0$. All three norms are now at most
$H'$.

Append the four coordinates $z,z+U,z+V$, respectively, using the
good pairs and the domain just constructed. Each appended vector
has squared norm at most $16 A^2\le H^2/d$. Thus all three points
lie in the original ball. They are distinct since a zero or repeated
vector among $U,V$ would give only $O(A^2)$ possible images of $z$,
contradicting injectivity for large $A$.

The two base differences recover $u',v',U,V$. With those fixed, the
two extra height differences vary by twice the dot products just
counted, plus constants. This gives $\gg A^{12}$ distinct lifted
pairs for each $(u',v')$. Dividing by at most twelve for the generic
radius count gives the lower estimate in (4), since

$$
 H^{2k}\sqrt k\, M^k V_k^2 A^{12}
 \asymp H^{2d}\sqrt d\,M^d V_d^2 H^4/d^2
$$

by $V_{d-4}/V_d=d(d-2)/(4\pi^2)$. Finally, for the asserted choice
of $H$, the cube bounds give $m\ge n$ eventually and $m\sim n$,
while $H^4/d^2\asymp\exp(4L/d)$ by Stirling. This proves the
comparison.

Retuning the parameters of the full lift cannot improve this order
within the regime $\log H=\Theta(d)$, $m\ge n$. Indeed $L\le\log m=O(d^2)$
gives $\sqrt d\gg L^{1/4}$. Also $H^4/d^2\gg\exp(4L/d)$ by the
cube bounds and Stirling. Use $bd+4L/d\ge4\sqrt{bL}$ in (4).

## 6. Stability under deleting points

**Proposition.** Estimate (4) holds for a generic projection of
every subset of $S_H$ obtained by deleting $o(m)$ points, uniformly
as the deleted fraction tends to zero. In particular one may trim
the lift to exactly $n$ points at the parameters following (4).

Only the lower estimate needs proof. We randomize the witnesses in
§5 so that each vertex has point masses $O(1/m)$, while keeping
the probability of any given ordered pair of lifted offsets small.

Keep $k,H',A$ from §5 and set $P=H'-\sqrt k$. Choose $(u,v)$
uniformly from the part of $P D_k$ where the triangle with offsets
$u,v$ is acute. This part has volume $(1-o(1))P^{2k}|D_k|$.
Indeed in the polar calculation of §2 the probability of nonacute
shape on the Frobenius sphere tends to zero, its weight is at most
one, and the mean weight tends to $2/3$.

Choose $x$ so the circumcenter of $x,x+u,x+v$ is the origin in
their affine plane. Each vertex is rotationally invariant, with
length the enclosing radius. By homogeneity, the probability this
length is at most $s$ equals $(s/P)^{2k}$ for $0\le s\le P$. Thus
each vertex has density at most $2/(V_k P^k)$ by comparison with
the radial density of a uniform ball point.

Choose an independent uniform vector $\eta\in[0,1)^k$. Round each
vertex $y$ to $\lfloor y+\eta\rfloor$ coordinatewise. Each new norm
is at most $H'$ and, for fixed $\eta$, the mass at any one lattice
point is bounded by $2/(V_k P^k)$ by the unit volume of its preimage.
The rounded offsets are
$\lfloor u+\theta\rfloor,\lfloor v+\theta\rfloor$ with
$\theta=\{x+\eta\}$ the vector of fractional parts. Conditional on
$(u,v)$ this $\theta$ is uniform, so it is independent of $(u,v)$.
For fixed $\theta$ a pair of integer offsets has preimage of volume
at most one. Thus any one rounded pair has probability
$O(1/(P^{2k}|D_k|))$.

Append the last four coordinates as in §5 using a uniform good pair
$(U,V)$ and a uniform $z$ in the stated box, all independent of the
continuous data and shift, with $z$ independent of the pair. Even
given $U,V$, each appended vertex has point masses $O(A^{-4})$.
Therefore every lifted vertex has point masses
$O((V_kP^k A^4)^{-1})=O(1/m)$ since $(P/H)^k\to e^{-1/2}$ and
$V_k/V_d\asymp d^2$. The probability that any vertex was deleted is
$o(1)$.

Finally a prescribed ordered pair of lifted offsets fixes the rounded
offsets. Conditional on the entire rounded base triple it also
specifies $U,V$ and at most one $z$ by the injectivity in §5.
This costs a further factor $O(A^{-12})$. Thus the surviving triples
realize $\gg P^{2k}|D_k|A^{12}$ ordered pairs of offsets. Applying the
same twelvefold bound and volume calculation as in §5 proves the assertion.

**Disclosure.** OpenAI Codex (GPT-6) and its agents developed and
checked this note at Fahd Afwallah's request. It awaits external
review. The proof of (1) is independent of the proposed lower bound
from the work on Erdős 827.
