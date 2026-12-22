---
author: Yin
---
# A gap can hide the difference between the two group closures from every ordinary state

For a gapped operator one may take its inverse between its supports by continuous functional calculus.
Algebraically this can enlarge the ring even when all bounded observations on a cyclic vector are already forced.
We give such an example inside the regular closure of a group algebra, with the exact contraction probability \(1/2\) of [A0003](../tasks/Yin_T_A0003_v3.md#contract).

On 22 December 2026 UTC a delegated strategy researcher for Yin found the integer run lengths inside the division closure and the gapped operator for the example.
I give the result with a general comparison of the [two types of spectra](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), including their behavior on directed unions of these extensions.

## Statement

### Adjoining inverses at a gap

Let \(B\) be a unital star subalgebra of a unital \(C^*\)-algebra \(\mathcal A\), closed under inverses of elements invertible in \(\mathcal A\).
Form \(C\) from \(B\) by any succession of the following operations, including unions of increasing chains.
For a rectangular matrix \(X\) over the current algebra with
\[
            \operatorname{spec}|X|\ \subseteq\ \{0\}\cup[g,\infty)
                       \qquad\text{for some }g>0,
\]
adjoin to the star algebra the entries of its Moore–Penrose inverse \(X^\dagger\), taken to be zero off the range.
This includes adjoining ordinary matrix inverses.
Allow the full closure under these operations as in [C1178](Yin_C_A1178_v1.md#statement).

1. Restriction gives an affine homeomorphism of the spaces of algebraic states, and likewise of the spectra of quadratic bilateral valuations in [C1186 v2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).
   All GNS actions are contractive for the given ambient norms.
   The same assertion holds for the **bounded** quadratic tracial valuations.
2. As a map of rings \(B\rightarrow C\) is an epimorphism.
   Restriction of the exact spectrum, expressed by normalized Sylvester matrix ranks, identifies the larger algebra's spectrum with a closed face of the smaller algebra's spectrum.
   For a rank extending across a step one must have
   \[
                   r(X)=r(X^*)=r(XX^*X).                            \tag{1}
   \]
3. If both algebras satisfy the matrix inverse condition of [C1194](Yin_C_A1194_v1.md#marked-observations) and the ambient algebra is a von Neumann algebra with a faithful normal tracial state, restriction of [homogeneous first variations](Yin_C_A1195_v1.md#variations-at-a-faithful-state) is injective exactly when \(B=C\).

### All the interior rational atoms

Let \(\Gamma=C_2\wr\mathbb Z\) and use the actual division and regular closures \(D_\Gamma,R_\Gamma\) over \(\mathbb C\).
Take \(B=D_\Gamma\cap\mathcal N(\Gamma)\).
For the [rational contraction \(H\) of C177](Yin_C_A0177_v1.md#statement), put
\[
                p_r=\mathbf1_{\{r\}}(H),\qquad r\in\mathbb Q\cap(0,1).
\]
For every such \(r\) there is a positive contraction \(X_r\in B\) with
\[
       \operatorname{spec}(X_r)\subseteq\{0\}\cup[1/2,1],
        \qquad p_r=1-X_rX_r^\dagger\in R_\Gamma\setminus D_\Gamma . \tag{2}
\]
One may therefore form a **single** \(C\) as above inside \(R_\Gamma\cap\mathcal N(\Gamma)\) containing all \(p_r\), closed under all the gapped inverse operations.
It contains every bounded spectral function \(f(H)\) belonging to \(R_\Gamma\).
For this \(C\), restriction of ordinary quadratic bilateral valuations is an affine homeomorphism, but the kernel of restriction of homogeneous first variations maps onto
\[
                         \mathbb R^{\mathbb Q\cap(0,1)}
\]
by evaluating the variations on the empty-fitting scalar marks \(p_r\).

Each \(p_r\) satisfies the unrestricted finite-rank equation of A0003, and among the lifts of \(2P_{p_r}-I\) of [C174](Yin_C_A0174_v1.md#statement), the greatest upper limit of the contraction probability is \(1/2\).
Here \(P_{p_r}\) is the **graph** projection of \(p_r\).
The example does not address existence of a torsion-free group with that probability.
It concerns the indicated intermediate algebra \(C\) and makes no assertion of uniqueness for all states on the whole bounded regular closure.

## Argument

### What is forced in a cyclic representation

Every algebra in the construction lies in the same norm closure \(\overline B\).
Indeed spectral calculus of \(|X|\) at a gap gives \(X^\dagger\) by applying the continuous function equal to \(1/t\) for \(t\ge g^2\) and zero at zero to \(X^*X\), then multiplying on the right by \(X^*\).
The function only needs to be continuous on the spectrum.

Take an algebraic state on \(C\).
On its whole cyclic domain the restriction to \(B\) acts contractively by [the unitary argument of C1194](Yin_C_A1194_v1.md#automatic-boundedness).
It gives a representation of \(\overline B\) on the completed GNS space.
We show that this representation agrees with the algebraic one at each successive stage.

Suppose it already agrees at \(X\).
On the cyclic domain write \(Y\) for the action of the adjoined \(X^\dagger\), and \(T\) for the bounded image of \(X\).
The products \(TY,YT\) are selfadjoint idempotents on the appropriate finite direct sums of that domain.
They extend to orthogonal projections since a selfadjoint idempotent on an invariant domain acts contractively there.
The first has range closure equal to the closed range span of \(T\), by \(TYT=T\) and the inclusion of its domain image in the range of \(T\).
The second gives the corresponding projection for \(T^*\) by applying this argument to the adjoints.
Thus \(Y\) on the domain is uniquely determined.
Its values lie on the initial support of \(T\) by \(YTY=Y\), and applying \(T\) to them gives the prescribed range projection.
Since the bounded representation of \(\overline B\) carries the Moore–Penrose equations to the same equations, its value on \(X^\dagger\) agrees there.
This argument includes adjoints, and passes to unions since every element appears at some stage.
All states on \(C\) therefore come from states on \(\overline B\).
All states on \(B\) do too, and both extensions to \(\overline B\) are unique.

The common norm bound gives the pointwise homeomorphisms by norm approximation.
For the bilateral spectrum now use [C1186 v2, item 2](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) with the fixed ambient bounds.
Here restriction of observations is well defined even if the centers change, by the bounded state formula.
For the bounded tracial valuations use item 4 there, which pairs them with the bounded bilateral valuations having equal left and right scalar values at empty fitting.
These are exactly tracial states by polarization.
Traciality passes between the two dense algebras by norm continuity.
The forward formula for the tracial valuation is continuous by integration of the bounded-state resolvents at each matrix with the common norm bound.
Alternatively the state parameter space is compact and the tracial valuation space Hausdorff, so this continuous bijection has continuous inverse.

### Ring epimorphisms and first variations

To check the epimorphism property one must allow maps that do not preserve adjoints.
Write \(Y=X^\dagger,\ Z=Y^*\).
The identities include
\[
           Y=YZ X^*=X^* ZY,\qquad
           X^* X Y=X^*,\qquad Y X X^*=X^* .
\]
They follow from the two support projections.
If two maps agree on \(X,X^*\), use subscripts for the images of \(Y,Z\) under the two maps.
Then
\[
           Y_1 X Y_2=Y_1 Z_1 X^* X Y_2=Y_1,\qquad
           Y_1 X Y_2=Y_1 X X^* Z_2 Y_2=Y_2 .
\]
The same calculation for \(X^*\) gives agreement on \(Z\).
This gives a ring epimorphism at each step and on taking unions.
The closed face assertion follows from [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change).
The rank inequalities for products give (1), since \(X=Z X^*X,\ X^*=YXX^*\) and \(X=ZYXX^*X\).

For the first variations, [C1195 (4)](Yin_C_A1195_v1.md#variations-at-a-faithful-state) gives all real linear maps on the selfadjoint part vanishing at one.
If the star subalgebras differ, so do their selfadjoint parts, and an algebraic linear functional separates them.
Conversely equality gives injectivity.

### Integer run lengths in the division closure

Use the [cell representation and notation of C177](Yin_C_A0177_v1.md#the-edge-projection-on-one-cell).
Each cell has \(n\) one-edges followed by \(m\) zero-edges with \(n,m\ge1\).
The cylinder projection \(e\) marks the first edge of the cell by the change from zero to one.
The complement \(E=1-p_0-p_1\) of the two endpoint projections belongs to \(D_\Gamma\) by [the endpoint calculation](Yin_C_A0177_v1.md#rational-and-nonrational-atoms).
On each cell \(E\) projects onto the line spanned by
\[
                       (m\mathbf1_n,-n\mathbf1_m) .
\]
On that line \(H\) acts by \(\lambda=m/(n+m)\), while \(EeE\) acts by
\[
                       \frac{m^2}{nm^2+mn^2}=\lambda/n .
\]
Thus the affiliated elements
\[
       T=(EeE+1-E)^{-1}HE,\qquad W=T HE(1-HE)^{-1}
\]
act by \(n,m\) there and vanish on the complement of \(E\).
Both denominators are invertible in the affiliated algebra, since on the line their eigenvalues are \(\lambda/n\) and \(1-\lambda\), and they are identities off \(E\).
Hence both elements belong to \(D_\Gamma\).

For \(r=c/(a+c)\) with \(a,c>0\) relatively prime integers set
\[
                       X_r=1-E\big(1+(aW-cT)^2\big)^{-1}.
\]
It is one off \(E\).
On \(E\) the integer \(a m-c n\) is either zero, precisely at \(\lambda=r\), or has absolute value at least one.
This proves the gap and kernel assertions of (2).
[C177](Yin_C_A0177_v1.md#decision-spectral-atoms) excludes \(p_r\) from \(D_\Gamma\).
Since \(B\) is inverse-closed in the ambient von Neumann algebra, the general assertions apply to the closure \(C\) under all the gapped inverse operations.
Each such inverse is the affiliated relative inverse, so all entries stay in the regular closure.
Both \(B,C\) contain all inverses required in the variation criterion.
For \(B\) use the [scalar pivot calculation](Yin_C_A1194_v1.md#algebraic-least-squares) and for \(C\) use the lower bound one for \(I+X^*X\).

By the [spectral function classification of C178](Yin_C_A0178_v1.md#decision-spectral-functions), any bounded regular \(f(H)\) differs from a bounded member of \(D_\Gamma\) by a finite linear combination of the interior projections.
Indeed the interpolating rational function has no pole on \([0,1]\), and endpoint values can be prescribed separately.
This puts \(f(H)\) in \(C\).
The same classification makes the interior projections linearly independent modulo \(B\), since a rational interpolant zero at all but finitely many rationals in the interval vanishes identically.
Arbitrary real assignments on these projections therefore extend to a real linear functional on \(C_{\rm sa}\) vanishing on \(B_{\rm sa}\).
For the corresponding variation the empty-fitting scalar mark \(p_r\) reads the assigned number since \(p_r^*p_r=p_r\).
Finally, [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) gives attainment of \(1/2\) and excludes any larger upper limit, and [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) gives the finite-rank assertion.

## Current assessment

[Selected decision](#decision-reviewed-gapped-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:44 |
| status | open |
| reason | I submit the restriction results, the gapped family of lamplighter kernels and the simultaneous prescription of first variations at the half-probability threshold. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All restriction assertions, algebraic membership and the probability example. |
| argument | [Argument](#argument) | Cyclic domains, algebraic uniqueness, cell calculations and arbitrary first variations. |
| dependency | [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | Automatic boundedness on the starting algebra and inverse closure. |
| dependency | [C1195](Yin_C_A1195_v1.md#statement) | Homogeneous first variations. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bounded states, the bilateral homeomorphism and bounded tracial comparison. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Closed face for a ring epimorphism. |
| dependency | [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) | Cell model, membership of endpoints and nonmembership of interior atoms. |
| dependency | [C178](Yin_C_A0178_v1.md#decision-spectral-functions) | Spectral functions in both closures. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | Probability threshold, including attainment. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation for regular elements. |

### Decision reviewed-gapped-extension

| Field | Value |
| --- | --- |
| date | 2026-12-22T01:50 |
| status | proved |
| reason | The support identities force bounded action of the new inverse on the cyclic domain. On the lamplighter the two run lengths give a gap for every interior rational atom, and the restrictions of first variations detect them independently. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All restriction assertions, algebraic membership and the probability example. |
| argument | [Argument](#argument) | Cyclic domains, algebraic uniqueness, cell calculations and arbitrary first variations. |
| dependency | [C1194](Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | Automatic boundedness on the starting algebra and inverse closure. |
| dependency | [C1195](Yin_C_A1195_v1.md#statement) | Homogeneous first variations. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Bounded states, the bilateral homeomorphism and bounded tracial comparison. |
| dependency | [C1040](Yin_C_A1040_v1.md#decision-reviewed-base-change) | Closed face for a ring epimorphism. |
| dependency | [C177](Yin_C_A0177_v1.md#decision-spectral-atoms) | Cell model, membership of endpoints and nonmembership of interior atoms. |
| dependency | [C178](Yin_C_A0178_v1.md#decision-spectral-functions) | Spectral functions in both closures. |
| dependency | [C174](Yin_C_A0174_v1.md#decision-angular-contractivity) | Probability threshold, including attainment. |
| dependency | [C131 v1](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation for regular elements. |
| review | [R1148](../audits/reviews/Yin_R_A1148_v1.md#finding) | All restriction assertions, spectral functions and probability conclusions, with the direct dependencies and finite matrix regularity. |
