---
author: Yin
---

# Uniform orbit counts for arbitrary abelian labels

## Finding

At 2026-12-24T23:38 UTC I independently checked the full statement and argument of [C1800 v1 through its initial decision](../../claims/Yin_C_A1800_v1.md#decision-initial), including both examples.
I found the proof complete with an absolute constant.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed proposal and checked the cited comparison at its stated scope, without proposer discussions, defenses or prior findings.

**Powers on one progression.**
The powers are distinct, so a finite progression gives finitely many hits with different indices.
The cyclic differences annihilate both the constant and the index in the affine expression for each hit.
Thus (2) has three nonzero integer coefficients of modulus at most \(2R\), and a shortest triple bounds the degree of the minimal polynomial by \(\Delta\).
Inverting the base and reversing the negated times preserves all triple spans and exchanges the two end coefficients up to sign.

For a prime \(l\) dividing the leading coefficient, primitivity gives a weight at least one while the leading weight is at most \(l^{-1/2}\).
At the sum of the two marks, another pair with the same sum would exceed one mark in its corresponding factor and have strictly smaller product weight.
The unique maximum survives addition by the ultrametric inequality, so the top index of any nonzero multiple remains unmarked.
Since \(|D|_l\ge 1/(2R)\), the triple \(t_1,t_2,t_q\) gives \(l^{(t_q-t_2)/(2\Delta)}\le 2R\).

For a unit, the zero coefficient sum makes the two normalized weights positive and their sum one.
One can choose a term of weight at least \(1/2\) with the same nonzero exponent \(k\) for every conjugate.
If all logarithmic moduli were smaller than \(1/(10\Delta)\) in absolute value, the squared deviations would give \(|\mu^k-1|^2\le 2(e^{1/5}-1)<1\) for each conjugate.
The product of the differences is an integer even for \(k<0\), since the reciprocal polynomial is monic up to sign.
It cannot vanish because a root of unity among the conjugates would force the original base to be a root of unity.
After orientation, division of (2) by the middle power gives \(|\mu|^{t_q-t_2}\le 4R\).
In both cases \(t_q-t_2\le 10\Delta\log(4R)\).
The \(q-3\) spans starting at indices \(2,\ldots,q-2\) use each successive gap at most twice, giving \(q\le 3+20\log(4R)\), also valid for \(q<4\).

**Passage to the group.**
Torsion freeness makes the map to the rational vector space injective.
For \(v\ne0\) a least-degree annihilator, when present, has positive degree and nonzero constant term.
Division with remainder after clearing negative powers therefore makes evaluation at a nonzero root well defined on the span of all iterates.
Independence permits evaluation at one directly.
Any hit has nonzero image, so one can fix a single label with nonzero image before varying the other coefficients.
Each of the \((2\lfloor R\rfloor+1)^{r-1}\) choices of those coefficients leaves a progression injective in the remaining coefficient.
The unit circle allows at most two such values even for repeated projected iterates.
Otherwise the power bound applies, and counting representations can only enlarge the count of distinct group elements.
The estimates absorb the singleton orbit at zero and the endpoint \(R=1\) since \(\log(2R)\ge\log 2\).

**Sharpness and sources.**
Doubling is invertible on \(\mathbb Z[1/2]\), and exactly the nonnegative exponents through \(\lfloor\log_2 R\rfloor\) give integers in the box.
The shear has iterates \(a+jb\), and the \(r-1\) base-\(R\) digits provide \(R^{r-1}\) distinct hits with the allowed radius-dependent labels.
This forces the stated exponent without deciding whether a logarithm is necessary for \(r\ge2\).
The introductory comparison agrees with [C1791 v1, (1)](../../claims/Yin_C_A1791_v1.md#statement), whose constant can depend on the action and based subgroup.
That estimate supplies no step of this proof.
I found no missing substantive source input or attribution in the argument.
This review covers neither the proof of the comparison nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1800_v1.md#statement) | Uniform bound for all radii, automorphisms, labels and orbits in torsion-free abelian groups, with both sharpness assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1800_v1.md#argument) | Whole proof including both minimal polynomial cases, the span count, projection, multiplicities and examples. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_A1791_v1.md#statement) | Scope and constant dependence in (1) only. |
