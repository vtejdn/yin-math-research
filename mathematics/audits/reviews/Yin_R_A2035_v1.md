---
author: Yin
---

# Independent review of two right translations and a one-ended subgroup

## Finding

At 2026-12-27T10:45 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2068_v1.md#statement) and [argument](../../claims/Yin_C_A2068_v1.md#argument) of [C2068 v1](../../claims/Yin_C_A2068_v1.md#decision-initial) for Yin.
I was a separate agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs without development discussions or earlier verdicts on C2068.
I then checked the selected decisions and review coverage of the two direct Claim dependencies.

The proof is correct at the stated scope.
The sign follows if each entry of each separate block sum has finite-dimensional \(H\)-orbit span in the quotient.
The abstract example disproves the inference of that condition from (1)–(2) alone.
It gives no group-ring matrix violating the sign and leaves the general lower bounds in the Task open.

### The quotient and the sign

Multiplication on the right by group elements and on the left by group-ring matrices preserves the subspaces divided out.
For a lifted column of basis elements, comparison modulo the group ring gives \(M_{hk}=M_hM_k\), with inverse \(M_{h^{-1}}\) for \(M_h\).
Subtracting the lifts gives exactly the order of factors in (3).
At \(gxh\) the coefficient of \(F_xh\) equals that of \(F_x\) at \(gx\), which gives the minus sign in (4).

