---
author: Yin
---

# Independent review of the loss under noncentral compression

## Finding

At 2026-12-14T00:02 UTC I reviewed for Yin the entire [C520 candidate](../../claims/Yin_C_A0520_v1.md#decision-initial) of 2026-12-13T23:59 UTC, unfiltered Git blob `19c1518189bb061475247259de2f13f3a4e67403`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and review assignment without development dialogue, defenses or prior verdicts.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the reviews of the supporting claims.

**The proof establishes (1), (2) and (6) with the stated quantifiers.**
The first estimate permits a singular compression and a singular crossing map.
The second permits an arbitrary projection when the original positive operator is injective.
The quotient criterion assumes \(D(N)\) and a sequence satisfying (3) and the rank limit in (6).
It gives a finite lower bound when the lower limit of the averaged losses is finite.
Existence of such families in general and the unrestricted questions in A0006 remain open.

### The singular pivot and the two limits

Writing \(E=de\) gives \(C=(dI-E)TE\), so (7) and the added shifts are integral.
Both occurrences of \(z_j\) factor through \(p=s(C^*C)\), and the entire pivot row takes values in \(q=s(CC^*)\).
Deleting the unused subspaces preserves the spectral measure away from zero.
If \(C=v|C|\), the output identification by \(v^*\) turns the pivot into \(d^2|C|\) on \(p\), preserving its positive singular values with inherited trace.
The first row operation then uses \(v/d^2\) on this identified row.
It cancels \(Cz_j\) and leaves \(x_j-Yx_{j-1}\).
The column operation uses \(p/d^2\), and \(Cp=C\) cancels the remaining dependence of the pivot on \(x_{j-1}\).
These operations require no lower spectral gap for \(|C|\).

The identity equations give \(x_j=Y^jEu\) when their outputs vanish.
Since \(Ye=X\) and \(eX=X\), the last diagonal becomes \(EY^mE=d^2X^m\).
Eliminating the identity equations uses only their own rows and changes of the \(x_j\) inputs, so the adjacent \(u\) term survives unchanged.
For fixed \(m\) the coefficients of these shears involve finitely many products of fixed bounded operators, repeated by direct sum over \(l\).
The inverse shears have the same uniform bounds in \(l\).

On the copies of \(\ker X\), (8) has one copy of this kernel as nullspace and only ones among its positive singular values, also for the empty positive spectrum at \(l=1\).
On the support of \(X\), backward substitution gives injectivity and the triangular formula gives \(l\mathcal P_N(d^2X^m)\).
Zero corners contribute nothing.
Every retained pivot is injective, so the remaining nullity is at most \(k\), including when \(C=0\) or \(X=0\).
Applying the change of metric before deleting the zero coordinates would lose this uniform bound.

For a shear \(D\) and a missing range projection \(f\), the complementary term in C347 v7 is half the trace of the logarithm of \(f(D^*D)^{-1}f\) on \(f\).
This compression lies between \(\|D\|^{-2}f\) and \(\|D^{-1}\|^2f\).
The ordinary logarithm of the shear is zero by triangular factorization.
Taking adjoints gives the other side, and polar decomposition equates the missing range trace with the nullity in the square corner.
Thus each correction is finite and bounded independently of \(l\).
The nonnegative finite logarithm of the integral system and the finite logarithm of \(d^2C\) exclude \(\mathcal P_N(X)=-\infty\).
Dividing by \(lm\) and taking \(l\) to infinity leaves
\[
 \mathcal P_N(X)\ge -\mathcal P_N(d^2C)
                  -\frac{2\operatorname{rk}_N(X)\log d}{m}.
\]
Now \(m\) can tend to infinity with no uniform bound on the shear norms in \(m\).
The support mass of \(d^2C\) is the crossing rank and its norm is at most \(d^4M\), giving the second bound in (1).
In the two-dimensional example the lower right entry of \(e\) is \(1/(b^2+1)\), forcing the stated denominator.
The vector \((0,1)^{\mathsf T}\) has nonzero components in both subspaces, giving crossing rank one and the sole positive compressed eigenvalue \(1/d\).

For (2), a zero quadratic form on \(e\) would give a kernel vector of \(T^{1/2}\).
An excess of compressed spectral mass in \((0,x]\) would force a common nonzero vector with the spectral space of \(T\) above \(x\), on which the form is strictly larger than \(x\) times the squared norm.
Integrating the distribution inequality gives \((\operatorname{tr}_N e)\log M-\mathcal P_N(eTe)\le k\log M-\mathcal P_N(T)\), including the zero projection.

### Stationarity and the logarithmic limit

Substitution in (4) cancels the factors \(\sigma(h)^{\pm1}\) and gives \(\sigma(sh)^{-1}g\sigma(rh)\) on each contributing block.
Intermediate multipliers cancel in products, and diagonal conjugation and the automorphism preserve the trace.
Countability permits coefficientwise sums for products and measurable limits for support projections.
For either crossing map \(B\), the strong limit of \(I-(I-B^*B/M^2)^j\) is the initial projection, whose trace equals the range trace.

Put \(t_{F,s}:=\operatorname{tr}_N((e_F)_{s,s})\), extended by zero.
Strong convergence in (3) gives \(\sum_F a_Ft_{F,s}=n\) at every site almost surely.
The block column estimate and scalar Cauchy–Schwarz therefore bound each fixed pair's absolute sum by
\[
 \|D\|\sum_F a_F\sqrt{t_{F,s}t_{F,r}}\le n\|D\|.
\]
Only finitely many \(r\) occur at a given \(s\) for \(D=T^l\).
For \(F'=Fs^{-1}\) and \(h=s^{-1}\) the inverse indexing is \(F=F'h^{-1}\), \(s=h^{-1}\).
Applying stationarity under this bijection first to absolute values cancels \(|F'|\) and leaves the integrable root sum.
It thus applies to the complex terms themselves.
The strong sum against \(D\) gives the root block of \(D\), proving (9) including \([m]=n\) at \(l=0\).

For \(l\ge2\) the new error term in (10) is \(e_F T^{l-1}(I-e_F)T e_F\), of rank at most \(r_F\).
The preceding error multiplied by \(X_F\) cannot increase in rank.
The norm bound \(2M^l\) then proves the trace estimate, with \([r]\le[m]\).
The local integral matrix \(T_F\) uses only rows in \(F\), so (1) charges \(i_F\).
If \(T\) is injective then so is its positive compression on the coordinate space, and \(D(N)\) makes \(\mathcal P_N(T_F)\ge0\) in (2).
Taking the better applicable estimate gives the stated minimum, allowing infinite loss when neither applies.

In C466, with integer endpoint \(L\ge M\) and \(l\ge L\), the upper bounds \(u_l\) decrease to \(\log L\) and each added coefficient \(u_{l+1}-H_{l+1}\) is nonpositive.
For \(x:=t/L>0\), summing the harmonic numbers gives \(x\sum_{j\ge0}H_j(1-x)^j=-\log x\), so the decreasing limit is \(\log t\).
At zero every polynomial vanishes.
For each fixed polynomial this zero constant term allows (10) alone to give trace convergence.
The trace bound by \(m_F\) times its supremum is integrable even for unbounded part sizes.
Along a subsequence realizing the finite lower limit of the costs, the local majorization gives the asserted lower bound for each limiting polynomial trace.
An infinite lower limit gives the vacuous bound.
Subtracting the decreasing polynomials from the first gives monotone convergence, with value zero at the atom at zero.
Squaring singular values doubles the omitted-zero logarithm, justifying the Gram specialization.

### The two directions in the example

In the finite regular representation the Gram eigenvalue product over the positive spectrum is the absolute value of the lowest nonzero coefficient of its characteristic polynomial.
Dividing its logarithm by \(2|N|\) gives the required nonnegative group logarithm.
The transposition projection is noncentral, so the two central supports intersect with positive trace.
Under C519's graph law all edges of a given direction use the same event.
On the invariant intersection the graph is a tree of degree four.
A finite part of size \(s\) has at most \(s-1\) internal edges, hence at least \(2s+2\) outgoing edges and at least \(s/2\) boundary sites.
The translation count in (9) applied to the boundary indicators gives conditional root crossing probability at least \(1/2\).
The unconditional probability is therefore at least half the probability of the intersection.

Right translation permutes the cyclic orbits and changes their origins by shifts, preserving the independent uniform choices.
At each site the two intervals through that site are distinct at length \(l\ge2\), and their diagonal projections there add to the identity.
On the \(p\) summand only the \(a\) shifts occur, and on the \(1-p\) summand only the \(b\) shifts occur.
Only the two endpoints can send an output outside each interval, so \(i_F=0\), \([b]=0\) and \([r]\le4/l\).
This comparison uses only the graph definition in C519.

### Source coverage

I checked the bounded triangular formula in the HS07 unit, Proposition 2.24, equation (2.60), author edition pp. 22–23, and the finite tracial multiplicativity argument in the FK52 unit.
The normalized block weights become the inherited traces on multiplying by the total trace.
The ordinary determinant on the injective summand may vanish before the integral bound is applied.
I used those source inspections without reopening the original papers and found no missing substantive source input.
I compared the metric, chain, compression and polynomial steps with the relevant portions of [R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains), [R415](Yin_R_A0415_v1.md#finding), [R458](Yin_R_A0458_v1.md#finding) and [R410](Yin_R_A0410_v1.md#finding).
This finding covers C520 and the stated interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0520_v1.md#decision-initial) | Open decision of 2026-12-13T23:59 UTC with its exact inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0520_v1.md#statement) | Both local inequalities, stationary weighted families on countable extensions, variable denominators, the lower limit and the Gram case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0520_v1.md#argument) | Whole proof of (1)–(10), including the singular pivot, both limits, weighted sums and both examples. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the omitted-zero logarithm for bounded invertible shears on the effective square corner. |
| [Finding](#finding) | [C474](../../claims/Yin_C_A0474_v1.md#a-chain-with-bounded-kernel-dimension) | Splitting (8) into the shift on the kernel and the injective triangular part on the support. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular determinants with inherited trace for the shears and the injective part of (8). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded multiplicativity in finite tracial corners underpinning the metric identity and triangular formula. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#cutting-the-projections) | Spectral subspace comparison for an injective positive compression in (2). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial majorants in (2) of C466, including zero and the fixed upper endpoint. |
| [Finding](#finding) | [C519](../../claims/Yin_C_A0519_v1.md#definition-of-the-random-graph) | Central support graph and stationary crossing condition for the final example only. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, zero omission and scope of the conditional bound. |
