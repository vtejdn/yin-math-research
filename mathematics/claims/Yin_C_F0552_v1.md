---
author: Yin
---

# Frozen rank tests with a separate parameter at every site

<a id="statement"></a>
## Paying for the parameters with several columns

Use a zero-diagonal Hermitian triangular array \(X\) with [independent centered strict uppers of second absolute moment \(1/n\) and (L-off)](../tasks/Yin_T_F0013_v2.md#input-model).
Fix \(A,C,K,L<\infty\), \(0<\delta,\kappa<1\), and fixed integers \(h,D\ge1\).
Use a list of at most \(\exp(An)\) choices of a site set \(I\) specified by independent auxiliary data.
For each choice, using only those data and entries meeting \(I\), specify

* an \(n\)-square matrix \(H\) of norm at most \(K\) and a complex output subspace \(W\subseteq\mathbb C^n\) of dimension \(w\),
* an \(m\)-by-\(n\) matrix \(B(x)\), \(m\le Cn\), whose entries are complex polynomials of degree at most \(D\) in \(p\le Cn\) complex variables.

The independent data are jointly independent of \(X\).
The list may repeat sets.
With failure at most \(e^{-c n}\) for some \(c>0\) and all large \(n\), the following implication holds simultaneously over the list and the witnesses below.
Let \(Z\) be any complex \(n\)-by-\(h\) matrix and \(E\subseteq I^c\) with
\[
  \kappa I_h\preceq Z_E^*Z_E\preceq I_h,\qquad
       \max_{i\in E}\|Z_i\|\le L/\sqrt n,\qquad
           \|\pi_{W^\perp}(X+H)Z\|_{\rm HS}\le\gamma
\]
for a sufficiently small fixed \(\gamma>0\).
Here \(Z_i\) is a site row, and subscripts that are sets restrict to those rows.
For **every** \(x\) and \(r>0\),
\[
 \|B(x) Z\|_{\rm HS}\le n^{-3}r\quad\Longrightarrow\quad
     \#\{i:s_i(B(x))\ge r\}< |I|+w+p/h+\delta n .                      \tag{1}
\]
There are no restrictions on coefficients of \(B\), values of \(x\), entries of \(Z\) off \(E\), or the scale \(r\).
In particular \(p=n\) permits an unknown complex diagonal and costs \(n/h\) in the count.
The exponent three is just a sufficient loss for the proof.
The implication also holds almost surely off area tending to zero for a measurable family on a bounded patch satisfying these fixed hypotheses at each point, on a fixed finite set of sheets and with arbitrary coupling across sizes.

This strengthens the [fixed-parameter method](Yin_C_F0409_v2.md#statement) in the direction of parameter count for a scalar equation of fixed polynomial degree.
The conditions on width, degree and allowable loss are different.
It is intended for the [almost-sure planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## A tube bound with coupled polynomial equations

Use the [Gaussian tube estimate](Yin_C_F0539_v1.md#volume), including its [arbitrary real covariance extension](Yin_C_F0539_v1.md#gaussian).
Here is the variation we need.
In \(s\) complex variables take \(u\le s\) complex polynomial equations of degrees at most a fixed \(D_1\).
Keep only their **regular** common zeros, where the \(u\) differentials are independent over \(\mathbb C\).
For a complex affine map into \(\mathbb C^N\), if
\[
                       s\le C_1 N,\qquad s-u\le(1-\beta)N
\]
with fixed \(C_1,\beta>0\), the same tube estimate (3) there holds for the image of these zeros.
In particular one can prescribe any fixed exponential rate by using a sufficiently small constant times \(\sqrt N\) for the distance.
The conclusion includes an empty regular locus.

To see this use the finite separated set of real points and one regular preimage witness for each as in that proof.
For the polynomial map to \(\mathbb C^u\) take a common regular value sufficiently close to zero.
Regular values are dense by Sard's theorem applied to this smooth map in real coordinates, and surjectivity of its complex differential is equivalent to real surjectivity.
Each selected witness has a nearby preimage of this same value by the implicit function theorem, since the finite set of neighborhoods can be fixed first.
The new fiber is closed and smooth of complex dimension \(s-u\).
In the graph embedding there the lower volume bound uses only smoothness, closedness and this dimension.
For the upper volume, restriction to any affine fiber of a regular coordinate projection gives \(u\) equations in \(u\) variables of degree at most \(D_1\) with nonsingular derivative at the counted points.
The perturbation by \(\lambda z_i^{D_1+1}\) and quotient dimension argument there therefore still bound the number by \((D_1+1)^u\).
No disjointness of the variables enters these two volume estimates or the final packing bound.
The change of Gaussian coordinates there acts only on the affine target map, proving the extension.

<a id="rows"></a>
## Exact equations from a numerical rank at one parameter

Fix an alleged violation of (1) and set
\[
                          k=\lceil |I|+w+p/h+\delta n\rceil.
\]
We may assume \(k\le\min(m,n)\).
Choose an orthonormal frame of the first \(k\) left singular vectors of \(B(x)\) in decreasing singular order.
Take \(k\) rows of this frame with maximal absolute determinant and call the index set \(R\).
Every row expressed in the selected rows has coefficients of modulus at most one by one-row replacement.
The inverse of the selected square therefore has norm at most \(\sqrt{mk}\), by the norm of the matrix of all these coefficients and the original isometry.
Writing \(B_R\) for the corresponding rows, we have
\[
                          s_k^\downarrow(B_R(x))\ge r/\sqrt{mk}
\]
by restricting to the first \(k\) right singular columns.
Consequently there is \(Z'\) with
\[
                B_R(x)Z'=0,\qquad
                          \|Z'-Z\|_{\rm HS}\le\sqrt{mk}\,n^{-3}.        \tag{2}
\]
For example correct by the minimum-norm right inverse on each column.
The polynomial equations \(B_R(x)Z'=0\) in \(x,Z'\) have degree at most \(D+1\), and all \(kh\) differentials are independent there by variation of \(Z'\) alone.
This avoids any net in \(x\), even at a superexponentially small scale.
Only the set of row indices \(R\) will be enumerated.

<a id="cross"></a>
## The remaining independent rows

We adapt the [frozen test with bounded drift](Yin_C_F0547_v1.md#argument).
Fix \(\tau>0\) small compared with \(\delta\), and impose the common leakage and high singular count tests there, the latter with fewer than \(\tau n\) singular values of \(X\) above three.
Use leakage at tolerance \(\tau/h\) for individual columns.
Their failures are exponentially small and these tests are used without conditioning the fresh rows.

For a small fixed \(s_0>0\) choose a set \(J\subseteq E\) with
\[
            |J|\le 2s_0 n,\qquad
           (s_0\kappa/2)I_h\preceq Z_J^*Z_J\preceq 2s_0 I_h .
\]
This follows by independent sampling at fraction \(s_0\) and the covariance variance bound \(O_{h,L}(1/n)\).
Enumerate \(J\).
For prescribed sets retain the original conditioning on entries meeting \(I\) and freeze \(X_{J^c,J^c}\).
Then \(X_{I^c\setminus J,J}\) has independent entries with their original laws.
The entire family \(B(x)\) is known, including its columns in \(J\).

Let \(Z_0\) be a center of a Hilbert–Schmidt net of mesh \(d s_0\) for the possible \(Z_J\), with centers inside the cap and covariance tests, for fixed \(d>0\).
The number of centers is at most \((C_h/(d s_0))^{2h|J|}\).
On \(I^c\setminus J\) the scaled new rows are
\[
                             \sqrt n X_{I^c\setminus J,J} Z_0 .
\]
The cost of replacing \(Z_J\) by this center, including \(H\) on the same columns, is at most \(C' d s_0\sqrt n\) outside \(\tau n\) rows by leakage.
Allow a further \(\tau n\) failed Gaussian rows, and write \(U\) for the retained rows.
For each such choice define a complex affine image on the old variables, given by the negative of
\[
              \sqrt n\big((X+H)_{U,J^c} Z'_{J^c}+H_{U,J}Z_0\big)
\]
plus arbitrary columns in the restrictions to \(U\) of \(W\) and the high left singular space above three of \(X_{J^c,J^c}\).
The latter dimension is at most \(\tau n\) on the common test by compression.
In applying the conditional probability estimate impose just this restricted dimension bound, which uses only the old data.
All matrices and translations defining this affine image are frozen.
By (2), modulo those additional columns the cost of changing the old input to \(Z'\) is at most
\[
                      \sqrt n(3+K)\sqrt{mk}\,n^{-3}.
\]
The original projected residual costs at most \(\gamma\sqrt n\).
We use the entire variable \(Z'\) in the defining equations, with no constraint tying its rows on \(J\) to \(Z_0\).
Those rows are absent from the affine output map.

The variable count, number of independent equations and output dimension satisfy
\[
  s\le nh+p+h(w+\tau n),\qquad u=kh,\qquad
  N=h|U|\ge h(n-|I|-2s_0 n-2\tau n).
\]
Thus \(s-u\le N-\delta nh/2,\ N\ge\delta nh/2,\ s=O(N)\) for sufficiently small \(\tau,s_0\).
In particular the loss \(p/h\) is enough even though no stability of the parameter choices has been assumed.
Only regular solutions are needed by (2).

Conditional on the frozen data, the [row coupling](Yin_C_F0399_v1.md#cross) on the new rows compares them to independent centered Gaussians of the same real covariances.
Their complex covariances in column convention are bounded above and below by fixed multiples of \(s_0 I_h\) by the two covariance tests and entry normalization.
At each fixed accuracy the uniform comparison off \(o(n)\) deterministic rows follows from (L-off), since each scaled summand has norm at most \(L|X_{il}|\).
As in the [polynomial site comparison](Yin_C_F0539_v1.md#cross) the probability of needing more than the allowed further deletions has any prescribed fixed exponential rate eventually, by independence and the binomial bound.
At accuracy \(d s_0\) the additional norm cost on the retained rows is at most \(d s_0\sqrt n\).

After dividing by \(\sqrt{s_0}\) apply the regular-locus tube bound to each prescribed affine image and its equations.
The dimension and covariance margins are fixed independently of \(s_0\).
Choose an exponential rate sufficient for the original list, the choices of \(J,R,U\) and a further factor \(e^{2n}\), using \(m\le Cn\).
Fix \(d\) small, then \(s_0\) sufficiently small for the mesh and coupling errors to fit the radius and the cross net to cost at most \(e^n\).
Finally take \(\gamma\) sufficiently small at that \(s_0\).
The union is exponentially small, and a violation on the common input tests was included in this union by the separate couplings.
This proves (1).

The list implication is Borel by [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field), since all variable dimensions at a fixed size are finite.
Integration, Markov's inequality and summation over sizes give the area assertion.

## Current assessment

[Selected decision](#decision-parameters-reviewed)

## Assessment history

### Decision parameters-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:11 |
| status | open |
| reason | A regular polynomial constraint on a frame permits simultaneous tests with linearly many parameters. The tube extension, dimension count and probability argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Frozen rank](#statement) | Parameter cost, full simultaneous assertion and area version. |
| argument | [Regular equations](#argument) | Gaussian tube estimate with coupled variables, regular values and degree count. |
| support | [Rows](#rows) | Volume pivot and exact equations at a regular point. |
| support | [Fresh rectangle](#cross) | Count, cap, conditioning, nets and uniform failure bound. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| support | [Fixed parameter test](Yin_C_F0409_v2.md#statement) | Different parameter, degree and width conventions. |
| dependency | [Gaussian tube](Yin_C_F0539_v1.md#volume) | Smooth volume, packing, real input and projection counts. |
| dependency | [Real covariance](Yin_C_F0539_v1.md#gaussian) | Uniform change of coordinates after conditioning. |
| dependency | [Bounded frozen drift](Yin_C_F0547_v1.md#argument) | Common input tests, high singular values and old projection. |
| dependency | [Gaussian comparison](Yin_C_F0399_v1.md#cross) | Independent-row coupling and arbitrary fixed rate outside erasures. |
| dependency | [Polynomial site proof](Yin_C_F0539_v1.md#cross) | Cross group and simultaneous counting. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel implication at every size. |

### Decision parameters-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:16 |
| status | proved |
| reason | The independent review verifies the regular polynomial tube estimate, the relative rank test with parameter cost p divided by the width, the frozen conditioning and the area conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Frozen rank](#statement) | Parameter cost, full simultaneous assertion and area version. |
| argument | [Regular equations](#argument) | Gaussian tube estimate with coupled variables, regular values and degree count. |
| support | [Rows](#rows) | Volume pivot and exact equations at a regular point. |
| support | [Fresh rectangle](#cross) | Count, cap, conditioning, nets and uniform failure bound. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and off-diagonal tails. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application. |
| support | [Fixed parameter test](Yin_C_F0409_v2.md#statement) | Different parameter, degree and width conventions. |
| dependency | [Gaussian tube](Yin_C_F0539_v1.md#volume) | Smooth volume, packing, real input and projection counts. |
| dependency | [Real covariance](Yin_C_F0539_v1.md#gaussian) | Uniform change of coordinates after conditioning. |
| dependency | [Bounded frozen drift](Yin_C_F0547_v1.md#argument) | Common input tests, high singular values and old projection. |
| dependency | [Gaussian comparison](Yin_C_F0399_v1.md#cross) | Independent-row coupling and arbitrary fixed rate outside erasures. |
| dependency | [Polynomial site proof](Yin_C_F0539_v1.md#cross) | Cross group and simultaneous counting. |
| dependency | [Real formulas](../audits/literature/Cos00/readme.md#ordered-real-field) | Borel implication at every size. |
| review | [Independent review](../audits/reviews/Yin_R_F0555_v1.md#finding) | Independent review of the simultaneous frozen rank test with linearly many parameters. |
