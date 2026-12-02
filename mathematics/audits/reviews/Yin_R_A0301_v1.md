---
author: Yin
---

# Independent review of the non-dyadic lamp projection

Review time: 2026-12-02T06:52 UTC.

## Arrangement and fixed inputs

This is an independent whole-argument review of [L85 v2](../../ledger/Yin_L_A0085_v2.md), including its actual-closure inclusion, affiliated inverses, finite-chain calculation, trace, target distinction, source comparison and projective K-theory conclusion.
The reviewing agent did not develop or repair this proof and received no proof-development conversation, strategy summary or previous verdict about this version.
The fixed proof, the relevant finite tracial model in L85 v1, the exact C177 input and the original AG17 passages were read directly.
No development draft was consulted.
The existing KLS17 source unit was read only for the precise projective versus G-theory boundary invoked in L85 v2.
No mathematical repair was supplied or implemented.

<a id="whole-argument"></a>
## Finding: the stated trace obstruction is refuted

No unresolved mathematical gap was found in the complete local argument of L85 v2.
Its scalar expression defines an actual orthogonal projection \(r\in\mathcal D_{\mathcal B}\subseteq\mathcal D\) of trace \(1/12\).
Thus the claimed dyadic restriction on all projections of this actual \(\mathcal D\) is false, and the indicated map from \(K_0(\mathcal A_0)\) to \(K_0(\mathcal D)\) is not surjective.
The particular C177 projection \(p\) remains distinct from \(r\), and its membership in \(\mathcal D\) remains undecided by this argument.

### Actual ambient inclusion and inverses

The normalized finite tensor traces give independent diagonal bit projections with probabilities \(1/2\).
Together with the shift their algebra is the canonical binary lamplighter group algebra, with the same coefficient-at-zero trace.
The normal inclusion of its von Neumann closure into \(\mathcal M\) preserves the spectral resolution and support of affiliated operators.
Consequently its canonical extension to affiliated rings preserves actual units and inverses.
The induction on scalar rational expressions in L85 v2 therefore proves the asserted inclusion of actual division closures; it uses no retraction or universal-localization identification.

In the regular Bernoulli representation, outside a null set there are closed edges in both directions from every integer vertex.
Countability of the vertices removes all infinite components simultaneously.
The resulting finite chains exhaust the representation for the partial shift.
On an \(m\)-vertex chain the nilpotent shift \(J_m\) gives finite geometric inverses for both \(I-J_m^2\) and \(I-J_m^*\).
The same finite blocks show vanishing kernels for their adjoints.
This proves affiliated invertibility even though the inverse norms are not uniformly bounded as \(m\) grows.
Both denominators are in the initial algebra, so their actual affiliated inverses are permitted scalar division-closure gates.

### Product order, all chain lengths and trace

With \(P_m=E_{mm}\) and \(Q_m=E_{11}\), the original product first gives
\(Q_m(I-J_m^*)^{-1}P_m=E_{1m}\).
The next factor retains exactly the rows \(1,3,5,\ldots\), and the left \(P_m\) selects row \(m\).
Thus \(f_m=E_{mm}\) for odd \(m\), including \(m=1\), and \(f_m=0\) for even \(m\).
These bounded block values identify the affiliated product with a bounded orthogonal projection in the actual von Neumann algebra.

The product \(PQ\) is supported exactly on the one-vertex chains.
It is a subprojection of \(f\), so the subtraction \(r=f-PQ\) is an orthogonal projection without any extra commutation assumption.
Its nonzero blocks select one endpoint of every odd chain with at least three vertices.

A specified \(m\)-vertex chain has two closed boundary edges and \(m-1\) open interior edges.
The cylinder weight is \(2^{-(m+1)}\).
For a projection selecting one endpoint, translation invariance gives that weight as its contribution to the canonical trace.
There is no further division by \(m\).
As a normalization check, the identity has trace
\[
 \sum_{m\geq1}m\,2^{-(m+1)}=1.
\]
Therefore the odd-chain endpoint sum is \(1/3\), the isolated-vertex contribution is \(1/4\), and their difference is \(1/12\), exactly as in L85 v2.
The two inverse gates and all coefficients are fixed throughout this calculation.

### C177 input and the target distinction

