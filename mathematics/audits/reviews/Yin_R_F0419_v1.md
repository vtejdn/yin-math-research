---
author: Yin
---

# Independent review of the common channel map for a signed tuple

## Finding

At 2026-12-15T16:21 UTC I independently checked the full deterministic implication in [F0415 v1](../../claims/Yin_C_F0415_v1.md#statement), including the uniformity and vector assertions.
I was a separate agent with no role in developing the argument.
I formed the mathematical finding from the candidate, the row notation and the Task scope before consulting earlier source checks and verifying the added attribution.
I received no development discussion, defense or earlier verdict on the candidate.
The implication holds with \(b=a/20\) for every fixed \(q,g\ge1\) under the stated bounds.
It assumes the site estimates and singular count in (1)–(2).
It does not establish their probabilistic availability or complete the [exploratory Task](../../tasks/Yin_T_F0012_v4.md#contract).

### Margins and drift

The common kernel and the span of all images of the \(B_j\) are invariant, and nonvanishing rules out the whole space for the former and zero for the latter.
Irreducibility and compactness therefore give uniform lower bounds for the vertical stack and the adjoint of the horizontal stack, preserved under the allowed left factors \(S\).
The maximum absolute column minor of order \(q\) is uniformly positive, so the same basis \(P\) works for all sites at a given size.
Equation (4) controls both \(D_i\) and its inverse since the diagonal entries have modulus one.
The vertical stack of the \(p_{ij}G K_j\) is bounded below by the joint margin divided by \(\|G^{-1}\|\).
The perturbation in (1) is smaller, giving \(\|T_i^{-1}\|\le e^{o(n)}\) on good sites.
Transposition preserves the phase and cancels the sign of \(K_j\), hence \(K_jD_i^{-\mathsf T}=p_{ij}^{-1}K_j+O(e^{-an})\).
The joint lower bound applied to differences of the products \(T_iD_i^{-\mathsf T}\) gives the common \(T_*\) with the claimed error.

Write \(s_n\) for the number of excluded sites in (1) and \(r_n\) for the count in (2).
Truncating to the singular directions strictly above the threshold gives a rank \(r_n\) approximation, and compression cannot increase its rank or error.
Conversely, a rank \(r\) approximation at error \(t\) forces \(\nu_t\le r\), since any larger right singular subspace above \(t\) would meet the approximant's kernel.
In the \((i,l)\) block of (5) the column contributes \(p_{lj}\) and the row contributes \(p_{ij}\).
Thus \(\|Z_j\|\le 2\|W_j\|\) by phase multiplication and compression.
The error in a block costs at most a factor \(n\) in passage to the whole matrix.

The matrix-unit expansion of \(Q\) costs at most \(q^4\) in rank and norm, while \(\|Q\Phi\|\le e^{-an/4}\).
Consequently \(\operatorname{diag}_i QN_i\) admits a rank at most \(q^4r_n\) approximation at error \(e^{-an/4+o(n)}\le e^{-an/5}\).
Every diagonal block above the latter threshold contributes at least one singular value above it, so at most \(s_n+q^4r_n=o(n)\) sites have been discarded in total.
Inverting only the retained singular directions costs at most \(e^{an/4}\) on the Hilbert–Schmidt norm of \(N_i\), which is subexponential for fixed \(q\).
This proves (6) also when the dimension of the coefficient span varies.

### Comparison and conclusion

There is a retained reference site \(r\) for all large \(n\).
The identity \(D_r^{\mathsf T} C_i^{\mathsf T}=D_i^{\mathsf T}\) cancels the entire \(B\)-term in the drift difference.
The use of one \(P\) in (4) gives \(D_r^{-1}D_i=C_i+O(e^{-an})\).
Left multiplication by \(C_i\) and right multiplication by \(C_i^{\mathsf T}\) act on each \(K_j\) by the same ratio \(u_{ij}\), while \(D_r^{-1}\) acts on the left by \(p_{rj}^{-1}\), up to \(O(e^{-an})\).
Even after (6) these errors cost only \(e^{-3an/4+o(n)}\), so the residual \(O(e^{-an/5})\) controls (7).

In the indicated congruence coordinates, the double commutator has entries \(-(\lambda_h-\lambda_l)^2 S'_{hl}\) up to \(O(e^{-an})\).
The squared modulus of the first commutator entry is the modulus of this main term times \(|S'_{hl}|\) after replacing \(C_i\) by its approximation from (4).
This yields \(O(e^{-an/10})\) for the first commutator without dividing by a phase gap, including equal phases.
Using \(K_j=SB_j\) now gives the same bound for \([C_i^{\mathsf T},B_j]\).
For \(q>1\) the traceless unit sphere times the compact tuple family gives a positive minimum of the maximum commutator norm, because any commuting nonscalar would have a nonzero proper invariant eigenspace.
For \(q=1\) the matrix is already scalar.
The first phase ratio equals one, and \(\|K_1\|\) is bounded below, so \(C_i=I+O(e^{-an/10})\).

The choices \(T=T_r\) and \(G'=GD_r\) inherit the subexponential inverse bounds, and (1) gives \(K_jT-G'K_j=O(e^{-an+o(n)})\).
Replacing the site maps in (2) adds rank at most \(2q(s_n+q^4r_n)\) from exceptional block rows and columns.
The remaining norm error is \(e^{-an/10+o(n)}\), including left multiplication by \(D_r^{-1}\) and replacement of the noise coefficients.
This proves the strict count in (3) at the smaller exponent \(a/20\).
On the intersection of the retained sites with the good vector sites, the additional vector error is at most \(\max_i\|T_i-T\|\|z\|\) with the maximum restricted to retained sites.
All bounds use only fixed compactness constants, the given norm envelopes and the exceptional counts, so deterministic input rates suffice.

### Sources and scope

[F0414](../../claims/Yin_C_F0414_v1.md#statement) supplies the singular count convention and the form of the site estimates.
No step invokes its random implication.
The scalar commutant observation is the complex finite-dimensional case of [Schur's lemma, Hun74, IX.1.10(i)–(ii), p. 419](../../literature/pdf/Hun74.pdf#page=445).
I reused the [recorded source inspection](Yin_R_A0569_v1.md#sources-and-limits) for that attribution only.
The module over the unital complex algebra generated by the tuple is simple, so a commuting endomorphism minus one of its eigenvalues times the identity has nonzero kernel and must vanish.
The candidate supplies the eigenspace argument directly, and the uniform estimate follows here from compactness.
I found no unresolved mathematical or source dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Site maps](../../claims/Yin_C_F0415_v1.md#statement) | Full deterministic assumptions, conclusions (3), vector transfer and deterministic rates. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0415_v1.md#projection) | Joint margins, site inverses, decomposition (5), rank loss and truncated inversion through (6). |
| [Finding](#finding) | [Commutator](../../claims/Yin_C_F0415_v1.md#commutator) | Entire comparison through (7), square-root estimate, scalar reduction and final substitutions. |
| [Finding](#finding) | [Row notation](../../claims/Yin_C_F0414_v1.md#statement) | Strict singular count and form of the site relations only. |
| [Finding](#finding) | [Source inspection](Yin_R_A0569_v1.md#sources-and-limits) | Prior inspection of Hun74, IX.1.10, for attribution of the simple module observation only. |
| [Finding](#finding) | [Schur's lemma](../../literature/pdf/Hun74.pdf#page=445) | Hun74, IX.1.10(i)–(ii), printed p. 419. Applicability of the recorded simple module result to the generated algebra. |
