---
author: Yin
---
# Independent review of sparse matrix powers and Brown radii

## Finding

At 2026-12-27T05:28 UTC an isolated reviewer for Yin checked the full statement and argument of [C2029 v1](../../claims/Yin_C_A2029_v1.md#decision-initial) dated 2026-12-27T05:25 UTC.
I had no role in developing the proof and received the fixed input and scope without the proposer's discussion, defenses or prior verdicts on C2029.
I formed my mathematical assessment from the claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the pertinent mathematical inputs before comparing the selected dependency decisions and their review coverage.

The argument proves (1), the assertions under (5) with the stated additional field hypotheses where required, and the implications of (15)–(17).
The exclusion for exact fractions retains injectivity of the numerator, automatic when the denominator and \(X\) are injective.
The results leave the unrestricted lower bounds in the Task open.

### All powers

The support subgroup suffices by the decomposition into right cosets.
In the right-invariant word metric every step has bounded displacement, so bounded diameters leave finitely many recentering choices.
In the descending unions of subspaces a first proper drop from a subspace leaves finitely many pieces of lower dimension.
Induction on each piece gives stabilization, and the finite union property over the infinite field \(\mathbb Q\) puts each maximal component in one inverse image of a component.
Choosing one such transition per component still follows translates of the same orbit because left convolution commutes with right translations.
The eventual return map is injective on its finite-dimensional component, so its powers and their fixed shifts have reversible recurrences.
If the returns start at \(n_0\), applying \(X^{pt-n_0}\) with \(t=\lceil n_0/p\rceil\) and replacing the return index by \(m-t\) gives the required times \(pm\).
A fixed right translate conjugates the moving label.

With unbounded diameters the separated classes stay disjoint for each fixed number of further steps, and injectivity keeps every class nonempty.
Thus each eventual support on the diagonal subsequence has at most \(K-1\) labels at each time.
Only a basis of the rows of the resulting homogeneous equations is needed in the fixed initial coordinates.
One sufficiently late tuple satisfies this finite basis, making the bound simultaneous for its entire forward orbit.
This justifies induction without assuming separation for arbitrarily long times at a fixed index.

Resampling once for the finite list including conjugates identifies every pair with equal powers at some common positive exponent.
Two residual coincidences with the same offsets would force equality at the difference of the exponents.
For each fixed large \(n\) the offsets in the first separation are finite, and the recurrence in \(m\) removes the threshold depending on \(n\).
For each fixed integer \(m\) the separation in \(n\) and its recurrence then give (4) for all integers.
The order of multiplication is correct since \(h^v x=xg_j^v\) when \(h=xg_jx^{-1}\).
Consequently \(D\) satisfies the addition law, and cancellation against an injective large power gives both \(D(0,0)=I\) and \(D(1,1)=X^p\).
This gives a rational inverse of \(X\) by multiplying \(D(-1,-1)\) by \(X^{p-1}\), and finitely many residues modulo \(p\) suffice for the negative support bound.

The fixed coefficients \(R_i(0)\) bound both directions of the powers of \(U\), while the fixed support of \(D(m,0)\) gives a polynomial relation for \(B\).
For a bounded unit \(T\), multiplicativity gives \(\pm n\mathcal P_G(T)\le k\log\|T^{\pm n}\|\), so polynomial growth in both directions suffices.
This applies to \(U\) and to the unipotent parts, replacing \(k\) by the trace of the corner unit in each corner.
For \(d_0\) spectral idempotents, Cauchy–Schwarz gives \(A\ge I/d_0\), and pairwise annihilation gives \(Ae_\lambda=e_\lambda^*A=e_\lambda^*e_\lambda\).
The resulting similarity preserves traces and logarithms.
Only the original algebraic idempotents need the support theorem.
All nonidentity elements have infinite order in the torsion-free case, so summing the surviving diagonal coefficients gives the trace of the augmented idempotent, equal to its rank.
The weighted sum of scalar logarithms is therefore \(\log|\det\varepsilon(B)|\).
Since \(\varepsilon(U)=I\) and \(\varepsilon(X)\) is invertible with integral entries, (1) follows.

### The radial cuts

On the minimal rational space \(V\), every infinite subsequence spans by rationality of the vectors.
For fixed \(Y\) commuting with \(X\), a proper commutator kernel among the finitely many label patterns can therefore occur only finitely often.
After taking \(Y=X\) and discarding finitely many indices, each \(Z_j(v)\) commutes with \(X^{n_j}\), so the equations for a rational basis at the same index also contain \(c_j\).
Applying the fixed-\(Y\) test to previous basis matrices at every selection gives the pairwise commuting family.
Further extraction for both lists of translates preserves these properties.

For a fixed vector the cross terms between bases of different translated spans tend to zero by finite support approximation.
This gives (9) uniformly in coefficients, with no uniformity in the test vector needed.
From \(B\le G_m^{-1}\) one obtains \(\|G_m^{1/2}B^{1/2}\|\le1\).
Thus the dense range in the open disk projection provides finitely many tests cutting out \(W(r)\), since each necessary extra test drops the kernel dimension in \(V\).
The lower bound on the orthogonal complement of this kernel yields the distance estimate in (11).

The common kernel is invariant and contains \(P_r\).
Subtracting a nearest coefficient in \(W(r)\) bounds its restricted powers by \(C C_r r^{n_j}\).
On a nonzero corner C1505 (6) after scaling therefore forces zero integral of the positive radial logarithm.
Corner additivity excludes boundary mass at this continuity radius, giving equality with \(P_r\) by maximality.
For a family member preserving both complementary invariant ranges, killing \(P_r\) is equivalent to mapping into \(Q_r\) by their dense sum and zero intersection.
The adjoint corner for the open disk is \(I-Q_r\), and conjugating the coefficient subspace and taking orthogonal complements gives \(L(W(r))=Q_r\).
This uses no orthogonality of \(P_r,Q_r\).

At the initial space \(V\) an injective square power has dense range by finiteness.
Each added positive mass therefore gives a strict decrease, including a possible first atom at zero, and distinct labels force the final space to be zero.
Hence the number of radii is at most \(\dim V\le k^2b\).
The last estimate in (12) and integrality exclude \(R<1\), while the positive logarithm bound after scaling gives \(R\le\|X\|\).
Bounded coefficient sums allow a constant nonzero vector on a subsequence, hence dimension one, and uniformly bounded powers there force \(R\le1\).
The Brown potential with mass \(k\) now gives zero logarithm.

### Descent and the norm inequality

For a fixed concatenation \(B_J\), continuity of \(A_I\) gives \(\overline{A_I(\overline{\operatorname{ran} B_J})}=\overline{\operatorname{ran}(A_I B_J)}\).
The rank difference thus gives the intersection trace.
For nested projections \(p\le q\), the dimension formula bounds the increase of the meet with a fixed projection by \(\mathrm t(q-p)\).
This justifies both ordered limits in (13).
Adjoining any one kernel equation and testing for unchanged trace gives (14) by applying (6) in both directions.
These rank comparisons require no action on analytic projections.

The sum map from the two complementary projection modules has full image and zero kernel by relative inversion.
Every affiliated matrix commuting with the family preserves each kernel and image module.
For a join of images the kernel of the component outside the target module contains every individual image and hence their join.
Consequently the idempotents for the decompositions commute with the family and then with each other.
For any finite set of them the products of complementary choices split the module directly, with dimensions adding by the support ranks of the summation map.

An infinite orbit would require \(a\ge2\), since a line has just two subspaces.
The minimal \(V'\) permits successive avoidance of finitely many proper spans, each containing only finitely many orbit members.
Any \(a\) selected members then span \(V'\).
Their kernels are distinct by (14) and have equal trace by (13), so their intersection has strictly smaller trace.
Outside that intersection each product summand contributes to at most \(a-1\) kernels, contradicting the resulting uniform bound on \(N(\mathrm t(K(W))-\mathrm t(K(V')))\).
This proves finiteness of the orbit.
The reduced bases are unique, and translation of a transcendence basis element gives infinitely many images.
Their entries are therefore algebraic over \(F\).

For algebraic \(F\) only finitely many such entries are needed.
Clearing denominators of a separating functional for \(W_1\) gives a nonzero algebraic integer on a subsequence.
In a number field of degree \(e\), its norm and (12) give \(1\le \rho_1 R^{e-1}\) after taking roots and letting the error tend to zero.
Thus the finite radial law has finite logarithm.
For finite \(d\), nested kernels and reverse nested images give commuting flag differences for every \(\sigma\in H\).
On each nonzero simultaneous summand the indicated sum of conjugate coefficient spaces is proper because it kills that summand whereas \(Z_j(c_j)\) is injective.
For a separating integral functional \(f\), the embeddings \(\sigma^{-1}\) give exactly the small factors at \(l(\sigma)\), since \(c_j\) is rational.
The remaining \((d-1)|H|\) embeddings use \(R\).
The subsequence can depend on the summand.
Weighting the resulting logarithmic inequalities by dimension uses (13) for each flag and gives
\[
  0\le |H|\mathcal P_G(X)+k(d-1)|H|\log R .
\]
This recovers (7) with the summed trace.

### One-sided fractions

Right cosets preserve the base trace and affiliated operations.
The Gram contraction estimate still holds in the affiliated algebra by conjugating the order inequality and taking the product with its adjoint.
For \(0<\epsilon<-\log r\), the factor \(e^{\epsilon n_j}X^{n_j}Y\) is uniformly bounded.
Multiplying the two errors in (15) by the respective bounded factors gives convergence of \(B_jY\) to zero in measure, since truncating a small factor leaves an error of small rank on either side.
Uniform boundedness and fixed total trace upgrade this to convergence in trace square norm.

In the varying overgroups a quotient outside a fixed finite subset of \(G\) already kills the cross terms of finite approximants.
The same Gram estimate applies to translated rows of \(Y\), whose squared norms sum after multiplication to \(\mathrm t((B_jY)^*B_jY)\).
Bounded integer coefficient sums permit fixed lists and coefficients after extraction.
Each class sum must then vanish exactly, excluding any infinite subsequence of failures of (16) for this fixed \(r\).

Injectivity of \(B_j\) excludes all mass below one by increasing the radii to one.
The full logarithm is then finite and nonnegative by the Brown formula, so the reciprocal theorem applies.
The identity \(A_jY'=(B_j+E_j)X^{-n_j}Y'\) gives the same vanishing for the inverse disk when \(A_j\) also has bounded integral coefficient sum and is injective.
Adjoints preserve the singular laws of square matrices and conjugate the Brown measures, giving the stated right-sided version.
In the exact case an affiliated unit \(A_j\) makes injectivity of \(B_j\) equivalent to that of \(X\).
The exclusion following (16) uses this hypothesis as indicated there.
Invertibility of the denominator alone would allow \(X=B_j=0\) and \(A_j=I\), with full logarithm \(-\infty\).

In (17) bounded supports suffice to split the exact equation into classes even for unbounded coefficients.
After clearing a fixed common denominator in each rational basis, integral coordinates equal quantities tending to zero, forcing eventual vanishing.
For the fixed right lift in C642 the kernel has trace at least \(t-b>0\).
The factor \(1-s^{p^l}\) is injective because an invariant vector would be constant along infinite orbits.
Thus \(D_a=A_a(1-s^{p^l})\) is injective, has at most twice the support size and coefficient sum of \(A_a\), and cannot annihilate that projection.

### Sources and limits

I found the recorded sources adequate for these uses.
I used the source units at their recorded statement and applicability depth without a new audit of the original papers.
[R308](Yin_R_A0308_v1.md#support-theorem) independently covers the support theorem in the September 2026 edition, with the separate corollary check classified as self-review.
The trace deduction above uses only the theorem.

I checked the selected claim decisions and relevant prior coverage in [R984](Yin_R_A0984_v1.md#finding), [R438](Yin_R_A0438_v1.md#finding), [R1464](Yin_R_A1464_v1.md#finding), [R340](Yin_R_A0340_v1.md#whole-finding), [R20 v10](Yin_R_A0020_v10.md#whole-finding) and [R593](Yin_R_A0593_v1.md#finding).
R1464 treats C1504 as a premise, which the selected C1505 decision resolves through [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) and [R1463](Yin_R_A1463_v1.md#finding).
C1025 supplies (6) over its stated field, while C496 leaves rational descent undetermined.
C1713 serves only to compare counting conditions.
Indeed \(VHV^{-1}=H+\operatorname{diag}(1,-1)g-E_{12}g^2\) and \(VH^nV^{-1}\) has at most three labels despite invertibility of the first two coefficient matrices of \(X\).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2029_v1.md#statement) | All hypotheses and conclusions, including the precise subsequence and affiliated cases stated in the argument. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2029_v1.md#argument) | Whole argument through (1)–(17), the two examples and the limits on the fraction exclusion. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) from Theorem 1.1 for complex group-ring idempotents and summed trace. |
| [Finding](#finding) | [R308](Yin_R_A0308_v1.md#support-theorem) | Independent coverage of the support theorem in the fixed 24 September 2026 edition. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded units, similarities and power estimates after normalization. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Equation (1) gives a field satisfying (6) using the free extension. |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#decision-reviewed-coordinate-fields) | Scope of the direct power rank hypothesis and the remaining field question. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Invariance, maximality, complementary corners, Gram support and positive logarithm inequality (6). |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential, corner weights, adjoint by conjugating potentials, and Proposition 2.16 after full logarithm finiteness. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Relative inversion and projection modules for affiliated kernels and images. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#decision-boundary-field) | Extension of automorphisms by transcendence bases and algebraic closure, independent of soficity. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#decision-reviewed-all-precisions) | Translate separation, fixed lift in (i), positive kernel dimension and infinite order of the central element. |
| [Finding](#finding) | [C1713](../../claims/Yin_C_A1713_v1.md#statement) | Comparison only with the word count before collecting labels in the pencil. |
