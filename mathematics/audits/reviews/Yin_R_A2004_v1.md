---
author: Yin
---

# Independent review of the finite sparse polynomial criterion

## Finding

At 2026-12-27T06:33 UTC I independently checked the full statement and argument of [C2037 v1](../../claims/Yin_C_A2037_v1.md#decision-initial) for Yin.
I was the separate Codex reviewer and took no part in developing the proof.
I formed my findings from the fixed mathematics, the relevant contracts and the cited mathematical passages, without development discussions, drafts, defenses or prior verdicts.
I then checked the selected decisions and review coverage of the four direct dependencies at the scopes recorded below.

**Mathematical finding.**
The argument proves (2)–(5) and the asserted support bound under (1), with the stated \(M\), stability exponent and dependence of the uniform estimates.
The criterion is sufficient on the indicated class in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and on the specified compatible systems in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
It gives neither a bound on the test degree for arbitrary templates nor the unrestricted deletion implication.
This review makes no Task completion or general integrality assertion.

### Finite extraction and descent

The action in C2034 (6) is multiplicative because the preimage for a product \(xy\) is obtained by applying \(x^{-1}\) and then \(y^{-1}\).
It commutes with right multiplication on the entire family.
Thus \(Bf_j(X)\) can be expanded using the labels of \(f_j(X)\) on the left, while it still intertwines \(X\).
The translation \(f_j(t+\lambda)\) preserves the formal coefficient rank, with no requirement on the rank of the evaluations.
The hypothesis forces \(d\ge M-1\ge1\).

At depth \(l\) each old row produces at most \(b\) rows and each new row combines at most \(b\) translates.
There are at most \(b\) descents, so \(F_0\) bounds both the row count and the support of each row.
The union of the supports of \(B_r,B_r X\) has size at most \((s+1)F_0^2\).
Consequently (7) compares at most \(b(s+1)^2 F_0^2\) expressions in pairs.
Together with the preimage choices this gives precisely the upper bound \(C_0\) in (6).
Every successful restriction on a commutation test fixes a new ordered pair permanently, including possible diagonal pairs.
After at most \(b^2\) such restrictions the remaining size is at least \((b+1)\max\{M_{a-1},bk^2+1\}\).

For a fixed \(j\), expand both sides of the intertwining identity for \(Bf_j(X)\), using zero outside \(F\).
Equality of any two contributing labels persists through the entire sublist.
Dividing the equality at an arbitrary index on the right by the matching labels at \(j_0\) cancels the last factors and gives precisely \(xc_i x^{-1}=yc_l y^{-1}\).
This separates cancellations at each old output row, even outside \(F\).
It proves the lifted identity of C2034 (9)–(10) for the new evaluations without relating coefficients at different indices.

If \(j,h\) are in one fiber for an offending \(l\), then \(g_{l,j}g_{l,h}^{-1}\) commutes with every coordinate of \(c_i\).
The coordinates generate \(A_i(J')\) since any difference is a quotient of two coordinates.
A fiber of size at least \(|J'|/(b+1)\) would therefore permit a further restriction, also when \(l=i\).
Thus each fiber is smaller than this threshold.
Deleting the fibers over the at most \(b\) tuples \(c_h\) leaves more than \(|J'|/(b+1)\) indices and eliminates \(l\) for the child row of every fixed lifted family.
The family index need not survive the deletion.
Projection to the old coordinate forces surviving available positions into \(I_p\), since every lifted support lies over \(F\).
Thus the child parameter decreases and its difference groups lie inside \(L\).
Coincident tuples generate the same group, so the split into retained and dropped rows is well defined even with padding.
This verifies the finite version of the nesting used in C2035 (11).
Each retained group centralizes all the generators of \(L\), hence \(H\le Z(L)\).

### Recurrence and affiliated inverses

On right cosets of a finitely generated abelian subgroup the denominators are nonzero Laurent polynomials under Fourier transformation.
Their zero sets have Haar probability zero, also by the estimate below.
Torsion-freeness makes these subgroups free abelian, so the scalar fraction fields embed in \(U\) and their elements belong to \(D\).
For \(K\le L\) finitely generated abelian, \(\langle H,K\rangle\) is again finitely generated abelian.
This gives the required left multiplication by fractions over \(H\), while right group-ring multiplication acts on the last factor in \(\mathcal V_L\).
No multiplication of arbitrary pairs of elements of \(\mathcal V_L\) is needed.

The retained rows have at most \(bk^2\) scalar coordinates with fixed matrix factors on their right.
A dependence over \(\operatorname{Frac}\mathbb CH\) survives clearing denominators and kills all those coordinates.
It cannot kill the formal combination of the translated polynomials, by a nonzero complex minor.
With no retained term a single coefficient one suffices.
This proves both identities in (8) with the coefficients always to the left of \(B_p\).

After isolating \(W=B_pY^r\), a term still containing \(W\) after \(m+r\) substitutions has at least \(m+r\) additional right powers.
A term containing \(Z\) uses the child conclusion at \(m+r\).
Its error, even with extra right powers, is killed by \(Y^{ad}\) on the right.
The preceding left factors preserve the allowed fraction space by centrality.
Consequently
\[
  (B_p-C_mY^m)Y^{r+ad}=0,\qquad r+ad\le(a+1)d .
\]
When \(r=u\) the equation already gives \(W=Z\), and at \(a=0\) there is no dropped term.
This checks the induction and the root exponent \(N\).

Let \(p_j\) be the final support of \(Y^j\).
The identity \(Y^j(Y^j)^\dagger=p_j\) gives \(F_j=p_j U^k\) on affiliated columns.
Equation (2) makes \(Yp_N\) injective on \(F_N\), so its initial and final projections are \(p_N,p_{N+1}\).
Their traces agree and \(p_{N+1}\le p_N\), giving equality by faithfulness.
Thus \(Y^N\) maps \(F_N\) bijectively to itself, giving the direct complement \(\ker Y^N\).
On \(F_N\), (2) gives \(C_NY^N=I\) and \(C_{N+1}Y^N(Yz)=z\) for \(z\in F_N\).
Both maps vanish on the complement, establishing the claimed idempotent and Drazin inverse.
Normality identifies these summands with the orthogonal spectral summands.
Injectivity of \(X\) gives full final support by finiteness, so (2) gives \(C_1=X^{-1}\) at zero shift.
For \(X=A^*A\), polar decomposition gives \(\ker X=\ker A\), \(\pi_{\ker A}=I-C_NX^N\) and \(A^\dagger=X^\dagger A^*\), with no full-rank assumption.

### Support after division

At zero shift each use of the leading term of (8) reduces the index of a continuing \(v_n\) by at least one.
A terminal child term may cost one more factor, so \(h_u^{n+1}\) suffices to clear all branches, including \(u=0\) when the only terms are terminal.
Extra factors are on the left in \(\mathbb CH\).
After adjoining \(H\) to each child subgroup the factors only enlarge its box by \(O(1+n)\).
Initial labels require finitely many additional cosets.

Suppose two output labels in a common right \(H\)-coset are covered by \(K_i s_i\) and \(K_j s_j\).
Both fixed cosets contain the entire common \(H\)-coset.
For each intersecting pair fix \(t\) in their intersection.
Right translation by \(t^{-1}\) puts both labels in \(K_i\cap K_j\), changing each original coordinate bound by a fixed additive constant.
A rational left inverse for each inclusion of free abelian lattices bounds their coordinates in the intersection linearly.
The same reasoning for \(H\) inside the intersection bounds the quotient in \(H\), uniformly over the finitely many pairs.
Choosing an output label as origin now bounds every entry on this \(H\)-coset in Laurent coordinates.
The minimum and maximum degrees add separately under nonzero scalar multiplication in each variable over the remaining Laurent domain.
Subtracting the extrema of \(h_u^{n+1}\) thus preserves linear bounds for the original polynomial entries.
A zero output coset has zero input by injectivity.
The chosen origins belong to the initial boxes and each corresponding \(K_i\) contains \(H\), so this recovers (10), including trivial subgroups, and polynomial growth follows.

### Uniform bounds and the logarithm

For integral data the vanishing conditions off each original support have integer entries bounded by the coefficient sums of \(I,X,\ldots,X^d\).
Their nullspaces have bounded rational bases by minors.
Expanding a nonzero \(M\)-row minor of the witness coefficient array multilinearly selects one basis vector from each space with the same minor still nonzero.
Clearing denominators preserves this property without introducing labels.
The signed maximal minors in (8) yield integral relations of bounded coefficient sum by the determinant expansion, with a unit in rank zero.
Each child request increases the power by at most \(d\), and the root needs at most \(N+1\).
Thus the number of arithmetic operations along all branches is bounded in the stated data.
The denominator factors on a branch commute by nesting and centrality, so their product is a nonzero abelian denominator.
Coefficient sums are submultiplicative, which gives the bounds in (11) independently of the coordinates of subgroup generators.
For \(A^*A\) the input sum is at most \(L_0^2\), and at most \(L_0\) nonzero rows of integral \(A\) contribute to \(X^\dagger A^*\).
For fixed complex data the resulting list need only be finite.

For the torus estimate the exceptional shifts have probability \(2\arcsin(v/4)/\pi\le v/2\).
Since overlap is at most \(v\) and its mean is \(v^2\), an allowed shift gives overlap at least \(v^2/2\).
The difference polynomial removes one occupied character and retains a coefficient of modulus at least \(v/2\).
Writing \(q=\alpha_{l-1}\), induction gives \(v^{2+q}\le 2C_{l-1}4^q t^q\), with \(q/(2+q)=1/(2^l-1)\).
The one-term bound starts the induction.
Integral nonzero denominators have a coefficient of modulus at least one and their coefficient sums bound the term counts.
Complex denominators can each be rescaled.

For a cutoff \(0<\delta\le1\) the discarded part of \(a^{-1}b_0\) has final support dominated by the low spectral projection of \(|a|\).
Summing ranks bounds the total difference by \(C''\delta^\alpha\), and the retained matrix has norm at most \(C'/\delta\), taking \(C'\ge1\).
On any bounded singular interval strictly above this threshold the difference is injective, giving the trace bound by polar decomposition and then normality of the trace.
For \(0<t\le1\) take \(\delta=2C't\) when this is at most one.
The threshold \(1/(2t)\) includes reciprocal singular values equal to \(1/t\) in the strict upper tail.
The remaining range follows from the width bound \(k\) on the positive trace.
The polar partial isometry transfers these reciprocal values with the same summed trace even for rectangular matrices.
Integrating the positive small singular mass against \(dt/t\) gives at most \(C/\alpha\) for the negative logarithmic part, excluding zero as required.

### The commutator application and source coverage

In the orientation of C137 the unrestricted equation gives the tensor boundary \(u\otimes1-1\otimes u\) after outside division and a sign change.
For nonscalar \(u\), using \(1,u\) first in the right endpoint basis gives \(Jw_0=0\) and \(lJ=(-u,1,0,\ldots,0)\) in C2031 (6).
Deleting the first column gives the system with \(L=J'\), \(\beta=-J_1\), \(\gamma=e_1^*\), and zero padding preserves both equations and values.
Scalars are immediate, also for the trivial group.
For any compatible system in the statement,
\[
 \gamma L^\dagger\beta=yLL^\dagger Lx=yLx=u .
\]
Left translation conjugates the abelian subgroup of a fraction, so both outside group-ring multipliers preserve \(\mathcal V_G\).
The same conjugation after taking the adjoint of a right translate verifies adjoint stability.
The extra test is on \(L^*L\) of this system.
Single-vector vanishing alone is never used to conclude membership in \(D\).

**Source coverage.**
The four selected decisions match the cited arguments at these uses.
I checked the corresponding review bindings in [R2001](Yin_R_A2001_v1.md#review-bindings), [R2002](Yin_R_A2002_v1.md#review-bindings), [R1998](Yin_R_A1998_v1.md#review-bindings) and [R167](Yin_R_A0167_v1.md#review-bindings) after my mathematical assessment.
The finite extraction, modified recursion and analytic estimates are checked here directly.
I found no missing substantive source input at this scope.
This review does not reassess unrelated conclusions of the four dependencies or claim a literature priority check.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2037 v1 initial decision](../../claims/Yin_C_A2037_v1.md#decision-initial) | Fixed input selection for the statement, argument and four dependencies below. |
| [Finding](#finding) | [C2037 v1 statement](../../claims/Yin_C_A2037_v1.md#statement) | All hypotheses and conclusions (1)–(5), affiliated images, coset boxes, summed trace, uniformity and scope of the commutator application. |
| [Finding](#finding) | [C2037 v1 argument](../../claims/Yin_C_A2037_v1.md#argument) | Whole argument (6)–(11), finite descent including self-pairs, both ends of the recurrence, inverses, division on cosets, coefficient bounds and spectral estimates. |
| [Finding](#finding) | [C2034 v1](../../claims/Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Action (6) and separation of matching labels in (9)–(10), checked for finite polynomial lists. |
| [Finding](#finding) | [C2035 v1](../../claims/Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Centrality and nesting underlying (11), with the finite availability and child support conditions checked here. |
| [Finding](#finding) | [C2031 v1](../../claims/Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Passage from the tensor boundary through (6) to the compatible square system (3), including padding. |
| [Finding](#finding) | [C137 v1](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Interpretation of the unrestricted equation, tensor orientation, inverse between supports and distinction from the whole-space rationality test. |
