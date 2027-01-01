---
author: Yin
---

# Independent review of finite restriction for the sparse determinant examples

## Finding

At 2027-01-01T08:42 UTC I checked the complete statement and argument of C2896 v1 as an isolated agent for Yin with no part in developing the proof.
I received the fixed claim, the A0006 v2 contract and the specified mathematical inputs for an initial review, without development discussions, assessments or prior review conclusions.
I found no mathematical gap in (1)–(14) or the exclusion on the original free product.
The obstruction concerns exact realization and leaves both torsion-free lower-bound questions open.

### Restriction and divisibility

In the right module basis \(t_i\), the \((i,j)\) coefficient of left multiplication by \(y\) is the same \([t_i^{-1}yt_j]_K\) as in row multiplication from \(t_i^{-1}\) into the left basis \(t_j^{-1}\).
Thus restriction gives the asserted row presentation without transposing the matrix.
Each regular spectral projection commutes with right translations, so the summed trace on restriction counts each old diagonal \(d\) times, including the zero atom.
Omitting that atom and truncating the negative logarithm gives (1) even for a divergent integral.

Maps from the row cokernel correspond to choices of the tuple in the kernel.
An invertible column change transports the tuples bijectively and a universally injective extra block contributes only the zero tuple.
The identity component of (7) detects the original map, and the sum is finite because the index is finite.
For induction into \(H\), even of infinite index, a nonzero component modulo the intersection of kernels survives in its own coset of an induced Hilbert representation.
Restriction of any detecting map gives the converse, and the same arguments apply to regular targets by coset decomposition.
This checks (8) and the use of both intersections on successive submodules in (12).

For (9), the finitely many second factors in a generating set generate the restricted module since the quotient by their span induces to zero and the identity coset detects it.
When the induced restriction is free, the identity coset splits off over \(K\), and the finite average of a section is a \(G\)-section.
The resulting finite algebraic idempotent has integral identity trace by the torsion-free trace theorem.
Taking adjoints conjugates this real trace, restriction multiplies it by \(d\), and embedding \(K\) into \(H\) preserves the identity coefficient.
Extending the isomorphism of the two images and its inverse by zero on the kernels gives rectangular matrices whose products have equal identity trace by cyclicity.
Thus the trace over \(H\) is the free rank even if \(H\) has torsion.
For a longer resolution the kernel of its first cover has alternating rank \(b_0-b\).
Splitting the fiber product and adding \((d-1)b_0\) free coordinates gives a shorter resolution of an induced restriction with alternating rank \(b_0-b+dq+(d-1)b_0=d(q+b_0)-b\).
This proves divisibility without assuming a finite free resolution over \(G\).

### The blocks and depths

In C1222 (7)–(9) the defining gate pivots, scalar pivots and intermediate output pivots all invert over the rational group ring.
The \(n\) remaining diagonal entries are nonzero scalar multiples of \(h^r\).
When \(x=(ax+bx)/2\), equality in the triangle inequality forces \(ax=bx=x\), so \(\ker h\subseteq\ker h^*\) and no higher power enlarges the kernel.
The coset representation detects the whole permutation quotient, whose free resolution has alternating rank \(n(1-2)\) by the Cayley tree.
In the free ideal basis \(1-a,h\), the relation \(h^r\) affects only the second coordinate, by the left multiples of \(h^{r-1}\).
Regular maps separate the free coordinate and vanish on the other one because \(\Lambda\) is infinite.
This includes exhaustion at \(r=1\).
Thus the algebraic cokernel hypothesis gives divisibility for each tail of depths, hence (6) by subtraction, whereas (3) alone uses only the permutation quotient.

In (13) the two path differences generate all finite cycles since the two relators normally generate the closed words.
The common value \(fP_2(u)=gP_7(z)\) maps to a finitely supported right invariant function on the infinite triangle quotient.
This function vanishes, so the common value lies in \(R(c-1)\).
Right multiplication by either geometric sum is injective since its product with the corresponding difference is \(c-1\).
This forces the displayed single generator of relations, and \(z-u=z(1-v)\) checks the second entry using centrality of \(c\).
The augmentation ideal embeds in the regular representation and has alternating rank \(2-2+1=1\).
In C560 (4) the added square restricts a kernel vector to the zero and one eigenspaces of \(S\), and \(F\) rules out the latter.
The two remaining equations therefore give exactly the simultaneous kernel used in (14).

In (14), positivity gives both kernel equations in any unitary representation of the product, and commutation makes the relations from each factor vanish on all simultaneous solutions.
In the reverse direction finitely many maps separate each finite span in a nonzero tensor, so their tensor product detects it in a Hilbert representation.
Splitting the resolution complexes as vector spaces verifies exactness of the total complex and multiplication of alternating ranks.
Signed group units in the pencil gates and induction along embeddings preserve the required module up to the stated isomorphism and extension of scalars.

For the tree factor the gap for \(DD^*\) gives closed range of \(D^*\) and excludes finite row relations.
Root each component meeting the support of \(v^*\delta_e\) at a point of that support.
Beyond the greatest support distance from this root, Cauchy–Schwarz on the \(u-1\) child rows at each of \(u\) outward columns multiplies the lower bound for squared mass by \(u/(u-1)>1\) per generation.
Consequently the preimage under \(D^*\) vanishes there, and also on every untouched component by injectivity.
Local finiteness now gives a finite row expression.
This proves the rank contribution \((u+1)-u=1\).
Gram matrices preserve unitary kernels, so iteration and direct sums yield \(-\sum_i n_i\) even for identical embeddings, proving (4).

