---
author: Yin
---

# Sparse powers, stable images, Brown measures and polynomial tests

## Finding

At 2026-12-27T06:38 UTC I independently reviewed the whole [C2038 v1 proposal](../../claims/Yin_C_A2038_v1.md#decision-initial) of 2026-12-27T06:34 UTC for Yin.
I was separately assigned and had no part in developing the argument.
I first examined the fixed mathematics and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without development discussions, drafts, defenses or prior findings on C2038.
After forming my initial judgment I checked the cited inputs, the exact selected decisions and the relevant scope of their reviews.
I compared the statement of C2035 only for the earlier result on support.

The proof establishes (1)–(23) with the hypotheses and qualifications stated in the respective sections.
I found no unresolved mathematical premise.
One description in the initial decision needs clarification on adoption.
The FK52 row mentions boundedly invertible matrices, whereas the proof at scalar shifts and in (13) also uses ordinary multiplicativity for bounded factors whose determinant may vanish.
The cited unit explicitly supplies this extension by the positive sandwich argument, so the existing proof and source suffice.

### Laurent powers and the inhomogeneous recurrence

On replacing the cyclic vector by a late iterate, the new cyclic space is the stabilized image of the original cyclic space.
The sparse sequence shifts by the same fixed amount.
Unless that image is zero, every primary class contributes a nonzero vector at every time by cyclicity and invertibility.
In C2033 the logarithmic derivatives of distinct class ratios are nonzero because the constants in the splitting field are exactly the complex numbers.
The leading map after eliminating the first class is injective on each remaining finite-dimensional complex space, so a maximal minor excludes only finitely many indices.
Coordinatewise separation therefore applies also to the vectors in this proof.

Conjugating the scaled derivation by \(\beta_i^n\) adds \(\partial\beta_i/\beta_i\).
Even the compositions differentiating this last coefficient use only finitely many fixed output vectors since the degrees are bounded.
Independent unit normalizations thus give a nonzero limiting polynomial annihilating the logarithmic derivative, which is consequently constant.
For a minimal polynomial of degree \(a\) with constant term \(c\), the differentiated relation gives \(\partial c/c=a\,\partial\beta_i/\beta_i\).
The Laurent weight calculation makes \(c\) a scalar monomial and \(\beta_i^a/c\) constant.
Equal directions after taking a common power would merge the two classes already.

For the second separation only one sparse residue is needed.
A product of annihilators of a basis kills the entire span of the selected normalized vectors.
After restoring the monomials the roots shift by distinct linear slopes, so polynomial projection in the derivation isolates every component at a common late sparse index.
The derivation preserves Laurent coordinates.
Forward propagation uses the original Laurent matrix, and the retraction onto the span of the normalized tail values preserves those values on each residue.
This justifies (2) for the finite system even if the primary idempotents themselves have non-Laurent entries.
Rank zero for the free abelian group leaves just the constant class.

In (4) the action of \(K/H\) on \(H\backslash G\) is free.
From one coincidence, the displacement pairs satisfy equality of the corresponding powers in \(K/H\).
These pairs form a subgroup of \(\mathbb Z^2\) by multiplying powers in each cyclic group, with both projections injective for the infinite lists.
Only a positive generator in both coordinates gives infinitely many visits on the positive tails.
This gives (6) after finitely many refinements.
The incremental ratio \(u_l^{a_l'}u_i^{-a}\) lies in \(H\), so centrality turns each coordinate change into a geometric factor over the fraction field.

The homogeneous state transition is invertible because both end coefficients are nonzero.
A nonzero outgoing state persisting at infinitely many parameters has bounded gaps there by the fixed recurrence for its exponential polynomial.
Between two slope groups the interval of parameters reaching \(n_j\) has length \(n_j(1/\alpha-1/\alpha')+O(1)\).
The last group admits an interval of length \(n_j/(6\alpha)+O(1)\).
In either case distinct parameters would yield unboundedly many occupied cosets at \(n_j\), whereas their number is bounded by the supports of \(v_{n_j}X^l\) for \(0\le l<d\).
This proves vanishing after each group in succession, including visits with canceling contributions.
Finite lists and initial states cost only finitely many exceptional cosets.
At order zero multiplication by \(a_0\) is injective on each Laurent coordinate.

In (7) two coincidences for a fixed pair of offsets would identify a positive common power of the movements.
The same test using the offsets after multiplication by \(X^p\) excludes transitions between distinct movements.
Restriction to whole right cosets and left translation back by \(w^{-1}\) are Laurent linear.
This gives a finite system for each movement, still sparse on the selected subsequence.
The finer-period label is a product of a power of \(w\) and a commuting element of \(H\).
Right multiplication by the finitely many intervening powers of \(X\) covers the remaining times without a hypothesis on the gaps.

### Induction and the stable image

C2034's finite thinning fixes every relevant collision, so division by the corresponding equality at the base index identifies the conjugated tuples term by term.
This proves the lifted intertwining even at an old row with zero total contribution.
The stronger test against all of \(I(p,J')\) is valid because the pair extraction treated every position, including self-pairs.
If \(g_{l,j}^{-1}a_i g_{l,j}\) were constant on an infinite subset, all \(l\)-increments there would commute with every coordinate of \(a_i\), contradicting that extraction.
Thus the induction parameter decreases and the new moving subgroup lies in \(K'\).
Equal tuples have the same test and are counted once.

The retained increments are central in \(K'\).
Only \(D+1\) times in (8) are needed to obtain a finitely generated abelian coefficient group.
Each finite character projection leaves a dependence over the free part's fraction field, and clearing denominators preserves a nonzero row of multipliers.
Shifting by the earliest surviving exponent gives both endpoints in (4), also for a single term.
The forcing terms have the required expansions individually at those fixed times, and their left coefficients centralize all moving labels.
Summing the projections and taking the one-point action proves (1)–(2), including eventual zero.
The integral injective torsion-free case now meets C2029 (1) exactly.

In C2029 the two separations yielding (9) precede any cancellation by an injective power.
First fix a late second index and extend the identity in the first index backwards, then separate the conjugates and extend in the second.
The nonzero exponential bases justify both extensions.
The opposite indices invert in the \(E\)-corner, so large multiples of \(p\) have image and kernel exactly those of \(E\).
Both are invariant and the image is closed.
Comparing consecutive large multiples on the image gives \(X^p E=BU\).
The inverse extended by zero is \(X^{p-1}D(-1,-1)\), and its powers at exponents \(pm\) use the fixed number of translates in (9).
For rational data a solution of the indicated finite linear system over \(\mathbb Q\) preserves the two summands and inverts \(Y\) on its image.
Hence \(YZ=E\), regardless of the choice on the kernel.
These identities give the same stabilized splitting on the affiliated right module of C1537.

### Radii and omitted logarithms

The powers of \(B\) lie in a fixed finite-dimensional space, and the two-sided powers of \(U\) have bounded coefficient sum.
The sum of the adjoint squares of the complementary idempotents is bounded below by the reciprocal of their number times the identity.
After the resulting similarity, the forward and inverse binomial bounds squeeze the entire rooted singular spectrum on each nonzero primary block to \(|\alpha|\) for \(X^p\).
C1505 identifies the radial law, with the nilpotent part contributing at zero.
Ordinary multiplicativity at every shift preserves the Brown potential under this similarity.
For torsion-free \(G\), the trace of each original group-ring idempotent equals its augmented rank and \(\varepsilon(U)=\varepsilon(E)\).
Taking nonnegative \(p\)-th roots of radii gives (10) with multiplicities.

For (11) the restriction of \(E\) from \((\ker E)^\perp\) to its image has inverse given by orthogonal projection back.
This and the finitely many shifts cost only fixed factors, also for the lower singular edge.
When \(r>0\), the lowest nonzero characteristic coefficient has modulus \(c\le\rho R^{r-1}\), giving (12) in the integral case.

In (13), \(U_0^{-1}\) preserves the final support of \(D\) in both directions and restricts there to a shear of determinant one.
Passing to the product with the adjoint on that support and then using the polar isometry of \(D\) gives the compression to \(p=I-K_m\).
Its lower diagonal block is \(I_J\), and subtracting \(CJC^*\) from its upper diagonal block gives \(I_\pi+CK_m C^*\).
The compression is bounded below since \(U_0\) is invertible.
All added logarithms are finite even if the logarithm of \(|D|\) on its initial support is \(-\infty\).
Normalized corner formulas are multiplied by the corner trace, with zero corners omitted.
The correction is bounded by half the traced logarithm of \(I_\pi+CC^*\), attaining it when \(N^m=0\).
Equality of the first two kernels propagates to all powers and kills the nilpotent restriction.
The idempotent example has positive squared singular value two, and the square-zero example retains exactly the positive singular values of \(B_0\).

For (15)–(16) I use \(\nu\) as the radial Brown measure of mass \(k\) defined before (10).
The augmentation identity in (10) is restricted to torsion-free groups.
Disjoint translates make each \(R_i(m)\) integral for all large \(m\), so the powers of \(Y=B^{m_0}\) preserve the finite-rank integral lattice they generate with the identity.
The characteristic polynomial of multiplication by \(Y\) on this lattice annihilates \(Y\), whose minimal polynomial is rational by coefficient comparison.
The primary idempotents are Galois permuted and have nonnegative rational traces by similarity and BV98b.
Each orbit contributes a rational nonnegative multiple of the logarithm of a positive integer.
Clearing denominators proves (15), also with \(b=1\) when the stable image vanishes.
The stable corner contributes \(mL\) in (13) by Brown additivity.
For the odd cyclic examples the two roots nearest \(-1\) give the asserted least radius and the product of all moduli is two.

### The angular distribution

The enlarged finite separation list ensures that \(X\) commutes with every \(D(m,u)\) by separating \(XD(m,m)=D(m,m)X\) and extending backwards.
In (18) the equivalence by equal powers is conjugation invariant and transitive by taking common multiples.
Separating first in \(u\) gives \(L_gYU^vZ=g^vL_gYZ\).
Restricting \(v\) to multiples of the finitely many required exponents isolates precisely the class of \(g\) in (19).
If \(x\) sends the class of \(h\) to that of \(g\), then \(xy\) sends the class of \(l\) to that of \(g\) exactly when \(y\) sends it to that of \(h\).
This proves block multiplicativity even with cancellations.
Every diagonal block retains the identity coefficient and summing uses \(\sum L_g=E\).
The identity orbit gives an idempotent \(F_0\) commuting with the algebra by coefficientwise escape of every infinite-order translate, with \(F_0U=F_0\).

On another orbit only four finite matrices need simultaneous conjugation into \(C_G(h^l)\).
The label test implies \(t_g^{-1}xt_b\) commutes with \(h^l\), and it is preserved on multiplying \(x\) by \(g^l\) on the left.
Consequently \(\Psi(U)^l=h^l\Psi(E)\), giving the displayed \(pl\)-th power of \(W\).
The central quotient embeds the centralizer since a relation with zero second coordinate is trivial.
Its root \(z\) has infinite order since \(h^l\) does.
The power identity makes \(z^{-1}W\) algebraic, including the possible zero component.
The scalar primary terms of \(W^m\) have trace zero by Ope26g at the singleton class of \(z^{-m}\), valid even with torsion.
The remaining terms are nilpotent after multiplication by the central power and have trace zero by their kernel flags.
Restriction and the embedding preserve the identity coefficient, proving (20).

The algebraic blocks give the stated atoms.
On each other primary block (20) gives zero trace for every positive power and the radial bounds put the measure on one positive circle.
The bounded moment calculation in C927 applies directly here.
Expanding the Brown potential of \(I-vT\) for small \(v\) identifies the first moment with the trace for each bounded power \(T\) with compact Brown law, without requiring a function calculus for the block.
The power law and conjugation give both Fourier signs, so trigonometric density determines uniform measure.
All weights in (17) are traces of group-ring idempotents or finite sums thereof.
In the torsion-free case the augmentation has the same block dimensions and its \(p\)-th power on each circle block has sole eigenvalue \(\alpha\), giving the asserted partition.

### Polynomial tests and source limits

Separating \(u\) gives \(F_0X^{pm}=R_{1_G}(m)\), with zero understood for an absent direction.
Right multiplication by the matching power of the rational Drazin inverse gives \(F_0\).
The intervening powers then give eventual integrality on fixed supports for \(XF_0\).
The lattice argument and monic substitution give algebraic integer atoms with equal weights on Galois orbits.
Subtracting the identity contribution leaves the integral powers on \(E-F_0\).
Grouping repeated primary roots before the orbit product gives (23) for the circles alone.

For a nonzero Gaussian polynomial, each nonzero root contributes at least its logarithmic modulus to the circle average, including equality at the boundary by C1519.
Multiplying the leading coefficient by the negatives of all nonzero roots gives the first nonzero coefficient \(c_j\).
The resulting lower bound \(\log|c_j|+j\log r\) has nonnegative weighted sum by (23).
On an orbit over \(\mathbb Q(i)\) a nonvanishing polynomial has product a nonzero Gaussian integer by integral closure, with constant trace weight.
These comparisons apply to a fixed maximal nonzero minor on the circles and separately on each atom orbit.
The exterior power norm bounds the modulus of that minor, and rank zero contributes zero.

C1511 applies with the single bounded input and trace \(\mathrm t/k\), so multiplying its output by \(k\) gives exactly (21) and the eigenvalue law in (22).
C1512 with scalar coefficients gives generic rank on the atomless sum.
Equivalently the unimodular Smith changes preserve rank and every nonzero scalar polynomial is injective there, since a kernel of a linear factor would force a Brown atom.
If \(d=1\), every other restriction is scalar.
Only ranks are transported through similarity for (21).

The lowest nonvanishing characteristic coefficient is fixed in index almost everywhere on the circles and separately on each atom orbit.
The same estimates give finite \(L_Y\ge0\), including the empty product.
On a circle block the generic nullity of \(H(z)^m\) is the algebraic zero multiplicity for \(m\ge q\).
On an atomic block reduction modulo \(X-\theta\) and the \(d\)-th power of that ideal give the annihilator \(\det(tI-H(\theta))^d\).
Thus \(m\ge qd\) captures the full zero primary dimension.
The Brown power formula then leaves the complementary compression of \(Y^m\) with full logarithm \(mL_Y\).
The compression of its squared modulus to the initial support gains a positive term \(C^*C\), so adding a positive scalar and decreasing it to zero gives (22).
Stabilization at one gives the same conclusion for every positive power.
The unipotent example has off-diagonal entry \(nB_0\) in its \(n\)-th power and retains \(\mathcal P_G(B_0)\) at \(X-I\).
This and the square-zero test leave the unrestricted individual problem outside this finding.

I checked the cited source statements and their applicability through the bound units and recorded inspections, without a new audit of the original papers.
R308 supplies independent coverage of Ope26g Theorem 1.1 at the stated edition.
BV98b supplies the matrix reduction with its scalar rationality theorem accepted at statement depth.
The premises left to separate review in R1464 and R1470 have the selected [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) and [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) decisions.
The Gaussian and Smith inputs use the Hungerford passages checked in [R1509](Yin_R_A1509_v1.md#finding) and [R1526](Yin_R_A1526_v1.md#finding).
No comparison with C2035 enters the proof and no Task completion is assessed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2038 v1 statement](../../claims/Yin_C_A2038_v1.md#statement) | All quantifiers, (1)–(3) and the precise stable image, Brown law, logarithm and polynomial assertions specified in the argument. |
| [Finding](#finding) | [C2038 v1 argument](../../claims/Yin_C_A2038_v1.md#argument) | Whole proof through (23), including the inhomogeneous recurrence, angular distribution, examples and limitations. |
| [Finding](#finding) | [C2029](../../claims/Yin_C_A2029_v1.md#decision-reviewed-sparse-powers) | Two-index separation before injective cancellation, orthogonalization and the injective torsion-free conclusion. |
| [Finding](#finding) | [C2033](../../claims/Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | Euler separation, constant logarithmic derivative, monomial powers and Laurent projection on a sparse residue. |
| [Finding](#finding) | [C2034](../../claims/Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | Character projections, finite thinning, tuple intertwining and the induction decrease including self-pairs. |
| [Finding](#finding) | [C1537](../../claims/Yin_C_A1537_v1.md#decision-reviewed-drazin-equalizer) | Drazin inverse convention on the stabilized image and kernel. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Rooted singular laws converge weakly to the radial Brown law on the normalized summands. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Theorem 1.1 at an infinite-order central element of the extension and Corollary 1.2(i) for torsion-free augmented ranks. |
| [Finding](#finding) | [R308](Yin_R_A0308_v1.md#support-theorem) | Independent support proof for Theorem 1.1 in the 24 September 2026 edition, including arbitrary discrete groups. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and ordinary bounded multiplicativity including zero determinants at scalar shifts and on support corners. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular factors and determinant one for the restricted shears. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness, invariant-corner weights and pushforward by positive powers. |
| [Finding](#finding) | [BV98b U001](../literature/BV98b/Yin_U001.md#bv98b-u001) | Corollary 1.2 for summed traces of arbitrary complex group-ring matrix idempotents. |
| [Finding](#finding) | [C927](../../claims/Yin_C_A0927_v1.md#decision-reviewed-power-locality) | Bounded first moment calculation on powers with compact Brown law. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar circle mean with the logarithmic singularity on the circle included. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gaussian unique factorization for the integral orbit product. |
| [Finding](#finding) | [C1511](../../claims/Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | One bounded input in (1)–(2), eigenvalue measure and the rank-conditioned omitted logarithm. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Generic rank for one atomless variable with scalar coefficients on a normalized corner. |
| [Finding](#finding) | [C1566](../../claims/Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Alternative Smith reduction only, without invoking the logarithmic inequality. |
| [Finding](#finding) | [C2035](../../claims/Yin_C_A2035_v1.md#statement) | Comparison only with the earlier support dichotomy and expansion. |
