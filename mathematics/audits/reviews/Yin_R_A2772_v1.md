---
author: Yin
---

# Independent review of the single output with unbounded rational path products

## Finding

At 2026-12-31T18:05 UTC I found the full statement of C2786 v1 supported by its argument at the indicated fixed inputs.
I worked as an isolated agent outside proof development, first reading the contract and candidate, then checking the selected mathematical passages below.
I received no prior findings or development discussion.
This review covers the use of the cited results, without reauditing their entire proofs or external sources.
The conclusion concerns one output with input over \(B_0\) and gives no completion finding for A0006 v2.

### Rank and addresses

The graph kernel difference works with complex coefficients for the rank example.
Both rectangular kernel dimensions are on the grid, since one can subtract the corresponding group-ring rank from the input size.
Matrix relative inverses in the regular closure can also be seen by projecting successively onto the parts of the columns orthogonal to the preceding span.
Each residual column \(b\) contributes \(b(b^*b)^\dagger b^*\).
Thus for a matrix \(X\) the final projection has the form \(XC\) over the closure, and multiplying \(C\) on the left by the initial projection obtained from \(X^*\) gives \(X^\dagger\).

For the full stack \(V\), the common right factor satisfies \(D V^*V D=D-D^2\).
The products are consequently bounded after multiplication by \(D\), and \(D^{-1}Z\) is still an affiliated input over the base subgroup.
Projection to the free product detects every reduced nonempty word in either list of conjugates, even for repeated labels.
The subgroup generated together with \(H\) is a direct product with product trace.
C883 therefore applies to the bounded off-identity pencil with zero constant term.
Its least maximizing projection \(E\) lies in the coefficient ring and the concatenated rank on \(E\) is \(\mathrm t E-\mathrm t K_*\).

