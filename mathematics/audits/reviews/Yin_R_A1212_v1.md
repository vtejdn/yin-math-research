---
author: Yin
---

# Independent review of the logarithmic modulus for state projections

## Finding

At 2026-12-22T08:59 UTC I found that the [argument of C1261 v1](../../claims/Yin_C_A1261_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1261_v1.md#statement).
The lower bound in (1) is attained for states at every allowed distance.
The upper and lower bounds for \(W_d\) agree up to absolute factors, leaving the optimal constants in (2) undetermined.
This finding makes no Task completion judgment.

I reviewed the file with Git blob hash 5333b07463a390eea96e9e6d49b2a2ee077f347a for Yin in an isolated agent context with no role in proof development.
I formed my initial findings from the statement, proof, dependency targets and source passages before consulting assessments or prior proof reviews.
I then checked the selected decisions of C1260 and C1257 and the coverage of [R1211](Yin_R_A1211_v1.md#finding) and [R1208](Yin_R_A1208_v1.md#finding).
I used those findings for the supporting results at the scopes below and checked their applications here.

### The two distances

C1257 gives finite trace projections with traces \(\varphi(1)\) and \(\psi(1)\).
Their product is trace integrable, and cyclicity gives \(\tau(PQ)=\|PQ\|_{2,\tau}^2\).
All marks in the algebra have finite reference cost in C1260.
The mass and first moment of \(\nu_1\) add to \(m-a\), so subtracting twice the overlap from \(m\) gives (3) with the full missing term \(a\).
In particular \(a\) remains present when \(\psi=0\).
If \(\delta=0\), uniqueness in C1257 gives \(P=Q\) even if both functionals vanish.

For general marks the first moment has \(s(\psi)\) between \(y\) and \(y^*\).
Adding the complementary term in \(L_+\) therefore gives the stated difference of forms, while \(|r-1|\le r+1\) bounds their sum.
Quadraticity follows also from the spectral projection formula in C1260 (3).
With the specified convention the two terms in the polarized difference at \((x,y)\) are \(\varphi(yx^*)\) and \(\psi(x^*y)\).
Thus the two Cauchy–Schwarz estimates control the full predual norm.

The two power integrals of C1260 (4) at \(y=1\) use the same contraction, with powers vanishing on the kernels even at \(u=0\).
Their difference gives the second estimate of (4) on the positive half-line.
Hiai (12.9) at exponent \(1/2\) gives \(A s(\psi)\) on \(B\), and cyclicity removes this support since \(s(\psi)B=B\).
Consequently the first expression in (4) is \(m-2\operatorname{tr}(BA)\).
The sign of \(X\) is fixed under positive rescaling and commutes with \(X\).
Cyclicity moves it next to \(X\) in both terms of the difference of squares.
The parts \(X_\pm\) are positive Haagerup \(L^2\) vectors, so self-duality gives both required nonnegative pairings.

### Truncation

The decreasing amplitude \(e^{-\epsilon v}/v\) gives the tail bound \(2/R\) also at \(\epsilon=0\).
The damped cosine integral gives \(\arctan(1/\epsilon)\), with absolute double integral bounded by \(1/\epsilon\) before interchange.
The two omitted intervals for small \(|x|\) cost at most \(2|x|/\pi\) and \(4/(\pi T|x|)\).
For large \(|x|\) the two boundary terms and the integrated derivative on \([1,T]\) together give the stated \(4/(\pi|x|)\) bound.

On the small logarithm range \(2\sqrt e(1+\sqrt e)<10\).
On the outer range the ratio of \(|r-1|\) to the squared root difference is at most \((\sqrt e+1)/(\sqrt e-1)<5\).
The common boundary can be assigned to either range and \(r=1\) contributes zero.
Both \(a\) and the mass at zero occur with coefficient one in the first estimate of (4), so the total error is bounded by \(15\delta+2m/T=17\delta\).
The absolute integral for the truncated power interchange is bounded by \(m\log T\) before the factor \(2/\pi\).
The second estimate of (4) then gives the logarithmic term, also when \(T=1\).

### Matrices and exact distances

In the translation presentation the product of two cuts contributes a length \(\min(a_i,b_j)\) after substitution.
In an arbitrary core the translates of the projection of the usual trace commute with the matrix algebra and are nested.
The product of two such translates thus compresses the product of the rank-one projections with trace factor \(\min(a_i,b_j)\), and a zero eigenvalue contributes no overlap.
Summing and using the unit row and column sums of the squared change-of-basis entries gives (6).
This yields the commuting case and \(D^2=2s^2\) for the pure states, whose density difference has eigenvalues \(s,-s\) with \(s\) ranging over \([0,1]\).

At each split depth the signed rectangles have disjoint domains and disjoint ranges.
The operator norm bound is therefore one at that depth.
Every tagged pair separates once in at most \(\lceil\log_2(2d)\rceil\) levels, and ties multiply zero in the pairing with \(A-B\).
Trace norm duality gives (7).

The residues of \(R\) have the indicated negative sign, and reflection exchanges the two product lengths for the positive residues of \(1/R\).
The derivative at each simple zero normalizes the eigenvector as asserted.
For central indices both product lengths are comparable to \(n\), including after reflection.
The paired factors have product at least \(1/2\), and the lower bounds \((l-1)/l\) for any excess factors \(1-1/(2l)\) telescope to a uniform positive lower bound.
The retained strip has order \(n\) rows and stays inside that central range.
Its summands are bounded below by a positive constant times \(1/(T_n(k+1/2))\), giving (8).

The eigenvalue shift gives trace increase \(n/2\), exactly offset by the extra scalar block, so the trace norm difference after normalization is \(n/T_n\).
For large \(r=\min(d,2/\delta)\), \(n=\lfloor r/2\rfloor\) gives \(n+2\le r\), allowing both the extra common coordinate and a scaling factor at most one.
The common summand contributes zero to both distances.
The commuting pair covers bounded \(r\), and the smaller of (1) and (7) gives the matching upper order.

### Sources and comparisons

I checked the cited statements and conventions in the original editions and accepted the established inputs without re-auditing their proofs.
In Hiai's arXiv v1 I checked Remark 10.16, Theorem 11.5, Definitions 11.6–11.7, Proposition 11.20, Theorems 11.25(b) and 11.30, and the support and power conventions on pp. 117 and 121.
The translation formula applies to the usual trace in every finite dimension.
The relative formulas allow nonfaithful positive functionals.
Tao's preliminary edition, Corollary 1.7.23 on printed p. 206, applies to the completed finite spectral measure and the Lebesgue factors, all \(\sigma\)-finite.

The introductory comparisons are accurate.
In Androulakis and John, arXiv v1, Example 3.3(4), Definition 3.4, (3.7)–(3.9) and Theorem 3.8 give the full sum in (6) for states, including zero eigenvalues.
Haagerup and Størmer's journal article on pp. 180 and 182 uses the central functional for the quotient by norm closures of unitary orbits.
Neither comparison is a premise of the bounds.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1261_v1.md#statement) | Both bounds for bounded normal positive functionals, pure states, commuting matrices and the two-parameter order for states. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1261_v1.md#argument) | Whole proof including the support terms, Fourier truncation, matrix formula, dyadic bound and examples at exact prescribed distances. |
| [Finding](#finding) | [C1260](../../claims/Yin_C_A1260_v1.md#decision-reviewed-overlap-formula) | Overlap, quadratic marked measures, mass, first moment, modular identification and both power integrals for bounded functionals. |
| [Finding](#finding) | [C1257](../../claims/Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | Unique decreasing projections, trace compression and commutation, scaling and the translation model. |
| [Finding](#finding) | [Hia20 U004](../literature/Hia20/Yin_U004.md#hia20-u004) | Predual pairing, cyclicity, Haagerup standard form, positivity and (12.9) at the square root with support. |
| [Finding](#finding) | [Tao, Corollary 1.7.23](../../literature/pdf/Tao11--author-preliminary.pdf#page=222) | Absolutely integrable damped and truncated scalar interchanges. |
| [Finding](#finding) | [Androulakis and John](../literature/AJ24/readme.md#unaudited-discovery-overview) | Comparison only, classical distributions and normalization in arXiv v1, pp. 8–9 and 11. |
| [Finding](#finding) | [Haagerup and Størmer](../literature/HS90/readme.md#yin) | Comparison only, central restriction and orbit distance in the Main Theorem. |
