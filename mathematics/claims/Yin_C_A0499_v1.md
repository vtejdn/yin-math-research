---
author: Yin
---

# Isolating a Fourier coefficient by compression and the obstruction for binary lamps

The delegated researcher developed this argument for Yin on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S24](../strategies/Yin_S_A0024.md#route).
The aim is to turn a trace into an eigenvalue over the rational group ring by introducing auxiliary group elements.
The [length test of C248](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) gives a single rational expression whose trace can be prescribed in a real interval.
On this example the obstruction persists even if a finite group-ring compression can use cancellation between different Fourier terms.

## Statement

Use the left regular representation of a discrete group \(G\), its von Neumann algebra \(\mathcal N(G)\), the canonical trace \(\tau\) summed on matrix diagonals, and \(D_{\mathbb Q}(G)\), the division closure of \(\mathbb QG\) in the actual affiliated algebra \(L^0(\mathcal N(G))\).
In a scalar Fourier expansion write \(\widehat T(g)=\tau(g^{-1}T)\).
All group inclusions preserve the trace and affiliated operations by right coset decomposition.

### Isolating each term

For \(S\subseteq G\setminus\{1\}\) the following are equivalent.

* There are an overgroup \(J\) and a nonzero projection \(\pi\in\mathcal N(J)\) with \(\pi g\pi=0\) for every \(g\in S\).
* There are finitely many subgroups \(H_i\le G\) and elements \(b_i\notin H_i\) such that
\[
                         S\subseteq\bigcup_{i=1}^m b_i H_i .            \tag{1}
\]

In the second case one can take \(\pi\in\mathbb QJ\) of trace \(4^{-m}\) on an extension by elementary abelian lamps.
For \(T\in\mathcal N(G)\) with all its nonidentity Fourier support in \(S\), this gives
\[
                           \pi T\pi=\tau(T)\pi .                      \tag{2}
\]
Consider either of the following inputs.

1. \(T\) is a bounded scalar rational expression over \(\mathbb QG\), using actual affiliated inverses.
2. \(T\) is the sum of the diagonal entries of the orthogonal kernel projection of a rectangular matrix over \(\mathbb QG\).

For both inputs, (1) puts \(\tau(T)\) in \(D_{\mathbb Q}(K)\) for some finitely generated group \(K\).
A transcendental such trace gives a finitely generated group with an injective positive integral Gram matrix of determinant zero.
The same conclusion follows from infinitely many distinct such traces at fixed input formula, with the marked group allowed to vary and \(m\) bounded.
These conclusions allow torsion in the output group.
If the extensions used in (2) all satisfy the original integral determinant bound of one, the traces are rational and range over a finite set for each fixed input formula and bound on \(m\).
This applies in particular to amenable \(G\).

### A projection with prescribed trace

Let \(A=\bigoplus_{j\in\mathbb Z}\langle a_j\rangle\) with all \(a_j\) of order two.
Identify its dual with independent uniform signs \(\omega_j\), and call a sign \(-1\) open and \(+1\) closed.
For \(I\subseteq\mathbb Z_{\ge0}\), let \(p_I\in\mathcal N(A)\) indicate that site \(-1\) is closed and the first closed site at or after zero has index in \(I\).
There is a fixed rational expression on finitely generated groups containing \(A\), with the relations depending on \(I\), giving exactly \(p_I\).
Its trace is
\[
                   \alpha_I=\sum_{l\in I}2^{-l-2}.                    \tag{3}
\]
These traces fill \([0,1/2]\).

For the condition \(\pi g\pi=0\) on the nonidentity Fourier support of \(p_I\), no nonzero projection in any overgroup works when \(\alpha_I\) is not dyadic.
For \(\alpha_I\) dyadic of reduced denominator \(q\), the maximum possible trace of such a projection in an overgroup is \(1/q\).
Here the maximizing projection need only belong to the von Neumann algebra.

### Allowing cancellation

Let \(J\) be **any** group containing \(A\) and \(B\in\mathbb ZJ\setminus\{0\}\) have \(s\) nonzero group coefficients.
Put
\[
          r=s+1+\lceil\log_2(2s^2)\rceil,\qquad n=(s+1)r .
\]
Then
\[
      B^*p_I B=\lambda B^*B
       \quad\Longrightarrow\quad
        0\le\lambda\le1,\qquad
        2^{n-1}\tau(B^*B)\lambda\in\mathbb Z .                       \tag{4}
\]
In particular any nonzero projection \(\pi\in\mathbb QJ\) with \(\pi p_I\pi=\alpha_I\pi\) forces \(\alpha_I\) rational.
At bounded sum of absolute coefficients of a nonzero integral multiple of \(\pi\), only finitely many values are possible across all \(J,I\).
The same test works on the range of any such \(B\), with no separate orthogonality requirement on the individual terms.
It does not cover arbitrary elements of the division closure used in place of \(B\).

## Argument

### The cosets and the compression

Write \(\|\cdot\|_2\) for the trace Hilbert space norm.
Suppose \(\pi\) is as in the first condition and put \(t=\tau(\pi)>0\).
For \(g\in S\),
\[
                   \langle\pi,g\pi g^{-1}\rangle_2=0 ,
\]
by cyclicity and \(\pi g\pi=0\).
Take a finite Fourier truncation \(v\) of \(\pi\) retaining the identity term and satisfying \(2\|\pi\|_2\|\pi-v\|_2<t^2\).
Conjugation preserves this norm, so
\(\left|\langle v,gvg^{-1}\rangle_2\right|<t^2\).
If all coincidences between the support of \(v\) and its conjugate came from labels fixed by \(g\), this inner product would be a sum of squares of absolute coefficients including \(t^2\).
Thus some two distinct labels \(x,y\) of \(v\) satisfy \(g x g^{-1}=y\).
In \(G\) the solutions to each such equation, when nonempty, form one left coset of \(C_G(x)=\{h\in G:hx=xh\}\) avoiding the identity, even when \(x\) is only in \(J\).
There are finitely many pairs.

Conversely let \(X\) be the disjoint union of the \(G/H_i\) in (1), with the left action of \(G\), and take
\[
    J=(\mathbb Z/2)^{(X)}\rtimes G,\qquad
    \pi=\prod_{i=1}^m
            \frac{1+u_{H_i}}2\,\frac{1-u_{b_iH_i}}2 ,
\]
where \(u_x\) is the lamp at \(x\).
All \(2m\) coordinates are distinct, giving the asserted trace, also for the empty product.
For \(g\in b_iH_i\), conjugating \(\pi\) by \(g\) requires the opposite sign at \(b_iH_i\).
Hence \(\pi g\pi=0\).
Equation (2) follows by finite truncation in \(\|\cdot\|_2\), since multiplication by projections is contractive in that norm.

### A pencil detecting just the trace

Put \(\alpha=\tau(T)\).
We construct a rational group-ring pencil of rank constant off \(\alpha\), with rank drop \(\tau(\pi)\) there.
In the first case linearize \(\pi T\pi-z\pi\) by [the auxiliary equations of C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Only the last equation uses \(z\).
The auxiliary block is an affiliated unit, so elimination adds a fixed rank to that of \((\alpha-z)\pi\).

For the second case write \(P=\pi_{\ker M}\) for the projection in the input, with \(M\) of width \(k\), and \(e_j\) for the \(j\)-th coordinate column.
Use a scalar unknown \(x\) and columns \(y_j,w_j\) of the required sizes in
\[
    M y_j=0,\qquad y_j+M^*w_j=e_j\pi x\quad(1\le j\le k),\qquad
                \pi\sum_{j=1}^k e_j^* y_j-z\pi x=0 .               \tag{5}
\]
Work on right modules of affiliated columns.
By polar decomposition and inversion on the support, the image of \(M^*\) there is exactly the complement of the kernel of \(M\).
Thus \(y_j=P e_j\pi x\) and the only restriction on \(x\) is \((\alpha-z)\pi x=0\).
Projection of the solution module to \(x\) is onto that kernel with a fixed kernel of its own, consisting of the \(w_j\) in \(\ker M^*\).
Additivity of trace dimension gives the claimed rank drop.
These module calculations use the [affiliated dimension conventions of C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).

The singleton rank sublevel of the pencil is defined over the unrestricted field of [C497](Yin_C_A0497_v1.md#statement).
Consequently \(\alpha\) belongs to that field.
Indeed it is algebraic over the field by a nonzero defining polynomial, and all its conjugates over the field must be in the singleton.
Separability gives degree one.
The divergence assertion for a transcendental value follows from [C488, part 3](Yin_C_A0488_v1.md#statement).

Suppose the input formula is fixed and \(m\) bounded.
Pass to fixed \(m\) along a sequence of distinct values.
All pencils above then use a fixed finite list of formal words in a fixed number of group labels, taking the \(2m\) lamps themselves as labels.
For the kernel sum we have \(0\le\alpha\le k\).
In the rational case \(\alpha\) is real since the rational operations commute with complex conjugation in the group basis.
To ensure bounded parameters replace \(Y=\pi T\pi=\alpha\pi\) by \(Y(1+Y^2)^{-1}\) in the pencil, with the new exceptional parameter \(\alpha/(1+\alpha^2)\).
The inverse exists, and the new parameters still include infinitely many distinct values since each fiber of the scalar map is finite.

Pass to distinct bounded exceptional parameters \(z_j\to z_*\), all different from \(z_*\), and along a subsequence take a marked limit of the subgroups generated by the labels.
Such a limit exists by successive subsequences for the countably many word tests, whose limiting identities define a normal subgroup of the free group.
Take also a limit \(b\) of the generic ranks along the subsequence.
The ranks evaluated at \(z_j\) tend to \(b-4^{-m}\).
The rank at \(z_*\) in the limiting marking is at most this number.
Indeed all moments of the adjoint squares converge by the word tests and coefficient convergence on a common compact spectral interval.
The limiting mass at zero is at least the limit superior of the masses there, by continuous upper approximations of the indicator of zero.
In contrast the ranks evaluated at the **fixed** \(z_*\) on the sequence tend to \(b\).
This is a fixed complex matrix nullity jump, so [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) gives the claimed injective Gram matrix.

If the lamp extensions have the original bound of one, [C476, parts 2 and 3](Yin_C_A0476_v1.md#statement) give invariance under coefficient embeddings and convergence at each fixed complex matrix.
The first assertion forces a singleton drop of a rational pencil to be rational, by moving a transcendental element or taking another conjugate of an irrational algebraic element.
The second excludes the jump.
For amenable \(G\) the extensions indeed have this bound.
To see this directly, take a finite right Følner set \(F\) in \(G\) for the group coordinates of a finite test set in \(J\).
Take a finite lamp subgroup \(W\) containing \(f a\) for every \(f\in F\) and every lamp coordinate \(a\) of a test element, writing \(f a\) for the action.
Then \(W\times F\) has at most the same relative right translation errors in \(J\), by the semidirect product law.
Inverting gives left Følner sets.
For any fixed integral matrix, its compressions to these sets have integral entries and bounded norm.
The traces of all moments of the adjoint squares, divided by set size, converge to the corresponding group traces, since for each moment all intermediate translates stay inside except on a fraction tending to zero.
The product of the nonzero eigenvalues of each compressed adjoint square is a positive integer by the characteristic polynomial, using the empty product one.
On a common compact interval the logarithm with value zero at zero is bounded above and upper semicontinuous, so the limiting integral is nonnegative by decreasing continuous upper approximation.
This proves the assertion for the singular values as well, by dividing the logarithms by two.

### A fixed expression for the length test

Use \(G=(A\rtimes\langle t\rangle)\times L_\Lambda\), with \(t a_jt^{-1}=a_{j+1}\) and \(L_\Lambda\) the group in [C248, (3)–(4)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths).
Take \(\Lambda=\mathbb Z_{\ge0}\setminus I\) and the letters \(v=u,y,z,d\) there.
Thus \(d\) is central of infinite order, \(d-1\) is an affiliated unit, and
\[
         (v^l y v^{-l}) z(v^l y^{-1}v^{-l}) z^{-1}
                       =d^{\mathbf 1_\Lambda(l)} .
\]
Set \(S=(1-a_0)/2\), \(E=1-tSt^{-1}\) and \(F=1-S\).
Define
\[
       R=F(1-tSv)^{-1}E,\qquad
       C=R y R^* z R y^{-1} R^* z^{-1},\qquad
       P=R^*\big(F-(d-1)^{-1}(C-F)\big)R .                          \tag{6}
\]
We verify all inverses and identify \(P\).

Use the [independent lamp representation of C248](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions), in which \(S\) at site \(j\) indicates that the edge from \(j\) to \(j+1\) is open and \(t\) shifts vectors one site to the right.
The second direct factor acts at each site.
The operator \(a_h=t^h a_0t^{-h}\) acts at site \(j\) by the sign of the edge at \(j-h\).
At site zero the sign of the edge at \(j\) is therefore \(\omega_{-j}\).
To obtain the indexing of \(p_I\) in the statement, apply the reflection \(a_j\mapsto a_{-j},\,t\mapsto t^{-1}\) to (6), fixing the second factor.
This is an automorphism by the shift relation.

Before reflection the open components are almost surely finite intervals.
On each interval the shift \(tSv\) is nilpotent, so \(1-tSv\) and its adjoint are injective in the regular representation, giving the actual affiliated inverse.
Its block inverses are the finite geometric sums, without a uniform bound on their lengths.
The projections \(E,F\) select the left and right endpoints respectively.
Thus on an interval with \(l\) edges \(R\) carries the left endpoint to the right by \(v^l\) and vanishes on the other inputs.
In particular \(R\) is bounded and \(R^*R=E,\ RR^*=F\).
On the right endpoint \(C\) is the displayed commutator and off the right endpoints it vanishes.
The middle factor of \(P\) therefore equals the projection onto the right endpoints with \(l\in I\).
The pullback by \(R\) selects the corresponding left endpoints.
After the indicated reflection this is precisely \(p_I\).
The probability of each specified length with the left endpoint condition is \(2^{-l-2}\), proving (3).
Binary expansion of \(2\alpha\) gives every \(0\le\alpha\le1/2\), including the all-ones sequence.

### The full nonidentity support

No Fourier label outside the coordinates \(-1,0,1,\ldots\) contributes.
The coefficient at \(a_{-1}\) is \(\alpha_I\).
For a lamp label with largest index \(j\ge0\), write \(c_l=\mathbf1_I(l)\).
The labels at indices below \(j\) contribute a common sign \(\epsilon\) on every event of length at least \(j\), since all the corresponding nonnegative indices below \(j\) are open and \(-1\) is closed.
For lengths below \(j\) the last sign averages to zero.
Consequently the coefficient is
\[
                    \epsilon\,2^{-j-2}
                        \left(c_j-\sum_{h\ge1}2^{-h}c_{j+h}\right).
\]
It vanishes exactly when the digits from \(j\) onward are constant.
For a non-eventually constant sequence, the support therefore contains every nonidentity element of the infinite subgroup on the indicated coordinates.
For an eventually constant sequence with a last deviation at \(L\ge0\) from its eventual value, the support is the group on \(-1,0,\ldots,L\).
Its order \(2^{L+2}\) is the reduced denominator of (3), since multiplying by this power of two gives an odd integer.
For constant digits the zero projection has no nonidentity support and the all-ones sequence gives just the group on \(-1\).
These cases exhaust the dyadic values by the binary expansion, since after clearing a power of two the remaining binary tail must sum to zero or one.

If the nonidentity support is all the nonidentity elements of a subgroup \(H\), the projections \(h\pi h^{-1}\), \(h\in H\), are pairwise orthogonal under the stated condition.
This gives the upper bounds by summing traces.
For finite \(H\) extend the group by independent infinite cyclic lamps indexed by the group itself under left translation.
On the dual take the event that the argument in \([0,2\pi)\) of the circle label at the identity is strictly smallest among the labels on \(H\).
Ties have probability zero, so this projection has trace \(1/|H|\) and its \(H\)-translates are disjoint.
For empty support take the identity projection.

### A finite test that permits cancellation

Let \(A_n\) be the subgroup on the \(n\) coordinates \(-1,0,\ldots,n-2\).
Write \(\chi\) for the character of \(A_n\) with \(-1\) closed and all the other coordinates open.
For any \(a\in A\) and \(h\in A_n\),
\[
             \widehat p_I(ha)-\chi(h)\widehat p_I(a)
                                 \in 2^{1-n}\mathbb Z .              \tag{7}
\]
Indeed on the one prefix \(\chi\) the difference of the character multipliers vanishes.
On every other prefix \(p_I\) is already constant, and the conditional mean of the sign for \(a\) is zero or a sign.
The multiplier difference there is zero or \(\pm2\), and each prefix has probability \(2^{-n}\).

Write \(B=\sum_{i=1}^s b_i g_i\) with distinct labels and nonzero integers.
The coefficients of \(g_i^{-1}p_I g_j\) as a function of \(x\in J\) are
\[
        f_{ij}(x)=\widehat p_I(g_i x g_j^{-1}),
\]
extending \(\widehat p_I\) by zero off \(A\).
Define
\[
       H_i=g_i^{-1} A g_i,\qquad L_i=g_i^{-1} A_n g_i,\qquad
       X_{ij}=H_i g_i^{-1}g_j,\qquad D=\{g_i^{-1}g_j:1\le i,j\le s\}.
\]
Thus \(f_{ij}\) is supported on \(X_{ij}\) and \(B^*B\) on \(D\).
Each \(L_i\) is an \(n\)-dimensional vector space over \(\mathbb F_2\).

We select \(h_i\in L_i\) successively.
For each subset \(U\) of the selected indices, let \(x_U\) be the product of its \(h_i\) with the largest index on the left, taking \(x_\varnothing=1\).
At step \(i\) require, for all \(U\subseteq\{1,\ldots,i-1\}\),
\[
       h_i x_U\notin D,\qquad
       h_i x_U\notin X_{jk}\quad\text{whenever }x_U\notin X_{jk}.     \tag{8}
\]
Start with \(V=L_i\).
Whenever \(V\cap H_j\) has codimension strictly between zero and \(r\) in \(V\), replace \(V\) by this intersection.
That \(j\) now has codimension zero permanently, so at most \(s\) replacements occur and the final dimension is at least \(n-sr=r\).
For \(x_U\notin X_{jk}\), if \(V\subseteq H_j\) then left multiplication by \(V\) cannot enter \(X_{jk}\).
Otherwise the elements of \(V\) causing entry form an empty set or a coset of \(V\cap H_j\) of relative size at most \(2^{-r}\).
For each \(x_U\) at most \(s^2\) individual elements of \(V\) send it into \(D\).
The total excluded fraction is at most \(2^{s-1}(2s^2)2^{-r}<1\), proving (8).

All nonempty products avoid \(D\).
No product meets any \(X_{ij}\) missing the identity.
For \(X_{ij}\) containing the identity we have \(X_{ij}=H_i\), and
\[
                 x_U\in H_i\quad\Longleftrightarrow\quad
                      h_l\in H_i\ \text{for all }l\in U .            \tag{9}
\]
This follows by multiplying on the left in increasing index order, since (8) prevents a return after leaving.
Define \(\eta_i=\chi(g_i h_i g_i^{-1})\) and apply to both sides of the coefficient identity in (4) the linear functional
\[
           f\longmapsto\sum_{U\subseteq\{1,\ldots,s\}}
                 (-1)^{|U|}\Big(\prod_{i\in U}\eta_i\Big) f(x_U).
\]
For \(f_{ij}\) on a coset containing the identity, pair \(U\) missing \(i\) with \(U\cup\{i\}\).
By (9) either both points are out of \(H_i\) or all factors lie in that abelian group.
In the latter case \(x_{U\cup\{i\}}=h_i x_U\), irrespective of the position of \(i\) in the product.
Equation (7) gives the paired contribution in \(2^{1-n}\mathbb Z\), since \(\eta_i^2=1\).
The other cosets give zero.
Thus the left side belongs to this grid even after summing with coefficients \(b_i b_j\).
The right side gives precisely \(\lambda\tau(B^*B)\) from the empty subset.
This proves (4), with the interval bound coming from \(0\le B^*p_I B\le B^*B\).
Clearing the denominators of a rational projection gives the stated application.

## Current assessment

[Selected decision](#decision-reviewed-fourier-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:46 |
| status | open |
| reason | The coset criterion, length projection and finite test with cancellation await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Isolation by an overgroup projection, scalar and determinant implications, binary length trace and inequality (4). |
| argument | [Argument](#argument) | Conjugation of Fourier labels, two pencils, marked limits, length transfer, Fourier support and subset products. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) | The group recording the sequence, its central generator and the independent lamp representation used in (6). |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Affiliated linearization of a bounded rational output. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Images, kernels and trace dimensions of affiliated columns. |
| dependency | [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | Field of definition of rational pencil rank sublevels and its description by actual scalar intersections. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Divergence from a transcendental rank drop, allowing torsion. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Divergence from a marked jump for a fixed complex matrix, allowing torsion. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Coefficient embedding invariance and marked convergence for groups satisfying the bound of one. |

### Decision reviewed-fourier-compression

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:16 |
| status | proved |
| reason | The disjoint translate argument gives the coset test for individual Fourier terms. For the length projection the forced tail of the Fourier support gives the sharp bound, and the integral subset products give a separate finite grid allowing cancellation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Isolation by an overgroup projection, scalar and determinant implications, binary length trace and inequality (4). |
| argument | [Argument](#argument) | Conjugation of Fourier labels, two pencils, marked limits, length transfer, Fourier support and subset products. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) | The group recording the sequence, its central generator and the independent lamp representation used in (6). |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Affiliated linearization of a bounded rational output. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Images, kernels and trace dimensions of affiliated columns. |
| dependency | [C497](Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | Field of definition of rational pencil rank sublevels and its description by actual scalar intersections. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Divergence from a transcendental rank drop, allowing torsion. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Divergence from a marked jump for a fixed complex matrix, allowing torsion. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Coefficient embedding invariance and marked convergence for groups satisfying the bound of one. |
| support | [Luc22](../audits/literature/Luc22/Yin_U001.md#luc22-four-lehmer-constants) | Attribution for the amenable determinant bound proved directly here. |
| review | [Independent finding R442](../audits/reviews/Yin_R_A0442_v1.md#finding) | The full proof, the precise distinction between the two kinds of compression and the attribution for amenable groups. |
