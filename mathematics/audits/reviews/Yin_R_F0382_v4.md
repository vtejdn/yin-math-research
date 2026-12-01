---
author: Yin
---

# Independent proof review of complex alternating channels and the deficient-rank alternative

<a id="complex-alternating-whole-proof"></a>
## Finding at the prescribed determinant center

Review performed on 2026-12-01T19:21 UTC for Yin.
A separately assigned reviewer outside v4 development inspected the fixed [statement](../../claims/Yin_C_F0376_v4.md#statement), complete [argument](../../claims/Yin_C_F0376_v4.md#argument) and the canonical real-input result used as its probability input.
The reviewer had inspected the earlier fixed exact-rank and ordinary sign-matrix arguments for the canonical pencil, without receiving the v4 development discussion, working draft, author explanation or previous conclusion on this congruence and classification.
The conclusions hold at the prescribed center under the respective hypotheses of the two branches.
The full-rank probability conclusion uses independent *real* symmetric Wigner inputs; arbitrary complex Hermitian inputs are allowed in the deficient-rank obstruction.

For complex \(x,y,v\), direct expansion gives \(x^{\mathsf T}B(v)y=\det[v,x,y]\) with an ordinary transpose.
Applying an invertible complex change of variables to the three columns yields \(S^{\mathsf T}B(v)S=B((\det S)S^{-1}v)\).
The matrix \(A\) with columns \(\sigma_k h_k\) is invertible: each nonempty group has positive squared real coefficient sum, and the three directions are complex-linearly independent.
For either square root \(d^2=\det A\), the choice \(S=dA^{-1}\) has \(\det S=d\), \((\det S)S^{-1}=A\), and \(|\det S|^2=|\det A|\).
No conjugation of the coefficient vectors is involved in this basis change.

Grouping the original colors as \(\widetilde W_k=\sigma_k^{-1}\sum_{j\in I_k}a_jW_j\) preserves the actual independence across upper sites and retains a fixed centered real law of variance one and finite fourth moment in each strict upper entry.
Their diagonal entries remain centered with finite second moments, and the three grouped colors are independent within each size because the groups are disjoint.
The same real coefficient orthogonality gives a free jointly semicircular triple with identity covariance and hence a free standard semicircular family.
An arbitrary triple of independent complex coefficient vectors is included by using three singleton groups with real multiplier one; the input and coefficient distinctions are essential here.

For the resulting canonical pencil, the left and right channel multipliers are precisely \(US^{\mathsf T}\) and \(SV\).
Each determinant factor is raised to the \(N\)-th power at physical size \(N\), so division by \(3N\) adds \(\frac13\log|\det U\det V\det A|\).
Multiplication of the canonical alternating matrix by \(i\) leaves its modulus unchanged.
The fixed canonical theorem applies with exactly these grouped real laws at both parities, including its dyadic and arbitrary-coupling conclusions.
The normalized Fuglede--Kadison determinant of a constant invertible three-square matrix equals its ordinary determinant modulus to the power \(1/3\).
Multiplicativity therefore gives exactly the same additive constant in the free log.
In particular odd finite determinants remain zero even when unequal outer transformations do not themselves preserve alternating form.

When the coefficient vectors, including any constant drift vector inside the factors, span at most a complex two-plane \(F\), every alternating form vanishes bilinearly on \(F\times F\).
In coordinates with the first two columns spanning \(F\), the upper-left two-channel block is zero.
Its finite evaluation maps a \(2N\)-dimensional physical input space into one of dimension \(N\), yielding kernel dimension at least \(N\) after any invertible outer transformations.
On the free side, for \(p=\operatorname{diag}(1,1,0)\), \(q=I-p\), one has \(Tp=qTp\).
The range support has normalized trace at most \(1/3\), hence so does the initial support by the polar decomposition.
The part of \(p\) perpendicular to it, of trace at least \(1/3\), is killed by \(T\); this forces zero free determinant, preserved by invertible multipliers.
This argument imposes no extra entry moments or real structure on the deficient branch.
The exhaustive observation for three coefficient vectors without drift is about their possible coefficient ranks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Complex alternating channels](#complex-alternating-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Complex alternating channels](#complex-alternating-whole-proof) | [Exact v4 theorem](../../claims/Yin_C_F0376_v4.md#statement) | Prescribed center, three complex directions with disjoint real scalar groups, both determinant constants, coupling and singular alternative. |
| [Complex alternating channels](#complex-alternating-whole-proof) | [Bilinear change of basis](../../claims/Yin_C_F0376_v4.md#argument) | Transpose convention, both choices of square root, actual grouped laws, same free covariance and channel normalization. |
| [Complex alternating channels](#complex-alternating-whole-proof) | [Isotropic plane](../../claims/Yin_C_F0376_v4.md#deficient) | Allowed constant drift, finite dimension count, positive free kernel trace and invertible outer matrices. |
| [Complex alternating channels](#complex-alternating-whole-proof) | [Canonical real-input result](../../claims/Yin_C_F0376_v3.md#statement) | Fourth upper and second diagonal moments, even/dyadic limits, odd zero determinant and full limsup. |
