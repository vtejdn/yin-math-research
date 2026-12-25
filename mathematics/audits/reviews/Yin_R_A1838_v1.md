---
author: Yin
---

# Independent review of the determinant and quadratic concentration for two partial permutations

## Finding

At 2026-12-25T05:35 UTC I found the full [C1875 v1 proposal](../../claims/Yin_C_A1875_v1.md#decision-initial) of 2026-12-25T05:33 UTC correct, including the two kernel factors and the estimate without a gap.
I worked as an isolated agent for Yin with no role in developing the proof.
I read the fixed statement and argument and the invoked mathematics, formed my findings and then checked the relevant prerequisite reviews.
I received no development discussion, defense or earlier review of this proposal.
This finding covers the stated family and its perturbation bounds only.

### Paths and cycles

For each starting coordinate a fixed word in the partial permutations follows at most one walk, so a nonempty walk cannot cancel.
Diagonal unitary conjugation clears the path labels.
For a path on \(m\) vertices the endpoint conditions \(u_0=0\) and \(u_{m+1}=u_m\) give the \(m\) distinct frequencies in the argument, including the single singular value \(1\) for \(m=1\).
The first chord bound gives \(3/(2m+1)\ge1/m\), and for \(j\ge2\) the second bound reduces to \((2m-1)j\ge2m\).
These bounds give the stated count even at equality.

The cycle calculation of C1873 uses only the signed permutation on the cycle.
Its normalized moments for finite return order \(d\) of the underlying group element vanish off multiples of \(md\) and equal \(\sigma^{dq}\) at \(mdq\).
Restoring mass \(m\) gives weight \(1/d\) per root.
The product of distances from \(1\) with zero omitted is \(md\) for \(\sigma^d=1\) and \(2\) otherwise.
Only the first case contributes a kernel, with the indicated rational average of \(md\) powers.
Infinite order gives the Haar law with finite logarithmic integral zero by the [radial estimate in C1491 v2](../../claims/Yin_C_A1491_v2.md#extreme-products).
The punctured cycle count scales to \(mh\), so summing over paths and cycles gives the bound \(Nh\).
Path blocks are invertible and cycle blocks normal, proving equality of the two kernels of \(B\).

### Kernel factors

Right multiplication of \(T_1\) by \(I+Q\) gives \(I-P-PQ\), hence (3).
On cycle coordinates \(A\), the map \(Q\) is isometric onto the coordinates \(D\), disjoint from \(A\) since \(P\) carries \(D\) onto \(A\) and \(P^2=0\).
It follows that \(P^*e=Qe\) and \(Se=(I+Q)e/\sqrt2=(I+P^*)e/\sqrt2\) is an isometry onto both kernels by (3) and its adjoint.
Thus \(f=SeS^*\) has trace \(\nu\) and rational group ring entries.
The relation \(Q^3=0\) forces \(Q^2\) to vanish on \(D\) and excludes endpoints of \(Q^2A\) in \(A\).
Uniqueness of predecessors excludes endpoints in \(D\), giving the zero compression.

The complementary map defining \(S\) has inverse \((I-e)(I+Q)^{-1}(I-f)\) between the indicated spaces since \(I+Q\) maps \(\ker B\) onto \(\ker T_1\).
Its polar part therefore completes the isometry without any assumption that the algebra is a factor.
For \(L=S^*(I+P)^{-1}\) and \(R=(I+Q)^{-1}S\) one has \(L^*e=Re=e/\sqrt2\).
Both full logarithms vanish by unitary invariance and triangularity along the nilpotent paths.
Each first block contributes \(-\nu\log(2)/2\) in the summed trace, leaving \(+\nu\log(2)/2\) on each complementary block.
The only possibly nonzero block of \(LBR\) is \(L_{22}B_{22}R_{22}\).
Here \(B_{22}\) is injective with finite logarithm by the component calculation, so ordinary multiplicativity on this corner gives the omitted logarithm in (1), including the empty kernel case.
For a torsion-free group the only finite order is \(d=1\), giving exactly the two stated cycle contributions.

### Spectral estimates

The outside factors in (3) have norms at most two and preserve nullity.
Comparing the traces strictly above \(4h\) and \(h\) gives \(F_{T_1}(h)\le F_B(4h)\).
Since \(\|T_t-T_1\|\le\varepsilon\), the upper estimate follows from \(F_{T_t}(h)\le F_{T_1}(h+\varepsilon)\), also when \(Q^2=0\).

For \(\varepsilon>0\) the map \(1_{(0,s]}(|T_1^*|)Q^2 f\) has trace rank at most \(4Ns\) by polar decomposition and (1).
On its kernel inside \(f\), the zero compression removes the remaining output atom at zero.
Consequently \(T_1GQ^2\xi=Q^2\xi\) and \(GQ^2\xi\perp\ker T_1\).
The graph map is bounded below by one, has closed range of the original trace dimension and cancels the entire linear term for complex \(t\).
The residual norm is at most \(\varepsilon^2\|\xi\|/s=h\|\xi\|\).
Every nonzero vector \(v\) supported strictly above \(h\) for \(|T_t|\) satisfies \(\|T_t v\|>h\|v\|\), so projection of the graph onto the spectral subspace for \([0,h]\) is injective.
Polar decomposition gives the claimed dimension inequality.
With a gap the inverse on all of \(I-f\) includes the spectral endpoint \(c\), and \(\varepsilon=0\) follows directly from the kernel identity.

### Source coverage

I checked the cited interfaces against [R1836](Yin_R_A1836_v1.md#finding), [R456](Yin_R_A0456_v1.md#logarithms-and-the-polynomial-inequality) and [R1830](Yin_R_A1830_v1.md#finding) at the scopes below.
The [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) and its [bounded corner formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) cover the ordinary determinant with the trace scaled back from a state on each nonempty corner.
I relied on the recorded source inspection without a new audit of the original article.
The [C1723 comparison](../../claims/Yin_C_A1723_v1.md#statement) concerns the two nilpotence orders only.
I found no unresolved source issue in the invoked steps.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A1875_v1.md#decision-initial) | Fixed proposal of 2026-12-25T05:33 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1875_v1.md#statement) | All group and matrix hypotheses, both kernels, rationality, (1), torsion-free contributions, (2) and the gap case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1875_v1.md#argument) | Whole proof including path endpoints, finite and infinite returns, both triangular factors and the cutoff correction. |
| [Finding](#finding) | [C1873](../../claims/Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) | Cycle moments, rational fixed projections, punctured counts and Haar logarithm on each signed permutation block. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity and triangular factors in finite corners with restricted summed trace. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular value comparisons for bounded products and norm perturbations at inclusive lower thresholds. |
