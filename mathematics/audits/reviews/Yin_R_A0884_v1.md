---
author: Yin
---

# Independent review of Brown measures from local ranks

## Finding

At 2026-12-20T10:45 UTC an isolated agent for Yin reviewed the complete [statement](../../claims/Yin_C_A0926_v1.md#statement) and [argument](../../claims/Yin_C_A0926_v1.md#argument) of the [initial revision](../../claims/Yin_C_A0926_v1.md#decision-initial) dated 2026-12-20T10:39 UTC.
The reviewer had no part in proof development and received the fixed claim, the applicable rules and human requirements, access to the named inputs and the relevant Task contracts.
The initial review used no development discussions, author defenses or previous findings on this claim.
After checking the mathematical inputs at their uses, I compared the corresponding parts of [R882](Yin_R_A0882_v1.md#finding), [R883](Yin_R_A0883_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R718](Yin_R_A0718_v1.md#finding) and [R813](Yin_R_A0813_v1.md#finding).

The argument establishes (1)–(3) with the stated hypotheses, trace conventions and quantifiers.
I found no unresolved mathematical dependency.

### Compact sets and the original matrix measures

For an affiliated matrix \(X\), the identities for \(X^\dagger X\) and \(XX^\dagger\) in [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) identify its kernel and image on affiliated columns with the corresponding projection summands.
Their dimensions use summed traces.
An element killed by every \(\Pi(f)\) in the meet has output support under every kernel projection, hence under \(p_C\).
Commutation of the images with one another therefore gives \(\Pi(a)p_C=p_C\Pi(a)p_C\).
This suffices for multiplicativity of compression.

The upper bound follows from \(\Pi(h)p_C=p_C\) for cutoffs equal to one near \(C\), followed by outer regularity in [C924](../../claims/Yin_C_A0924_v1.md#measures-from-cutoffs).
This works for the unit and for \(B\), since \(\Pi(B)(I_n\otimes p_C)=\Pi(hB)(I_n\otimes p_C)\).
For the unit, \(f=fg\) gives \(\Pi(f)^*=\Pi(g)^*\Pi(f)^*\) without assuming a star homomorphism.
One common \(g\) bounds the finite join of these ranges by a projection of trace at most \(\mu(K\setminus C)\).
Normality applies to the increasing net of finite joins, proving \(\tau(p_C)=\mu(C)\).

For the reverse matrix bound let \(q\) be the output projection of \(\Pi(1-h)\) for the second cutoff in the proof.
Then \(p_C\le q\le\pi_{\ker\Pi(g)}\), since \((1-h)g=0\) and \(1-h=1\) near \(C\).
Thus \(\tau(q-p_C)<\epsilon\).
The input to \(\Pi(B)\) from the \(n\) diagonal copies of \(\Pi(1-h)\) is exactly the sum of the \(p_C\) and \(q-p_C\) summands in those coordinates.
It follows that
\[
 \rho(B)\le \mu_B(K\setminus C)
           +\operatorname{rk}(\Pi(B)(I_n\otimes p_C))+n\epsilon .
\]
Since \(\mu_B(K)=\rho(B)\), this proves (3) for the original rank.
This includes zero and full cuts by \(\mu_B\le\min(m,n)\mu\) for \(m\) rows.
For a positive cut, multiplying the compressed base probability by \(\tau(p_C)\) restores the original trace on compressed supports.
The result is dominated by \(\mu\) on opens, hence on Borel sets, and has mass \(\mu(C)\) on \(C\) because all tests supported off \(C\) vanish after compression.
This gives the normalized restriction with no topology on the map.

I also checked the warning about commutation on the space \(\{1,2\}\).
Sending the first point indicator to the idempotent \(E=e_{11}+e_{12}\) and the other to \(I-E\) gives \(p_{\{1\}}=e_{11}\), with \(e_{11}E=E\) and \(Ee_{11}=e_{11}\).

### The exponential and the scalar law

For \(X_j\to X\) in measure, [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) gives the strict tail bound
\[
 N_X(s+\delta)\le N_{X_j}(s)+N_{X-X_j}(\delta)
\]
by adding the two bounded truncations and charging the ranks of the errors.
Take the lower limit in \(j\), then decrease \(\delta\) to zero.
Fatou with \(ds/s\) on \([1,\infty)\) yields lower semicontinuity of the positive logarithm integral.
Compression preserves convergence by the same rank bound and division by a fixed positive trace.
Both exponential maps with signs are continuous into measure and each image is a unit of the logarithmic ring with inverse given by the opposite sign.
The two positive logarithm bounds therefore control both parts of the full logarithm.
Completeness and metrizability of \(D\) give an open set on which \(\ell\) is bounded by Baire.
Differences give a bound near zero, and shrinking this neighborhood by an integer factor divides the bound by that factor by additivity.
This proves continuity and then real linearity.

For \(z\notin f(C)\) the inverse germ is a genuine two-sided inverse in the nonzero corner because the error vanishes near \(C\).
The series exponential equals \(1-wg\) in \(D\) by continuous point evaluations, shrinking the disk to have \(|w|\|g\|_\infty<1\).
Multiplication in the corner gives exactly the shifted operator.
Each term after applying \(\ell\) is a real linear combination of \(\Re w^j\) and \(\Im w^j\).
Continuity of \(\ell\) transfers the locally uniform convergence in \(D\) to locally uniform scalar convergence, proving harmonicity.
The Laplacian vanishes off \(f(C)\).
The corner formula at each shift therefore assigns the full Brown probability at least \(\mu(C)\) on \(f(C)\).
For a full cut the whole operator is already in this corner, and a zero cut gives the trivial lower bound.
Taking inverse images of closed sets proves domination there and then on all Borel sets by regularity.
The probabilities have equal mass.

### Matrices and exceptional shifts

For each leading block the root multiset is continuous, since every convergent subsequence of bounded root lists for converging coefficients yields the same limiting multiset by factorization.
Thus testing the root measures against continuous functions gives a Borel kernel, also at collisions.
If \(R\) bounds the moduli of all roots, the integral of each absolute logarithm over a disk of radius \(a\) centered at zero is bounded by \(2\pi\int_0^{a+R}r|\log r|\,dr\).
This bound gives local integrability and one conull set for the finitely many leading logarithms of the fixed matrix.
At a fixed shift the positive parts are bounded, so the scalar determinant integral is the potential of the averaged root measure even if the negative part diverges.

On the conull set, positivity of the determinants makes the represented leading minors units in the logarithmic ring.
Commutation passes to their inverses.
The first pivot times each leading minor of the Schur complement is the corresponding larger original leading minor, giving the successive ratios in the proof.
Unit triangular factors contribute zero logarithm by invariant coordinate corners, using reverse order for lower triangular matrices.
With the normalized matrix trace each scalar diagonal block has weight \(1/k\).
Multiplication by \(k\) gives the stated telescoping sum, including size one.
Both potentials are locally integrable and hence equal as distributions.
Their Laplacians give equal measures of mass \(k\), and the all-shift potential identity recovers the values even at a singular leading minor or a full logarithm of \(-\infty\).

### The trace and the examples

For each continuous seminorm \(P\), convergence at one positive radius \(b\) inside the series disk bounds \(b^j P(f^j)/j\) uniformly in \(j\).
Geometric summation at \(|t|<b/2\) gives the required \(O(t^2)\) remainder.
For \(X=\Pi(f)\) the second moment in Jensen's inequality is \(m=1+2t\Re\tau(X)+t^2\|X\|_2^2\).
It is finite and positive for small real \(t\).
On the spectral probability of \(|I+tX|^2\), the inequality follows directly by integrating \(\log u\le\log m+(u-m)/m\).
The two signs of \(t\) force equality of the linear terms, and testing \(if\) recovers the imaginary part with the same minus sign on both sides.
This uses square integrability for each fixed image alone.

Smooth bumps and a local reciprocal work also at the boundary of the interval or cube.
At derivative order \(r\) there are at most \(j^r\) assignments of derivatives to factors and at most \(r\) differentiated factors, giving one disk for all seminorms.
Applying the inverse condition to singletons yields the germ hypothesis of the [rank test in C924](../../claims/Yin_C_A0924_v1.md#the-commutative-test).
On a positive-length smooth interval the product rule realizes the length-two Taylor rank of [C925](../../claims/Yin_C_A0925_v1.md#rank-data).
Its coordinate has repeated eigenvalue \(x\), while subtracting \(x\) leaves \(e_{12}\) of normalized rank \(1/2\).
The classification cited there is of ranks, with the infinite Taylor weight excluded for measure-continuous realizations.

### Sources and limits

I checked the [HS07 author edition](../../literature/pdf/HS07--author.pdf#page=3), pp. 1 and 3–8, against U001 and U002.
Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 apply to a finite algebra with faithful normal tracial state, including the normalized corners and matrix algebras.
The two printing errors on pp. 6–7 are handled as recorded in U001.
Finite matrices whose entries have integrable positive logarithms belong to the matrix logarithmic ring by corner inclusion, matrix units and finite addition.
I accept [Theorem 2.7, (2.16)–(2.17)](../../literature/pdf/HS07--author.pdf#page=8) at statement and applicability depth, without a new proof audit.
I checked the factorization in [Proposition 2.24, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22) for nontrivial invariant projections.
Applying it to every shift and taking distributional Laplacians gives exactly the weighted Brown decomposition.
The bounded holomorphic calculation in C857 is a comparison only.

I checked [Kehle, Theorem 1.51](../../literature/pdf/Keh25.pdf#page=14) for the complete metric space, [Axler, Bourdon and Ramey, Theorem 1.23](../../literature/pdf/ABR01.pdf#page=24) for the harmonic limit, and Tao's [Corollary 1.4.47](../../literature/pdf/Tao11--author-preliminary.pdf#page=126) and [Theorem 1.7.15](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) for the nonnegative tails and absolute logarithms on sigma-finite products.
The latter bound allows [Tao's Corollary 1.7.23 on the completed measures](../../literature/pdf/Tao11--author-preliminary.pdf#page=222).
[Shapiro, Theorem 5.25](../../literature/pdf/Sha25--notes.pdf#page=62) states Jensen for a bounded input interval.
The tangent inequality above checks the unbounded positive variable directly.
I found no outstanding source issue.
This review concerns full logarithms and gives no omitted-zero formula on the singular locus of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), group rank quantization for [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract), or Task completion verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0926_v1.md#statement) | All compact cuts, normalized restrictions, rectangular ranks, scalar and matrix Brown measures, every shift, trace under pointwise square integrability and smooth examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0926_v1.md#argument) | Whole argument including rank bounds, Baire continuity, harmonicity, corner decomposition, elimination, singular shifts, Jensen and the stated examples. |
| [Finding](#finding) | [C924](../../claims/Yin_C_A0924_v1.md#decision-reviewed-central-disintegration) | Regular matrix measures from cutoffs, total masses, domination and the commutative rank test. |
| [Finding](#finding) | [C925](../../claims/Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Interval classification at its stated scope and the length-two Taylor representation. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Relative inverses, affiliated column images and kernels with projection dimensions. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, multiplicativity, corners and matrix normalization. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Affiliated Brown theorem and invariant-corner identity with the original trace weights. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Truncation and strict tail inequalities in finite trace. |
| [Finding](#finding) | [C857](../../claims/Yin_C_A0857_v1.md#decision-reviewed-holomorphic-rank) | Comparison with bounded holomorphic evaluation and elimination only. |
