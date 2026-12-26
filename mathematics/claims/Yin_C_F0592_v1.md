---
author: Yin
---

# Almost-sure Brown convergence for Hermitian Wigner arrays with qualitative Lindeberg decay

<a id="statement"></a>
## The planar limit on the original arrays

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) of size \(n\), with centered strict upper entries \(\xi_{j,il}/\sqrt n\) of second absolute moment \(1/n\), real diagonals and all these variables independent within each size.
Assume (L-off) and (D-trunc), equivalently for every color \(j\) and every \(\eta>0\),
\[
 \frac1n\sum_{i<l}\mathbb E\big[|W_{j,il}|^2\mathbf1_{\{|W_{j,il}|>\eta\}}\big]
 \longrightarrow0,\qquad
 \frac1n\sum_i\mathbb E\min(1,|W_{j,ii}|^2)\longrightarrow0 .
\]
There are no restrictions on pseudovariances, atoms, dependence between the real and imaginary parts of an entry, diagonal centering, rates or coupling across sizes.

For every fixed \(m\)-square matrix polynomial \(P\) in the selfadjoint letters,
\[
       \frac1{mn}\sum_{a=1}^{mn}\delta_{\lambda_a(P(W))}
             \ \Longrightarrow\ \mu_{P(s)}^{\rm Br}
             \qquad\text{almost surely through all sizes}.               \tag{1}
\]
Count eigenvalues with algebraic multiplicities.
Take a free standard semicircular tuple \(s\) in a finite von Neumann algebra with faithful normal tracial state and the normalized matrix trace on the channel factor.
One event works for every bounded continuous test for the fixed polynomial and model.
The mean probabilities converge weakly as well.

