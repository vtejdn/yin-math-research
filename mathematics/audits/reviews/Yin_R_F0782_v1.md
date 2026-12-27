---
author: Yin
---

# Common diagonal choices and sample-dependent contractions

## Finding

On 2026-12-27T16:01 an isolated agent for Yin independently checked the complete argument of [the candidate dated 2026-12-27T15:58](../../claims/Yin_C_F0778_v1.md#decision-mean-matrix-candidate).
The reviewer took no part in development and received the fixed candidate, its specified mathematical inputs and the review instructions.
The reviewer consulted the linked rank estimate for (S) and used no development discussions, author defenses or other reviews.

**The proof establishes the [stated estimate](../../claims/Yin_C_F0778_v1.md#statement) and its two-signal consequence.**
The all-coefficient estimate (104) is the conclusion **at zero ridge**, as in the statement and the passage from (107).
At a positive ridge the assertions are (98), (99) on its specified range, (103), the estimates for the retained directions and the approximation (107).
There is no outstanding mathematical gap at this scope.

This distinction matters even for one deterministic matrix \(D=e_1e_2^*\).
At a positive ridge the diagonal normal equations set all corrections except possibly the second to zero.
Thus \(X^{1/2}A\) still has rank one and is nonzero by invertibility, so its operator norm is \(\sqrt n\) times its normalized Hilbert–Schmidt norm.
Neither bound of (104) can hold uniformly for the full original list at positive ridge.
The input satisfies (102) and the boundedness assumption, and the zero-ridge conclusion allows its limiting seminorm to vanish.

### Stationarity and the order of the choices

At each step the old functions of the records are fixed, including \(X_-\) and the retained \(H_k\).
For a given positive \(X\) on the finite probability space use the inner product
\[
  \langle B,C\rangle_X=\mathbb E\operatorname{Tr}(B^*XC).
\]
Project each \(D_j\) onto the same span of the \(H_k\) and deterministic coordinate diagonals.
The Gram matrix of any other residual list equals the projected residual Gram matrix plus the Gram matrix of its deviations from that projection.
The cross terms vanish entrywise.
Pairing the difference with \(G>0\) proves joint minimality and explains why \(G\) drops out of both normal equations.
Independence modulo the diagonals follows from (105) for \(X_-\) and persists as linear independence for every strictly positive \(X\).
In the initial step only the coordinate projections occur.

Jensen's inequality for \(\log\) and the determinant bound by the product of diagonal entries give the lower bound
\(\mathbb E\operatorname{Tr}X-(1-\lambda)\mathbb E\log\det X\) for the initial terms since \(X_-^{-1}\ge I\).
Each outcome has positive weight, and \(\tau\operatorname{Tr}G-\eta n\log\det G\) controls both boundaries in \(G\).
The fixed-image projection varies continuously, so the reduced problem attains a minimum.
Differentiation in each \(X\) cancels the outcome probability even in the term \(\lambda\sum_i\log t_i\).
Writing \(Q_{jk}=\mathbb E\operatorname{Tr}(R_j^*XR_k)\), the last term is \(\operatorname{Tr}(GQ)\).
These derivatives give (106), with (98) as the initial case.
In particular
\[
 \mathbb E\operatorname{Tr}(I-V^*V)
 =\lambda n+\operatorname{Tr}(GQ)
 =(\lambda+b\eta)n-\tau\operatorname{Tr}G .
\]
The inverse equation gives \(V^*V\le I\), \(\|X^{1/2}T^{-1/2}\|\le\lambda^{-1/2}\) and \(\|X^{1/2}\mathcal R\|\le1\).
Applying the last array to \(G^{-1/2}w\otimes x\) yields the operator bound in the coefficient norm.
The Gram identity gives the exact subtraction \(\tau\|w\|^2/n\) in the squared mean.
Thus the positive-ridge restriction in (99) gives mean square at least \(\eta/2\) for a unit vector in that coefficient norm.

### Rank changes and uniform tests

With all numerical choices held fixed, the rank change of a linear combination is bounded by the sum of those of the bounded list.
A horizontal concatenation has the same type of bound.
The identity for differences of products and the inverse identity therefore propagate bounded changes through \(X^{-1},X\) and (101).
In particular \(J^*J=T^{-1/2}XT^{-1/2}\) and \(J^*X^{1/2}=T^{-1/2}X\) require no estimate of the rank change of a square root.
For the comparison contraction, congruence by \(X^{1/2}\) takes the pencil \(X_-^{-1}-tX^{-1}\) to \(VV^*-tI\).
A rank-\(r\) change costs at most \(r\) positive eigenvalues in either direction by intersection with its kernel.
Integrating the counts on \([0,1]\) controls the trace even when the similar product is poorly conditioned.

The other test matrices have uniformly bounded norm on the normalized balls, so each normalized trace has oscillation \(O(1/n)\) per record by the rank bound.
The variance under each exponential tilt on an interval of length \(a\) is at most \(a^2/4\) by comparison with its midpoint.
Integrating twice and iterating the conditional exponential bounds over \(O(n)\) records gives an exponential tail in \(n\) for every fixed accuracy, also for the real and imaginary parts separately.
The means for the diagonal square and mixed term are respectively \(|L|_2^2\) and zero by \(\mathbb E X_{ii}=t_i\) and the separate coordinate equations.

For a diagonal space of complex dimension \(d\), use at most \(2d+2\) real variables for the coefficients, the threshold and a perturbation distinguishing equality in the signs of \(|L_{ii}|^2-z^2\).
The \(2n\) polynomials have degree at most two.
The [sign estimate](../../claims/Yin_C_F0773_v2.md#signs) therefore costs \(O(\delta n\log(2/\delta))\) in the logarithm, including the prescribed collection for fixed small \(\delta\) and sufficiently large \(n\).
Small algebraically independent perturbations preserve finitely many strict witnesses and exclude dependent active gradients by the displayed parameter count there.
At a distance minimizer the active gradients span the displacement by the inward descent test.
The independent target and constants force algebraic independence of the solution coordinates by the monomial count.
The determinant polynomial is nonzero at zero multipliers by independence of the real gradients, hence nonzero at the actual solution.
For each active set of size \(j\), [the rank estimate (48)](../../claims/Yin_C_F0765_v1.md#jacobian) applies with \(a+j\) independent equations in \(a+j\) variables.
At the least total power of the equations in a putative relation, the Taylor terms involve independent monomials of their differentials.
The corresponding coefficient combinations vanish on the selected points, contradicting independence of the restrictions.
This justifies (48), whose interpolation ratio tends to \(D^{a+j}\).
The \(2^j\) possible active signs and sum over sets give (S), including its use with a small additional variable for equality.

For a large set \(S\) of at least \(\epsilon n\) coordinates the projection test gives squared Hilbert–Schmidt norm at least \(|S|/2\) for \(J\pi_S\).
At most \(|S|\) singular values are nonzero and each is at most \(\|J\|\), so at least \(|S|/(4\|J\|^2)\) are at least \(1/2\).
Scaling these columns by moduli exceeding \(M\) multiplies the lower bound by at least \(M\), as seen by pulling the input subspace back by the invertible diagonal on \(S\).
One can now dominate the bounded operator being added.

For smaller \(S\) the removed normalized squared mass of \(B\) is at most \(\epsilon\) in the single-step normalization.
The remaining diagonal lies in the restricted space with sup norm at most \(M\), whatever its original coefficients.
The trace products are uniformly Lipschitz on the bounded balls in this norm and the coefficient norms, by the operator bounds.
The real dimensions of those spaces give the stated volume estimates for nets, including on the quotient by the null space at zero ridge.
Thus the centered mixed term and the deviation of the square can be made small enough to leave \(\eta/4\) in normalized squared norm.
An operator bound \(B_0\) and normalized squared norm at least \(q>0\) imply at least \(qn/(2B_0^2)\) singular values of size at least \(\sqrt{q/2}\).
Column restriction preserves this lower conclusion for the full input.
All accuracy requirements and \(M\) can be fixed before decreasing \(\delta\) to absorb the entropy in the tails.

### Successive projections

At each later step take \(\lambda+b\eta\) smaller than both the remaining normalized trace budget per step and a sufficiently small fraction of the earlier singular count divided by \(n\).
Indeed \(X_- - X=X_-^{1/2}(I-V^*V)X_-^{1/2}\), and each singular value of \(V\) below \(1/2\) costs at least \(3/4\) in trace deficit.
The concentrated deficit then allows fewer than half the earlier count to be lost.
Requiring images to be orthogonal to the bad right singular directions imposes at most that many linear constraints.
This gives the earlier estimate after multiplication by \(V\) on the intersection of two events, without requiring independence.

For a fixed diagonal \(L\) one may use its span and average the surviving count times the squared threshold to obtain (105) for the new weight.
This works for any deterministic output of the minimization, with no simultaneous test over all diagonal spaces.
Projection decreases the individual squared mean and (102) bounds that of \(D_j\).
Applying (105) to \(D_j-R_j\) bounds \(Pe_j\).
Weighted Cauchy–Schwarz in the coordinate equation, with the old operator bound and \(X\le X_-\), now gives the last bound of (103).

On the new Gram eigenspaces the identity
\(\eta G^{-1}=M+(\tau/n)I\)
bounds the squared operator norm of the normalized retained combination by \(2\|v\|^2/\eta\) and of the discarded combination by \(2\tau\|w\|^2/(n\eta)\).
These changes of basis depend only on the laws, so even small retained eigenvalues pose no rank problem.
For \(\|v\|\) small relative to \(\|u\|\) the perturbation bound preserves the earlier estimate.
Otherwise \(\|v\|=1\) after normalization and \(\|u\|\) is bounded.
The new squared term has mean one.
Its mixed trace with the old list is centered by the common projection and controlled by bounded rank changes and bounded norm, with loss \(O(|S|/n)\) on deleting columns.
The mixed term with the diagonal is centered separately on every remaining coordinate.
Here the appropriate bounded diagonal on the retained columns is the restriction of \(T^{1/2}L\).
The same set and net estimates apply since the space was multiplied by a fixed diagonal.
The square of the old part plus diagonal is nonnegative, so sufficiently small discarded fraction and trace tolerances leave at least \(1/2\) as claimed.
The large-set case uses the bounded sum of old and new operators.
Only finitely many decreases of the dimension allowance and exponential rate are needed.

### Singular limit and the second signal

The coordinates of each \(A_{lj}\) in the old directions are columns of \(P\), and those in the new retained directions involve \(\sqrt{m_j}\), bounded by the residual mean estimates.
Later contractions decrease the discarded errors.
This proves (107), including uniform boundedness of \(U_\tau\).
At fixed size the extra assumption on \(T_s^{1/2}D_{lj}\), the inequality \(t_{si}\le t_{li}\) and (103) allow simultaneous subsequences for \(J_s,\widetilde A_{lj},U_\tau\) on the finite experiment, fixing the retained dimensions.
Only bounded rescaled data are needed.
Raw \(\theta\), \(G\) and inverse weights need no finite limits.
The single-step version follows from (100) by the same weighted Cauchy–Schwarz argument, and (98) gives the limiting coefficient form with the factor \(\eta^{-1}\).
Bounded rank differences for the relevant products persist by closedness even when a limiting weight is zero.

Write \(U_0=\lim U_\tau\).
The averaged count at zero diagonal and the norm estimate in (107) give \(c_1\|U_0c\|\le v(c)\le C_1\|U_0c\|\) in the successive normalization.
Thus every null direction gives a zero contracted product on every outcome.
For \(v(c)>0\) the retained count applies eventually to \(U_\tau c\).
Use \(T_s^{-1/2}L\) at positive ridge for each final rescaled \(L\).
Its space has unchanged dimension and needs no norm bound.
After fixing the numerical limits and prescribing the collection, the finite support permits a further subsequence with the same good set of outcomes.
On this set the singular value error from (107) tends to zero for each fixed \(c\), leaving the count at a fixed multiple of \(v(c)\).
The good set is common to all coefficients and all members of that collection.
No interchange with a limit in \(n\) or continuity of the later input rules is needed.

Right multiplication by \(U^*\) handles the first signal when \(v(c')\ge c_1z\).
In the other case \(z>0\), and the previous sign count with variable threshold and the final Gram projection test give the large-coordinate estimate for all eligible sets of size at least \(\alpha n\).
The bounded first signal costs at most \(C_*c_1z\) in operator norm.
Choosing \(c_1\) sufficiently small leaves a fixed multiple of \(z\), also when \(v(c')=0\).
Intersection with the kernel of an added rank-\(r\) matrix costs at most \(r\) dimensions.

### Inputs and limits of the finding

The deterministic objective (72) matches the starting point.
The changed coordinate term and the expectation, concentration and limit arguments are justified in the candidate itself.
The sign and interpolation estimates were checked at the linked local proofs.
No unverified external theorem is needed for these steps.
This review does not certify external bibliographic priority.
The conditional exterior estimate permits a sample-dependent contraction but still requires prescribed raw column spaces and restoration data with the stated bounds.
This finding establishes neither those application hypotheses nor an Axis B convergence or invertibility result.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Successive estimate](../../claims/Yin_C_F0778_v1.md#statement) | Fixed laws, step order, input bounds, trace loss, limiting seminorm and simultaneous count for each prescribed collection. |
| [Finding](#finding) | [Single step](../../claims/Yin_C_F0778_v1.md#argument) | Equations (98) and (99), their normalizations and the positive-ridge restriction. |
| [Finding](#finding) | [Stationarity](../../claims/Yin_C_F0778_v1.md#mean-choice) | Coercivity, weighted projection, derivatives and rescaled products in (100). |
| [Finding](#finding) | [Trace tests](../../claims/Yin_C_F0778_v1.md#mean-concentration) | Rank differences, moment bounds and limiting Gram products in (101). |
| [Finding](#finding) | [Arbitrary diagonal sizes](../../claims/Yin_C_F0778_v1.md#mean-unbounded) | Sign patterns, restricted nets, singular counts and dimension allowance. |
| [Finding](#finding) | [Successive hypotheses](../../claims/Yin_C_F0778_v1.md#successive) | Equations (102) and (103) and the limiting scope of (104). |
| [Finding](#finding) | [Earlier directions](../../claims/Yin_C_F0778_v1.md#successive-choice) | Projection, comparison pencil, trace cost and independence modulo deterministic diagonals in (105) and (106). |
| [Finding](#finding) | [New directions](../../claims/Yin_C_F0778_v1.md#successive-test) | Spectral cutoff, mixed terms and simultaneous counts through a bounded number of steps. |
| [Finding](#finding) | [Final limit](../../claims/Yin_C_F0778_v1.md#successive-limit) | Estimate (107), common subsequences and pullback of the prescribed diagonal spaces. |
| [Finding](#finding) | [Second signal](../../claims/Yin_C_F0778_v1.md#signal) | Right diagonal unitaries, weak thresholds, null directions and final rank loss. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Exterior estimate](../../claims/Yin_C_F0770_v1.md#statement) | Permitted dependence of the contraction and separate hypotheses for an application. |
| [Finding](#finding) | [Deterministic objective](../../claims/Yin_C_F0771_v1.md#ridge) | Formula (72) and the changes needed for common numerical choices. |
| [Finding](#finding) | [Sign count](../../claims/Yin_C_F0773_v2.md#signs) | Proof of (S), dimension divisor and equality signs for quadratic predicates. |
| [Finding](#finding) | [Polynomial evaluations](../../claims/Yin_C_F0765_v1.md#jacobian) | Proof and use of (48) for independent equations in the sign estimate. |
