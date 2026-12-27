---
author: Yin
---

# Sharp local resonance bounds with at most one cycle

## Finding

On 2026-12-27T19:46 an isolated agent outside proof development independently reviewed the [complete candidate of 2026-12-27T19:43](../../claims/Yin_C_F0812_v1.md#decision-support-extremes-candidate) for Yin.
The reviewer received the fixed claim, the indicated support and Task scopes, and the review instructions, without development discussion, author defenses or previous findings.

**Verdict.** Both large-\(s\) bounds, the two strict \(1/8\) rigidity intervals, the converses, necessary nonvanishing and the leaf-sign assertion hold as stated.
The estimates below allow \(s\ge16\) throughout.
No mathematical gap remains in the selected claim.

### Singular components and compression

In the bipartite case the row and column graph of \(D\) is the original component.
For the full matrix of an odd unicyclic component the double cover is connected because the odd closed walk changes sheets, so its \(2v\) edges on \(2v\) vertices give precisely one cycle.
In either graph the symmetric difference with a fixed perfect matching of any square subgraph is empty or the unique available cycle.
Hence each cofactor is bounded by one on a forest and two with one cycle, including the empty determinant.
The selected minor has nonzero integral determinant.
The corresponding full columns span the image and restriction to the selected rows is injective there, which gives the generalized inverse identity after padding the inverse with zeros.
The bipartite block construction preserves the zero same-part entries, while transposition and averaging preserve \(UGU=U\) for symmetric \(U\).
Rank-zero components may use zero.

In one component of the variable graph let \(B\) map its \(y\) coordinates into its \(x\) coordinates.
All incident \(U\) edges are retained, so the restricted \(G\) still satisfies the identity.
Writing \(x_0=x+GBy\) gives \(Ux_0=0\) and \(y^*B^{\mathsf T}x_0=-(Ux)^*x_0=0\), including for complex vectors.
Thus (3) holds with \(K=B^{\mathsf T}GB-Z_0\) on these variables.
The full \(K\) splits over the same \(y\) sets even without a solution, since every contributing pair of \(B\) edges connects through one \(U\) component.
For a check on the distinction from an eigenvalue equation, take \(U=0\), a positive \(V\) edge \(12\) and positive \(Z_0\) edges \(13,34\).
Then \(x=-e_2,\ y=e_3-e_4,\ \lambda=1\) solve (1), but \(Ky=y-e_1\).
The proof uses the eigenvalue equation only after invertibility on the retained \(x\) variables is available.

### Counting sites and bounding the parameter

Projection of a simple path cannot immediately reverse a physical edge, as each allowed endpoint label determines the other one.
A closed projected walk between different labels of one site is impossible in a forest.
With the unique cycle in \(U\), such a walk would have to traverse the cycle in label \(x\) and reverse its approach path, ending in the original label.
Hence \(m+r\le s\) in both cases.
In these cases the non-\(U\) edges are bridges.
Two connections from one \(y\) into the same \(U\) component, two common components for a pair of \(y\)'s, or a common component together with a direct \(Z_0\) edge would contradict this bridge property.
This also controls the diagonal, where a single attached \(x\) can contribute its diagonal entry of \(G\).

For a forest each nonzero through entry joins opposite parts by an odd path in \(U\) and two cross edges.
The zero diagonal and the unit entry bound give \(\|K\|\le\sqrt{i_0j_0}\le m/2\) by the rectangular block norm, hence at most \(s/2\) on the full space.
Without a retained \(U\) edge the Hilbert–Schmidt bound \(\sqrt{2s}\) lies below the rigidity interval.
Otherwise \(r\ge2\), and losing even one more \(y\) site costs at least \(1/2\) in the upper bound.
Thus near equality the projection spans all sites with a single \(U\) edge and uses every edge of the forest.
The \(i+j\) attachments are disjoint, leaving exactly \(l=m-i-j\) direct edges.
For \(l\ge1\) the convex quadratic \((m-l)^2/4+l\) bounds the squared block norm and has both endpoint values at \(1,m\) below \((m/2-1/8)^2\) for \(m\ge5\).
This forces the two groups of leaves.

Removing a non-\(U\) cycle edge also handles a cycle of two parallel edges.
The remaining forest gives the full-space \(s/2\) estimate with the same \(G\).
A removed \(Z_0\) edge costs one in norm.
For a removed \(V\) edge, each entry of \(V'G\) has at most one contributing neighbor in the relevant \(U\) component.
The two changed columns and their transpose cost at most \(2\sqrt{2s}\) together, and the remaining two-by-two term costs at most two.
For \(s\ge16\), \(s/2+2\sqrt{2s}+2<2(s-4)-1/8\).
This comparison uses no kernel vector for the modified graph.

With a pure \(U\) cycle outside the retained \(x\) set the variable component is a tree.
An even cycle gives the opposite-part bound \(2\sqrt{i_0j_0}\le m\).
A triangle alone, or with an isolated fourth \(U\) vertex, has inverse entries of modulus \(1/2\) on the triangle and zero elsewhere with the chosen padding, giving \(\|K\|\le m\).
All remaining possibilities have \(r\ge4\) and \(\|K\|\le2m\).
Near equality this forces \(r=4,\ m=s-4\), with the fourth vertex attached to the triangle.

### Signs and sharpness

In the notation of the candidate, the inverse column at \(a\), in order \(a,h,b,c\), is
\[
  (2vww',\,1/u,\,-w/(uw'),\,-v/(uw'))^{\mathsf T}.
\]
The remaining three-by-three block has only the symmetric \(bc\) entries \(1/w'\).
A missing attachment to \(a\) therefore leaves a whole row of \(K\) bounded by one, so \(\|K\|^2\le4m^2-3m\le(2m-3/4)^2\).
All attachments are forced, exhausting the \(s\) possible edges.
The resulting rank-one matrix has unique nonzero eigenvalue \(2mvww'\), requiring positive triangle product.
The displayed column gives four nonzero coordinates for \(x=-mGe_a\) with \(y=t_V\).

For the tree the signed rectangular block \(\sigma t_i t_j^{\mathsf T}\) vanishes if either group is empty and has just one positive singular value \(\sqrt{ij}\) when \(ij>0\).
The proposed two blocks of \(y\) give the positive eigenvector and \(x\) has central entries \(-\sqrt j,-\sigma\sqrt i\).
Equal groups attain the bound, and for odd \(s\) the closest sizes attain \(\sqrt{\lfloor(s-2)^2/4\rfloor}\), within the stated interval.
In both constructions the complementary components have zero through term and zero \(Z_0\), forcing their \(y\)'s to vanish by (3).
Simplicity in the designated component then proves the necessary nonvanishing for every solution with \(y\ne0\), even if complementary \(x\) entries are free.

For any admissible fixed \(U\) signs, conditioning outside the larger tree group or using all cycle leaves reduces a zero sum to a single specified value of a fair sign sum.
The group size tends to infinity, and the even central mass is at most \(\exp(-\sum_{j=1}^l 1/(2j))\) for \(2l\) signs.
Convolution with one more sign cannot increase the maximum mass.
This probability statement concerns the \(V\) signs with the required triangle product already imposed.

### Source scope and limits

The linked (27) gives exactly the block equations and its minor argument uses the same matching count with a larger cycle bound.
For \(i=j=k\) with all signs positive, multiplying the candidate vector by \(\sqrt k\) gives the earlier entries \(-k\) at the centers and \(1\) on the leaves.
The graph proof here is local and uses only elementary linear algebra, counting and norm inequalities.
I found no missing substantive source attribution in this scope.
The Axis B link supplies context for singular evaluations only.
This review establishes no exterior equations, occurrence probabilities, full matching criterion, or convergence or completion result for the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0812_v1.md#statement) | Both excess ranges, complex solutions, rigidity, signs, support and converses for large sizes. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0812_v1.md#argument) | All generalized inverse estimates and the quadratic identity, including singular components. |
| [Finding](#finding) | [Forest](../../claims/Yin_C_F0812_v1.md#forest) | Variable projection, block estimates, edge counts and rigidity. |
| [Finding](#finding) | [One cycle](../../claims/Yin_C_F0812_v1.md#cycle) | Edge perturbation, pure cycle projection, bridge counts and dimension bounds. |
| [Finding](#finding) | [Four variables](../../claims/Yin_C_F0812_v1.md#four) | Signed inverse, forced attachments, rank and sign product. |
| [Finding](#finding) | [Solutions](../../claims/Yin_C_F0812_v1.md#solutions) | Both exact vectors, complementary components, simplicity and nonzero sum proportion. |
| [Finding](#finding) | [Local test](../../claims/Yin_C_F0811_v1.md#threshold) | Equation (27) and the component minor method used for comparison. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular finite evaluations only. |
| [Finding](#finding) | [Adjacent stars](../../claims/Yin_C_F0811_v1.md#two-stars) | All-positive equal leaf counts and the specified local vector. |