Distinct first positions give a triangular submatrix whose rank dominates the sum of the diagonal ranks by projecting its image onto the first coordinate and iterating on the remaining block.
Each nonzero diagonal entry contributes at least \(1/d\).
Excluding the identity gives at most \(dn\) first positions.
Right invariance sends the first position \(w\) to \(wv\), and the resulting concatenation factors through \(s\) affiliated coordinates, giving at most \(ds\) translated positions.
The pair determines the address, including when its first position is the identity.
Splitting by cosets only decreases the common kernel, so every discarded coefficient kills \(K'\).

### One output at every accuracy

The cosets in C1574 separate the terms first by \(uv^{-1}\), then by \(\lambda\).
The target series converges in trace square norm because its squared component norms sum to \(\mathrm t p\).
For the increasing right cutoffs of \(\lvert D^{-1}Z\rvert\), each squared norm increases to the full value by normality, also for the difference with the target.
This justifies the countable identity even if the target is unbounded.
The same kernel cut \(q_0\) removes the low positive band for all discarded labels at a trace loss at most \(b_S(t)\).
Above \(t\), inversion costs at most \(1/t\).
The discarded stack has norm at most \(N\), so the triangle inequality for the direct sum gives the squared error in the claim.
The retained terms use \(\|\pi_\lambda p q_0\|_2^2\le\mathrm t\pi_\lambda\), with no commutation.

For every admissible triple this yields the same upper bound
\[
 b_S(e^{-a/2})+\min\{k,4N^2e^{-a}\}.
\]
The admissible sets shrink as \(a\) increases and always contain data with \(Z=0\) and \(p=0\), so \(\Theta\) is nonincreasing.
The integral of the first term is \(2L_-(S)\), and that of the second is at most \(k(1+\log^+(4N^2/k))\).
Monotonicity then controls each \(a\Theta(a)\).
This includes the empty stack and \(N=1\).

### Selection and integral tests

For nonzero \(S\), each rank increase in row selection costs at least \(1/d\).
The two integer coordinates in the letter selection of C1573 range from zero to \(dr(S)\) and \(dn\), respectively.
Keeping all \(n\) columns gives the stated letter count and leaves the common right factor intact.
Restriction to the selected rows decreases the Gram matrix without changing its support.
For letter selection, subharmonicity compares the regularized trace logarithm at zero to the average over the unit circle.
Rotating the omitted letters together makes that average equal to the original value, and the two nullities agree when removing the regularization.
Thus \(J(S)\le n\log N\) gives the first inequality in (3), including infinite negative integral.

The final supports of \(X\) and \(XR\) agree for an affiliated unit \(R\).
Inserting \(XX^\dagger\) on the right of \((XR)^\dagger\) therefore leaves it unchanged and gives the inverse formula in the claim.
The product bound for \(J\) charges \(J(D^{-1})=c\) on removing \(D\), and charges \(J(R_0)=0\) in the reverse comparison with \(S_0R_0\).
This avoids subtracting two infinite integrals.

Each selected row and letter determines at most one original product, since \(w,v\) determine \(u\).
After the second normalization C1577 uses bounded entries with trivial action, vanishing nonidentity word expectations and rank differences in \(d^{-1}\mathbb Z\).
Its infinite cutoff applies with \(\delta=1/d\) and only finitely many formal matrix shapes.
The resulting expressions involve boundedly many copies of paths independently of \(N\).
In the graph of a relative inverse the first equation enforces initial support and the second projects the prescribed value onto the final support.
Auxiliary kernels are allowed in C516.
Composition concatenates fixed systems, with reversed adjoint systems for adjoints.
Only boundedly many duplications occur outside the chains.
Clearing denominators locally and adjoining the output selector therefore costs \(O(l)\) rows, columns and nonzero entries of bounded coefficient sum each.
Zero padding preserves the positive singular counts.
Under the sign on \(H\), the sum of squared coefficients bounds each negative integral by \(O(l)\) with the summed trace.

### Positive term and scope

At each factor the high projection applied to the preceding restricted product has rank at most the high trace of that factor.
On its kernel within the preceding subspace the next product remains bounded and its norm grows by a factor at most \(e^z\).
Intersecting over paths loses at most \(Nl A_1e^{-\alpha z}\) in trace.
Beyond height \(\frac12\log N\) the resulting contribution to \(J(V)\) is at most \(nl(1+\log^+(Nl A_1/n))/\alpha\).
For a torsion-free abelian subgroup of bounded index the input selector in C516 gives threshold \((1+e^{2z})^{-1/2}\le e^{-z}\) in a fixed integral template, as required for the uniform power estimate.

In the common matrix representation the integrated positive logarithm of each factor norm is bounded by \(bJ\) by normalization of the fiber trace.
Summing the choices at each position yields \(J(V)\le n(\frac12\log N+lb^3)\).
Both estimates pass to \(c\) by the displayed scalar logarithm inequality.
With the dimensions, denominator, formats and additional parameters fixed, the exceptional labels have uniformly bounded cardinality.
The stated spread and accuracy then force \(\epsilon P\Theta(\epsilon P)\ge\epsilon^2 P^\eta/2\) eventually, contradicting the polylogarithmic upper bound under the sign and either positive estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2786 statement](../../claims/Yin_C_A2786_v1.md#statement) | Entire statement, quantifiers, constants, sufficient conditions and example. |
| [Finding](#finding) | [C2786 argument](../../claims/Yin_C_A2786_v1.md#argument) | Entire proof and the applications of the selected inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zeros and scope of the restricted conclusion only. |
| [Finding](#finding) | [C1574 statement](../../claims/Yin_C_A1574_v1.md#statement) | Single output, subgroup and coset setup. |
| [Finding](#finding) | [C1574 cosets](../../claims/Yin_C_A1574_v1.md#cosets) | Equation (7) and right truncation for the squared norms. |
| [Finding](#finding) | [C1572 coefficient space](../../claims/Yin_C_A1572_v1.md#recovering-the-coefficient-space) | Equations (5) and (6) for the finite list. |
| [Finding](#finding) | [C1572 counting](../../claims/Yin_C_A1572_v1.md#counting-by-positions) | Ordered triangular rank argument. |
| [Finding](#finding) | [C883 statement](../../claims/Yin_C_A0883_v1.md#statement) | Free Haar rank formula and least projection over the coefficient ring. |
| [Finding](#finding) | [C1573 statement](../../claims/Yin_C_A1573_v1.md#statement) | Selection with all columns retained. |
| [Finding](#finding) | [C1573 argument](../../claims/Yin_C_A1573_v1.md#argument) | Finite row and letter selection and signed logarithm comparison. |
| [Finding](#finding) | [C1312 product estimate](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) | Subadditivity of the positive integral after (4). |
| [Finding](#finding) | [C1577 statement](../../claims/Yin_C_A1577_v1.md#statement) | Trivial action, rank gap and (3) at infinite cutoff. |
| [Finding](#finding) | [C516 graph tests](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Both spectral bounds of (1). |
| [Finding](#finding) | [C516 graph equations](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Equation (3), relative inverses and coordinate selectors. |
| [Finding](#finding) | [C1362 kernel difference](../../claims/Yin_C_A1362_v1.md#integral-matrices-for-the-kernels-and-the-positive-tails) | Equation (6) with complex coefficients for the rank example. |
| [Finding](#finding) | [C1362 uniform powers](../../claims/Yin_C_A1362_v1.md#uniform-powers-for-abelian-groups-and-bounded-indices) | Small positive singular counts of fixed integral templates. |
