---
author: Yin
---

# Independent review of the two bounds for removing scalar parameters

## Finding

At 2026-12-26T18:06 UTC I found the full [statement](../../claims/Yin_C_A1986_v1.md#statement) and [argument](../../claims/Yin_C_A1986_v1.md#argument) of Yin_C_A1986_v1 correct for the [initial decision](../../claims/Yin_C_A1986_v1.md#decision-initial) dated 2026-12-26T18:05 UTC.
I reviewed this version for Yin in a separate context and took no part in developing the proof.
I formed my mathematical findings from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs, without drafts, development discussion, author defenses or previous verdicts on this claim.
I then checked the exact decision inputs and the direct dependencies' selected decisions and review coverage.
Both bounds transfer an integrality hypothesis on a finite power to the indicated specializations.
Rational integrality on the required powers remains open in the generality of A0001.

### The square and the affine pencil

With the regular trace summed on matrix diagonals, rank and nullity add to the number of columns.
After eliminating a maximal invertible square over the affiliated algebra, a zero remainder would give integer rank.
Any unit entry of the remainder would enlarge the square by one row and one column.
Thus a nonzero residual entry has rank strictly between zero and one by faithfulness and finiteness.
Bordering by its indices gives the required \(p\)-square even when the initial block is empty.

With all other scalars fixed, the affine pencils used in the recursion have bounded coefficients, including after each block expansion.
For \(M>1\) distinct integers the degree-one calculation in C22 gives \((M-1)\rho\le\sum_a\operatorname{rk} B(a)\), where \(\rho\) is the supremum over complex parameters.
If all integer evaluations in question had rank at most \(p-1\), then \(M(\rho-p+1)\le\rho\) for arbitrarily large \(M\), impossible since \(\rho>p-1\).
If every nonnegative integer evaluation has integral rank, a rank above \(p-1\) gives an affiliated inverse at some such integer \(a\).
For \(t\ne a\) put \(C=-(t-a)B(a)^{-1}L\).
On \(\ker B(t)\) the equation gives \(CRv=v\), and on \(\ker(X-\lambda I)\) one has \(RCy=-(t-a)\lambda y=y\) and \(B(t)Cy=0\).
These inverse maps preserve the fractional dimension.

### Invariant prefixes and mixed moments

The intersection defining \(K_h\) is a projection module, since an affiliated column belongs to each kernel precisely when its range projection is below their meet.
Shifting \(q\) proves invariance.
In a length-\(j\) chain every iterate of every entry belongs to the span of the chain.
Hence imposing the prefix on all entries is equivalent to taking the order-\(j\) kernel on \(K_h\) via the last entry.
Projection onto the \(h\)-th coordinates has exactly the chains in \(K_{h-1}\) as kernel.
Writing \(E_j\) for the image and \(E_0=0\), we get \(u_{\mu,j}=\dim E_j-\dim E_{j-1}\).
Prepending zero embeds \(E_{j-1}\) into \(E_j\), while deleting the last coordinate maps \(E_j\) into \(E_{j-1}\) and loses at most one dimension.
The first fractional prefix therefore gives \(0<u_{\lambda,1}<1\).
Polynomial separation of finite sets of distinct generalized roots gives the bound of C992 on the sum of all increments, at most \(\dim K_h\le k\) here.
This also gives countable support and absolute convergence of the mixed products, whose other factors are bounded by \(k\).

For each factor \(i\) in (6) there is a different factor \(r\).
Commutation and the equations give \(X_i^q z=X_r^q z\) for every \(q\), and \(P_{h_i}^{(i)}\) fixes the latter.
The normal factor inclusions preserve the kernel projections and their countable meets by the affiliated calculus of C453.
The resulting projections on separate factors commute, so their intersection is exactly the product module, including the zero case.
On this module C1984 (3) applies with the original corner traces.
Indeed the common shift on two finite chains has length the minimum of their lengths, so adjoining further factors counts the product of multiplicities reaching the same level \(j\).
C453 (1) on the first \(b-1\) factors' common kernel and the last factor accounts for the entire kernel.
Neither argument requires division over the remaining scalar parameters.

If all mixed dimensions were integral, the signed expansion would make every power sum of orders \(2,\ldots,m\) integral.
At \(m=2\) the second moment lies strictly between zero and one since \(k=1\).
For \(m=2a'+1\ge3\), \(f(u)=u[u(1-u)]^{a'}\) uses only available powers and has positive integer sum at most \(k4^{-a'}\).
For \(m=2a'+2\ge4\), both \(uf(u)\) and \((1-u)f(u)\) use available powers and have positive integer sums with the same combined bound.
Both parities force \(k\ge2^{m-1}\), whereas the chosen \(m\) gives \(k<2^{m-1}\).

### Widths and labels

Projection to \(z\) identifies the expanded kernel with (6), since each lift is uniquely \(w_i=(B(a)^{(i)})^{-1}L^{(i)}z\).
The inverse occurs only in this verification.
All displayed equations for the enlarged matrix use rational group-ring entries and the remaining affine variables.
Restricting rows and columns restricts the two outside indices of each factorization.
For width \(d\) the new coefficient has \(b\) disjoint copies of that product, each with multiplicity \(k^{b-1}\), giving width \(bk^{b-1}d\) by a direct sum and zero padding.
Within each product the two factors still refer to the same original coordinate.
Thus later integer evaluations can introduce only copies of the original products, and the lift equations use just the individual factors and scalar identity entries.
The integer branch costs one copy and no increase of width.
Induction using monotonicity gives (2), and inclusion into a larger direct power preserves regular ranks by the product trace.

For \(d_i\le n\), one has \(\log_2(nF_i)\le\log_2 u_i+m_i(u_i-2)\).
Since \(u_i\ge2\) and \(2+\log_2 u_i\le2u_i\), this gives \(u_{i+1}\le u_i^2\) and the geometric sum of exponents in (3).
At unit widths the successive effective widths \(1,2,24\) give \(2\cdot3\cdot6=36\).

### Monomial spaces

C96 applies on every power through \(J'\) by subgroup inclusion.
For a nonzero scalar combination of at most \(J'\) elements of \(D\), choose a complex basis of their span from those elements.
At that arity the alternating tensor is a unit and kills the tensor power of the kernel projection, forcing its trace to vanish.
This gives precisely the unit test needed twice below.

The scalar monomials commute with \(D\), so left multiplication by an entry in \(V_1\) maps \(V_l\) right \(D\)-linearly into \(V_{l+1}\).
Translation preserves the graded lexicographic order and carries a discarded monomial's dependence to a dependence on earlier monomials.
Every predecessor of a retained index is therefore retained.
The weights of the predecessors of a degree \(l+1\) index sum to \(l+1\), and a degree \(l\) index receives at most \(l+s\).
Dividing by the consecutive counts of all monomials gives the nonincreasing fractions in the argument.
Writing \(N_i=\binom{i+s-1}{s-1}\), we have \(v_l\ge(h_{l+1}/N_{l+1})\sum_{i=0}^l N_i\).
The sum equals \(\binom{l+s}{s}\), which gives (7) even when \(h_{l+1}=0\).

With \(l=(n-1)s\), one has \((p-1)s<l+1\).
The solution space consequently has dimension at least \(v_l-(p-1)h_{l+1}>0\).
Every nonzero solution has \(w\ne0\), and \(v_l\le\binom{ns}{s}\le n\binom{ns}{s-1}\) makes \(w\) a unit.
Right multiplication by this unit preserves the rank of the residual entry \(S\), so the output map is injective and every nonzero output has fractional rank.
Its image has codimension at most \(p h_{l+1}\).
Imposing \(q-1\) zero coordinates on an image of dimension \(q\) leaves a nonzero output with at most \(1+p h_{l+1}\le J'\) terms.
C96 makes this output a unit, a contradiction.
For \(n=1\) the empty block and \(l=0\) give \(J'=s+1\).
No independence of scalar values is assumed, and division by a nonzero scalar in the homogeneous case preserves rank.
Only the recursive construction gives the label restriction.

### Sources and scope

I checked the statement and argument bindings in [R53](Yin_R_A0053_v1.md#whole-argument-finding), [R132 v1](Yin_R_A0132_v1.md#whole-finding), [R395](Yin_R_A0395_v1.md#tensor-differences), [R950](Yin_R_A0950_v1.md#finding) and [R1951](Yin_R_A1951_v1.md#finding) against the fixed decisions below.
The division criterion uses Lück and Linnell, Definition 2.2 and Theorem 2.3(3), at the rational torsion-free scope checked in R132 v1.
The affiliated operations use [Anantharaman and Popa, Theorem 7.2.8](../literature/Miy26/Yin_U004.md#miy26-u004) at the finite tracial scope checked in R395.
I accepted these established inputs at their recorded depth without re-auditing the original external proofs.
I found no missing source or unresolved mathematical premise for either bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1986_v1.md#statement) | All quantifiers, both coefficient classes, support restriction, (1)–(4), examples and homogeneous reduction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1986_v1.md#argument) | Whole proof including square selection, integer evaluation, prefix restrictions, mixed moments, lifting, recursive estimates and both unit tests in the monomial argument. |
| [Finding](#finding) | [C96 v1](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Division on the relevant powers and alternation at the actual arity of each nonzero scalar combination in the second proof. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Projection modules, trace dimensions, normal inclusions, independent affiliated copies and the full two-factor formula underlying the joint kernel. |
| [Finding](#finding) | [C22](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Degree-one finite deficit bound for bounded pencils at distinct nonnegative integers. |
| [Finding](#finding) | [C992](../../claims/Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Countability and total increment bound on a projection module with its original trace. |
| [Finding](#finding) | [C1984](../../claims/Yin_C_A1984_v1.md#decision-reviewed-logarithmic-powers) | Joint kernel formula (3) on independent corners, the chain image comparison and the two parity estimates, with the mixed tests verified here for arbitrary remaining scalars. |
