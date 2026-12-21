---
author: Yin
---

# Exact pointwise products and the least support obstruction

## Finding

At 2026-12-21T13:38 UTC I found that the [argument of C1092 v1](../../claims/Yin_C_A1092_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1092_v1.md#statement) with the stated [limits](../../claims/Yin_C_A1092_v1.md#scope-for-the-zero-divisor-question).
The inspected working file had Git blob ID `ddcb755ace7c458fa982b523ee790c35be30ae50`.
I worked for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, scope, human requirements and applicable rules without proposer dialogue or author defenses.
I formed my initial findings from the mathematics and the relevant input passages before reading assessment tables or earlier findings.
I give no Task completion verdict.

### Finite solutions and their observations

The compression in (6) has trace \(d|F|\) even with several columns, since the matrix trace is the sum over columns.
Extending a restriction of a kernel vector by zero leaves only equations in \(TF\setminus\bigcap_{t\in T}tF\) to impose.
Their number divided by \(|F|\) tends to zero along a left Følner net.
Thus the invariant closed span of the finite solutions has dimension at least \(d\) by (6), and faithfulness gives equality of the spaces.
In (7) the kernel bound on the smaller input set gives at least \(r(X)|F'|\) independent outputs supported in \(F\).
The finite rows form a directed family under adjoining columns, so normality recovers the full ideal dimension without countability or finite generation.

Density identifies the output closure with the range of the final projection of \(C\pi_{\ker S}\).
Relative inversion on the support gives exactly the same projection on affiliated columns, including a zero output.
This verifies the interface with C1076 (1).
For \(K=CP^{-1}C^*\) and \(Z=C+\zeta g^*C\), the two opposite choices of sign have squares adding to \(4C^*C\).
At the common admissible base \(P\), C1074 (2) therefore gives
\[
 d_P(Z^*Z)=2\tau(K)+2\operatorname{Re}\big(\zeta\tau(g^*K)\big).
\]
The four choices recover both parts of the coefficient.
Trace norm bounds every coefficient error since each \(g\) is unitary, so C1076 (2) applies uniformly for the full stated range of \(u,v\).

### The algebraic defect

A proper \(W\) has a nonzero algebraic annihilator because all linear functionals on the finite sums are represented by functions on \(G\).
Right translations make every evaluation nonzero on this annihilator.
Avoiding finitely many hyperplanes suffices for the injection on each finite set.
Conjugating the second space in the orthogonal complement gives the bilinear pairing in the definition of \(V\).
The trace comparison forces \(r+s\le1\), and equality gives dense finite vectors in both required complements by symmetry.

A strict excess of the right side in (8) would persist in each disjoint copy of the test set.
Maximal packing covers all possible centers by translates of \(N^{-1}N\), so the number of packed copies divided by \(|E|\) has positive lower limit.
The disjoint lifts realize every tuple of quotient classes, whereas a single weight nonvanishing throughout \(E\) puts a space of dimension \(\dim A_0[E]\) in the kernel.
This contradicts (7) and the upper bound \(r|E|\).

At equality the ratios of two weights, with the denominator nonzero on the finite test set, preserve the restrictions.
A numerator separating all inequivalent sites exists by the same finite hyperplane argument.
Polynomial interpolation and testing against the dense finite part of \(A^\perp\) give reducing coset indicators.
Conversely the projection column already makes the \(H_A\)-cosets reducing.
The finite support of the other factor permits restriction of any annihilating weight to one such coset by continuity.
This forces the proportionality class of \(e\) inside \(H_A\), giving equality and likewise \(H_B=H\).
Translation yields multiplicative ratios, and independent choices on the cosets satisfy all the finite equations.
Algebraic separation now gives (1) with a unique character.

### Bounds for the convolutions

In (9) the relative translate is \(pq^{-1}\), and at coefficient \(g\) the substitution \(v=ut\) separates the two correlation sums.
The term with \(t=e\) and the row inequality bound every \(zz^*\) for \(z\in W\) by a constant times \(K_{A,B}\).
Taking \(z=1\) or an invertible \(h-\chi(h)\) gives the two asserted invertibility tests.
Compressing the positive tensor of complementary projections gives the sharper bound \(r+s-1\).

For a unitary character, the coset weights make \(M_\gamma A\) orthogonal to \(\bar B\).
The weighted coefficient sum vanishes, and the conjugate character on normalized Følner sets in \(H\) gives the eigenvalue \(\chi(h)\) asymptotically for each left translation.
Absolute summability allows truncation to finitely many translations first.
At equality the twisted projection has translation invariant entries and exhausts \(I-\overline{\pi_B}\) by trace.
This gives the conjugate phase in (2), and the column norm squared minus its identity contribution is \(r-r^2\).

### Least support

Amenability remains in force when torsion-freeness is added.
The coset decomposition supplies an annihilator over \(H\).
A nonzero grading to \(\mathbb Z\) separates two support elements and makes the top parts a zero product with smaller first support.
Finite generation thus gives finite abelianization.
The nonzero \(H_A\)-component of \(x\) has all right translates in \(A\), hence rank below one.
The finite kernel criterion forces this component to contain the entire support.

For arbitrary nonzero \(y\), the equations against its translates give \((f\odot x)^*y=0\).
A nonzero restriction vanishing at \(e\) would yield a smaller support element of rank below one, using equality of the two adjoint ranks.
Thus \(V|_S\) has dimension one in the proper case.
The ratios on \(S\) propagate to \(H\), and each translate of \(x\) is supported on one coset, permitting independent coset weights.
Conversely \((x^\chi)^*y=0\) gives orthogonality for all translates and recovers precisely the claimed obstruction.
In (9) the row for \(x,\bar y\) generates the same right ideal as \(1\) or the indicated generator differences.
Indeed \(ab-\chi(ab)=(a-\chi(a))b+\chi(a)(b-\chi(b))\), and \(a^{-1}-\chi(a)^{-1}=-\chi(a)^{-1}(a-\chi(a))a^{-1}\).
The two matrix factorizations give bounds in both directions, so (3) and its spectral conclusion hold even below the dimension threshold.

When \(y=x\), conjugation preserves the product space and uniqueness forces real character values.
The trivial character would give \(x^*x=0\).
Both parity parts have smaller nonempty support, hence full rank.
Orthogonality gives \(2r\le1\) and the full rank of \(x_+\) gives \(2r\ge1\).
The complementary projections therefore have difference \(2\pi_A-I\), which sends \(x_+\) to \(x_-\) and changes sign under the twist.
Full support justifies the affiliated inverse in (4).

If \(r<1/2\), two distinct elements of rank \(r\) supported in \(S\) and normalized at \(e\) would have a difference of rank at most \(2r<1\), contrary to least support.
Twists preserve rank, and field automorphisms preserve the finite matrix nullities before passage to the limit.
Thus every character is trivial on \(S\), forcing the finite abelianization to be trivial, and every coefficient is fixed by all field automorphisms, forcing rationality.
Finally, failure to obtain a nonempty proper intersection in the proof of (5) would force \(ST\subseteq T\), contradicting the infinite orbit under a nonidentity member of \(S\).
The resulting full rank product makes the first two factors dense, so the positive dimension of the third gives algebraic fullness.

The lower bound for the compression does not imply a lower bound for \(xx^*\) by this argument.
Neither the invertible case nor the odd unitary case is excluded.

### Inputs and attribution

I checked the invoked arguments and compared their scope with [R1031](Yin_R_A1031_v1.md#finding), [R1033](Yin_R_A1033_v1.md#finding), [R1035](Yin_R_A1035_v1.md#finding) and [R1044](Yin_R_A1044_v1.md#finding).
Restoring the initial selectors and omitting the later decisions reproduced the respective reviewed blobs of C1074, C1076, C1078 and C1086.
The regular tracial law meets the quadratic definition, with the given involution and the trace at the identity.
I used the [AP18 inspection](../literature/Miy26/Yin_U004.md#miy26-u004) of Theorem 7.2.8 for closed operations in the finite tracial algebra without rechecking the foundational proof.
C935 and [R893](Yin_R_A0893_v1.md#finding) match commit `44a6f353`.
The closed product of C935 and the twisted finite set comparison of C1086 are contextual.
C1092 proves its own algebraic assertions and untwisted estimates.

The inspected version omits attribution for the known scalar kernel criterion.
I checked [Elek, arXiv v1](../literature/Ele03/Yin_U001.md#ele03-u001), Theorem 1 on p. 2 and Proposition 1 on pp. 3–4, against the four-page original.
They cover finitely generated amenable groups with no torsion condition.
The local argument treats matrices and arbitrary discrete amenable groups directly.

For the field facts I checked the online Stacks Project (The26b) on 21 December 2026 UTC.
The first part of the proof of [Lemma 9.26.3](https://stacks.math.columbia.edu/tag/030F) allows a prescribed transcendental element in a basis over \(\overline{\mathbb Q}\).
[Lemmas 9.10.5–6](https://stacks.math.columbia.edu/tag/09GP) give the extension to algebraic closures by transporting the base embedding, both for a conjugate and for the automorphism of the rational function field in that basis.
I checked those proof steps and found no unresolved mathematical dependency.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1092_v1.md#statement) | Both dimension regimes, exact outputs, character and spectral alternatives, all least support consequences and (1)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1092_v1.md#argument) | Whole argument including (6)–(9), packing, identification of cosets, both operator comparisons and the rank arguments. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1092_v1.md#scope-for-the-zero-divisor-question) | Surviving possibilities for a scalar obstruction and the extent of the kernel test. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Formula (2) at the regular tracial law and the square bound for polarization. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Affiliated output projection, rank and the trace norm estimate in (1)–(2) for one output row. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The quadratic point definition and the regular realization. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Closed product and diagonal compression for comparison. |
| [Finding](#finding) | [C1086](../../claims/Yin_C_A1086_v1.md#decision-reviewed-rectangular-lifts) | Finite support comparison in amenable quotients at the scope of the boundary estimate. |
| [Finding](#finding) | [Ele03](../literature/Ele03/Yin_U001.md#ele03-u001) | Attribution for the scalar kernel criterion and approximation in the finitely generated case. |