The fixed [C177 statement](../../claims/Yin_C_A0177_v1.md#statement) is used as an accepted project input for nonmembership of the interior spectral projection in the intrinsic binary division closure.
Its hypotheses match the canonical bit law and the actual embedded binary algebra here.
Its displayed mass formula, with \(\beta=1/2\) and \(a=c=1\), gives \(1/12\).
The trace-preserving normal inclusion also preserves the spectral projection defining \(p\).
Thus \(r\in\mathcal D_{\mathcal B}\) and \(p\notin\mathcal D_{\mathcal B}\) imply \(r\ne p\) in the faithful enlarged representation.

This checks the invoked C177 conclusion and its applicability.
It is not a new independent audit of C177's periodic-specialization dependencies or of its other spectral claims.
Equal trace establishes no equality or membership transfer for these two projections in \(\mathcal D\).

### The projective invariant

For every finitely generated projective right \(\mathcal D\)-module \(X\), extension to \(U(\mathcal M)\) is again a finite projective module: a splitting of \(X\) from a finite free module remains a splitting after tensoring.
Extension preserves module isomorphisms and direct sums.
Hence
\[
 [X]\longmapsto
 \dim_{U(\mathcal M)}\bigl(X\otimes_{\mathcal D}U(\mathcal M)\bigr)
\]
defines an additive invariant on \(K_0(\mathcal D)\).
This argument needs no flatness for arbitrary modules and makes no assertion about exact-sequence relations in \(G_0\).

Every finite idempotent matrix over \(\mathcal A_0\) is supported on one finite set of \(d\) tensor sites.
After extension its dimension is the ordinary finite-dimensional image rank divided by \(2^d\), using the unnormalized matrix extension of the normalized ambient trace.
Differences of such classes consequently have dyadic dimension.
The class \([r\mathcal D]\) has dimension \(1/12\); it cannot be in that image.
This proves nonsurjectivity of the displayed \(K_0\) map without computing \(K_0(\mathcal A)\) or assuming regularity of either full division closure.

### Source interface and scope

The original [AG17, arXiv:1410.8838v2](https://arxiv.org/html/1410.8838v2), dated 26 December 2015, was checked at Section 6: the setup and Proposition 6.5, the following block weights and Proposition 6.6, Proposition 6.7, Theorem 6.13's statement and final division-closure paragraph, Corollary 6.14 and its corner-rank passage, and the opening formula of Example 6.15.
The polynomial localization in Proposition 6.7 has dyadic idempotent ranks.
The closure in Theorem 6.13 is a different, unit-regular ring; Corollary 6.14 allows the stated rational corner ranks.
Example 6.15 has exactly the product used for \(f\).
The source relation \(t^{-1}e_jt=e_{j+1}\) agrees after \(e_j=b_{-j}\), without changing the product order.
These source comparisons are correct.

The source inspection verifies statements, conventions, the selected formula and their local applicability, not the complete structural proofs or the entire paper.
The local finite-chain proof was checked directly and does not rely on those structural proofs for the existence or trace of \(r\).
The cited KLS17 unit was checked only as a boundary on transferring projective generation or G-theory assertions to an actual closure; its original source proof and its own dependency chain were not re-audited here.

The full-matrix lamp algebra remains a finite tracial model.
Nothing checked here constructs a torsion-free seed, proves ambient nonmembership of \(p\), or resolves the A0003 contract.
No numerical experiments or proof-assistant verification were used or needed for this direct argument review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole argument](#whole-argument) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole argument](#whole-argument) | [L85 v2](../../ledger/Yin_L_A0085_v2.md) | Complete local argument and stated limitations. |
| [Whole argument](#whole-argument) | [Actual closure](../../ledger/Yin_L_A0085_v2.md#actual-closure-and-inclusion) | Trace-preserving embedding, affiliated units and actual closure inclusion. |
| [Whole argument](#whole-argument) | [Scalar expression](../../ledger/Yin_L_A0085_v2.md#fixed-rational-projection) | Exact coefficients and multiplication order. |
| [Whole argument](#whole-argument) | [Affiliated inverses](../../ledger/Yin_L_A0085_v2.md#actual-affiliated-inverses) | Full finite-chain exhaustion, kernels and legality of both inverse gates. |
| [Whole argument](#whole-argument) | [All-chain calculation](../../ledger/Yin_L_A0085_v2.md#all-chain-projection-calculation) | Every chain length, bounded projection and the subprojection subtraction. |
| [Whole argument](#whole-argument) | [Trace and distinction](../../ledger/Yin_L_A0085_v2.md#trace-one-twelfth-and-target-distinction) | Canonical trace normalization, value \(1/12\), and distinction from the accepted C177 target. |
| [Whole argument](#whole-argument) | [AG17 comparison](../../ledger/Yin_L_A0085_v2.md#ag17-polynomial-localization-boundary) | Original-source statement, convention and formula comparison at the stated inspection depth. |
| [Whole argument](#whole-argument) | [Projective K-theory](../../ledger/Yin_L_A0085_v2.md#projective-k0-and-actual-closure-boundary) | Additive dimension invariant and nonsurjectivity, with the G-theory and ambient-target limits. |
| [Whole argument](#whole-argument) | [L85 v1 model](../../ledger/Yin_L_A0085_v1.md#full-matrix-lamps-and-a-fixed-obstruction-to-two-run-specialization) | Finite tensor model, canonical trace, shift convention and embedded binary algebra only. |
| [Whole argument](#whole-argument) | [C177 statement](../../claims/Yin_C_A0177_v1.md#statement) | Accepted intrinsic nonmembership and trace formula at \(\beta=1/2\), with applicability checked; no new whole-proof review of C177. |
| [Whole argument](#whole-argument) | [KLS17 boundary](../literature/KLS17/Yin_U001.md#theorem-37-three-verified-formulations-and-the-unresolved-g-theory-branch) | Existing distinction between projective induction and the unresolved unrestricted G-theory implication; no re-audit of KLS17. |
