---
author: Yin
---

# Independent review of divisibility of first coefficients over an ordered quotient

## Finding

At 2026-12-14T06:22 UTC I independently reviewed for Yin the entire [C567 v1 candidate](../../claims/Yin_C_A0567_v1.md#decision-initial) dated 2026-12-14T06:18 UTC.
Its unfiltered Git blob hash was `3b4889e154be85a15f4654a368a301d3e4668335`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope, including notice of a separate review of C566, without development dialogue, author defenses or prior findings on the proof.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting supporting reviews and a format example.
I then checked the source interfaces and compared my reading of C566 with [R511](Yin_R_A0511_v1.md#finding).

The proof establishes (1)–(5) and the localization assertion at the stated scopes, including nonsplit extensions and arbitrary actions on the torsion-free abelian kernel.
The first coefficient in (2) can depend on choices.
The orbit sums and the logarithm are independent of those choices for the fixed full submatrix.
The comparison with the analytic logarithm of that matrix remains open here, as do the general lower bounds in A0006.

There are two incorrect equation references and one terminology issue in the inspected text.
In [the series argument](../../claims/Yin_C_A0567_v1.md#series-ranks-and-positive-letters), both the geometric inverse at line 91 and the finite crossed product at line 98 refer to (6) where the text says (5).
In [the index argument](../../claims/Yin_C_A0567_v1.md#the-index-for-one-orbit), the two mentions of left cosets at lines 142 and 170 mean the orbits \(Jb\) for left multiplication by \(J\).
In customary coset terminology these are right cosets.
The displayed indexing, the map \(bJ\mapsto Jb^{-1}\) and the computations are correct throughout.
These local corrections leave the proof and its inputs unchanged.

### Series and the analytic rank

For any field \(k\), a finite product calculation in \(kK\) takes place in a Laurent polynomial ring over \(k\), so the fraction field exists.
In (6) moving \(a\) to the right of \(s_d\) applies \(\beta_{d^{-1}}\), and \(s_{bd}^{-1}s_bs_d\) belongs to \(K\).
Associativity on the homogeneous terms follows by multiplying three lifts in \(G\) and moving the coefficients in this same order.
The order on \(B\) makes the product of the two first terms the unique contribution at the first product degree.
For a well-ordered positive alphabet with indicator series \(Z\), the inverse \(Y=(1-Z)^{-1}\) in the ordinary complex series ring has first term one.
At each later degree in its support the identity \(Y=1+ZY\) uses only earlier coefficients, giving positivity by induction.
The finite expansion through \(Z^n\) leaves the nonnegative remainder \(Z^{n+1}Y\).
Thus every word degree lies in the support of \(Y\), and its coefficient bounds the total number of words at that degree as \(n\) increases.
The resulting support and finiteness statements justify both inverse identities with twisted coefficients in every characteristic.

The character argument of C517 applies to each nontrivial finitely generated subgroup of \(B\).
For a finitely generated subgroup of \(G\) with nontrivial projection, compose the map onto its image with a surjection of that image onto \(\mathbb Z\).
A nontrivial finitely generated subgroup with trivial projection lies in \(K\) and is free abelian of positive finite rank.
This proves local indicability for both uses in JZLA20.
Corollary 6.3 applies to \(kG\) for both stated subfields of \(\mathbb C\).
Its division closure in the regular closure agrees with that in the affiliated algebra, since for an ambient unit \(x\) the relation \(xyx=x\) in the regular subring forces \(y=x^{-1}\).
In C513 both a nonzero element and its inverse have integrable positive logarithm, so its ordinary logarithm is finite.

For \(L\le B\), clearing a common right denominator in \(kK\) and separating the lifted cosets proves injectivity of the analytic map on \(F*L\).
This crossed product contains \(k[\pi^{-1}L]\) and lies in its division closure.
Right coset decomposition preserves and reflects actual inverses, so the division subring it generates in the ambient ring is \(D_k(\pi^{-1}L)\).
On both sides adjoining the inverses of nonzero elements of \(kK\) to \(kG\) already gives \(F*B\), proving the required generation.

For \(L_0\lhd L\) with \(L/L_0\) infinite cyclic, write \(H=\pi^{-1}L\) and \(N=\pi^{-1}L_0\).
Then \(H/N\) is the same cyclic quotient and any lift \(t\in H\) of its generator gives the required skew variable.
In an analytic relation \(\sum_i a_i t^i=0\) with \(a_i\in D_k(N)\), left multiplication by \((1+\sum_i a_i a_i^*)^{-1/2}\) gives bounded coefficients with disjoint Fourier cosets \(Nt^i\).
The multiplier is an affiliated unit, so every original coefficient vanishes, without any finite generation requirement on \(N\).
On the formal side the coefficient division ring is supported on \(L_0\) by the restricted bi-order and the powers again separate the cosets.
Replacing \(t\) by a different homogeneous lift only inserts invertible factors from the coefficient ring in these powers.
Write \(V_m\) for the left coefficient space of skew polynomials of degree at most \(m\).
For nonzero \(f,g\in V_m\), the two spaces \(V_m f,V_m g\) have dimension \(m+1\) in \(V_{2m}\) of dimension \(2m+1\), so they intersect nontrivially.
The resulting common denominators give the Ore fractions on both sides.
This verifies Hughes freeness for the crossed product with coefficient field \(F\) and quotient \(B\), exactly the comparison in Theorem 5.2.
Finite expressions and subgroup inclusions preserve the comparison for arbitrary cardinalities.
The same invertible elimination operations preserve the dimension of affiliated images, and the diagonal form with \(r\) identities has trace rank \(r\) with the summed matrix trace.

### Presentations with homogeneous weights

Inserting a positive letter strictly increases the product in the bi-order even when two distinct edges have the same degree.
The finite alphabet argument of C521 gives finitely many minimal witnesses for the translated lower bound.
The priority rule and greedy match retain each admissible path once, and all paths of one degree receive the same decision even when their weights cancel.
For a matched edge at state \(j\), the equality \(v_j=h_{j+1}v_{j+1}\) gives degree one for the modified weight.
An unmatched positive edge keeps positive degree by conjugation.
Including both endpoints makes the product of all modified weights equal to \(v_0^{-1}\) times the original path weight since the final suffix is one.
The initial insertion therefore gives \(s^{-1}f\) times that weight, also for the empty witness.
The witness alone satisfies the bound, so the insertion has nonnegative degree in the order.
It can use a fresh initial vertex, and every internal identity match increases the state.
Removing the acyclic identity edges preserves the order of multiplication.

For products the identity \((fX)(hY)=fh(h^{-1}Xh)Y\) places each translate correctly.
For inversion the series for \((a+Z)^{-1}\) has terms \((-a^{-1}Z)^j a^{-1}\), followed by the inverse of the original translate on the right when inverting the whole expression.
Every nonempty repetition consumes a positive edge, so a fixed path admits finitely many decompositions.
Writing each homogeneous edge as a left coefficient times a lift gives the matrices in (1).
The path matrix has identity constant and is invertible over the generated division ring by elimination in the larger ring.
Only paths of length zero contribute to \(uw\), giving the asserted coefficient for the chosen lift.

### Integral modules and the orbit calculation

For \(b,d\in B\), equality of \(v\circ\beta_b\) and \(v\circ\beta_d\) is equivalent to \(bd^{-1}\in J\).
Right translation permutes the sets \(Jb\), giving the invariance of the finite sum \(\delta\).
The section factor in (6), changes of lift and signs are units of \(\mathbb ZK\), so their valuations vanish.
The first product coefficient in (6) therefore gives additivity after applying \(\delta\), and the homomorphism factors through the Dieudonné determinant.
The same calculation gives additivity of \(\rho\) on \(\mathcal E^\times\) by restriction to \(J\).

The truncation of \(a^{-1}b\) is allowed even at an infinite cut.
If there is a discarded tail then its first valuation is strictly negative, so \(b-aq\in R\) has value strictly below \(\rho(a)\).
Nonnegative integer descent proves principal generation of right ideals and termination of the column algorithm.
Applying the determinant bound also to the inverse gives value zero for changes of basis over \(R\).
Projection onto one coordinate splits off a free summand for every nonzero image ideal since \(R\) is a domain.
The two free covers of a module in C525 then give bases of their pullback whose inclusion matrices have the same determinant value.
An intermediate free submodule containing the columns of a full square matrix has exactly the ambient rank, since those columns already span over \(\mathcal E\).
Factoring through its basis presents the submodule and quotient, while lifted relations in an extension give a full block triangular presentation.
This proves the required closure properties and additivity without assuming a localization of \(R\) is flat.

Right multiplication by a term of degree \(j\in J\) acts on the old coefficient by \(\beta_{j^{-1}}\), preserving \(S\).
Left multiplication by \(s_d\) inserts only a section factor, and a left coefficient of \(\mathbb ZK\) acts at \(b\) by \(\beta_{b^{-1}}\), which preserves \(\mathbb ZK\).
Thus \(\mathbb ZG\) preserves \(V\) even if \(\mathbb Q\) is not contained in \(S\).
The site determinant is \(\beta_{b^{-1}}(\det P_0)\), and its value is constant on \(bJ\).
Inversion identifies these orbits with the indices of (3), giving finitely many exceptions by hypothesis.
Off them the integral diagonal blocks have integral inverses by the adjugate formula.

If \(T_+\) is the finite set of strictly positive moves and \(D\) the well-ordered input support, all outputs of the inverse paths lie in \(T_+^*D\).
The series argument gives a well-ordered set and finitely many starting sites and words per output, with finitely many matrix index choices for each word.
Omitting paths leaving \(U\) preserves these facts, so the compressed inverse acts on both indicated modules.
Projection onto any union of right orbits commutes with the right action, and bijectivity gives right-linearity of the inverses.
Each exceptional orbit has the same basis element \(s_b\) over \(R\) and over \(\mathcal E\), yielding the same finite Schur matrix in the two calculations.
The full ambient inverse makes this matrix invertible over \(\mathcal E\).

Within \(bJ\), a term of degree \(j\ge1\) in the orbit block carries site \(bd\) to \(bjd\ge bd\) for \(d\in J\).
Elimination of the invertible constant block lifts to series with nonnegative degrees and computes the determinant value from that constant.
The pivot inverse therefore never moves a site backward.
Every correction through a different orbit uses strict moves on entry and exit, preserving all remaining site diagonals even for interleaved orbits.
Summation proves (7), with zero cokernel when the exceptional set is empty.

### Denominators and commensurability

The common left denominator exists because \(s_b a=\beta_b(a)s_b\) and only finitely many coefficients occur.
For an integral denominator \(z\ne0\), multiplication by \(z\) identifies \(z^{-1}V^l/V^l\) with \(V^l/zV^l\), covered by (7).
The triple intersection argument of C525 gives transitivity and addition of relative indices.
Thus \(P=(z I_l)^{-1}(zP)\) is commensurable and subtraction cancels the contribution \(l\delta(z)\) in (8).

For the product \(D_1D_2\), the map induced by \(D_1\) on the quotient for \(D_2\) surjects onto the top quotient by \(D_1V^m+V^l\).
The desired product image modulo \(V^l\) is a submodule of the resulting extension.
Sums use images of direct sums and submodules in the same way.
Together with coordinate inclusions, projections and (1), this handles arbitrary rectangular matrices, since commensurability already covers \(P^{-1}\).
Applying the property also to \(X^{-1}\) and transporting by \(X\) supplies the other quotient for \(X\).
Signed group elements and permutations preserve the module in both directions, and a sign conjugates a shear to its inverse, forcing its integer index to vanish.
The Schur complement of \(P\) in \(Q\) is \(uP^{-1}w\) with constant \(uw\ne0\).
The translate contributes zero, so (8) gives \(I(x)=\delta(c(x))\) and addition on the pivots gives \(I(A)\).
Since \(AV^r\subseteq V^r\), the surviving quotient has positive sign in the index, proving (3).

### Reduction and logarithms

For \(v_p\), two elements primitive at \(p\) have nonzero product after reduction since \(\mathbb F_p K\) is a domain.
Factoring out the maximal powers of \(p\) therefore gives additivity of \(v_p\).
For a fraction of nonnegative value, cancel the entire power of \(p\) in its denominator against its numerator.
The denominator now has nonzero reduction, and every fraction over \(\mathbb F_p K\) lifts this way, giving residue field \(\mathbb F_p(K)\).
The action preserves the valuation and reduces with the section factors, so the coefficient map on series is a ring map.
Column additions and swaps remain invertible after reduction.
If \(q\) diagonal entries have first valuation zero, the corresponding reduced principal submatrix is triangular and full, giving \(r_p(T)\ge q\).
The other \(r-q\) entries cost at least one each in \(v_p(c(A))\), even if later coefficients of some of them survive reduction.
Conversely a full square submatrix of the reduction lifts to a full submatrix by the first-row algorithm, since the surviving pivot must reduce nontrivially and the remaining square block must have full reduction.
Independent rows admit a full submatrix on their pivot columns, so we may apply this to a submatrix of size \(r_p(T)\) whenever \(r_p(T)>0\).
This gives \(r_p(T)\le r\), also immediate for \(r_p(T)=0\), completing (4).
A fixed fraction over \(\mathbb ZK\) has only finitely many nonzero rational prime valuations, giving the finite exception assertion.

I checked C566 v1 at unfiltered Git blob `5fdb4b9838fdd2ccc5d14fc48ed4a9e8c26fc3b5` and used R511 at precisely this input.
Parts 1, 2 and 4 apply with its acting group equal to \(B\), its fraction equal to \(c(A)\) and its trace of mass one on \(K\).
The factorization in C566 (9) gives finite valuation support even for kernels of arbitrary rank, as the bounded number of positive factors attains a maximum at a finitely generated stage.
Distinct positive prime classes are separated by evaluation on a representative, so \(J\) for \(v_P\) is the stabilizer of \(P\).
The identity \(v_P(\beta_b c(A))=v_{\beta_{b^{-1}}P}(c(A))\) makes (3) the inner sum of C566 (4).
All weights are positive and the classes of rational primes are fixed with weight \(\log p\), proving (5) with the claimed independence.
For a class \(P\) of exponent \(m\) away from the chosen representative of its orbit, choose \(b\) sending \(P\) to that representative.
The factor \(\beta_b(P^m)/P^m\) subtracts \(m\) at \(P\) and adds \(m\) at the representative, also for \(m<0\).
The finitely many transfers leave precisely the nonnegative orbit totals, so C566 part 4 gives membership in the stated localization.

### Source scope

I checked JZLA20 arXiv v4 directly on pp. 18–19 and 29–31, including the distinction between the two division rings and the two uses of local indicability.
I accept the named results at the scopes below with the [recorded source clarifications](../literature/JZLA20/Yin_U001.md#source-corrections).
I used the existing source checks for the ordinary ordered series, the determinant conventions and the inputs to C566.
The comparison with MTB16 discussed in R511 supplies no premise for the splitting bounds used here.
I found no unresolved mathematical dependency or missing attribution for the inspected uses.
I did not re-audit the complete external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0567_v1.md#decision-initial) | The open decision of 2026-12-14T06:18 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0567_v1.md#statement) | All assertions through (5), including the choice of lift, regular rank, arbitrary actions, prime reductions and localization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0567_v1.md#argument) | Whole proof, including (6)–(8), the translated paths, right modules, elimination, left denominators and both rank comparisons. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Ordered supports and Dieudonné determinant conventions as in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C517 on orders](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Nonzero character and local indicability of the bi-ordered quotient. |
| [Finding](#finding) | [C526](../../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Support of the positive geometric inverse as in [R469](Yin_R_A0469_v1.md#finding). |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite subsequence tests, [lower bounds](../../claims/Yin_C_A0521_v1.md#changing-the-lower-bound) and path operations as in [R464](Yin_R_A0464_v1.md#finding), with ordered weights checked here. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#hughes-free) | ArXiv v4, Section 3.3 on epic division rings of crossed products. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 on uniqueness over the crossed product with quotient \(B\). |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 for the group \(G\) and [actual division closure](../literature/JZLA20/Yin_U001.md#rank-and-closures). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) | Cyclic fractions on preimages and [logarithms](../../claims/Yin_C_A0513_v1.md#statement) for the two fields as in [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, reflected inverses and [bounded clearing](../../claims/Yin_C_A0373_v3.md#the-noncommutative-cutoff-gives-the-induced-module-embeddings) as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#coset-coefficients) | Product of lifted terms and [invertible constant elimination](../../claims/Yin_C_A0523_v1.md#removing-the-coset-denominators) as in [R466](Yin_R_A0466_v1.md#finding). |
| [Finding](#finding) | [C528](../../claims/Yin_C_A0528_v1.md#counting-at-one-valuation) | Right division, principal ideals and column reduction as in [R471](Yin_R_A0471_v1.md#finding). |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#an-additive-size-for-quotients-of-modules) | Additive size, relative index and [ordered orbit elimination](../../claims/Yin_C_A0525_v1.md#solving-away-the-other-cosets) as in [R468](Yin_R_A0468_v1.md#finding), with integral coefficients and arbitrary stabilizer checked here. |
| [Finding](#finding) | [C566](../../claims/Yin_C_A0566_v1.md#statement) | Parts 1, 2 and 4 for positive classes, rational primes, automorphism orbits and localization, with [R511](Yin_R_A0511_v1.md#finding) on the fixed argument. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and boundary of the coefficient estimate. |
