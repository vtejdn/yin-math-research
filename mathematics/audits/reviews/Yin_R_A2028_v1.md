---
author: Yin
---

# Polynomial growth on abelian cosets of a rational sum

## Finding

At 2026-12-27T09:55 UTC I independently reviewed for Yin the entire statement and argument of [C2061 v1](../../claims/Yin_C_A2061_v1.md#decision-initial), dated 2026-12-27T09:52 UTC.
I worked in a separate context and had no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the mathematical inputs before consulting the selected decisions and review coverage of the dependencies.
I used no development discussions, drafts, strategy records or previous verdict on C2061.

I find the statement correct, including the prescribed order, the bound on arbitrary cosets, the conclusion on every component and the restricted equivalence (3).
The partition asserts square integrability and the dimension estimate for the pieces.
Their rationality is unnecessary.

### The dimension estimate and division

For a coordinate sublattice of rank \(d\) in rank \(r\), the interpolation argument of C2058 lifts a basis of restricted generators to \((N+1)^{r-d}\) independent copies.
At transverse coordinate \(l\) the shift \(-l\) and its interpolation polynomial select the given copy, with total degree at most \((1+r-d)N\).
Dividing the ambient bound by the copy count gives exponent \(d\).
Conversely an extension by zero has at most \((2N+1)^{r-d}\) shifted planes, each contributing \(O((1+N)^d)\) dimensions.
Passing through the saturation handles any subgroup, since on each of finitely many residues the remaining change of coordinates has a rational linear inverse, costs \(O(1+N)\) in shifts and preserves the polynomial degree bound.
A character twist contributes one common character and a scalar per shift.
Finite sums, translations and finitely supported sequences therefore give precisely the remaining closure properties required in C2059 (2).

Let \(D_j=(1/\mathrm i)\partial_{\theta_j}\), \(R=qq^*\), and take \(s>2N+2\) real.
At order \(k\) write a derivative of \(z^{-h}f_s\) as \(R^{s-1-k}U_k\), starting with \(U_0=z^{-h}q^*g\).
The next numerator is
\[
      U_{k+1}=R D_jU_k+(s-1-k)(D_jR)U_k .
\]
This follows in the test function pairing since all the residual powers down to \(R^{s-1-N}\) have exponent greater than \(N+1\) and extend with the needed derivatives at zero.
After multiplication of \(U_k\) by \(R^{N-k}\) each term is a scalar times \(z^bD^\beta g\) with \(|b|_\infty=O(1+N)\), \(|\beta|_1\le N\), uniformly in \(s\).
Its coefficients are \((n-b)^\beta\widehat g(n-b)\).
Fourier coefficients separate these distributions by convergence of the Fourier sums of smooth tests through order \(N\).
Thus the numerators together have dimension \(O((1+N)^r)\), and applying one common multiplier preserves this upper bound.
The resulting coefficients are exactly \(n^\alpha\widehat f_s(n+h)\).

On compact subsets of \(\operatorname{Re}s>0\), \(R^s\) and its parameter derivatives are bounded, since positive powers dominate logarithms at zero.
Hence every finite evaluation minor above the uniform dimension bound vanishes by holomorphic continuation from the real interval.
The zero set of \(q\) is null by successive one-variable slicing.
For \(0<s\le1\), domination by \((1+\|R\|_\infty)|f|\) passes these identities to \(s=0\).
Evaluations span the dual of any finite sequence span, so the minors suffice.
This argument needs only integrability of \(f,g\).

### The last coset and the intersections

Multiplying C2059 (1) by \(\prod_j\overline{\chi_j(h_j)}\) gives precisely (4), with coefficient multiplier \(\prod_j(1-\chi_j(h_j^{-1}h))\).
For a measurable representative each translated argument preserves Haar measure in \(z\), so changes on null sets also disappear in product measure.
The uniform squared norm bound \(4^{|J|}\|u\|_2^2\) gives joint square integrability.
Fubini and independent character orthogonality yield (5), including for quotients with torsion.
This integrates only the complete difference.

Fix the finite character coordinates.
In the term indexed by \(D\) the phase is a Laurent monomial times a constant.
Multiplying (4) by \(\prod_D q(\chi_D z)\) replaces \(f_i(\chi_D z)\) by \(g(\chi_D z)\) in each term with the other factors retained.
For any fixed parameters each factor is a nonzero Laurent polynomial in \(z\), so their product is nonzero.
The joint frequency of \(h\) in \(g(\chi_D z)\) has first coordinate \(h\) and the indicated free quotient coordinates, giving an injective lattice map.
The finite coordinates twist by a character.
The graph calculation extends by the \(L^2\) isometry in \(z\), and extension by zero and Laurent multiplication give the combined dimension estimate.
Division applies because (4) itself is square integrable.
Restriction to zero parameter frequencies restores exponent \(r\), and averaging the finitely many remaining choices gives \(a_i\in\mathcal B(H)\).

For every character tuple the Fourier multiplier \(\prod_j(1-\chi_j(h_j^{-1}h))\) kills all positions discarded in (5).
Thus the difference applied to \(a_i\) has exactly the coefficients of (4), and \(f_i-a_i\in\mathcal M(H)\) solves the homogeneous equation for every tuple.
C2059 (3) places this remainder in \(\sum_j h_j\mathcal M(E_j)\).
For a piece assigned to \(j\), \(g_j^{-1}g_i h_j\in H_j\), and the clearing polynomial over \(E_j\) is still nonzero over \(H_j\).
Translation and extension therefore preserve the required class there.
Subtracting \(g_i a_i\) leaves unchanged every coefficient on earlier cosets.
Induction down to the empty list proves both the first-position assignment and vanishing outside the cover.
With no intersections the difference is the identity, and a repeated coset makes the last piece zero.
Intersections with any test coset are translates of subgroup intersections, so restriction and extension apply again, including in rank zero.
The identity \(Hg=g(g^{-1}Hg)\) handles right cosets with the conjugated basis.

### Components and the finite-rank equation

Order components by inclusion up to lattice translation, identifying translates.
Containment in a component's own translate forces equality by polynomial restriction to lines in the translation direction.
For a maximal infinite component with stabilizer of rank \(d\), variation in a complementary coordinate would give order \(N^{d+1}\) independent monomials on each of order \(N^{r-d}\) selected translates.
Maximality excludes proper containment in another shifted component, and each possible equality forbids just one displacement in the complementary grid and its reverse.
Testing on dense support off the other selected closures contradicts (1).
The stabilizer spans the directions of the resulting affine space by the line argument of C2058, and a support point supplies the integral translate.

Every nonmaximal component lies in an integral translate of such a maximal space of smaller ambient dimension.
The restriction to that affine lattice retains a dense set on the component, and its closure lies in the original closure, so the component stays maximal among irreducible subsets there.
Induction with the restricted exponent applies.
Isolated components are support points and the empty support needs no components.

On each positive-dimensional component the restricted support is dense.
The shift argument of C2058 uses only the restricted dimension estimate to obtain a finite rational shift span.
Indeed \(m\) independent translates with shifts bounded by \(H_0\) give \(m\binom{N+d}{d}=O((1+N+H_0)^d)\) in dimension \(d\), bounding \(m\) as \(N\) tends to infinity for fixed shifts.
The finite-index kernel of the permutation of dominant graph components fixes one where the scalar sequence is generically nonzero.
Intersecting the open nonvanishing conditions for finitely many shifts yields actual graph points realizing them together.
One residue occurs for unbounded box sizes, which suffices for every finite subset of this full-rank lattice.
Infinite support meets some coset of the original finite list infinitely often, so a single nonzero lattice direction gives the fixed infinite-order right step in (2).

The existential witnesses and commutator sign in A0003 agree with [C131 v1](../../claims/Yin_C_A0131_v1.md#statement).
Balancing gives the equalizer for the regular closure \(R_G\), and the same outer factors \(s,t\) cancel in the converse from the witness equation.
Thus solvability gives \(u\in R_G\subseteq E_G\), where \(E_G\) is the rank closure of \(R_G\).
Finite generation gives countability, torsion-freeness passes to the abelian subgroups, and the assumed Fourier cover annihilates the mixed difference for \(u\in L^2\).
C2046 (1) applies by soficity.
Each recovered fraction uses just finitely many numerator and denominator labels, hence a finite-rank free abelian subgroup even if the covering subgroup is infinitely generated.
Failure of (2) forces finite support, and \(\mathbb CG\subseteq D_G\subseteq R_G\) gives both reverse implications.
For three visits to a translated parabola, the powers of the step at the two index differences belong to the same copy of \(\mathbb Z^2\).
The power at their positive greatest common divisor belongs to it too and has nonzero direction.
The three points would lie on a line, which meets the parabola at most twice, including for a vertical line.
Thus \(k\) such translates allow at most \(2k\) visits.
The universal deletion question of A0003 remains open at this scope.

### Sources and limits

I checked the applicable independent findings [R2025](Yin_R_A2025_v1.md#finding), [R2026](Yin_R_A2026_v1.md#finding) and [R2013](Yin_R_A2013_v1.md#finding) against the fixed arguments.
[R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review of C131, whose required equivalence is also covered independently in R2013.
I checked the regular closure and dominion uses against [JZ19 U001](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and the Noetherianity input for the affine closures against the [recorded Stacks Project check](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
I found no missing substantive source for these uses.
I did not re-audit the underlying external proofs or assess novelty.
The argument uses no rectangle or projection application from C2058 and no converse from polynomial growth to rationality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2061 v1 statement](../../claims/Yin_C_A2061_v1.md#statement) | All cosets, ordered partition, all support components, fixed-step consequence, (3) and the parabola example. |
| [Finding](#finding) | [C2061 v1 argument](../../claims/Yin_C_A2061_v1.md#argument) | Whole argument including integrable division, joint character variables, restriction, transfer, induction, support geometry and applications. |
| [Finding](#finding) | [C2058 v1](../../claims/Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | Parameter method, affine restriction with smaller exponent, maximal component argument and shifts for dense scalar support under the dimension bound alone. |
| [Finding](#finding) | [C2059 v1](../../claims/Yin_C_A2059_v1.md#decision-reviewed-character-differences) | Uniform identity (1), all family hypotheses in (2) and the implication in (3) from vanishing for every character tuple to transfer on the actual intersections. |
| [Finding](#finding) | [C2046 v1](../../claims/Yin_C_A2046_v1.md#decision-reviewed-output-cosets) | Recovery by (1) for the rank closure on a countable sofic group with a finite cover by torsion-free abelian cosets. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the existential witness equation and actual regular closure, and inclusion of the division closure. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Original quantifiers, signs and limitations of the special case. |
| [Finding](#finding) | [JZ19 U001](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Recorded Propositions 6.1 and 4.2 for the regular closure and its inclusion into the affiliated ring. |
| [Finding](#finding) | [C F0091 v1](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Recorded Noetherianity of finite type algebras over a field for the closures in C2058. |