More generally take [any fixed affine realization](Yin_C_F0418_v6.md#statement)
\[
 R=D-CQ^{-1}B,\qquad L_z=\begin{pmatrix}D-zI_m&C\\ B&Q\end{pmatrix},
 \qquad P_n(z)=\det L_z(W),\qquad \mu=\mu_{R(s)}^{\rm Br}.
\]
The output order is \(m\), the denominator order is \(h\) and \(Q(s)\) is injective.
Use the affiliated inverse, allowing an absent denominator of order zero.
The following assertions hold with no further hypotheses on the coefficients.

* Almost surely on **all sizes** with \(\det Q(W)\ne0\), the empirical eigenvalue probabilities of \(R(W)\) converge weakly on the plane to \(\mu\).
  On all sizes with \(P_n\not\equiv0\), its projective root probabilities in degree \(mn\), including missing roots at infinity, converge weakly on the sphere to \(\mu\).
  In particular the missing fraction tends to zero.
  Both statements are along the indicated events, even when their probabilities tend to zero.
  Neither prescribes the conditional laws on rare successes.
* With independent normalized GUE inputs \(G\) independent of \(W\) at each size, take
\[
                        W(t)=\frac{W+tG}{\sqrt{1+t^2}} .
\]
  For **every** deterministic sequence \(t_n>0\), evaluation at \(W(t_n)\) is almost surely eventually exact with the same weak limit through all sizes.
  Alternatively use the projective roots of the [first nonzero Taylor form](Yin_C_F0418_v5.md#projective) of the degree-\(mn\) homogenized numerator at \(W(t)\) about \(t=0\).
  Both this random probability and its conditional mean given \(W\) converge weakly almost surely on the sphere through all sufficiently large sizes.
  Both agree with the original projective probability whenever \(P_n\not\equiv0\).
  Any mass at infinity may be moved to zero for planar weak convergence.
  All these full-sequence conclusions include weak convergence of the means.

For each probability \(\nu\) above put
\[
    V_\nu(z)=\int_{\mathbb C}\big(\log|z-y|-\log^+|y|\big)\,d\nu(y),
    \qquad \ell(\nu)=\int_{\mathbb C}\log^+|y|\,d\nu(y),
\]
omitting any atom at infinity and setting \(\log^+0=0\).
Each weak limit above gives
\[
                   V_{\nu_n}\longrightarrow V_\mu
                    \quad\text{in } L^v_{\rm loc}(\mathbb C)
                    \quad(1\le v<\infty)                              \tag{2}
\]
almost surely on one event for all these exponents and disks.
Every positive finite moment of the disk norm error tends to zero.
For an event-restricted conclusion set the error to zero off that event.
Where the scalar moments \(\ell\) are finite, ordinary potential convergence in any such disk norm, almost surely, in probability or in a specified positive moment, is equivalent to convergence of \(\ell(\nu_n)\) to \(\ell(\mu)\) in the same mode.
In particular for \(P\) under bounded average raw diagonal second moments, all these ordinary potential limits hold, including the almost-sure and all-moment limits for
\[
          (mn)^{-1}\log|\det(P(W)-zI_{mn})|
               \longrightarrow (\operatorname{tr}_m\otimes\tau)\log|P(s)-zI_m| .
\]

This resolves the unrestricted weak sufficiency and coupling questions in [Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and the weak comparison on the stated domains of [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The distinction between (2) and ordinary potentials is needed already for \(P=x_1\).
Take raw fair signs in the strict upper triangle and put \(e^n\) at the first normalized diagonal entry, with all other diagonal entries zero.
Both input hypotheses hold, but the largest eigenvalue is at least \(e^n\) by testing the first coordinate vector.
Thus the finite scalar \(\ell\) is at least one whereas for the semicircular law it is at most \(\log 2\).
The result gives no invertibility guarantee for the original arrays when the denominator can be singular, and makes no identification of the Taylor prescription with a Moore–Penrose inverse.

<a id="uniform"></a>
## Summability at a fixed tolerance

There is a uniform strengthening.
Use the [truncated moments](Yin_C_F0543_v1.md#statement)
\[
 \Gamma_n=\frac1n\sum_{j,i}\mathbb E\min(1,|W_{j,ii}|^2)
      +\frac{2}{n(n-1)}\sum_{j,i<l}
          \mathbb E\big[|\xi_{j,il}|^2\min(1,|\xi_{j,il}|^2/n)\big]
          \qquad(n\ge2).
\]
Fix a bounded metric for the specified weak convergence and take \(E_n\) to be the distance to the target, with the indicated event convention.
One may also take the norm error in (2) for any fixed disk and exponent, or the projective mass at infinity before reassignment.
For every \(\epsilon>0\) there is a \(\delta>0\) such that
\[
              \sum_{n\ge2}
                 \sup_{\Gamma_n\le\delta}
                           \mathbb P\{E_n>\epsilon\}<\infty .           \tag{3}
\]
Use any independent one-size laws with the required centering and variances, and zero for an empty supremum.
For the positive Gaussian perturbation include the supremum over all deterministic \(t>0\) at that size.
The truncation bound concerns the original laws.
One can ignore finitely many exceptional initial sizes in any of these statements.

In particular the [summability criterion for finite experiments](Yin_C_F0543_v1.md#summability) is satisfied for every stated weak comparison.
So is the [disk oscillation series](Yin_C_F0510_v1.md#statement) for the prescribed projected inverse residuals at either indicated event under the qualitative hypotheses.
There is no need to specify a common rate at which the two input errors tend to zero.

<a id="strict"></a>
## Determinant comparison behind the limit

Let \(M=I_n\otimes A_0+\sum_j W_j\otimes A_j\) be a [strictly expanding block](Yin_C_F0424_v1.md#statement) of channel order \(q\) over a fixed finite extension of \(\mathbb C(z)\), with strict expansion on the regular sheets outside finitely many points.
Write \(l\) for the free log determinant with normalized channel trace.
Almost surely on the sizes with \(M\) invertible over this field, real scalars \(b_n\) common to all disks and sheets satisfy
\[
             \frac1n\log|\det M|-q\,l(M(s))-b_n\longrightarrow0          \tag{4}
\]
in every finite local \(L^v,\ v\ge1\), in planar area taking maximum absolute error over the sheets.
The scalars may be chosen as the mean of the difference before centering on the unit disk on one measurable sheet.
In (3) one may also take the error in (4) on a fixed disk with these scalars, setting it to zero on the other sizes.

<a id="argument"></a>
## Reducing to three kinds of input laws

Discard zero noise coefficients.
If all vanish, strict expansion gives a scalar nonzero drift and (4) is an identity with \(b_n=0\).
If any active noise coefficient has rank one, use the [unrestricted rank-one comparison](Yin_C_F0560_v1.md#statement).
In the other cases mark one of smallest active rank \(r\ge2\).

Let \(\Sigma\) be the finite set of sign vectors \(\sigma\) admitting a common sign \(\tau\) and an invertible field matrix \(S\) such that
\[
           (SA_0)^{\mathsf T}=\tau SA_0,\qquad
           (SA_j)^{\mathsf T}=\tau\sigma_j SA_j\quad(j\ge1).
\]
These are exactly the [compatible signs](Yin_C_F0561_v1.md#statement) on the generic sheets.
Indeed for each choice of signs the equations are linear in the entries of \(S\).
Outside the zeros and poles of the fixed elimination pivots, a basis for their solutions over the field specializes to a basis at each evaluation.
The determinant polynomial in the basis coordinates is either identically zero or has a coefficient nonvanishing off a further finite set on all sheets.
In the latter case the field is infinite, so choose an invertible solution over it.
Use the distance
\[
 e_n=\min_{\sigma\in\Sigma,\ |\lambda_i|=1}
       \frac1{n^2}\sum_{i\ne l,j}
       \big(1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})\big),
       \qquad \rho_{il,j}=n\mathbb E[(W_j)_{il}^2] .
\]
An empty minimum is infinity.
On every deterministic subsequence with a positive lower bound on \(e_n\), (4) follows from the [separated comparison](Yin_C_F0571_v1.md#statement).

Consider next a deterministic subsequence with \(e_n\to0\).
Split it into finitely many sets by a minimizing sign vector with a fixed tie rule.
Work on any infinite such set and fix one solution \(S,\tau\) for its vector.
The marked coefficient of \(SA\) is symmetric or alternating.
Choose an invertible field matrix \(T\) taking the last \(q-r\) coordinate vectors to a basis of its kernel and the first \(r\) to a basis of a complement.
The kernel is also the left radical in the bilinear pairing.
Thus \(K_j=T^{\mathsf T}SA_jT\) retain the indicated signs and the marked \(K_j\) is \(\operatorname{diag}(B_0,0)\) with \(B_0\) invertible of order \(r\).
These fixed changes preserve strict expansion and field invertibility.
They add precisely
\[
                      \log|\det(T^{\mathsf T}S)|+\log|\det T|
\]
to both the normalized finite term and the weighted free term in (4), by the determinant identities for [fixed channel changes](Yin_C_F0526_v1.md#strict).
This cancellation is pointwise on the regular sheets.

Choose minimizing phases deterministically and put \(U=\operatorname{diag}(u_i)\), \(|u_i|=1,\ u_i^2=\bar\lambda_i\).
For \(X_j=UW_jU^*\), with a circle denoting zeroing the diagonal,
\[
 \begin{split}
 \mathbb E\big|(X_j)_{il}-\sigma_j(X_j)_{li}\big|^2
       &=\frac2n\big(1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l\rho_{il,j})\big)
                                                \qquad(i\ne l),\\
 \sum_j\mathbb E\|X_j^\circ-\sigma_j(X_j^\circ)^{\mathsf T}\|_{\rm HS}^2
       &=2n e_n=o(n).
 \end{split}
\]
Apply also the [deterministic site gauge](Yin_C_F0584_v1.md#phase) of the marked color in these coordinates.
It preserves the last estimate, as required by the [signed preparation](Yin_C_F0586_v1.md#statement).
Both site conjugations preserve the input assumptions and the full determinant.
No diagonal error has been required to respect either sign.
For \(\tau=1\) apply (5) of the [positive comparison](Yin_C_F0587_v1.md#statement).
For \(\tau=-1\) apply the [negative comparison](Yin_C_F0589_v1.md#statement).
The two theorems use exactly the least rank \(r\ge2\), these channel coordinates and the stated mean-square approximation on the strict uppers.
To apply these theorems to an infinite set of sizes, one may fill its complement before the last gauge with zero diagonals and independent raw fair signs multiplied by \(1\) for \(\sigma_j=1\) and by \(\mathrm i\) for \(\sigma_j=-1\).
The filled sequence satisfies the same hypotheses, with zero signed error at the added sizes.
Restrict the conclusion to the original set.
This proves (4) whenever \(e_n\to0\).

For clarity, the unit disk means are well defined.
A nonzero field determinant has locally integrable logarithm in every finite power by the [algebraic bounds](Yin_C_F0506_v1.md#statement).
For the free function one can also see local integrability by applying the separated comparison to auxiliary GUE inputs.
At any fixed regular level the strict tuple is nonshrunk, so these auxiliary evaluations are almost surely eventually invertible there by the [fixed-law theorem](Yin_C_F0385_v17.md#statement).
Thus they are eventually invertible over the field and the comparison gives the asserted integrability.
The GUE distance is bounded below since the off-diagonal pseudovariances vanish.
In each case just proved one can replace the scalars by the specified means, because the mean error on that disk tends to zero.

We use the [deterministic interval argument](Yin_C_F0557_v1.md#argument) to obtain the full sequence.
If (4) fails with positive probability, fix a disk of integer radius, a positive integer exponent and a rational positive tolerance witnessing infinitely many violations on field-invertible sizes on an event of positive probability.
For every \(k\ge1\) there are almost surely only finitely many such violations with \(e_n\ge1/k\).
On the event, up to a null set there are therefore arbitrarily late violations with \(e_n<1/k\) for each \(k\).
By continuity of probability choose successive deterministic finite intervals such that the probability of being in the event and missing all such violations in interval \(k\) is below \(2^{-k}\).
Keep just the sizes in interval \(k\) with \(e_n<1/k\).
Almost every path of the event has infinitely many violations on this deterministic subsequence, contradicting the result for \(e_n\to0\).
This reasoning uses no independence across sizes and proves (4).

<a id="assembly"></a>
## From the strict blocks to the roots

Use the [generic factorization and free identities](Yin_C_F0418_v6.md#generic).
In detail, injectivity gives finite \(l(Q(s))\), finite \(\ell(\mu)\), and a finite Hermitian evaluation with invertible denominator.
The last evaluation gives a nonzero determinant for \(L_z\) over \(\mathbb C(z)\) by the leading coefficient.
Apply the [two-sided flag](Yin_C_F0424_v1.md#flag) to \(L_z\), using one finite extension for the whole flag.
If the triangular pencil is \(U_0 L_z V_0\), put \(\beta=-\log|\det U_0|-\log|\det V_0|\).
With strictly expanding diagonal blocks \(M_\alpha\) of orders \(q_\alpha\),
\[
 \begin{split}
 \frac1n\log|P_n(z)|
     &=\beta+\sum_\alpha\frac1n\log|\det M_\alpha(W)|,\\
 m U_\mu(z)+h\,l(Q(s))
     &=(m+h)l(L_z(s))=\beta+\sum_\alpha q_\alpha l(M_\alpha(s)).
 \end{split}                                                          \tag{5}
\]
The free identity uses auxiliary evaluations only.
The finite factorization is algebraic on the original samples.
In particular it does not require the physical principal restrictions of the samples to be invertible.
Whenever \(P_n\not\equiv0\), every diagonal determinant is nonzero over the field.
Use (4) simultaneously for the fixed, finite list of blocks in (5).
Their basis factors cancel, giving
\[
             \frac1n\log|P_n|-m U_\mu
                    =h\,l(Q(s))+\sum_\alpha b_{\alpha,n}+o(1)
\]
in all the stated local norms.

If \(a_n\) is the actual leading coefficient of \(P_n\), then
\[
       \frac1n\log|P_n|=\frac1n\log|a_n|+m U_{\nu_n}
\]
for the projective probability, integrating over the finite roots alone.
This includes the case of degree zero.
For a smooth compactly supported test \(f\), integrate against \(\Delta f\).
The integral of each scalar term is zero and the error tends to zero by local \(L^1\) convergence.
The [distributional root identity](Yin_C_F0517_v1.md#proof) gives convergence of the integrals of \(f\) against the finite parts to \(\int f\,d\mu\).
These deterministic conclusions hold for every such test on the same event.
Since \(\mu\) has mass one in the plane, compactly supported cutoffs of arbitrarily large \(\mu\)-mass give tightness and convergence of the finite masses to one.
This proves the projective assertion, including the planar conclusion after reassignment.
On \(\det Q(W)\ne0\), the Schur identity
\[
             P_n(z)=\det Q(W)\det(R(W)-zI_{mn})
\]
gives the exact assertion.

For (1) use the [word-chain realization](Yin_C_F0394_v1.md#planar).
For example for a word \(x_{i_1}\cdots x_{i_k}\) one can use \(k+1\) auxiliary channels and take \(Q\) to have identity diagonal and only \(-x_{i_a}\) on the first superdiagonal in row \(a\).
The upper right entry of its inverse is the word.
Take direct sums, inserting the negative coefficients in the output rows of \(C\) and the selectors in the input columns of \(B\), keeping the constant term in \(D\).
The denominator has determinant one at every finite tuple and a bounded inverse at \(s\).
No assumption on eigenvalue multiplicities or kernels of \(P(s)-zI_m\) was used.
Bounded convergence of the integrals for each bounded continuous test proves weak convergence of the means.

<a id="regularization"></a>
## Two full-sequence prescriptions

For every deterministic \(t_n>0\), the [input noise argument](Yin_C_F0418_v6.md#limits) shows that the normalized arrays still satisfy both input conditions and that their denominators are almost surely eventually invertible.
Indeed the real multipliers on \(W,G\) have moduli at most one with sum of squares one.
The sum preserves centering, normalization and independence within a size.
Above a fixed threshold twice the larger summand bounds the modulus, and the larger summand exceeds half the threshold.
For the diagonal truncations use \(\min(1,|a+b|^2)\le2\min(1,|a|^2)+2\min(1,|b|^2)\).
The perturbed joint laws have densities, and in every sufficiently large size some Hermitian tuple has invertible denominator by the same generic evaluation argument.
Apply the exact assertion anew.

Use the [summable Taylor approximation](Yin_C_F0510_v1.md#noise) with one sufficiently small deterministic positive sequence.
For each fixed sufficiently large size, the homogenized polynomial is real analytic in the noise parameter and not identically zero almost surely.
After division by its first nonzero Taylor power the projective root probability tends to that of the leading form as \(t\downarrow0\).
Choose \(t_n<1/n\) so that the probability of distance exceeding \(1/n\) in a bounded weak metric on the sphere is below \(n^{-3}\).
Summability gives the same almost-sure limit for the Taylor probability in every coupling.
It agrees with the original projective probability on \(P_n\not\equiv0\) by using the constant Taylor term.
For its conditional mean take the given coupling of the inputs and adjoin fresh Gaussian tuples independent of the entire input sequence.
For almost every input path apply bounded convergence over the Gaussian variables to a countable dense family of continuous spherical tests.
As in the [conditional mean argument](Yin_C_F0517_v1.md#perturbations), their averages are versions of the prescribed conditional integrals at each size under any joint coupling with the same one-size laws.
The target has no mass at infinity, so compact cutoffs again give all the planar assertions.

<a id="modes"></a>
## Norms and one-size probabilities

The [centered kernel](Yin_C_F0393_v1.md#kernel) is bounded and continuous from the sphere into each fixed disk \(L^v\), with value zero at infinity.
Consequently weak convergence gives (2) with bounded norm errors.
For an event-restricted limit take \(\mu\) on the complement, so the error there is zero.
Bounded convergence gives every positive finite moment.
Use integer exponents and integer radii, then Hölder's inequality and restriction, for the common event.
When the positive logarithmic moments are finite, adding \(\ell\) gives the ordinary potential.
The two triangle inequalities, using the disk norm of a constant and subadditivity of positive powers below one, give the scalar equivalence.
For a matrix polynomial of positive degree under bounded average raw diagonal second moments, (1) verifies the missing hypothesis of the [polynomial moment estimates](Yin_C_F0393_v1.md#statement).
This gives every stated ordinary norm and moment limit.
A constant polynomial has identical finite and free probabilities.

To prove (3), first note that \(\Gamma_n\to0\) is equivalent to the two hypotheses by splitting each strict upper contribution at an arbitrary fixed \(\eta>0\) in normalized units.
Consider any one of the specified errors at one fixed tolerance.
For any sequence of one-size laws with \(\Gamma_n\to0\), realize the sizes independently, including independent Gaussian data where used.
Each error is a function of its size alone.
For the conditional mean use the version integrating the one-size Gaussian law.
For (4) use the fixed sheet and mean, with nonzero field determinant tested by the finitely many coefficients in its degree space.
Thus divergence of the sum of the exceedance probabilities would give infinitely many exceedances almost surely by independence, contradicting the proved conclusions.
If (3) fails, successively choose disjoint finite intervals with sums of suprema at \(\delta=1/k\) above four in interval \(k\).
Take the intervals sufficiently late that the zero-diagonal fair-sign law has \(\Gamma_n\le1/k\) there.
At each size in that interval choose admissible laws and, if applicable, a noise parameter attaining at least half the supremum whenever positive.
Fill gaps by the fair-sign model.
This gives \(\Gamma_n\to0\) and an infinite sum of probabilities, a contradiction.
This also gives the finite experiment assertion by restriction to the weak error there, or by its equivalence with the universal conclusion.
The projected oscillation assertion follows directly from the stated all-couplings equivalence for that series.

## Current assessment

[Selected decision](#decision-planar-reviewed)

## Assessment history

### Decision planar-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:16 |
| status | open |
| reason | The strict block comparisons cover the two signs and positive distance after deterministic changes of coordinates. Independent inspection of their joint application, the assembly and the probability quantifiers is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Planar limit](#statement) | All stated weak, centered and ordinary potential assertions under qualitative decay, including exact, projective, Gaussian and Taylor domains. |
| support | [Uniform estimates](#uniform) | Fixed tolerance, worst one-size probabilities, residual series and quantifiers. |
| support | [Strict comparison](#strict) | All strict blocks over the field on all their field-invertible sizes. |
| argument | [Cases](#argument) | Whole proof, beginning with the domain of signed solutions, two changes of basis and the subsequence argument. |
| support | [Realizations](#assembly) | Factorization, constant cancellation, roots and the polynomial case. |
| support | [Regularizations](#regularization) | Arbitrary positive noise sequences, Taylor forms and their conditional means. |
| support | [Norms and summability](#modes) | Mode transfers, uniform summability and residual criterion. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input normalization and independence. |
| dependency | [any fixed affine realization](Yin_C_F0418_v6.md#statement) | Exact and affiliated interpretation, including arbitrary drift. |
| dependency | [first nonzero Taylor form](Yin_C_F0418_v5.md#projective) | Homogenization and projective root convention. |
| support | [Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Sufficiency, diagonal assumptions and coupling scope. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix polynomials and the three denominator classes. |
| dependency | [truncated moments](Yin_C_F0543_v1.md#statement) | Equivalence of the two truncation conditions and the scalar bound. |
| dependency | [summability criterion for finite experiments](Yin_C_F0543_v1.md#summability) | Finite experiment version of the fixed-tolerance conclusion. |
| dependency | [disk oscillation series](Yin_C_F0510_v1.md#statement) | Residual series for the exact and projective weak comparisons. |
| dependency | [strictly expanding block](Yin_C_F0424_v1.md#statement) | Strict expansion and generic signed forms. |
| dependency | [unrestricted rank-one comparison](Yin_C_F0560_v1.md#statement) | Field comparison when any active rank is one. |
| dependency | [compatible signs](Yin_C_F0561_v1.md#statement) | Both transpose types and the minimum over phases. |
| dependency | [separated comparison](Yin_C_F0571_v1.md#statement) | Strict comparison with a positive lower bound on the distance. |
| dependency | [fixed channel changes](Yin_C_F0526_v1.md#strict) | Finite and free basis changes at regular evaluations only. |
| dependency | [deterministic site gauge](Yin_C_F0584_v1.md#phase) | Choice determined by the marked input law and preservation of the signed approximation. |
| dependency | [signed preparation](Yin_C_F0586_v1.md#statement) | Coordinates, gauge and initial hypotheses. |
| dependency | [positive comparison](Yin_C_F0587_v1.md#statement) | Equation (5) with arbitrary qualitative approach and least rank at least two. |
| dependency | [negative comparison](Yin_C_F0589_v1.md#statement) | Negative signed conclusion with the same gauge and rank requirements. |
| dependency | [algebraic bounds](Yin_C_F0506_v1.md#statement) | Logarithm of a nonzero algebraic determinant on all sheets. |
| dependency | [fixed-law theorem](Yin_C_F0385_v17.md#statement) | Auxiliary GUE eventual invertibility at each fixed regular level. |
| dependency | [deterministic interval argument](Yin_C_F0557_v1.md#argument) | Deterministic subsequence principle without independence. |
| dependency | [generic factorization and free identities](Yin_C_F0418_v6.md#generic) | Existence of a Hermitian evaluation, free logarithms and the two factorizations. |
| dependency | [two-sided flag](Yin_C_F0424_v1.md#flag) | Strict flag over one extension. |
| dependency | [distributional root identity](Yin_C_F0517_v1.md#proof) | Laplacian and actual leading coefficient on nonzero numerator sizes. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Everywhere exact matrix polynomial realization. |
| dependency | [input noise argument](Yin_C_F0418_v6.md#limits) | Input truncations, densities and eventual exactness. |
| dependency | [summable Taylor approximation](Yin_C_F0510_v1.md#noise) | Summable approximation to the first nonzero homogeneous Taylor coefficient. |
| dependency | [conditional mean argument](Yin_C_F0517_v1.md#perturbations) | Independent enlargement for conditional means on arbitrary couplings. |
| dependency | [centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity into local disk norms, including at infinity. |
| dependency | [polynomial moment estimates](Yin_C_F0393_v1.md#statement) | All ordinary disk limits for polynomials with the diagonal second moment bound. |

### Decision planar-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:26 |
| status | proved |
| reason | The four alternatives cover each strict block on its actual field-invertible sizes. The common scalars drop out of the root measures. Independent review verifies this assembly, the coupling quantifiers, the transfer to both regularizations and the uniform fixed-tolerance estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Planar limit](#statement) | All stated weak, centered and ordinary potential assertions under qualitative decay, including exact, projective, Gaussian and Taylor domains. |
| support | [Uniform estimates](#uniform) | Fixed tolerance, worst one-size probabilities, residual series and quantifiers. |
| support | [Strict comparison](#strict) | All strict blocks over the field on all their field-invertible sizes. |
| argument | [Cases](#argument) | Whole proof, beginning with the domain of signed solutions, two changes of basis and the subsequence argument. |
| support | [Realizations](#assembly) | Factorization, constant cancellation, roots and the polynomial case. |
| support | [Regularizations](#regularization) | Arbitrary positive noise sequences, Taylor forms and their conditional means. |
| support | [Norms and summability](#modes) | Mode transfers, uniform summability and residual criterion. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input normalization and independence. |
| dependency | [any fixed affine realization](Yin_C_F0418_v6.md#statement) | Exact and affiliated interpretation, including arbitrary drift. |
| dependency | [first nonzero Taylor form](Yin_C_F0418_v5.md#projective) | Homogenization and projective root convention. |
| support | [Axis A](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Sufficiency, diagonal assumptions and coupling scope. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix polynomials and the three denominator classes. |
| dependency | [truncated moments](Yin_C_F0543_v1.md#statement) | Equivalence of the two truncation conditions and the scalar bound. |
| dependency | [summability criterion for finite experiments](Yin_C_F0543_v1.md#summability) | Finite experiment version of the fixed-tolerance conclusion. |
| dependency | [disk oscillation series](Yin_C_F0510_v1.md#statement) | Residual series for the exact and projective weak comparisons. |
| dependency | [strictly expanding block](Yin_C_F0424_v1.md#statement) | Strict expansion and generic signed forms. |
| dependency | [unrestricted rank-one comparison](Yin_C_F0560_v1.md#statement) | Field comparison when any active rank is one. |
| dependency | [compatible signs](Yin_C_F0561_v1.md#statement) | Both transpose types and the minimum over phases. |
| dependency | [separated comparison](Yin_C_F0571_v1.md#statement) | Strict comparison with a positive lower bound on the distance. |
| dependency | [fixed channel changes](Yin_C_F0526_v1.md#strict) | Finite and free basis changes at regular evaluations only. |
| dependency | [deterministic site gauge](Yin_C_F0584_v1.md#phase) | Choice determined by the marked input law and preservation of the signed approximation. |
| dependency | [signed preparation](Yin_C_F0586_v1.md#statement) | Coordinates, gauge and initial hypotheses. |
| dependency | [positive comparison](Yin_C_F0587_v1.md#statement) | Equation (5) with arbitrary qualitative approach and least rank at least two. |
| dependency | [negative comparison](Yin_C_F0589_v1.md#statement) | Negative signed conclusion with the same gauge and rank requirements. |
| dependency | [algebraic bounds](Yin_C_F0506_v1.md#statement) | Logarithm of a nonzero algebraic determinant on all sheets. |
| dependency | [fixed-law theorem](Yin_C_F0385_v17.md#statement) | Auxiliary GUE eventual invertibility at each fixed regular level. |
| dependency | [deterministic interval argument](Yin_C_F0557_v1.md#argument) | Deterministic subsequence principle without independence. |
| dependency | [generic factorization and free identities](Yin_C_F0418_v6.md#generic) | Existence of a Hermitian evaluation, free logarithms and the two factorizations. |
| dependency | [two-sided flag](Yin_C_F0424_v1.md#flag) | Strict flag over one extension. |
| dependency | [distributional root identity](Yin_C_F0517_v1.md#proof) | Laplacian and actual leading coefficient on nonzero numerator sizes. |
| dependency | [word-chain realization](Yin_C_F0394_v1.md#planar) | Everywhere exact matrix polynomial realization. |
| dependency | [input noise argument](Yin_C_F0418_v6.md#limits) | Input truncations, densities and eventual exactness. |
| dependency | [summable Taylor approximation](Yin_C_F0510_v1.md#noise) | Summable approximation to the first nonzero homogeneous Taylor coefficient. |
| dependency | [conditional mean argument](Yin_C_F0517_v1.md#perturbations) | Independent enlargement for conditional means on arbitrary couplings. |
| dependency | [centered kernel](Yin_C_F0393_v1.md#kernel) | Continuity into local disk norms, including at infinity. |
| dependency | [polynomial moment estimates](Yin_C_F0393_v1.md#statement) | All ordinary disk limits for polynomials with the diagonal second moment bound. |
| review | [Independent review](../audits/reviews/Yin_R_F0595_v1.md#finding) | General planar theorem, arbitrary cross-size couplings, exact and projective events, regularizations, local norms and fixed-tolerance summability. |
