---
author: Yin
---

# Independent review of kernel projections near finitely many cyclic cosets

## Finding

At 2026-12-27T06:44 UTC I independently checked the full statement and argument of [C2039 v1](../../claims/Yin_C_A2039_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, draft, defense or earlier verdict on C2039.

The argument establishes (2) and the stated norm bound under (1), and (3) for a finite remainder.
The trace assumption suffices for (4), and the additional restriction on the abelian subgroups gives (5).
I found no mathematical gap or missing source at these scopes.
The hypotheses on the projection or the powers of the Gram matrix leave the unrestricted question in A0001 open.

### Restriction and orthogonality

Two infinite cyclic groups with nontrivial intersection share a finite-index subgroup.
Finite-index intersection is transitive here, so taking the intersection within each finite class gives the asserted disjointness of directions after splitting cosets.
The change from right to left cosets uses \(Ht=t(t^{-1}Ht)\).
Two different points of a common intersection of left cosets would have a nontrivial quotient \(x^{-1}y\) in both subgroups.
Thus each set \(tH_i\cap gsH_j\) with \(j\ne i\) contributes at most one fixed coordinate.
This controls every contribution from \(\eta_i\) to \(b_i\) by a constant depending on the lists and \(\|A\|\), since \(\|\eta_i\|_2\le1\).
The other contribution to \(b_i\) at \(th_i^n\) is \(-\sum_{g\in F} A_g w(g^{-1}th_i^n)\), involving exactly the sequences in (1).

Let \(E_i\) denote extension by zero from the input cosets.
The coordinates of \(AE_i\) outside the output cosets vanish, and its remaining coordinates give \(A_i\), with shift \(n\mapsto n+a\) for \(gs=th_i^a\).
Consequently \(E_i\ker A_i\subseteq\ker A\).
Applying orthogonality of \(\delta-v\) against this subspace gives \(\Pi_i v_i=\Pi_i\delta_i\), even if the identity lies outside \(S_i\).
The complementary component is the unique solution of (6) orthogonal to the fiber kernel almost everywhere.
This verifies the extension of the compression argument in [C457 (1)](../../claims/Yin_C_A0457_v1.md#detecting-denominators-from-the-actual-kernel) and proves that the entire output \(A_i^\dagger b_i\) lies in \(L^2\).
No individual product of a singular inverse entry and a component of \(b_i\) needs to lie in \(L^2\).

### Circle zeros and coefficient estimates

Off a finite set the column spaces of \(A_i\) and \(A_i^*\) have rational Gram projections \(Q_i\) and \(I-\Pi_i\).
Their entries are bounded along the circle and hence have removable singularities there.
The chosen minor gives a right inverse on the image by solving in its selected rows and columns.
Composing with \(Q_i\) on the input side and \(I-\Pi_i\) on the output side gives the relative inverse.
Multiplication by its block determinant \(a\) clears the inverse block by the adjugate formula.
Thus \(aA_i^\dagger\) has exponentially decaying Laurent coefficients, by using two circles in an annulus of holomorphy on opposite sides of the unit circle.
At generic rank zero \(A_i=0\), \(b_i=0\) and \(v_i=\delta_i\).

Write \(W_d(u)=\sum_n(1+|n|)^d\|u_n\|\) for the weighted coefficient norm.
Submultiplicativity of the weight gives the convolution bound for this norm, and smooth multipliers have finite \(W_d\) by integrating by parts at least \(d+2\) times.
For \(x=A_i^\dagger b_i\), the bound on \(W_{d_i}(ax)\) therefore follows from the one on \(b_i\).
Near a zero \(\lambda\) of order \(r\), a smooth cutoff \(\chi\) supported away from the other zeros gives
\[
  (z-\lambda)^r\chi x
    =\frac{\chi}{a/(z-\lambda)^r}\,ax
\]
with a smooth multiplier extended by zero.
For a single division the right and left tails in (8) follow by telescoping the recurrence with unimodular factors and zero limits at both ends.
In the sum over \(n\ge0\), the contribution of \(y_j\) for \(j>0\) has weight at most \(j(1+j)^{d-1}\).
For \(j<0\) the sum over \(j\le n<0\) has weight at most \(|j|(1+|j|)^{d-1}\).
This proves (8) with constants independent of \(x\).
The intermediate multiples of \(\chi x\) belong to \(L^2\), so \(r\) divisions leave order \(d_i-r\ge0\).
On the remaining support division by \(a\) is smooth.
This explains why the maximum order suffices even for several distinct zeros.
The square-sum alternative follows by Cauchy–Schwarz with the square-summable factor \((1+|n|)^{-1/2-\epsilon}\).

The input \(\delta_i\) is zero or a monomial vector and contributes a bounded term through \(\Pi_i\).
Summing the restriction bounds and \(\|w\|_1\) bounds the full column.
If there are no infinite cosets, the column equals \(w\).
For finite \(w\), (7) is rational and square integrable, excluding every genuine circle pole since its squared modulus would grow at least as the inverse square of angular distance.
The annulus estimate then applies to each full restriction.
The difference between their sum plus \(w\) and the original column is supported on the finite overlaps.
A reduced denominator with no circle zero is invertible by continuous functional calculus of the cyclic unitary, which verifies the stated division-closure conclusion.

### Trace and polynomial tests

The [character computation of C349](../../claims/Yin_C_A0349_v1.md#exact-trace-assumptions) applies since the coefficient series of \(P\) converge absolutely and the regular representation is faithful on the convolution algebra by evaluation at the identity vector.
In particular \(P^2=P\) and \(AP=0\) hold there.
Grouping the diagonal coefficients by conjugacy class against \(t^{-1}\operatorname{Tr}\pi(g)\) leaves the identity coefficient of the summed diagonal.
Thus \(\operatorname{rank}\pi(P)=t\dim_G\ker A\), and the trivial representation gives the augmentation equality.
Since \(\operatorname{im}\pi(P)\subseteq\ker\pi(A)\), the rank of \(\pi(A)\) is at most \(tk-t\dim_G\ker A\).
Equality of the two numerical subspaces is unnecessary.

I checked the trace sources at the recorded statement and applicability depth.
For countable torsion-free groups, rational surjectivity of degree-zero Bost assembly gives the required class support by BCM04, Theorem 1.4 and Section 2, with Theorem 1.3 supplying the Haagerup case.
For general torsion-free groups, Theorem 1.1 and (1.1) of Ope26h would leave only the identity class.
This latter application remains conditional.
I used the two source units below and did not re-audit either external proof.

Failure of (5) supplies \(M\) independent formal polynomials chosen from the sparse set itself.
Their maximum degree is finite after selection, and the [threshold (6)](../../claims/Yin_C_A2037_v1.md#how-many-tests-suffice) is independent of it.
I checked the finite descent and [power support argument (10)](../../claims/Yin_C_A2037_v1.md#where-the-powers-are-supported) for the required common cover.
The two colorings cost at most \(C_0\), and each of at most \(b^2\) restrictions makes a new commutation condition permanent.
Discarding at most \(b\) fibers of size less than \(|J'|/(b+1)\) leaves the required child list with at least one fewer available position.
The common label equalities at every index and at the base index give the same conjugated tuple after division, preserving the intertwining identity.
Independence over the fraction field follows from a nonzero complex coefficient minor.
Hence (8) of C2037 has a nonzero leading coefficient in the group ring of the retained central subgroup \(H\).
The child cosets can be enlarged by \(H\) while keeping their groups finitely generated abelian.
The resulting finite union, together with the initial \(H\)-cosets, is a union of right \(H\)-cosets.
Multiplication on the left by the leading coefficient is injective on the group-ring component of every right \(H\)-coset since \(\mathbb CH\) is a domain.
On cosets outside the union the recurrence therefore forces \(B_pX^n\) to vanish by induction on \(n\), including the case of a constant relation.
At the root \(B_p=I\), giving the asserted cover of all powers.
The finer coordinate bounds in (10) are unnecessary here.

Under the rank restriction each covering group is cyclic or trivial, as it is finitely generated and torsion-free abelian.
For \(c>\|X\|\), the scalar powers \((1-x/c)^n\) are bounded by one on the spectrum and tend pointwise to \(\mathbf1_{\{0\}}(x)\).
Strong convergence therefore preserves the vanishing of every coefficient outside the fixed cover enlarged by the identity.
This gives a finite remainder for \(P\), contradicting either nonintegrality or strict excess of the normalized representation rank by (4).

The selected reviews [R399](Yin_R_A0399_v1.md#abelian-denominators), [R237](Yin_R_A0237_v1.md#character-excess-in-the-banach-spectrum) and [R2004](Yin_R_A2004_v1.md#finding) cover the corresponding fixed compression, trace and polynomial arguments.
The uses above require no other conclusions of those claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2039 v1 statement](../../claims/Yin_C_A2039_v1.md#statement) | All assumptions and conclusions (1)–(5), including both moment formulations, finite remainders and the alternative rank obstruction. |
| [Finding](#finding) | [C2039 v1 argument](../../claims/Yin_C_A2039_v1.md#argument) | Whole proof, including (6)–(8), finite overlaps, rank drops, norm bounds, rationality, trace and passage from polynomial tests to the projection. |
| [Finding](#finding) | [C457 v1](../../claims/Yin_C_A0457_v1.md#decision-reviewed-abelian-denominators) | Coset coordinates and orthogonality in (1), checked here with a nonzero right side and several directions. |
| [Finding](#finding) | [C349 v1](../../claims/Yin_C_A0349_v1.md#decision-character-excess-in-the-banach-spectrum) | Character grouping and normalization for the summable idempotent under the stated class support. |
| [Finding](#finding) | [C2037 v1](../../claims/Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Degree-independent threshold (6), finite extraction and common abelian coset cover (10) for powers of the Gram matrix. |
| [Finding](#finding) | [Ope26h U001](../literature/Ope26h/Yin_U001.md#trace-support) | Conditional use of Theorem 1.1 and (1.1) for torsion-free groups at statement depth only. |
| [Finding](#finding) | [BCM04 U001](../literature/BCM04/Yin_U001.md#amenable-projective-trace) | Theorems 1.3 and 1.4 and Section 2 at the published assembly and Haagerup scope for countable torsion-free groups. |
