---
author: Yin
---

# Sums of translates on cubic covers

## Finding

On 2027-01-02T07:30 UTC an isolated agent for Yin independently checked the full statement and argument of C3046 v1.
The reviewer had no part in development and received the fixed mathematics, the A0006 v2 contract and the upstream inputs identified below, without proposer discussion, assessments or prior reviews.
The argument establishes (1)–(3) and the inherited conclusions with the stated changes of bounds.
There is a local cross-reference slip in the inspected text.
The passage to right cosets after the projection estimate proves (4), although the sentence names (2).
The subsequent use of (4) and the proof of (2) at the end are correct.

### The two averages

For either choice of \(t\), the conjugate \(u=h^{-1}th\) and \(t\) are free under the stated exclusion, including after simultaneously inverting both generators.
In a reduced product in the proposed generators \(u^{-\ell}t^\ell\), sign changes merge powers with unequal indices, and consecutive mergers use opposite ends of the intervening word.
The surviving syllables alternate and none vanishes.
On each right coset of this free subgroup the noncancelling parts of the left translations have orthogonal output ranges, while the cancelling parts have orthogonal input projections.
Each sum costs at most \(\sqrt L\) by the same norm argument as in C2009.
Removing the common left unitary and dividing by \(L\) gives (4), also on direct sums.

The cross terms between distinct classes use \(r_Cr_{C'}^{-1}\) outside the cyclic subgroup.
Thus each average retains a fraction at least \(1-2(m-1)/\sqrt L\ge 1/2\) of the squared class norms.
The two partitions give a forest since the successive nonidentity quotients around any cycle telescope in reverse order, contradicting freeness of \(a,b\), even for a double edge.
Summing signed vertex values on one side of a cut recovers the edge value, so Cauchy–Schwarz costs at most \(m+1\) per edge.
The resulting constant \(1/(2m(m+1))\) suffices for (1), including \(m=1\).
This uses no relation or order condition on the distinct translates.

### Graph, changes and trace

The even number \(r=4L+2\) of pairs gives positive sign and ordered transport \(a^Lb^Lb^{-L}a^{-L}w=w\).
Each entry of the triangular inverse is zero or a signed group element.
Consequently the displayed factorization with \(A=-X(D')^{-1}W\) has the claimed \(O(r)\) bounds in both directions, and its changes remain invertible over every prime field.
Every added path lifts the original transport, and the connected attached blocks are reached from those paths.
Each attachment fills one available incidence at each end, leaving degrees two or three, also at the end of a chain.

For the variant of C2930 displayed in C2956, subtraction of row four from row three and the odd row permutation to order \(3,5,1,2,4\) give diagonal determinants \(-(2+a)\) and \(2+a\).
The first cofactor vanishes since the forced entries leave equal rows.
This proves \(S D_*^{-1}S=0\), so the inverse involves at most one intervening attachment.
The bounds and finite approximations are therefore uniform in \(d\).
The determinant stays nonzero even in characteristic two and acts injectively on finite vectors along the infinite cyclic orbits, as does its adjoint.
Block triangularity passes both finite-vector tests to the enlarged graph.

The input to C2956 has size \(n''=n+(1+5d)re\), and \(2n\le e\le3n\) gives both the asserted size bound and \(n''\ge(1+d)n'\).
For fixed \(g,M,d\) the incidence and label lists suffice to construct the graph independently of the translates.
The unchanged C2956 construction now supplies the girth, connectivity, cubic simplicity, norm and pair gaps, and all selection conclusions uniformly, including the unconditional finite-column tests for selections.
For the full matrix the finite-column implication retains its original hypotheses.
Only one long-path factor per side costs \(O(M^2)\).
The fixed number of products multiplies term counts and requires only an additive \(O_g(1+\log M)\) increase in the approximation parameter, preserving an absolute polynomial degree.

Stopping before the long-path elimination leaves changes with inverse bounds depending only on \(g\).
The inverse image of the identity summand has trace dimension \(p-n'\) by polar decomposition and a uniform positive lower norm bound for the operator.
For \(c_g\) strictly below that bound, its intersection with the spectral subspace for \([0,c_g]\) is zero, so the latter has trace at most \(n'\) by the dimension inequality.
This also applies after taking adjoints and proves (3), including possible kernels and \(d=0\).

### The sum constraint

The final Schur complement acts by \(-A_1F\) or \(-F^*A_1^*\).
In the adjoint case the invertible factor comes off on the left.
In the forward case the old input is already multiplied by \(F\) when the zero-return blocks, twelve-pair paths and attached chains are eliminated.
Each private inverse controls its variables by the retained input and residual, and subtracting the private residual multiplied by the attachment and inverse controls the Schur residual.
The bounds are uniform through these steps, with the long paths retained.
For each retained column the chosen private output equals \(-F x\) up to its own bounded residual error because the incoming label is the identity.
Distinct blocks and the same choices for all \(i\) give squared error at most \(C_g m\sum_i\epsilon_i^2\) after summation with \(s_i^{-1}\).
The actual selected coordinates sum to zero under these translations, proving (6) without commuting \(F\) past a translate.
The adjoint restriction preserves the constraint exactly.

At adjoint column \(j+1\), left multiplication by \(w_j\) gives the forward recurrence through \(j=2L\) because the extra pair has \(u_{2L+1}=1\).
The center at \(L+1\) therefore gives signed powers of \(a\) to the left and \(b^{-1}\) to the right in either orientation.
For a fixed distance the disjoint path residuals cost at most \(L\) in squared norm and summing the errors over translates costs \(m\).
Using (6) for the actual variables and averaging before applying (1) gives the factor \(O_g(M^2mL)=O_g(M^5)\) in (7).
Propagation to all internal variables and the column endpoint, or the row endpoint for the adjoint, costs \(O_g((r+1)M^5+(r+1)^2)=O_g(M^7)\) in total.
Every old input occurs, and (6) recovers the full input, proving (2) simultaneously for all the prescribed lists without injectivity.

The cited project inputs match their uses.
C2009 supplies the comparison of norms only, and the variant calculation from C2930 is verified above.
The construction and estimates of C2956 were checked for applicability as supplied, without a new audit of its underlying sources.
No further substantive external input was needed for the new deductions.
This finding concerns the intermediate cover estimates only and leaves the individual and uniform determinant questions of A0006 v2 outside its conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3046 v1 statement](../../claims/Yin_C_A3046_v1.md#statement) | All hypotheses, uniformities, inherited properties and estimates (1)–(3). |
| [Finding](#finding) | [C3046 v1 argument](../../claims/Yin_C_A3046_v1.md#argument) | Whole proof in both orientations, including the construction, powers of M and source interfaces. |
| [Finding](#finding) | [C2956 v1 statement](../../claims/Yin_C_A2956_v1.md#statement) | Group and graph hypotheses, changes, finite tests, pair and selection conclusions. |
| [Finding](#finding) | [C2956 v1 argument](../../claims/Yin_C_A2956_v1.md#argument) | Path and port conventions, private blocks, approximation, elimination and scope of uniform bounds. |
| [Finding](#finding) | [C2009 v1 comparison](../../claims/Yin_C_A2009_v1.md#direct-products-and-the-remaining-obstruction) | Orthogonal inputs and outputs in the averaging estimate. |
| [Finding](#finding) | [C2930 v1 variant](../../claims/Yin_C_A2930_v1.md#degree-completion-at-every-prime) | Determinant and first cofactor for the modified five by five block. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace normalization only. |
