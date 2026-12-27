---
author: Yin
---

# Independent review of the finite ball test for abelian coset supports

## Finding

At 2026-12-27T07:16 UTC I independently reviewed for Yin the entire statement and argument of [C2045 v1](../../claims/Yin_C_A2045_v1.md#decision-initial), fixed at 2026-12-27T07:13 UTC.
I worked in a separate Codex context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant Task contracts and the cited mathematical passages before checking the four selected dependency decisions and their review coverage.
I received no prior verdict on C2045, development discussion or defense.

**The argument proves the statement**, including the radius in (5), the precision in (2) and the uniformity asserted for integral data.
The test characterizes solvability with the specified type of support.
The results for [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) retain the additional hypotheses below and do not complete these Tasks.

### Interpreting fractions

The finitely many labels of a numerator and denominator generate a free abelian subgroup.
A nonzero Laurent polynomial has Haar-null zero set by induction using the one-variable root bound, so its affiliated inverse exists on the regular representation, which restricts to copies indexed by right cosets.
Inverses agree under subgroup inclusions by uniqueness.
This also embeds the fraction field of an arbitrary abelian subgroup by taking the union over finite sets of labels.

For a fixed entry of \(YL-B\), right multiplication by each label of \(L\) changes just the representative of each summand.
C2041, part 1, applied by adjunction, reduces the vanishing relation to linear identities within individual fraction fields, changes of representatives and identifications on actual intersections.
The finitely many identities for all entries can use a single intersection-closed family in C2042.
For \(a\in H\) the value at \(hx=(ha^{-1})ax\) is unchanged because
\[
  \ell_H\big((fa^{-1})(ha^{-1})^{-1}\big)=\ell_H(fh^{-1}).
\]
The prescription on smaller fields extends each translated function by zero, and that on the trivial group recovers individual monomials.
Thus the same functions work in every equation.
Only linearity and finite translations are used.
At a tested label \(g\), a factor \(s'\) of length at most one reads the unknown at \(g(s')^{-1}\), which verifies truncation with the extra unit of radius.

### Local elimination and lifting

Put \(\Gamma=\langle S\rangle\).
Through any point \(z\) in \(H_i x_i\cap\Gamma\) this intersection equals \((H_i\cap\Gamma)z\).
Replacing \(x_i\) by \(z\) contributes the factor \(zx_i^{-1}\in H_i\) on returning to that summand.
Closing the restricted groups under intersections uses at most \(2^m-1\) nonempty index sets plus the trivial group.
Treating equal maximal groups together ensures that any intersection with another group is proper in the selected nontrivial group.
Later intersections cannot recreate it.

