---
author: Yin
---

# Finite trees as obstructions to prescribed determinant limits

<a id="statement"></a>
## Simultaneous singularity or arbitrarily small nonzero determinants

Fix a finite number of colors.
Consider a finite or countably infinite list of fixed square matrix polynomials \(F_i\) of sizes \(m_i\) in selfadjoint letters, allowing the [affine pencils of F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and the [shifted scalar polynomials of F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).
Use the following finite witness for each \(i\).

* Take a nonempty finite tree, possibly a single vertex.
  Each edge carries one color and a nonzero real weight.
  Set \(B_j\) equal to the real symmetric matrix with those weights on edges of color \(j\), zero on all other off-diagonal positions, with arbitrary real diagonal.
* Require \(F_i(B)\) singular.

There exist [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered entries, strict upper second absolute moments \(1/n\), (L-off), (D-trunc) and the following properties.
Within each color at each size the strict uppers have identical laws, as do the diagonals separately.
The normalized strict upper magnitudes are bounded by a deterministic sequence tending to zero.
The normalized diagonals have vanishing absolute moments of every fixed positive order.
If all witnesses have zero diagonal, the arrays can have **identically zero diagonals**.
Under any coupling across sizes, on one event of probability one for every \(i\),
\[
                     \det F_i(W)=0\quad\text{eventually}.               \tag{1}
\]
The starting index may depend on \(i\).

Alternatively assume that for each \(i\), at every sufficiently large size some Hermitian tuple has invertible \(F_i\).
Let \(b_n\to+\infty\) be arbitrary.
There are arrays with a joint density in Hermitian coordinates, with the same entry conditions except that in the zero-diagonal witness case the **raw** diagonals are now uniformly bounded and tend to zero uniformly.
Almost surely simultaneously for each \(i\) eventually
\[
       0<\Delta_{m_i n}(F_i(W))
          :=|\det F_i(W)|^{1/(m_i n)}\le e^{-b_n}.                      \tag{2}
\]
These roots converge to zero also in every positive finite absolute mean.
The same free evaluation can have strictly positive Fuglede–Kadison determinant.

For an affine pencil injective at the free semicircular tuple the additional finite invertibility hypothesis in (2) holds by [generic invertibility](Yin_C_F0418_v6.md#generic).
The corresponding free log determinant is finite by the [affine determinant criterion](Yin_C_F0385_v15.md#statement).
For a nonconstant scalar polynomial shifted by any complex number, use the [finite free logarithm](Yin_C_F0385_v15.md#scalar) and its [word chain](Yin_C_F0385_v15.md#linearization), which has invertible auxiliary block at every tuple.
The full chain is injective at the free tuple, and its generic invertibility at large sizes transfers to the polynomial.
In these cases (1) and (2) defeat even the dimension-limsup equality.
Thus an exact singularity test alone cannot ensure convergence.

<a id="proof"></a>
## Replicating a tree while making every edge small

Fix a tree from the list and choose a root.
For an integer \(b\ge1\), start with one copy of the root.
For each copy of a vertex and each original child, attach \(b\) copies of that child to this parent.
All edges retain their color with weight divided by \(\sqrt b\), and diagonal values are copied unchanged.
The result is again a tree.
If \(v\) was at depth \(j\), let \(u_v\) be the unit vector constant and positive on its \(b^j\) copies and zero elsewhere.

For a child \(w\) of \(v\) with edge weight \(a\) of color \(l\), its contribution from \(u_v\) on each copy of \(w\) under the expanded \(l\)-th matrix is \(a b^{-(j+1)/2}\).
In the reverse direction each parent copy receives \(b\) equal terms from \(u_w\), totaling \(a b^{-j/2}\).
This shows that the span of the \(u_v\)'s is invariant for every color and realizes exactly the original tuple.
Hence the enlarged tuple is still a witness, by restricting to this common subspace tensored with the channels.
The same reasoning applies to an isolated component of a tuple on a larger vertex set.

<a id="laws"></a>
## A fixed stage of the array

At stage \(k\ge1\) include the first \(k\) trees or the whole list if shorter.
Enlarge them with a common \(b\) large enough that every new edge weight has modulus at most \(1/k\).
There are finitely many prescriptions at this stage.
In each color \(j\) list the distinct positive magnitudes \(a_{jr}\) needed.
Choose positive constants \(p_{jr}\) such that \(s_j=\sum_r p_{jr}a_{jr}^2<1\).
Use also a filling magnitude \(a_{j0}\in(0,1/k]\) distinct from the listed ones and \(p_{j0}=(1-s_j)/a_{j0}^2\).
This works for an empty list too.
Put \(d_j=\sum_{r\ge0}p_{jr}\).
For \(n\) large enough, the law at each strict upper position is
\[
        \mathbb P\{W_{j,uv}=\pm a_{jr}\}=p_{jr}/(2n)
            \quad\text{for each sign},\qquad
        \mathbb P\{W_{j,uv}=0\}=1-d_j/n.
\]
Use independent real entries, extended by symmetry.
The laws are centered with the required second moments.

Use independent centered real diagonal entries, independent also of the strict uppers.
Assign positive masses to zero and all required diagonal values and their negatives, symmetric about zero, with total nonzero mass at most \(1/k\) and \(k\)-th absolute moment at most \(1/k\).
This is possible by finiteness.
Use only zero if there are no nonzero prescriptions.
All magnitudes at this stage are bounded by a fixed number, and the moments of diagonal orders \(0<r\le k\) are at most \(2/k\) by splitting at one.

<a id="count"></a>
## Occurrence of a prescribed component

Fix one enlarged tree of this stage, with \(v\) vertices.
Join two vertices of the random graph whenever some strict upper entry on the pair is nonzero.
Count by \(M\) the components realizing exactly this tree, including colors, weights, zeros in all other entries on the component, and the prescribed diagonals.
For any injection of the vertices into the \(n\) sites, realization with this labeling and isolation requires \(v-1\) specified nonzero strict uppers, a finite number of diagonal values, and at most \(O_k(n)\) zero strict uppers in positions meeting the image.
Here all constants may depend on the whole stage.
Independence and the laws just chosen give probability at least \(c_k n^{-(v-1)}\), since each required strict upper zero has probability at least \(1-\max_j d_j/n\).
There are \(n(n-1)\cdots(n-v+1)\) injections and each component contributes at most \(v!\) such labelings.
Thus \(\mathbb E M\ge c'_k n\) for all large \(n\), also for one vertex.

Expose one independent entry at a time, including diagonals, and take the martingale of conditional expectations of \(M\).
An altered edge entry changes the count by at most two, since only components meeting the endpoints can be gained or lost.
An altered diagonal changes it by at most one.
Thus the martingale differences have modulus at most two.
For a strict upper in color \(j\) the conditional variance of a difference is at most \(4d_j/n\), by comparison with the conditional expectation when that entry is zero.
For a diagonal use one.
The sum of these deterministic bounds is at most \(C_k n\).

For \(0<t\le1/2\) apply \(e^x\le1+x+2x^2\) when \(|x|\le1\) to minus \(t\) times each difference.
Iterating conditional expectations yields
\[
           \mathbb P\{M=0\}
               \le\exp(-tc'_k n+2t^2 C_k n).
\]
At small fixed \(t=t_k>0\) this is exponentially small.
Choose strictly increasing deterministic \(N_k\ge k\) such that at stage \(k\) for all \(n\ge N_k\) the laws are valid, all entry magnitudes are at most \(n\), and the probability that even one of the included trees is absent is at most \(e^{-\sqrt n}\).
Use this stage for \(N_k\le n<N_{k+1}\).
For the finitely many earlier sizes use independent signed entries of modulus \(1/\sqrt n\) above a zero diagonal.
Since the stage tends to infinity, the vanishing bounds in the statement hold, which imply both Lindeberg and diagonal truncation.
Summability proves (1) under every coupling.

<a id="smoothing"></a>
## A density with arbitrarily small determinant roots

Let \(U\) denote the constructed arrays.
Take independent Hermitian colors \(G\), independent of \(U\), with independent entries in the upper triangle, uniform on the disk of radius \(\sqrt{2/n}\) for the strict uppers and uniform on \([-1/\sqrt n,1/\sqrt n]\) for the diagonals.
For \(0<\eta_n\le1/n\) replace \(U\) by
\[
                         W=(U+\eta_n G)/\sqrt{1+\eta_n^2}.
\]
This preserves the strict upper second moments and gives a density at each size.
All asserted smallness and moment conditions follow from the bounds on \(G\).
The determinant polynomial for any one \(F_i\) is nontrivial in the real Hermitian coordinates at all sufficiently large sizes by assumption.
Its zero set is null by iterating the one-variable polynomial test and Fubini, so the strict positivity in (2) holds simultaneously as stated.

At a given size the support of \(U\) is finite and \(G\) ranges over a compact set.
On every outcome of \(U\) with all the specified components of its stage, every included determinant root vanishes at \(\eta_n=0\).
By uniform continuity at this fixed size and finiteness of the stage we can choose \(\eta_n>0\) deterministically so that the asserted upper bounds in (2) hold on all these outcomes uniformly in \(G\).
Use any permitted positive value before the first stage.
This proves (2) by the same summable estimate.
For each fixed polynomial the roots are bounded by its evaluated norm, at most \(C_i n^{C_i}\) for all outcomes by the entry bound and fixed degree.
Thus in every positive finite moment the exceptional contribution tends to zero by the bound \(e^{-\sqrt n}\), and the other contribution tends to zero by (2).

## Current assessment

[Selected decision](#decision-trees-reviewed)

## Assessment history

### Decision trees-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:21 |
| status | open |
| reason | Lifting each finite tree to repeated branches preserves its action. The same concentration bound supports countably many prescribed obstructions and their continuous perturbations. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tree obstructions](#statement) | Quantifiers, singular and nonsingular alternatives, and determinant-root limits. |
| argument | [Repeated branching](#proof) | Invariant copies of all original colored matrices. |
| support | [Entry laws](#laws) | Common distributions at a fixed stage and diagonal moment choices. |
| support | [Component concentration](#count) | Counting embeddings, bounded increments and the deterministic schedule. |
| support | [Continuous perturbation](#smoothing) | Preservation of small roots uniformly at each size and disappearance of exact zeros where permitted. |
| dependency | [Affine pencils of F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Prescribed affine determinant problem. |
| dependency | [Shifted scalar polynomials of F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar determinant and limsup problem. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular arrays with Lindeberg and minimal diagonal control. |
| dependency | [Generic invertibility](Yin_C_F0418_v6.md#generic) | Eventual nontrivial determinant polynomial for a free-injective affine pencil. |
| dependency | [Affine determinant criterion](Yin_C_F0385_v15.md#statement) | Finite free logarithm of that pencil. |
| dependency | [Finite free logarithm](Yin_C_F0385_v15.md#scalar) | Strictly positive free determinant of a nonconstant shifted scalar polynomial. |
| dependency | [Word chain](Yin_C_F0385_v15.md#linearization) | Transfer of invertibility by the auxiliary unitriangular block. |

### Decision trees-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:24 |
| status | proved |
| reason | The repeated branches give a common invariant copy for every color. The inspection confirms the deterministic choice of stages, the summable probability bounds and both perturbation conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Tree obstructions](#statement) | Quantifiers, singular and nonsingular alternatives, and determinant-root limits. |
| argument | [Repeated branching](#proof) | Invariant copies of all original colored matrices. |
| support | [Entry laws](#laws) | Common distributions at a fixed stage and diagonal moment choices. |
| support | [Component concentration](#count) | Counting embeddings, bounded increments and the deterministic schedule. |
| support | [Continuous perturbation](#smoothing) | Preservation of small roots uniformly at each size and disappearance of exact zeros where permitted. |
| dependency | [Affine pencils of F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Prescribed affine determinant problem. |
| dependency | [Shifted scalar polynomials of F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar determinant and limsup problem. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular arrays with Lindeberg and minimal diagonal control. |
| dependency | [Generic invertibility](Yin_C_F0418_v6.md#generic) | Eventual nontrivial determinant polynomial for a free-injective affine pencil. |
| dependency | [Affine determinant criterion](Yin_C_F0385_v15.md#statement) | Finite free logarithm of that pencil. |
| dependency | [Finite free logarithm](Yin_C_F0385_v15.md#scalar) | Strictly positive free determinant of a nonconstant shifted scalar polynomial. |
| dependency | [Word chain](Yin_C_F0385_v15.md#linearization) | Transfer of invertibility by the auxiliary unitriangular block. |
| review | [Independent review](../audits/reviews/Yin_R_F0468_v1.md#finding) | All tree, law and conditioning statements, the full list quantifier, positive moment bounds and the affine and scalar applications. |
