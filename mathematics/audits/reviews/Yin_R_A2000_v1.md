---
author: Yin
---

# Sparse powers, abelian cosets and the lower Brown radius

## Finding

At 2026-12-27T06:01 UTC I independently reviewed the full statement and argument of [C2033 v1](../../claims/Yin_C_A2033_v1.md#decision-initial) dated 2026-12-27T05:59 UTC for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received no proposer discussion, defense or earlier verdict on C2033.
I formed my assessment from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs before checking the selected dependency decisions and their review coverage.

The argument proves the stated implications, including (2), the block conclusion, (6) for the indicated supports, the test (7) and the integral bound (8).
The separated exponents alone give finiteness, with a possibly negative lower bound when \(R>1\).
The result leaves the general torsion-free questions of the contract open.

### Comparing the sparse powers

In the finite matrix von Neumann algebra the initial and final projections of an injective square matrix have equal trace, hence the matrix has dense range.
This applies to each power and also gives injectivity of its adjoint.
The support subgroup acts on each right coset by the same regular representation, preserving the trace at the identity.
Using the state \(\mathrm t/k\) in C1505 and multiplying the resulting laws by \(k\) gives the claimed mass.
Injectivity removes the sole difference between the full and omitted-zero logarithms even if the negative integral diverges.

For (3), a finite succession of extractions makes each quotient fixed or escaping.
The fixed quotients determine the classes by transitivity.
The \(k\) evaluations at the identity determine the entire row by right translation and continuity.
In their direct sum the cross terms of the translated class outputs are bounded by \(o(1)\) times the sum of their squared norms, using finite bases and \(2xy\le x^2+y^2\).
Consequently vanishing of the combined evaluations eventually forces every class output to vanish.
The least singular value of the fixed evaluation map on the orthogonal complement of its kernel is positive whenever that complement is nonzero.
This proves eventual equality of kernels and a common lower bound along the extraction.
Applying this to a sequence of different kernels or of deteriorating lower bounds proves both global assertions.
An identical pattern with the same fixed quotient values gives the same class maps, so the proposed count by patterns is sufficient.

For each cut in C2029, subtracting a nearest vector of the corresponding coefficient subspace bounds the norm of the restricted power by the distance in (12) times a fixed constant.
The first cut is \(P\) by nesting and equality of traces, and the last is the identity.
For any strictly larger positive base, one sufficiently large extracted power absorbs the constant for a smaller intermediate base.
Division with remainder by that single exponent gives (4) and its analogue for \(X\) at every exponent.
Invariance gives \(\|X^nP\|=\|S_0^n\|\), with the latter positive by injectivity.
The largest row loses at most a factor \(\sqrt{k}\), so submultiplicativity on this same range gives (5) with the factor \(d_n\) retained.

Failure of (2) gives room for \(h\) by strict inequality, also when \(\rho=0\) or \(R=1\).
The logarithms of the number of coefficient choices and the upper bound on the number of sums, divided by \(N\), have limits \(Bh\) and \(D(h+\log u)\), respectively.
In the first occupied block of the resulting relation, ordered by earliest nonzero coefficient, projection to the kernel complement leaves a term of norm at least \(d_{n_i}\).
The later terms there cost at most \(BC'_s\exp((h+\delta_B\log s)N)d_{n_i}\) in total.
The exponent is negative, a contradiction independent of the identities of the blocks across windows.
Integration of the lower bound for \(\log\rho\) contributes the factor \(k\).

The doubling selection has ratios between \(2\) and \(2L\), and positive upper density gives gaps of order \(M\) by taking every \(\lfloor cM/B\rfloor\)-th member among at least \(cM\) members.
If zero occurs, \(B>qkb\) precludes arbitrarily late logarithmic windows of length \(r\) with \(B\) points spaced by \(1/r\), since each exponential gap would be at least \(Ne^{-r}(e^{1/r}-1)\).
Within one interval, two starts of the same color enclose at least \(B\) starts counting both endpoints.
Their separation therefore exceeds \(r\).
Across intervals the parity rule leaves an entire intervening interval.
Subtracting the initial block diameter, less than \(1/r\), still leaves gaps tending to infinity, giving both ratio limits after discarding finite color classes.

### One translate

The fixed order of the translated list allows the same \(A(c_l)\) at every index of the commuting extraction.
Its dense range permits cancellation on the right, so the conjugates of \(X\) coincide.
Fixing the finite bijection on labels makes \(g_jg_{j_0}^{-1}\) central in the support subgroup.
The rational dependence has distinct exponents, so its two endpoint coefficients are units over \(\mathbb QH\).
The two recurrences thus give the claimed finite coset list for all powers, and a single nonzero label of each \(A_j\) puts \(h_j\) in another fixed finite coset list.

The resulting inverse system has independent columns over the fraction field because clearing denominators preserves a nonzero kernel vector in the free coset coordinates, contrary to injectivity.
There are finitely many minor positions and the determinant expansions have uniformly bounded exponents in each variable.
In a product of nonzero Laurent polynomials the two extreme coefficients in any variable survive since the remaining coefficient ring is a domain.
This bounds the exponents of every nonzero Laurent quotient and therefore the number of inverse labels, including rank zero for \(H\).

### Central and arbitrary abelian cosets

Clearing one dependence uses only finitely many labels of \(H'\), hence a finitely generated free abelian \(H\).
In the noncentral case all coefficients act on the left and the smallest power cancels on the right by dense range.
Right multiplication is linear on the free left module with cosets \(Hs\) and remains linear after extension of scalars.
The relation kills the cyclic vector and hence the whole cyclic space, giving finite dimension and invertibility by its two nonzero endpoints.
Freeness makes the extension injective.
In the central case the extension also preserves multiplication.
Each primary idempotent is nonzero after splitting, and an idempotent commuting with \(T\) that kills a cyclic vector vanishes on the whole space.
Thus none of the grouped vectors used for normalization vanishes.

Distinct Laurent monomials have distinct weights, so comparison of coefficients in the iterated Laurent expansion gives the asserted eigenvectors in \(K\).
Separability allows the indicated derivation on the splitting field.
The coefficient derivative of the monic minimal polynomial of a constant vanishes at that constant and has lower degree, so all coefficients lie in \(\mathbb C\), and the constant itself does too.
When \(H\) is trivial there is just one class of roots.

In the separation argument, conjugating \(\partial\) by multiplication by \((\beta_i/\beta_1)^n\) gives \(\partial+n b_i\).
A derivative acting on \(b_i\) cannot increase the degree in \(n\), so the coefficient of degree \(m\) in the transformed operator is exactly multiplication by \(a_m b_i^m\).
Its injectivity gives a nonvanishing leading minor in fixed complex bases.
Induction applies to the full finite spans of the coefficient maps, uniformly over the varying inputs.
The coordinatewise version follows by taking a maximum over the finite coordinate list.

At most \(b\) labels give at most \(b\) weights even across all matrix positions.
After separation the polynomial and each class vector can be scaled independently since every class equation is homogeneous in each.
In the fixed finite-dimensional output spaces, all terms containing a differentiation factor \(1/n\) vanish in the limit.
The nonzero limit vector forces \(P_*(a_i)=0\) in the field, so \(a_i\) is constant.
Differentiating the minimal relation for \(\beta_i\) and subtracting \(d a_i\) times it gives \(\partial a=d a_i a\) for the nonzero constant coefficient.
Thus \(\beta_i^d/a\) is constant and a common power gives the desired monomials.
Equal monomials would make a ratio of representatives algebraic over \(\mathbb C\), merging the two classes.

For fixed \(r\ge1\), the bound \(b^{pr}\) on \(X^{prn_j}\) gives a bounded order annihilator.
The class vectors after removing \(h_i^{rn_j}\) lie in fixed complex spans by the nilpotent expansions.
Separation first gives individual constant-coefficient annihilators there.
Taking a finite basis from the selected vectors and multiplying its annihilators gives a fixed polynomial for the entire span.
Restoring the monomial translates each root by \(rn_j\partial h_i/h_i\).
Distinct slopes make the translated root sets disjoint eventually.
Reduction modulo the coprime polynomials now projects each summand out of the known Laurent vector by a polynomial in \(\partial\).
This acts diagonally on the monomials and introduces no labels, giving the required bound separately on each summand.

In the central algebra the normalized sum \(B_n\) has nonzero complex eigenvalues on all primary components and uniformly bounded nilpotence indices.
The bounded degree inverse polynomial therefore preserves a uniform support bound.
Multiplying the proposed inverse by \(X^{pn}\) gives \(\sum_i U_i(n)^2 B_n^{-2}=I\) by pairwise annihilation.
For the noncentral module one instead uses the linear map \(B_n\).
Its characteristic polynomial has complex coefficients and nonzero constant term, allowing \(B_n^{-1}\) to be written in powers \(1\) through \(d\) with no constant term.
On \(E_i\) the extra factor \(h_i^{-n}\) converts \(B_n^{-1}\) to \(T^{-pn}\), giving the exponent \(-(r+1)n\) in the sum.
Only \(d\) values of \(r\) need simultaneous separation.
The resulting vector descends to \(Y_nX^{pn}=I\), and \((X^{pn}Y_n-I)X^{pn}=0\) gives the other identity by dense range.

The solution on its finite support is unique and the equations are rational, so it has rational coefficients.
One invertible power gives a rational inverse of \(X\).
Multiplication by \(X^{(p-1)n}\) to recover \(X^{-n}\) increases the support size by a factor of at most \(b^{p-1}\), including \(p=1\).
Coset refinement for a finite-index abelian subgroup and inversion of labels under adjoints preserve the required bounds.
C2028 (2) applies in each torsion-free case on a common sequence of positive and inverse powers, using \(pn_j\) if needed.
The augmented determinant is a nonzero integer.

### Specialization and finite columns

If \(\rho=0\), (4) makes every nonzero scalar shift of \(S_0\) invertible by a convergent series, and \(S_0\) itself is injective.
Thus no nonzero polynomial in the restriction vanishes.
C1505 (3) permits simultaneous restriction of the commuting family.
Localization is nonzero because no denominator kills the unit.
The relations become monic in the other generators over \(\mathbb C(t)\), so a maximal field quotient retains all the displayed linear identities, including those with arbitrary complex coordinates from \(W_1\).
The finite integral algebra over \(\mathbb C[t,1/D]\) cannot contain \((t-t_0)^{-1}\) by the stated monic equation argument.
A field quotient after specialization is therefore \(\mathbb C\), with algebraic values by (7) and a nonzero functional by the equality at \(c_j\).
A rational basis extension and denominator clearing give a fixed number field of degree \(e\).
At infinitely many indices the norm is a nonzero integer bounded in modulus by a constant times \((\epsilon(R+\epsilon)^{e-1})^{n_l}\) by the first and last estimates of C2029 (12).
Choosing the base below one proves the contradiction without any rank invariance assumption.

The finite restriction has positive integral Gram determinant, so the mean of \(\eta_j\) is its logarithm divided by \(2n_jd_j\).
The left singular vectors above the threshold carry at least \(1-e^{-2\epsilon n_j}\) each in \(L_j\).
The ordinary trace on the output coordinates is \(|E_j|\mathrm t(L_j)\), giving (9).
For large \(j\) the two outside norms together cost at most \(e^{\epsilon n_j}\).
The strict high space of \(|T_j|\) therefore meets the kernel of the discarded high part of the product trivially.
Its trace is bounded by the rank of that part, which cannot exceed the high mass of \(|X^{n_j}|\).
Polar decomposition gives the same positive tail for \(|T_j^*|\).

Division by \(k|F_j|\) gives the factor \(\gamma/k\).
Taking the upper limit first at continuity radii and then decreasing \(\epsilon\) gives the required tail bound off the at most countable atom set.
The capped tail is exactly the normalized law on the upper interval of length \(k/\gamma\).
The common upper bound allows the reverse Fatou estimate on every finite clipping interval, and the losses below that bound increase monotonically as the lower cutoff recedes.
This proves (8) even with possible mass at zero.
It forces \(k/\gamma\le k-\nu(\{0\})\), excluding finite expansion when all mass is at zero.
Subsequences approaching the finite lower limit and finite sets approaching each infimum suffice for the stated application.

### Sources and limits

I found the recorded sources adequate for the uses above.
I checked the relevant coverage in [R1996](Yin_R_A1996_v1.md#finding), [R1995](Yin_R_A1995_v1.md#finding), [R1464](Yin_R_A1464_v1.md#finding), [R1349](Yin_R_A1349_v1.md#finding) and [R1928](Yin_R_A1928_v1.md#finding).
The C1504 premise in R1464 is covered by the [selected decision](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) and [R1463](Yin_R_A1463_v1.md#finding).
The uses of C1391 and C1961 reduce to the integral Gram observation and the rank argument checked above.
No summable inverse hypothesis from the conditional part of C2028 enters.
I relied on the accepted inputs at these scopes without a new audit of the original papers or a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2033 v1 statement](../../claims/Yin_C_A2033_v1.md#statement) | All hypotheses and conclusions, including the block description, translated and abelian supports, specialization and column tests stated in the argument. |
| [Finding](#finding) | [C2033 v1 argument](../../claims/Yin_C_A2033_v1.md#argument) | Entire proof through (1)–(9), including both separations, the noncentral cyclic module, examples, corollaries and scope limits. |
| [Finding](#finding) | [C2029 v1](../../claims/Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Commuting extraction, uniform translate comparison, finite radial support, Brown potential, first and last cuts in (11)–(12) and the number field norm estimate. |
| [Finding](#finding) | [C2028 v1](../../claims/Yin_C_A2028_v1.md#decision-reviewed-support-estimate) | Equality (2) for common bounded supports of positive and inverse powers over torsion-free groups. |
| [Finding](#finding) | [C1505 v1](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown projections, intertwiner invariance and weak convergence of rooted singular laws with the trace scaled by \(k\). |
| [Finding](#finding) | [C1391 v1](../../claims/Yin_C_A1391_v1.md#decision-reviewed-sign-determinants) | Positive integral Gram determinant for independent integral columns, without a parity or group assumption. |
| [Finding](#finding) | [C1961 v1](../../claims/Yin_C_A1961_v1.md#decision-reviewed-log-intervals) | Spectral comparison by cutting the middle factor, also proved directly here for bounded matrices. |
