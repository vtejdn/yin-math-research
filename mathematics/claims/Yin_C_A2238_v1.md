---
author: Yin
---

# Sharp thresholds for filling the compressed derivative of one integral pencil

I obtained this result for Yin on 29 December 2026 UTC on [S112](../strategies/Yin_S_A0112.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
A delegated researcher for Yin found the exponent three for the projected rows and the failure of trace class for a more singular pair of vectors.
Here both effects belong to a two-parameter family with sharp bounds on ordinary singular values after a free direct extension.
The same matrix always has integral nullity.

## Statement

### The cycles

Let \(H\) be any finitely presented group with a fixed finite presentation, and take \(G=\mathbb Z^3\times H\).
Use the three commuting marks and the marks of \(H\), their separate relations and the mixed commuting relations.
Use \(u_j u_i-u_i u_j\) for the relations between the first three marks and \(h u_i-u_i h\) for the mixed relations.
Only one orientation of each pair is needed.
Work on
\[
           \ell^2(G)=L^2(\mathbb T^3,\ell^2(H))
\]
with normalized Haar measure.
Write \(x=(z_i-1)_{i=1}^3,\ y=(w_i-1)_{i=1}^3,\ r=|x|,\ t=|y|\) with the Euclidean norms.
The alternating symbol \(\epsilon_{iab}\) has \(\epsilon_{123}=1\).
Use the integral pencil
\[
                   A_{ab}=\sum_i \epsilon_{iab}(u_i-1)
\]
of [L4 up to signed coordinates](../ledger/Yin_L_A0004_v1.md#a-group-ring-full-linear-pencil-that-is-analytically-singular).
It has nullity one, with kernel and adjoint kernel spanned fiberwise by \(x\) and \(\bar x\), respectively, tensored with \(\ell^2(H)\).

Fix \(0\le \alpha,\beta<3/2\).
Use either the factors \(a(z)=b(w)=1\) or
\[
                        a(z)=\bar x_k/r,\qquad b(w)=\bar y_l/t
                          \quad(1\le k,l\le3).
\]
Ignore values on null sets.
Consider the cycle with zero components on \(H\) and kernels on the first three marks given by
\[
       T_i(z,w)=a(z)b(w) r^{-1-\alpha}t^{-1-\beta}(x\times y)_i
                        \ P_e^H ,                                    \tag{1}
\]
where the cross product is bilinear and \(P_e^H\) is the identity-vector projection.
These are finite-rank operators obtained from kernel and adjoint kernel vectors in the derivative of \(A\).
With the second choice and \(\alpha=\beta=0\) they are exactly the individual rows of [C923 (3)](Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation).

Let \(KJ_G=T\) denote a filling in the conventions of [C2237](Yin_C_A2237_v1.md#cost-of-filling-a-cycle).
Here the equation uses the stated presentation of \(G\) itself.
Use \(D_N(K)=\sum_i\sum_{j=1}^N s_j(K_i)\) as there.

### Finite rank

Require a filling by finite sums of elementary tensors in the convention of [C841](Yin_C_A0841_v1.md#the-right-action-and-the-gauges), with first factors in \(L^p(\mathbb T^3;\ell^2(H))\) and second factors in \(L^q(\mathbb T^3;\ell^2(H))\), \(2\le p,q<\infty\).
This is possible exactly when
\[
   \alpha<3/p,\qquad \beta<3/q,\qquad
             \big(\alpha+1<3/p\ \ \text{or}\ \ \beta+1<3/q\big).      \tag{2}
\]
In particular for \(p=q=2\) ordinary finite rank is possible exactly when \(\min(\alpha,\beta)<1/2\).
The actual projected rows admit finite fillings with both factors in all the indicated spaces below exponent three but none at three.
In particular they have no filling by finite sums with both factors bounded in the group von Neumann algebra.

### Compact fillings

Put \(\gamma=3-\alpha-\beta>0\).

* For \(\gamma>1\) there is a filling with \(s_j(K_i)\le C e^{-c j}\), with \(c>0\).
  For example at \(\alpha=\beta=3/4\) this holds although no finite-rank filling exists.
* For \(0<\gamma\le1\) every compact filling for sufficiently large \(N\) satisfies
  \[
               D_N(K)\ge c
              \begin{cases}
                (\log N)^{1-\gamma} & (0<\gamma<1),\\
                \log\log N & (\gamma=1).
              \end{cases}                                             \tag{3}
  \]
  In particular there is no trace class filling.
  When \(H\) is trivial there is no Hilbert–Schmidt filling.
* If the marks of \(H\) include a freely generating pair, then for \(0<\gamma\le1\) there is a filling with
  \[
                        s_j(K_i)\le\frac{C}{j(\log(2+j))^\gamma}.      \tag{4}
  \]
  This has the orders in (3).
  The corresponding little-oh bound cannot hold for all components.

The constants can depend on the exponents and the fixed presentation.
For \(H=U\times F_2\) with the product presentation, where \(U\) is the universal finitely presented torsion-free group with a free pair among its marks, all distinctions that allow such an \(H\) hold on a single universal finitely presented torsion-free group with the spectral gap (4) of C2237.
Take \(\mathbb Z^3\times U\) as the base there.
Orientations of the mixed commuting rows affect only signs.

## Argument

### Elementary fillings and the two projections

The skew matrix has the stated kernels by direct multiplication and the minors \(x_i^2\), which never vanish simultaneously off the single common zero.
The kernel and adjoint kernel projections are \(xx^*/r^2\) and \(\bar x x^{\mathsf T}/r^2\).
The derivative in the first three generators has constant coefficients \(\epsilon_{iab}\).
Multiplication on the left by the row with entries \(a(z)x_j/r^{1+\alpha}\) and on the right by the column with entries \(b(w)y_j/t^{1+\beta}\) gives (1), with the identity vector on each copy of \(H\).
Here the left row is the adjoint of an adjoint kernel vector in torus coordinates.
These factors are square integrable since the volume of a small radius \(r\) ball is comparable to \(r^3\).
This follows from \(e^{i\theta}-1=i\theta+O(\theta^2)\) in each circle.
The projection entries give the specified case.

On the first three coordinates the boundary is given by the differences \(x_i-y_i\), and \((x-y)\cdot(x\times y)=0\).
To fill, the row \(u_j u_i-u_i u_j\) contributes \(x_j-y_j\) in column \(i\) and \(-(x_i-y_i)\) in column \(j\).
Use the skew coefficients \(\sum_k\epsilon_{ijk} y_k\) on the rows indexed by \((j,i)\), taking the corresponding sign for the chosen orientation.
They give \((x-y)\times y=x\times y\).
One can equally use \(x_k\) in place of \(y_k\), giving \((x-y)\times x\).
In both formulas keep the common factor \(a b r^{-1-\alpha}t^{-1-\beta}P_e^H\).
The first choice is allowed for \(\alpha+1<3/p,\ \beta<3/q\), the second for \(\alpha<3/p,\ \beta+1<3/q\).
This proves sufficiency in (2).

### A restriction on the factors of every finite filling

The relations act on finite tensors by translations, preserving the factor spaces in (2).
Thus the output requires \(\alpha<3/p\) and \(\beta<3/q\).
Indeed after taking the identity entries in \(H\), almost every section in the other variable must lie in the stated scalar space.
On two small angular cones where the chosen coordinates in \(a,b\) and a component of the cross product of the unit directions are bounded away from zero in modulus, (1) is bounded below in modulus by \(c r^{-\alpha}t^{-\beta}\) in that entry.
Such cones exist by choosing nonparallel real directions with all coordinates nonzero and then shrinking.

Write \(N=\mathcal N(H)\) and identify \(\ell^2(H)=L^2(N)\).
Suppose there is a finite filling.
On the algebraic tensor expressions for the first three columns apply
\[
                U(z)\otimes V(w)^{\rm op}\ \longmapsto\ U(z)V(w)
                              \quad\text{in } L^1(N)
\]
at almost every pair.
This map respects equality by the finite tensor identification with finite-rank operators and the bilinear product bound from Cauchy–Schwarz.
More explicitly, a tensor equality in the Hilbert space tensor product is an equality of its algebraic tensors for finite sums.
The bilinear rule extends by linearity there to functions of the pair, with the null sets removed for a finite set of factors.
In a mixed row the difference \(U h V-U h V\) disappears.
No relation internal to \(H\) contributes to these columns.
Consequently for any fixed \(i\), with a finite list of factors of the required types, one has
\[
  a(z)b(w)r^{-1-\alpha}t^{-1-\beta}(x\times y)_i\,1_N
           =\sum_\nu(x_{j_\nu}-y_{j_\nu})U_\nu(z)V_\nu(w).           \tag{5}
\]

Suppose \(\beta+1\ge 3/q\).
Fix a small closed angular patch with interior on which \(|b|\) stays bounded below, and choose \(w_n\) there tending to the identity such that
\[
           t_n^{1+\beta}\sum_\nu\|V_\nu(w_n)\|_2\to0,
           \qquad y_n/t_n\to v .
\]
Indeed the integrals of the \(q\)-th powers on disjoint dyadic shells tend to zero.
Each patch of a shell of radius \(t\) has volume comparable to \(t^3\), giving the first requirement by averaging, and the second by subselection.
Choose points with valid sections for all three equations.
Now \(b(w_n)\to b_0\ne0\).
Take a component \(i\) for which \((x\times v)_i/r\) has nonzero limit on some direction with \(|a|\) also bounded below.
Multiply (5) by \(t_n^\beta\) and put
\[
 \begin{split}
       D_\nu(z)&=x_{j_\nu} U_\nu(z),\qquad c_{n,\nu}=t_n^\beta V_\nu(w_n),\\
       F(z)&=a(z)b_0 r^{-1-\alpha}(x\times v)_i .
 \end{split}
\]
The row \(D\) is in \(L^2\) componentwise.
In \(L^1\) on the product of \(\mathbb T^3\) and \(N\) we get \(D c_n\to F1_N\), since \(\|y_{n,j_\nu}c_{n,\nu}\|_2\to0\) and the scalar left sides converge even in \(L^2\) by domination.

We show this forces \(F/r\in L^p(\mathbb T^3)\).
For the integral over the torus \(E\) set
\[
                   M=E(D^*D),\qquad f=E(D^* F) .
\]
These are a positive matrix of \(L^1(N)\) and a column of \(L^2(N)\).
Then \(M c_n\to f\) in measure in the matrix algebra over \(N\).
To justify this step multiply the exact scaled equation (5) by \(D^*\) before integrating.
The scalar left sides converge in \(L^2\), so their integrated products converge in \(L^1\).
The error terms after integration are \(E(D^* U_\nu)y_{n,j_\nu} c_{n,\nu}\), tending to zero in measure as products of fixed \(L^1\) factors and \(L^2\) terms tending to zero.
For each fixed \(n\) all these identities hold by first cutting \(c_n\) on the right by projections increasing to one on which it is bounded, so the integral can be taken in \(L^1\), then removing the cut in measure.
We use [continuity of multiplication in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) in finite algebras.

Let \(M^\dagger\) denote the affiliated inverse on the support, zero elsewhere.
We have \(D=D M^\dagger M\) since cutting \(D\) by the kernel projection of \(M\) gives squared norm zero by the integrated Gram matrix.
The embedding of \(N\) as constant functions preserves convergence in measure by the trace.
Consequently \(D c_n=D M^\dagger M c_n\to D M^\dagger f\) in measure and \(F1_N=D M^\dagger f\).
Cut \(M^\dagger f\) on the right by a nonzero projection \(e\in N\) so the column becomes bounded, possible by spectral truncation of its absolute value.
Taking \(L^2(N)\) norms pointwise in \(Fe=D(M^\dagger f e)\) and dividing by \(r\) now gives the assertion from \(|x_j|\le r\) and the hypothesis on the first factors.
But \(F/r\) dominates a positive constant times \(r^{-1-\alpha}\) on a cone.
This forces \(\alpha+1<3/p\), proving necessity in (2).
A bounded von Neumann algebra factor also lies in all the mixed spaces used here, since localization by a scalar indicator bounds its localized squared \(L^2\) norm by its squared operator norm times the measure of the set.

### Filling one shell at a time

Work first without the factor \(H\).
Set \(d_m=4\cdot 2^{-m}\) for \(m\ge0\), and let \(T^{(m)}\) be (1) restricted to \(r,t\le d_m\).
Thus \(T^{(0)}=T\).
The cycle identity still holds pointwise and
\[
                        \|T^{(m)}\|_1\le C d_m^{\gamma}
\]
in summed norm, by the separated rank-one terms and integration of \(r^{-2\alpha},t^{-2\beta}\) on these balls.
For \(T^{(m)}-T^{(m+1)}\) use the first elementary filling on
\(d_{m+1}<r\le d_m,\ t\le d_m\) and the second on \(r\le d_{m+1},\ d_{m+1}<t\le d_m\).
The resulting tuple \(B_m\) has bounded rank independently of \(m\), with
\[
                   \|B_m\|_1\le C d_m^{\gamma-1}.                    \tag{6}
\]
Indeed on the first rectangle the two factor norms are at most \(C d_m^{1/2-\alpha}\) and \(C d_m^{3/2-\beta}\).
On the second they are at most \(C d_m^{3/2-\alpha}\) and \(C d_m^{1/2-\beta}\).

For \(\gamma>1\) sum these fillings, tensoring with \(P_e^H\).
The error after \(m\) terms decreases exponentially in operator norm and their sum has rank \(O(m)\).
Restricting to the kernel of this partial sum gives the asserted singular value bound.

### Tests on disjoint annuli

Take the small cones used in the necessity proof, shrinking them so the scalar part of one fixed \(T_i\) has phase in a fixed arc of length less than \(\pi/2\) on their product at small radii.
For the same shell \(d_{m+1}<r,t\le d_m\) let \(D_m\) be a rank-one test made from the normalized indicators of the two patches, with a constant phase.
Use the direction taking the output patch back to the input patch under trace pairing.
On the first factor alone the real part of its trace pairing with the scalar \(T_i\) is at least \(c d_m^\gamma\) since the two patch volumes are comparable to \(d_m^3\).
Also \(\|[D_m,\rho_{u_j}]\|\le2 d_m\) because \(\rho_{u_j}-I\) is multiplication by \(x_j\).
These commutators for different \(m\) have mutually orthogonal input spaces and mutually orthogonal output spaces by shell support.

For integers \(M\ge m_0\) with \(m_0\) fixed sufficiently large, put \(n=2^M\).
In column \(i\) use the test
\[
       D=\left(\sum_{m=m_0}^{M} d_m^{-1} D_m\right)\otimes C_n,\qquad
                   C_n(h)=(1-|h|_H/n)_+
\]
with diagonal multiplication on the second factor and word length in its marks.
The first factor has norm \(O(n)\) by orthogonality.
The pairing with (1) has real part at least
\(c\sum_{m=m_0}^M d_m^{\gamma-1}\), since \(C_n(e)=1\).
Transpose the relation rows as in [C2237](Yin_C_A2237_v1.md#testing-a-filling-on-finite-balls).
In the commuting rows the resulting commutator tests have bounded norm by orthogonality and the shell bound.
In the mixed rows they have bounded norm by \(\|[C_n,\rho_h]\|\le1/n\) for a mark \(h\) of \(H\).
The other rows do not occur.
All tests have rank at most \(N_M=\lceil\exp(C' 2^M)\rceil\) for one fixed \(C'>0\), by the word count and the rank of the first factor.
Hence C2237 (5) gives
\[
                       D_{N_M}(K)\ge c'\sum_{m=m_0}^{M}d_m^{\gamma-1}.
\]
Between \(N_M\) and \(N_{M+1}\) use monotonicity and \(\log N_{M+1}\le C'' 2^M\).
This gives (3).
For trivial \(H\) the rank bound on the tests is only \(O(M)\).
If all \(K_i\) were Hilbert–Schmidt, Cauchy–Schwarz would give an upper bound \(O(\sqrt M)\) for these pairings, whereas the lower bound is at least linear in \(M\) for \(\gamma\le1\).

### The matching upper bound

Take the free tree of rank two in \(H\).
All blocks can be supported on this subgroup of \(H\) since the two free translations preserve its span and the complementary cosets, and we use no other mixed rows.
For the orientation of a mixed row here reverse the input sign from [the sphere construction of C2237](Yin_C_A2237_v1.md#a-flow-with-corrections-on-spheres).

In stage \(m\) take \(2^m\) steps, each using correction \(V_j=2^{-m}B_m\).
The residual cycle after each step interpolates from \(T^{(m)}\) to \(T^{(m+1)}\), with the latter reached at the last step by construction.
At depths \(2^m-1\le j\le 2^{m+1}-2\) both the residual tuple and \(V_j\) have total trace norm \(O(2^{-m\gamma})\) by (6), and bounded ranks independent of \(m\).
Place these corrections and flows on vertices and edges as in C2237.
The pointwise cancellations there use just the consecutive differences and the cycle property, so (1) is filled exactly.
Before the right unitary in each mixed slot, there are \(O(3^j)\) blocks at depth \(j\), counting edges by the shallower endpoint, each of bounded rank and norm at most
\[
                      C 3^{-j}(1+j)^{-\gamma}.
\]
Keeping depths below \(J\) thus costs rank \(O(3^J)\) and leaves operator norm \(O(3^{-J}(1+J)^{-\gamma})\).
Choosing the largest \(J\) for which the rank bound stays below the requested index proves (4).
Summation gives (3) up to constants, and a little-oh bound would contradict (3) since these sums diverge.

The thresholds involve an integral-nullity pencil, including when the relation matrix has the stated gap.
No restriction specific to a smallest fractional matrix is obtained here.

## Current assessment

[Selected decision](#decision-reviewed-skew-thresholds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:43 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed factor criterion, finite rank, exponential approximation, optimal singular value thresholds and universal application. |
| argument | [Argument](#argument) | Kernel vectors, a restriction on factors over arbitrary group algebras, shells, cutoff tests and tree construction. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | Elementary tensor interpretation and the two translation actions. |
| dependency | [C2237](Yin_C_A2237_v1.md#decision-reviewed-cycle-cost) | Singular value test, signs and cancellation in the tree construction and product gap in the application. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of multiplication and separation in the finite trace measure topology for the matrix and product algebras. |
| support | [L4](../ledger/Yin_L_A0004_v1.md#a-group-ring-full-linear-pencil-that-is-analytically-singular) | The three-variable pencil, with the nullity verified directly. |
| support | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Comparison with its projected rows and affiliated factorization. |

### Decision reviewed-skew-thresholds

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:47 |
| status | proved |
| reason | A finite list of factors forces a common integrability condition even after adjoining a group factor. The annular tests and sphere corrections give matching singular value orders. R2203 verifies the endpoints, projection indices and product application. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Mixed factor criterion, finite rank, exponential approximation, optimal singular value thresholds and universal application. |
| argument | [Argument](#argument) | Kernel vectors, a restriction on factors over arbitrary group algebras, shells, cutoff tests and tree construction. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | Elementary tensor interpretation and the two translation actions. |
| dependency | [C2237](Yin_C_A2237_v1.md#decision-reviewed-cycle-cost) | Singular value test, signs and cancellation in the tree construction and product gap in the application. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of multiplication and separation in the finite trace measure topology for the matrix and product algebras. |
| support | [L4](../ledger/Yin_L_A0004_v1.md#a-group-ring-full-linear-pencil-that-is-analytically-singular) | The three-variable pencil, with the nullity verified directly. |
| support | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Comparison with its projected rows and affiliated factorization. |
| review | [R2203](../audits/reviews/Yin_R_A2203_v1.md#finding) | Independent inspection of (1)–(6), the mixed tensor restriction, all compact bounds and the universal product gap. |
