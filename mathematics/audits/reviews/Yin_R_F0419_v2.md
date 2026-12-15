---
author: Yin
---

# Relative precision for the common channel map

## Finding

At 2026-12-15T17:55 UTC an isolated agent outside proof development independently checked the entire argument of [Yin_C_F0415_v2](../../claims/Yin_C_F0415_v2.md#statement) in its 2026-12-15T17:54 candidate revision.
The reviewer received the candidate and consulted the two indicated v1 inputs and the Task scope, with no earlier review, development discussion or author defense.
The deterministic implication holds, including \(t=0\), under the stated coefficient condition and the v1 convention that all listed colors are active.
In particular the color with \(p_{i1}=1\) has \(K_1\ne0\).
This finding covers the Claim only and leaves Task completion outside its scope.

**Uniform bounds.**
A nontrivial common kernel of the \(B_j\) or a proper nonzero sum of their ranges would be a common invariant subspace.
Nonvanishing excludes the all-zero tuple, including in dimension one.
Consequently the vertical stack is injective and the horizontal stack is surjective, with uniform singular value margins by compactness.
Left multiplication by \(S\) preserves these bounds up to the given inverse norm.
The maximum absolute determinant among column bases is bounded away from zero by the same compactness argument, so such a basis has bounded inverse.
Choosing the first maximizer among finitely many minors is Borel.
The patches where every transformed entry is either zero or of modulus at least \(1/m\), for positive integers \(m\), are Borel and exhaust the fixed data.

**Site reduction.**
Write \(O_*(t)=t e^{o(n)}\) for the error bound.
The selected columns give \(D_iP=P\Lambda_i+O_*(t)\), hence bounded inverse norms on good sites since the phases have modulus one.
Transposition cancels the sign of each \(K_j\) and preserves the phase without conjugation.
For unit \(x\), the stacked norm of \((K_jT_ix)_j\) is at least \(c/\|G^{-1}\|-\sqrt g\,t\) with a fixed \(c>0\), and at most \(C\|T_ix\|\).
This supplies the claimed subexponential inverse bound for large \(n\).
Right multiplication by \(D_i^{-\mathsf T}\) in the \(T_i\) equations eliminates the phase since \(p_{ij}K_jD_i^{-\mathsf T}=K_j+O_*(t)\).
The vertical margin applied to differences of the products \(T_iD_i^{-\mathsf T}\) gives the common \(T_*\) estimate.

**Rank and coordinates.**
Put \(\rho=\nu_t(G^{-1}A\mathcal T-\mathcal D U)\) and let \(d\) count the initially excluded sites.
Separating the \(\rho\) singular directions above \(t\) gives a term of rank at most \(\rho\) and a remainder of norm at most \(t\).
Compression and bounded channel congruence preserve the rank bound and enlarge the norm bound by at most a constant.
On the good sites write \(E_j=\operatorname{diag}_i(G^{-1}K_jT_i-p_{ij}K_j)\) and \(F_j=\operatorname{diag}_i(D_iK_j-p_{ij}K_j)\).
With the site matrices compressed accordingly, the noise error for color \(j\) before congruence is
\[
  (I_q\otimes W_j)E_j-\sigma_j F_j(I_q\otimes W_j^{\mathsf T}).
\]
Both diagonal errors have norm \(O_*(t)\), so the transformed noise is \(K_j'\otimes Z_j\) up to \(O_*(t)\).
The diagonal drift becomes \(B'\Lambda_i-\Lambda_i S'\) to the same precision.
For an entry absent from every \(K_j'\), the resulting diagonal compression has at most \(\rho\) entries above the remainder bound in modulus.
Otherwise their coordinate space would meet the kernel of the rank term nontrivially, contradicting the norm bound there.
At most \(d+q^2\rho=o(n)\) sites are lost in all, leaving a reference site.

**Phase comparison and conclusion.**
A noise entry compares both endpoint phases to the same \(p_{ij}\) at each site, so unit modulus gives \(u_h-u_l=O_*(t)\) after division by that entry.
For a drift edge alone the reference subtraction cancels \(B'_{hl}\lambda_{il}\) exactly, leaving \((u_l-u_h)\lambda_{rh}S'_{hl}\).
Either division costs at most a subexponential factor.
A disconnected graph would give a common proper invariant coordinate subspace for the conjugates \(P^{\mathsf T}B_jP^{-\mathsf T}\).
The color-one entry fixes one ratio even for a loop, and paths of length at most \(q-1\) fix every ratio to within \(O_*(t)\).
This also handles \(q=1\).

The common approximations for \(D_i,T_i\) now follow from their site formulas.
The two equations at \(r\) give \(K_jT_r=GD_rK_j+O_*(t)\).
Replacing both diagonal maps costs rank at most \(2q(d+q^2\rho)\) on excluded sites and norm \(O_*(t)\) elsewhere.
Left multiplication by \(D_r^{-1}\) puts \(D_r^{-1}G^{-1}=(GD_r)^{-1}\) in the required order.
The coefficient errors multiplied by \(W_j\) remain \(O_*(t)\), giving (2) with the original rank bound plus the stated rank cost.
The vector estimate follows by restricting to the common good set and multiplying the uniform site error by the restricted norm of \(z\).
All multipliers are controlled by the given bounds independently of \(t\), and the proof never divides by \(t\).

**Sources.**
The v1 hypotheses and two joint margins suffice at the indicated scopes.
The remaining arguments use elementary finite-dimensional calculations and measurable comparisons of finitely many entries.
No further substantive theorem input or unresolved attribution was identified.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0415_v2.md#statement) | Channel assumptions, Borel exhaustion, all scales including zero, rank, vector and uniform estimates. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0415_v2.md#coordinates) | Site inverses, common product, compression, noise orientation, congruence and simultaneous exceptional count. |
| [Finding](#finding) | [Connectivity](../../claims/Yin_C_F0415_v2.md#connectivity) | Ratios on both edge types, normalization, common maps and full concluding estimates. |
| [Finding](#finding) | [Channel problem](../../claims/Yin_C_F0415_v1.md#statement) | Fixed dimensions, active colors, compactness, norm and phase hypotheses, site conventions. |
| [Finding](#finding) | [Drift comparison](../../claims/Yin_C_F0415_v1.md#projection) | Joint kernel margins and uniformly conditioned column basis only. |
