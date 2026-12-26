---
author: Yin
---

# Exact spectral growth and mean potentials for rational evaluations

<a id="statement"></a>
## A criterion for all positive moments of local potential errors

Fix an affine realization in the selfadjoint letters
\[
 R=D-CQ^{-1}B,\qquad L_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix}
\]
with output order \(m\), denominator order \(h\) and injective \(Q(s)\) for free standard semicirculars in a finite von Neumann algebra with faithful normal tracial state.
Use the affiliated inverse and \(\mu=\mu_{R(s)}^{\rm Br}\) with normalized matrix trace.
For finite Hermitian tuples \(X\) call \(X\) exact if \(Q(X)\) is invertible.
Consider the condition
\[
      \sup\{\rho(R(X)):\ X\ \text{exact},\ \max_j\|X_j\|<T\}<\infty
                              \quad\text{for every }T>0,               \tag{1}
\]
over all finite sizes, with \(\rho\) the spectral radius.
The [finite criterion](Yin_C_F0591_v2.md#statement) tests (1) at bounded sizes and, when (1) holds, gives a least rational exponent \(\gamma\ge0\) for the corresponding polynomial growth bound at infinity.
In particular (1) always holds under universal Hermitian invertibility of \(Q\).
It concerns spectra of the given output and can hold even when \(Q^{-1}\) and the norm of the output are unbounded on bounded exact tuples.

Use either the [fixed finite-variance laws](Yin_C_F0394_v3.md#statement) or the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) with bounded average raw diagonal second moments in every color.
In the latter model \(\sum_i\mathbb E|W_{j,ii}|^2\le C\) in normalized units, without diagonal centering.
Use any coupling across sizes and count eigenvalues with algebraic multiplicity and mass \(1/(mn)\) each at size \(n\).
Use the following two conventions from the [planar theorem](Yin_C_F0592_v1.md#statement).

* For exact evaluation take the empirical probability \(\nu_n\) of \(R(W)\) on \(E_n=\{\det Q(W)\ne0\}\).
  Every limit is on those events, with errors set to zero on their complements.
  Equivalently, for purposes of these comparisons only, set \(\nu_n=\mu\) on failure.
* For a full sequence take the first nonzero homogeneous Taylor prescription or its conditional mean given the input, defined at all sufficiently large sizes.
  For this prescription take degree \(mn\) in the spectral variables and use independent normalized GUE inputs in the path \((W+tG)/\sqrt{1+t^2}\) as \(t\downarrow0\).
  Where needed, move any resulting mass at infinity to zero.
  This agrees with exact evaluation on \(E_n\).

For a planar probability \(\nu\) write \(U_\nu(z)=\int\log|z-y|\,d\nu(y)\).
Under **either input model** and for **each** of the indicated conventions, (1) is equivalent to the following universal guarantee for even one choice of \(q,r,a\) in the given ranges,
\[
              \mathbb E\big\|U_{\nu_n}-U_\mu\big\|_{L^q(D_a)}^r
                 \longrightarrow0,\quad
      1\le q<\infty,\quad 0<r<\infty,\quad 0<a<\infty,                  \tag{2}
\]
where \(D_a=\{|z|<a\}\).
When (1) holds, (2) holds for **all** the choices, and the same norms tend to zero almost surely simultaneously for all disks and exponents.
Every positive finite power of \(\log^+|z|\) is then admissible as a growth bound for continuous tests, almost surely and in all positive finite absolute error moments.
For fixed laws on exact sizes the almost-sure log-power and potential conclusions already follow [without (1)](Yin_C_F0394_v3.md#statement).
These distinctions concern [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes).

<a id="envelopes"></a>
## Growth classes when (1) holds

In this case \(\mu\) has compact support.
At every size admitting an exact tuple, a nonzero polynomial \(\det L_z(X)\) in \(z\) implies \(X\) is exact.
The Taylor prescription at every sufficiently large size has no mass at infinity, almost surely, even at a singular denominator.

If \(\gamma=0\), all the output probabilities here have support in a common compact disk.
All continuous real tests are allowed with almost-sure convergence on one event and convergence in every finite positive absolute error moment.
If \(\gamma>0\), take a continuous nonnegative nondecreasing function \(b\) on \([0,\infty)\) and all continuous real tests with \(|f(z)|\le C_f(1+b(|z|))\).
Write \(I_n(f)=\int f\,d(\nu_n-\mu)\).
The following bounds suffice.

| Conclusion | Fixed laws | Triangular arrays |
| --- | --- | --- |
| \(I_n(f)\to0\) almost surely on one event for the whole class | \(b(t)=O(t^{1/\gamma})\) | \(\displaystyle\int_1^\infty b(t)^2t^{-1-2/\gamma}\,dt<\infty\) |
| Convergence in probability or against the mean probabilities | \(b(t)=O(t^{2/\gamma})\) | \(b(t)=O(t^{2/\gamma})\) |
| \(\mathbb E\lvert I_n(f)\rvert^r\to0,\ r>0\) | \(b(t)^{\max(1,r)}=O(t^{2/\gamma})\) | \(b(t)^{\max(1,r)}=O(t^{2/\gamma})\) |

All rows are sharp as guarantees over realizations of the indicated exponent, even with universal denominators.
They can be stronger for individual realizations.
The means in the exact convention use the above comparison assignment on failure.
If \(\mathbb P(E_n)\to1\), one may instead use any fixed point mass there for the probability and expectation assertions under (1).

<a id="failure"></a>
## Bounded inputs with unbounded output eigenvalues

If (1) fails, given any continuous nonnegative nondecreasing unbounded function \(b\), there are fixed centered raw laws with densities and all positive moments finite satisfying the following.
The samples are almost surely exact at every sufficiently large size.
For each such size all positive moments of each of the following quantities are infinite,
\[
 \big\|U_{\nu_n}-U_\mu\big\|_{L^q(D_a)},\qquad
       \int(\log^+|y|)^p\,d\nu_n(y),\qquad
       \int b(|y|)\,d\nu_n(y)
              \quad (1\le q<\infty,\ a>0,\ p>0).
\]
The same laws work for all the displayed exponents and disks.
This is a failure of integrability even though on these exact samples the fixed-law almost-sure limits hold for all the log powers.
For \(b\) no assumption is made on its integral at the target.
Where that integral is finite the last assertion also gives failure of convergence of the integrals in every positive absolute error moment and against the mean probabilities.

<a id="argument"></a>
## Passing through a singular denominator under a spectral bound

First assume (1).
The free Brown probability has compact support.
To see this take auxiliary fixed laws with zero diagonals and independent uniform raw upper values in \(\{1,-1,\mathrm i,-\mathrm i\}\).
All input norms are bounded by a fixed constant almost surely eventually, by the [bounded symmetric entry estimate](Yin_C_F0581_v1.md#edge) and summation.
In fact the scalar quadratic forms have sums of squared bounds \(O(1/n)\), so a fixed sufficiently large threshold pays for the exponential net on the complex unit sphere.
The [fixed-law denominator and weak theorem](Yin_C_F0394_v3.md#statement) applies on all sufficiently large sizes since every active upper law avoids both axial cases of the obstruction test.
On such a path all eigenvalues lie in one bounded disk by (1).
The weak limit has support there.
This argument uses the norm bound on the auxiliary **inputs** only.

At a fixed size admitting an exact tuple, the denominator determinant is a nonzero polynomial in real Hermitian coordinates.
For any fixed \(X\) the normalized paths with Gaussian directions are exact almost surely for every sufficiently small positive \(t\), by the polynomial null-set test at rational parameters and analyticity at zero.
Their norms stay bounded along each such path.
Consequently by (1) the eigenvalues stay bounded, and the [projective Taylor limit](Yin_C_F0418_v5.md#projective) at this size has no mass at infinity.
If \(\det L_z(X)\not\equiv0\), that limit uses the constant term of the Taylor expansion.
Its degree in \(z\) must then be \(mn\), forcing \(\det Q(X)\ne0\) by the leading coefficient.
This proves the assertion even for deterministic singular \(X\) at these sizes.
Existence of exact tuples in every sufficiently large size follows from [free injectivity](Yin_C_F0418_v6.md#generic).

Let \(C_1,C_2\) be the constants of (3) in the finite criterion and take \(C_1\ge1\) large enough to contain the free support in the disk of radius \(C_1\).
For \(u\ge1\) all our probabilities satisfy
\[
  \int\log^+\frac{|z|}{C_1 u^\gamma}\,d\nu_n(z)
       \le \frac{C_2}{mn}
                \sum_{j,l}\log^+\frac{s_l(W_j)}u .                   \tag{3}
\]
Indeed on exact sizes this is the [deterministic tail comparison](Yin_C_F0591_v2.md#iteration).
At fixed \(n\), pass along the normalized paths to the Taylor limit by the finite spectral bound just proved, continuity of the integrand and continuity of singular values.
The right side now depends only on the unperturbed input.
Averaging over the directions gives the same inequality for the conditional mean.
It suffices to do this simultaneously at rational \(u\), using monotonicity on the left and continuity on the right.
For the comparison convention on exact failures the left side is zero.
When \(\gamma=0\) use the uniform spectral bound directly at exact points and on the paths, and apply the weak limit on that compact disk.

<a id="transfer"></a>
## Integrability and the exponent

Let \(\gamma>0\).
For \(t\ge0\), put \(x_{jl}=\log^+s_l(W_j)\) and \(y(z)=\gamma^{-1}\log^+(|z|/C_1)\).
Equation (3) with \(u=e^t\) reads
\[
      \int (y(z)-t)_+\,d\nu_n(z)\le
               \frac{C_2}{m\gamma n}\sum_{j,l}(x_{jl}-t)_+ .
\]
This passes to every nondecreasing convex \(G\) on \([0,\infty)\) vanishing at zero and to \((G-G(t))_+\).
Indeed at each fixed \(n\) and realization both lists are bounded, including the conditional law because of the deterministic bound (2) of the finite criterion on nearby tuples.
Use piecewise linear interpolation on a mesh of this compact interval and then uniform approximation, since the nonnegative initial slope and slope increments give sums of positive parts.
This extends the [convex comparison](Yin_C_F0588_v1.md#transfer) to the conditional probabilities as well.

For \(p>0\) take \(G(y)=e^{py}-1\).
On \(y\ge t+1\) the excess over \(G(t)\) dominates \((1-e^{-p})e^{py}\).
Hence vanishing tails of the input singular \(p\)-powers divided by \(n\) imply vanishing tails for the output power \(p/\gamma\) in the same mode.
Use the [first power on fixed-law paths](Yin_C_F0393_v1.md#paths) and the [second power in mean](Yin_C_F0393_v1.md#mean) for both models.
Here the input conclusions use the bounds for individual Wigner factors in the proofs, before applying them to polynomials.

For the triangular almost-sure row, substitution gives
\[
 \int_1^\infty b(C_1 u^\gamma)^2 u^{-3}\,du
       =\frac{C_1^{2/\gamma}}{\gamma}
              \int_{C_1}^\infty b(v)^2v^{-1-2/\gamma}\,dv<\infty .
\]
Use the [dyadic majorant](Yin_C_F0581_v1.md#argument) with degree parameter one and envelope \(u\mapsto b(C_1 u^\gamma)\).
It gives \(A(u)\ge b(C_1u^\gamma)\) on \(u\ge1\), with \(c^{1/2}A(u)\le A(cu)\le c^{3/2}A(u)\) for \(c\ge1\).
The [independent entry bound](Yin_C_F0581_v1.md#entries) gives vanishing \(A\)-tails of the singular lists almost surely.
Take \(G(y)=\int_0^y A(e^v)\,dv\), a nondecreasing convex function.
The scaling bounds give \(G(y)\le2A(e^y)\) by integration and \(G(y)-G(t)\ge e^{-3/2}A(e^y)\) for \(y\ge t+1\) by using the last unit interval.
This proves vanishing \(b\)-tails of the output almost surely.

For all rows apply the weak theorem to bounded continuous cutoffs and then the corresponding tail control.
The almost-sure event for weak convergence and the chosen tail control works for every dominated test.
Bounded cutoff errors go to zero in all positive finite moments by bounded convergence.
For \(r\ge1\) use Jensen on the tail with \(|f|^r\) and the mean estimate.
For \(0<r<1\) use convergence in absolute mean.
The mean row gives integrability against the mean probabilities and convergence of those integrals, since the expected absolute tails tend to zero.
When the exact probabilities tend to one, changing the failure assignment to a fixed point mass affects each integral by a constant times the failure indicator.
For the almost-sure assertion with this change one needs eventual exactness, or a point mass equal to the target, if the full sequence including the failures is used.
The pathwise conclusion on the exact events is unchanged.

All positive log powers satisfy the table for each finite \(r\).
Apply it to \(f(z)=\log^+|z|\), then add the scalar to the [centered local limits](Yin_C_F0592_v1.md#modes) to prove (2).
For simultaneous pathwise assertions take integer log powers, disk radii and norm exponents and use domination by larger powers.
For sharpness of the table write \(\gamma=a/d\) with positive integers \(a,d\).
Use the \(d\)-square cyclic matrix polynomial with entries one on the first superdiagonal and entry \(x_1^a\) at \((d,1)\), taking just \(x_1^a\) when \(d=1\).
Its \(d\)-th power has diagonal \(X_1^a\) in every channel and zero elsewhere.
Its spectral exponent is therefore \(\gamma\), attained on a single scalar line.
The [sharp polynomial examples](Yin_C_F0588_v1.md#arrays) apply to this polynomial with the [word-chain realization](Yin_C_F0394_v1.md#planar).
That realization is always exact and every probability convention gives the same result.

<a id="mixture"></a>
## Divergence at every sufficiently large size

If (1) fails, the finite criterion gives a fixed size \(d\) and a bounded sequence of exact Hermitian tuples there on which the spectral radii tend to infinity.
Use the [fixed-law mixture construction](Yin_C_F0466_v1.md#mixtures), now with this tuple in place of a single scalar pole.
For clarity we give all choices.

For every sufficiently large \(n\), choose one exact tuple of size \(n-d\) with all input norms at most one.
The denominator determinant is a nonzero polynomial there and cannot vanish on that whole open ball.
Take the direct sum with a size-\(d\) example chosen for integer \(l\ge1\) to have an eigenvalue \(y\) with
\[
                        \min(\log^+|y|, b(|y|))>e^{l^2}.
\]
Direct sums preserve both exactness and that eigenvalue.
The new input norms are bounded independently of \(n,l\).
By continuity on the exact domain and continuity of roots as a multiset, exactness and the strict inequality for some eigenvalue persist in a product of open disks for all raw upper entries and open intervals for the raw diagonal entries.
The raw coordinates multiply the normalized entries by \(\sqrt n\).
Use radii at most one, so their moduli are at most \(C\sqrt n+1\).

For each color take one upper law mixing over all these \(n,l\) and all strict upper positions, and one real diagonal law mixing over all these \(n,l\) and diagonal positions.
For each prescribed disk or interval put mass \(w_{nl}=\epsilon\,2^{-n-l}/n^4\) uniformly there and the same mass on its negative.
There are at most \(n^2\) positions in each sum.
Choose \(\epsilon>0\) so small that both the mass and the second moment already assigned are below \(1/2\) in each law.
Fill the remaining upper mass with a centered uniform disk having radius chosen for total second moment one, and the remaining diagonal mass with a centered uniform interval of radius one.
Exponential decay in \(n\) and summation over \(l\) give all positive finite moments of these fixed laws.
The entries are centered by symmetry and integrability.

Use independent entries in each size.
The joint densities give exactness almost surely simultaneously in every sufficiently large size.
For each fixed such \(n\), at each \(l\) the required product has probability at least \(w_{nl}^{g n^2}\), where \(g\) is the number of colors.
On that product the log-power integral is at least \(e^{p l^2}/(mn)\), and the \(b\)-integral is at least \(e^{l^2}/(mn)\).
The lower bounds for the moments, obtained by raising these to any fixed positive power and multiplying by \(w_{nl}^{g n^2}\), tend to infinity with \(l\).
No disjointness of the product events is needed.

Finally let \(\ell(\nu)=\int\log^+|z|\,d\nu(z)\).
It is finite for \(\mu\), and indeed every finite positive log power is integrable there by the fixed-law theorem.
The [bounded centered kernel](Yin_C_F0393_v1.md#kernel) gives
\[
 \|U_{\nu_n}-U_\mu\|_{L^q(D_a)}
       \ \ge\ |D_a|^{1/q}\big(\ell(\nu_n)-\ell(\mu)\big)-C_{q,a} .
\]
Use the preceding products at \(p=1\) to obtain every asserted infinite moment.
These fixed-law arrays also satisfy the triangular assumptions.
They disprove (2) for every choice of its parameters when (1) fails, for every stated convention.

<a id="example"></a>
## A denominator singularity invisible to the eigenvalues

For one selfadjoint letter take
\[
        D=\begin{pmatrix}x&0\\1&0\end{pmatrix},\qquad C=I_2,\qquad
        B=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
        Q=\begin{pmatrix}x&0\\0&1\end{pmatrix}.
\]
This is the [triangular example used to check the determinant sign](../audits/reviews/Yin_R_F0594_v1.md#finding).
On exact tuples
\[
                   R(X)=\begin{pmatrix}X&-X^{-1}\\0&0\end{pmatrix}.
\]
Thus (1) holds with \(\gamma=1\), even though the inverse at the free tuple is unbounded and both inverse and output norms are unbounded on bounded exact tuples.
In contrast the output \(X^{-1}\) by itself violates (1).

## Current assessment

[Selected decision](#decision-integrability-reviewed)

## Assessment history

### Decision integrability-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:31 |
| status | open |
| reason | The finite spectral criterion and the weak comparison give one candidate condition for every disk moment. The converse uses one fixed law with small continuous masses. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | All quantifiers for each input model and convention, fixed disk equivalence, all ordinary disk and log-power conclusions. |
| support | [Growth classes](#envelopes) | Compact support, missing degree, all rows of the table and sharpness by exponent. |
| support | [Failure](#failure) | Fixed density laws, exactness and simultaneous infinite moments for a given envelope. |
| argument | [Conditional measures](#argument) | Whole proof, starting with the free support and passage of the bound through the Taylor prescription. |
| support | [Integrability](#transfer) | Convex comparison, all moment and coupling implications and the cyclic example. |
| support | [Construction](#mixture) | Padding the bounded witnesses and the single fixed collection of raw laws. |
| support | [Example](#example) | Unbounded output norm with no spectral divergence on bounded sets. |
| dependency | [finite criterion](Yin_C_F0591_v2.md#statement) | Dichotomy, bounded input test and least exponent on the exact domain. |
| dependency | [fixed-law denominator and weak theorem](Yin_C_F0394_v3.md#statement) | Input laws, parity test and almost-sure logarithmic conclusions on selected sizes. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, centering, scaling and off-diagonal condition. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Exact events, Taylor prescription, conditional mean and almost-sure weak comparison. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential and growth questions at the indicated denominator domains. |
| dependency | [bounded symmetric entry estimate](Yin_C_F0581_v1.md#edge) | Uniform input norm bound for the auxiliary four-phase law. |
| dependency | [projective Taylor limit](Yin_C_F0418_v5.md#projective) | Limit at fixed size and nonzero numerator convention. |
| dependency | [free injectivity](Yin_C_F0418_v6.md#generic) | Existence of exact Hermitian evaluations in all sufficiently large sizes. |
| dependency | [deterministic tail comparison](Yin_C_F0591_v2.md#iteration) | Full tail inequality at the least exponent with no denominator separation. |
| dependency | [convex comparison](Yin_C_F0588_v1.md#transfer) | Positive-part inequalities and their application to output tails. |
| dependency | [first power on fixed-law paths](Yin_C_F0393_v1.md#paths) | Input singular first power on paths. |
| dependency | [second power in mean](Yin_C_F0393_v1.md#mean) | Expected tails of the second power for the two input models. |
| dependency | [dyadic majorant](Yin_C_F0581_v1.md#argument) | Entry majorant for the rescaled envelope and degree parameter one. |
| dependency | [independent entry bound](Yin_C_F0581_v1.md#entries) | Almost-sure triangular singular tails for that majorant. |
| dependency | [centered local limits](Yin_C_F0592_v1.md#modes) | All centered disk norm conclusions and scalar comparison. |
| dependency | [sharp polynomial examples](Yin_C_F0588_v1.md#arrays) | Necessity for a polynomial attaining the exponent in one color. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Everywhere invertible matrix polynomial realization. |
| dependency | [fixed-law mixture construction](Yin_C_F0466_v1.md#mixtures) | Mixture method on raw entries for one finite pole, here applied to bounded matrix witnesses. |
| dependency | [bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform disk norm bound for the centered logarithm. |
| support | [triangular example used to check the determinant sign](../audits/reviews/Yin_R_F0594_v1.md#finding) | Origin of the example only. The output calculation is given here in full. |

### Decision integrability-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:41 |
| status | proved |
| reason | The spectral inequality passes to the Taylor probabilities and their conditional means. Failure of the finite input test gives fixed density laws forcing infinite moments at every sufficiently large size. Independent inspection verifies both directions and the precise sharpness by exponent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#statement) | All quantifiers for each input model and convention, fixed disk equivalence, all ordinary disk and log-power conclusions. |
| support | [Growth classes](#envelopes) | Compact support, missing degree, all rows of the table and sharpness by exponent. |
| support | [Failure](#failure) | Fixed density laws, exactness and simultaneous infinite moments for a given envelope. |
| argument | [Conditional measures](#argument) | Whole proof, starting with the free support and passage of the bound through the Taylor prescription. |
| support | [Integrability](#transfer) | Convex comparison, all moment and coupling implications and the cyclic example. |
| support | [Construction](#mixture) | Padding the bounded witnesses and the single fixed collection of raw laws. |
| support | [Example](#example) | Unbounded output norm with no spectral divergence on bounded sets. |
| dependency | [finite criterion](Yin_C_F0591_v2.md#statement) | Dichotomy, bounded input test and least exponent on the exact domain. |
| dependency | [fixed-law denominator and weak theorem](Yin_C_F0394_v3.md#statement) | Input laws, parity test and almost-sure logarithmic conclusions on selected sizes. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, centering, scaling and off-diagonal condition. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Exact events, Taylor prescription, conditional mean and almost-sure weak comparison. |
| support | [Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Potential and growth questions at the indicated denominator domains. |
| dependency | [bounded symmetric entry estimate](Yin_C_F0581_v1.md#edge) | Uniform input norm bound for the auxiliary four-phase law. |
| dependency | [projective Taylor limit](Yin_C_F0418_v5.md#projective) | Limit at fixed size and nonzero numerator convention. |
| dependency | [free injectivity](Yin_C_F0418_v6.md#generic) | Existence of exact Hermitian evaluations in all sufficiently large sizes. |
| dependency | [deterministic tail comparison](Yin_C_F0591_v2.md#iteration) | Full tail inequality at the least exponent with no denominator separation. |
| dependency | [convex comparison](Yin_C_F0588_v1.md#transfer) | Positive-part inequalities and their application to output tails. |
| dependency | [first power on fixed-law paths](Yin_C_F0393_v1.md#paths) | Input singular first power on paths. |
| dependency | [second power in mean](Yin_C_F0393_v1.md#mean) | Expected tails of the second power for the two input models. |
| dependency | [dyadic majorant](Yin_C_F0581_v1.md#argument) | Entry majorant for the rescaled envelope and degree parameter one. |
| dependency | [independent entry bound](Yin_C_F0581_v1.md#entries) | Almost-sure triangular singular tails for that majorant. |
| dependency | [centered local limits](Yin_C_F0592_v1.md#modes) | All centered disk norm conclusions and scalar comparison. |
| dependency | [sharp polynomial examples](Yin_C_F0588_v1.md#arrays) | Necessity for a polynomial attaining the exponent in one color. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Everywhere invertible matrix polynomial realization. |
| dependency | [fixed-law mixture construction](Yin_C_F0466_v1.md#mixtures) | Mixture method on raw entries for one finite pole, here applied to bounded matrix witnesses. |
| dependency | [bounded centered kernel](Yin_C_F0393_v1.md#kernel) | Uniform disk norm bound for the centered logarithm. |
| support | [triangular example used to check the determinant sign](../audits/reviews/Yin_R_F0594_v1.md#finding) | Origin of the example only. The output calculation is given here in full. |
| review | [Independent review](../audits/reviews/Yin_R_F0597_v1.md#finding) | Local moment equivalences and growth envelopes for rational outputs on exact events and under the Taylor conventions. |
