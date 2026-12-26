---
author: Yin
---

# Independent review of the recovery of exceptional row coefficients on direct powers

## Finding

At 2026-12-26T15:33 UTC I found the full [statement](../../claims/Yin_C_A1971_v1.md#statement) and [argument](../../claims/Yin_C_A1971_v1.md#argument) of [C1971 v1, initial decision](../../claims/Yin_C_A1971_v1.md#decision-initial) correct, including (10) and (11).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary inputs without development discussions, drafts, defenses or prior verdicts on C1971.
I then checked the selected decisions and the declared review relationships and coverage of the direct Claim inputs.
All eight select proved arguments with independent coverage of the passages used below.
I checked those interfaces and the deductions in C1971, without repeating the full proofs of unrelated assertions or recursively reviewing the sources of those Claims.
The Task supplies the trace convention and the scope of the open question.
The test leaves the vanishing of the product kernel unresolved and gives no completion of A0001.

### The two minima

For the left regular representation, C892 gives a square matrix of rank \(n-a\) with \(0<a<1\).
Deleting one row decreases rank by at most one and gives integer rank at most \(n-1\), hence exactly \(n-1\), also for the empty deletion matrix at \(n=1\).
The rank drop excludes an empty row.
A single term killing the entire kernel would put the kernel in a proper coordinate hyperplane, excluded by C892.
The argument of C1964 for uniqueness uses just the two minima at this step.
Given two different coefficient ratios for a relation annihilating \(P\), subtracting each ratio times the original row gives two shorter rows whose difference is a nonzero multiple of the original.
At least one acts nontrivially on \(K\), while killing \(P\), giving a forbidden rank strictly between \(n-1\) and \(n\).
This argument is unchanged by undoing the common row translation in C1964.

Consequently a shorter nonzero row cannot vanish on \(K\), and the integer rank after replacement must be \(n\).
Its restriction to \(K\) has trivial kernel and image of dimension one in \(U_G\), hence is onto by faithfulness and the range projection formula.
Any further relation on a nonzero submodule of \(P\) could be shortened by cancellation against the original relation, contradicting injectivity.
These checks justify the single affine chart, the exclusion of zero coordinates and \(a_c<1\) for each \(c\) at the minimum.

### Product ranks and the determinant

In (4) both subgroup inclusions preserve ranks, also after taking the product with the second group.
C1025 gives the ICC enlargement, and applying C1024 with the entire bounded factor as initial ring gives its full affiliated algebra by bounded fractions.
This is a simple rank-complete regular ring with center \(\mathbb C\).
Substitution is a unital ring map because the tuple commutes internally and with that first factor.
The normalized product rank therefore pulls back to a Sylvester rank even for an unbounded nonnormal tuple.
C1034 (2) bounds that rank below by the integral of the residue ranks, and C1035 gives \(r_{\mathfrak p}\ge r_{\mathfrak m}\) for \(\mathfrak p\subseteq\mathfrak m\).
The closed point rank is the original scalar specialization rank by uniqueness and the trace-preserving inclusion.
I checked and accept [Theorem 10.34.1(1), item 00FW](../../literature/pdf/The26b/00FV--20261125.html#00FW) at the statement level.
Its finite extension is trivial over \(\mathbb C\), also for a quotient with one inverse adjoined since that algebra is still of finite type.
I did not re-audit the source proof.

The forward alternation calculation uses only the tensor identity from C96 and positivity of \(\tau(p)^l\).
For the converse, the product \(HA\) expands a determinant with one column replaced.
Each cofactor commutes with the deleted row, so this gives \(\Delta I\) in the stated order.
The left inverse is two-sided since a split injection of this finite free module into itself has image of full dimension.
In the double sum the order \(C_iC_j\) gives \(\sum_j A_{qj}y_p C_j=y_p y_q\), and the reverse order gives \(y_q y_p\).
The complementary minor with sign \((-1)^{p+q+u+v}\) extracts the determinant with columns \(u,v\) replaced in order by \(i,j\).
Repeated columns cancel in pairs, leaving \(\Delta[C_u,C_v]=0\).
This covers the empty complementary minor and needs no commutation within a row.
In the last-row expansion the sign for \(j<l\) is \((-1)^{l+j+l-1-j}=-1\).
The induction hypothesis makes \(\Delta'\) a unit, so factoring it on the left gives \(X_l^{(l)}-\sum_{j<l}X_j^{(l)}C_j\) with the commuting \(C_j\) of (5).
All scalar substitutions in this expression are units by the full scalar assumption, so (4) gives a unit.
The case \(l=1\) is immediate.
This establishes the unrestricted equivalence for (3), independently of the two minima.

### Elimination, degrees and characters

By C453 the intersection of the first kernels in (1) is the product projection module.
Applying the inverse of \(V\) in all factors other than \(q\) on the output of the \(q\)-th row equation gives (6) after the input change \(V^{\otimes m}\).
The first \(r\) equations give a graph over the full first unknown, hence \(b_r=1\).
Prescribing \(v_j=c_jv_0\) cuts this graph down by the product of the \(r\) kernel projections in (7).
Interpolation separates any finite collection by a module direct sum, with no orthogonality requirement.
The dimensions \(a_c^r\) sum to at most one, so each positive threshold selects finitely many points and a positive supremum is attained.
On the remaining factors the scalar stack has rank \(1-a_c^{m-r}\).
Applying (4) and using the direct sums of product solutions gives both bounds in (2).
The bounds squeeze the roots also at the endpoints zero and one for the more general lists.
In the scalar case the common right factor \(V^{\otimes k}\), column sign and multiplication on the left by the inverse of the smaller determinant all preserve rank, giving the asserted equality at the minimum.

An automorphism fixing \(F\) fixes all other rows, and C1025 preserves the rank of the whole replacement matrix over \(G\) under this automorphism.
Distinct conjugate tuples contribute the same positive \(a_c^r\).
A transcendental coordinate would have infinitely many translates, whereas for algebraic coordinates all embeddings extend and characteristic zero makes the orbit size the simultaneous degree in (8).
For (9) left and right translations preserve the coefficient count position by position.
Disjoint blocks inherit the shorter-list condition, and right cosets preserve the kernel trace on the label subgroup.
The twisted row has normalized coordinates \(-\chi(\bar g_j)\) for the nonidentity blocks.
These determine the character since the blocks generate the quotient, so (2) bounds the number of characters by \(a^{-d}\).
The finitely generated abelian group decomposition then gives (9), including the trivial quotient for \(d=0\).
Adjunction preserves the two minima and conjugates the coefficient fields, with \(F(G)\) real, justifying the column versions.

### The contribution of each direction

For an invariant module \(W=pU_{G^m}\), invariance gives \(C_jp=pC_jp\).
Compression thus respects all products of the tuple, including powers used for kernels and images, without assuming \(pC_j=C_jp\).
For \(p\ne0\) the product corner has unit \(p\otimes I\) and trace normalized by \(\dim W\).
In particular the normalized nullity of the new equation there is \(h(W)/\dim W\).
If a prime has nullity \(\delta>0\), all closed points over it have nullity at least \(\delta\).
The set of these points is finite and nonempty by (2) and the weak Nullstellensatz.
Inverting a coordinate product missing the prime would give a closed point outside this set.
Primality therefore forces one scalar value for each coordinate, so this prime is maximal.
The resulting integral bound only involves countably many closed points, each measurable by finitely many coordinate equations.

On the kernel of \((T_m-l(c))^j\), C1034 (1) gives zero mass to \(D(l-l(c))\).
Separation of the exceptional points leaves only \(c\) in the nullity bound.
Extending this kernel to one more copy and imposing the last equation gives exactly the corresponding kernel on \(E_{m+1}\) by preservation of kernels under extension.
Taking increasing limits proves the inequality in (10).

For the finite threshold product \(D\) in the proof, write \(d_j=\dim W_j\) and \(d_\infty=\lim_j d_j\).
On \(W_j\ne0\) the normalized rank of \(D^i\) is \(d_{j+i}/d_j\), so the zero set has mass \(1-d_\infty/d_j\).
Using \(a_c\le1\) on it and \(a_c<\epsilon\) off it gives
\[
                 h(W_j)\le d_j-d_\infty+\epsilon d_j.
\]
This also holds for a zero image.
Since \(D^j\) commutes with the new equation, its image on \(E_{m+1}\) lies in the kernel counted by \(h(W_j)\).
Its kernel on \(E_{m+1}\) splits by the relatively prime powers for the finitely many selected values.
Thus the error after taking \(j\) to infinity is at most \(\epsilon b_m\), without interchanging an infinite direct sum with a kernel.
Letting \(\epsilon\) tend to zero proves the equality in (10) starting at \(r+1\).
Summing the recursion gives \(b_{m+1}\le a_* b_m\), including at \(r\) since \(\sum_c w_{r,c}\le1\).
For \(a_*>0\) the terms \(w_{m,c}/a_*^m\) are bounded by \(a_*^{-r}w_{r,c}(a_c/a_*)^{m-r}\), which vanishes in the limit for \(a_c<a_*\).
The summable majorant \(a_*^{-r}w_{r,c}\) gives (11) by dominated convergence, and the product solutions give \(\ell_c\ge1\).

Finally the two-label test reduces to invariance under an infinite-order translation in the torsion-free case.
For order \(h\) the \(h\) constant frequency tuples have total mass \(h^{1-m}\).
In the Jordan example the difference of the nilpotent parts has image spanned by the first basis tensor and the antisymmetric mixed tensor, of normalized rank \(2/4\).
These checks confirm the stated sharpness and the distinction between simple and generalized eigenspaces at the indicated scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1971 v1 statement](../../claims/Yin_C_A1971_v1.md#statement) | Both minima, the general lists and scalar equivalence, row and column conclusions, degree and quotient bounds, higher powers and limits. |
| [Finding](#finding) | [C1971 v1 argument](../../claims/Yin_C_A1971_v1.md#argument) | Whole argument through (11), including cofactor order, nonnormal substitutions, the two corner comparisons, examples and limitations. |
| [Finding](#finding) | [C892 v1](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size, defect, deletion rank and exclusion of a missing coordinate at the canonical trace. |
| [Finding](#finding) | [C1964 v1](../../claims/Yin_C_A1964_v1.md#decision-reviewed-finite-coefficients) | Uniqueness of relations on the original positions by the two shorter rows. |
| [Finding](#finding) | [C453 v1](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated projection modules, rank additivity and preservation of kernels, images and inverses on extension. |
| [Finding](#finding) | [C96 v1](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | The forward tensor kernel implication only. |
| [Finding](#finding) | [C1025 v1](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | ICC enlargement in (4) and coefficient automorphism invariance in (8). |
| [Finding](#finding) | [C1024 v1](../../claims/Yin_C_A1024_v1.md#decision-reviewed-factor-field) | Full affiliated algebra of the enlarged factor as a simple complete regular ring with scalar center. |
| [Finding](#finding) | [C1034 v1](../../claims/Yin_C_A1034_v1.md#decision-reviewed-central-measure) | Integral rank lower bound and masses of principal opens for the normalized product and corner substitutions. |
| [Finding](#finding) | [C1035 v1](../../claims/Yin_C_A1035_v1.md#decision-reviewed-specialization) | Prime rank dominates closed specialization for the stack and for the single new equation. |
| [Finding](#finding) | [The26b U2](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Residue fields of closed points are finite extensions of the base, including after localization by one product over the complex numbers. |
