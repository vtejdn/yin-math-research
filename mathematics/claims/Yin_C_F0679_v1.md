---
author: Yin
---

# Finite equations for scalar observations with variable upper triangular couplings

<a id="statement"></a>
## One family of equations independent of the spectral level

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the following extension of [the finite equations for a trace](Yin_C_F0493_v1.md#statement).
Let \(A_0(w),\ldots,A_g(w)\) be a rational square tuple of order \(p\), [strictly expanding](Yin_C_F0424_v1.md#statement) off finitely many levels, with at least one nonzero noise.
Here \(w\) is the indeterminate and \(z\) a numerical level.
The index zero always denotes the drift.
Put \(C_j=I_p\otimes A_j\) on \(p\) copies, \(P=p^2\), and use the trace row \(b\) sending \((x_i)_{i=1}^p\) to \(\sum_i(x_i)_i\).
Fix a finite ordered list of noisy strictly expanding square complex tuples \(U^i=(U^i_j)_{j=0}^g\) of orders \(q_i\).
Noisy means some \(U^i_j\ne0\) for \(j>0\).
The list may have repetitions and can be empty.
Each tuple may vary in a sufficiently small neighborhood of its prescribed value, independently of \(z\).
The same letters act on the diagonal and off-diagonal blocks.

Consider square upper triangular systems \(H(z)\) in the following block notation for a tuple,
\[
       H_j(z)=\begin{pmatrix}
          C_j(z)& * & \cdots & *\\
             & U^1_j & \cdots & *\\
             &       &\ddots & *\\
             &       &        & U^r_j
             \end{pmatrix},
      \qquad a=(b,\ *,\ldots,\ *) .                                  \tag{1}
\]
The entries marked by stars are arbitrary numerical channel maps, possibly depending on the level.
For one prescribed bound on their norms all bounds below can be taken uniform over them.
Use constants on compact sets off finitely many base points.
The neighborhoods in the conclusion may shrink on enlarging the compact sets.
A sequence of tuples tending to their prescribed values is therefore allowed on each fixed compact set.

Fix \(0<\rho<1/2\).
A system here consists of complex finite-dimensional spaces \(V,H_{\rm out},L\), coefficient maps \(D_j:V\to H_{\rm out}\), and an observation \(T:V\to L\).
Use \(K=\bigcap_{j>0}\ker D_j\), \(V_0=K^\perp,\ V_1=\ker T,\ P_0=\pi_{(D_0 K)^\perp},\ P_1=I\).
Write the [weighted inequality for two types of sites](Yin_C_F0494_v1.md#statement) as
\[
 \begin{split}
       G_s&=P_s\left(D_0 E_s+\sum_{j>0}D_j(E_0+E_1)\right),\\
       &(1-v)(\dim G_0-\dim E_0)+v(\dim G_1-\dim E_1)>0                \tag{2}
 \end{split}
\]
for \(E_s\subseteq V_s\) not both zero and every \(\rho\le v\le1-\rho\).
All projections here are orthogonal.

There are two systems with the following simultaneous properties.

* The first has a square tuple \(B_j(z)\) of the form (1) with possibly several copies of each \(U^i\), observation \(\ell(z)\) with values in \(\mathbb C\), and zero joint noise kernel.
  Its restriction to the first block is \(C_j,b\).
  It satisfies (2).
  There are bounded maps \(F,E\) on the input and output of (1) into this system with
  \[
                 B_j F=E H_j,\qquad \ell F=a .                       \tag{3}
  \]
  On the first block they are the identical inclusions and have zero components in the added blocks.
  They need not be injective elsewhere.
* The second system \(D_j,T\) is **independent of \(z\) and of all the stars in (1)**.
  It depends on \(\rho\), the prescribed rational tuple and the list of constant tuples, including their varying values.
  It has \(D_0\) injective on \(K,\ K\cap\ker T=0\) and satisfies (2).
  Its dimensions are fixed.
  There are bounded maps \(Y,Z,u\) from the respective input, output and observation spaces of the first system with
  \[
              D_jY=Z B_j,\qquad TY=u\ell.                             \tag{4}
  \]
  The maps \(\pi_{K^\perp}Y,\ Z,\ u\) have uniformly bounded left inverses.

All system maps and maps in (3) and (4) can be taken continuous in the parameters on these compact regions, rational in the level, the tuple entries varied here and the free couplings, using fixed matrix sizes and bounded degrees.
The coefficient and observation maps of the two systems themselves are independent of the stars and can be chosen with their off-diagonal blocks fixed, even under the variations of \(U^i\).
In the second system the kernel \(K\) and \(D_0 K\) are fixed.
The exclusions and compact neighborhoods can be chosen before the bound on the stars.
The estimates do not require a lower bound on any nonzero coupling.

The issue in (4) is preservation of the injectivity after adding the auxiliary layers.
Using a different basis of measured rows at every level alone would not give fixed equations to which the [common reconstruction](Yin_C_F0495_v1.md#statement) could be applied.
We give a direct linear proof, including the quotient of two consecutive spaces of finite equations.

<a id="argument"></a>
<a id="coupling"></a>
## Appending one diagonal type

A map from one system \(D,T\) to another \(D',T'\) consists of three linear maps \(F,E,J\) with \(D'_j F=E D_j\) and \(T' F=J T\).
In an exact sequence require exactness on each of the three spaces.
The dimensions of the input and equation spaces of a system can differ.

Let \(U\) denote one noisy strict square tuple on input and output copies of \(\mathbb C^q\), without an observation.
For a system \(D,T\) let
\[
  \begin{split}
   \mathcal A_U(D,T)&=
       \bigoplus_{j=0}^g\operatorname{Hom}(\mathbb C^q,H_{\rm out})
                  \ \oplus\ \operatorname{Hom}(\mathbb C^q,L),\\
   \partial_{D,T}(X,Y')&=
          \big((D_j X-Y' U_j)_{j=0}^g,\ T X\big),\quad
            X:\mathbb C^q\to V,\quad Y':\mathbb C^q\to H_{\rm out},\\
   \mathcal B_U(D,T)&=\mathcal A_U(D,T)/\operatorname{ran}\partial_{D,T}.
  \end{split}                                                         \tag{5}
\]
These quotients record exactly the simultaneous changes of an added column of coefficients and its observation by triangular input and output changes.

Suppose \(D_0\) is injective on \(K,\ K\cap\ker T=0\) and (2) holds.
The map \(\partial_{D,T}\) is injective.
Indeed, for a solution of its zero equations let \(E_1=\operatorname{ran}X\) and \(E_0=\pi_{K^\perp}E_1\).
Then \(E_1\subseteq\ker T\) and \(\dim E_0=\dim E_1\).
The full coefficient image span of \(E_1\) is \(\operatorname{ran}Y'\) since the images of the \(U_j\) span the output.
The kernel of \(X\) is taken by the \(U_j\) into the kernel of \(Y'\), so nonshrinkage of \(U\) gives \(\operatorname{rank}Y'\le\operatorname{rank}X\).
The two projected image spans in (2) have dimensions at most \(\operatorname{rank}Y'\), since the lost parts in \(K\) have no noise and their drift is projected away on the unobserved sites.
This forces \(X=0\) by (2), and then \(Y'=0\).

Choose representatives \((C_{j,t},D'_t)\) of a basis of \(\mathcal B_U(D,T)\), \(1\le t\le h\), and form the system
\[
   \widehat D_j=\begin{pmatrix}D_j & (C_{j,t})_{t=1}^h\\
                                  0 & I_h\otimes U_j\end{pmatrix},
              \qquad \widehat T=(T,(D'_t)_{t=1}^h).                   \tag{6}
\]
Here the notation in the upper right concatenates the \(h\) column blocks.
At \(h=0\) keep the old system.
For nearby parameters satisfying the same hypotheses, the same representatives still work by injectivity and the nonvanishing of the determinant of their concatenation with (5).
We will take coordinate representatives by completing independent columns of the matrix of \(\partial_{D,T}\).

An arbitrary added column \((C_j',D'')\) with this diagonal type maps into (6) by a map of systems extending the identity on the old spaces.
In fact write
\[
          (C_j',D'')=\partial_{D,T}(X,Y')
                          +\sum_t c_t(C_{j,t},D'_t),
\]
with all noise and drift entries understood.
Send the added input \(v\) to \((Xv,(c_tv)_t)\), and its output \(w'\) to \((Y'w',(c_tw')_t)\), with the old observation space unchanged.
Inserting these columns in the three map equations gives the assertion.
This also works after a map \((F,E,J)\) from a preceding system if the given column is first pushed forward using \(E\) on each coefficient and \(J\) on its observation.
The operations have bounded norms on bounded sets whenever the displayed concatenated matrix has inverse bounded there.

<a id="weighted"></a>
## Preserving the weighted inequality

The joint noise kernel of (6) is the old \(K\) with zero added coordinates, since the noises of \(U\) have jointly trivial kernel by [the strict noise margins](Yin_C_F0424_v1.md#pairs).
Its drift image is the old \(D_0 K\).
Thus the injectivity requirements remain true.

Consider test spaces \(\widehat E_s\) in (2) for the enlarged tuple, let \(E_s\) be their intersections with the old inputs, and let \(F_s\) be their projections to the added coordinates.
The intersections are admissible in the old test.
The enlarged image spaces contain the old \(G_s\) and project onto
\[
           (I_h\otimes U_0) F_s+
                \sum_{j>0}(I_h\otimes U_j)(F_0+F_1) .
\]
Each of these latter spaces has dimension at least \(\dim F_s\) by [strict amplification](Yin_C_F0424_v1.md#amplification).
The dimensions of \(\widehat E_s\) are \(\dim E_s+\dim F_s\).
Hence failure of (2) for a nonzero pair would force both intersections zero, equality in both projected tests, and injectivity of projection on both image spaces.
In particular \(F_s\) has equality for the full repeated tuple.
By the equality description in strict amplification it has the form \(L_s\otimes\mathbb C^q\) for a subspace \(L_s\subseteq\mathbb C^h\).
The noise images alone then span \(L_s\otimes\mathbb C^q\) in the added output because \(U\) is noisy and strict.
The two tests of equality give both \(L_0\subseteq L_1\) and \(L_1\subseteq L_0\).
Take any nonzero vector \(c\) in their common space.

The observed test space \(\widehat E_1\) is a graph, so over \(c\otimes v\) its old coordinate is \(Xv\) for a linear \(X\).
The observed image space is also a graph, with old coordinate \(Y'w'\) over \(c\otimes w'\).
This is the image space where no output coordinates are projected away.
Inclusion of the drift and noise images and vanishing of the observation on \(\widehat E_1\) give
\[
         D_jX+\sum_t c_t C_{j,t}=Y'U_j,\qquad
                   TX+\sum_t c_t D'_t=0.
\]
This says the combination indexed by \(c\) is zero in (5), which contradicts the choice of representatives.
Thus (6) preserves (2) for the whole interval of weights.
In particular the argument works when the old tuple has a nonzero common noise kernel.

<a id="exact"></a>
## An exact sequence after adding the copies

Consider an exact sequence of systems
\[
                 0\longrightarrow M_1
                 \xrightarrow{i} M_2\xrightarrow{q'} M_3
                           \longrightarrow0                           \tag{7}
\]
where the three systems satisfy the preceding hypotheses.
Keep \(U\) the same on all three.
The spaces in the domain of \(\partial\) and the spaces \(\mathcal A_U\) in (5) form exact sequences using postcomposition with the respective maps of (7).
These maps commute with the three \(\partial\)'s.
Consequently
\[
                0\longrightarrow \mathcal B_U(M_1)
                \longrightarrow \mathcal B_U(M_2)
                \longrightarrow \mathcal B_U(M_3)
                \longrightarrow0                                    \tag{8}
\]
is exact.
Indeed if an image from the first space in the middle is \(\partial_2(X,Y')\), its projection is zero and injectivity of \(\partial_3\) forces \((X,Y')\) to come from the first domain.
Thus its class in the first space is zero.
If a class in the middle projects to zero, subtract a \(\partial_2\) image of a lift of the corresponding pair in the third domain to obtain a representative from the first space.
Surjectivity at the end follows by lifting representatives.

Each map of systems induces a map between their enlargements (6).
Use the column formula after (6) on each representative, pushing forward by the given map.
The induced map of added coordinates is precisely the map in (8) tensored with \(I_q\).
The induced maps respect composition.
In fact the image of the new column for a composite solves the same decomposition equations whether the two maps are applied successively or at once, and the decomposition is unique by (5) and the choice of representatives.
The zero map induces zero by the same uniqueness.
Thus the two enlarged maps have composite zero.
They are upper triangular with the old maps on the upper diagonal and the maps of (8) tensored with \(I_q\) on the lower diagonal.
On inputs and outputs, injectivity of the first map and surjectivity of the second follow from the two diagonal sequences.
Their dimensions add by (7) and (8).
The observation spaces and their maps are unchanged.
This proves exactness of the enlarged sequence.

<a id="evaluation"></a>
## The initial exact sequence at the spectral level

For the unextended system \(C_j(z),b\) the joint noise kernel is zero.
An input subspace with no dimension gain for the full coefficients must be \(L'\otimes\mathbb C^p\) by strict amplification.
If \(L'\ne0\), the trace row does not vanish identically on this subspace.
Hence (2) holds.
Indeed the two gains are nonnegative by nonshrinkage, and equality of the observed gain forces \(E_1=0\).
If \(E_0\ne0\) the noise images then give a positive observed gain.
Denote this system by \(M(z)\).

Use the [minimum of the row boundary](Yin_C_F0493_v1.md#minimum) and [the translates of a minimizing row space](Yin_C_F0493_v1.md#saturation) in \(\mathbb C(w)^{1\times P}\).
To avoid confusing a layer with that construction's scalar multiples of the trace, write \(B_*\subset\mathbb C(w)\) for its finite space \(U'\).
The three row spaces at integer \(m\) are
\[
  Q_m=\sum_{j=0}^m w^j Q_*,\qquad
  R_m=\{r:rC_j\in Q_m\ (0\le j\le g)\},\qquad
  S_m=\sum_{j=0}^m w^j B_* b .
\]
Use their complex linear duals for the three coordinates, with coefficient maps dual to \(r\mapsto r C_j\), and observation dual to inclusion of \(S_m\).
Write this system \(M_m\).
By [the dual argument](Yin_C_F0493_v1.md#dual), \(M_m\) satisfies (2) and the two injectivity conditions for every sufficiently large \(m\).

We verify that the dimensions of \(Q_m,R_m,S_m\) have successive increments \(P,P,1\), respectively, for all large \(m\).
For \(Q_m\) the increment is nonincreasing because multiplication by \(w\) maps \(Q_m/Q_{m-1}\) onto \(Q_{m+1}/Q_m\).
The [full spans and dimension estimates (6)–(8)](Yin_C_F0493_v1.md#noise) give \(\dim Q_m=P(m+1)+O(1)\), since the coefficient field here is \(\mathbb C(w)\).
Thus the integer increments eventually equal \(P\).
The same holds for \(R_m\) by the constant boundary \(\dim Q_m-\dim R_m=b_*\).
For \(S_m\) use the same monotonicity and growth of slope one by any nonzero element of \(B_*\) and a common denominator of its basis.
Fix \(m\) so all these conclusions hold, with \(M_{m-1}\) also satisfying the two injectivity conditions and (2).

The identity \(wR_{m-1}\subseteq R_m\) follows by multiplying each row equation by \(w\).
Multiplication of rows by \(w-z\) therefore gives three injective linear maps from the row spaces at \(m-1\) into those at \(m\).
Their duals give a surjective system map \(q_z:M_m\to M_{m-1}\).
The coefficient maps commute with the scalar multiplier and so does the inclusion of \(S_{m-1}\).
Evaluation of \(Q_m,R_m\) against numerical columns at \(z\), and of \(f b\) against a scalar by its coefficient \(f(z)\), gives a system map \(i_z:M(z)\to M_m\).
All three components are injective off finitely many levels.
Indeed both \(Q_m,R_m\) span the full rational row space for large \(m\) by the full spans above, and \(B_*\) contains a nonzero function.
Exclude the poles and the losses of these ranks.
The composite is zero by evaluation of \(w-z\).
The increments just proved give exactness in
\[
                  0\longrightarrow M(z)\xrightarrow{i_z}M_m
                           \xrightarrow{q_z} M_{m-1}\longrightarrow0. \tag{9}
\]
In particular the quotient in (9) is a single fixed system with the required weighted inequality.
This is the reason for taking two consecutive orders in the finite calculation.

<a id="iteration"></a>
## Uniformity after all the additions

Apply (6) to (9) successively for the tuples \(U^i\) in order.
At each step the old first system is square and has zero joint noise kernel, and its enlargement has both properties as proved above.
The other two systems keep their original joint noise kernels and drift images there.
Thus (7)–(8) apply again at every step.
The map induced by \(i_z\) at the end is injective on all three spaces.
This gives (4).
If the input image of a vector belongs to \(K\), then by (4) and injectivity of \(Z\) all its input noise images under \(B_j\) vanish.
The zero joint noise kernel of the first system gives the zero vector.
This proves injectivity also after projection to \(K^\perp\).

To obtain (3), start with the identity on the first block of (1).
Push each next column forward by the preceding system map, then apply the column decomposition after (6).
The map on the scalar observation stays identity.
This gives (3) by induction, including arbitrary coefficients between added layers.
Every direction in the kernel of \(F\) is invisible to the scalar observation, but no conclusion on its size is needed.

For the choices of representatives, first keep the given \(U^i\) at their prescribed values.
In the first system of (9) and its enlargements, take a fixed coordinate complement for (5) at a generic level at each step.
The square determinants selecting these complements are rational and nonzero off finitely many points, since the rank of \(\partial\) is its domain dimension by the weighted inequality.
For the other two systems take fixed coordinate complements independent of \(z\) throughout.
On a compact set avoiding the finitely many exclusions, decrease the neighborhoods of the \(U^i\) so all the selected determinants stay bounded away from zero and all those tuples remain strictly expanding and noisy.
Strict expansion persists by compactness of the Grassmannians and the fixed positive least margins in the required ranks.
The full maps in (4) and the projected input map have fixed positive least stretch on the compact set, by continuity and injectivity.
Finite matrix inversion and the displayed column formulas now give all the boundedness, rationality and degree assertions.
This proves the statement.

## Current assessment

[Selected decision](#decision-common-equations-reviewed)

## Assessment history

### Decision common-equations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T03:56 |
| status | open |
| reason | The proposed finite systems use exactness after each added layer. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform systems](#statement) | Both systems, the two sets of maps and their simultaneous uniformity for arbitrary upper triangular couplings. |
| argument | [Adding columns](#argument) | Column decomposition, weighted inequality, exactness, evaluation and iteration. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for recovering observations in the presence of auxiliary layers. |
| dependency | [the finite equations for a trace](Yin_C_F0493_v1.md#statement) | Finite equations for the rational repeated block with its trace row. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Definition of the strict tuple and its noise. |
| dependency | [weighted inequality for two types of sites](Yin_C_F0494_v1.md#statement) | Two spaces of inputs and the weights for the gain test. |
| dependency | [common reconstruction](Yin_C_F0495_v1.md#statement) | Use of a common system independent of the level as motivation. |
| dependency | [the strict noise margins](Yin_C_F0424_v1.md#pairs) | Full noise image and trivial noise kernel of a strict noisy tuple. |
| dependency | [strict amplification](Yin_C_F0424_v1.md#amplification) | Nonshrinkage and classification of equality on repeated copies. |
| dependency | [minimum of the row boundary](Yin_C_F0493_v1.md#minimum) | Choice of the finite minimizing row space and its scalar subspace. |
| dependency | [the translates of a minimizing row space](Yin_C_F0493_v1.md#saturation) | Constancy of the row boundary for the translates. |
| dependency | [the dual argument](Yin_C_F0493_v1.md#dual) | Weighted gain and injectivity conditions at the two large orders. |
| dependency | [full spans and dimension estimates (6)–(8)](Yin_C_F0493_v1.md#noise) | Rational spans and linear dimension growth. |

### Decision common-equations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:02 |
| status | proved |
| reason | The two adjacent row orders give exactness on input, output and observation. The independent review verifies that the weighted gain excludes a kernel in the column decomposition and is preserved by adding all representative columns, so the exact sequence and the uniform bounds persist through the list. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform systems](#statement) | Both systems, the two sets of maps and their simultaneous uniformity for arbitrary upper triangular couplings. |
| argument | [Adding columns](#argument) | Column decomposition, weighted inequality, exactness, evaluation and iteration. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for recovering observations in the presence of auxiliary layers. |
| dependency | [the finite equations for a trace](Yin_C_F0493_v1.md#statement) | Finite equations for the rational repeated block with its trace row. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Definition of the strict tuple and its noise. |
| dependency | [weighted inequality for two types of sites](Yin_C_F0494_v1.md#statement) | Two spaces of inputs and the weights for the gain test. |
| dependency | [common reconstruction](Yin_C_F0495_v1.md#statement) | Use of a common system independent of the level as motivation. |
| dependency | [the strict noise margins](Yin_C_F0424_v1.md#pairs) | Full noise image and trivial noise kernel of a strict noisy tuple. |
| dependency | [strict amplification](Yin_C_F0424_v1.md#amplification) | Nonshrinkage and classification of equality on repeated copies. |
| dependency | [minimum of the row boundary](Yin_C_F0493_v1.md#minimum) | Choice of the finite minimizing row space and its scalar subspace. |
| dependency | [the translates of a minimizing row space](Yin_C_F0493_v1.md#saturation) | Constancy of the row boundary for the translates. |
| dependency | [the dual argument](Yin_C_F0493_v1.md#dual) | Weighted gain and injectivity conditions at the two large orders. |
| dependency | [full spans and dimension estimates (6)–(8)](Yin_C_F0493_v1.md#noise) | Rational spans and linear dimension growth. |
| review | [Independent review](../audits/reviews/Yin_R_F0683_v1.md#finding) | Independent review of finite equations for a trace with variable upper triangular couplings. |
