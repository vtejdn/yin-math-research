---
author: Yin
---

# Independent review of the scalar Cauchy–Schwarz criterion for Bloch probes

## Finding

At `2026-12-29T16:10` UTC I completed an initial independent review of the entire statement and argument of [C2376 v1](../../claims/Yin_C_A2376_v1.md#statement).
The inspected working copy had blob ID `346581511dcb718c7ca1e9bafb2d697a660d25d1` at creation head `fa5036c3c0824e1185511ee4722cd208cd0434ca`.
I worked in a separate agent context outside proof development, with the fixed claim, the contract and the necessary mathematical inputs.
I received no prior verdict on C2376, proposer discussion or defense.
I first checked the dependency arguments, then consulted the source coverage in [R1235 v2](Yin_R_A1235_v2.md#finding) and [R2326](Yin_R_A2326_v1.md#finding).

**Verdict.** The proof establishes the three-condition characterization, both arrow tests, reassembly for the homomorphism arrows and the sharpness assertion.
The result concerns the nonzero unital complex \(C^*\)-algebra specialization in criterion 3 of A0009 v6.
The rest of the contract and completion of the Task lie outside this finding.

### The envelope and the tensor test

In C1281 v2, pointwise convergence of probes gives convergence of the matrix entries by the Pauli formula.
Conversely the trace pairings give convergence on every affine coordinate, which determines the topology on the compact set \(K\).
The closed fibres in (1) are nonempty by the constants and compact by Proposition 2.
In [C2374](../../claims/Yin_C_A2374_v1.md#argument) the compression containing the first vector and its image gives concavity of the upper semicontinuous maximum.
Unitary conjugation tests all columns, and separation of the truncated hypograph gives equality with the least majorant whenever it exists.
For the converse a continuous affine maximum is itself that majorant.
I also checked the passage to sesquilinearity.
The norming-point identity gives \(W(a)(x)=W(b)(x)\) at every \(x\) norming \(a-b\).
The growth bound gives a two-sided flow, and compactness controls the derivative at approximate maximizers without a metrizability assumption on \(K\).
Reflection then forces preservation of midpoints, and evenness makes the field constant.
Separate real and imaginary second differences give the mixed bilinear term and hence the stated complex polarization.

For a candidate affine probe, testing at vector states gives positivity on pointwise nonnegative functions.
Conjugate linearity in \(a,v\) separately and linearity in \(b,w\) separately make (3) well defined over \(\mathbb C\).
On \(a\otimes e_1,b\otimes e_2\) the diagonals are nonnegative and (2) is the determinant condition, including when a diagonal vanishes.
Every tensor is a sum of two such terms.
Testing \(\sum_i a_i\otimes v_i\) gives all block Gram tests, and the two-function test alone contains the indicated principal minor.
No product of three functions occurs here.
In the forward direction Theorem 1 of C1281 v2 identifies \(Q(\widehat a)\) with \(\widehat{a^*a}\) and supplies exactly these two-function tests.

### Contact, the norm and states

At fixed \(x,a\) the same maximizing probe works against **every** \(b\).
The cross terms in the squared seminorm of \(a\otimes e_1-1\otimes u\) each contribute \(-\|u\|^2\).
Orthogonality gives the column identity in (4), and replacing \(b\) by \(b^*\) before taking adjoints gives its row identity.
Applying them successively to each bracketing gives (5) with no assumption of associativity.
For fixed \(b\) the associator with outside entries \(c^*,a\) is sesquilinear in \(c,a\).
The zero diagonal gives both the sum and the difference of the two cross terms by expansion at \(c+a\) and \(c+\mathrm i a\).
This works without any symmetry of the associator.

Only now may one replace \(Q(b\star a)\) by \(a^*\star(Q(b)\star a)\).
Using (5) with \(Q(b)\) in the middle makes the null space a left ideal and bounds each left action by \(\|b\|_{\mathcal G}\).
The adjoint acts by \(b^*\), and testing the class of \(1\) in each separate summand gives the reverse norm bound for the direct sum over all \(x\in K\).
This proves submultiplicativity before any use of \(C^*\) functional calculus.
Completeness follows from (14).
For pointwise \(0\le h\le1\), both \(h\) and \(1-h\) have probe norm at most one, so the selfadjoint norm criterion gives positivity.
After scaling, every state therefore takes each real function into its range on \(K\).
A strict separator of a state from the compact convex evaluation image would violate this fact on a single real function, since the finite coordinate test combines into a selfadjoint element.

### Saturation, arrows and sharpness

Fix the original \(Q,H\) when testing an additional probe.
Decomposing \(D^*D\) into the Gram matrices of the rows of \(D\) in each size now converts Gram positivity into complete positivity.
For \(d:=(\|b\|_{\mathcal G}^2 1-b^*\star b)^{1/2}\), the squared seminorm after left multiplication by \(d\) equals \(\|b\|_{\mathcal G}^2\) times the original squared seminorm minus that after multiplication by \(b\).
This proves bounded descent in the tensor dilation, and unitality makes the two embedded vectors orthonormal.

For \(x(a)=0\) and \(x(Q(a))=1\), the vectors \(e_1,\Phi(a)e_1\) form an orthonormal basis at contact.
The two off-diagonal entries follow separately from (4) and the bottom diagonal from (5).
Thus the cyclic compression is already a unitary conjugate of a given probe.
Norm approximation after removing the component along \(v\) preserves the desired limit, giving pointwise convergence of the compressed probes.
The cyclic subspace reduces the representation because it is invariant under the adjoints as well.
Hence the two diagonal weights recover the cross entries with factor \(\|w_0\|\) and the last diagonal with weights \(\|w_0\|^2,\|w_1\|^2\) summing to one.
The constant substitutions work when either component vanishes, including a one-dimensional cyclic subspace.

This proves both directions of the membership criterion using (13) in C1281 v2.
In Theorem 2 the probe-preserving map tests positivity at size two by compressing a faithful representation to a plane containing both test vectors, doubling the representation if needed.
Preservation of \(Q\) gives multiplicativity by complex polarization in the indicated order, and a unital \(*\)-homomorphism preserves all squares.
In C2357 the first two normalized sets give exactly the states and these size-two probes with the unnormalized trace pairing.
Evaluation therefore returns the same product and involution and is isometric at every matrix size.
Dualizing it preserves the comparison and polar sets, and precomposition gives naturality for the stated arrows.

For Proposition 3, part 2(c), the Schwarz family retains the envelope since it contains the full family and every extra map satisfies the operator Schwarz bound.
For the displayed transpose mixture the Schwarz defect on the traceless part \(B\) is positive since \((BB^*)^{\mathsf T}\le\operatorname{Tr}_2(B^*B)I_2\).
Taking \(a:=E_{12}\) and \(b:=E_{11}\) gives \(H(a,b)=E_{21}\), so (2) would require \(1/4\le1/16\).

### Sources and local corrections in the dependency

I verified the applicable statements in Conway, second edition, and the attribution to Paulsen, Theorem 4.1, pp. 43–45.
The latter construction uses the opposite inner-product convention and agrees with (3) after interchanging arguments.
The proof gives the cyclic norm bound directly before \(V\) is known to be a \(C^*\)-algebra and proves the needed dilation locally afterward.
No independent audit of the textbook proofs is claimed.

Two local corrections concern [C1281 v2](../../claims/Yin_C_A1281_v2.md#argument), inspected at blob `8eea23aeee3676638210fb68d3ad376a4944a752`.
At the end of the proof of Proposition 2 the bound for a single probe is \(\|\gamma^\#(Q(f))\|\le\|Q(f)\|_\infty\), with equality guaranteed only after maximizing over probes.
A constant probe at a zero of a nonzero \(Q(f)\) shows why equality for each probe would be too strong.
Clause 1 gives exactly the inequality used in C2376 and suffices unchanged for (18).
In the proof of Theorem 1 the printed Conway locators for VIII.5.11–12 and VIII.5.15–16 should be respectively p. 250 and pp. 252–253, with VIII.5.15 on p. 252.
The cited results supply the required assertions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2376_v1.md#statement) | All hypotheses and conclusions, including further probes, both arrow tests, reassembly and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2376_v1.md#argument) | Whole proof, from the maximum and Gram conditions through both compression cases and the counterexample. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 3 at the Bloch specialization only. |
| [Finding](#finding) | [C2374](../../claims/Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Fibre criterion, flow argument and polarization at blob `55c0c51f606f40439bdd6918347f67271af750e2`. |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Lemma 1, Definition 1, Proposition 2, Theorem 1 part 1, Theorem 2 and Proposition 3 part 2(c) at the uses above. |
| [Finding](#finding) | [C2357](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Tensor dilation, normalized levels one and two, reduction and natural reassembly for homomorphisms. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | I.1.4, I §6, IV.3.9, V.1.3, VIII.3.5–6, VIII.5.11–12 and VIII.5.14–17 for null vectors, direct sums, separation, order, roots and state representations. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Theorem 4.1, printed pp. 43–45, PDF pp. 57–59, for Stinespring dilation and its unital compression. |
