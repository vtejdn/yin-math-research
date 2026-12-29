---
author: Yin
---

# Generating pairs on fixed finitely generated subgroups of infinite index

## Finding

On 2026-12-29T05:51 UTC I independently checked for Yin the entire [C2261 v1 proposal](../../claims/Yin_C_A2261_v1.md#decision-initial) dated 2026-12-29T05:48 UTC.
I worked in a separate context without participating in development.
I read the fixed statement and proof, then the necessary local inputs, without prior findings on the proposal, development discussion or author defenses.
The argument establishes the stated conclusions with the quantifiers below.

**The two changes of basis.**
In the first fold \(u\) vanishes, and \(b^e\in T_A\) would force \(d\mid e\) by the description of \(K_B\) in C2252.
This excludes all six required powers of \(T\).
Both \(b^{-1}ab\) and \(b^{-1}ub\) belong to \(H\), so the formula for \(S\) puts it in the opposite vertex outside the edge.
The displayed inverse substitutions recover the original basis.
In a cyclic word the gap exponents after substituting \(B=x^4T\) are \(i+4,i-4,i,i\), including the wraparound gap for a single occurrence.
If none vanish, the junctions between \(S\) letters have \(T\) exponent \(\pm1\) plus one of \(0,2,-2\), and the internal gaps have exponent \(\pm2\).
Amalgam normal form excludes this word and also every nonzero pure \(x\) power.
Only equal signs of consecutive \(B\) occurrences can give a zero gap, forcing the four consecutive \(A\) letters up to inversion.

**Substitution and survival.**
In a cyclically reduced word a negative-to-positive junction has distinct underlying letters.
Their images lose their common initial \(A\), leaving either a \(B\) against the next \(A\) up to orientation or one vanished string.
Only a singleton \(B^{\pm1}\) string can vanish, and adjacent disappearances would require an inverse pair.
Joining the remaining strings across such a loss preserves their sign.
The other junctions retain distinct terminal letters.
Hence each iteration can remove at most one new initial letter from the tracked positive block.
The accumulated prefix loss is at most \(m_{j+1}-2<2m_j\), leaving a complete copy among the four images even with cyclic rotation.
The length-eight prefix at \(j=4\) persists, giving both flanked singleton runs and more than two changes of sign after \(\iota\).
Runs have length at most two, whereas cutting one cyclic product of at most \(m_j/4\) powers adds at most one run, still short of \(m_j/2\).
The singleton and sign tests exclude respectively proper-power relations and equalities between distinct positive words.
The construction on \(F_n\) has a relation since a free pair admits a nontrivial linear image.
The quotient on the marked input respects both vertex lists and both doubling subgroups, so this same relation works before substitution for all markings of length \(n\).
The automorphism preserves nontriviality and multiplies length by at most \(m_j\).

**Subgroups.**
The completed permutations act transitively by connectedness, and successive \(w_i,w_{i+1}\) generate the free group.
Reading the added edge in the direction \(A\) or \(B^{-1}\) makes \(D_1\) nonempty.
Four consecutive equal sets in the stated recurrence give invariance under two successive permutations by finiteness.
Until full, therefore, the sets grow by at least one every three steps, which suffices for \(j\ge3s+1\).
Reversing a path excludes the inverse word as well.
The finite union of generator paths in the coset graph carries exactly the subgroup, and uniqueness of both directions permits cyclic reduction at a possibly new vertex.
This proves the assertion simultaneously for every element of each fixed finitely generated subgroup of infinite index.
The finite-index assertion follows from the triviality of the permutation image.
Finite generation in part 3 is essential and was missing from the original title.
Indeed \([F,F]\) has infinite index, and each nontrivial relation has a nontrivial commutator with some basis letter since the free group has trivial center.
This commutator lies in \([F,F]\cap\ker\pi_j\).

**Spectral estimates.**
The coefficient sum bounds both operator norms, and each Gram moment through \(N\) tests at most \(2kN\le m_j/4\) powers.
The unitary substitutions admit every inverse pivot used for Laurent words in C833.
The rank inequality thus permits removal of precisely the free zero mass on both sides, leaving positive measures of equal mass with the same even moments through degree \(2N\).
The pointwise polynomial of C2240 integrates equally against these two measures, in either order, giving the shifts \(\delta\) at zero and at most \(4\delta\) for general \(s\).
This comparison needs no restriction on the matrix shape.
For the rate, adjoining the generator to each list of powers gives a marking of the respective infinite cyclic factor even for zero exponents.
C1754 applies with a fixed tree, fixed number of slots and fixed positive weight \(h(a)\).
Integration of the nonnegative logarithmic difference is justified by Tonelli's theorem.
After scaling, the bounding integral has integrand proportional to \(v^{\alpha-1}/(1+v^2)\), integrable for \(0<\alpha\le1\).
The resulting bound at \(5\delta\) gives the logarithm estimate in (1).
For \(0\le x\le t\), the ratio \((x^2+2\delta+t^2)/(x^2+\delta)\) is at least two, so the bound at \(6\delta+t^2\) controls all the mass through \(t\), including the atom equal to the rank loss.
Equality on an injectively mapped subgroup means equality of the entire laws by right coset decomposition.

**Recovery and scope.**
The fixed recovery words in C2252 followed by the inverse basis formulas and \(\psi_j\) give (2) uniformly in the marks.
Keeping a finite generating list of the ambient finitely presented input avoids any finite presentation assumption on a support subgroup.
C2252 supplies the fixed tests on unrestricted tuples.
For the length bound, C561 supplies the infimum on \(V_*\) and embeddings back into \(V_*\) of each finitely presented torsion-free output, with the marking and output allowed to vary.
Under the negative infinite infimum hypothesis each prescribed finite loss is a threshold one can exceed, possibly with logarithm \(-\infty\).
This gives neither exact prescribed values nor a bound on the unregularized loss from (1).

I checked the cited local results at their uses and found no missing substantive source input.
For amalgam normal form I used the recorded DW13 reference in C377 v3 at its stated depth.
This finding includes no new audit of external proofs, independent verification of the full dependency chains or Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2261 initial decision](../../claims/Yin_C_A2261_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2261_v1.md#statement) | All generating pair, subgroup, spectral and recovery assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2261_v1.md#argument) | Whole proof including (1)–(3) and universal applications. |
| [Finding](#finding) | [C2252](../../claims/Yin_C_A2252_v1.md#decision-reviewed-two-actions) | Vertex and edge tests, quotients, representations, marking recovery, presentation and universal tests. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal form and vertex injections. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Rank inequality for rectangular Laurent matrices under unitary substitution. |
| [Finding](#finding) | [C2240](../../claims/Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | Both shifts via the pointwise polynomial after removal of common zero mass. |
| [Finding](#finding) | [C1754](../../claims/Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Uniform positive singular tail with marked cyclic factors and fixed scalar slots. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Finitely presented universal torsion-free group and template infimum. |
