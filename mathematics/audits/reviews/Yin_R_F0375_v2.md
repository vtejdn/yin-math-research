---
author: Yin
---

# Principal singular-value trims for the real sign commutator cubic

<a id="commutator-trims-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T17:46 UTC a separately assigned reviewer for Yin checked the [fixed statement](../../claims/Yin_C_F0367_v2.md#statement) and its [proof](../../claims/Yin_C_F0367_v2.md#argument).
The reviewer did not develop this result and received no proof-generation dialogue, author explanation or previous conclusion about this version.
The inputs were the fixed proof and its mathematical dependencies.
The earlier review of a different polynomial concerned the preceding version and supplies no verdict on the new cubic.
I find the two trim limits and the stated adjacent loss justified under the actual real sign model.

Write \(C=XY-YX\).
The four-channel triangular pivot gives the singular-parameter polynomial identity \(\det(zI-T)=z^n\det(z^3-P)\), by elimination at \(z\ne0\) and polynomial continuation.
The right residual equations give \(k=zv_4\), \(h=v_1\) and \(D=C\).
The left equations give \(k=\bar z u_1\), \(h=u_4\) and \(D=-C\).
At the prescribed nodes the errors in \(k-Xh,Dk-th\) are respectively \(O(\eta),O(K\eta)\) and normalization gives \(1\le\|h\|+O(K)\|k\|+O(\eta)\).
Substituting \(\|k\|\le K\|h\|+\eta\) gives the lower bound \(cK^{-2}\) on \(\|h\|\); using \(\|h\|\le C(K^2\|k\|+K\eta)\) instead gives the same bound on \(\|k\|\).
Self-adjointness on the first residual and skew-adjointness on the second control the imaginary part of \(\langle h,k\rangle\) and the real part of its product with the indicated spectral factor.
The real part of \(t\) is separated from zero on each compact set used.
Thus the mixed inner product is \(O(K\eta)\) on every unit vector of the low singular space.
The numerical radius inequality applies to complex linear combinations within the same singular frame and controls the entire mixed Gram block.
For \(\eta=N^{-10}\) the deterministic sign guard \(K=O(\sqrt N)\) absorbs that error into the \(K^{-4}\) diagonal Gram floor.

For incoming columns \(1,2,3\) the raw maps involve \(u_4,u_1\); for outgoing rows \(2,3,4\) they involve \(v_4,v_1\).
The nonzero factors \(z,\bar z\) in the frame comparison and their reciprocals are bounded on the compact node set.
For any fixed auxiliary unit direction the two fresh-column coefficient vectors therefore have squared norm at least \(cK^{-4}\) on the entire indicated left or right low space.
After removing the leading vectors there remain at least \(\lfloor d/4\rfloor\) such directions in each required projection when the large-low-space alternative occurs.
In the complementary alternative the old product can itself supply six additional factors of size at least \(\eta\).
For \(d\ge24\) the paired-border projection indices satisfy the hypotheses for \(a=b=3\).
For a complex rank-\(q\) orthogonal projection \(E\) of the real sign input, \(\mathbb E\|Eg\|^2=q\) for the unscaled independent signs, and the same norm is a real convex Lipschitz function.
This checks the use of the [independent-coordinate estimate](../../claims/Yin_C_F0186_v41.md#flattening) including the factor \(N^{-1/2}\).
Both maps are polynomially bounded on the deterministic sign norm guard, so finite polynomial-size nets give the claimed simultaneous three-column and three-row volume floors.
The two tests may use the same physical signs since a union bound suffices and the deterministic volume inequality allows dependent borders and any corner.

With \(4l\) coordinates and \(r=4l-d\), the growing retained product has index \(r+6\) in \(4(l+1)\) coordinates, hence new deficit \(d-2\).
Starting at \(2m+j\) reaches exactly \(j=h_n\) or \(2h_n\).
All conditional errors sum over sites and \(N\) since \(h_n/\log N\to\infty\), and \(m\log N/N\to0\).
The initial and final affine families have full rank over the free field: the remaining scalar polynomial \(z^3-s^3[x,y]x\) is nonzero for the compact nodes and physical scales considered.
The compact-family power count and row concentration thus give fewer than the initial deficit below a small polynomial clip, with summable exceptions.
I checked the moving families, physical factor \(l/N\to1\), and repeated canonical minor sizes against the [initialization argument](../../claims/Yin_C_F0367_v1.md#trim) and its [compact-family input](../../claims/Yin_C_F0186_v42.md#old-trim).
A fixed clip gives the final upper bound, since its possible omitted negative logarithms cost at most \(j|\log d_0|/N\) at clip \(d_0\in(0,1)\).
Elimination contributes the same term \((n/N)\log|z|\) to the scalar comparison at finite dimension as the associated limiting \(\log|z|\) in the free normalization.
The triangular factors have polynomial norms and inverse norms; comparing omitted products costs \(O(j\log N)\), also at exact singularity by continuity of retained products.
A local cube-root branch transfers the result to every prescribed sequence \(w_N\to w\) with \({\rm Re}\,w\ne0\).

For each fixed coupling, Fubini gives planar almost-everywhere convergence outside the imaginary axis.
The normalized characteristic log has its negative part bounded in disk \(L^2\) by averaging the translates of \(\log^-|w|\).
The independent signs give an exponential tail for a fixed sufficiently large norm bound on both full input matrices, hence also for the chosen principal restrictions.
Together these facts give disk uniform integrability of both scalar trims.
When \(s_{2h_n+1}<1\), \((h_n/N)\log^-s_{2h_n+1}\) is at most \(|b_{h_n}-b_{2h_n}|\); otherwise the left side vanishes.
This proves the adjacent local \(L^1\) conclusion on the same event.
These probability and planar conclusions concern a prescribed sequence of principal sets, without cross-size independence.
The proof leaves the bottom \(h_n\) factors and the untrimmed Brown-measure question open.

The source interfaces used here are identifiable through the fixed projection, paired-volume, polynomial-window and determinant comparison arguments cited below.
I checked the substitutions and their hypotheses, accepting their established inputs at the recorded scopes without repeating independent audits of their external source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#commutator-trims-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Commutator cubic statement](../../claims/Yin_C_F0367_v2.md#statement) | Both principal trims, moving nodes, local planar convergence and the adjacent loss for the specified input laws and couplings. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Three directions on each side](../../claims/Yin_C_F0367_v2.md#argument) | Whole proof including the two residual equations, mixed Gram estimate, projected random volumes, iteration, initialization and scalar transfer. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Independent real inputs and complex projections](../../claims/Yin_C_F0186_v41.md#flattening) | Conditional norm floor, net size and normalization for the sign rows. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Paired projected volumes](../../claims/Yin_C_F0366_v1.md#statement) | Equal three-column and three-row case, precise leading-vector removal and admissible indices. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Initial and final retained products](../../claims/Yin_C_F0367_v1.md#trim) | Compact full family, moving parameters and the physical trace factor after substitution. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Four-channel determinant](../../ledger/Yin_L_F0070_v4.md#cyclic) | Old matrix, actual border and scalar Schur pivot. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Polynomial window for the initial submatrix](../../claims/Yin_C_F0186_v42.md#old-trim) | Summable concentration and original scaling for prescribed repeated principal sizes. |
| [Whole-proof finding](#commutator-trims-whole-proof) | [Omitted-factor comparison](../../claims/Yin_C_F0186_v41.md#assembly) | Triangular equivalence and continuity at singular shifts. |
