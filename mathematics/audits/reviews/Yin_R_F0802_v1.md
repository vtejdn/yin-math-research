---
author: Yin
---

# Independent review of the rectangular graph completion

## Finding

At 2026-12-27T18:42 UTC I checked the whole [candidate of 2026-12-27T18:30](../../claims/Yin_C_F0798_v1.md#decision-rectangular-completion-candidate) for Yin as an isolated agent with no role in its development.
I received the fixed candidate and the scope of its permitted inputs, then read the indicated Task section, mathematical dependencies and necessary flag conventions.
I used no development discussions, author defenses or prior review conclusions.

**The proof establishes all four assertions at the stated scope.**
I found no mathematical gap requiring repair.
The finite identities hold for each fixed input almost surely in the auxiliary letters and allow rank loss of any size.
This realizes an expression in the affiliated and finite models of Axis B.
Neither eventual ordinary invertibility on random inputs nor Brown measure convergence follows from this review.

### Graph and ranks

The input copy makes \(B_0\) constant, and separate child variables keep each equation affine.
For the inverse node, \(H^*r_0=0\) gives \(HH^\dagger r_0=0\), hence \(H^\dagger r_0=0\) by \(H^\dagger H H^\dagger=H^\dagger\).
The constraint \(w=H^*b_0\) gives \(H^\dagger H w=w\), so applying \(H^\dagger\) to \(Hw=v-r_0\) forces the designated output.
Conversely the proposed \(b_0=(H^\dagger)^*w\) works because \(H^*(H^\dagger)^*\) is the initial support of \(H\).
This induction uses the Penrose equations over the free division ring and at finite tuples, including \(H=0\).

I checked the division ring reduction and the finite rank identity at the required scope.
Elimination gives the unnormalized channel rank \(r\), and the nullity error vanishes on the common nonsingular locus of the finite list.
A shrunk space would contradict free injectivity of any listed pencil.
I used the fixed affine determinant theorem as an established input, including its even-size convergence in probability to a finite value when no such space exists.
On a single admissible sample the union bound gives simultaneous nonsingularity with positive probability for each sufficiently large even \(n\).
The associated determinant product is therefore nonzero as a polynomial on real Hermitian coordinates.
Density gives vanishing of every minor of \(A\) of order \(rn+1\) whenever this order exists.
Identical direct sums take every size to such an even size, proving (5) with equality attainable at arbitrarily large sizes.
A constant pencil can also be viewed as having an unused letter.

### Extremal spaces

Restricting to \(E\) loses at most \(b-\dim E\) units of free rank, so its image bound gives \(\dim E-\dim\mathcal A(E)\le b-r\).
When \(\delta=0\) the zero space attains this bound, and when \(\alpha=0\) the entire input does.
Otherwise the smaller border in the proof of (6) has order \(a+b-r-1\) and rank at most \(a+b-r-2\).
A nonzero component in an extra column forces every original output into the coefficient span.
Any original input component then supplies every extra row, while an input confined to the added columns has dimension at most \(\alpha-1\le a\).
Thus the shrunk space guaranteed by the affine criterion lies in the original columns and its deficit there exceeds \(\delta-1\).
This works with either border empty and for arbitrary constant restrictions.

The defect is supermodular under sum and intersection, so the least-dimensional maximizer lies in every maximizer.
In particular \((T')^\perp\) attains the bound by the adjoint inclusion and the dimension difference, giving both orthogonalities.
The restriction to \(S\) already contains the full right kernel over the division ring by its nullity bound.
It remains the full kernel on restriction to \(S\cap\ker C_0\), since the graph gives zero output at zero input and constant subspace intersections commute with extension of scalars.
Applying (6) there produces a maximizer inside this intersection, proving \(C_0 S=0\).
Solving for the input basis gives \(B_0=A(s)J_0\), so the adjoint argument gives the other half of (7).

### Auxiliary matrices and solutions

The real pair of ordered off-diagonal entries is an invertible linear transform of two independent uniforms.
In the complex case conjugating the lower entry reduces the pair to the sum and difference of \(z_1\) and \({\rm i}z_2\).
Both constructions give joint absolute continuity in every allowed coordinate and second absolute moment \(1/n\) for each upper entry of each Hermitian letter.
For the selected coordinate images, a one-site column set has at least \(s_0 n-c\ge s_0\) neighbors for \(n>c\), and a multisite set has all \(s_0 n\).
The alternating path argument proves the required matching.
Its real insertion witnesses a nonzero minor even when outside the support of the law.

The projected range in \(S'\) has dimension at most \(n\dim T'\), leaving at least \(\alpha n\) quotient dimensions.
Injection after this projection and quotient implies injection modulo the original range.
Dually, the intersection of the actual kernel with \(S\otimes\mathbb C^n\) has dimension at least \(\delta n\).
Injection of the projection of \(V_0^*\) there gives surjectivity of \(V\) on the kernel.
The bound \(n>\max(a,b)\) suffices for both applications, with no test needed for a zero border.

Surjectivity permits correction by a kernel vector without changing the output, and injection forces \(t=0\) in every compatible solution.
Taking the minimum norm solution with \(C=-(C_0,0)\) gives (2).
The remaining kernel has dimension \(bn-\operatorname{rank}A(X)-\delta n=rn-\operatorname{rank}A(X)\).
Ranks and finite Moore–Penrose inverses are Borel, so integration and a countable intersection require only independence of the input and auxiliary sample within each size.
The good set need not be uniform in \(X\).

At a finite rank witness (3) gives an invertible evaluation of \(Q\), excluding shrinkage and hence giving free injectivity by the determinant theorem.
One can compute \(r\) using the original subtuple of the enlarged free family from the outset.
Its law is unchanged and the same elimination and inverse matrices work in the larger division ring.
Invertibility there makes the top row onto, so \(U\) maps onto the quotient by the image of \(A\).
Both right vector spaces have dimension \(\alpha\), giving injection and forcing \(t=0\) again.
This proves (1) without a bounded inverse hypothesis.

### Flags and joint ranks

The end orders are \(\dim S\) and \(\dim S'\), leaving equal middle dimensions \(r-\dim T-\dim T'\).
The coefficient inclusions give upper triangularity, and (7) preserves it when the output channels enter the middle.
For a nonzero proper \(E\subset S\) the independent coefficient units add all \(\delta\) rows, and minimality gives strict expansion.
The adjoint proof at the other end transfers back by orthogonal complementation since an invertible witness excludes a common kernel and a deficient total span.
Zero defects give empty corresponding ends.
A violating subspace over a finite extension would specialize with its basis rank preserved and all required image minors still zero.
The Schur complement at the witness is \(F(X)-zI\), whose determinant is a nonzero polynomial.
The invertible evaluations therefore survive each tight split of the middle over the algebraic closure, and finitely many basis entries suffice for a common finite extension.

For every list of auxiliary combinations, a permutation of the concatenated domain groups the maps by ends, with disjoint output groups and zero middle.
The same separation holds after adjoints or signed transposes, and in direct sums with drift couplings since those contribute no auxiliary coefficients.
This rank calculation uses the indicated diagonal copies.
A common invertible left change and repeated right change preserve total rank, and flag-preserving changes induce invertible maps on each diagonal quotient.
The calculation alone would give no assertion that arbitrary changes to the drift preserve a strict flag of the whole pencil.

### Source limits

I checked the stated interfaces of the fixed inputs without re-auditing the underlying Wigner comparison or the potential comparison.
The finite marriage theorem and the rectangular maximum-deficit formula (6) are proved locally at the required scope.
The candidate supplies no precise external attribution for these results.
Hall's theorem and the noncommutative rank formula associated with Fortin and Reutenauer are leads for source verification, with the rectangular affine specialization to be checked for the latter.
My source inspection was confined to the authorized inputs.
The responsible agent should verify the source statements and locators or record the pending attribution work separately from the mathematical verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0798_v1.md#statement) | All four assertions for fixed rectangular expressions, including singular inverse nodes, coupling and the square-output scope. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_F0798_v1.md#argument) | Affine system, output uniqueness, integral rank and universal bound with finite witnesses. |
| [Finding](#finding) | [Extremal spaces](../../claims/Yin_C_F0798_v1.md#subspaces) | Formula (6), minimal maximizers, orthogonality and both identities (7). |
| [Finding](#finding) | [Auxiliary letters](../../claims/Yin_C_F0798_v1.md#auxiliary) | Matching, density, projected quotient and actual kernel for the real construction. |
| [Finding](#finding) | [Completed system](../../claims/Yin_C_F0798_v1.md#equality) | Exact outputs, finite nullity, quantifiers and free invertibility. |
| [Finding](#finding) | [Complex laws](../../claims/Yin_C_F0798_v1.md#complex) | Joint real-linear change of coordinates and transversality. |
| [Finding](#finding) | [Flags](../../claims/Yin_C_F0798_v1.md#flags) | Strict ends, shifted numerator, field extension, middle refinement and joint ranks in the indicated copies. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite pseudoinverse and affiliated realization scope only. |
| [Finding](#finding) | [Finite graph](../../claims/Yin_C_F0619_v1.md#argument) | Solvability and unique output of the nested finite graph. |
| [Finding](#finding) | [Division ring](../../claims/Yin_C_F0477_v1.md#proof) | Elimination, integral channel rank and affiliated Penrose equations. |
| [Finding](#finding) | [Finite rank identity](../../claims/Yin_C_F0477_v1.md#statement) | Exact rank when the finite list is nonsingular. |
| [Finding](#finding) | [Rank transfer](../../claims/Yin_C_F0477_v1.md#relations) | Rank reduction and vanishing nullity errors used for the affine graph. |
| [Finding](#finding) | [Dimension estimate](../../claims/Yin_C_F0385_v15.md#blocks) | Shrinkage implies singularity at all finite tuples and positive free nullity. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0385_v15.md#statement) | Free injectivity, detection of shrinkage and simultaneous large even witnesses. |
| [Finding](#finding) | [Joint flags](../../claims/Yin_C_F0628_v1.md#statement) | Strict diagonal copies and the common level field. |
| [Finding](#finding) | [Field convention](../../claims/Yin_C_F0592_v1.md#assembly) | Finite witness and the two-sided flag over a finite extension. |
| [Finding](#finding) | [Strict splitting](../../claims/Yin_C_F0424_v1.md#flag) | Tight splitting over the algebraic closure and descent of finitely many basis entries. |
