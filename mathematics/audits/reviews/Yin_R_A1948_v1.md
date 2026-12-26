---
author: Yin
---

# Independent review of bounded rational approximation at a prescribed norm

## Finding

At 2026-12-26T17:40 UTC I independently reviewed for Yin the entire [C1981 v1 submission](../../claims/Yin_C_A1981_v1.md#decision-initial) dated 2026-12-26T17:38 UTC.
I worked in an isolated agent context and took no part in developing the proof.
I read the statement, argument, relevant Task contracts and mathematical inputs without development dialogue, drafts, defenses or prior verdicts on the submission.
I formed my mathematical findings before checking the selected decisions and review coverage of the five direct Claim inputs.

The proof establishes (3), its sharper finite denominator bound, (4) and all the stated consequences under (1).
The result leaves open both the unrestricted deletion question of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and the lower bounds of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).
For infinite denominator the proof gives no exact representation in the division closure, and the logarithmic test still requires a bound on the approximation costs.

### The endpoint and the graph

The kernel of the closed operator \(Y-Z\) lies in the domain of \(Y\).
On its intersection with \(\mathbf1_{[t,\infty)}(|Y|)\) one has \(t\|\xi\|\le\|Y\xi\|=\|Z\xi\|\), forcing \(\xi=0\).
Polar decomposition of the projection of this kernel onto the complementary spectral space bounds its dimension by \(m-d_t(Y)\), even for nonclosed image.
The affiliated equality in (2) puts the whole kernel of \(C\) in that of \(Y-Z\), giving the two lower inequalities with the endpoint included.

