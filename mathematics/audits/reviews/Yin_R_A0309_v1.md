---
author: Yin
---

# Independent review of endpoint recovery and matrix self-similarity

Review time: 2026-12-02T07:38 UTC.

## Arrangement and exact scope

This independently reviews the complete statement and argument of [C379 v1](../../claims/Yin_C_A0379_v1.md), with both declared dependencies at their exact adopted scopes.
The reviewer did not develop or repair this proof and received no proof-development discussion, draft, strategy summary or author explanation.
The earlier independent [L85 review](Yin_R_A0301_v1.md#whole-argument) is available in this review context and is reused only for the unchanged endpoint expression, actual binary inclusion and AG17 attribution.
All new orientation, recovery, transport, subring-exclusion and self-similarity interfaces were checked directly from C379.

The accepted C177 input is its rational contraction, finite-cell spectral line, trace at one half and intrinsic binary nonmembership.
The C131 v2 input is only its scalar Gram and Schur mechanism.
Its generalization to the present finite affiliated algebra, including unbounded matrix entries, is checked below.
The standard affiliated-algebra foundations and matrix invertibility convention are retained at the scope of [MSY23 U004](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) and its following invertibility section.
This is not a new audit of all of C177, C131 or MSY23 and their recursive dependencies.

<a id="whole-argument"></a>
## Finding: all three assertions are supported

No unresolved mathematical gap was found in the complete C379 v1 argument at its stated finite tracial scope.
The endpoint recovery, exclusion from the specified height-free closure, finite-site partial isometry and actual matrix self-similarity all follow with the claimed quantifiers.
In particular, the descent statement holds for every affiliated \(z\), with no boundedness restriction and no regularity assumption on either scalar division closure.

### Orientation and the rational source

In the physical basis, \(S\delta_i=\delta_{i+1}\) and \(b_j\delta_i=b_{i+j}\delta_i\).
Thus \((S^{-1}-1)v\) has component \(v_{i+1}-v_i\), exactly the gradient in C177.
Also \(s=b_0S^{-1}\) sends \(\delta_i\) to \(b_{i-1}\delta_{i-1}\).
It follows that \(s^*s=b_{-1}\), so \(P=1-b_{-1}\) selects the physical left endpoint.
The last coordinate in the basis ordered along \(s\) is therefore this same left endpoint; no variable-length translation of the selected projection is being inserted.

The two actual inverse gates and the all-chain calculation agree with the previously reviewed expression in L85.
On an \(m\)-vertex chain the product is \(E_{mm}\) for odd \(m\), including \(m=1\), and zero for even \(m\).
Subtracting \(PQ\) removes exactly \(m=1\).
Consequently the remaining chains have \(2k\) open edges and yield precisely the cylinder \(a_k\).
For the additional termwise check in equation (5), the right endpoint forces \(\ell=m-1\), while the left endpoint forces \(2j=m-1\).
This gives exactly \(\ell=2j\) and the displayed cylinder, including \(j=0\) before the isolated-chain subtraction.
It is a finite-block calculation of justified affiliated inverses.

Each of the \(a_k\) and \(c_k\) cylinders has \(2k+2\) specified bits and hence trace \(2^{-(2k+2)}\).
Each family is pairwise orthogonal.
The trace sum is \(1/12\), agreeing with C177 at \(\beta=1/2\) and slope \(1/2\).
The independent product trace and zero nonzero-height Fourier coefficients establish the canonical binary representation and the correct actual closure inclusion.

### The unit, the two Gram formulas and module equality

The mark projection is exactly \(e=(1-b_{-1})b_0\).
On one finite cell, \(T=(1-e)S\) is the forward nilpotent shift with the move into the next marked start killed.
Almost-sure finite-cell exhaustion proves that \(1-T\) and its adjoint have zero kernel.
Therefore \(A=(1-T)(2b_0-1)\) is an actual affiliated unit, with the displayed inverse in the intrinsic binary division closure.

On a balanced cell of length \(2k\), its spectral vector \(v_k\) has squared norm \(2k\), and \(Av_k\) is the first coordinate vector.
This checks both support projections of \(Ap\).
It also gives \(pA^*Ap=(2k)^{-1}p\) on that line and
\(cA^{-*}A^{-1}c=2k\,c\) on its selected first coordinate.
On the respective complements, the two Gram elements equal the identity.
Both are thus actual positive affiliated units on the full direct integral, with no omitted cells or uniform inverse-norm assumption.

Equation (10) follows with exactly the displayed factor order.
It proves \(cU(\mathcal M)=ApU(\mathcal M)=A(pU(\mathcal M))\) in the affiliated ring: \(cAp=Ap\), while the first Gram formula puts \(c\) in \(ApU(\mathcal M)\).
This is an equality of affiliated modules, not an assertion that the bounded map \(Ap\) has closed Hilbert-space range.
The reverse Gram formula recovers \(p\) from \(c\).
Adjoints stay in either scalar division closure because the starting algebra is star closed.
These checks prove both directions of rational recovery for each of the two specified closures, and C177 then gives \(c\notin\mathcal D_{\mathcal B}\).

### The finite-site transport and the base-algebra exclusion

The flip product in \(V_k\) affects exactly sites \(k,\ldots,2k\).
It changes the last \(k\) open bits and the following closed boundary bit in \(a_k\), giving exactly \(c_k\) while preserving every exterior site.
Thus the initial and final projections are \(a_k,c_k\).
Their pairwise orthogonality gives strong convergence of the sum and its adjoint, and proves \(V^*V=r\), \(VV^*=c\) in \(\mathcal R\).

If \(V\) had finite tensor support \(F\), choosing \(2k\notin F\) would force commutation with \(b_{2k}\).
But \(b_{2k}a_k=0\) and \(b_{2k}V_k=V_k\), so
\([V,b_{2k}]a_k=-V_k\ne0\).
The finite matrix argument correctly shows that \(\mathcal A_0\), and every fixed matrix amplification of it, is inverse closed in its actual affiliated ambient algebra.
Fourier coefficient uniqueness gives \(\mathcal A\cap\mathcal R=\mathcal A_0\), hence \(V\notin\mathcal A\).
None of these facts establishes \(V\notin\mathcal D\), and the claim does not make that inference.

### The precise height-free closure quantifier

An element of the scalar division closure in equation (17) is represented by a finite expression.
Thus one finite set \(F\) contains the supports of all its finite lamp coefficients, and one finite set \(J\) contains every endpoint-test index it uses.
Choose a positive \(n\) larger than every index in \(F\cup J\), and let \(E=1-b_n\).
Every selected coefficient commutes with \(E\).

The endpoint test at \(j\) has open edges from \(j\) through \(j+2k-1\).
Multiplication by \(E\) kills it if \(j+2k>n\), and leaves the finite list with
\(k\le\lfloor(n-j)/2\rfloor\).
This proves equation (19), including the case where the closed endpoint is exactly at \(n\).
All surviving sites are at most \(n\), so their restrictions commute with \(x_{2n}E\).

The induction through inverse gates is valid even for unbounded intermediates.
If an actual unit commutes with \(E\), its inverse does also, and compression is an inverse in the ring with identity \(E\).
Commutation with \(x_{2n}E\) is preserved by that inverse.
The claimed finite expression would consequently satisfy equation (20).

The nonzero cylinder \(c_n\) lies under \(E\).
Flipping its bit \(2n\) preserves the first run length \(n\) but destroys the required balanced right boundary.
It belongs to none of the \(c_k\), so
\(cx_{2n}c_n=0\) and \(x_{2n}cc_n=x_{2n}c_n\ne0\).
This is the required contradiction for every such finite expression, not merely for the particular sum defining \(V\).
Since this closure is star closed and contains \(r\), it also excludes every stated \(W\) with \(WrW^*=c\).
The proof uses the precise absence of \(S\) as a coefficient and does not exclude \(\mathcal D\).

### The actual copy, matrix inverses and descent

The SWAP followed by the site shift fixes site zero and moves the remaining sites along
\(\ldots,-2,-1,1,2,\ldots\).
This checks the relation for every site in the stated \(\iota\), including the crossing from \(-1\) to \(1\).
It proves that the site-zero matrix algebra commutes with the whole copied algebra.

Every \(U^m\) has original Fourier degree \(m\); hence trace preservation holds also for negative powers.
At degree zero, the removed site is independent in the product trace.
The resulting faithful trace representation gives the normal embedding and the faithful product-trace tensor identification.
The control site and copied sites generate every original finite tensor coefficient, and \(t=wU\) supplies the original height unitary.
Thus both identifications in equation (23) are onto the actual algebras claimed.

For the matrix-closure assertion, scalar inversions can first be implemented on diagonal matrices, with matrix units recovering each entry.
This gives the inclusion of matrices over the scalar closure into the scalar closure of the matrix algebra.
For the reverse inclusion, let \(X\) be an arbitrary invertible affiliated matrix with entries in the scalar closure.
The first diagonal entry \(a\) of \(X^*X\) is the sum of column squares.
If \(q\) is its kernel projection, positivity gives \(x_{i1}q=0\) for every row \(i\).
Then \(X(q,0,\ldots,0)^{\mathsf T}=0\), and invertibility of \(X\) forces \(q=0\).
This argument is valid in the affiliated star algebra and does not suppose its entries are bounded.

Thus \(a\) is an actual scalar unit.
The exact block factorization with this pivot makes the Schur complement a unit in the actual smaller matrix algebra.
Induction on matrix size and the block inverse formula give \((X^*X)^{-1}\) and \(X^{-1}\) with entries in the scalar closure.
This verifies the generalization of the C131 mechanism without importing its group-specific conclusions or assuming regularity of that closure.

The normal copied-algebra isomorphism extends to affiliated rings and reflects actual inverses.
Together with the verified matrix-closure assertion, equation (23) therefore gives equation (24).
For every \(z\in U(\mathcal M)\), the image \(\psi(z)\) is the identity-control diagonal matrix with copied affiliated entry.
Membership in equation (24) is entrywise membership in \(\psi(\mathcal D)\), which is equivalent to \(z\in\mathcal D\).
This proves descent for arbitrary unbounded \(z\), not just for \(p\).
Iteration inside the copy gives every fixed power-of-two control size.
The original target and its copy remain distinct designated objects; no conditional-expectation preservation of rationality is used.

## Source and remaining-scope boundaries

The AG17 attribution is reused from the prior actual original-source check in R301 and the exact passage in L85 v2.
That check covered the necessary statements, conventions and opening formula of Example 6.15 in arXiv:1410.8838v2, not the paper's complete structural proofs.
The endpoint calculation and all new interfaces above have direct local proofs.

C177's intrinsic nonmembership is an accepted exact project input; its periodic-specialization proof is not independently re-audited here.
C131's relevant Gram passage and MSY23 U004's affiliated and matrix-invertibility conventions were read; no new inspection of the MSY23 original is claimed.
No numerical experiments or proof-assistant verification were used.

The review establishes the entire present C379 statement, with its finite tracial model and specified subring.
It establishes no finite rational expression for \(V\), no membership decision for \(p,c,V\) in \(\mathcal D\), and no binary reverse-intersection theorem.
The proposed midpoint transition and its inverse are explicitly unconstructed and were not part of this proof review.
There is no torsion-free example or A0003 completion conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole argument](#whole-argument) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole argument](#whole-argument) | [C379 statement](../../claims/Yin_C_A0379_v1.md#statement) | All three assertions, exact ambient algebras, all parameters and affiliated elements, and stated exclusions and limits. |
| [Whole argument](#whole-argument) | [C379 argument](../../claims/Yin_C_A0379_v1.md#argument) | Complete local proof, all direct dependency interfaces and the declared source boundary. |
| [Whole argument](#whole-argument) | [Endpoint orientation](../../claims/Yin_C_A0379_v1.md#endpoint-orientation-and-rational-source) | Physical orientation, actual inverse gates, every finite-chain length and the cylinder identity. |
| [Whole argument](#whole-argument) | [Two-way recovery](../../claims/Yin_C_A0379_v1.md#two-way-endpoint-recovery) | Actual unit, both Gram weights and formulas, affiliated-module equality and both closure equivalences. |
| [Whole argument](#whole-argument) | [Finite-site transport](../../claims/Yin_C_A0379_v1.md#specified-finite-site-transport) | Exact flips, both support projections and strong convergence with adjoints. |
| [Whole argument](#whole-argument) | [Base-algebra exclusion](../../claims/Yin_C_A0379_v1.md#specified-transport-outside-the-base) | Commutator witness, finite matrix inverse closure and Fourier-coefficient exclusion from the algebraic crossed product. |
| [Whole argument](#whole-argument) | [Specified rational subring](../../claims/Yin_C_A0379_v1.md#height-free-rational-subring-exclusion) | Every finite expression in the specified generators, inverse-stable corner commutation and all stated transports \(W\). |
| [Whole argument](#whole-argument) | [Matrix self-similarity](../../claims/Yin_C_A0379_v1.md#actual-matrix-self-similarity-and-descent) | Actual SWAP embedding, product trace, onto identifications, unbounded matrix inverse closure, every affiliated \(z\), and finite iteration. |
| [Whole argument](#whole-argument) | [Unconstructed transition boundary](../../claims/Yin_C_A0379_v1.md#scope-and-the-unconstructed-transition) | Present conclusions versus the unconstructed transition and unchanged original-Task scope. |
| [Whole argument](#whole-argument) | [C177 selected input](../../claims/Yin_C_A0177_v1.md#decision-spectral-atoms) | Accepted rational contraction, cell spectral line, trace and intrinsic nonmembership only, with the current orientation and embedding checked. |
| [Whole argument](#whole-argument) | [C177 statement](../../claims/Yin_C_A0177_v1.md#statement) | Exact accepted binary hypotheses and conclusion used; no new full C177 review. |
| [Whole argument](#whole-argument) | [C177 cell diagonalization](../../claims/Yin_C_A0177_v1.md#the-edge-projection-on-one-cell) | Gradient convention and the balanced-cell line invoked by the new recovery argument. |
| [Whole argument](#whole-argument) | [C131 selected input](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Only the adopted scalar Gram and Schur mechanism, not the division-ring or finite-rank conclusions. |
| [Whole argument](#whole-argument) | [C131 Gram passage](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Actual scalar pivots and block inverse mechanism, independently checked in the general unbounded finite affiliated setting here. |
| [Whole argument](#whole-argument) | [Affiliated conventions](../literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs) | Accepted closed-operation and matrix-affiliated conventions; no new original-source audit. |
| [Whole argument](#whole-argument) | [Affiliated invertibility](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) | Accepted zero-kernel characterization of actual affiliated units at each finite matrix size. |
| [Whole argument](#whole-argument) | [L85 source passage](../../ledger/Yin_L_A0085_v2.md#ag17-polynomial-localization-boundary) | Exact AG17 edition, expression attribution and convention boundary reused at the prior inspection depth. |
| [Whole argument](#whole-argument) | [Earlier independent finding](Yin_R_A0301_v1.md#whole-argument) | Reuse only of the unchanged endpoint expression, actual binary inclusion and source-attribution checks; no coverage of C379's new interfaces inferred from it. |
