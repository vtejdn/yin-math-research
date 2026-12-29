---
author: Yin
---

# A lower bound of one for the Gram determinant of two affiliated operators

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
The [coefficient result for sofic groups](Yin_C_A2396_v1.md#statement) uses finite permutations.
Here the input is a determinant sign on a free extension.
We can use generalized inverses repeatedly at logarithm zero, even when the intermediate operators have no finite moments.

## Statement

Let \(G\) be any discrete group satisfying \(D(G*\mathbb Z)\).
This means that the logarithmic determinant \(\mathcal P\) with zero omitted is nonnegative for every square integral group-ring matrix on that free product.
Use left convolution, regular probability trace \(\tau\) summed over matrix coordinates as \(\mathrm t\), and the actual rational regular closure \(R\) in the affiliated algebra over \(G\).
Take the restriction \(h\) of any [height of C676](Yin_C_A0676_v1.md#statement) on the free product.
Such heights exist.
Write
\[
           q(T)=h(\operatorname{graph}T)
                         -\tfrac12\mathrm t\log(I+T^*T),\qquad
           \mathcal I=\{T\in R:q(T)=0\}.
\]
By [C2401 (3)](Yin_C_A2401_v1.md#statement) this ring contains \(\mathbb ZG\) and allows sums, products, blocks, adjoints and generalized inverses at logarithm zero.
The matrix operations mean that every resulting entry belongs to \(\mathcal I\).
They apply to the whole ring, since block assembly and entry selection preserve vanishing of \(q\).

Let \(S,T\in\mathcal I\) be square integrable and linearly independent over \(\mathbb C\).
Then
\[
        \boxed{\quad
        \|S\|_2^2\|T\|_2^2-|\tau(S^*T)|^2\ge1 .
        \quad}                                                        \tag{1}
\]
Equality holds exactly for the pairs obtained from two distinct group elements by an integral change of basis of determinant \(1\) or \(-1\).
The same bound for any two linearly independent finite lists of equal length over \(\mathcal I\cap L^2\) uses the sum of the coordinate inner products.
For equality one starts with two distinct members of the group basis in the coordinate spaces, allowing the two elements in a single coordinate.

For \(T\in\mathcal I\cap L^2\) write \(a_x=\tau(x^{-1}T)\), real since the rational regular closure is fixed by coefficient conjugation.
If \(T\notin\mathbb ZG\), then for every \(g\in G\)
\[
      \boxed{\qquad \sum_{x\ne g}\operatorname{dist}(a_x,\mathbb Z)^2
                                         >1 .\qquad}                 \tag{2}
\]
In particular the nonzero elements of \(\mathcal I\) of trace Hilbert norm at most one are exactly the signed group elements.
Every contractive matrix over \(\mathcal I\) has at most one nonzero entry per row and per column, and all such entries are signed group elements.

For a finite sum \(T=m^{-1}\sum_x b_x x\in\mathcal I\), take the least positive denominator \(m\), with \(b_x\in\mathbb Z\).
At every prime \(p\mid m\), the number \(N_p\) of coefficients \(b_x\) nonzero modulo \(p\) satisfies
\[
           N_2\ge6\quad(p=2),\qquad
           N_p>1+\frac{12p}{p+1}\quad(p\text{ odd}).                   \tag{3}
\]
This is a restriction on a possible denominator.
We do not deduce integrality of all finite sums from the stated determinant hypothesis.

## Argument

### Entropy and rational lines

Write \(d(P)=\mathrm t(P)\) for projections, and \(H(x)=-x\log x-(1-x)\log(1-x)\) on \([0,1]\), with \(0\log0=0\).
Use the subspaces represented by projections over \(R\).
The regular rank and all the affiliated operations on \(G\) are preserved under inclusion by right coset decomposition, so \(D(G)\) holds.
The two singular logarithms off zero are finite for matrices over \(R\) by [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).
We use [C675](Yin_C_A0675_v1.md#maps-between-subspaces) for additive logarithms between supports.

The input [C692 (3) and (4)](Yin_C_A0692_v1.md#statement) gives \(4h(P)\ge H(d(P))\) for scalar projections.
For a projection \(P\) in two coordinates of dimension \(r\), if
\[
           d(P\cap V)\le r/2
                  \quad\text{for every scalar complex line }V,       \tag{4}
\]
it gives for every positive definite real symmetric two-by-two matrix \(B\)
\[
      2h(P)+\mathrm t_P\log(PBP|_P)
                        \ge (r/2)\log\det B+H(r/2).                   \tag{5}
\]
Lines here and below are amplified by the whole group Hilbert space.
The height restriction in our hypotheses is exactly the one needed for this estimate.

For a matrix \(X\) over \(\mathcal I\) and a subspace \(W\) as above,
\[
       h(\ker(X|_W))+h(XW)\le h(W)+\mathcal P(XP_W).                  \tag{6}
\]
Indeed append \(Xx\) to \(x\) on \(W\) by [C2401 (6)](Yin_C_A2401_v1.md#adding-a-graph-to-a-system), omitting the duplicate coordinate.
This costs at most the logarithm of the embedding since \(q(X)=0\).
Apply the integral observation of the last block.
On the kernel the embedding is isometric with zero last block.
On the remaining subspace the logarithm of the embedding cancels in the composition by additivity between supports, giving (6).

We will also use rationality of the scalar relations among any finite number of entries over \(R\).
This is [C2404 (6)](Yin_C_A2404_v1.md#what-can-be-tested-on-a-subgroup) on the single group.
In particular a scalar operator in \(\mathcal I\) is a rational number, and is integral.
Indeed take an integral linear combination with \(1\) yielding the reciprocal of its least denominator and use \(\mathcal P\ge0\) on nonzero elements of \(\mathcal I\) by (6).

### The case of (4)

Take \(C=(S,T)^{\mathsf T}\), and denote its image projection by \(P\), of dimension \(r\in(0,1]\).
The positive definite Gram matrix \(J\) of the pair is real symmetric.
Let \(B=(\det J)^{1/2}J^{-1}\), of determinant one.
Under (4), the scalar entropy estimate on the kernel of \(C\), (5) and (6) give
\[
 \begin{split}
       H(r)/2+H(r/2)
          &\le 2\mathcal P(C)+\mathrm t_P\log(PBP|_P)\\
          &= 2\mathcal P(B^{1/2}C)
           \le r\log\left(\frac{2\sqrt{\det J}}{r}\right).            \tag{7}
 \end{split}
\]
Here the change of metric is an isomorphism on the image with squared Gram matrix \(PBP|_P\).
The upper bound is Jensen's inequality for the squared singular values on the support, with sum \(\operatorname{Tr}(B J)=2\sqrt{\det J}\).
It follows that
\[
       \log\sqrt{\det J}
            \ge -\tfrac12\log 2
             -\frac{1-r/2}{r}\log(1-r/2)
             -\frac{1-r}{2r}\log(1-r)\ge0 .
\]
Indeed \(-(1-x)\log(1-x)\ge x\log2\) for \(0\le x\le1/2\) by concavity, strictly between the endpoints.
Equality requires \(r=1\) and equality in Jensen, so
\[
                          C^*J^{-1} C=2I.                            \tag{8}
\]
In particular both entries are bounded.

### A large intersection with a line

If (4) fails, the line of intersection dimension \(y>r/2\) is unique by additivity for two independent lines.
It is rational.
Indeed that dimension is \(r\) minus the rank of the scalar combination of \(S,T\) given by a linear form vanishing on the line.
This rank is unchanged under every embedding of the field generated by the coefficients, by [C476, part 2](Yin_C_A0476_v1.md#statement).
For regular expressions one uses the rational graph equations of [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), applying the scalar combination to the outputs and computing its rank as a difference of ordinary matrix ranks.
Thus no conjugation of the possibly complex line coefficients is used in the test.
A nonrational finite slope can be moved by taking a different algebraic conjugate or sending a transcendental slope to itself plus one, contrary to uniqueness.

Use a primitive integral form vanishing on this line and complete it to an integral basis change of determinant one.
Call the new pair \(X,Y\), so the Gram determinant is unchanged.
Then \(X\) has rank \(x=r-y\) with \(0<x<y\), by independence.
Put \(K=\ker X\).
The restriction of \(Y\) to \(K\) has rank \(y\) and kernel of dimension \(1-r\).
Using (6) first on \(X\), then on this restriction gives
\[
    \mathcal P(X)\ge H(x)/2,\qquad
    \mathcal P(X)+\mathcal P(YP_K)
                      \ge\big(H(x)+H(y)+H(r)\big)/4 .
\]
Indeed the height of \(K\) cancels in the second estimate, and all the remaining spaces are in one coordinate.
Orthogonal projection onto the right factor \(P_K\) in trace Hilbert space kills \(X\).
The squared distance of \(Y\) to the span of \(X\) is therefore at least \(\|YP_K\|_2^2\).
Jensen's inequality and \(1/x>1/y\) give
\[
 \begin{split}
    \det J
      &\ge\|X\|_2^2\|YP_K\|_2^2
       \ge xy\exp\left(\frac{2\mathcal P(X)}{x}
                         +\frac{2\mathcal P(YP_K)}{y}\right)\\
      &\ge x e^{H(x)/x}\ y
               \exp\left(\frac{H(y)+H(x+y)-H(x)}{2y}\right).          \tag{9}
 \end{split}
\]

The last two factors, starting with \(y\), have product at least \(1-x\).
To check this, at fixed \(y\) subtract \(2y\log((1-x)/y)\) from \(H(y)+H(x+y)-H(x)\).
The derivative in \(x\) in the interior is
\[
       -\log(1+y/x)+\log(1-y/(1-x))+2y/(1-x)\le0 .
\]
In fact the two positive logarithms being subtracted have sum at least
\(2y/(2x+y)+2y/(2-2x-y)\ge4y\), using \(\log u\ge2(u-1)/(u+1)\) for \(u\ge1\).
Also \(x\le1/2\).
At \(x=\min(y,1-y)\) the desired inequality is equality for \(x=1-y\).
For \(x=y\) it says \(u\log u+(1-u)\log(1+u)\le0\) at \(u=1-2y\).
This follows by concavity of the logarithm since \(u^2+(1-u)(1+u)=1\), with endpoints by continuity.
Thus (9) is at least
\[
                  x e^{H(x)/x}(1-x)=(1-x)^{(2x-1)/x}>1 .
\]
This proves (1) and the necessity of (8) in every equality case.

### An equality involving the identity

For nonscalar \(T\in\mathcal I\cap L^2\), (1) with \(S=1\) gives
\[
                       \|T-\tau(T)\|_2^2\ge1.                          \tag{10}
\]
First, a nonzero \(T\) of norm \(\|T\|_2\le1\) must be a signed group element.
Pick a nonzero Fourier coefficient and right translate it to the identity.
Inequality (10) forces the resulting operator to be scalar, so the scalar integrality proved after (6) suffices.

Suppose (10) is equality.
Put \(a=\tau(T)\).
By (8) for the pair \(1,T\), \(U=T-a\) satisfies \(U^*U=1\), hence is unitary by finiteness of the trace.
We have
\[
            T^*T=a(T+T^*)+(1-a^2)I .                                 \tag{11}
\]
If \(T+T^*\) is scalar, then \(2a\) and \(1+a^2=T^*T\) are integers, so \(a\in\mathbb Z\).
Otherwise (11) gives expansion coefficients with respect to the independent pair \(T+T^*,I\), and rationality of the relation space gives \(a\in\mathbb Q\).
Write it in lowest terms with denominator \(b\).
Use Bezout on the coefficient of \(T+T^*\) in integral combinations of \(T^*T\) and \(T+T^*\) to obtain an element of \(\mathcal I\) which, up to a scalar, is \((T+T^*)/b\).
It is nonscalar, so (10) gives
\[
                      b\le\|U+U^*\|_2\le2 .
\]
If \(b=2\), equality in the Hilbert space triangle inequality yields \(U=U^*\).
Then \(T=T^*\) and \(T^2-2aT=(1-a^2)I\) belongs to \(\mathcal I\) since \(2a\) is integral.
Scalar integrality contradicts \(b=2\).
We conclude in all cases that \(a\in\mathbb Z\), and then \(U\in\mathcal I\) has norm one in \(L^2\).
It is a signed group element distinct up to sign from the identity by its zero trace.
In particular
\[
          \|T-\tau(T)\|_2\le1\quad\Longrightarrow\quad
                    \tau(T)\in\mathbb Z,\qquad T\in\mathbb ZG.         \tag{12}
\]

### Reduction of an arbitrary equality pair

Suppose now that \(\det J=1\).
Make an integral basis change so that
\[
       J=\begin{pmatrix}\alpha&\gamma\\ \gamma&\beta\end{pmatrix},
       \qquad 1\le\alpha\le\beta,\qquad 0\le\gamma\le\alpha/2 .
\]
Indeed take a shortest nonzero integral combination for \(S\).
It exists by positive definiteness and is primitive, so one can complete to a basis.
Subtract a nearest integer multiple of \(S\) from \(T\) and change its sign if needed.
The lower bound one is the norm assertion after (10).
We have
\[
            \alpha\le2/\sqrt3,\qquad
            \beta=(1+\gamma^2)/\alpha\le1/\alpha+\alpha/4.
\]
If \(\alpha=1\), then \(S\) is a signed group element.
Right multiplication by \(S^*\) reduces the pair to the preceding case, so \(\gamma\) is integral, hence zero, and \(T\) is also a signed group element.

Assume \(\alpha>1\).
Write \(S=\sqrt\alpha X\), \(T=(\gamma X+Y)/\sqrt\alpha\).
Then \(X,Y\) are orthonormal in trace Hilbert space and (8) gives \(X^*X+Y^*Y=2I\).
Put
\[
                  A=X^*X-I,\qquad B=(X^*Y+Y^*X)/2.
\]
Both have trace zero and
\[
                           \|A\|_2^2+\|B\|_2^2\le1.                  \tag{13}
\]
Indeed apply (8) also to \(S^*,T^*\), with the same real Gram matrix, to obtain \(XX^*+YY^*=2I\).
Hence \(\|X^*Y\|_2^2=\tau(X^*(2I-XX^*)X)=1-\|A\|_2^2\), giving (13).

Since \(\alpha\) is strictly between one and two, \(S^*S\in\mathcal I\) cannot be scalar.
By (10), \(v=\|A\|_2\ge1/\alpha\ge\sqrt3/2\).
The centered part of \(S^*S+T^*T\) equals
\[
                     (\alpha+\beta-2/\alpha)A+(2\gamma/\alpha)B.
\]
The first coefficient is in \([0,1/\sqrt3]\) by the bound on \(\beta\) and \(5\alpha/4-1/\alpha\le1/\sqrt3\).
The second is at most one.
The centered norm is thus at most
\(v/\sqrt3+\sqrt{1-v^2}\le1\), using (13) and monotone decrease on \([\sqrt3/2,1]\).
Now (12) forces \(\alpha+\beta\) integral.
But
\(2<\alpha+\beta\le5\alpha/4+1/\alpha\le4/\sqrt3<3\).
This contradiction completes the necessity proof.
The converse follows from orthonormality and invariance of the Gram determinant under the basis changes.

### Lists and arithmetic

For two lists of the same length, their Gram matrix is the sum of those from individual positions.
If one position already gives an independent pair, adding any nonzero positive matrix to its positive definite Gram matrix strictly increases the determinant, as seen by congruence with the inverse square root.
Otherwise, at each nonzero position \(i\) the pair is a scalar column \(v_i\) times some \(Z_i\in\mathcal I\).
One can take \(v_i\) primitive integral, by rationality of the relation space and then Bezout to recover \(Z_i\) from the pair.
Expansion gives
\[
         \det J=\sum_{i<j}\det(v_i,v_j)^2\|Z_i\|_2^2\|Z_j\|_2^2
\]
with zero positions omitted.
There is at least one nonzero term by independence, and each nonzero term is at least one.
Equality requires just two nonzero positions, since any third vector would be independent of at least one of the first independent pair.
The two vectors then form an integral basis and the two \(Z_i\) are signed group elements.
This proves the list assertions.

To get (2), subtract nearest integral coefficients at every position except \(g\), then translate \(g\) to the identity.
Only finitely many coefficients were subtracted, by square integrability.
Apply (12).
For a contractive matrix every column has squared Hilbert norm at most one, as does each row by taking adjoints, giving the asserted restriction.

Finally apply (2) to \(r(m/p)T\) for \(r=1,\ldots,p-1\).
These are in \(\mathcal I\) and are nonintegral by minimality of \(m\).
Omit the same position of nonzero residue for all of them.
The average squared distance for each other nonzero residue is \(1/4\) for \(p=2\) and
\[
              \frac{2}{(p-1)p^2}\sum_{j=1}^{(p-1)/2}j^2
                      =\frac{p+1}{12p}
\]
for odd \(p\), by permutation of the nonzero residues.
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-gram-area)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:57 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-vector Gram determinant, all equality cases, rounding and residue support. |
| argument | [Argument](#argument) | Entropy on the image and a rational line, scalar recovery, integral basis reduction and residue averaging. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence of heights, subgroup restriction and integral observations. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | The scalar entropy bound and the metric test with the complex line condition. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | The graph quantity, its ring properties and adjoining a computation in (6). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic integrals for regular expressions. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Additivity of logarithms between supports with the original traces. |
| dependency | [C2404](Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rationality of scalar relations among rational regular expressions. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Ranks of the scalar line tests under field embeddings. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Ordinary linear systems for the line tests. |

### Decision reviewed-gram-area

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:01 |
| status | proved |
| reason | The two entropy estimates apply on opposite sides of the line intersection condition. Equality gives two operator identities, and integral basis reduction forces a signed group element in a shortest direction. R2388 confirms the strict rounding test and all the other assertions at the cited interfaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-vector Gram determinant, all equality cases, rounding and residue support. |
| argument | [Argument](#argument) | Entropy on the image and a rational line, scalar recovery, integral basis reduction and residue averaging. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence of heights, subgroup restriction and integral observations. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | The scalar entropy bound and the metric test with the complex line condition. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | The graph quantity, its ring properties and adjoining a computation in (6). |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic integrals for regular expressions. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Additivity of logarithms between supports with the original traces. |
| dependency | [C2404](Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rationality of scalar relations among rational regular expressions. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Ranks of the scalar line tests under field embeddings. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Ordinary linear systems for the line tests. |
| review | [R2388](../audits/reviews/Yin_R_A2388_v1.md#finding) | Independent review of the statement and proof, including both rank cases, rigidity and rounding. |
