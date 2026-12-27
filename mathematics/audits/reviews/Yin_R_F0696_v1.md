---
author: Yin
---

# Determinant comparison for varying channel algebras

## Finding

On 2026-12-27T05:28 UTC I independently reviewed the whole [statement](../../claims/Yin_C_F0692_v1.md#statement) and [argument](../../claims/Yin_C_F0692_v1.md#argument) in the version identified by the [candidate decision](../../claims/Yin_C_F0692_v1.md#decision-varying-algebra-candidate) of 2026-12-27T05:16 UTC.
I was a separate agent outside proof development.
For this initial review I received the fixed candidate, its listed inputs, the indicated Task scope and the applicable rules.
I checked the cited steps and necessary source facts without development discussions, author defenses or prior review conclusions on this argument.

**Verdict.** The proof establishes (2), its upper bound at every prescribed sublinear rank, the uniform family assertion and the extension under factorization through the paired representation.
The Jordan example meets the hypotheses with \(\ell=p\).
I found no mathematical gap or unresolved substantive source input at this scope.
The sufficient rank may grow with \(n\).
Fixed rank reduction, random pencil estimates and convergence in Axis B remain outside this conclusion.

### Units, tails and interlacing

The two reversals in the second component of \(\psi_n\) make it multiplicative.
On the tensor algebra \(\natural_n\) reverses products, so a unit of either sign has inverse of that sign.
An invertible skew site matrix exists for even \(N\).
Tensoring it or the identity with the algebra unit gives a unit direction of the required sign.
On each such affine line the determinant of left multiplication has nonzero leading coefficient, proving density.
A nonidentity idempotent \(\rho_n(1)\) would confine the represented columns to a proper subspace after tensoring, contradicting (1) by density.
Vanishing of \(B_*\) would likewise force \(P(Y^0)=0\), since a polynomial vanishing on the sign ball vanishes on the whole sign space.
Both maxima exist by compactness, and the zero increment gives \(M_n(r)>0\).

All constants in (3) can be taken independently of \(N\).
There are at most \(m^2\) products in any coefficient, and extraction of a site block from a matrix on channels and sites cannot increase rank or norm.
This last observation applies in particular to the section used after passage to the limit.
For (5), a positive fraction above \(T\) would give that property in a single coefficient along a subsequence.
Taking \(\lceil n/\log T\rceil\) of those values contradicts the positive logarithm hypothesis.
The same selection below \(C_1/T\) among retained values costs at least \(n/2\) in negative logarithms.
The resulting sublinear counts can themselves be used in the tail assumptions, giving (5).

For (6) put \(D=pN\) and take \(u\) at least both \(\ell\) and the actual represented rank of the difference, with \(u\log T=o(n)\).
Restriction to the kernel of that difference interlaces the two lists in both directions.
For the upper estimate the comparison uses precisely \(\sigma_1,\ldots,\sigma_{D-u}\), and for the lower estimate it uses \(\sigma_{u+1},\ldots,\sigma_{D-\ell}\).
The missing terms of the retained list cost \(o(n)\) by the tail bounds.
The remaining logarithms of the new matrix cost \(O((u+\ell)\log T)\) by its norm and inverse norm.
This argument permits zeros among the discarded values and never takes their logarithms.

### Which simple actions survive in the limit

In the limiting flag the endomorphisms of a simple module are scalar by the invariant kernel argument, and distinct types have zero intertwiners.
For the simultaneous action on successive basis vectors, a zero kernel when projecting the orbit onto the earlier coordinates would express the last component as a module map from their product.
Evaluating at the unit would make the last basis vector dependent on earlier ones of its type.
Hence the kernel is the full last module and the induction in the cited interpolation argument gives surjectivity onto \(S\).

For every fixed coordinate vector \(x\), faithfulness of \(\psi_n\) lifts the characteristic polynomial identity from matrices to \(B_n\).
Evaluation is a finite polynomial in the converging data, including the unit.
Thus \(x^{2p}=0\) for \(x\in J=\ker\pi\), since the paired limiting matrix is then strictly upper block triangular.
To pass from individual elements to powers of the ideal, a stable nonzero power \(L=JL\) would have a shortest generating list.
The coefficient of its last generator belongs to \(J\), so subtracting that coefficient from the unit yields an invertible element and eliminates the generator.
This proves \(J^h=0\) with \(1\le h\le m+1\) by dimension, also after matrix amplification.
The image of every nilpotent ideal in each full matrix quotient vanishes, whence \(\sharp J=J\).
For a simple \(B\)-module \(V\), the alternative \(JV=V\) would give \(J^hV=V\), so \(JV=0\).
The matrix units of one summand of \(S\) then identify \(V\) with the corresponding column module.
The flag therefore sees all types even if the limiting representation has a kernel.

The fixed section gives \(R=j(\pi(X)^{-1})\) of norm \(O(T)\), so \(XR-1\) lies in the amplified ideal and has norm \(O(T^2)\).
The finite inverse series multiplied on the left by \(R\) gives a right inverse of norm \(O(T^{2h-1})\), hence a two-sided inverse in finite dimension.
Using that same inverse in the varying coordinates changes the product and unit by \(O(\eta_n T^{2h})\) in total.
The product bound in (3) makes the geometric series uniformly bounded when this tends to zero.
Both steps avoid an estimate for the inverse of \(\psi_n\) on its image.

### One circle for all small singular values

Since \(h\ge1\), replacing the sign projection and representation by their limits costs \(O(\eta_nT)=o(T^{-1})\) in represented norm for (8).
The initial rank change from the original center costs \(O(k)\) singular indices.
For every fixed \(A>0\) the count below \(A/T\) is therefore at most \(k_-(A+1)+O(k)\), whose product with \(\log T\) is \(o(n)\) by (5) and the choice of \(T\).
For \(Z_*=\Pi Z\) the identity
\[
  (\sharp\otimes{\rm id})Z_*=\tau({\rm id}\otimes\mathsf T)Z_*
\]
makes the second block of the paired representation exactly \(\tau\) times the full transpose of the first.
Thus the small count doubles, while the determinant in (1) still uses just \(\rho_n\).
The fixed similarity to flag coordinates changes thresholds by at most its condition number.
If a diagonal block has an \(a\)-dimensional small right singular space, adjoining the earlier inputs and imposing zero earlier outputs leaves at least \(a\) dimensions.
On that subspace the image has only the designated block component, with norm bounded by the small threshold times the input norm.
This proves the needed count in each simple action, even with arbitrary blocks above the diagonal.

Composing a factor anti-isomorphism with transpose gives an automorphism, whose matrix-unit images \(F_{ij}\) give a conjugating basis \(F_{i1}v\) for nonzero \(v\) in the range of \(F_{11}\).
On a fixed factor \(HH^{-\mathsf T}\) is scalar, so \(H^{\mathsf T}=\epsilon H\), \(\epsilon=\pm1\), and \((H^{-1}C)^{\mathsf T}=\epsilon\tau H^{-1}C\).
The fixed left multiplier only changes the counting threshold by a constant.
For a skew singleton, the positive singular spaces pair under the normalized antilinear map of square \(-I\), and even total order allows pairing the kernel too.
For a symmetric singleton the corresponding map of square \(I\) has a fixed real form on each positive singular space.
An orthonormal basis of this real form gives a complex orthonormal basis of that space.
These are exactly the congruences used in the correction.

For each changed parameter \(0\le s<2/T\), \(|s+4w/T|\ge2/T\) for every \(|w|=1\).
A pair uses the transpose relation for its second member, and a skew block counts both singular coordinates.
Complex linearity preserves the same \(w\) in every factor and both projections.
For the resulting direction \(D\), \(\pi(\Pi j(D))=D\) by the induced symmetry.
Passing to \(\Pi_n\Pi j(D)\) costs \(O(\eta_n/T)\) in norm, and fixed block extraction, linear combination and transposition preserve the sublinear rank bound with its factor \(\log T\).
The stability estimate now applies on the whole circle.
Only the actual difference \(Z+wL-Y^0\) enters (6).
The norm estimate for \(Z_*-Z\) would by itself give no such rank control.

### Polynomial bounds and rank choices

In (10) the singular terms are orthogonal on both sides within each coefficient before projection.
Unit phases therefore give a uniform norm bound after projection, and a single projected term has bounded coefficient rank.
Every line on which the rank degree bound for \(P\) is used stays in the actual sign space.
Applying the reversed polynomial estimate separately costs at most a fixed multiple of the sum in (5) in logarithms.
For the resulting centers the rank allowance in (8) is \(C_0 k_++r\).
The inverse on the circle has the right sign, so scaling it into the ball of \(G\) costs \(O(d\log T)=o(n)\) in logarithms.
Applying the maximum principle to \(P\) on this circle covers singular centers too.

For the converse, use the repaired \(X_0\) at \(w=1\).
The common two-sided site mask commutes with the sign operation and produces degree at most \(2d\) in \(N\) variables.
On the Boolean cube, inclusion-exclusion bounds each multilinear coefficient on a set of size \(j\) by \(2^j\) times the largest absolute evaluation on its subsets.
The logarithm of the resulting factor is \(O(d\log(eN/d)+\log(2d+1))=o(n)\) for positive integral \(d\), with factor one for \(d=0\).
Thus the mask supplies the claimed value with \(q(V')\le2d\), independently of cancellation.

The radius \(T^{-(2h+3)}\) costs \(o(n)\) in logarithms and gives \(|\lambda X_0V'|=O(T^{-3})\).
The order of multiplication follows from \(W=W_0(1+\lambda X_0V')\).
Consequently \(X-X_0=-\lambda X_0V'X\) has norm \(O(T^{-2})\) and coefficient rank \(O(d)\).
The represented correction to the identity has norm below \(1/2\) and rank \(O(d)\), so only \(O(d)\) eigenvalues counted with algebraic multiplicity can change the determinant and each costs \(O(1)\) in log modulus.
This gives (12).
For \(F=X-Y^0\), the bound \(s_j(F_a)\le s_j(Y_a^0)+C'T\) on the first \(q(F)\) indices costs at most \(q(F)\log(1+C'T)\) beyond the original positive tail per coefficient.
The projected singular parameter argument therefore applies once more, and the final common scaling costs only \(O(q(F))\) in logarithms.

The constants from the limiting flag and section need only be fixed along the selected subsequence.
After selecting that subsequence one may let \(T\) grow slowly, including any prescribed \(r=o(n)\) in the logarithmic constraint.
A violating selection from a uniform family inherits all the bounded data and tail hypotheses.
For the lower bound a violation at any fixed \(\lfloor\gamma n\rfloor\) with loss exceeding \(\gamma n\) is then impossible eventually by monotonicity.
Taking successive sufficiently late cutoffs for \(\gamma\downarrow0\) gives one common sufficient rank.
Uniformity of the upper error is for a prescribed sublinear rank schedule or a family with a common sublinear upper bound.
It cannot mean a single error rate over all unrelated sublinear schedules at once.
For example, with scalar channels, positive transpose sign, \(Y^0=I\), \(P=\det\) and \(G=1\), one has \(\log M_n(r)=r\log 2\) for integral \(0\le r\le N\).
At most \(r\) nonzero eigenvalues of the increment contribute, each of modulus at most one, and a coordinate projection attains equality.

### The quotient and the example

The joint kernel is the intersection of \(\ker\rho_n\) and its inverse image under \(\sharp_n\), hence a stable two-sided ideal.
Orthogonal lifting followed by sign projection is a section on signed tuples since the quotient map intertwines the symmetries.
Its coefficient norm and rank bounds use only the dimension and uniform finite data.
Lifting a base and a direction gives the required line degree bound downstairs.
For a quotient unit, shifts of any lift by \(t1\) avoid the nonunits except at finitely many \(t\).
Equation (1) holds on all units, so these shifts are permissible even for the negative sign.
The inverses after projection converge at \(t=0\), and factorization of \(G\) removes all dependence on inverse growth upstairs.

The represented center is unchanged.
For each quotient coefficient the rank used to approximate its \(j\)-th singular value is at most \(m(\lceil j/m\rceil-1)<j\).
The positive logarithm estimate thus repeats each original term at most a bounded number of times, plus a bounded cost per index.
Projection and lifting change the log norm of \(G\) by at most \(d\log C_3\) and the two centered comparisons by \(O(r)\) with rank enlarged to \(\lceil C_3r\rceil\).
Scaling the increment alone leaves the center fixed, so the upper estimate and lifted lower schedule retain their uniformity.

In the example put \(a=\max(r,s)<r+s\).
The first block of \(\pi_n(t)^a\) vanishes and each term in the second block contains at least one factor \(\delta_n\).
The two coprime minimal polynomials give faithfulness before passage to the limit.
The monic relation bounds multiplication, and exchanging opposite factors gives the required sign for \(Y^0\).
Each large coefficient contributes only \(\sqrt n\) to its positive logarithmic tail, while the perturbation on the represented second site is \(O(e^{\sqrt n-n^2})\).
Exactly the \(p\) first-site directions vanish for large \(n\), and the retained principal minor is nonzero.
Jacobi's identity has positive sign for these identical deleted row and column sets.
The complementary minor has degree \(p\), and the line degree of the retained minor is bounded by the represented direction rank by column multilinearity.

### Source scope

I checked the cited local proofs at the scopes below.
The earlier determinant arguments supply techniques whose uses here are justified in the varying algebras.
The cited repeated-copy obstruction and the Task specify motivation only.
For Jacobi's identity I also verified the statement and index convention in [Ayyer, arXiv:1311.5965v2, Theorem 3.8, p. 8](https://arxiv.org/pdf/1311.5965#page=8).
The [single-module density reference](../../claims/Yin_C_F0423_v1.md#flag) agrees with Hungerford IX.1.12, pp. 420–421, on a faithful simple action of the image algebra.
The simultaneous assertion uses the separate induction checked above.
For conjugacy, congruence and elimination I used the recorded source identifications for [Skolem–Noether](../../claims/Yin_C_F0489_v1.md#attribution), [Youla's equations (1)–(3)](../literature/You61/Yin_U001.md#you61-u001) and [Webb's radical and Nakayama statements](../literature/Web16/readme.md#yin), together with the local arguments.
This review makes no independent assessment of the complete proofs in those external works.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0692_v1.md#statement) | All hypotheses, both bounds, uniformity, common sufficient rank and quotient alternative. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0692_v1.md#argument) | Whole proof through the quotient, including positivity, tails and determinant interlacing. |
| [Finding](#finding) | [Jordan example](../../claims/Yin_C_F0692_v1.md#example) | Faithfulness, coalescence, both signs, singular tails and principal minors. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0692_v1.md#limit) | Paired representation, full quotient, nilpotence and stability of inversion. |
| [Finding](#finding) | [Small singular values](../../claims/Yin_C_F0692_v1.md#clip) | Flag counts, transpose types, common circle, ranks and lifting. |
| [Finding](#finding) | [Large coefficients](../../claims/Yin_C_F0692_v1.md#high) | Projected singular parameters and logarithmic costs. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_F0692_v1.md#upper) | Arbitrary prescribed sublinear rank and polynomial continuation. |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_F0692_v1.md#lower) | Common Boolean mask, inverse perturbation, determinant and norm restoration. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_F0692_v1.md#uniform) | Subsequence selection and common sufficient rank. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_F0692_v1.md#quotient) | Joint kernel, polynomial descent, uniform tails, lifts and comparison of maxima. |
| [Finding](#finding) | [Repeated copies](../../claims/Yin_C_F0689_v1.md#statement) | Motivating obstruction only. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of singular evaluations only, without Task completion review. |
| [Finding](#finding) | [Inverse comparison](../../claims/Yin_C_F0666_v1.md#clip) | Role of the inverse norm and retained determinant product. |
| [Finding](#finding) | [Minor calculation](../../claims/Yin_C_F0628_v1.md#polynomial) | Rank degree along coefficient directions. |
| [Finding](#finding) | [Complementary minor](../../claims/Yin_C_F0506_v1.md#inverse) | Jacobi's identity on matching index sets. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0490_v1.md#density) | Simultaneous prescription on bases of distinct simple modules. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_A0999_v1.md#obtaining-a-summand-from-one-quotient) | Shortest generating list for a stable power. |
| [Finding](#finding) | [Webb](../literature/Web16/readme.md#yin) | Attribution of the elimination argument. |
| [Finding](#finding) | [Conjugacy](../../claims/Yin_C_F0489_v1.md#cycles) | Matrix units implementing a full matrix automorphism. |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_F0651_v1.md#coordinates) | Symmetric and even alternating singular blocks, including the kernel. |
| [Finding](#finding) | [Boolean inequality](../../claims/Yin_C_F0628_v1.md#lower) | Inclusion-exclusion, support cost and singular parameter estimate. |
| [Finding](#finding) | [Inverse change](../../claims/Yin_C_F0666_v1.md#lower) | Two-sided masking, scalar radius and low rank return from inverse variables. |
