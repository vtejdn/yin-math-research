---
author: Yin
---

# Rational subprojections and angular contractivity on a large subspace

The [rank approximation in C830](Yin_C_A0830_v1.md#statement) allows the exceptional subspace to have a projection outside the division closure.
Here we give conditions under which that projection may itself be rational.
For [A0003](../tasks/Yin_T_A0003_v3.md#contract) this yields angular contractivity on a fixed large subspace for each approximation.
We identify the extra boundedness condition on these approximations that gives contractivity on the entire space.

## Statement

For a discrete group \(J\), use left convolution, the canonical trace summed on matrix diagonals, the affiliated algebra \(U_J\), the actual division and \(*\)-regular closures \(D_J,R_J\) of \(\mathbb CJ\) there, and the rank distance of [C830](Yin_C_A0830_v1.md#statement).
Call a projection rational if its entries lie in \(D_J\).
Consider the property
\[
 \begin{gathered}
   \text{for every matrix projection }p\text{ over }R_J
   \text{ and every }\epsilon>0\text{ there is a rational projection }q\le p\\
                           \text{with }\operatorname{tr}(p-q)<\epsilon .         \tag{1}
 \end{gathered}
\]
This holds when \(D_J=R_J\).

1. Property (1) passes from \(N\triangleleft G\) to \(G\) if \(G/N\) is amenable with a right-invariant total order.
   It also passes to directed unions.
   No rank denominator or nilpotence hypothesis is needed.
   Under (1), for any projection \(p\) over \(R_J\) and any rectangular matrix \(C\) over \(R_J\) with \(Cp\) defined, one may require in addition that \(Cq\) be over \(D_J\).
   In particular each matrix over \(R_J\) agrees with a rational matrix on the image of a rational projection of arbitrarily small trace deficit.

2. Now let \(G\) be finitely generated, put \(U=U_G\) and take \(u\in U\) satisfying the unrestricted finite-rank equation of A0003.
   Write \(V=2P_u-I_2\) for its graph symmetry and
   \[
            O=\operatorname{Div}_{U((z))}(\mathbb CG[z])\cap U[[z]]
   \]
   for a central variable \(z\).
   A lift means \(f\in M_2(O)\) with \(f(0)=V\).
   For a projection \(e\in M_2(D_G)\), let
   \[
         a_{f,e}(r)=\mathbb P_\theta\{\|f(r\exp(i\theta))e\|\le1\},
   \]
   with uniform angle and the evaluations of [C174](Yin_C_A0174_v1.md#statement), ignoring a countable exceptional set.
   For each such \(e\) the following are equivalent.
   * Some lift has \(\limsup_{r\downarrow0}a_{f,e}(r)>1/2\).
   * \(Ve\) is over \(D_G\).
   * Some lift satisfies \(f(z)e=Ve\) identically as a formal series, with equality also on evaluation outside a countable set and \(a_{f,e}(r)=1\) for every \(r>0\).

   In fact every lift passing the first test satisfies the identity in the third test.
   Thus if (1) holds, for every \(\epsilon>0\) there is such an \(e\) with \(\operatorname{tr}e>2-\epsilon\) and a lift isometric on its image outside the exceptional set.
   The projection and lift can depend on \(\epsilon\), but for each choice the projection is fixed over all radii and angles.

3. Fix a finite marking \(X_j=\lambda(g_j)\).
   A matrix \(B\in M_2(D_G)\) has size at most \(n\) in the following test if
   \[
              B=\alpha L^{-1}\beta,\qquad
              L=L_0+\sum_j L_j X_j
   \]
   with \(L\) an affiliated unit of size at most \(n\) and all the displayed coefficient matrices complex, including \(\alpha,\beta\).
   For every \(n\ge1\) there is a number \(\delta_n>0\) depending only on the marking and \(n\).
   For any \(u\) as in part 2, if \(V\) has rational agreements \(Be=Ve\) of size at most \(n\) with \(\operatorname{tr}e\) arbitrarily close to two, then \(V\) itself has such a realization of size at most \(n\).
   More precisely all these agreements with \(\operatorname{tr}e>2-\delta_n\) use the same matrix \(B\).
   No rationality of \(e\) is necessary for this last assertion.

   Consequently \(u\in D_G\) if and only if the agreements exist for arbitrarily small deficits at some **fixed** size.
   Equivalently one may use the angular tests of part 2 for arbitrarily large rational projections in trace, with the sizes of \(Ve\) uniformly bounded.
   Allowing unbounded sizes in part 2 does not decide deletion.
   For example (1) holds for the binary lamplighter, which has [solutions outside the division closure](Yin_C_A0788_v1.md#statement) and has torsion.

## Argument

### Keeping the coefficients rational on a subprojection

Assume (1) for \(J\).
In affiliated column modules take the graph of \(C\) restricted to the image of \(p\), namely the image of \(\binom p{Cp}\).
Its projection is over \(R_J\) by matrix relative inversion, and its dimension is \(\operatorname{tr}p\) by the first coordinates.
Apply (1) to that projection and denote the resulting rational subprojection by \(b\).
Write \(H,K\) for the first and last block rows of \(b\).
Then \(K=CH\), \(Hb=H\), and \(H\) is injective on the image of \(b\).
Therefore
\[
            T=(H^*H+I-b)^{-1}H^*,\qquad q=HT
\]
are rational by [Gram elimination](Yin_C_A0132_v1.md#argument).
Indeed \(H^*H\) has support \(b\), so \(TH=b\) and \(q\) is the range projection of \(H\).
It lies below \(p\) with trace \(\operatorname{tr}b\), and \(Cq=KT\) is rational.
This proves the extra assertion of part 1, including simultaneous control of finitely many coefficient matrices by stacking them.

### Leading coordinates for a projected kernel

Assume (1) for \(N\) and write \(Q=G/N\).
Let \(P\in M_m(R_G)\) be a projection.
By [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), there are a matrix \(X\) over \(\mathbb CG\) with \(n\) columns and a coordinate map \(J\) selecting its first \(m\) input entries such that
\[
                  \operatorname{im}P=J\ker X,\qquad
       \operatorname{tr}_G P=m-\operatorname{rk}_G X+\operatorname{rk}_G X' ,
\]
where \(X'\) drops these columns.
Indeed the omitted kernel under the coordinate map is \(\ker X'\).
Use the finite coset matrices \(X_F,X'_F\) with lifts \(g_h,\ h\in Q\), as in [C830](Yin_C_A0830_v1.md#a-leading-coordinate-of-the-finite-image).
Take a finite \(S\subset Q\) containing \(1\) and all degrees of \(X\).
For nonempty finite \(F\subset Q\), apply \(J\) at each input position of \(\ker X_F\) and call its image \(W\subseteq(U_N^m)^F\).
The two coset estimates of C830 give
\[
 \begin{split}
             \dim_N W&=m|F|-\operatorname{rk}_N X_F+\operatorname{rk}_N X'_F\\
             &\ge |F|\operatorname{tr}_G P-(|SF|-|F|)\operatorname{rk}_G X .     \tag{2}
 \end{split}
\]

Order \(F\) increasingly and filter \(W\) by requiring successive coordinates to vanish.
As in [C830, (6)](Yin_C_A0830_v1.md#a-leading-coordinate-of-the-finite-image), some \(u\in F\) has a leading projection \(p\in M_m(R_N)\) of trace at least \(\dim_N W/|F|\).
Explicitly let \(K\) project onto the kernel of \(X_F\) with the added equations that \(J\) vanishes at the positions preceding \(u\).
Write \(J_h\) for applying \(J\) at position \(h\).
For \(C=J_u K\), the dimension lost in this step of the filtration is the trace of \(p=CC^\dagger\), and \(H=K C^\dagger\) lifts \(p\) to the kernel.
All these matrices are over \(R_N\).
In particular
\[
                X_F H=0,\qquad J_h H=0\ (h<u),\qquad J_u H=p .
\]
By the preceding paragraph choose a rational projection \(q\le p\) over \(D_N\) with trace loss less than \(\eta>0\) and \(Hq\) over \(D_N\).

Form over \(D_G\)
\[
            B=\sum_{h\in F} g_h J_h H q\,g_u^{-1},\qquad
                b=g_u q g_u^{-1}.
\]
Then \(PB=B\), since lifting the whole column \(Hq\) by the same formula without the selection \(J\) gives columns killed by \(X\), by the finite multiplication rule.
Also \(Bb=B\), its constant term is \(b\), and its remaining degrees are positive in the order.
The [positive-degree unit of C830, (5)](Yin_C_A0830_v1.md#matrices-supported-in-positive-degrees) gives an inverse over \(D_G\) for \(A=B+I-b\).
Now \(B=Ab\), so \(A b A^{-1}\) is a rational idempotent of rank \(\operatorname{tr}_N q\) with image contained in that of \(P\).
Its range projection is rational by [the idempotent formula in C830](Yin_C_A0830_v1.md#inverses-in-the-rank-closure).
By (2) the trace loss is at most
\[
                      \operatorname{rk}_G X\frac{|SF|-|F|}{|F|}+\eta.
\]
The left Følner condition and arbitrary \(\eta\) prove (1) for \(G\).
Directed unions follow from the finite expressions for the entries of \(P\), since supports, adjoints and relative inverses are preserved under subgroup inclusions.
This completes part 1.

### Contractivity after a rational projection

By [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion), \(u\in R_G\).
The graph projection is the range projection of \(\binom 1u\) and thus belongs to \(M_2(R_G)\).
The matrix \(V\) is unitary and has a lift by [C141](Yin_C_A0141_v1.md#statement).
If \(Ve\) is rational and \(f_0\) is any lift, put
\[
                              f=Ve+f_0(I-e).
\]
This is a lift, since the two constant matrices \(Ve,e\) are over \(D_G\).
It agrees with \(V\) on the image of \(e\) wherever evaluated with these expressions.
The exceptional sets and invariance under changes of expression are as in [C143](Yin_C_A0143_v1.md#statement).
This gives the unit probability assertion.
Part 1 with \(p=I_2,\ C=V\) supplies the claimed large projections when (1) holds.

For the other direction, suppose \(f\) passes the strict test.
The event is measurable by the argument of [C174](Yin_C_A0174_v1.md#the-angular-probability-bound) applied after multiplication by \(e\).
Write
\[
                   f(z)e=Ve+\sum_{\ell\ge1} z^\ell C_\ell .
\]
Suppose \(C_m\ne0\) at the first nonzero positive degree \(m\).
Put \(B_\ell=eV^* C_\ell\).
Let \(h\) be the first index from \(m\) through \(2m-1\) with \(B_h\ne0\), or \(h=2m\) if none exists.
In the latter case \(B_{2m}\) may be zero.

By [the Laurent asymptotics of C143](Yin_C_A0143_v1.md#statement), along \(z\to0\) outside a countable set with \(z/|z|\to\omega\),
\[
 \frac{(f(z)e)^*f(z)e-e}{|z|^h}
       \ \longrightarrow\
        2\operatorname{Re}(\omega^h B_h)
                   +\mathbf1_{\{h=2m\}} C_m^* C_m
                           \quad\text{in measure}.                              \tag{3}
\]
Indeed all lower cross terms vanish by choice of \(h\), and the product of the two varying parts starts at degree \(2m\) in the radial parameter.
The order bound on the left at a contractive evaluation is nonpositivity, since \(f(z)e\) vanishes on the complementary subspace.
Thus every limiting direction of such evaluations gives a nonpositive right side by closedness of the order in measure, as in [C174](Yin_C_A0174_v1.md#a-unitary-constant-coefficient-and-the-first-varying-term).

If \(B_h\ne0\) this confines the limiting directions to a set of normalized arc length at most \(1/2\).
Indeed discard the positive term and take a bounded compression by the affiliated unit
\(d=(I+B_h^*B_h+B_h B_h^*)^{-1/2}\).
The bounded matrix \(d B_h d\) is nonzero, so some vector has nonzero quadratic form \(c\) by polarization.
Then \(\operatorname{Re}(\omega^h c)\le0\).
If \(B_h=0\), necessarily \(h=2m\) and the remaining positive term is nonzero, so no limiting direction is possible.
By compactness, at sufficiently small radii every good direction outside the countable exception lies in any prescribed open neighborhood of the indicated closed set.
As in C174 this contradicts the strict upper limiting probability.

We conclude \(f(z)e=Ve\) as a formal series.
Since \(e\) is rational, the product is in \(M_2(O)\), so [C141](Yin_C_A0141_v1.md#statement) on constant series gives \(Ve\in M_2(D_G)\).
Its evaluation agrees off a countable set with the constant by C143.
This finishes part 2.

### A fixed size forces agreement on the whole space

For fixed \(n\) pad smaller realizations with identity blocks and zeros.
Two matrices \(B_1,B_2\) of size at most \(n\) have difference
\(\alpha L^{-1}\beta\) with a pencil of size \(2n\), by taking the two pencils on the diagonal.
Consequently
\[
                 2n+\operatorname{rk}(B_1-B_2)
                    =\operatorname{rk}
                      \begin{pmatrix}L&\beta\\ \alpha&0\end{pmatrix}.            \tag{4}
\]
Allow all complex scalar parameters on the right, even singular \(L\).
The sublevels at \(2n+1/j\) for positive integers \(j\) are a decreasing sequence of Zariski closed sets by [C128](Yin_C_A0128_v1.md#statement).
These are polynomial matrices with bounded coefficients in a fixed finite von Neumann algebra.
The sets stabilize by [Noetherianity of the finite scalar parameter space](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs), so for some \(j_0\) that sublevel is already the sublevel at \(2n\).
Thus any two distinct outputs in (4) are at rank distance greater than \(1/j_0\).
This uses a gap **above** a rank, without requiring a gap below full rank.

Take \(\delta_n=1/(2j_0)\).
Any two such agreements with trace deficit less than \(\delta_n\) have distance less than \(2\delta_n\), by comparison with \(V\), and hence are the same matrix.
For arbitrarily small deficits this common matrix equals \(V\) by faithfulness of rank.
Now \(V\) rational is equivalent to \(u\in D_G\) by [C174](Yin_C_A0174_v1.md#statement), using its constant lift in the forward direction and Gram inversion on the graph column in the reverse direction.
Every rational \(V\) has a fixed finite realization by [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) applied to its entries and block sums.
Taking \(e=I_2\) proves necessity of both bounded-size tests.
For sufficiency in the angular test take \(B=Ve\) by part 2.

Finally the binary lamplighter has locally finite normal lamp group, with quotient infinite cyclic.
A finite group has both actual closures equal to its group algebra by finite dimensionality and spectral calculus on finite spectra.
Thus (1) holds for the lamps by directed unions and for the lamplighter by part 1.
By [C788, (4)](Yin_C_A0788_v1.md#the-binary-lamplighter) its actual closures differ.
Accordingly some solution has the large-projection conclusion for every deficit but no bounded sizes and no strict angular test on the whole space.
This example does not address the torsion-free case.

## Current assessment

[Selected decision](#decision-partial-review)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T20:04 |
| status | open |
| reason | The rational subprojections, angular test on a projection and fixed-size separation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, including the quantitative independence of the separation constant from the input and the torsion example. |
| argument | [Argument](#argument) | Graph restriction, (2), leading coordinates, expansions through (3), alternative first degrees, (4) and the example. |
| dependency | [C830](Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) | Finite coset estimates, leading coordinates, the positive-degree unit and rational idempotent images. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Matrix relative inverses, projected kernels and dimension differences. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram inversion in the actual division closure. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation and the actual regular closure. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Finite affine realizations. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | Full graph criterion, order in measure, measurability and the angular bound. |
| dependency | [C141](Yin_C_A0141_v1.md#statement) | Constant terms, lifts and constant series. |
| dependency | [C143](Yin_C_A0143_v1.md#statement) | Laurent asymptotics, ordinary evaluation and equality of expressions. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed rank sublevels at fixed support. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | The26b, Lemma 10.31.3 for the scalar parameter ring. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Actual failure in the binary lamplighter. |

### Decision partial-review

| Field | Value |
| --- | --- |
| date | 2026-12-16T20:08 |
| status | open |
| reason | The independent reading found no error conditional on the cited inputs. The review of their supporting evidence is incomplete, including the regular and tensor interfaces, affine and Laurent evaluation, measure topology, rank sublevels and the lamplighter obstruction in C173. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, including the quantitative independence of the separation constant from the input and the torsion example. |
| argument | [Argument](#argument) | Graph restriction, (2), leading coordinates, expansions through (3), alternative first degrees, (4) and the example. |
| dependency | [C830](Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) | Finite coset estimates, leading coordinates, the positive-degree unit and rational idempotent images. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Matrix relative inverses, projected kernels and dimension differences. |
| dependency | [C132](Yin_C_A0132_v1.md#argument) | Gram inversion in the actual division closure. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The unrestricted equation and the actual regular closure. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Finite affine realizations. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | Full graph criterion, order in measure, measurability and the angular bound. |
| dependency | [C141](Yin_C_A0141_v1.md#statement) | Constant terms, lifts and constant series. |
| dependency | [C143](Yin_C_A0143_v1.md#statement) | Laurent asymptotics, ordinary evaluation and equality of expressions. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed rank sublevels at fixed support. |
| dependency | [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | The26b, Lemma 10.31.3 for the scalar parameter ring. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Actual failure in the binary lamplighter. |
| review | [R785](../audits/reviews/Yin_R_A0785_v1.md#finding) | Partial review of all three deductions at the stated dependency interfaces. The remaining checks are listed in the finding. |
