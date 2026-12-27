---
author: Yin
---

# Independent coefficients on a graph of powers and an independent factor on a rectangular graph

If an affiliated operator is similar to a nontrivial dilation, the graph of its consecutive powers admits a square test of finite logarithm with coefficients on an arbitrary independent factor exactly when its first resolvent is logarithmically controlled.
In that case only the two end coefficients enter the formula.
In case of failure the divergence after cutting off the logarithm is uniform even with varying matrix sizes and tracial algebras and with just a bound on the average logarithmic cost of the coefficients.

I obtained the result for Yin on 27 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For two letters the same recurrence settles the case left open by [C2088](Yin_C_A2088_v1.md#rectangles) when one axis has an independent tensor factor outside the units of the logarithmic ring.
For instance it applies to the two letters on the double group of [C2030 (7)](Yin_C_A2030_v1.md#the-graph-and-ordinary-fractions) at **every** rectangular size.
These results impose necessary conditions on a possible construction.
They do not construct the required ordinary fractions on a torsion-free group.

## Statement

### Square tests on consecutive powers

Use von Neumann algebras with faithful normal tracial states, their affiliated algebras and
\[
        \mathcal L=\{x:\tau\log^+|x|<\infty\},
       \qquad \ell(x)=\tau\log|x|\quad (x\in\mathcal L).
\]
Here \(\log^+0=0\) and a kernel contributes \(-\infty\) to \(\ell\).
Use spatial tensor products with product trace and use **normalized** traces when matrix algebras are taken as independent factors.
All logarithms of systems in the group application will specify their normalization.

Take affiliated units \(Z,S\) on the first algebra \(M\), with
\[
                     S Z S^{-1}=c Z,\qquad c>1 .
\]
For \(d\ge1\) set
\[
   C=\left(\sum_{i=0}^d (Z^i)^* Z^i\right)^{-1/2},\qquad
   V_i=Z^i C,\qquad V=(V_0,\ldots,V_d)^{\mathsf T},\qquad E=V V^* .
\]
Thus \(V\) is an isometry onto the graph of the powers on affiliated columns, since \(C\) is an affiliated unit.
Let \(B_0,\ldots,B_d\in\mathcal L_N\) for any independent algebra \(N\).
Write
\[
              F=\sum_{i=0}^d Z^i\otimes B_i,\qquad
              H=\sum_{i=0}^d V_i\otimes B_i=F(C\otimes1).
\]
In particular \(H\in\mathcal L\) and \(H H^*\) is the test of \(E\otimes1\) by this coefficient row.

* If \(R=(1-Z)^{-1}\in\mathcal L_M\), put \(p=\mu_R(\{1\})\) for Brown probability and \(a_d=\ell((1+Z)^d C)\), which is finite.
  Then
  \[
               \boxed{\quad \ell(H)=a_d+p\ell(B_0)+(1-p)\ell(B_d).\quad}       \tag{1}
  \]
  Omit terms of zero weight.
* Otherwise \(\ell(H)=-\infty\) for every choice above.
  Indeed for any finite \(K\ge0\), uniformly over all independent algebras \(N\) and all **bounded** coefficients in them with
  \[
                  \tfrac12\tau_N\log(1+\textstyle\sum_i B_i^* B_i)\le K,
  \]
  one has
  \[
        \boxed{\quad \lim_{\epsilon\downarrow0}\,
         \sup_{N,B}\tfrac12\tau\log(H^*H+\epsilon^2)=-\infty .\quad}              \tag{2}
  \]
  There is no common bound on the operator norms in this supremum.

Thus in the first case scalar coefficients suffice, for example those of \((1+Z)^d\).
In the other case even independent noncommuting matrix coefficients of arbitrary size fail.

### Rectangles

Take affiliated units \(P_0,Q_0\) on \(M\) with \(Q_0 P_0 Q_0^{-1}=q P_0\), \(q>1\).
Set
\[
                  P=P_0\otimes1,\qquad Q=Q_0\otimes W,
                   \qquad W\in L^0(N)^\times\setminus\mathcal L_N^\times.
\]
Use any rectangle \(0\le j\le h,\ 0\le a\le d\), with \(h,d\ge1\), and the list \(Q^a P^j\).
There is a scalar row \(b\ne0\) with
\[
      F_b=\sum_{j,a} b_{j,a}Q^a P^j,\qquad
                  F_b^{-1}Q^a P^j\in\mathcal L\quad\text{for all }j,a            \tag{3}
\]
if and only if **both** \((1-P)^{-1},(1-Q)^{-1}\) belong to \(\mathcal L\).
In particular when **neither** does, every nonzero scalar test of the graph projection is injective of logarithm \(-\infty\).
When both do, the four-corner formulas of C2088 apply.
The independent factor may instead occur on the other axis, and \(0<q<1\) is allowed.

### Integral rows with an arbitrary independent last row

Suppose \(P_0,Q_0\) as above are ordinary left fractions of injective integral group-ring elements over a torsion-free group \(G\).
On \(D=G\times G\) take
\[
                   Z=P_0\otimes P_0^{-1}=a^{-1}b,\qquad
                       a,b\in\mathbb ZD\text{ injective}.
\]
For any \(d\ge1\) impose the \(d\) equations
\[
                         b x_{i-1}-a x_i=0,\qquad 1\le i\le d .
\]
Take \(n\) copies and append \(n\) rows with blocks \(B_i\in M_n(\mathbb C K_0)\), for a further independent group \(K_0\), acting on the \(n\) copies at position \(i\).
Write \(J\) for the resulting square matrix on \(D\times K_0\).

For every **injective** such completion, including every nonzero scalar row for \(n=1\),
\[
                       \mathcal P_{D\times K_0}(J)=-\infty .                      \tag{4}
\]
Here and below \(\mathcal P\) uses the summed trace and omits the zero singular values.
The rows may be integral and \(K_0\) torsion-free.
More generally, along any sequence with \(d,a,b\) fixed, \(K_0,n,B\) allowed to vary, the coefficient bound of (2) in the normalized trace, and \(\dim\ker J=o(n)\) in summed dimension, one has
\[
                         n^{-1}\mathcal P_{D\times K_0}(J)\longrightarrow-\infty.   \tag{5}
\]
No conclusion of (4) for arbitrary noninjective completions is intended.

## Argument

Use [HS07 on logarithms](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), [Brown potentials and invariant corners](../audits/literature/HS07/Yin_U002.md#hs07-u002), and [C1504](Yin_C_A1504_v1.md#statement) for similarity by affiliated units when both endpoints belong to the logarithmic ring.
An affiliated unit in the logarithmic ring has its inverse in that ring exactly when its logarithm is finite.
Full logarithms are additive on products there, including values \(-\infty\).

### The two ends

Under the first assumption of (1), every \((1-zZ)^{-1}\) for \(z\ne0\) is logarithmically controlled by [C1988 (1)](Yin_C_A1988_v1.md#the-dichotomy).
All \(Z^i(1+Z)^{-d}\) thus belong to \(\mathcal L_M\) by multiplying copies of \((1+Z)^{-1}\) and \(1-(1+Z)^{-1}\).
The column of these entries equals \(V((1+Z)^d C)^{-1}\).
Multiplication back by \(V^*\) gives the inverse in the logarithmic ring, and \((1+Z)^d C\) is bounded by the binomial expansion.
This proves finiteness of \(a_d\).

Now compute the logarithm of \(F((1+Z)^{-d}\otimes1)\) on the two invariant summands of C1988.
Use the orthogonal projection onto each range for the restriction and the normalized corner trace before weighting.
The complementary affiliated idempotents commute with \(S,Z\) and all independent coefficients.
On the first summand \(Z\) belongs to the corner logarithmic ring and on the second \(Z^{-1}\) does.
Each selected letter \(Y\) has Brown probability \(\delta_0\), so \((1+Y)^d\) has logarithm zero.
The numerators after taking out this denominator are respectively
\[
               \sum_i Y^i\otimes B_i,\qquad
               \sum_i Y^i\otimes B_{d-i}.
\]
For either polynomial the logarithm is that of its constant term.
Indeed, on replacing \(Y\) by \(zY\), the logarithm is either identically \(-\infty\) or subharmonic on the plane by [C2030's polynomial argument](Yin_C_A2030_v1.md#one-variable-at-a-time).
It is invariant under scaling \(z\) by \(c\) or \(c^{-1}\) by similarity with the restriction of \(S\).
Off zero it therefore attains a maximum on a compact annulus and is constant by the maximum principle.
Upper semicontinuity and the submean inequality give the same value at zero.
This also covers the case of value \(-\infty\) off zero by the submean inequality at zero.
The addition of vectors from the two ranges is an affiliated isomorphism by the complementary idempotents.
Thus C1504 recombines the logarithms with weights \(p,1-p\), ignoring empty ranges.
Multiplication on the right by \((1+Z)^d C\otimes1\) gives (1).

### An arbitrary independent row cannot repair a missing resolvent

Assume \(\ell(H)>-\infty\), so \(H\) is a unit of the logarithmic ring.
We may suppose \(B_0,B_d\) are affiliated units.
Indeed add \(t\) to both with a common scalar parameter.
The new \(H\) is the original one times \(1+t H^{-1}((V_0+V_d)\otimes1)\), which is a logarithmic-ring unit for almost every \(t\) by local integrability of the Brown potential as in [C1988 (5)](Yin_C_A1988_v1.md#passing-to-a-bounded-set-of-brown-parameters).
Each endpoint fails to be an affiliated unit for at most countably many \(t\), since the eigenmodules at finitely many distinct eigenvalues are in direct sum by interpolation.
We need only one such perturbed row to prove the assertion about \(Z\).

Suppress the identity tensor factors.
As \(H=FC\), we have \(Z^i F^{-1}=V_i H^{-1}\in\mathcal L\) for \(0\le i\le d\).
On \(d\) coordinates numbered \(0,\ldots,d-1\) take the companion \(T\) over the second affiliated algebra with first row
\[
                       (-B_0^{-1} B_1,\ldots,-B_0^{-1} B_d)
\]
and ones immediately below the diagonal, all other entries zero.
It is an affiliated unit by the last entry of its first row and the shift equations.
The first row of \(Y=\operatorname{diag}(B_0,1,\ldots,1)(I-Z\otimes T)\) acts by
\[
                 B_0 x_0+\sum_{a=1}^d Z B_a x_{a-1}
\]
and the other outputs are \(x_i-Z x_{i-1}\).
Solving from the lower equations and substituting gives pivot \(F\), hence \(Y\) is invertible.
Its inverse has first column \(Z^i F^{-1}\).
In column \(j\ge1\) the entry in row \(i\) is
\[
 \mathbf1_{i\ge j} Z^{i-j}-\sum_{a=j+1}^d Z^{i+a-j} F^{-1} B_a
   =
 \begin{cases}
     -\sum_{a=j+1}^d Z^{i+a-j} F^{-1} B_a & i< j,\\
      \sum_{a=0}^j Z^{i+a-j} F^{-1} B_a & i\ge j .
 \end{cases}                                                         \tag{6}
\]
Indeed \(Z\) commutes with the \(B_a\) and \(F\), and the full sum is \(Z^{i-j}\).
All exponents on the right are between zero and \(d\).
Thus the inverse belongs to the matrix logarithmic ring, as does
\((I-Z\otimes T)^{-1}=Y^{-1}\operatorname{diag}(B_0,1,\ldots,1)\).

Use [C2003 (1)](Yin_C_A2003_v1.md#statement) with \(Z\) as its dilated operator and \(T\) its independent unit.
It gives \(Z\in\mathcal L_M\), \(Z^{-1}\in\mathcal L_M\), or directly \(R\in\mathcal L_M\).
In each of the first two alternatives the selected letter has Brown probability \(\delta_0\) by similarity to a nontrivial dilation, since disjoint dilations of each annulus force zero mass off zero.
This gives the resolvent of that letter at parameter one by the Brown formula and the unit criterion.
Use \((1-Z)^{-1}=1-(1-Z^{-1})^{-1}\) in the inverse case.
Thus \(R\in\mathcal L_M\) in all cases.

### Uniformity before taking the limit

First take contractions \(B_i\).
If (2) fails in this class, choose a sequence with \(\epsilon\downarrow0\) and regularized logarithms bounded below by the same real number.
After a subsequence all joint star moments of the \(B_i\) converge, since the words form a countable set and each trace is bounded in modulus by one.
These limits are the traces of a tuple of contractions on one finite tracial algebra.
Indeed they give a positive tracial state on the polynomial star algebra by passing to limits on each square.
In the Hilbert space of this state, left and right multiplication by each variable and its adjoint are contractive by the same passage to the limit.
The vector of the identity is separating for the von Neumann algebra of the left tuple since the commuting right tuple generates a dense set from it.
Its faithful normal vector state is tracial by separate weak operator continuity of each side of the trace identity in each argument.

Independence gives convergence of the moments of \(H^*H\) to those of the corresponding limit with the **same** \(V\).
The norms of these positive operators are bounded by \((d+1)^2\).
For each fixed \(\delta>0\), polynomial approximation of \(\log(t+\delta^2)\) therefore passes the lower bound to the limit, since eventually \(\epsilon<\delta\).
Let \(\delta\) decrease to zero.
Monotone integration after subtracting a common upper bound gives a finite logarithm for the limit, contradicting the preceding result.

For arbitrary bounded coefficients in (2) take \(D=(1+\sum_i B_i^*B_i)^{-1/2}\).
The \(B_i D\) are contractions and \(-\ell(D)\le K\).
Using \(D\) also for \(1\otimes D\), we have
\[
             (HD)^*HD+\epsilon^2\ \ge\ D(H^*H+\epsilon^2)D .
\]
Trace logarithms preserve this inequality by comparison of spectral dimensions at each threshold.
Indeed the lower spectral space of the larger operator projects injectively onto the corresponding lower space of the smaller one.
By multiplicativity the regularized value for \(H\) is at most that for \(HD\) plus \(K\).
This gives (2).

### One independent factor on a rectangle

By [C2030 (1)–(2)](Yin_C_A2030_v1.md#a-point-common-to-the-convex-hulls), the monomial sums at nonzero rows are affiliated units, and an admissible row as in (3) remains admissible after rescaling \(P\) by any nonzero scalar.
By C1988 the choice of nonzero resolvent parameter is immaterial.
By [C2088](Yin_C_A2088_v1.md#rectangles) it remains only to prove that (3) forces **one** axis test.
Take \(q>1\) first.
For \(d=1\) this follows from [C2030 (3)](Yin_C_A2030_v1.md#two-rows).
Take \(d\ge2\).
As above perturb an admissible row along a line toward \(1+Q^d\), retaining admissibility and ensuring the two end polynomials \(f_0,f_d\) in
\[
                 F=F_b=\sum_{a=0}^d Q^a f_a(P)
\]
are nonzero.
For the perturbation use the logarithmic-ring unit \(F_b^{-1}F_{b'}\) for almost every point \(b'\) on the line, by the same Brown potential argument.
Each polynomial is of degree at most \(h\).

Use [the matrix of C2088 (7)](Yin_C_A2088_v1.md#putting-one-copy-of-the-moving-letter-on-every-step) with
\[
  Y=\operatorname{diag}(f_0(P),1,\ldots,1)(I-X),\qquad X=Q H_0(P),
  \qquad (H_0(w))_{0,a-1}=-f_0(q^{-1}w)^{-1} f_a(q^{a-1} w).
\]
There are ones immediately below the diagonal of \(H_0\) and zeros elsewhere below the first row.
The nonzero endpoint polynomials have affiliated-unit evaluations by dilation as in C2030.
Thus \(H_0(P)\) and \(X\) are affiliated units.
We verify \((I-X)^{-1}\in M_d(\mathcal L)\) **without** assuming \(P\in\mathcal L\).
As in (6), the pivot in \(Y\) is \(F\), this time using \(P Q=q^{-1}Q P\).
The first column of \((I-X)^{-1}\) consists of \(Q^i F^{-1} f_0(P)\).
For \(j\ge1\), use the same two ranges of summation and signs on the right in (6), with terms
\[
 \begin{split}
 Q^i F^{-1} Q^a f_a(P) Q^{-j}
   &=F(q^i)^{-1} Q^{i+a-j} f_a(q^j P),\\
               F(t)&=\sum_a Q^a f_a(tP).
 \end{split}                                                         \tag{7}
\]
This follows by solving \(x_i-Qx_{i-1}\) as before, using the first output \(f_0(P)x_0+\sum_{a=1}^d Q f_a(q^{a-1}P)x_{a-1}\).
The full sum before the choice of range gives \(Q^{i-j}\).
For the first column use the same expression with \(j=a=0\).
Now the **whole rectangle** in (3) and its rescaled versions control every term in (7), since the remaining power of \(Q\) lies between zero and \(d\).

The advantage of this recurrence is
\[
               X=(Q_0 H_0(P_0))\otimes W .
\]
The first factor is scaled by \(q^{-1}\) under conjugation by the diagonal copy of \(P_0\).
Use its inverse conjugator in C2003.
As \(W\notin\mathcal L_N^\times\), that theorem forces \(X\in M_d(\mathcal L)\) or \(X^{-1}\in M_d(\mathcal L)\).
In the first case a subdiagonal entry gives \(Q\in\mathcal L\).
In the second, solving the lower equations of \(X\) gives \(Q^{-1}\) on the superdiagonal of its inverse, hence \(Q^{-1}\in\mathcal L\).
Either gives the required resolvent by the dilation calculation after (6).
For \(q<1\) multiply the list on the left by \(Q^{-d}\) and take \(Q^{-1}\) as the letter, reversing the rows and keeping (3).
Its independent factor is again outside the logarithmic-ring units.
Interchanging the axes only changes the scale to its reciprocal and reorders the list up to nonzero scalars.
The graph assertion now follows from the test in C2088, or by the isometry calculation there identifying finite logarithm with right admissibility and C2030 identifying the two sides.

### The rectangular system and small singular spaces

Use [C2003 (2)](Yin_C_A2003_v1.md#statement) for \(P_0\) dilated by \(Q_0\), so \(Z\) in (4) has no logarithmically controlled resolvent.
It is itself scaled by \(Q_0\otimes1\).
If \(P_0=u^{-1}v\), take \(a=u\otimes v,\ b=v\otimes u\).
Their injectivity follows from their affiliated inverses.
The kernel of the first \(nd\) rows on affiliated columns is the graph with isometry \(V\) on each copy, by solving for \(x_i=Z x_{i-1}\).
Thus \(J V\) with the amplified isometry has only its last block nonzero, given by \(H\).
In particular injectivity is equivalent to that of \(H\).
For nonzero scalar coefficients the nonzero polynomial in \(Z\) is an affiliated unit by the dilation argument for the absence of nonzero eigenmodules in C1988 and the invertibility of \(Z\).

Write \(\mathrm t\) for the group trace summed on matrix diagonals.
For \(s>0\),
\[
       \mathrm t\,\mathbf1_{[0,s]}(|J|)
              \ge \mathrm t\,\mathbf1_{[0,s]}(|H|).
\]
Indeed \(V\) carries the latter space isometrically into a space with zero intersection with the strictly higher space of \(|J|\).
Integrating against \(ds/s\) from \(\epsilon\) to one, with \(0<\epsilon<1\), bounds the regularized negative cost \(n^{-1}\mathrm t\log^-\max(|J|,\epsilon)\) below by its counterpart for \(H\).
The latter goes to infinity uniformly by (2), since \(\log\max(t,\epsilon)\le\tfrac12\log(t^2+\epsilon^2)\).
This proves (4) on letting \(\epsilon\) decrease to zero for a fixed injective \(J\).

For (5), the contribution of the kernel at fixed \(\epsilon\) is \(o(1)|\log\epsilon|\) after division by \(n\).
The normalized positive cost is uniformly bounded.
Indeed the first \(nd\) rows have norm bounded by \(\|a\|+\|b\|\) and the last row of blocks has squared modulus at most
\((d+1)\operatorname{diag}(B_i^*B_i)\) by Cauchy–Schwarz.
Consequently \(1+J^*J\) is at most a fixed scalar multiple of the diagonal with \(d+1\) copies of \(1+\sum_i B_i^*B_i\).
Use trace comparison as for (2) and \(\log^+ t\le\tfrac12\log(1+t^2)\).
Taking a lower limit of negative costs first along the sequence at fixed \(\epsilon\), then sending \(\epsilon\) to zero, proves (5).

Finally \(P_0^{-1}\notin\mathcal L_M^\times\) by its dilation and the Brown calculation after (6).
Thus the rectangle assertion applies to \(P_0\otimes P_0^{-1},Q_0\otimes1\) after interchanging the axes.
One test already fails by C2003, so there is no admissible scalar row at any of the stated sizes.

## Current assessment

[Selected decision](#decision-reviewed-independent-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:26 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Endpoint formula (1), uniformity (2), no extra hypothesis on either resolvent in (3) with the independent factor, and conditional conclusions (4)–(5) for ordinary fractions. |
| argument | [Argument](#argument) | The two restricted numerators, the endpoint perturbation, companion (6), the moment limit and scaling, the distinct recurrence (7), the traces and small spectral spaces. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | The splitting in (1), choice of resolvent parameter, and absence of nonzero eigenmodules. |
| dependency | [C2003](Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | The independent tensor alternatives (1) with either coordinate as the scaled operator, and opposite powers (2). |
| dependency | [C2030](Yin_C_A2030_v1.md#decision-reviewed-two-rows) | Affine shifts in (2), the polynomial subharmonicity argument and the two-row implication (3), including monomial invertibility and agreement of normalizations. |
| dependency | [C2088](Yin_C_A2088_v1.md#decision-reviewed-full-edge) | The rectangle with one resolvent, its graph and corner formulas, and the recurrence (7) there, with membership here proved using the whole rectangle. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity when both endpoints belong to the logarithmic ring, including addition from complementary ranges. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic rings, multiplicativity and unit criterion. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and invariant corner decompositions. |

### Decision reviewed-independent-rows

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:33 |
| status | proved |
| reason | I accept (1)–(5) after R2056. The two companion matrices give necessity for independent coefficients and for the independent factor on the rectangle. Uniform divergence in (2) applies with normalized traces and the stated coefficient bound. The original ordinary fractions remain hypothetical. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Endpoint formula (1), uniformity (2), no extra hypothesis on either resolvent in (3) with the independent factor, and conditional conclusions (4)–(5) for ordinary fractions. |
| argument | [Argument](#argument) | The two restricted numerators, the endpoint perturbation, companion (6), the moment limit and scaling, the distinct recurrence (7), the traces and small spectral spaces. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | The splitting in (1), choice of resolvent parameter, and absence of nonzero eigenmodules. |
| dependency | [C2003](Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | The independent tensor alternatives (1) with either coordinate as the scaled operator, and opposite powers (2). |
| dependency | [C2030](Yin_C_A2030_v1.md#decision-reviewed-two-rows) | Affine shifts in (2), the polynomial subharmonicity argument and the two-row implication (3), including monomial invertibility and agreement of normalizations. |
| dependency | [C2088](Yin_C_A2088_v1.md#decision-reviewed-full-edge) | The rectangle with one resolvent, its graph and corner formulas, and the recurrence (7) there, with membership here proved using the whole rectangle. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity when both endpoints belong to the logarithmic ring, including addition from complementary ranges. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic rings, multiplicativity and unit criterion. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and invariant corner decompositions. |
| review | [R2056](../audits/reviews/Yin_R_A2056_v1.md#finding) | Independent check of all statements and arguments, including both recurrences, the noncommuting end coefficients, uniformity, the two trace conventions and the direct dependencies. |