### Size and the original placement

Deleting the last outputs and the initial outer inputs leaves all defining gate pivots intact.
After their elimination the augmented minor is block triangular in chronological order, with two sets of scalar pivots per stage and signed identities between stages.
The product of the occupied table products is \(Q\), with at least \(m_0\) pivots per table in each copy.
Thus \(k_r\log 3\ge 2rJT m_0\log Q\), including at depth one.
The exact C1108 parameters give \(m_0/n_0\asymp P^{20\cdot10^{-9}-10^{-6}}\) and \(n=JT n_0\).
No subsequent construction decreases size.
Together with \(d\le\sum_i n_i\) this gives (5) when \(kd+l\ge N\), with no bound inferred for unrestricted \(l/d\).
In the prescribed lists \(P\asymp\sqrt L\) and every depth is positive.

For the original placement, stripping syllables in \(\Lambda\) preserves membership in \(C\).
Conjugating powers of the opposite letter by the remaining word excludes every \(x\in K\setminus\Lambda\) from \(C\).
The finite-index domains for conjugation compose, and a positive power of each element of \(C\) lies in \(C\cap K=\Lambda\), giving inverses.
The injection \(C/\Lambda\to G/K\) makes the index finite.
Now (9) for the torsion-free subgroup \(C\) and its trivial module forces this index to divide \(-1\).
Hence the nonzero image in (7) lies over \(K/\Lambda\), disjoint from its translate by any element outside \(K\).
This proves \(d=1\) without preserving individual copies.

The distinction from equality of regular singular laws can also be checked at index one.
Place the same sparse block separately in the two factors of \((G_P*G_P)\times(G_P*G_P)\), taking \(G=K=H\) equal to this product.
Swapping factors preserves the law, but the first free pair fixes a coset vector in the first module and acts freely with infinite orbits on the cosets for the second.

### Source scope

The cited inputs suffice at the stated scope.
I used the supplied theorem statements in Ope26g, Corollary 1.2(i), p. 3, for finite matrix idempotents over the complex group ring, and Mil75, Lemma 3.1, pp. 186–189, at \(1/2+1/3+1/7<1\).
I checked their application without re-auditing either source proof or consulting earlier project reviews.
I treated the fixed upstream constructions as inputs and checked the uses listed below.
C2891 identifies the example, and C1621 and C2814 serve only as comparisons.
This finding covers C2896 v1 and makes no completion assessment for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2896 v1 statement](../../claims/Yin_C_A2896_v1.md#statement) | All hypotheses, constructions, conclusions (1)–(6) and limits. |
| [Finding](#finding) | [C2896 v1 argument](../../claims/Yin_C_A2896_v1.md#argument) | Complete proof including (7)–(14), the size estimate and the original free product. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction from the two lower-bound questions. |
| [Finding](#finding) | [C1108 v1 parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) | Scale, widths and table products. |
| [Finding](#finding) | [C1108 v1 pivots](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Main and extra positions and scalar diagonal. |
| [Finding](#finding) | [C1108 v1 repetitions](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Multipliers and total outer width. |
| [Finding](#finding) | [C1222 v1 free pair](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Two pivot copies and the Schur output in (7). |
| [Finding](#finding) | [C1222 v1 circuit](../../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) | Serial equations, gate elimination and row counts. |
| [Finding](#finding) | [C1222 v1 augmentation](../../claims/Yin_C_A1222_v1.md#identity-augmentation-and-bounded-multiplicity-of-labels) | Choice of the size-two lift. |
| [Finding](#finding) | [C1222 v1 pencil](../../claims/Yin_C_A1222_v1.md#one-fixed-pair-of-generators) | Embeddings, retained inputs and invertible wire pivots. |
| [Finding](#finding) | [C1222 v1 depths](../../claims/Yin_C_A1222_v1.md#prescribing-all-depths-together) | Common scale and minimum depth. |
| [Finding](#finding) | [C560 v1 relators](../../claims/Yin_C_A0560_v1.md#a-relator-matrix-with-unimodular-augmentation) | Presentation and matrices at size two. |
| [Finding](#finding) | [C560 v1 lift](../../claims/Yin_C_A0560_v1.md#the-reducing-summands) | Formula (4) on separate factors. |
| [Finding](#finding) | [C2865 v1 incidence](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) | Forest, degrees and lower bound for the adjoint. |
| [Finding](#finding) | [C2891 v1 example](../../claims/Yin_C_A2891_v1.md#the-priority-estimate-and-the-example) | Identification of the lift at parameter twelve. |
| [Finding](#finding) | [C1621 v1 spectral test](../../claims/Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test) | Comparison with the single augmentation line. |
| [Finding](#finding) | [C2814 v1 prime test](../../claims/Yin_C_A2814_v1.md#stable-changes-of-basis) | Comparison with integrality at the specified primes. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) for the identity trace over a torsion-free group. |
| [Finding](#finding) | [Mil75 U001](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation) | Lemma 3.1 and infinite cyclic central kernel for the lifted triangle group. |
