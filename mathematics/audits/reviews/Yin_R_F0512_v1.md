---
author: Yin
---

# Independent review of regularization with prescribed row and column spaces

## Finding

At 2026-12-16T02:16 UTC I independently checked the whole argument of [Yin_C_F0508_v1](../../claims/Yin_C_F0508_v1.md#statement) as an isolated agent outside proof development.
I formed my findings from the candidate, its mathematical inputs and the relevant Task scope without development discussion, author defenses or prior review conclusions.
I then checked the [independent finding on the algebraic estimate](Yin_R_F0510_v1.md#finding) and verified the clarification that the two polynomial representatives are fixed per matrix across all levels and sheets.
Formula (1), positivity, coordinate independence and both algebraic assertions hold.

### Dimensions and regularization

The selected wedges span the top exterior power of the prescribed space wedged with the appropriate exterior power of its complement.
Changing adapted orthonormal bases therefore acts unitarily on each selected block, preserving \(S_k\) and \(B\).
For rows \(I\) and columns \(J\) of an order \(m-j\) minor, the complementary inverse minor has rows \(J^c\) outside \(X\) and columns \(I^c\) outside \(Y\).
This gives every order \(j\) minor of the \((m-a)\)-by-\((m-b)\) compression once.
In singular bases the weighted sum of squares divided by \(|\det M|^2\) is \(\prod_i(1+t^2s_i(C)^2)\).
For unrestricted minors the sum on \(A\) is \(\prod_i(t^2+s_i(A)^2)\), even if \(A\) is singular.

An entry change in a complementary row and column adds the change times a cofactor to each affected minor.
The weight ratio is \(1/t\), and reinsertion recovers the index pair, giving the reversible norm bound even at zero.
For projections \(E,F\), replacing \(P\) by its first \(j-1\) singular terms in \(EPF\) gives a rank below \(j\) and error at most \(s_j^\downarrow(P)\).
The kernel of this approximation intersects the span of the first \(j\) right singular vectors of \(EPF\) nontrivially, so \(s_j^\downarrow(EPF)\le s_j^\downarrow(P)\).
At rank at most \(d\) the factors \(1+s_j^\downarrow(EPF)/t\) therefore give (4).

The vanishing block sends \(X^\perp\) into \(Y\) under \(M_*\) and \(Y^\perp\) into \(X\) under \(M_*^*\).
The extra dimensions needed on the domain and range sides are at most \(b\) and \(a\), so both spaces can be padded to \(d\le m\).
For \(D_1-D_0\) the projection differences have ranks \(d-b,d-a\), and both resulting changes vanish in the prescribed rows and columns.
For \(P-D_0\) both unrestricted changes have rank at most \(d\).
Since \(F_t(M)\ge|\det M|\), the comparisons keep \(F_t(M_*+D_0)\) positive.
Only balanced minors survive in each direct summand, so the weights factor and the large summand cancels.
The small factor lies between \(t^d B(M_*)\) and \(B(M_*)\), with \(B(M_*)>0\), and the zero block of \(D_0\) contributes \(d\log t\).

The complementary diagonal of \(D_1\) pairs at most \(\min(m-a,m-b)\) rows and columns even when their actual indices differ.
For a fixed subset of pairs, deletion is injective and keeps both prescribed sets.
The product of the chosen singular values is at most \(e^{H_d(P)}\) through order \(d\).
Summing norms over subsets gives the binomial factor for addition and subtraction, hence positivity of \(B(M)\).
The four comparisons, two small-block terms and last expansion give the coefficients \(6d\) and \(5\) in (1).
At \(d=0\) there is equality with \(M=P\) and \(B=1\).
At \(d=m\) the large block is empty, and a zero-dimensional complement leaves only order zero for the exterior norms of \(C\).

### Moving spaces and uniformity

The column representative \(x\) is a multivector and the row representative \(y\) a multicovector.
The latter represents the rows whose adjoints span \(Y\), so bilinear evaluation introduces no conjugated algebraic coefficients.
Changing the two full coordinate wedge bases acts unitarily on the list of evaluations.
In adapted coordinates each surviving completion occurs once with common modulus factor \(\|x\|\|y\|\).
Thus \(Z_k\) has the claimed norm and degree at most \(kL+2u\) for entry degree bound \(L\).
The concatenation through order \(d\) is nonzero by positivity, and the concatenation from order \(m\) downwards is nonzero already at order \(m\).

The common representatives matter.
Choosing them afresh at each point would allow \(a=1,b=0\), \(M=\operatorname{diag}(e^r,1)\) and \(X\) equal to the two different coordinate lines on opposite half-disks with pointwise degree zero.
Then \(\log B\) takes values \(r\) and zero on sets of equal area, precluding a uniform centered bound as \(r\) grows.
With fixed representatives the three logarithms for \(B\) have sheet maximum estimates with degree plus one \(O(1+d+u)\).
Subtracting their respective constants gives one center independent of disk and sheet.
The exponential estimate gives every stated finite moment and the local replacement after division by \(n\) when \(d+u=o(n)\).

For \(q=\min(h,m)\) the largest exterior operator norm through order \(q\) is \(e^{J_h(C)}\) since order zero is included and factors below one can be dropped.
The squared Hilbert–Schmidt norm of order \(j\) is at most \(\binom mj\) times the squared operator norm, also for orders exceeding either dimension.
For \(q>0\) the logarithm of the binomial sum is at most \(\log(q+1)+q\log(em/q)=o(n)\) by monotonicity up to \(m\), \(m=O(n)\) and \(q=o(n)\).
It vanishes at \(q=0\).
All degree bounds including that for \(\det M\) are now \(O(n)\).
After division by \(n\) a fixed positive exponent works for each centered term and Hölder gives a common positive exponent for their sums and differences, including subtraction of the determinant term.
This uses the algebraic vector estimate directly and requires no constant multipliers for the moving projections.

### Sources and scope

I checked [Meckes, Theorem 2.1, printed and PDF p. 7](../../literature/pdf/Mec19.pdf#page=7) in the 27 April 2019 notes and accept its statement for complex rectangular maps without reviewing the source proof.
For Jacobi's identity I checked the local argument and complementary indices in F0506 and reused the attribution check in its independent finding.
The same finding covers the unchanged algebraic estimate, including uniformity in the normed space and across exceptional levels up to null sets.
I found no unresolved source requirement for the new argument.
F0505 supplies the comparison with compatible spaces only.
This review establishes no random convergence or completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0508_v1.md#statement) | Dimensions, independent spaces, positivity, invariance, (1), both algebraic bounds and local replacement. |
| [Finding](#finding) | [Weighted minors](../../claims/Yin_C_F0508_v1.md#variation) | Complementary orders, rectangular compression, singular products and reversible rank-one estimates. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0508_v1.md#separation) | Enlarged spaces, four projected changes, factorization, positivity, truncation and constants. |
| [Finding](#finding) | [Algebraic representatives](../../claims/Yin_C_F0508_v1.md#algebraic) | Bilinear wedge evaluations, exact norms, degrees, truncation error and uniform exponential estimates. |
| [Finding](#finding) | [Compatible spaces](../../claims/Yin_C_F0505_v1.md#statement) | Scope of the comparison only. |
| [Finding](#finding) | [Potential comparison](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application of the deterministic estimate only. |
| [Finding](#finding) | [Algebraic estimate](../../claims/Yin_C_F0506_v1.md#statement) | Fixed field and generators, finite-dimensional targets, sheet maximum and global centering. |
| [Finding](#finding) | [Uniformity argument](../../claims/Yin_C_F0506_v1.md#product) | Dependence on degree and independence of target dimension and coefficient sizes. |
| [Finding](#finding) | [Inverse minors](../../claims/Yin_C_F0506_v1.md#inverse) | Complementary index order and endpoint conventions. |
| [Finding](#finding) | [Centered bounds](../../claims/Yin_C_F0506_v1.md#limit) | Sequence exponent and fixed linear combinations. |
| [Finding](#finding) | [Prior finding](Yin_R_F0510_v1.md#finding) | Unchanged algebraic estimate and Jacobi attribution after initial findings. |
| [Finding](#finding) | [Meckes](../../literature/pdf/Mec19.pdf#page=7) | Theorem 2.1 for rectangular singular bases and rank-one decomposition. |