Only finitely many edges over all left cosets have a nonzero difference for a generator.
Removing these edges in any affected coset leaves finitely many components.
Two infinite components would give an infinite coinfinite set almost invariant under every right generator and hence under every right translation.
Its inverse would contradict one-endedness in the convention of [Sta71 U001](../literature/Sta71/Yin_U001.md#ends).
Thus subtracting the constant on the unique infinite component leaves finite support even after summing over cosets.
In particular
\[
 [Ch-M_hC]_{gxh}
 =M_x^{-1}\big(c'_g(x)-c'_g(xh)\big)
 =[F_h]_{gxh},
\]
since \(M_h M_{xh}^{-1}=M_x^{-1}\).
The corrected column satisfies \((B-C)h^j=M_h^j(B-C)\) for \(j\ge0\).
The characteristic polynomial therefore kills it on the right.
The subgroup is infinite, and any nonidentity \(h\) has infinite order.
On the cyclic subgroup the polynomial has only finitely many zeros on the circle, so its measurable reciprocal gives the affiliated inverse, also on the regular representation of \(G\) by coset decomposition.
Every lifted class is zero.

For the sparse observations both injectivity hypotheses hold, and the powered intertwiner \(D\) is injective because its kernel is the eventual kernel of the powers of \(X\).
The split range contains every separate coset part and its iterates under the corresponding \(N\).
On this range \(X^dD^\dagger=D^\dagger Z\) follows by multiplying \(DX^d=ZD\) by the support inverses.
The term of degree \(m\ge j\) in \(\exp(N)N^j/j!\) has coefficient \(1/(j!(m-j)!)=\binom mj/m!\).
Moving \(g_i\) across the part gives its own right direction, proving (2).
Right multiplication of the expansion by \(v^{-n}\) gives (1), including \(n=0\).

The orbit hypothesis now puts each \(e_{i,\lambda}\) in the group ring entrywise.
Only these sums need finite support.
The equation \(De_{i,\lambda}=\pi_{i,\lambda}D\) gives idempotence by cancellation and the stated rank by the affiliated left inverse and the range splitting.
Uniqueness on its finite support makes the solution algebraic by linear elimination.
Conjugation of the original integral row data transports the equation to the conjugate root after the numerical change of basis.
The trace equals the rank by cyclicity with the range projection.
For every sufficiently large prime the trace of each conjugate idempotent reduces to its own Frobenius power by cyclic rotation, since a repeated label with trivial prime power must be trivial here.
The splitting argument of C2057 gives rational traces, hence equal ranks on each orbit.
Their contribution to \(d\mathcal P_G(X)\) is a nonnegative rank times the logarithm of the absolute norm of a nonzero algebraic integer, with the unnormalized matrix trace of the Task.

### The abstract equations and the two restrictions

The bilinear central term satisfies the cocycle identity and is shift invariant.
Projection first to the shift, then to the sequence and finally to the center excludes torsion.
Conjugating \(s_0^{-1}\) by \(u^n\) gives \(\delta_n=s_n^{-1}s_0\) after multiplication by \(s_0\), with sequence \(e_0-e_n\) and central coordinate zero.
The bilinear term vanishes between the independent vectors for \(n=1,2,3\), whereas its values for the pairs \((1,4)\) and \((4,1)\) are \(-1\) and \(0\).
This gives the required copy of \(\mathbb Z^3\), its one-ended coordinate plane and noncommuting ratios.
With \(L\) fixed for the support of the probability, restricting the box to sequence bounds \(R-1\) and central bound \(R^2-2R-1\) retains proportion tending to one and keeps every selected right translate by \(\delta_n\) inside the original box.
This tests the required intersections since \((Fu^n\cap Fv^n)v^{-n}=F\delta_n\cap F\).
The denominator in the overlap is twice the box size, and the smaller of any two set sizes bounds every intersection.
Thus the supremum is \(1/2\).

In the right action, substitution by \(q^{-1}t\), multiplication by \(1+q^jt\), then substitution by \(qt\) gives multiplication by \(1+q^{j+1}t\).
The central coordinate acts trivially.
Since \(\beta q^{-1}=\alpha\) and \(v\) fixes \(1+t\), the four coefficients obey (2).
The ratio multiplier cancels \(1+q^nt\) in \(a(n)\), giving (1).
The sums \(-t,t\) have infinite-dimensional orbit spans since a polynomial relation among the powers of the nonconstant multiplier for \(x\) would make it algebraic over \(\mathbb C\).

Writing \(x\) also for that multiplier gives \((qx-1)t=1-x\).
Substitution gives the stated multipliers for \(y,z\) and hence both annihilators.
The quotient \(R/(P)\) is the localization indicated in the proof and embeds in \(\mathbb C(t)\) by transcendence of \(x\).
Multiplication by \(qx-1\) clears the denominators of the coefficient generators over this ring and is injective.
The map \(f\mapsto\pi(fP^{-1})\) respects the right \(H\)-action by commutation.
The nonzero Laurent polynomial \(P\) has zero set of Haar measure zero by successive one-variable integration.
If \(fP^{-1}\) is in the group ring, its components outside \(H\) vanish since multiplication by \(P\) is injective separately on each left coset.
The kernel on \(R\) is therefore exactly \((P)\).

For \(K\), even the image of the nonzero coefficient \(1\) must be killed by \(P,P'\).
Commutativity in the three-variable Laurent ring gives \(FP'=F'P\) for the two finite products of a lift.
Modulo \(P\) the ring remains a domain after adjoining \(z^{\pm1}\), and \(P'\) has nonzero constant coefficient \(-x\) in \(z\).
Each left coset component of \(F\) is therefore divisible by \(P\), so the lift belongs to the group ring.
This rules out an injection for \(K\).

### Source scope

The [C2057 review](Yin_R_A2024_v1.md#finding) and [C2063 review](Yin_R_A2030_v1.md#finding) cover the unchanged inputs used here.
I checked the relevant arguments and their applications, retaining the reviewed upstream results at those interfaces.
The overlap definition and rank recovery in C2063 apply at arbitrary size and support bound.
Once the sums have finite support, rank recovery is independent of its four-label size restrictions and small-overlap hypothesis.
The only use of Sta71 is the definition of ends in the Yale 1971 edition, 4.A.3–4, p. 37, checked through U001.
I found no missing substantive source input and did not re-audit the book or the proofs upstream of the two direct Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2068 v1 candidate](../../claims/Yin_C_A2068_v1.md#decision-initial) | Fixed input selection for this review. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2068_v1.md#statement) | Invariant spaces, conditional sign, abstract nonimplication and both embedding assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2068_v1.md#argument) | Whole argument including (1)–(4), rank descent, central extension, maximal overlap, rational action and both annihilators. |
| [Finding](#finding) | [C2057 v1](../../claims/Yin_C_A2057_v1.md#decision-reviewed-centralizer-weights) | Powered integral blocks, algebraic bases, centralizer cosets, split ranges, trace rationality and Laurent inverses. |
| [Finding](#finding) | [C2063 v1](../../claims/Yin_C_A2063_v1.md#decision-reviewed-four-observed-labels) | Equations (2), (4) and (6), the right directions and recovery of conjugate ranks from the finite block sums. |
| [Finding](#finding) | [Sta71 U001](../literature/Sta71/Yin_U001.md#ends) | Convention for almost invariant sets under left translation, applied by inversion. |
