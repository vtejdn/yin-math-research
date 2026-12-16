---
author: Yin
---

# Independent review of the cancellation test at changed sites

<a id="finding"></a>
## Cancellation for a single group

At 2026-12-15T20:29 UTC an isolated Codex reviewer outside proof development checked the full deterministic implication in [F0440 v1](../../claims/Yin_C_F0440_v1.md#statement) for Yin.
The initial inspection used the candidate, the F0012 contract and the stated visibility input with its argument, without prior review conclusions, development dialogue or defenses.
I checked the ledger motivation after forming the initial findings.
The implication holds for all sufficiently large \(n\), with a single index \(p=p(n)\) working for every \(l\in J_p^0\).

### Common sites and the deleted minor

Among sites passing (1), the alignment test for an individual direction can fail more than \(0.02n\) times for at most \(600\) directions, by the \(12n\) bound on the total.
For three remaining directions, the intersection across the eight corners has at least \(n-1-(9\epsilon+0.06)n\) sites with the required lower bounds and alignment tests.
This exceeds \(0.92n\) eventually.
Dividing each alignment error by \(y_i^0\) and adding the errors of the active directions proves (4).
All factors introduced by these divisions and by the bounded number of products of entries of \(H,b,c,y,w\) are at most \(e^{o(n)}\).

I verified (5) by extracting the coefficient of \(uv\) after adding \(D=u e_i e_i^{\mathsf T}+v e_l e_l^{\mathsf T}\) to \(Y\).
By expansion in the two diagonal entries this coefficient in the determinant divided by \(\det Y\) is the required principal deletion ratio.
The factor \(\det(I+HD)\) has linear coefficients \(H_{ii},H_{ll}\) and mixed coefficient \(H_{ii}H_{ll}-H_{il}H_{li}\).
Expanding \((Y+D)^{-1}\) through \(HDHDH\) gives the linear coefficients \(w_i y_i,w_l y_l\) and mixed coefficient \(-w_i H_{il} y_l-w_l H_{li} y_i\) of \(a-b(Y+D)^{-1}c\).
Multiplication gives all signs in (5) even when \(s=0\).

### The three corners and the common change

For a fixed \(l\in J_p^d\), the split guarantees its membership in all three required sets \(G(x)\) with \(x_p=d\).
Removing \(l\) and at most \(3\epsilon n\) exceptional partners suffices.
The terms containing \(s\) or \(H_{ii}\) are exponentially small there.
Using (4) in the remaining terms and dividing by \(P_i y_i(x)\) gives (6) with error \(e^{-\tau n+o(n)}\).
One unit vector \(\lambda\) in the kernel of the two rows of values at \(l\) works for every retained \(i\), even if the rows are dependent.
Writing \(S=\sum_b\lambda_b\), the coefficient vector \((S,dS,\lambda_2,\lambda_3)\) has norm bounded below uniformly since \(\lambda_1=S-\lambda_2-\lambda_3\).
Its visibility set meets the retained sites, proving (7) without any initial bound on \(H_{ll}\) beyond the norm hypothesis.

Using the first corner for each \(l\) in (6) now gives (8), with \(R_l\) and its inverse bounded subexponentially.
The common set for this group has size at least \(0.92n-r(3\epsilon n+1)\ge0.9n\) eventually for fixed \(r\).
On it, \(w_i^p/P_i\) equals both \(\sum_{l\in J_p} H_{il}(b_p)_l/R_l\) and \(-\sum_{l\in J_p} H_{il}(c_p)_l\) up to \(e^{-\tau n+o(n)}\).
If the vector \(h=((c_p)_l+(b_p)_l/R_l)_{l\in J_p}\) is nonzero, then \(H_{:,J_p}(h/\|h\|)\) has a visible coordinate on that same set.
Thus the coefficient norm is at most \(e^{-\tau n+o(n)}\), also true for the zero vector.
On \(J_p^0\) the first corner is zero, so multiplication by \(R_l=w_l^0/y_l^0\) gives (3) after absorbing the subexponential factors.
An empty \(J_p^1\) causes no loss.

### Inputs and scope

The [central response estimate](../../claims/Yin_C_F0439_v1.md#response) supplies hypothesis 1 on its stated event and norm test for the base matrix \(M(0)\).
Use its support allowance at least \(1+\sum_p |J_p|\), with \(j\) and the changed sites in \(V_0\).
Use \(q_p=-c_p\) with the required inverse-polynomial lower bounds, then separately use coordinate vectors on one group with zero coefficient on the base column.
Dropping \(j\) leaves at least \(|O|-\kappa n-1\ge0.9n\) visible coordinates for \(2\theta+\kappa<0.1\) and large \(n\).
This checks the conditional application of F0439, whose probabilistic estimates require their own justification.
The deterministic argument uses only elementary calculations and explicit hypotheses.
I found no missing external source input.
The ledger supplies motivation only.
The review establishes neither occurrence of the marked deletion tests in the triangular array nor completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cancellation at changed sites](../../claims/Yin_C_F0440_v1.md#statement) | All hypotheses and quantifiers of the deterministic implication, including the corner-dependent sets. |
| [Finding](#finding) | [Three directions](../../claims/Yin_C_F0440_v1.md#minor) | Direction and site counts, exact determinant identity including singular corners, common annihilator and diagonal estimate. |
| [Finding](#finding) | [Comparing the ends](../../claims/Yin_C_F0440_v1.md#change) | Common set, signs and ratios, normalized visibility, conclusion and conditional application. |
| [Finding](#finding) | [Marked pairs](../../ledger/Yin_L_F0080_v8.md#minor) | Origin of the determinant and three-corner test only. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the scalar affine application only. |
| [Finding](#finding) | [Allowed sites](../../claims/Yin_C_F0439_v1.md#statement) | Model, event, norm test, exceptional fractions and support allowance for the conditional application. |
| [Finding](#finding) | [Central response columns](../../claims/Yin_C_F0439_v1.md#response) | Both choices of forcing vectors, quantitative lower bounds and deletion of the central coordinate. |
