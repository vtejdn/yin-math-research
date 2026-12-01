---
author: Yin
---

# Double-coset reduction of finite cyclic-coset multiplication

This bounded investigation continues [C370 v2](../claims/Yin_C_A0370_v2.md#what-survives-without-ore) for [S_A0002](../strategies/Yin_S_A0002.md#current-allocation) and the original [A0001](../tasks/Yin_T_A0001_v1.md#contract).
It decomposes the actual localized module, proves the needed independence after bounded cutoffs, and supplies a conditional comparison beyond the Ore case.
The division and centralizer hypotheses below are explicit; they are not inferred for the congruence vertices.

## Statement

Let \(G=A*_C B\), where \(C=\langle b\rangle\cong\mathbb Z\), and put
\[
 R=\mathbb C[A],\qquad \Lambda=\mathbb C[C],\qquad
 H_C=\ell^2(C),\quad H_G=\ell^2(G),\quad U=U(G).
\]
Assume the actual division closure \(D=D_A\subset U(A)\) of \(R\) is a division ring.
Use the modules of [C370 v1](../claims/Yin_C_A0370_v1.md#statement),
\[
 X=H_C\otimes_\Lambda\mathbb CG\subset H_G,\qquad
 Y=\mathbb CG\otimes_\Lambda H_C\subset H_G.
 \tag{1}
\]
Choose one representative \(g\) for each double coset \(CgA\), and set
\[
 J_g=C\cap gAg^{-1},\qquad
 J_g'=g^{-1}J_g g\le A,\qquad
 \beta_g(h)=g^{-1}hg\quad(h\in J_g).
 \tag{2}
\]
If \(J_g\ne\{e\}\), write \(J_g=\langle b^{m_g}\rangle\), \(m_g\ge1\), and put \(h_g=g^{-1}b^{m_g}g\).

Multiplication
\[
                         \mu_X:X\otimes_R D\longrightarrow U,
                              \qquad x\otimes d\longmapsto xd
 \tag{3}
\]
is injective if and only if, for every representative with nontrivial \(J_g\), the actual single-leg multiplication map
\[
              \nu_g:\ell^2(J_g')\otimes_{\mathbb C[J_g']}D
                                      \longrightarrow U(A),
                         \qquad f\otimes d\longmapsto fd
 \tag{4}
\]
is injective.
The double cosets with trivial intersection impose no further condition.
In particular (3) is injective under the sufficient hypotheses
\[
                \operatorname{Cent}_D(h_g)=\mathbb C(h_g)
                       \quad\text{for every nontrivial }J_g.
 \tag{5}
\]
The premise that \(D_A\) is a division ring remains part of this sufficient statement.

Under (5), taking adjoints also gives injectivity of \(D\otimes_RY\to U\).
The comparison argument in [C370 v2](../claims/Yin_C_A0370_v2.md#what-survives-without-ore) consequently gives both injections
\[
 X\otimes_RY\longrightarrow H_G\otimes_RH_G,\qquad
 X\otimes_RY\longrightarrow U\otimes_RU
                                      \cong U\otimes_DU.
 \tag{6}
\]
If \(D_B\) is also a division ring and the corresponding conditions hold for both sets of vertex double cosets, every
\[
       T\in\mathcal F_C^{\mathrm{alg}}
             \cap\mathcal F(H_G)I_{\mathbb C[A]}
             \cap\mathcal F(H_G)I_{\mathbb C[B]}
 \tag{7}
\]
has its unique edge primitive in \(\mathcal F_C^{\mathrm{alg}}\).
The two supplied vertex primitives may be unrestricted finite-rank operators, but the target in (7) must still have finite cyclic-coset legs.
Neither the unrestricted finite-rank intersection nor the Tor assertion in SP25 is claimed.

The hypotheses have an actual non-Ore free-group calibration.
They fail at the identity component of the stated congruence vertex because its centralizer contains an independent commuting group element.
That failure concerns the sufficient centralizer certificate, not the multiplication map itself.

## Argument

### The algebraic double-coset decomposition comes first

For each representative \(g\), let \({}_gR\) denote \(R\) as a right \(R\)-module, with left \(\mathbb C[J_g]\)-action through \(\beta_g\).
The map
\[
 \Lambda\otimes_{\mathbb C[J_g]}{}_gR
       \longrightarrow \mathbb C[CgA],\qquad
                        c\otimes r\longmapsto cgr
 \tag{8}
\]
is a \((\Lambda,R)\)-bimodule isomorphism.
Its balancing relation is valid because \(hg=g\beta_g(h)\).
To check injectivity, take representatives \(c\) of \(C/J_g\).
The left side is the direct sum of the spaces \(c\otimes R\).
Their images have the distinct left \(A\)-coset supports \(cgA\), since
\[
                     cgA=c'gA
                  \quad\Longleftrightarrow\quad
                     c'^{-1}c\in J_g.
 \tag{9}
\]
They form exactly the group basis of \(CgA\), proving (8).

The group basis first gives an algebraic bimodule direct sum
\[
                      \mathbb CG=\bigoplus_{CgA}\mathbb C[CgA].
 \tag{10}
\]
Tensoring (10) on the left with \(H_C\) over \(\Lambda\), and then on the right with \(D\) over \(R\), yields
\[
 X\otimes_R D
    \cong
 \bigoplus_{CgA}
          H_C\otimes_{\mathbb C[J_g]}{}_gD.
 \tag{11}
\]
Here \({}_gD\) has the same twisted left action through \(\beta_g\).
Associativity of algebraic tensor products and their commutation with direct sums give (11); no claim about operator ranges is used to establish this decomposition.
The component multiplication map is
\[
                 \mu_g(f\otimes d)=fgd\in U.
 \tag{12}
\]
It is well-defined by the same balancing identity.
Every tensor in (11) has only finitely many nonzero components.

### Bounded cutoffs separate distinct double cosets

Suppose a finite sum of component images vanishes:
\[
             \sum_g F_g=0,\qquad
             F_g=\sum_i f_{g,i}\,g\,d_{g,i},
             \quad f_{g,i}\in H_C,\quad d_{g,i}\in D.
 \tag{13}
\]
We first show that each \(F_g=0\) in \(U\), without assuming injectivity of a component map.
Choose a single positive bounded affiliated unit \(\alpha\in\mathcal N(C)\) such that every \(\alpha f_{g,i}\) is bounded.
For example one may take
\[
                    \alpha=\left(1+\sum_{g,i}|f_{g,i}|^2\right)^{-1/2}
 \tag{14}
\]
in the abelian affiliated algebra of \(C\).
Choose a single positive bounded affiliated unit \(\beta\in\mathcal N(A)\) such that every \(d_{g,i}\beta\) is bounded.
For the affiliated column \(\mathbf d\) consisting of these finitely many \(d_{g,i}\), one may take
\[
                              \beta=(1+\mathbf d^*\mathbf d)^{-1/2}.
 \tag{15}
\]
The matrix spectral-calculus construction, its norm bounds and the fact that both denominators are actual affiliated units are the [retained common bounded-denominator result](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators).
These cutoffs are in the indicated von Neumann algebras; no group-ring Ore denominators are asserted.

The ordered expression
\[
                  \alpha F_g\beta
                    =\sum_i(\alpha f_{g,i})\,g\,(d_{g,i}\beta)
 \tag{16}
\]
is a bounded operator in \(\mathcal N(G)\).
Its Fourier vector is supported in \(CgA\).
For this support claim, if \(u\in\mathcal N(C)\), \(v\in\mathcal N(A)\), approximate \(u\) in \(L^2(C)\) by finite Laurent sums \(u_n\).
Each \(u_ngv\) has Fourier support in \(CgA\), while
\[
                    \|(u-u_n)gv\|_2
                          \le \|u-u_n\|_2\,\|v\|
                          \longrightarrow0.
 \tag{17}
\]
Thus \(ugv\) has that support as well.
This verifies the assertion for every term of (16), without assigning Fourier coefficients to an unbounded product before clearing it.

The subsets \(CgA\) for distinct representatives are disjoint.
Their \(L^2\)-subspaces are orthogonal, so (13)--(16) imply \(\alpha F_g\beta=0\) for each \(g\).
Multiply in the affiliated ring by \(\alpha^{-1}\) on the left and \(\beta^{-1}\) on the right to obtain \(F_g=0\).
Neither cutoff was commuted across \(g\).
The right cutoff may lie outside \(D\), and is used only on the equality of actual operators; no scalar-extension identity with that cutoff is required.

Consequently the images of the components in (11) are independent.
Injectivity of (3) is equivalent to injectivity of every \(\mu_g\).

### A trivial intersection gives an actual Hilbert tensor product

If \(J_g=\{e\}\), the component in (11) is \(H_C\otimes_{\mathbb C}D\).
The map of sets
\[
                            C\times A\longrightarrow CgA,\qquad
                                    (c,a)\longmapsto cga
 \tag{18}
\]
is bijective.
Indeed equality of two images makes \(c'^{-1}c\) lie in \(C\cap gAg^{-1}\), so it is the identity.
Hence (18) induces a unitary of Hilbert spaces
\[
 W_g:\ell^2(C)\,\bar\otimes\,\ell^2(A)
                              \longrightarrow\ell^2(CgA),
                 \qquad \delta_c\otimes\delta_a\longmapsto\delta_{cga}.
 \tag{19}
\]
The bar in (19) denotes the completed Hilbert space tensor product, in contrast to the algebraic tensors in (11).

Take a tensor in the kernel of \(\mu_g\), and write it as
\[
                             z=\sum_{i=1}^n f_i\otimes d_i
 \tag{20}
\]
with \(f_1,\ldots,f_n\) linearly independent over \(\mathbb C\).
Use bounded cutoffs \(\alpha,\beta\) as in (14)--(15).
Multiplication by the injective \(\alpha\) preserves independence of the finite list \(\alpha f_i\).
The equality \(\mu_g(z)=0\) becomes
\[
                        \sum_i(\alpha f_i)g(d_i\beta)=0.
 \tag{21}
\]
For bounded \(u\in\mathcal N(C)\), \(v\in\mathcal N(A)\), the vector \(ugv\) is exactly \(W_g(u\otimes v)\).
This holds first for finite Laurent \(u\), then by (17) and continuity of (19).
Thus (21) says
\[
                         \sum_i\alpha f_i\otimes d_i\beta=0
 \tag{22}
\]
in the Hilbert space tensor product.
Bounded linear functionals on the finite-dimensional span of the independent first factors extract each second factor.
Therefore \(d_i\beta=0\) for every \(i\), and multiplication by the affiliated inverse of \(\beta\) gives \(d_i=0\).
This proves injectivity for every trivial-intersection component.
The argument used the actual Hilbert product and finite tensor independence, not a dimension comparison in a finite group quotient.

### A nontrivial intersection reduces to finitely many cyclic legs

Now let \(J_g=\langle b^m\rangle\), with \(m=m_g\ge1\).
There is an exact finite orthogonal decomposition, also a decomposition of right \(\mathbb C[J_g]\)-modules,
\[
                           H_C=\bigoplus_{r=0}^{m-1}b^r\ell^2(J_g).
 \tag{23}
\]
Conjugation by \(g^{-1}\) identifies \(\ell^2(J_g)\) with \(\ell^2(J_g')\), carrying the generator \(b^m\) to \(h_g\).
It respects the module structure in (11) because its coefficient action is precisely \(\beta_g\).
Consequently the \(g\)-component in (11) is isomorphic to
\[
          \bigoplus_{r=0}^{m-1}
                 \ell^2(J_g')\otimes_{\mathbb C[J_g']}D.
 \tag{24}
\]
Explicitly \(b^rf\otimes d\) is sent in the \(r\)-th summand to \((g^{-1}fg)\otimes d\).
On multiplication in \(U\) this gives
\[
                           b^rfgd=b^rg\,(g^{-1}fg)d.
 \tag{25}
\]
The conjugation in (25) is the actual normal subgroup isomorphism and its affiliated extension, not a commutation of unrelated coefficients.

Let the images of a tensor under the single-leg maps in (24) be \(u_0,\ldots,u_{m-1}\in U(A)\).
Its total product is
\[
                               \sum_{r=0}^{m-1}b^rg\,u_r.
 \tag{26}
\]
The left \(A\)-cosets \(b^rgA\) in (26) are distinct by (9) and the choice of \(0\le r<m\).
Choose one bounded affiliated unit \(t\in\mathcal N(A)\) such that all \(u_rt\) are bounded, by the same column construction as in (15).
If (26) is zero, then
\[
                                \sum_{r=0}^{m-1}b^rg\,(u_rt)=0
 \tag{27}
\]
is an \(L^2\)-identity between vectors with distinct left-coset supports.
Hence every \(u_rt=0\), and \(u_r=0\) in \(U(A)\).
This is a second support separation, now inside one double coset, after a right cutoff of the already combined affiliated coefficients.
The possibly noncommuting \(u_r,t\) were kept in that order.

It follows from (24)--(27) that \(\mu_g\) is injective if \(\nu_g\) is injective.
Conversely, a nonzero kernel tensor for \(\nu_g\) can be placed in just the \(r=0\) summand of (24).
The module isomorphism keeps it nonzero, while (25) makes its product zero.
Thus \(\mu_g\) is injective exactly when \(\nu_g\) is.
Together with the previous two subsections this proves the equivalence in the statement.

### The centralizer hypothesis and the full comparison

For nontrivial \(J_g\), the generator \(h_g\) has infinite order.
The condition (5), with the division property of \(D\), is exactly the hypothesis of the [single cyclic-leg result](../claims/Yin_C_A0370_v2.md#a-conditional-test-for-one-actual-cyclic-leg), applied inside the vertex \(A\).
It makes (4) injective.
That result allows the \(L^2\) cyclic vectors to be unbounded as affiliated functions, and does not assume that those vectors themselves are units.
Thus all component maps are injective under the explicit hypotheses (5), proving (3).

Changing the representative to \(g'=cga\), \(c\in C\), \(a\in A\), leaves \(J_g\) unchanged because \(C\) is abelian, and replaces \(h_g\) by \(a^{-1}h_ga\).
Conjugation by \(a\), a unit of \(D\), carries both sides of (5) to the corresponding sides for \(g'\).
The hypothesis therefore does not depend on the representative.

The actual group division closure \(D\) is stable under adjoints, and \(X^*=Y\).
The conjugate-linear flip
\[
                  x\otimes d\longmapsto d^*\otimes x^*
 \tag{28}
\]
identifies \(X\otimes_R D\) with \(D\otimes_RY\).
It respects balancing: the adjoint of \(xr\otimes d\) has the same image as that of \(x\otimes rd\), using \(r^*\) on the other side.
The multiplication maps commute with taking adjoints.
Hence the left-leg multiplication is injective as well.

The [non-Ore comparison argument in C370 v2](../claims/Yin_C_A0370_v2.md#what-survives-without-ore) now applies.
Its only unresolved inputs were these two localized-leg multiplication injections.
Concretely, flatness of \(Y\) over \(R\) and the injection \(X\to X\otimes_RD\) give
\[
 X\otimes_RY
      \ \hookrightarrow\
       (X\otimes_RD)\otimes_D(D\otimes_RY).
 \tag{29}
\]
The two multiplication injections, and flatness of vector spaces over the division ring \(D\), embed the latter tensor in \(U\otimes_DU\).
Balancing actual inverses identifies \(U\otimes_RU\) with \(U\otimes_DU\).
The composite through \(H_G\otimes_RH_G\) is therefore injective, giving both maps in (6).
This makes no assertion that \(H_G\) is a \(D\)-module or flat over \(R\).
Applying the operator-quotient identification at both vertices and then C370 v1 proves the conditional conclusion (7).

### A non-Ore free-group calibration

The centralizer assumptions have a concrete nonempty application.
Take
\[
                     A=F(b,a),\qquad B=F(b,c),\qquad
                     C=\langle b\rangle,\qquad G=F(b,a,c).
 \tag{30}
\]
This is the actual amalgam along the displayed common free factor.
Both vertex division closures are known division rings by the [free-group theorem](../audits/literature/Lin00/Yin_U004.md#the-division-ring-and-free-field-assertions-are-separate), although their group rings are non-Ore by the [free-subgroup obstruction](../audits/literature/Lin06/Yin_U001.md#free-subgroup-obstruction).

For the vertex \(A\), the identity double coset \(CA=A\) has \(J_e=C\).
Every representative \(g\notin A\) has \(C\cap gAg^{-1}=\{e\}\).
Indeed \(G=A*\langle c\rangle\).
Strip the outer \(A\)-syllables of \(g\), writing \(g=a_0wa_1\) where \(w\) starts and ends with a nonidentity \(\langle c\rangle\)-syllable.
For \(1\ne s\in A\), the reduced expression for
\[
                         gsg^{-1}
                    =a_0w(a_1sa_1^{-1})w^{-1}a_0^{-1}
 \tag{31}
\]
retains nontrivial \(\langle c\rangle\)-syllables.
It is not in \(A\).
This proves the claimed trivial intersections without a general malnormal-edge theorem.

It remains to verify the identity-component centralizer.
Within \(A=\langle b\rangle*\langle a\rangle\), the same normal-form argument shows that an element commuting with a nonzero power of \(b\) belongs to \(C\).
If a bounded \(T\in\mathcal N(A)\) commutes with \(b\), its Fourier coefficients are constant on the conjugation-by-\(b\) orbits.
Square summability makes the coefficient vanish on every infinite orbit.
A finite orbit implies commutation with a nonzero power of \(b\), so its group element belongs to \(C\).
Thus \(T\in\mathcal N(C)\).

For an affiliated \(T\) commuting with \(b\), its bounded transform
\[
                           T(1+T^*T)^{-1/2}
 \tag{32}
\]
also commutes with \(b\), by unitary conjugation and spectral calculus.
It lies in \(\mathcal N(C)\), and recovery from the bounded transform places \(T\) in \(U(C)\).
The reverse inclusion is immediate, so
\[
                        \operatorname{Cent}_{U(A)}(b)=U(C).
 \tag{33}
\]
The [free-subgroup descent theorem C169](../claims/Yin_C_A0169_v1.md#statement) then gives
\[
                    \operatorname{Cent}_{D_A}(b)
                       =D_A\cap U(C)=D_C=\mathbb C(b).
 \tag{34}
\]
This verifies (5) for every actual double coset at \(A\), and the identical argument works at \(B\).
Thus the new comparison does apply to an actual non-Ore pair of vertices.
The whole group in (30) is free and already satisfies the complex Atiyah conjecture.
This is a calibration of the comparison mechanism beyond Ore, not new group coverage.

### The strong hypothesis fails in the congruence calibration

Return to the vertex
\[
 V=\ker\bigl(\operatorname{SL}_3(\mathbb Z)\to
                      \operatorname{SL}_3(\mathbb F_3)\bigr),
 \qquad b=I+3E_{12},\qquad a=I+9E_{13}.
 \tag{35}
\]
The group elements \(a,b\) commute and generate \(\mathbb Z^2\), by the faithful integer-matrix formula
\[
                            b^m a^n=I+3mE_{12}+9nE_{13}.
 \tag{36}
\]
The division closure, whatever its division property may be, contains \(a\).
But \(a\notin\mathbb C(b)\): an equality would put the bounded group unitary \(a\) in \(U(C)\cap\mathcal N(V)=\mathcal N(C)\), whereas its Fourier vector is \(\delta_a\) with \(a\notin C\).
Equivalently the two independent Haar coordinates in \(\mathbb Z^2\) cannot represent one as a rational function of the other.

The identity double coset has \(J_e=C\), so (5) there would require
\[
                         \operatorname{Cent}_{D_V}(b)=\mathbb C(b).
 \tag{37}
\]
The element \(a\) explicitly contradicts (37).
Thus the present sufficient hypothesis is false in that concrete calibration, not merely unverified.
This observation does not assert that \(D_V\) is a division ring, that its single-leg map fails, or that its full vertex comparison fails.
It says only that the strong centralizer-equality certificate proved here cannot establish them.

### Remaining scope

The module decomposition and bounded support separations reduce the complete multiplication question to the actual cyclic intersections (4).
They neither assume scalar group-ring Ore clearing nor extend the free-ideal counterexample from C370 v2 to the special modules \(X,Y\).
The centralizer equality (5) is a sufficient certificate for those single-leg maps, while the equivalence (3)--(4) remains useful if another certificate is supplied.
For the congruence vertex a replacement would have to handle its larger centralizer without assuming the missing relation descent.
That replacement is not pursued in this unit.

Even when all conditions above hold at both vertices, the finite-rank target in (7) still belongs to \(\mathcal F_C^{\mathrm{alg}}\).
The proof does not remove that target restriction, pass from density to algebraic membership, or prove the unrestricted Tor comparison.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:19 |
| status | open |
| reason | The exact double-coset reduction, conditional non-Ore comparison and actual free-group and congruence calibrations await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the full localized-leg injection with the cyclic-intersection maps, centralizer sufficient conditions, operator comparison and both calibration boundaries. |
| argument | [Argument](#argument) | Whole algebraic module decomposition, bounded-cutoff separations, trivial and nontrivial components, adjoint passage, non-Ore free calibration and explicit failure of the strong congruence-vertex premise. |

### Decision reviewed-double-coset-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:33 |
| status | proved |
| reason | Independent review verifies the exact double-coset equivalence, the conditional comparison, the actual non-Ore free calibration and the explicit failure of the strong congruence-vertex premise. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire localized-leg equivalence, centralizer sufficient conditions, conditional operator comparison and both calibration boundaries. |
| argument | [Argument](#argument) | Whole algebraic decomposition, both support separations, trivial and nontrivial components, adjoint passage and actual calibrations. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0276_v1.md#double-coset-equivalence-and-its-conditional-comparison) | Complete statement and argument with exact existing module and source interfaces; no unrestricted target or congruence-vertex application is inferred. |

## Current assessment

[Selected decision](#decision-reviewed-double-coset-comparison)