At stage \(j\) write \(D'=D_j\).
Per equation there are at most \((D')^2\) selected cosets and \((D')^2+D'\) opposite sets including singletons.
Hence at most \(2(D')^5\) intersections occur in all, and the number of split coordinates is at most \((D')^3\).
The \(E\) disjoint intervals therefore leave one free of minimum lengths, also in the initial step with only \(m\) cosets.
A minimum at \(r\) is kept, and a minimum at \(Pr\) would violate the gap.
Since \(Pr\le \rho P^E\le \rho F_h\), every occupied coefficient of the selected sum on \(B_{Pr}\) can be assigned once to a kept intersection.
For \(z\in Hx\cap H_l y\) right translation by \(z^{-1}\) gives \(H\cap H_l\).
Thus the replacement variable is on the required subgroup, including the singleton case.

The equations after replacement hold on \(B_{Pr}\).
In a split equation a label \(g\) after removal of \(x\) reads the old equation at \(gx\), so \(uM=v\) holds on \(B_{Pr-\rho}\).
The selected rows of \(M\) span the row space over the field and restriction to \(J'\) is injective there, giving
\[
  M_{*,J'}\operatorname{adj}(M_{I,J'})M_{I,*}=\Delta M.
\]
Both sides already lie in the group ring of \(H\).
Each multiplier of \(v\) in (7) uses at most \(e\le D_*\) factors of length at most \(2\rho\).
The polynomial identity applies to functions by finite convolution, losing at most \(2D_*\rho\) more in radius.
Rank zero requires only \(v=0\).
The new coefficients have length at most \(r+\rho+2D_*\rho\le(2D_*+2)r\).
Writing \(F=F_{h-1}\), the available margin follows from
\[
 (2D_*+2)Fr+(2D_*+1)\rho
 \le (2D_*+2)(F+1)r \le Pr .
\]
Each new variable enters a single coordinate of \(v\).
Expanding the adjugate product and determinant gives at most \((D'+1)D'!(D')^{D'}\) terms per such coefficient.
Together with the counts above and the surviving equations and variables these bounds fit \(D_{j+1}\).

At initialization \(h=2^m+1\) the gap gives \(F_{2^m}(r+1)+1\le Pr\).
The split functions need only preserve the original coefficients through \(Pr\), since the equations used reach \(Pr-1\).
Placing the representatives on the left of the original coefficients costs at most \(r+1\) in length and leaves the counts bounded by \(D_0\).
The induction thus starts with \(j=0\) and at most \(2^m\) available groups.
With no variables the tested radius contains the entire right side.
With only the trivial group it contains the whole scalar system.

On lifting, each new summand in \(v\) belongs to the field of \(H\) since \(zx^{-1}\in H\).
The reduced identity therefore holds in that field by injectivity into \(U\).
Division by the nonzero minor recovers \(uM=v\), with zero free entries, and all entries may be zero at rank zero.
Restoring each representative and summing recovers the original global equations, with no condition needed on the discarded intersections.
There is one lifted fraction per original coset per entry.
For unspecified cosets the differences in each assigned part belong to its abelian subgroup.
Conversely the differences from one fixed point generate an abelian subgroup under the stated test and its right coset covers the part.
Empty support and padding cause no restriction.

### Precision and size

Words padded by the identity bound the number of rows by \(J\).
For a matrix of rank \(e\) an inconsistent right side extends any column basis to \(e+1\) independent columns.
On a nonsingular restriction of those columns, subtracting the proposed matrix product from the last column preserves its determinant because the product lies in the column span.
The absolute determinant is bounded by \((e+1)!K^e\epsilon\le 1/2\), impossible for a nonzero integer, including when \(e=0\).
This gives exact consistency on the same permitted sites.

The terminal scalar system splits into at most \(D_j^2(D_j+1)\) scalar equations by counting all terms.
A minor solution there and all subsequent lifts use a bounded number of arithmetic operations depending only on the five size parameters.
Products multiply upper bounds on term counts and absolute coefficient sums, while sums add these bounds after clearing denominators within each field.
For integral inputs this gives integral numerator and denominator with polynomial coefficient sums, independently of the values of the initial function.

### Applications and sources

For a compatible system \(Y\beta=YLx=\gamma x\) for any recovered row.
For the column test use \(u^*\) and \(L^*\), since \((fx)^*=(x^{-1}f^*x)x^{-1}\) translates a fraction on the conjugate subgroup.
The diagonal realization with entries \(b_i\) has row \(a_i b_i^{-1}\) and column \(b_i^{-1}g_i\), giving the converse including zero.
The connection with the unrestricted commutator equation uses C2031 (3) at the finitely generated Task scope, with scalars immediate.
The local test is an extra condition on a realization.

For (4) the input has \(a=c=l,\ d=k\) and at most \(s^2+s\) labels.
C2041 lifts the relation, so \(P=I-CA\) satisfies \(PA^*=0\) and \(PP^*=P\), hence \(P=P^*=P^2\).
After evaluation \(AP=0\) and \(P\) fixes the kernel.
Integer rank uses the additional descent hypotheses of C2041, including the prescribed finite denominator representation and conditions (3) and (4) there for its general finite-list criterion.
The ball test by itself supplies no proof of those extra conditions.

If a projection \(p\) kills the first Gram pivot of an invertible \(W\) over \(U\), then \(\sum_i(W_{i1}p)^*(W_{i1}p)=0\), so the first column times \(p\) vanishes and \(p=0\).
For \(W\) over \(D\) the pivot inverse lies in \(D\), and triangular elimination leaves a smaller matrix over \(D\) that is invertible in \(U\).
Induction gives \((W^*W)^{-1}W^*\) over \(D\).
Here \(A^*A+P\) acts by the identity on the kernel and injectively on its orthogonal complement, giving the asserted relative inverse in \(D\).

For the range projection \(Q=AA^\dagger\) we have \(CQ=CAA^\dagger=(I-P)A^\dagger=A^\dagger\), since the range of \(A^\dagger\) lies in the initial support of \(A\).
Multiplying the truncated and discarded parts by \(Q\) preserves the upper bounds on norm and rank.
The denominator estimate of C2037 uses the number \(b\) of monomials and a coefficient of modulus at least one, with exponent \(1/(2^b-1)\).
This is uniform for the recovered integral denominators and applies after individual rescaling for complex data.
The discarded range of each term lies in the low spectral space of its denominator, while the retained norm is at most the numerator coefficient sum divided by \(v\).
Thus \(H\) can be polynomial in \(2+\|A\|_{\ell^1}\) by the bound on \(AA^*\) and the fixed number of terms.
For \(v=2Ht\le1\) the retained norm is at most \(1/(2t)\).
On each bounded singular interval \([1/t,N]\) of \(A^\dagger\) the discarded part is therefore injective, giving the trace bound by polar decomposition and then normality as \(N\) increases.
Reciprocation gives exactly \((0,t]\) for \(A\) in summed trace, even for rectangular or zero matrices.
Integrating the two bounds against \(dt/t\) gives \(C_0/\alpha+k\log(2H)\) for the negative logarithmic part, excluding the kernel.

I checked the selected decisions against the relevant independent findings and bindings in [R2008](Yin_R_A2008_v1.md#finding), [R2009](Yin_R_A2009_v1.md#finding), [R1998](Yin_R_A1998_v1.md#finding) and [R2004](Yin_R_A2004_v1.md#finding).
These support the four uses below.
I found no missing substantive source at this scope.
I relied on the existing checks of the underlying sources, including the descent theorems in R2008, without repeating the original literature audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2045 v1 initial decision](../../claims/Yin_C_A2045_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T07:13 UTC and its four direct inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2045_v1.md#statement) | All three equivalent tests, unnamed cosets, precision and height, both one-sided tests, formal lift, conditional rank and spectral estimates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2045_v1.md#argument) | Whole proof including (5)–(7), all radius losses, induction, reconstruction, integral bounds and the applications to (3) and (4). |
| [Finding](#finding) | [C2041 v1](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Actual intersections for additive relations, formal projection lift and the additional hypotheses for integer rank. |
| [Finding](#finding) | [C2042 v1](../../claims/Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Compatible translated functions, coset splitting, polynomial minor identity and counts specialized to finite group-ring coefficients. |
| [Finding](#finding) | [C2031 v1](../../claims/Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Existence of a compatible square system for the unrestricted commutator equation and the reverse implication at the Task scope. |
| [Finding](#finding) | [C2037 v1](../../claims/Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Monomial-count estimate for abelian denominators, cutoff rank and reciprocal singular spaces under summed trace. |
