---
author: Yin
---

# Metric changes on projected solution spaces and unbounded graphs

In [A0009](../tasks/Yin_T_A0009_v1.md#contract) a Schur pivot may have an unbounded affiliated inverse and a divergent logarithm.
We evaluate the metric of the resulting graph by two ordinary logarithms of bounded matrices, always taking their difference at positive scales.
The algebraic counterpart computes the dimension of the very same space by a difference of two Sylvester ranks.
We use the finite-system construction of [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) in the general tracial setting.

## Statement

Let \((\mathcal M,\tau)\) be finite with a faithful normal tracial state, \(U=L^0(\mathcal M)\), and let \(\mathcal A\subseteq\mathcal M\) be a unital \(*\)-subalgebra.
Use summed matrix trace \(\mathrm t\), tracial rank \(r\) and
\[
 F_a(X)=\tfrac12\mathrm t\log(X^*X+a^2 I),\qquad
 h_a(X)=\mathrm t\big(a^2(X^*X+a^2 I)^{-1}-\pi_{\ker X}\big),\quad a>0
\]
for a bounded matrix \(X\).

### Projecting a solution space

**Definition.**
For \(S\in M_{p,n}(\mathcal A)\) and \(C\in M_{l,n}(\mathcal A)\) write \(D=\binom{S}{C}\), \(P=\pi_{\ker S}\).
Let \(E\) be the projection onto the closure of the image of \(CP\).
It represents the solutions \(y=Cz,\ Sz=0\) on right affiliated columns.
For a positive boundedly invertible \(G\in M_l(\mathcal M)\) define its logarithmic volume on this space by
\[
             V_E(G)=\tfrac12\mathrm t_E\log(EGE|_E)
\]
using the original matrix trace restricted to the corner.
The zero corner contributes zero.
Then
\[
 \mathrm t(E)=r(D)-r(S),\qquad
 V_E(G)=\lim_{\substack{b\downarrow0\\a/b\to0}}
 \left[F_a\binom{S}{bG^{1/2}C}-F_a\binom{S}{b C}\right].             \tag{1}
\]
There is no other constraint on the positive scales.
For \(T=b^2 C(S^*S+b^2 C^*C+a^2 I)^{-1}C^*\) one has
\[
 0\le T\le I,\qquad
 \|T-E\|_1 \le h_{\sqrt{a^2+b^2\|C\|^2}}(S)+2h_{a/b}(D).             \tag{2}
\]
The difference before the limit in (1) is
\(\frac12\mathrm t\log(I+T^{1/2}(G-I)T^{1/2})\).
Its error is bounded by a constant depending only on \(\|G\|,\|G^{-1}\|\) times the right side of (2).
Convergence holds also with each fixed order of real derivatives in \(G\) on sets with these two norm bounds, in directions of norm at most one.

If \(L\) is an invertible change in \(M_l(\mathcal M)\) on the output space and \(E'\) the projection onto \(L E H^l\), \(H=L^2(\mathcal M,\tau)\), then
\[
          V_E(L^*GL)= V_E(L^*L)+V_{E'}(G).                          \tag{3}
\]
In particular graph charts have compatible relative volumes.

### The algebraic operations

The projections \(E\) just defined, over all finite systems, are precisely the matrix projections over the \(*\)-regular closure \(R_{\mathcal A}\) in \(U\).
The collection of their ranges on affiliated columns is closed under finite sums, intersections, orthogonal complements, coordinate images, and composition as linear relations.
The graphs of all rectangular matrices over \(R_{\mathcal A}\) belong to it.
The ranks of such matrices and all equalities of expressions formed with arithmetic, blocks, adjoints and relative inverses are determined by the original ranks on \(\mathcal A\).
Consequently two bounded tracial realizations inducing the same ranks on all matrices over the same marked \(*\)-algebra induce a unique rank-preserving \(*\)-isomorphism of their regular closures over that algebra.

For a possibly unbounded matrix \(Y\) in this closure and its graph projection \(E_Y\), take the input coordinates first.
The finite quantity
\[
 \widehat F_\epsilon(Y)
   =V_{E_Y}(\operatorname{diag}(\epsilon^2 I,I))
   =\tfrac12\mathrm t\log\left(I+(\epsilon^2-1)(I+Y^*Y)^{-1}\right)    \tag{4}
\]
is the integral of the single function \(\tfrac12\log((s^2+\epsilon^2)/(s^2+1))\) of the singular value \(s\).
Its slope with respect to \(\log\epsilon\) tends to \(\nu(Y)=\mathrm t(\pi_{\ker Y})\) as \(\epsilon\downarrow0\).
After subtraction of \(\nu(Y)\log\epsilon\) its limit is the integral on \(s>0\) of \(\log(s/\sqrt{1+s^2})\), possibly \(-\infty\).
The function of \(\epsilon\) determines the whole singular law, and the constant matrix metrics on amplifications of sums of solution spaces recover the joint \(*\)-laws of all their projection entries.
In particular the latter data retain more than the dimensions.

### Convergence and the choice of alphabet

For uniformly bounded marked tuples converging in joint tracial \(*\)-moments, convergence of ranks of every \(*\)-polynomial matrix to its corresponding rank is equivalent to joint moment convergence of all the above projected solution spaces given by fixed \(*\)-polynomial systems, including their graph and kernel projections.
The two-scale limits (1) then hold also along any simultaneous approach of the tuples and the scales, for fixed systems and constant matrix metrics.
It suffices for a single projection to have the two corresponding ranks converge.
In the last sentence the two ranks are those of \(S,D\).

All bounded input systems over \(\mathcal A\) can be replaced by affine equations in a generating alphabet and its adjoints, with an output that merely selects coordinates.
For group letters one can use only the original generators by solving inverse-letter equations.
For general \(*\)-generators the marked law recovered from the original affine probes by [C832](Yin_C_A0832_v1.md#recovering-the-marked-law) supplies the enlarged evaluations.
We do not claim formal algebraic elimination of a freely adjoined adjoint in terms of an unstarred alphabet.

## Argument

### Dimension and a quantitative two-scale limit

The kernel of \(C\) on the \(P\)-summand is \(\ker D\).
Thus the rank of \(CP\) is \(r(D)-r(S)\).
With \(B=CP\), the image on columns over \(U\) is exactly \(EU^l\), since \(E=BB^\dagger\) by polar decomposition and the inverse on the support.
This explains the closure used on Hilbert space.

The two diagonal blocks of the regularized output range operator of \(D_b=\binom{S}{b C}\) are
\[
 S(S^*S+b^2C^*C+a^2 I)^{-1}S^*,\qquad T .
\]
They are positive contractions and their traces sum to at most \(r(D_b)=r(D)\).
The first dominates \(S(S^*S+(a^2+b^2\|C\|^2)I)^{-1}S^*\), with trace
\(r(S)-h_{\sqrt{a^2+b^2\|C\|^2}}(S)\).
This gives an upper bound on \(\mathrm t(T)\).

For a lower operator bound, restrict the variational problem for the inverse quadratic form of \(S^*S+b^2 C^*C+a^2I\) to \(P\).
Explicitly, for a test vector \(v\), take the supremum of
\[
  2b\Re\langle Cz,v\rangle-\|Sz\|^2-b^2\|Cz\|^2-a^2\|z\|^2
\]
over \(z\), then restrict the supremum to \(Sz=0\).
Completing the square gives
\[
  T\ \ge\ T_0=B(B^*B+(a/b)^2 I)^{-1} B^*,\qquad 0\le T_0\le E.
\]
We have \(\mathrm t(E-T_0)=h_{a/b}(B)\), where the zero part outside \(P\) makes no contribution.
On \(P\), \(B^*B\) is the compression of \(D^*D\), with the same kernel as \(D\) there.
The inverse of a strictly positive compression is dominated by the compression of the inverse, by the same restriction of quadratic forms.
Multiplying by \((a/b)^2\) and subtracting the common kernel gives
\(h_{a/b}(B)\le h_{a/b}(D)\).
Now \(\|T-E\|_1\le\mathrm t(T-T_0)+\mathrm t(E-T_0)\), proving (2).
Both terms on its right tend to zero by normality, and boundedness also gives \(L^2\) convergence.

### Metrics and their derivatives

Let \(K=S^*S+b^2 C^*C+a^2 I\), \(Z=b C K^{-1/2}\) and \(J=G-I\).
The perturbed Gram matrix is \(K^{1/2}(I+Z^*JZ)K^{1/2}\).
Along \(sJ\), \(0\le s\le1\), differentiate its trace logarithm.
By cyclicity the derivative equals that for \(I+s Z^*JZ\), using the positive trace derivative proved in [C832](Yin_C_A0832_v1.md#relative-logarithms).
Polar decomposition transfers the latter logarithm to \(I+s T^{1/2}JT^{1/2}\) since \(ZZ^*=T\).
The orthogonal complements at both ends contribute zero to the logarithm.
This proves the finite-scale formula.

For a positive contraction \(T\), \(I+sT^{1/2}JT^{1/2}\ge\min(1,\|G^{-1}\|^{-1})I\).
Consequently
\[
 (I+sJT)^{-1}
   =I-sJT^{1/2}(I+sT^{1/2}JT^{1/2})^{-1}T^{1/2}
\]
is uniformly bounded by \(K_G=1+\|J\|\max(1,\|G^{-1}\|)\).
The trace logarithm with factor \(1/2\) equals
\[
 \tfrac12\int_0^1\mathrm t\big((I+sJT)^{-1}JT\big)\,ds.
\]
This follows by the same differentiation and cyclicity.
The inverse difference identity as in (7) of C832 bounds its change from \(T\) to \(E\) by \(\tfrac12K_G^2\|J\|\|T-E\|_1\).
Each fixed derivative in \(J\) follows by the product rule and inverse differentiation, with the difference of products expanded one factor at a time.
The uniform bounds justify differentiation under the integral.
The limiting value is \(V_E(G)\).

Finally \(LE\) has polar isometry \(V:E\to E'\), with \(|LE|\) boundedly invertible on \(E\).
In the corner,
\(E L^* G L E=|LE|\, V^*G V\,|LE|\).
Use the same congruence calculation on the segment from the identity to \(G\), and transfer the compressed trace by \(V\).
This gives (3).

### Systems on affiliated columns

We use the [relative inverse convention](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions), writing \(\dagger\) for the inverse between the supports extended by zero.
For an affiliated matrix this is given by polar decomposition and measurable functional calculus.
The usual affiliated algebra operations are those of \(U\).
A \(*\)-regular subring of \(U\) contains the relative inverses of its elements by the intrinsic inverse and uniqueness in the larger ring, as in [JZ19, Propositions 3.2 and 3.4](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Thus the smallest such subring is obtained by iterating the scalar operations, adjoints and relative inverses.
Here is a direct check of matrix closure.
For a column \(z\) the range projection is \(z(z^*z)^\dagger z^*\).
Add columns successively, replacing each by its remainder orthogonal to the preceding range.
The range projection is the sum of the resulting orthogonal projections.
For a matrix \(X\) this gives \(XX^\dagger=X B\) with entries of \(B\) in the subring, since each remainder is a combination of the original columns over that ring.
The same construction for \(X^*\) gives the initial projection \(P_X=X^\dagger X\).
Then \(P_X B XX^\dagger=X^\dagger\), proving the assertion.
In particular \(E\) is over the regular closure.

Conversely, graphs of every such expression are given by finite systems over \(\mathcal A\).
As in [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems), use both an expression and its adjoint in the induction.
For sums, products and blocks one introduces variables for the intermediate vectors and their equations.
For \(y=X^\dagger v\) impose
\[
             y=X^*w,\qquad X^*(Xy-v)=0
\]
with \(w\) auxiliary.
The first equation puts \(y\) on the initial support.
The second prescribes the projection of \(v\) onto the final support as \(Xy\), giving the unique specified output.
These are algebraic equations on affiliated columns, where the image of \(X^*\) is the whole initial summand by the relative inverse identities.
Moving adjoints inward uses \((X^\dagger)^*=(X^*)^\dagger\).
The graph on columns has the same projection as the closed operator graph by polar decomposition of \(\binom{I}{Y}\), or by the bounded isometry in the next paragraph.
Projecting to the output of the graph of any projection gives its range, proving the converse.
Sums, intersections, coordinate images and relational composition use independent witnesses with output addition, output identification, coordinate selection and intermediate identification, respectively.
The complement is the range of the complementary projection.
In particular the rank of an expression is obtained by (1) on its output system.
This proves the assertion about all equalities by taking differences.
Matching each expression with the same expression in the second realization is therefore a well-defined bijective \(*\)-homomorphism preserving ranks.
This algebraic identification is the tracial case of [Jaikin-Zapirain, Corollary 6.2 and Theorem 6.3](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) on ranks of regular expressions and faithful epic \(*\)-regular envelopes.
Uniqueness follows from generation and uniqueness of relative inverses.
The argument computes ranks from the original rank point and makes no assertion that this point determines the analytic law.

### Graph coordinates

With \(R=(I+Y^*Y)^{-1/2}\), the column \(\binom{R}{YR}\) is a bounded isometry onto the graph by spectral calculus.
Compressing the metric in (4) by that isometry gives \(I+(\epsilon^2-1)R^2\).
This proves (4), including finiteness by the bounds \(\min(1,\epsilon^2)I,\max(1,\epsilon^2)I\).
The derivative in \(\log\epsilon\) integrates \(\epsilon^2/(s^2+\epsilon^2)\).
It tends to the zero mass by dominated convergence.
After removing the zero term, monotone convergence as \(\epsilon\downarrow0\) gives the stated constant term.
Expansion at \(\epsilon^2=1\) gives every positive moment of \(R^2\), with total mass the known input width.
Polynomial approximation on \([0,1]\) then determines its law and hence the singular law of \(Y\) by the injective transformation \(s\mapsto(1+s^2)^{-1}\).
Likewise \(V_E(I+tG)\) at zero gives \(\mathrm t((E G)^j)\) for positive matrix directions \(G\).
The complex polynomial extension and block cycles of [C832](Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) recover all the joint moments of the entries.
For instance multiplication by the coordinate on \([0,1]\) with Lebesgue measure and with density \(2s\) has identical ranks on the polynomial algebra by the ordinary minors, while the two first moments differ.

### Limits

When the bounded input tuples converge in moments, each fixed bounded polynomial matrix has weakly convergent singular laws on a common compact interval.
Rank convergence is exactly convergence of the masses at zero.
It gives
\[
 \lim_{\eta\downarrow0}\limsup_i h_\eta(X_i)=0
\]
by continuous functional calculus at fixed \(\eta\) and subtraction of those masses.
For a system with rank convergence at both \(S,D\), use (2) to approximate \(E_i\) uniformly in the iterated limit by \(T_i\) at small fixed \(a,b\) with \(a/b\) small.
The \(T_i\) converge jointly in moments at fixed parameters by polynomial approximation of the positive inverse, whose spectrum before inversion is bounded below by \(a^2\).
Their contraction bounds and the trace norm estimate allow joint replacement by the \(E_i\) by telescoping in every fixed word.
This also gives the simultaneous limits for metrics, by (2), its error estimate and approximation of the logarithm on a fixed positive interval.
The converse uses \(C=I\) and the trace of the resulting projection onto \(\ker S\).

Finally use one variable for each product in the equations of a system, retaining the output as explicit coordinates.
Writing a product one letter at a time gives affine equations in the enlarged alphabet and preserves the exact projected solutions.
Inverse group letters can be moved to the opposite side as in [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
Padding by zero rows and columns as needed gives square pencils, with the known extra zero columns contributing identical regularization terms in (1).

## Current assessment

[Selected decision](#decision-reviewed-projected-volumes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:50 |
| status | open |
| reason | The two-scale estimate and the calculus for all projected systems and affiliated graphs await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The same projected solutions in rank and logarithmic volume, graph normalization and simultaneous limits. |
| argument | [Argument](#argument) | Variational inverse bounds, relative volumes and composition, affiliated equations, and moment convergence. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Positive trace derivatives, coefficient cycles, marked law on the original alphabet and recovery of joint projection entries. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Algebraic relative inverse identities in positive definite regular rings and formation of the regular closure. |
| support | [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | The graph construction over a group ring, reproduced here for arbitrary tracial algebras. |
| support | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Coordinate images for logarithmic comparisons. |
| support | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Affine chains for inverse group letters. |

### Decision reviewed-projected-volumes

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:59 |
| status | proved |
| reason | The two rank tails bound the metric errors at independent scales. The same finite systems give the algebraic relation calculus and all graph laws, with no logarithmic integrability hypothesis on intermediate inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The same projected solutions in rank and logarithmic volume, graph normalization and simultaneous limits. |
| argument | [Argument](#argument) | Variational inverse bounds, relative volumes and composition, affiliated equations, and moment convergence. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Positive trace derivatives, coefficient cycles, marked law on the original alphabet and recovery of joint projection entries. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Algebraic relative inverse identities in positive definite regular rings and formation of the regular closure. |
| support | [C158](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | The graph construction over a group ring, reproduced here for arbitrary tracial algebras. |
| support | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Coordinate images for logarithmic comparisons. |
| support | [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Affine chains for inverse group letters. |
| review | [R791](../audits/reviews/Yin_R_A0791_v1.md#finding) | Independent check of all formulas, graph identities, source attributions and simultaneous limit cases. |
