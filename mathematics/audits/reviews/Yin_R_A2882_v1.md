---
author: Yin
---
# Finite index in the shear quotients and separation of the label tests

## Finding

At 2027-01-01T08:06 UTC, an isolated agent for Yin independently checked the full statement and argument of C2893 v1.
The reviewer had no role in developing the proof and received the fixed claim, the Task contract and the mathematical inputs listed below, without earlier review findings, assessments or development discussion.
The argument establishes both index bounds with their stated quantifiers and the torsion-free separation example.

### A single component and entry

The real line through \(Pe_s\) cannot be invariant under \(\varepsilon T\), since the square on it is \(1-\lambda<0\).
Thus the nonzero off-diagonal column in C2892 selects a component \(X\) for which every support label satisfies its character restrictions.
Transposition after augmentation gives one \(j\ne s\) and a nonzero coefficient sum in the specified entry for \(X^*\), before choosing \(I\).
Commutation passes to \(X^*\) since \(C'\) is selfadjoint.
For \(j\le15\), the tensor and pair groups in \(K_j\) give the identity augmentations of \(R\) and the upper input on the point mass.
Only the shear letter at \(j\) can then contribute, and it fixes that mass.
For \(j>15\) the lower input uses the groups of \(N\) or identity coordinates.
In both cases the adjoint shear fixes the vector because \(j\ne s\).
The resulting eigenvector equation descends by equivariant summation of finite columns, preserving the coefficient sum even when distinct labels coalesce.

### Arithmetic and the orbit

Since \((Z-I)^2=0\), the shear \(Z\) has bounded inverse \(2I-Z\) and \(H=Z^*Z\) is strictly positive.
When precisely \(0,0'\) survive, projection onto the \(\lambda\)-eigenspace of the constant factor gives \(HP^*Y=P^*Y\) directly.
For \(I=\{0\}\) and \(I=\{0'\}\) the determinants are \((1-2\lambda)(t-1)\) and \((1-\lambda)(t-1)\), respectively.
For the four rows of (3), expanding the determinant and dividing by \(t-1\) gives the displayed polynomials with respective multipliers \(1-\lambda,1,1-\lambda,1\).
The adjugate applies because all entries are polynomials in one operator.

Each nonzero half annihilated by the determinant generates a finite-dimensional invariant subspace with a common finite support.
Compression to that support retains its eigenvalues and has a monic integral characteristic polynomial with strictly positive roots.
In the first three rows the conjugated factor has no positive root.
For the cubic the two summands in the argument are positive from \(2\) onward, and from \(1/2\) onward after conjugation.
In the compositum with \(\mathbb Q(\sqrt5)\) the two embeddings of the quadratic field have equal numbers of extensions.
The product of all images of a candidate root is therefore strictly between zero and one, impossible for an algebraic integer.
This proves the required fixed-vector identity in every case.

The upper row gives \(Wv=0\), so the lower row gives \(W^*u=0\).
Every generator fixes \(u\), including when the quotient has extra relations.
A nonzero site has a full orbit in the image of \(\Sigma\), proving (2) by the stabilizer formula with \(x_I\) over that site.
Write \(x_I=cg^{-1}d\) with \(c,d\in E\).
Replacing \(K_j\) by \(E\) then gives the conjugate by \(\rho_I(c)\) of the subgroup in (1).
Thus \(g,j,\Sigma\) are common to all seven quotients, while \(x_I\) can vary.

### Separation

Killing the amalgamated tensor groups and the lower groups leaves the two independent shear lists and both free pairs as a retract, even for coincident tensor markings.
For \(A\), the intervening exponent \(i'-i+2k\) vanishes only for equal positions and no intervening power, excluded in a reduced product.
For \(B\), unequal consecutive conjugating exponents likewise separate the powers of \(c\).
The indicated right multiplications are invertible basis changes, so both lists freely generate groups of rank \(2(m-1)+4\).
With \(xAx^{-1}=B\), normal form gives \(L_x=B\).
Left characters there see only the four pair coordinates, whereas right characters give twice the freely chosen shear values on the first \(2(m-1)\) coordinates and vanish on the last four.
This gives both quotient dimensions and zero matched shear directions.
Since \(A\le K_s\), the subgroup \(E\cap xK_sx^{-1}\) contains every pair, giving the singleton indices and the point mass fixed by the walk.

The tree argument for torsion-freeness and the first-edge containment in C2892 apply independently of its later character-dimension bound.
Malnormality of \(E\) in \(G_0\) forces each nontrivial outside intersection into an \(E\)-conjugate of an associated subgroup.
In the free quotient for \(I=\{1\}\), \(B\) dies and \(A\) lies in the normal closure of the generator squares.
The quotient by this closure is infinite by alternating two distinct involutions in the free product.
Thus every outside label fails (1), while C2892 excludes every inside label.

### Sources and limits

The cited fixed inputs supply the required interfaces, including the recorded DW13 normal-form statement in C377 v3 for the specified isomorphism of embedded subgroups.
I found no missing substantive source for the new argument.
I used those upstream results as given and did not re-audit their underlying sources or proofs.
The example separates necessary conditions on proposed labels and excludes predecessors in the constructed extension.
It leaves the general predecessor problem and both torsion-free determinant questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2893 v1 statement](../../claims/Yin_C_A2893_v1.md#statement) | All quantifiers, both bounds and the separation example. |
| [Finding](#finding) | [C2893 v1 argument](../../claims/Yin_C_A2893_v1.md#argument) | Whole proof and direct input applications. |
| [Finding](#finding) | [C2532 v2 statement](../../claims/Yin_C_A2532_v2.md#statement) | Real predecessor and placement hypotheses. |
| [Finding](#finding) | [C2532 v2 argument](../../claims/Yin_C_A2532_v2.md#argument) | Input blocks, shear rows, augmentations and conjugation by \(U\). |
| [Finding](#finding) | [C2889 v1 statement](../../claims/Yin_C_A2889_v1.md#statement) | Quotient conventions, \(K_j\) for lower positions and singleton tests. |
| [Finding](#finding) | [C2889 v1 argument](../../claims/Yin_C_A2889_v1.md#argument) | Fixed columns, fiber sums and stabilizers. |
| [Finding](#finding) | [C2892 v1 statement](../../claims/Yin_C_A2892_v1.md#statement) | Character restrictions and base group \(G_0\). |
| [Finding](#finding) | [C2892 v1 argument](../../claims/Yin_C_A2892_v1.md#argument) | Common component, character dimensions, malnormality and tree arguments. |
| [Finding](#finding) | [C377 v3 normal-form source](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Applicability of the recorded HNN normal form. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope comparison only. |
