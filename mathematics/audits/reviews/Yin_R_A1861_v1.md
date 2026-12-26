---
author: Yin
---

# Independent review of recovery from full complementary projections

## Finding

At 2026-12-26T03:23 UTC I completed the mathematical review for Yin of the [initial decision inputs of C1897 v1](../../claims/Yin_C_A1897_v1.md#decision-initial) dated 2026-12-26T03:21 UTC in the working tree.
I was a separate reviewing agent with no role in developing the proof.
I formed my findings from the fixed statement and argument, the relevant Task contracts and the necessary mathematical inputs before inspecting the selected dependency decisions and their review coverage.
I received no prior verdict on C1897, development dialogue, drafts or defense of the argument.

**All three assertions follow at the stated scope.**
The equivalence concerns the prescribed operations on constant blocks.
For recovery of the cell and kernel projections, fullness of both symbols is sufficient.
The argument uses no regularity assumption on the lamp division closure.

### Tensor products and the converse

The trace-preserving normal inclusions in C379 v3 preserve polar decompositions, spectral projections and actual affiliated inverses.
The images from distinct sites commute, since the bounded polar factors and the spectral projections commute across sites.
At each site let \(A=\sum_u uu^*\) for the finitely many entries of a proposed tensor relation.
With \(d=(1+A)^{-1/2}\) we have
\[
                (du)(du)^*=d uu^*d\le dAd\le 1 .
\]
Thus left multiplication by \(d\) embeds their linear span into bounded operators, since \(d\) is a unit in the ambient affiliated algebra.
The argument requires no membership of \(d\) in \(D_K\).
Multiplying the relation by the product of these multipliers gives the corresponding relation in the spatial tensor product.
Vector functionals separate each finite-dimensional span and hence span its dual there.
Their products detect every coefficient of a tensor in these spans, proving the required algebraic injectivity.

For one pair with \(X=(f\otimes I)X\), we have \(B=Y(f\otimes I)X\).
Expanding \(Y,X\) into elementary tensors leaves a factor through \(f\) in every first coordinate.
Since \(b\ne0\), the remaining tensor \(b^{\otimes(N-1)}\) admits a linear functional with value one on it, including the scalar case \(N=1\).
Applying this functional to the equality puts \(b\) in \(D_K f D_K\).
The ideal already contains \(f\), so it contains the identity.

### Simultaneous left inverses

Multiplying a finite expression for \(1\) through \(f\) by \(b\) on both sides gives (3) with \(r\ge1\).
For fixed \(k\), every \(N\ge k+r^k M\) leaves space for all the disjoint sets \(A_u\).
Each term of \(X_\epsilon\) has right support under \(B\).
Its output word determines \(\epsilon\) on the first \(k\) sites and determines the nonempty set \(S'\) on the others.
The latter determines both \(u\) and \(l=|S'|\), even if some of the first \(k\) sites are unchanged.
Thus no two distinct terms are assigned the same word.

Fix a vector \(\mathbf i\) of indices in the expansion of \((\sum_i y_i x_i)^{\otimes N}\).
If each label \(l\) occurred at most \(l-1\) times on \(A_{(i_1,\ldots,i_k)}\), there would be at most \(M-1\) sites there.
This proves existence of a permitted choice, also for \(r=1\), when \(M=1\).
For a single such choice the corresponding \(Z_{\epsilon,\mathbf i}\) has right support under the selected output word, by \(x_i b=x_i\) at unchanged positions.
Every mismatched word gives zero.
On the matching term the site products are \(f x_{i_j}=x_{i_j}\) at changed sites and \(x_{i_j} b=x_{i_j}\) elsewhere.
Multiplication by the tensor of the \(y_{i_j}\) now gives exactly the summand indexed by \(\mathbf i\).
Each vector contributes once, regardless of how many choices it admits.
The left supports of \(y_i\) and the right supports of the \(Z_{\epsilon,\mathbf i}\) give \(Y_\epsilon=B Y_\epsilon P_\epsilon\).
This proves (1) simultaneously for every word, including the all-zero word, without any condition on mixed products \(y_i x_j\).

### Endpoint moves and exact selection

For either input symbol the words \((1,0),(1,1)\) give C379 v3 (2), including the opposite first symbol and the two distinct second symbols.
Both block bounds hold for a common sufficiently large \(L\) since \(a,c>0\).
At a last one of height zero the changed intervals are \([1-n,aL-n]\) and \([m-cL+1,m]\).
The strict length tests leave both central runs nonempty.
The two innermost changed symbols fix the new lengths exactly, even when a remaining length is one.
The reverse operation restores the entire constant block and its endpoint test reads the untouched exterior neighbor.
This test succeeds on the forward image.
The maps preserve the opposite length test, so composition in the order of C379 v3 (3) gives \(B'J=G'F=R\) and \(B'F=G'J=0\).
These support calculations apply to affiliated coefficients without specializing them to scalar bit sequences.

For \(M'=G'\) or \(F^*\), the output cylinder of lengths \((n,m)\) has only the possible input \((n-aL,m-cL)\).
The kernel projection of the corresponding output row contains the join of all excluded input cylinders, including the complement of the last ones.
Thus \(z=M'z\) forces \(z=0\) off the last ones and then on every length cylinder by induction on \(n\), starting with \(n\le aL\).
The cylinders exhaust the last ones because disjoint adjacent pairs have independent start events of positive probability in either direction.
Finiteness gives the two affiliated units \(1-M'\), and taking adjoints gives the required inverse for \(1-F\).

On an input cylinder \(P\), shortening makes the expansion of \((1-F)^{-1}JP\) finite.
For \(E F^j JP\) to survive, the lengths must be \((a,c)((j+1)L+\ell)\) with \(1\le\ell\le L\).
Conversely these lengths pass every preceding strict test and determine unique \(j,\ell\), including \(\ell=L\) at exact multiples of \(L\).
On this term \((G')^t F^j JP=F^{j-t}JP\) for \(0\le t\le j\), and the next power gives zero by \(G'J=0\).
Thus \((1-G')^{-1}\) also has a finite expansion on this term.
Multiplication by \(B'\) kills all terms except \(t=j\), which yields \(P\).
The separate \(E\) handles the first \(L\) multiples.
Equality on all input cylinders and the complement determines the affiliated operator by its right support.

### Kernels and intrinsic nonmembership

Transport by \(U_1\) gives the start selector and the truncated shift from C379 v3 produces the constant column on each selected cell.
The gradients with zero marked endpoints are exactly the mean-zero edge vectors by partial summation.
Thus \(g^*g+e\) is injective and \(\Pi\) removes the mean on each cell.
On the line with values \(m,-n\) the compressed bit has eigenvalue \(m/(n+m)\), while the two within-run mean-zero spaces and the constant vector give only endpoints.
Coprimality makes the interior eigenvalue \(c/(a+c)\) equivalent to \((n,m)=(ak,ck)\), and the column with values \(c,-a\) has squared norm \(kac(a+c)>0\).
For \(h\) the marked values vanish and the signed current is constant, say \(d_0\), so \((n-m)d_0=0\).
On equal runs the signed partial sums start and end at zero and give a nonzero column even at \(n=m=1\).
In both cases the operator formed by these nonzero columns on disjoint cells has right support \(C_0\) for the corresponding pair.
Adding \(1-C_0\) to the Gram element therefore gives an affiliated unit, and the range projection belongs to \(D_W\).

The product trace and the vanishing trace on nonzero shifts give the regular binary representation with both symbol probabilities positive.
In the periodic tests of [C173](../../claims/Yin_C_A0173_v1.md#periodic-specialization-of-a-proposed-rational-projection) and [C177](../../claims/Yin_C_A0177_v1.md#rational-and-nonrational-atoms), this full support permits transfer of every finite vector witness.
At height one for the vertex kernel and height zero for the edge line, the diagonal entries are nonzero precisely on \(n=m\) and \(cn=am\), respectively.
The latter test on \(n=ak,\ m=cs\) gives \(k=s\).
Multiplication by the nonzero pivot determinants preserves these diagonal patterns of unbounded array rank, contradicting the bounded rank from expansion across the two run boundaries.
This excludes both intrinsic kernel projections.
Intrinsic membership of the start selector would give the edge projection by the same binary column and Gram formula, so it too is excluded.

### Group application and sources

The simplicity conclusion of C1896 applies to the actual \(D_{K_i^m}\) for the full range of \(J,\Lambda,\Gamma_i,i,m\) stated here.
Indeed the one-column consequence of its compression estimate gives an invertible sum of conjugates of any nonzero projection in this ring, so its ideal contains the identity.
This works separately for \(p\) and \(1-p\) without a restriction on the group letters defining them.
Free product normal forms, projection onto the acting group with torsion-free base and generation by translates of the identity-site generators give the stated preservation properties when all inputs have them.
At a further cyclic wreath step with \(m=1\) the new group is directly of the indicated form.
For a finite power, \((K_i^m)\wr\mathbb Z\) embeds in \((K_i\wr\mathbb Z)^m\) by separating the coordinates and using the diagonal shift.
The subgroup inclusion preserves trace and actual inverses by right coset decomposition, so the recovered observations can also be used in that next power.

Under failure of [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract), the spectral tests of C414 have a successful index and the least such index is selected.
Its equation (4) gives a projection of trace \(1/2\) in \(D_{\mathbb Q}(F_e)\subseteq D_{F_e}\), which forces the finitely generated torsion-free group \(F_e\) to be nontrivial.
The comparison with C379 v3 part 3 for this original seed in \(F_e*\mathbb Z\) is valid.
This conditional example supplies no unconditional seed and the recovery does not establish regularity or the universal deletion in [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

The source coverage is sufficient for these uses.
I checked the selected decisions and the corresponding independent bindings in [R312 v2](Yin_R_A0312_v2.md#local-block-recovery), [R1860](Yin_R_A1860_v1.md#finding) and [R356](Yin_R_A0356_v1.md#fixed-word-problem).
I used those findings for unchanged inputs and checked the [division closure convention](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) and [finite-trace unit criterion](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) in the retained source inspections.
This review covers the whole C1897 argument and each direct use, without a new audit of the original papers or unrelated conclusions in the dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1897 v1 statement](../../claims/Yin_C_A1897_v1.md#statement) | All three assertions, both symbols, all prescribed words and sufficiently large block sizes, both kernels, every coprime positive pair and all indicated group powers. |
| [Finding](#finding) | [C1897 v1 argument](../../claims/Yin_C_A1897_v1.md#argument) | Whole proof including tensor faithfulness, slicing, (1)–(3), simultaneous decoding, endpoint moves, affiliated inverses, intrinsic exclusions and the conditional application. |
| [Finding](#finding) | [C379 v3](../../claims/Yin_C_A0379_v3.md#decision-reviewed-local-blocks) | Affiliated inclusions, substitution at (2), transport and cancellation in (3)–(6), both Gram formulas, binary obstructions and the original free cyclic extension. |
| [Finding](#finding) | [C1896 v1](../../claims/Yin_C_A1896_v1.md#decision-reviewed-compressions) | Simplicity of the actual division closure on the stated powers and wreath products, and preservation of finite generation and torsion-freeness. |
| [Finding](#finding) | [C414 v1](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Failure of complex strong Atiyah gives a selected index and equation (4) supplies the rational-coefficient projection in a finitely generated torsion-free group. |
