---
author: Yin
---

# Compact matrix groups and simple factors

<a id="eti22-u001"></a>
## Inputs and inspection

On 21 December 2026 UTC I checked the indicated passages of [Etingof's notes, arXiv v7](readme.md#yin), directly in the PDF.
The groups here are finite dimensional real Lie groups, the Lie algebras are over \(\mathbb R\) or \(\mathbb C\), and all representations in the use of Schur's lemma are finite dimensional over \(\mathbb C\).
The structural theorems below are accepted at the level of their statements and applicability.
I also read the indicated proof steps.
I did not check the full proofs of closed subgroup theory, the classification, the representation theory of compact groups or the topology of their covers.
No separate errata were used.
The project application requires additional uniform estimates which the notes do not supply.

### Matrix subgroups and their actions

[Theorem 3.13 and Proposition 3.15(i), p. 25](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=25) give the Lie subgroup structure of a closed subgroup of a real Lie group and generation of a connected Lie group by any identity neighborhood.
In particular a closed subgroup of \(U(d)\) is a compact Lie group.
Its identity component is open by the manifold charts, so the component group is finite by compactness.
The first theorem points to an exercise for the proof.

[Theorem 7.5, p. 42](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=42) makes the exponential a local diffeomorphism at zero and natural under Lie homomorphisms.
[Proposition 8.3, p. 45](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=45) gives \(\operatorname{Ad}(\exp x)=\exp(\operatorname{ad}x)\), by the common differential equation and initial condition.
[Example 9.7 and Proposition 9.8, pp. 50–51](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=50) identify the Lie algebra of the automorphism group of a finite dimensional algebra with its derivations and, for a connected Lie group, the kernel of the adjoint representation with its center.
The first assertion follows by differentiating the product identity and exponentiating a derivation.
The second uses conjugation of exponentials and generation by a neighborhood.
The connectedness restriction matters for identifying the full center.

[Lemma 11.9, p. 61](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=61) gives scalar endomorphisms of irreducible complex representations and zero intertwiner space between inequivalent irreducibles, for groups and Lie algebras.
A nonzero intertwiner is injective and onto by considering its kernel and image.
For an endomorphism subtract an eigenvalue to conclude.

### Simple ideals and compact covers

[Corollaries 17.5–17.6 and Proposition 17.7, p. 88](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=88) give the direct sum of simple ideals in a semisimple Lie algebra, its equality with its derived algebra and the description of ideals as sums of a subset of the factors.
In the last proof a nonzero projection of an ideal to a factor is onto, and bracketing with that factor puts the factor itself in the ideal.
Thus automorphisms permute the simple ideals.
[Proposition 17.9 and Corollary 17.10, p. 89](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=89) identify the derivations of a semisimple Lie algebra with its inner derivations and hence give the Lie algebra of its automorphism group.
In the proof the trace form on derivations restricts to the nondegenerate Killing form on the inner derivations.
Their orthogonal complement is an ideal commuting with them, hence acts trivially since the original algebra has zero center.

Use [Corollary 24.4, p. 125](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=125) over \(\mathbb C\).
Its list consists of the classical series indexed by rank and five exceptional diagrams.
In particular only finitely many complex simple Lie algebras have dimension at most a given bound, since the rank cannot exceed the dimension.

[Section 43.1, pp. 218–220](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=218) uses the compact real forms of these complex Lie algebras.
For the compact group of adjoint type, Theorem 43.4 identifies the fundamental group with the finite quotient of the coweight lattice by the coroot lattice.
[Corollary 43.5(i),(iii) and Corollary 43.6, p. 220](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=220) give a compact simply connected group for each compact simple type with that finite center, and describe each compact connected group as a quotient of a torus times a product of such simply connected factors by a finite central subgroup.
Here simplicity refers to the Lie algebra.
In the proof of Corollary 43.6 the connected semisimple subgroup inside the given group may itself be a central quotient.
Use its simply connected covering group from Corollary 43.5(iii) in the source of the multiplication map.
The additional kernel is finite, and the total kernel is central since it is discrete and normal in a connected group.

Consequently, a bound on the real dimension of each simple ideal gives a finite list of possible simply connected compact simple factors and a common multiple of the exponents of their centers.
Indeed the real dimension equals the complex dimension of the associated complex simple algebra.
This argument gives no bound on the number of copies, the dimensions of representations, the torus dimension or the order of the component group.

### Classical compact types

[Section 41.2, p. 208](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=208) lists the compact forms of types \(A_{n-1},B_n,C_n,D_n\), respectively \(\mathfrak{su}(n),\mathfrak{so}(2n+1),\mathfrak u(n,\mathbb H),\mathfrak{so}(2n)\).
The compact symplectic algebra is the quaternionic unitary algebra here.
[Examples 20.12–20.14, pp. 103–104](../../../literature/pdf/Eti22--arxiv-v7.pdf#page=103) compute the roots in the complexified symplectic and orthogonal algebras.
In type \(D_n\) the roots are \(\pm e_i\pm e_j\) with \(i<j\) and independent signs.
Type \(B_n\) adds \(\pm e_i\) and type \(C_n\) adds \(\pm2e_i\) to that same list for \(D_n\).
The calculation is by the commutator with a diagonal Cartan element, with skew or symmetric off-diagonal blocks distinguishing \(D_n\) and \(C_n\) and a further row and column in \(B_n\).
On substituting \(\mathrm i\theta_j\) for the corresponding diagonal variables, Proposition 8.3 exponentiates these weights to the adjoint eigenvalues.
There is also the eigenvalue one from the Cartan subalgebra and any root whose evaluated angle vanishes modulo \(2\pi\).
The list concerns the adjoint representation and says nothing about eigenvalue multiplicities in an arbitrary irreducible representation.
