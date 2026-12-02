---
author: Yin
---

# Free-factor rational descent and relative annihilators in a mixed affiliated closure

## Statement

Let \(G=K*H\), where \(K\) is nontrivial, finitely generated and torsion-free, and \(H=F(a,b)\).
Write \(N_J=\mathcal N(J)\), \(U_J=U(N_J)\), and \(D_J=\operatorname{Div}_{U_J}(\mathbb CJ)\), using the actual canonical subgroup inclusions into \(U_G\).
Let
\[
 R=\operatorname{Div}_{U_G}(\operatorname{alg}(U_K,D_H)),
 \qquad E_H:N_G\longrightarrow N_H.
\]
The assertions are as follows.

1. For every bounded selfadjoint \(y\in R\) and every \(z\in\mathbb C\) with \(\operatorname{Im}z>0\),
   \[
                   E_H((z-y)^{-1})\in D_H.                \tag{1}
   \]
2. The actual intersection satisfies
   \[
                              R\cap U_H=D_H,\qquad D_G\cap U_H=D_H.     \tag{2}
   \]
3. For every projection \(p\in R\), one has \(E_H(p)\in D_H\).
   For every \(x\in R\) and every nonzero projection \(e\in N_H\),
   \[
                              xe=0\quad\Longrightarrow\quad x=0.
                                                               \tag{3}
   \]

The last assertion uses C384's actual kernel-projection conclusion for \(R\).
No regularity or division assumption is made on \(D_K\).
These statements concern the specified enlarged ring \(R\); they do not prove that \(D_G\) is regular or a division ring.