In the finite system of C837 the choice of a lift of the input can be nonunique.
The graph identity gives \(OP=YBP\) on affiliated columns, where \(BP\) is onto because the graph has every affiliated input.
The initial projection of \(BP\) is \(P-\pi_{\ker\binom TB}\), of trace \(m\), so \(\nu T=h+m\).
The polar isometry maps this initial summand onto the entire input of \(Y\), while \(|BP|\) is invertible in the affiliated initial corner.
Apply the congruence calculation of C1809 to \(I-t^{-2}Y^*Y\) to count the strictly negative spectrum of \(PHP\).
Indeed, for an affiliated invertible \(S\) and a selfadjoint affiliated \(X\), consider the spectral projection \(e\) of \(S^*XS\) on \([1/L,L]\) with \(L>1\).
As in [C1805 (3)](../../claims/Yin_C_A1805_v1.md#congruence-in-the-affiliated-ring), \(\mathbf1_{(0,\infty)}(X)Se\) is injective on the affiliated columns in \(e\).
A nonzero kernel projection in the band would compress the form to a strictly positive operator and simultaneously to a nonpositive one.
Exhausting the positive spectrum and using the inverse transformation proves equality with no bounded inverse assumption.
The negative count for \(PHP\) is therefore \(m-d_t(Y)\), leaving \(h+d_t(Y)\) inside \(P\), including the hidden kernel and the mass at \(t\).

### Comparison and the cost of the equations

As \(\delta\downarrow0\), the two orthogonal projections used to prove (5) increase to the strictly negative projection of \(PHP\) and the projection \(I-P\), respectively.
Fix \(\delta\) once their joint codimension is below \(r\).
Choosing \(\lambda\delta>\|H\|+2\|H\|^2/\delta+\delta/2\) makes the unshifted form at most \(-\delta(\|x\|^2+\|y\|^2)/2\) on their sum.
Thus \(0<\eta<\delta/2\) leaves its intersection with the positive spectral space trivial, proving the strict rank bound.

The difference between the witness rank and \(h+s\) is integral.
An identity summand increases a deficient rank, and each extra zero column of the three graph matrices increases \(h\) by one without changing the graph.
Using (5) after this adjustment ensures strict comparison with \(X^*X\).
The positive part belongs to the reduced algebra, and continuity at one fixed comparison matrix allows the total norm error after group-ring approximation to stay below \(\eta/2\).
Since the positive part dominates the shifted matrix, adding \(B^*B+\lambda T^*T\) gives (6) with the claimed sign and \(\operatorname{rk}W\le\operatorname{rk}X=h+s\).

Each scalar Schur pivot is bounded below by \(\eta/2\) by minimizing the Gram form with the surviving variables fixed.
Spectral permanence and C1698 therefore give \(L^{-1}\) over \(\mathcal B\).
In positive width, conjugating (6) by \(L^{-1/2}\) gives
\[
 t^{-2}L^{-1/2}O^*OL^{-1/2}
 \le I-(\eta/2)L^{-1}
 \le (1-\eta/(2\|L\|))I .
\]
The other factor \(L^{-1/2}B^*\) is contractive, giving the strict norm inequality for \(Z\).
Only the inverse enters (7), so this estimate requires no square root in \(\mathcal B\).
In zero width the output vanishes.

For \(Cx=0\) the unique lift with \(Fz=Jx\) is \(z=L^{-1}B^*x\).
Conversely \(z\in\ker\binom TW\) gives \(Fz=JBz\).
These maps are inverse on the indicated affiliated modules, so \(Zx=Oz=Yx\) there and
\[
 \nu C=\nu T-\operatorname{rk}(WP)
 \ge h+m-(h+s)=m-s .
\]
This proves the upper bound without charging the hidden kernel to the input.
For a projection range in C837, taking \(O=0\) replaces the negative count by \(\operatorname{rk}(BP)=\mathrm t(p)\) and leaves nonnegative dimension \(h\) in \(P\).
The same inverse maps give \(\ker C\subseteq pU^m\) with dimension at least \(\mathrm t(p)-s\), also for a zero or proper range.

### Residues, closures and the sum

Direct sums give the additive monoid of C1980 for any group.
A finite monoid in the circle is a subgroup since each element has finite order, and a subgroup of order \(d\) is the entire grid of step \(1/d\).
The common kernel defining \(h\) gives \([-h]\) in the monoid by rank plus nullity, so the first grid point strictly above \(k d_t(Y)\) is admissible for the amplified graph.
For infinite cardinality, rational residues of unbounded order give arbitrarily fine grids, while a single irrational residue gives nonzero steps arbitrarily close to zero by differences of two nonnegative multiples taken in increasing index order.
The resulting positive multiples give arbitrarily fine nets in either direction.
Thus the translated set of permissible \(s\) meets every open interval immediately above the required value.
This uses no free product hypothesis or closure under subtraction in the infinite case.
Additivity of spectral mass on direct sums now gives (3), including both limits after division by \(k\).
For \(d=\infty\), normality gives \(d_t(Y)\to0\) as \(t\to\infty\), so choosing near minimizers at \(k=1\) and using \(\mathcal B\subseteq D\subseteq R\) proves the closure equalities without requiring attainment.

For finite \(d\), the additive group generated by nullities contains \(\mathbb Z\) and maps onto the grid modulo \(\mathbb Z\), giving precisely the denominator in C775.
If any nonidentity element had a finite conjugacy class, a real or imaginary part of the class sum would be central, selfadjoint and nonscalar.
Two nonzero nonnegative continuous functions on its spectrum with disjoint supports yield central \(a,b\) of positive rank with \(ab=0\).
For \(j\operatorname{rk}b>\operatorname{rk}a\), centrality gives \(a v^* b^{\oplus j}v=0\) for every comparison column, contradicting \(a^2\ne0\) by norm convergence.
The Fourier coefficients of each central element of \(M\) are square summable and constant on conjugacy classes, hence vanish off the identity, also for the trivial group.
The nonzero central projection of C775 (1) must be the identity, proving \(D=R\) and giving the entire projection range as \(\ker(I-p)\).

C837 supplies the rectangular relative inverse over \(R\).
The polar isometry of \(A\) preserves the summed trace between its supports, converting \([t,\infty)\) for \(|A^\dagger|\) to \((0,1/t]\) for \(|A|\).
The error in each normalized cost lies in \([0,1/(d(n+1)^2)]\), giving (4) by summation.
For \(0<u\le1\) the number of included thresholds is \(1+\lfloor-\log u\rfloor\), also when \(u=1\).
It exceeds \(-\log u\) by at most one, and zero and values above one contribute nothing.
Monotone convergence and the total positive spectral mass \(\operatorname{rk}A\) give the asserted finiteness equivalence and discrepancy, uniformly bounded in fixed sizes since \(2/d\le2\).

### Source scope

I checked the relevant arguments and the selected decisions against [R1658](Yin_R_A1658_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R1772](Yin_R_A1772_v1.md#finding), [R1947](Yin_R_A1947_v1.md#finding) and [R727](Yin_R_A0727_v1.md#finding), respectively in the order of the five Claim inputs below.
Each covers the cited use independently.
I used those results at the indicated scopes without reauditing the entire upstream chains.
The [AGKP25 source inspection](../literature/AGKP25/Yin_U001.md#agkp25-u001) identifies the convention in §1.1, pp. 1–2 of arXiv v4.
Bounded convergence of the positive roots gives the summed support trace, and compression to the two finite corners gives rectangular comparison matrices.
The implication (1) is assumed here, so no external comparison theorem or quasitrace assertion enters the proof.
I relied on that source inspection for the attribution and found no missing source or unresolved mathematical premise at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1981 v1 statement](../../claims/Yin_C_A1981_v1.md#statement) | All hypotheses and conclusions, including (1)–(4), the sharper grid bound, logarithmic discrepancy, closures and internal kernels. |
| [Finding](#finding) | [C1981 v1 argument](../../claims/Yin_C_A1981_v1.md#argument) | Whole proof including unbounded domains, inertia, (5)–(7), cancellation of the auxiliary nullity, amplification and both denominator cases. |
| [Finding](#finding) | [C1698 v1](../../claims/Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | Bounded rational algebra and elimination of the positive Gram matrix using scalar bounded inverses. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Finite systems for graphs and projection ranges, dimensions on affiliated columns and rectangular relative inversion. |
| [Finding](#finding) | [C1809 v1](../../claims/Yin_C_A1809_v1.md#decision-reviewed-free-affine-tests) | Inertia on a graph under affiliated congruence, applied with reversed sign to count the strict negative part. |
| [Finding](#finding) | [C1980 v1](../../claims/Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Addition of rank residues and density of nonnegative multiples of an irrational residue. |
| [Finding](#finding) | [C775 v1](../../claims/Yin_C_A0775_v1.md#decision-reviewed-radical) | Nonzero central cut of equality in (1) under the verified finite denominator hypothesis. |
| [Finding](#finding) | [AGKP25 U001](../literature/AGKP25/Yin_U001.md#agkp25-u001) | Support for the comparison convention, summed trace and compression to finite corners only. |
