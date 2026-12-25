---
author: Yin
---

# Uniform counts of exponent lists at algebraic units

## Finding

At 2026-12-25T01:52 UTC I independently checked the full statement and argument of [C1827 v1 through its initial decision](../../claims/Yin_C_A1827_v1.md#decision-initial), including the two-term case and the sharpness example.
I worked in a separate agent context with no role in proof development.
I read the fixed submission, then the invoked first-moment argument and the two source comparisons, without access to proposer discussions, defenses or prior findings on the submission.
The proof establishes the bound uniformly in the unit and the sharp logarithmic exponent for every \(s\ge3\).
I found no gap or outstanding source issue in this scope.

### Height and sparse relations

The unit norm gives the mean absolute logarithmic modulus \(2h\).
Equal extension counts for embeddings of the field of a power give the stated averaging rule, including for negative powers.
Finiteness at bounded degree and height follows by bounding each modulus by \(e^{dh}\) and then bounding the elementary symmetric functions.
Applying finiteness to powers at height zero proves positivity off torsion, so the degrees must tend to infinity as the heights tend to zero.

For two exterior points reflection divides their distance by the product of their moduli.
For opposite sides the reflected factor gives equality, including on the circle.
The ordered-pair discriminant estimate therefore costs \(2d(d-1)h\) in radial terms.
In [C1826's series calculation](../../claims/Yin_C_A1826_v1.md#a-first-moment-of-conjugates), absolute convergence for fixed \(0<a<1\) only needs \(|w_i|\le1\).
Retaining the first square and subtracting the diagonal gives the upper bound \(-a|\sum_i w_i|^2-d\log(1-a)\) for the smoothed off-diagonal sum.
The smoothing cost is \(-d(d-1)\log(a)/2\).
These signs give the asserted inequality, and the mean radial error is at most \(2h\), proving (2) in the stated order of limits.

All nonzero exponent differences give nontorsion units of height at most \(Dh\), even if the power fields have smaller degrees.
Thus the off-diagonal terms in the normalized second moment vanish uniformly for fixed sparsity.
Rationality before normalization ensures vanishing at every conjugate.
At \(\omega=z/|z|\) the normalized polynomial has modulus at most both \(\sqrt b\) and \(\sqrt b(e^{D|\log|z||}-1)\).
The second bound tends to zero in probability and the first controls the second moment, contradicting its limit one.
This proves (3) independently of coefficient size.

### Counting and sharpness

At each cut the upper subsum gives a nonzero algebraic integer after division by the initial power.
The lower subsum supplies the exterior estimate, so the absolute norm bound gives (4).
Consequently \(k_s\le 2s(s-1)\log(sR)/\delta\), sufficient with \(k_1=0\) even at \(R=1\).
For fixed quotients the appended minors have at most \(s!\) terms and degree times height at most \(s(M-1)h\le\delta/2\), including \(M=1\).
Their vanishing lifts to polynomial identities, while the pivot minor remains nonzero at specialization.

Each nonzero entry of \(E\) is a signed minor with at most \(a!\) terms.
Its nonpivot block ensures that the specialized columns span the kernel containing \(y\).
In any column each exponent receives contributions from just one graph component, so componentwise cancellation specializes to a vanishing subsum against \(y\).
Nondegeneracy forces connectivity.
The common exponent set of \(E\) has size at most \(s(s-a)a!\), and paths from index one express each offset as a sum of at most \(s-1\) differences from this fixed set.
This bounds the number of lists independently of the coefficients witnessing them.

If \(\lambda^m\) were rational for a nonzero integer \(m\), it would be a rational algebraic unit, hence a sign.
This excludes two terms and gives pair independence in the quadratic example.
Multiplication sends \((x,y)\) to \((-y,x+3y)\), giving the coordinate bound \(4^n\).
The signed minor vectors are independent by their distinct extra columns and the nonzero first minor.
A triple crossing a proper cut witnesses a nontrivial restriction on the basis multipliers, since neither side of the triple can vanish.
The excluded grid fraction is at most \((2^s-2)2^{-s}<1\), including singleton restrictions.
The coefficient bound follows by summing \(s-2\) multiples of minors bounded by \(2\cdot16^n\).
Taking \(n=\lfloor c\log R\rfloor\) with \(0<c<1/\log16\) gives the claimed order from all \(\binom n{s-1}\) lists for large \(R\).

### Source scope

I checked Bilu's Theorem 1.1 on p. 465 and Lenstra's height conventions and Proposition 2.3 on pp. 269–271 in the editions linked below.
In one dimension nontorsion points avoid every proper algebraic subgroup, the unit height agrees with Bilu's, and the bounded continuous test \(z/|z|\) gives (2).
Lenstra's proof gives \(H(\lambda)^{u-t}\le kH(f)\) before applying a degree bound.
Here \(\log H(\lambda)=h(\lambda)\), \(k=s-1\) and \(H(f)\le R\) for integral coefficients, consistent with (4).
Both comparisons are accurate.
The local argument supplies both estimates, and this inspection covers neither the full external proofs nor completion of the surrounding Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1827 statement](../../claims/Yin_C_A1827_v1.md#statement) | All units off torsion, ordered lists, coefficient and subsum conditions, uniform count, two terms and sharpness. |
| [Finding](#finding) | [C1827 argument](../../claims/Yin_C_A1827_v1.md#argument) | Entire proof from variable radii and sparse vanishing through cuts, recovery of offsets and the quadratic example. |
| [Finding](#finding) | [C1826 decision](../../claims/Yin_C_A1826_v1.md#decision-reviewed-orbit-degrees) | First-moment series, diagonal estimate, finiteness and embedding multiplicities only. |
| [Finding](#finding) | [Bil97](../literature/Bil97/readme.md#yin) | Theorem 1.1 and the one-dimensional comparison. |
| [Finding](#finding) | [Len99](../literature/Len99/readme.md#yin) | Height normalization and the gap estimate in the proof of Proposition 2.3. |