In particular, for \(r=(1-t)^{-1}\), \(1\ne t\in K\), and arbitrary \(A,B,C\in\mathbb CG\), the actual expression \(x=A-BrC\) belongs to \(R\).
It cannot annihilate any nonzero projection from \(N_H\) unless \(x=0\).
If its own kernel projection belongs to \(N_H\), it is consequently either zero or the unit, with no restriction on the support of \(B\).
This closes that specific free-factor test from [C381](Yin_C_A0381_v1.md#statement).

## Inputs and comparison with the earlier versions

[C384's accepted mixed-closure decision](Yin_C_A0384_v1.md#decision-reviewed-mixed-closure) supplies actual regularity of \(R\) and the actual kernel-projection construction for every scalar in \(R\).
Only the relative annihilator conclusion below needs that kernel recovery; the conditional-resolvent and intersection arguments are supplied directly here.
[C385's accepted finite-pencil decision](Yin_C_A0385_v1.md#decision-reviewed-fixed-pencil-limit) supplies measure-limit membership in \(D_H\) for a selected inverse entry at fixed finite matrix size and fixed finite-dimensional group-ring coefficient space, without convergence of the other entries or coefficient parameters.

[BBL21-U001](../audits/literature/BBL21/Yin_U001.md#bbl21-u001), specifically its upper-half-plane-subordination-without-a-kernel-hypothesis section, supplies the bounded interior analytic interface detailed next.
The [FK86 finite-tracial measure topology](../audits/literature/FK86/Yin_U001.md#fk86-u001) supplies continuity of actual affiliated products and linear operations.
The [Lin93 free-group division theorem](../audits/literature/Lin93/Yin_U001.md#lin93-u001) supplies exactly the actual \(D_H\) for \(H=F(a,b)\), with no division assertion for the unspecified vertex \(K\).
Canonical subgroup inclusions and bounded factor functional calculus have the actual meaning retained in [v1's operator conventions](Yin_C_A0381_v1.md#inputs-and-operator-conventions).

The earlier [single-coset proof and controls](Yin_C_A0381_v1.md#decision-reviewed-single-coset-descent) remain at their fixed scope.
The [finite-word obstruction in v2](Yin_C_A0381_v2.md#decision-reviewed-finite-word-obstruction) remains valid: no nonzero scalar or finite-column left multiplier from \(\operatorname{alg}(N_K,\mathbb CH)\) bounds its specified two-coset cyclic inverse.
The present proof uses finite mixed descriptors, interior subordination and selected bounded resolvent entries; it does not assert the existence of one of those excluded normalizers.
Neither earlier version nor its independent review supplies the new chain's review.

## The interior source interface

The selected original is BBL21, arXiv:1903.09002v2, 15 May 2020, 15 pages.
The title page, Section 2 conventions on PDF p.2, equations (3.1)--(3.2) in the bounded subordination prelude on p.5, and equation (3.7) and the separate boundary theorem on p.8 were directly read for this use.
The precise retained interface is [the new interior-subordination section of BBL21-U001](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis).

For bounded selfadjoint \(Y_K,Y_H\) in a finite tracial von Neumann algebra, free over a common unital von Neumann subalgebra \(B\), it supplies
\[
 \operatorname{Im}\omega_H(Z)\ge\operatorname{Im}Z>0,
\]
and
\[
 E_{W^*(B,Y_H)}((Z-Y_K-Y_H)^{-1})
                         =(\omega_H(Z)-Y_H)^{-1},
 \qquad Z\in\mathbb H^+(B).                              \tag{4}
\]
The source's notation \(B\langle Y_H\rangle\) is this von Neumann generated algebra for a bounded selfadjoint variable.
Its boundary hypothesis that an expected kernel projection have a bounded positive inverse is not a hypothesis of (4).
The existence, positivity and interior resolvent identity are accepted external analytic inputs at these precise hypotheses; their original analytic foundations are not independently rebuilt here.
Only bounded selfadjoint matrix variables are used below.

## The same closure has bounded factor generators

Set \(R_0=\operatorname{Div}_{U_G}(\operatorname{alg}(N_K,\mathbb CH))\).
Then
\[
                                  R_0=R.                 \tag{5}
\]
For every \(a\in U_K\), put \(h=(1+a^*a)^{-1}\in N_K\).
It is an actual affiliated unit, and \(ah\in N_K\), by polar decomposition and the scalar bound \(s/(1+s^2)\le1/2\).
The actual equality \(a=(ah)h^{-1}\) puts \(U_K\) in \(R_0\).
The canonical subgroup inclusion preserves actual inverses, so the division closure of \(\mathbb CH\) in \(U_H\) also lies in \(R_0\).
This proves \(R\subset R_0\); the reverse inclusion follows from \(N_K\subset U_K\) and \(\mathbb CH\subset D_H\).
Both rings are stable under adjoint, since their generators are and adjoints preserve actual invertibility.
Thus every element used below has a finite rational expression in bounded elements belonging to the two factors, with every inverse gate defined in the actual affiliated ring.

## A bounded selfadjoint descriptor with an actual unit auxiliary block

First construct, for every such scalar rational expression \(f\), a representation
\[
                f=uQ^{-1}v,\qquad
                u\in\mathbb C^{1\times n},\quad
                v\in\mathbb C^{n\times1},                \tag{6}
\]
where \(Q\) is an actual unit over \(U_G\) and every entry of \(Q\) lies in the bounded vector space \(N_K+\mathbb CH\).
The representation uses finitely many entries from these factors.
The following recursion gives (6) without evaluating an undefined inverse.

For an atom \(a\in N_K\cup\mathbb CH\), take
\[
 Q_a=\begin{pmatrix}1&-a\\0&1\end{pmatrix},\qquad
 u_a=(1,0),\qquad v_a=(0,1)^{\mathsf T}.
\]
Its upper-right inverse entry equals \(a\), and the triangular matrix is always an actual unit.
Complex constants are covered by the same construction.
For a sum, take the block diagonal \(Q=\operatorname{diag}(Q_1,Q_2)\), row \(u=(u_1,u_2)\), and column \(v=(v_1,v_2)^{\mathsf T}\).
For a product, take
\[
 Q=\begin{pmatrix}Q_1&-v_1u_2\\0&Q_2\end{pmatrix},\qquad
 u=(u_1,0),\qquad v=(0,v_2)^{\mathsf T}.
\]
The upper-right block of its inverse is \(Q_1^{-1}v_1u_2Q_2^{-1}\), so the output is \(f_1f_2\), in that order.
The off-diagonal block added to \(Q\) is a complex constant matrix.
For an adjoint, use \(Q^*\), \(v^*\), and \(u^*\).

At an inverse gate, \(f=uQ^{-1}v\) is an actual affiliated unit by the premise of that gate.
Set
\[
                   J=\begin{pmatrix}0&u\\v&Q\end{pmatrix}.
\]
The auxiliary block \(Q\) has Schur complement \(-uQ^{-1}v=-f\), so block elimination in the actual affiliated ring makes \(J\) an actual unit.
Its upper-left inverse entry is \(-f^{-1}\).
Therefore \(f^{-1}=(-e_1^*)J^{-1}e_1\), fixing the sign and keeping the outer row and column complex constants.
All entries added at this step are bounded factor entries or complex constants.
This proves the finite representation (6).

Now let \(y=y^*\in R\cap N_G\), and choose (6) for \(y\).
Define
\[
 T=\begin{pmatrix}0&Q\\Q^*&0\end{pmatrix},\qquad
 b=2^{-1/2}(v^*,u),\qquad A=-T.
\]
The matrix \(T\) is bounded selfadjoint and an actual affiliated unit, with
\[
 T^{-1}=\begin{pmatrix}0&(Q^*)^{-1}\\Q^{-1}&0\end{pmatrix}.
\]
Thus
\[
 bT^{-1}b^*=\tfrac12\big(v^*(Q^*)^{-1}u^*+uQ^{-1}v\big)
                  =\tfrac12(y^*+y)=y.
\]
The bounded selfadjoint descriptor
\[
                 L=\begin{pmatrix}0&b\\b^*&A\end{pmatrix}
                                                               \tag{7}
\]
has auxiliary block \(A\) an actual unit and Schur complement
\[
                              -bA^{-1}b^*=y.              \tag{8}
\]
No bounded inverse for \(A\) is asserted.

Choose a decomposition \(Q=Q_K+Q_H\), with entries of \(Q_K\) in \(N_K\) and entries of \(Q_H\) in \(\mathbb CH\).
Form \(T_K,T_H\) from these matrices in the same off-diagonal manner, so \(T=T_K+T_H\).
Assign the constant outer row and column in (7) to the \(K\)-part.
This gives the exact decomposition
\[
 L=Y_K+Y_H,\qquad
 Y_K=\begin{pmatrix}0&b\\b^*&-T_K\end{pmatrix}\in M_s(N_K)_{\rm sa},
 \qquad
 Y_H=\begin{pmatrix}0&0\\0&-T_H\end{pmatrix}\in M_s(\mathbb CH)_{\rm sa},
                                                               \tag{9}
\]
where \(s=1+2n\) is fixed.
The two whole matrix algebras \(M_s(N_K),M_s(N_H)\) are free over \(B=M_s(\mathbb C)\) for the entrywise canonical trace expectation.
Indeed, expanding each entry of an alternating product of centered matrices gives scalar-trace alternating centered products from the original free factors.
No internal freeness of the coefficient tuple inside \(N_K\) is required.
Use the normalized amplified trace to match the source's trace-state convention.

## A single bounded resolvent entry survives the singular auxiliary limit

Fix \(z\in\mathbb C\) with \(\eta=\operatorname{Im}z>0\), and put
\[
                Z_\varepsilon=\operatorname{diag}(z,i\varepsilon I_{s-1}),
                       \qquad \varepsilon>0.
\]
Its imaginary part is positive and boundedly invertible, so \(Z_\varepsilon\in\mathbb H^+(B)\).
Since \(L\) is bounded selfadjoint, \(Z_\varepsilon-L\) is a boundedly invertible matrix.
Let
\[
 r_\varepsilon=((Z_\varepsilon-L)^{-1})_{11}.
\]
The bounded auxiliary inverse exists, and the block inverse formula gives
\[
 D_\varepsilon=b(i\varepsilon I-A)^{-1}b^*,\qquad
 r_\varepsilon=(z-D_\varepsilon)^{-1}.                    \tag{10}
\]
The scalar spectral formula yields
\[
 \operatorname{Im}D_\varepsilon
       =-\varepsilon b(A^2+\varepsilon^2I)^{-1}b^*\le0.
\]
Consequently \(\operatorname{Im}(z-D_\varepsilon)\ge\eta\), and
\[
                           \|r_\varepsilon\|\le\eta^{-1}. \tag{11}
\]
For this standard bounded inverse estimate, both \(z-D_\varepsilon\) and its adjoint are bounded below by \(\eta\); the latter bound gives dense range, and the former gives closed range.
The estimate concerns only the top-left entry; no uniform bound on the full inverse descriptor is needed.

Because \(A=A^*\) is an actual affiliated unit, its spectral projection at zero is zero.
On every fixed spectral cut \(|A|\ge\delta>0\),
\[
                 (i\varepsilon I-A)^{-1}\longrightarrow-A^{-1}
\]
in norm, while the trace of the complementary cut tends to zero as \(\delta\downarrow0\).
Hence this convergence holds in measure in the finite amplified algebra.
Continuity of multiplication in the actual affiliated measure topology and (8) give \(D_\varepsilon\to y\) in measure.
Let \(r=(z-y)^{-1}\in N_G\); it is bounded with \(\|r\|\le\eta^{-1}\).
The exact resolvent identity is
\[
                 r_\varepsilon-r
                     =r_\varepsilon(D_\varepsilon-y)r.     \tag{12}
\]
The middle factor times the fixed bounded \(r\) tends to zero in measure.
Uniform boundedness of the left factor preserves that convergence: on any defining right spectral cutoff for the product, its operator norm is multiplied by at most \(\eta^{-1}\).
Thus \(r_\varepsilon\to r\) in measure.

The uniform bound (11) upgrades this convergence to \(L^2\).
Indeed, for \(T=r_\varepsilon-r\), one has \(\|T\|\le2\eta^{-1}\); a projection \(e\) with \(\|Te\|\le\delta\) gives
\[
 \|T\|_2^2=\|Te\|_2^2+\|T(1-e)\|_2^2
             \le\delta^2+4\eta^{-2}\tau(1-e).
\]
Measure convergence supplies such cuts with both terms arbitrarily small.
The trace-preserving expectation is an \(L^2\)-contraction, so
\[
                     E_H(r_\varepsilon)\longrightarrow E_H(r)
                                   \quad\text{in }L^2.    \tag{13}
\]
This is the only expectation-limit passage used here.
It is not a claim that conditional expectation is continuous for arbitrary unbounded measure limits.

## Passing from the generated subalgebra to the full factor

Set \(\mathcal A_K=M_s(N_K)\), \(\mathcal A_H=M_s(N_H)\), and \(C_H=W^*(B,Y_H)\subset\mathcal A_H\).
Let \(M_0=W^*(B,Y_K,Y_H)\).
For every bounded \(w\in M_0\),
\[
                         E_{\mathcal A_H}(w)=E_{C_H}(w).  \tag{14}
\]
To prove this, first take a finite word in \(B,Y_K,Y_H\).
Center its factor blocks over \(B\) and expand to alternating centered words plus an element of the algebra generated by \(B,Y_H\).
Every reduced term with a centered \(K\)-block has zero conditional expectation onto the whole \(\mathcal A_H\).
One can check this by pairing with an arbitrary bounded element of \(\mathcal A_H\), centering the boundary product over \(B\), and applying amalgamated freeness and the faithful trace.
Thus the expectation of the original word belongs to the algebra generated by \(B,Y_H\).

Finite words are \(L^2\)-dense in \(M_0\).
The expectation onto \(\mathcal A_H\) is \(L^2\)-contractive, and the \(L^2\)-closure of \(C_H\) is closed, so its value on any bounded \(w\in M_0\) lies in \(L^2(C_H)\).
That value is bounded; equivalently it is fixed by the expectation onto \(C_H\), so it belongs to \(C_H\).
The tower identity \(E_{C_H}\circ E_{\mathcal A_H}=E_{C_H}\) now proves (14).
This argument uses bounded operators and trace Hilbert spaces only.

The full descriptor resolvent is a bounded element of \(M_0\).
Apply (4), (9), and (14) to obtain the exact matrix identity
\[
 E_{\mathcal A_H}((Z_\varepsilon-L)^{-1})
                   =(\omega_H(Z_\varepsilon)-Y_H)^{-1}.   \tag{15}
\]
The matrix \(\omega_H(Z_\varepsilon)\) has complex entries and imaginary part at least \(\operatorname{Im}Z_\varepsilon>0\).
Therefore the matrix on the right before inversion is a bounded actual unit over \(N_H\).
Its entries belong, for all \(\varepsilon\), to one fixed finite-dimensional complex space
\[
 F=\operatorname{span}_{\mathbb C}\{1,(Y_H)_{ij}:1\le i,j\le s\}
                                                    \subset\mathbb CH.
\]
Neither boundedness nor convergence of the scalar entries of \(\omega_H(Z_\varepsilon)\) as \(\varepsilon\downarrow0\) is assumed.
The top-left entry of (15) is \(E_H(r_\varepsilon)\).

Choose \(\varepsilon=1/n\).
The actual matrices in (15) have fixed size \(s\), fixed coefficient space \(F\), and the selected inverse entry converges in measure by (13).
The accepted [C385 fixed-pencil theorem](Yin_C_A0385_v1.md#statement) therefore yields
\[
                              E_H((z-y)^{-1})\in D_H,
\]
which is (1).
This uses exactly one inverse entry's convergence, not convergence of the full inverse or of the subordination parameters.

## Actual intersection descent

First let \(y=y^*\in R\cap N_H\).
For any fixed \(z\in\mathbb C^+\), its resolvent lies in \(N_H\), so (1) gives \((z-y)^{-1}\in D_H\).
This is a nonzero actual unit; inversion in the actual division ring then gives
\[
                         y=z-((z-y)^{-1})^{-1}\in D_H.
\]

For arbitrary \(x\in R\cap U_H\), put
\[
                     h=(1+x^*x)^{-1},\qquad k=xh.
\]
Then \(h,k\in R\cap N_H\), \(h=h^*\) is an actual affiliated unit, and \(\|k\|\le1/2\).
The selfadjoint result puts \(h\) in \(D_H\).
The real and imaginary parts of \(k\) are bounded selfadjoint elements of \(R\cap N_H\), hence are also in \(D_H\).
Thus \(k\in D_H\), and \(x=kh^{-1}\in D_H\).
The reverse inclusion \(D_H\subset R\cap U_H\) is part of the definitions, proving (2).
In particular \(D_G\cap U_H=D_H\), since \(D_H\subset D_G\subset R\).

## Expected projections and the relative annihilator conclusion

For any projection \(p\in R\), the exact spectral identity at \(z\in\mathbb C^+\) is
\[
                  (z-p)^{-1}=z^{-1}+\frac{p}{z(z-1)}.
\]
Applying (1) and bounded conditional expectation gives
\[
             E_H(p)=z(z-1)E_H((z-p)^{-1})-(z-1)\in D_H.    \tag{16}
\]
One fixed choice, such as \(z=i\), suffices.
No general preservation assertion for all bounded rational elements under \(E_H\) is used or claimed here.

Now let \(x\in R\), and use [C384's kernel construction](Yin_C_A0384_v1.md#passing-through-mixed-inverses) to put its actual kernel projection \(p=p_{\ker x}\) in \(R\).
If \(xe=0\) for a nonzero projection \(e\in N_H\), then \(e\le p\).
Therefore \((1-p)e=0\), and the bounded \(N_H\)-bimodularity of \(E_H\) gives
\[
                             (1-E_H(p))e=0.               \tag{17}
\]
By (16), the first factor in (17) belongs to the actual division ring \(D_H\).
If it were nonzero, its actual inverse would force \(e=0\).
Hence \(E_H(p)=1\), and trace preservation and faithfulness give \(\tau(1-p)=0\), so \(p=1\) and \(x=0\).
This proves (3).

## Remaining Task boundary

The intersection argument does not assert \(D_G=R\).
In fact \(R\) was deliberately enlarged by all of \(U_K\), so kernel recovery in \(R\) does not give kernel recovery in \(D_G\).
A nonzero kernel projection of an arbitrary \(x\in D_G\) is not known to dominate a nonzero projection from the free factor \(N_H\).
Thus the relative annihilator conclusion does not exclude arbitrary group-ring zero divisors or prove the full complex strong Atiyah assertion.
It also does not settle the [universal A0003 contract](../tasks/Yin_T_A0003_v3.md#contract).
No abstract injectivity theorem for \(U_K*_{\mathbb C}N_H\to U_G\) has been inferred from this actual-ring argument.
The complete assembly and its exact source and dependency interfaces were independently checked in [R320](../audits/reviews/Yin_R_A0320_v1.md#whole-finding), separately from the earlier C384 and C385 reviews.


## Assessment history

### Decision free-factor-descent-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:53 |
| status | open |
| reason | The complete descriptor, interior-subordination and selected-limit chain awaits independent whole-argument inspection; the original division closure's regularity and the universal Task remain unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded selfadjoint resolvent expectations, both actual subgroup intersections, expected projections and the strong scalar relative-annihilator conclusion, including unrestricted B in the original one-inverse test. |
| argument | [Bounded generators](#the-same-closure-has-bounded-factor-generators) | Actual equality of the two inverse closures and legitimate bounded factor representations. |
| argument | [Selfadjoint descriptor](#a-bounded-selfadjoint-descriptor-with-an-actual-unit-auxiliary-block) | Every syntax gate, constant outer borders, inverse-gate sign, Hermitian block multiplication, actual auxiliary invertibility and the exact two-factor decomposition. |
| argument | [Singular auxiliary limit](#a-single-bounded-resolvent-entry-survives-the-singular-auxiliary-limit) | Dissipative Schur bound on one entry, actual spectral measure limit, ordered resolvent identity, uniform boundedness, L2 convergence and the bounded expectation passage. |
| argument | [Full-factor expectation](#passing-from-the-generated-subalgebra-to-the-full-factor) | Amplified freeness, finite-word and L2 proof of the larger-factor expectation identity, fixed finite pencil and exact C385 application. |
| argument | [Actual intersection](#actual-intersection-descent) | Bounded selfadjoint descent, unbounded transforms and actual inverse recovery, including D_G intersect U_H. |
| argument | [Relative annihilators](#expected-projections-and-the-relative-annihilator-conclusion) | Exact projection resolvent, expected projections, actual kernel recovery in R, division-ring cancellation and faithful trace. |
| argument | [Task boundary](#remaining-task-boundary) | No equality D_G=R, no original group division-closure regularity, no arbitrary kernel domination by an H projection and no abstract free-product injection. |
| dependency | [Actual mixed closure](Yin_C_A0384_v1.md#decision-reviewed-mixed-closure) | Actual R kernel projections and regularity, at its independently accepted scope. |
| dependency | [Selected finite-pencil limits](Yin_C_A0385_v1.md#decision-reviewed-fixed-pencil-limit) | Arbitrary fixed finite size and coefficient space with only the selected inverse entry converging in measure. |
| dependency | [Interior subordination](../audits/literature/BBL21/Yin_U001.md#bbl21-u001) | The upper-half-plane-subordination-without-a-kernel-hypothesis section: exact v2 pp.2,5,8, equations (3.1),(3.2),(3.7), bounded selfadjoint variables free over M_s(C), and accepted external analytic foundations; no boundary atom hypothesis is used. |
| dependency | [Measure topological algebra](../audits/literature/FK86/Yin_U001.md#fk86-u001) | Joint continuity of products and linear operations in the actual finite-tracial affiliated ring, without continuity of conditional expectation on arbitrary measure limits. |
| dependency | [Actual free-group division ring](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Actual division-ring property for the specified free factor H only. |

### Decision reviewed-free-factor-descent

| Field | Value |
| --- | --- |
| date | 2026-12-02T12:06 |
| status | proved |
| reason | Independent whole-chain inspection verifies the interior-resolvent and fixed-pencil assembly, both actual subgroup intersections, expected projections and all relative annihilators in the enlarged ring, closing the unrestricted-coefficient free-factor test while preserving the original Task gap. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded selfadjoint resolvent expectations, both actual subgroup intersections, expected projections and the strong scalar relative-annihilator conclusion, including unrestricted B in the original one-inverse test. |
| argument | [Bounded generators](#the-same-closure-has-bounded-factor-generators) | Actual equality of the two inverse closures and legitimate bounded factor representations. |
| argument | [Selfadjoint descriptor](#a-bounded-selfadjoint-descriptor-with-an-actual-unit-auxiliary-block) | Every syntax gate, constant outer borders, inverse-gate sign, Hermitian block multiplication, actual auxiliary invertibility and the exact two-factor decomposition. |
| argument | [Singular auxiliary limit](#a-single-bounded-resolvent-entry-survives-the-singular-auxiliary-limit) | Dissipative Schur bound on one entry, actual spectral measure limit, ordered resolvent identity, uniform boundedness, L2 convergence and the bounded expectation passage. |
| argument | [Full-factor expectation](#passing-from-the-generated-subalgebra-to-the-full-factor) | Amplified freeness, finite-word and L2 proof of the larger-factor expectation identity, fixed finite pencil and exact C385 application. |
| argument | [Actual intersection](#actual-intersection-descent) | Bounded selfadjoint descent, unbounded transforms and actual inverse recovery, including D_G intersect U_H. |
| argument | [Relative annihilators](#expected-projections-and-the-relative-annihilator-conclusion) | Exact projection resolvent, expected projections, actual kernel recovery in R, division-ring cancellation and faithful trace. |
| argument | [Task boundary](#remaining-task-boundary) | No equality D_G=R, no original group division-closure regularity, no arbitrary kernel domination by an H projection and no abstract free-product injection. |
| dependency | [Actual mixed closure](Yin_C_A0384_v1.md#decision-reviewed-mixed-closure) | Actual R kernel projections and regularity, at its independently accepted scope. |
| dependency | [Selected finite-pencil limits](Yin_C_A0385_v1.md#decision-reviewed-fixed-pencil-limit) | Arbitrary fixed finite size and coefficient space with only the selected inverse entry converging in measure. |
| dependency | [Interior subordination](../audits/literature/BBL21/Yin_U001.md#bbl21-u001) | The upper-half-plane-subordination-without-a-kernel-hypothesis section: exact v2 pp.2,5,8, equations (3.1),(3.2),(3.7), bounded selfadjoint variables free over M_s(C), and accepted external analytic foundations; no boundary atom hypothesis is used. |
| dependency | [Measure topological algebra](../audits/literature/FK86/Yin_U001.md#fk86-u001) | Joint continuity of products and linear operations in the actual finite-tracial affiliated ring, without continuity of conditional expectation on arbitrary measure limits. |
| dependency | [Actual free-group division ring](../audits/literature/Lin93/Yin_U001.md#lin93-u001) | Actual division-ring property for the specified free factor H only. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0320_v1.md#whole-finding) | Entire three-part statement, all seven arguments, source interface and new C384/C385 applications, with exact operator, bounded-limit and original-Task boundaries. |

## Current assessment

[Selected decision](#decision-reviewed-free-factor-descent)
