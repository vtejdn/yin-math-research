---
author: Yin
---

# Quotient tests for the dispersed arithmetic outputs

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), return to the exact scalar divisibility of C2006 after the simultaneous tests of C2583.
We ask for a torsion-free quotient in which the right divisor vanishes, a single trial column survives and at least one of the fixed translations remains.
One such exact relation would already give an individual divergence through a scalar zero divisor, with no passage to later stages.
This differs from obtaining a uniform failure by large \(m,D\).

## The test

Write \(h=2-\zeta_1-\zeta_2\) and \(Y X=E h^m\) with \(m\ge1\), \(Y\) scalar.
Suppose the labels of \(Y\) project to distinct elements of some torsion-free group \(P\) while the distinct input positions project to distinct elements and the coefficient group projects trivially.
After killing \(\zeta_1,\zeta_2\) by this projection the only problem is that the trial rows contain triangle differences \(a-1,b-1\).
Before the triangle construction a row with one identity survives under the total projection.
After it one can use any torsion-free quotient killing the two elements and retaining \(a\), together with the projection to \(P\) to retain all the necessary distinctions.
This makes the product of two nonzero polynomials zero, so the scalar kernel has dimension strictly between zero and one.
C1114 then supplies the actual torsion-free individual counterexample.

In C2575, for \(|F|\ge2\) the labels of any nonzero collected scalar input automatically project to distinct elements.
Two labels at one displacement give parallel edges at every input.
For every point in \(P\) choose a different input and translate that input to the point by a nonidentity right multiplier.
The closed walk on the two parallel edges forces the two label functions to agree there.
This argument uses all the equations and does not depend on the residual supports.
Each input position projects to its own point of \(F\) and the coefficient group at the identity projects trivially.
Thus a torsion-free quotient of the coefficient group keeping \(a\) and killing the two arithmetic elements suffices, by applying it coordinatewise.
The same is true whenever all the actual labels and coefficients lie in a subgroup with this property.
One may first use a gauge at each input and output on the whole graph over \(P\) to arrange that: it preserves flatness on all nontrivial translates.

## A compatible version of the fixed finitely presented input

Use the groups of C1222 through the four-generator code.
One homomorphism sends the entire direct product of the arithmetic part with the triangle lift onto just the triangle lift.
For the HNN lists \(u_i=w_i c w_i^{-1}\mapsto g_i u_i\) keep the same \(u_i\), changing \(g_i\) into its image.
The projected lists are still free by projection to the free group.
Thus this gives a homomorphism of the two codes, with the triangle lift still embedded by normal forms.
Both are torsion-free and recursively presented.
One can embed the first code using its graph into \(U\times U\), where \(U\) is the finitely presented universal torsion-free group of C413.
Use the first factor for any embedding and the second for an embedding of the quotient code.
The second projection now restricts to the desired homomorphism.
Apply C561 to \(U\times U\) with its fixed generating list and on the target to \(U\) with the projected list.
All presentations in C561 (4) are functorial under this marked map, with trivial slots allowed.
This gives a permitted choice for the universal group in C1222 since \(U\times U\) itself has the required universality.
The triangle lift survives and the two arithmetic elements die even after adjoining the two extra free letters in C1484.
All earlier size bounds only used fixed words for the four coded generators.
This constructs a choice of coefficients and does not assert that a specified old embedding in \(U\) extends over a fixed quotient.

An arbitrary overgroup could identify the normal closures of all nonidentity elements by HNN embeddings.
Thus one must not extend the quotient to arbitrary overgroups without proof.
The next test is whether one can instead detect the projection on every active subdiagram even when the surrounding group kills the triangle generator together with the arithmetic elements.

## No need to extend from the relevant subgroup

Normalize \(Y\) on the left by one support label and let \(B=\langle S^{-1}S\rangle\) for the original support \(S\).
With \(X\) a scalar column and \(m>0\), consider all double cosets \(B x\Lambda\), \(\Lambda=\langle\zeta_1,\zeta_2\rangle\).
Set \(K_x=B\cap x\Lambda x^{-1}\) and \(N_x\) the intersection of kernels of all homomorphisms from \(B\) to torsion-free groups killing \(K_x\).
The quotient \(Q_x=B/N_x\) is torsion-free by the direct product embedding, or just by taking roots in those images.
Send \(b x\lambda\) to \(bN_x\), and all other labels to zero.
This linear map on the group ring is well-defined, left equivariant under \(B\) and right invariant under \(\Lambda\).
Thus the image of \(X\) is annihilated by the image of \(Y\).
Under the absence of torsion-free rational zero divisors, either all \(Y\)-coefficients collect to zero on \(N_x\)-cosets or all \(X\)-coefficients in the double coset sum to zero on each \(N_x b x\Lambda\).
This works without any group map defined on the ambient group.
It also works separately on the simultaneous output splittings by projecting the input column to the corresponding components of the graph of left \(\Lambda\)-cosets.

For the coordinate arrangement use the projection \(G\to P\).
It kills \(K_x\) and distinguishes the \(Y\)-labels, hence the first alternative is impossible.
At \(x=w_i\) with entry \(a-1\), no other input can cancel a projected coefficient because the projection to \(P\) distinguishes their positions.
Thus \(w_i a=b w_i\lambda\) for some \(b\in N_{w_i}\) and \(\lambda\in\Lambda\).
Since \(a\) centralizes \(\Lambda\), and \(\Lambda\cap w_i^{-1}B w_i\) has finite index \(d\) by C2006, one gets \(w_i a^j w_i^{-1}\in N_{w_i}\) for some \(1\le j\le d\), by taking a power of \(\lambda\) in the intersection.
Moreover the two cosets at each such difference must remain in the same component of every splitting or else the projected column of that component is nonzero.
A single failure of any necessary cancellation produces an actual scalar zero divisor over a torsion-free quotient of \(B\), hence a torsion-free counterexample for the individual determinant question.
No estimate on the diameter of any output is used.

## A finite graph test on the actual cosets

Push \(Y X=E h^m\) to \(G/\Lambda\) on the right, retaining a scalar weight at each input left coset by adding all its coefficients.
Discard every zero weight.
This is already a finite scalar equation, and any grouping at each output with zero sum in every part gives a finite colored graph.
At each input keep every color including duplicates.
For a connected component take the free group on the colors and impose just the words around its closed paths, then take the universal torsion-free quotient as in C413.
Spanning tree transports assign a group element to each vertex, independently of the path.
In that quotient the projected polynomial times the weighted sum of the input transports is zero, by collecting the equations at each output.
This yields a finite list of word tests necessary in the absence of a rational zero divisor, with positive equalities semidecidable by the recursive rule.
It does not require the scalar splitting to preserve higher division tests.
A quotient mapping the original labels to distinct elements and killing \(\Lambda\) is enough to distinguish all colors in the universal test, since each closed path fixes a left \(\Lambda\)-coset in the original group.
In the product model the projection to \(P\) does this and separates different input sites.
The two inputs of a retained difference consequently have to be in the same component and have identical transports in the universal torsion-free quotient of that component.
This is stronger than testing the graph after a previously fixed set of equations elsewhere in the group.
