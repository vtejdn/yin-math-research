---
author: Yin
---
# The two height reductions for a coefficient with cube zero

## Finding

At 2026-12-24T02:30 UTC I completed an independent mathematical review for Yin of [C1549 v1 through its initial decision](../../claims/Yin_C_A1549_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed submission and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on this submission.
The argument establishes both criteria and the corollary for \(\operatorname{rank}D^2\le1\) in the stated groups.
I found no required correction.

### Height and logarithm

The character splits via \(x\), or via \(x^{-1}\) on reversing the character.
Infinite order gives Haar law in each cyclic subgroup.
The circle means for \(1+2z\) and \(1+z\) are \(\log2\) and zero respectively for the logarithm of the modulus, including the integrable singularity at \(-1\).
Thus even \(V^{-1}\) belongs to the logarithmic ring, and extracting the appropriate power of \(x\) leaves coefficients in the ring of the height kernel.
Both products \(UV=f(\zeta)\) and \(VU=f(\delta)\) are bounded.
In either orientation \((I+DP)^{-1}=I-DP+D^2P^2\), and multiplying \(EQ\) on the left by this inverse gives \(EQ-Js+RPs\) since \(P^2Q=Ps\).
The multiplier becomes unit upper triangular in a constant basis, hence has logarithm zero by elementary shears.
The right multiplier \(U I_n\) contributes \(-n\log2\) with the summed trace.

### Leading coefficient

Eliminating \(I_h\) adds \(CZPs\) to the upper block.
The subsequent row shift gives logarithm \(\ell(H)-h\ell(P)\) and constant matrix \(M(s)\), since \(P^{-1}Ps=s\).
Over \(\mathbb C(z)\) the complement of \(I-zJ\) in \(M(z)\) is \(zZ(I-zJ)^{-1}C\).
Its determinant is also the coefficient of \(v^h\) after factoring out \(\det(I-zJ)\) from the defining determinant of \(d\).
At most \(\operatorname{rank}D\) columns can contribute powers of \(z\) in a nonzero term by the common range bound.

For \(d\ne0\) the fractional linear substitution is invertible as a rational map, so clearing denominators gives a nonzero polynomial.
For Gaussian integer data its leading coefficient has modulus at least one independently of the chosen factorization \(CZ\).
The bounded positive singular logarithms of \(M(s)\) and the finite integral of its log determinant give finite negative parts as well.
In the arithmetic estimate the denominator subtracts \((\deg d)\log2\) from the lower bound given by the height inequality.
Since \(\operatorname{im}R\subseteq\ker D\), even the loss \(h\log2\) for \(P=U\) leaves a nonnegative bound.
The empty block gives \(d(0)=1\) for \(h=0\).
For \(h=1\) vanishing of the scalar complement forces every Taylor coefficient \(ZJ^lC\) to vanish, hence \(RJ^lR=0\).

### Invariant subspace

For \(h>0\) the increasing spans of \(J^l\operatorname{im}R\) stabilize by the first \(n\) terms, since equality at one step implies invariance and each strict increase adds at least one dimension.
The identities \(DR=0\) and \(DJ=R\) give \(W\subseteq\operatorname{im}D\cap\ker D\) under (2), and \(RW=0\).
Both blocks have positive size since \(D\) is nilpotent.
For Gaussian integer data, Euclidean row elimination on the concatenated generating columns places their complex span in the initial coordinates by a unimodular change of basis, without any requirement that the columns generate the full lattice there.

Conjugation on \(W\) has zero net logarithmic cost.
The zero-height terms in the four positions are precisely \(I-J_{11}t,R_{12}s,E_{21}t,I-J_{22}s\), using \(P^{-1}sP=QP\) without interchanging factors.
The other terms have positive height, including the term of height two from \(E_{12}\).
The two off-diagonal ranks are \(h\) and \(\dim((W+EW)/W)\).
Either rank condition therefore gives the required constant column factor in the corresponding orientation of C1548, including rank zero.
Both diagonal determinants and the full commuting determinant have constant coefficient one.
The \(t\)-degree is at most \(\dim W\).
The stacked \(s\)-coefficient has kernel \(\ker J_{22}\) on the second summand because \(Jv\in W\) implies \(DJv=0\).
Its rank is at most \(\dim(\operatorname{im}D/W)\).
The resulting sum of degrees gives (3) after the height inequality.
This also implies (1) in the remaining rank one case since \(\ell(P)\le0\).
Finiteness excludes any kernel by faithfulness of the regular trace.

### Applicability and sources

The logarithmic ring and height estimate in C513 apply to the split extension without a division ring hypothesis.
I checked the [recorded finite trace input](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the [bounded height averaging step](../../claims/Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) used there.
I relied on that source inspection for the affiliated operator results without re-auditing the external proof.
In C1548 the two diagonal adjugates clear on opposite sides, and the separating character on the generated subgroup works with either ordering of its two generators.
In C1544 the first extension maps \(\delta,\eta\) to independent generators, and it embeds in the second extension where \(\zeta=\eta\).
Interchanging the two target coordinates supplies the stated order, while the ambient character with \(x,y\) of height one is obtained by adding the ambient coordinates.
The comparison with C1543 concerns its square-zero setting, where \(R=0\) and no subgroup epimorphism is needed.
I found no unresolved source issue at these interfaces.
This finding covers C1549 and its stated application to the conjugate pair, with no conclusion on completion of either research Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1549_v1.md#statement) | Both choices of the coefficient, the two criteria, the Gaussian integer bounds and the rank one consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1549_v1.md#argument) | Entire proof, including both height changes, the rank factorization, the invariant subspace and both degree estimates. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, multiplicativity, block shears, subgroup traces and the inequality for the coefficient of height zero. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circular means of scalar factors, including roots on the unit circle. |
| [Finding](#finding) | [C1548](../../claims/Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Ordered group evaluations for either off-diagonal orientation and the Gaussian integer degree bound. |
| [Finding](#finding) | [C1544](../../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Independent subgroup heights and the ambient character in the conjugate pair construction. |
| [Finding](#finding) | [C1543](../../claims/Yin_C_A1543_v1.md#statement) | Comparison of the square-zero setting and the ordered quadratic matrix. |
