---
author: Yin
---

# Independent review of the finite differentiability threshold in C3069 v1

## Finding

At 2027-01-02T10:24 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of C3069 v1.
The reviewer had no part in developing the proof and received the fixed claim, the A0006 v2 contract and the specified mathematical inputs without development discussions, assessments or earlier findings.
The proof establishes all the stated conclusions.

### The circle and the derivative count

Since \(\sigma^m=I\) on \(A\), the average \(\Pi\) projects onto the fixed space and \(\Pi A\subseteq m^{-1}A\) is a lattice there.
The norm obstruction in C1389 applies to the lift \(s\), since a solution of \(m\Pi b=a\) would make \(b^{-1}s\) a torsion element with nonidentity image.
For \(J=\{1\}\) one coordinate outside \(m\mathbb Z\) suffices.
For squarefree \(m\), if \(a=p\Pi b\) for \(p\mid m\) prime and \(k=m/p\), the order-\(p\) norm for \(s^k\) has both \(ka\) and \(pa\) in its image.
Their integral combinations include \(a\), contradicting the same obstruction for \(s^k\).
Thus some integral functional on \(\Pi A\) takes \(a\) to a unit modulo \(m\), giving all the required residues at once.
The remaining proof uses only (2).

On the invariant complement \(W\), two equal transverse forms within one frequency would agree also on \(\lambda\), hence on all angles.
Distinct support elements therefore give a Vandermonde system on a separating direction, with derivative orders zero through \(n_{j,\nu}-1\).
When \(W=0\) each group is a singleton.
Independence of the frequencies within each \(j\) preserves the smallest transverse degree \(k\).
Each group contains at least \(k+1\) terms, so \(N\ge R(k+1)\ge R+k\).

### The determinant and the choice of branch

Moving a right coefficient past \(s^i\) in \(s^j P_j s^i\) gives \(s^{-i}P_j s^i\), and crossing index \(m\) contributes \(a\).
This yields (6) with the indicated sign of the action, also for bounded coefficients by the coset representation in C399 v4.
Vanishing on a neighborhood of the entire circle permits a transverse test at every \(t\).
If the first nonzero homogeneous Taylor term of \(f\) there had degree \(b<k\), the determinant at degree \(mb\) would be a product of nonzero diagonal polynomials.
Once those lower terms vanish, scaling \(y\) by a positive parameter and factoring its \(k\)-th power from each column gives (7) in the limit.
Continuity suffices for \(k=0\), and for \(k>0\) the expansion requires only \(k\) transverse derivatives.

Complexification preserves this polynomial identity.
In eigenvector coordinates each monomial acquires just a scalar phase under substitution.
If all selected exponents are at least \(\beta\) lexicographically, their sum equals \(m\beta\) only when every one equals \(\beta\).
This first rules out an earlier monomial of \(F_0\) by its nonzero diagonal product at a suitable \(t\), then extracts (8) since each column has a common nonzero phase.

The roots of \(z^m=e^{it\lambda(a)}\) give the branches in the claim.
All branches use subsets of the same \(R\) frequencies, distinct and nonintegral by (2).
Each branch has a surviving coefficient, so translation by \(2\pi\) changes it by linear independence.
After identical branches are merged, every difference has at most \(R\) terms and cannot have a zero jet through order \(R-1\).
On each interval between crossings continuity fixes the branch.
The mixed derivatives of \(f\) give \(c_0\) at least \(R-1\) continuous derivatives in \(t\), so the same branch continues across each crossing, including simultaneous ones.
There are finitely many crossings on each compact interval and none when \(R=1\), which includes \(N=1\).
This contradicts periodicity of \(c_0\) even if \(\lambda\) is nonprimitive.
The resulting invertibility somewhere in every neighborhood of the circle gives a nonempty open set by continuity.

### Sharpness and the moment assertions

The binomial has exactly \(N\) terms and the endpoint phases \(e^{\pm i\pi/m}\) give distinct leading coefficients of order \(N-1\) for every \(m\ge2\).
For \(N\ge2\) the function thus has precisely the asserted regularity.
The shift is unitary, so the displayed eigenvalues give the singular values by absolute value.
One eigenvalue vanishes throughout the open interval and all vanish at the seam.
For any \(q>0\) the remaining moment near the seam is bounded by a constant times the integral of \(1+|\log x|^q\) over small positive distances \(x\), which is finite.

In the smooth case the chain rule for linear substitutions costs at most an exponential in derivative order.
The finite Fourier terms and the product estimate of C3065 preserve the weight bound.
Right translations give the same diagonal trace in each coset, hence \(J_q(B)=mJ_q(X)\).
Under (3) the necessity direction of C3065 excludes variation of rank on sets of positive measure.
The open set therefore forces full rank almost everywhere and zero kernel.

Right cosets preserve the regular law on passing to \(\langle A,g\rangle\).
Finite quotient order gives the one-shift case above.
Infinite quotient order gives a semidirect product with generator \(t=g^{-1}\) and \(g^{-1}X=P+(g^{-1}fg)t\), with bounded left coefficients.
The nonzero Laurent polynomial has no flat zero by analyticity, so the power estimate of C3065 gives null zero set and finite logarithmic integral.
In C509 one has \(A_1=Y_1=P\), so \(1=r_1\le r\le1\) and (3) there gives (4) without any moment assumption.
Left multiplication by \(g^{-1}\) preserves the absolute value.

### Sources and limits

The fixed inputs below cover the cited uses.
C3066 provides context only.
No missing external input or attribution was identified in the new argument.
This review checks applicability of the upstream results without recertifying their full proofs.
The finite quotient implication assumes moment finiteness, and the sharpness example uses a general function on one coset.
Neither establishes the unrestricted integral matrix bounds or their failure in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3069 v1 statement](../../claims/Yin_C_A3069_v1.md#statement) | All hypotheses, quantifiers, endpoints, sharpness and moment conclusions. |
| [Finding](#finding) | [C3069 v1 argument](../../claims/Yin_C_A3069_v1.md#argument) | Whole proof including (1)–(8), the example and both quotient cases. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and comparison of scope only. |
| [Finding](#finding) | [C1389 v1](../../claims/Yin_C_A1389_v1.md#vanishing-off-the-identity) | Invariant functional and obstruction from torsion. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Bounded coset representation and summed trace. |
| [Finding](#finding) | [C3065 v1 criterion](../../claims/Yin_C_A3065_v1.md#variable-rank) | Derivative class, omitted-zero moment and necessary series convergence for varying rank. |
| [Finding](#finding) | [C3065 v1 estimates](../../claims/Yin_C_A3065_v1.md#maximal-minors-and-the-integral-criterion) | Product bound and nonflat scalar case. |
| [Finding](#finding) | [C509 v1](../../claims/Yin_C_A0509_v1.md#statement) | Bounded left coefficients, (1) and (3) at interval length one. |
| [Finding](#finding) | [C3066 v1](../../claims/Yin_C_A3066_v1.md#two-groups-with-the-same-abelian-subgroup) | Comparison with the Klein bottle scalar only. |
