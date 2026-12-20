---
author: Yin
---

# Independent review of the center after rational extension and rank completion

## Finding

At 2026-12-20T20:28 UTC I completed an initial independent review for Yin of the entire [C1022 v1 statement](../../claims/Yin_C_A1022_v1.md#statement) and [argument](../../claims/Yin_C_A1022_v1.md#argument) registered at 2026-12-20T20:24 UTC.
I was a separate Codex reviewer with no role in proof development.
I received the fixed claim, the review scope, the applicable rules and access to the named mathematical inputs.
I read the claim first and checked the dependencies at their uses, including the review of C1020 and the primary passages below.
I examined C1021 directly while its decision was open and consulted its separate finding after forming my own conclusions.
I received no development discussion, author defense or prior finding on C1022.

**Conclusion.**
The argument establishes both (1) and (2) in their stated generality.
I found no unresolved mathematical step.
The identification in (1) concerns the actual embedded field, including for finite and imperfect ground fields.
This finding covers an intermediate result for [Task A0009](../../tasks/Yin_T_A0009_v1.md#contract).

### Polynomial sublevels

The empty sublevel, in particular for negative \(a\), is closed.
For a point in the closure, Noetherianity gives a finite decomposition on the space of \(k\)-points because descending chains of closed sets give ascending chains of vanishing ideals.
On removing the other components the remaining open part of \(V\) is nonempty and dense, so \(Y\cap V\) is dense even if the chosen point lies on several components.
Irreducibility makes the polynomial function ring a domain.
Its localization at the point is injective and Noetherian, and Krull intersection applies to the maximal ideal with the local ring as finite module.
Thus the descending filtration on each finite-dimensional \(L_{n+l}\) eventually vanishes.

The induced graded pieces for \(L_n\) inject into those of \(L_{n+l}\), so representatives from \(L_n\) can be retained in the larger basis.
After subtracting its value at the point, each monomial raises filtration degree.
The resulting compression has \(h_n\) diagonal blocks \(D(z)\), with the triangular bound valid for rectangular blocks by reversing both block orders if necessary.
On the other side, evaluations on \(Y\cap V\) span the dual since their common kernel is zero.
An invertible output evaluation turns the full matrix into the block diagonal of the \(D(x)\) times the input evaluation.
These scalar changes commute with the coefficients.
The [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) alone give \(h_n\rho(D(z))\le h_{n+l}a\).
For \(a,l>0\) a violation would force growth by the fixed factor \(\rho(D(z))/a>1\) every \(l\) steps, contradicting the polynomial bound.
For \(a=0\) or \(l=0\) the inequality already suffices since \(h_n\ge1\).
This includes finite fields and requires no faithful rank or regularity.

### Scalar extension and specialization

I checked [C1020](../../claims/Yin_C_A1020_v1.md#argument) with [R979](Yin_R_A0979_v1.md#finding) for the non-discrete case.
Full central denominators preserve rank by the Sylvester inequality.
Thus the uniqueness on localization identifies every polynomial rank giving them full rank.
The shifted Jordan substitutions dominate the starting rank by triangularity and have rank at least \(1-h/m\) on each fixed monic polynomial of degree \(h<m\), giving greatestness in the limit.

In [C1021](../../claims/Yin_C_A1021_v1.md#argument) the minimal tensor argument gives simplicity and the exact scalar center before completion.
The first column in the regular representation recovers all coefficients, giving completeness for a finite extension.
The product basis multiplies the degree divisors in a tower, so any two choices agree in their finite compositum and define one rank on \(E_\Omega\).
Non-discreteness persists on the isometric copy of \(E\).
For regularity I checked that approximation in the nonzero \(L\) corner gives inner inverses of the shifted matrix approximants over the extended field.
The defect changes by at most three times the approximation error, also for singular approximants.
The identities \(Z_iG=H-L_i\) and \(XU_j=Q_j\) leave errors of rank at most \(r(L_i)-r(L)\) and \(r(Q)-r(Q_j)\) beyond the preceding defects.
Each correction factors through the old defect and reduces its rank by at least half, so the successive inverse candidates converge in the completion.
This agrees with [R980](Yin_R_A0980_v1.md#finding) and assumes nothing about the center after completion.

For fixed \(D\), infinitely many exceptions to convergence in (3) would give a sequence of distinct points whose ranks admit a cluster point in the closed exceptional set by compactness.
Every nonzero central polynomial is eventually a unit upon evaluation, so the cluster point gives full rank to all such polynomials.
Uniqueness forces this point to equal \(r_g\), which lies outside the exceptional set.
For (4) the lift \(P\) of \(Y\) may instead vary with the point since \(K[\lambda]=K(\lambda)\).
One uses the pointwise upper bound in (3) on \([H,P]\), with \(d(\lambda)\ne0\).
The estimate \(r_g([v,P])=r_g([v-z,P])\le2r_g(v-z)\) is uniform in \(P\).

### From commutators to a field center

For the projection in the finite matrix argument the commutator sends each \(u_i\) to \(Au_i\), so \(m\le n\delta\).
A vector and its compressed image independent on the complement would enlarge the list.
The compression is therefore scalar, including in dimension one and characteristic two.
The remaining rows and columns contribute at most \(4m\), also sufficient for zero complement.
On a unital matrix copy the equivalent diagonal matrix units have rank \(1/n\), so elimination gives the required normalization.
Approximating just \(v(\lambda)\) gives a scalar error bounded by \((0.1+4\cdot2.2)\epsilon<10\epsilon\).

For a central idempotent, approximation and specialization cost another \(2\epsilon\).
Its rank is consequently zero or one as \(\epsilon\) decreases.
In the latter case the complementary idempotent has rank zero by orthogonal additivity.
Faithfulness therefore leaves only zero and the identity as central idempotents.
Now \(zaz=z\) for central \(z\) makes \(e=za=az\) the identity of \(zB\).
Both \(ex\) and \(xe\) belong to that ideal, so both equal \(exe\).
For nonzero \(z\), \(ez=z\) forces this central idempotent to be the identity of \(B\).
Thus the center is a field before any use of simplicity of \(B\).
The completed faithful Sylvester rank gives a complete rank ring, and the field center gives irreducibility, so the continuous ring criteria yield simplicity.

### The scalar graph and inseparable powers

In (2) over \(\Omega\), the fiber away from the zeros of \(d\) is nonempty by (5) and unique since \(20\epsilon<1\).
The algebraic closure is infinite even for finite \(K\).
Clearing the finitely many denominators in division and Bézout identities preserves the roots of the monic greatest common divisor off a finite set.
A unit divisor would leave empty fibers, and distinct monic irreducible factors would remain coprime of positive degree there.
For the remaining factor \(h(y^q)\), irreducibility ensures \(\gcd(h,h')=1\) after removing all common characteristic powers from the exponents.
Monicity and this identity preserve the number of distinct roots of \(h\) generically.
Each lifts over \(\Omega\), so uniqueness forces degree one and gives (6).

For infinite \(K\) the interpolation system has the same rank over the subfield and the larger field.
A nonzero solution cannot have zero denominator, and cross multiplication has degree at most \(2m\), so more than \(2m\) good points suffice.
For finite \(K\) the Frobenius \(x\mapsto x^{|K|}\) conjugates the multiplication matrices in each finite extension by a \(K\)-linear basis change.
Thus it preserves rank and carries the unique fiber to the unique fiber at the transformed point.
Applying (6) at both points gives coefficient invariance of \(R\) by uniqueness of the reduced fraction with monic denominator.

Now (3) applies to the fixed expression \(v^q-R\).
At specialization the scalar commutes with \(v(\lambda)\), and in \(B\) the element \(z\) commutes with \(v\).
Each difference of powers therefore costs only one rank error, independent of \(q\).
The embedded \(K(t)\) commutes with \(B\) by continuity, so \(z^q-R\) is central and its rank at most \(11\epsilon<1\) forces equality to zero.

For \(q>1\) the Jordan substitution preserves invertibility of denominators by its diagonal.
Flattening the image rank and dividing by \(q\) gives a normalized Sylvester rank on the original extension, hence the same rank by uniqueness.
Entry bounds ensure completeness in matrix size \(q\) and preserve the triangular form on extension to \(B\).
The strictly upper triangular part commutes with \(zI_q\) and has zero \(q\)-th power.
Consequently \(R(tI_q+J_q)=R(t)I_q\).
In the expansion over \(K(t^q)\) independence follows by clearing denominators and separating exponent classes.
The highest positive exponent \(j<q\) would contribute its coefficient unchanged to the \(j\)-th superdiagonal, forcing \(R=S(t^q)\).
For infinite \(K\), (6) now supplies infinitely many distinct arguments \(\lambda^q\in K^q\) with values in \(K^q\).
Interpolation gives \(S\in K^q(t)\), which also holds for finite fields by perfection.
Taking coefficient roots in its numerator and denominator gives a \(q\)-th root of \(R\) in \(K(t)\).
Injectivity of the power map on the field center identifies that root with \(z\).

### Source coverage

I accept the inputs at their stated uses.
In The26b version ed88ff78 I checked [Lemma 31.1, Tag 00FN](../../literature/pdf/The26b--algebra-20261002.pdf#page=63) on localization, [Lemma 31.3, Tag 00FO](../../literature/pdf/The26b--algebra-20261002.pdf#page=64) in the section cited by C F91 and [Lemma 51.4, Tag 00IP](../../literature/pdf/The26b--algebra-20261002.pdf#page=121) used in C541.
I checked BS24 arXiv v3, pp. 9, 11, 13, 15, 31–32 and 45–46, including the argument of Theorem 9.5 at the level of its stated inputs.
The converse from completeness to continuity is in the paragraph following Theorem 4.4.
Theorem 9.5 supplies a unital matrix copy over the actual center for a single element without a field restriction.
I found no outstanding source issue in these uses and did not re-audit the underlying continuous geometry, algebraic density or commutative algebra foundations.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1022_v1.md#statement) | Both (1) and (2), including simple regular completion, identification of its embedded center and arbitrary normalized Sylvester ranks over any field. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1022_v1.md#argument) | Whole proof, including filtered interpolation, (3)–(6), central idempotents, rationality, Jordan substitution and coefficient descent. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#central-restriction) | Generic localization, greatestness and uniqueness under the normalized substitution. |
| [Finding](#finding) | [C1021](../../claims/Yin_C_A1021_v1.md#statement) | Regular completion, finite scalar extensions, compatible normalizations and preservation of non-discreteness. |
| [Finding](#finding) | [BS24](../literature/BS24/Yin_U001.md#bs24-u001) | Rank ring criteria, corners, center, simplicity and single-element density. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) | Filtration at the point, Krull intersection and evaluation method. |
| [Finding](#finding) | [C F91](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity of a finite type algebra over a field. |
