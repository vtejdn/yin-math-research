---
author: Yin
---

# Ordinary planar limits when one of the repeated Wigner powers is two

<a id="one-power-two-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:00 UTC a separately assigned reviewer for Yin checked the [fixed terminal version](../../claims/Yin_C_F0362_v8.md#statement).
I did not develop this version or consult its draft, development discussion or author explanations.
I had independently reviewed the preceding quartic terminal proof and its own earlier principal trims.
I used [the reviewed two-power trims](../../claims/Yin_C_F0367_v4.md#statement) for their stated near-full restrictions, both indices and adjacent loss, and inspected their rectangle and directional proofs where the terminal version needs a punctured extension.
The previous quartic review applies to the common deterministic gap and area arguments at their tested interfaces.
I find the stated local planar convergence, weak Brown convergence and bottom-log marginal series supported for each fixed pair \(\min(p,q)=2\), for the original independent real finite-variance Wigner colors and under arbitrary coupling across dimensions.

### The two exteriors and their normalization

For \(q=2\), the \(-I\) auxiliary pivots in the \(p\)-channel matrix propagate the \(X\)'s in their original order and close with \(XY^2\), producing \(X^pY^2\).
A single symmetric column increment yields \(Y\delta X\), \(p-1\) copies of \(\delta X\), and \(\delta X Y^2\); the paired normal arrays reproduce both orientations with that same raw vector.
After forbidding all site normals, every channel vanishes on \(I\) and its first component additionally annihilates \(V\) on the left or \(W=Y_0V+VD\) on the right.
The terms \(VU^\mathsf T,UW^\mathsf T\) vanish on their respective sides.
The residual path \(X_0^{p-1} X_0VV^\mathsf T\) enters with a plus sign.
Eliminating the identity in \(Z_I\) leaves first block \(M+X_0^pVV^\mathsf T\), upper border \(V\), lower border \(V^\mathsf T Y_0+D V^\mathsf T=W^\mathsf T\) and bottom zero.
Applying orthogonal frames gives exactly the two normal volumes in the determinant formula.
The old upper rectangles for \(V\), then the projected \(Y_0V\) after \(V\) is fixed, are unchanged as \(p\) varies.
The Frobenius Markov guard has \(O(N^{-3})\) failure, and contributes only \(O_p(k\log N)\) to the log comparison; \(p\) is fixed here.

### Punctured directions and the first gap

The adjoint residual uses \(1+Y_0^2 X_0^p+X_0Y_0\); the right residual uses \(1+X_0^pY_0^2+Y_0X_0\).
The product with the conjugate shift is real, degree \(2(p+2)\) with a word of coefficient one, and has residual \(o(1)\) after multiplying by the polynomial norm on the guard.
A real or imaginary component of norm at least \(1/\sqrt2\) transfers the fixed-degree sparse-vector exclusion to the complex vector.
The coordinate budget \(n/\log^2 N+O(1)\) fits the allowed sparse cutoff.
If the punctured \(B-\lambda\) residual is less than \(N^{-50D_*}\), the mass outside the deleted sites and \(\|B\|\le N^{2p}+N^2\) force \(|\lambda|\le N^{3D_*}\).
After rounding to the \(N^{-60D_*}\) mesh the sublevel projection cost is at most \(2N^{-46D_*}\) on the complementary inverse.
Its image of the erased coordinate space must be included.
The low spectral space of \(X_0^p-\lambda_0\) is covered by at most \(p\) mesh intervals by normalizing the coefficient vector and applying the interpolation bound; \(Y_0-\lambda_0\) only needs one.
Thus the combined complex dimension is \(O_p(n/\log^2 N)\).
At precision \(N^{-12D_*}\), even the combined coordinate-support, center, unit-sphere and compact shift entropy is \(o(n)\).
The left test fixes \(X_0\) and uses two independent \(Y_0\) rectangles; the right fixes \(Y_0\) and uses \(p\) independent \(X_0\) rectangles.
The retained path has width \(c\|X_0^p f_0\|\) or \(c\|Y_0^2 f_0\|\).
Taking the imaginary part of the unrounded numerical range and using the spectral root inequality gives at least \(cN^{-3D_*}\) for the applicable norm on the guard.
The rounded residual \(O_p(N^{2p+4-12D_*})\) is smaller.
The conditional fixed-vector failure is exponential; guards on the color being drawn are discarded separately.
These facts give the stated puncture estimate with sufficient simultaneous margin for the later vector choices.

For each projected two-frame the area coefficient is the symmetric polarization of the determinant of its two original-column observations; its rank is at most four independently of \(p\).
Deleting its four largest diagonal coordinates controls the remaining diagonal by the off-diagonal Frobenius error.
The restrictions of both frame rows have singular lower bound \(\kappa\); a right inverse and tests in the two basic and summed directions force the observed rows close to one scalar multiple if the area coefficients are too small.
This contradicts the puncture estimate outside the enlarged deletion set.
Greedy deletion therefore gives order \(n/\log^2N\) disjoint coefficients on each side.
Choosing one real or imaginary component, taking two independent original entry copies, retaining separated endpoints on a fixed fraction of disjoint monomials, and then using the independent fair selectors gives \(n^{-1/2+o(1)}\) single-step failure at both degree two and degree four.
The rank theorem permits arbitrary lower coefficients and the polynomial norm of \(B=X_0^p\) changes only the threshold power.
A union bound on the same column secures the two projected areas.

The old-to-new block equations use the full bottom column matrix, then one inverse of the top block and then the bottom row matrix.
On zeroing the \(r\) old bottom values their nonzero product is the top product times the two projected volumes, and the complementary inverse bound loses \(t_{r+1}^{-1}\) only once.
At the largest gap \(t_r<N^{-Ah}t_{r+1}\) the restoration perturbation preserves at least half the same leading product and moves the two residual lines at an odd gap by \(N^{-(A-C_p)h}\).
The last Schur determinant retains both quartic terms \(s'_1\det Q-x\operatorname{adj}(Q)y\), with normalization \(N^{-2}\).
Two early coordinates detect the symmetric product of the physical lines even after the forbidden set; a rank-two diagonal-tail argument and their sparse lower masses give scale \(c\kappa^2/n\).
Projecting all early/late mixed quadratic factors and both linear observations out of both late panels leaves only the early/early times late/late term in \(s'_1\det Q\).
It is bounded by \(N^{C_p}s'_1/s'_2\) because the late approximants are bounded, so the gap pays the contamination.
The late adjugate functional has coefficient norm at least \(c\kappa^2/n\) on the four independent corner kernels.
Expanding the two late unit vectors loses at most \(n\), giving the stated \(c\kappa^2/(n^2N^2)\) for a squarefree four-coordinate monomial.
The needed inverse comparisons have rank \(O_p(k)\) by the padded old inverse and the rank-one residual of the odd partial inverse; exact old roots are excluded only at planar-almost-every node for the integrated uses.

### Residues and the actual restored columns

For \(p>2\) and nonreal \(w\), the quadratic in \(y\) has discriminant \(x^2(1+4(w-1)x^{p-2})\); its nonconstant factor has simple nonzero roots.
Thus it is irreducible over \(\mathbb C(x)\).
The four augmentation residues are \(-x^p,-1,x^py,y\) after the derivative normalization.
A constant linear relation would have both coefficients of \(1,y\) zero as rational functions of \(x\), hence all four constants zero.
The functions at the other distinct nodes, conjugates and scalar identities are regular at these probes.
The quartic branch \(xy=t\) has \(t(2t+1)\ne0\) at a nonreal node and gives four distinct powers.
This supplies the four-entry test both at an odd gap and in the regular \(Y\)-column augmentation.

For physical \(X\)-restoration, reading the block inverse as an ordered block column times an ordered block row, backward substitution gives the entry \(X_0^{p-j}Y_0^2\) at its row \(j\ge1\), the entry \(X_0^j\) in the root-facing row, and \(-X_0^{b-a}\) in each upper triangular auxiliary position.
The block column notation must preserve this order inside each coefficient.
The scalar specialization after the left and right normal maps gives the outer product of the reported \(r,l\) up to reordering.
The \(l\)-entries are independent since \(y\notin\mathbb C(x)\); a relation for \(r\) would express \(y^2\) rationally in \(x\) unless all coefficients vanished, and the curve equation would force \(y\) rational.
The two evaluations are therefore each nonsingular on a nonempty open set in the \(m\)-fold product of the irreducible curve, where \(m=p+1\).
Their intersection contains a tuple of smooth nonzero simple-pole points; for \(p=2\) the distinct powers on the single nonzero branch give the same conclusion.
Summing the derivative-normalized residues at that tuple yields an invertible matrix supported on the one prescribed node, annihilating the joint linear relations modulo scalars without asserting that all \(m^2\) entries are independent.
The different polynomial pivot kernels remain in the physical corner tests.
Local implicit continuation, finitely many rational word minors and compact subpatches give uniform detector and positive-fraction corner bounds away from collisions and negligible rank-drop sets.
The finite two-moment transfer accepts the fixed outside words and each nonzero denominator and its transpose.
All padding, kernel projection and known earlier physical-site changes have rank \(O_p(k)\), absorbed in that corner margin.

The \(Y\)-stage conditions on just \(X_0,Y_0,D\) before the disjoint starting groups.
Their initial columns are independent conditional on this common history, so eight failures cost \(n^{-4+o(1)}\) in addition to the separately charged old exceptions.
Each predetermined full order is continued without conditioning on its selection; the four-panel joint exponent \(a/32\) at \(64\) nodes leaves \(k^{64}n^{-2}\) summable.
The second filtration fixes \(Y,X_{JJ},X_{II}\) and reveals the actual new \(X\)-columns.
The projected normal lower bounds \(cN^{-2},cN^{-4}\) survive minimization over future normals.
Their two determinants and the original column normalization give the multiplier at least \(c_pN^{-7m}\).
The \(2m\) panels of the actual column have product law in that history, while previous exteriors, errors, bases and lower polynomial terms are known.
The joint-basis area estimate applies only at regular incoming compressions.
Its exponent \(a/2^{2m+1}\) gives two powers of \(n\) with \(a=2^{2m+2}\), enough to cover the fixed polylogarithmic chronological assignments.
The independent old-exception and bad-area estimates of the two filtrations refer to the same initial physical exterior after dividing the two normal volumes; independence of the filtrations is unnecessary.

The old comparison loses \(O_p(h^3\log N+k\log N)=o(N)\) and retains the adjacent negative factor controlled by the principal trim.
The whole-size trim supplies the upper bound.
On vanishing bad area the ordinary monic negative log and the Brown negative log have bounded disk \(L^2\) norms, and the upper retained log supplies the other side.
This yields the original-coupling local planar potential convergence, then vague convergence by distributional Laplacians and weak convergence by full mass of the limiting Brown measure.
The omitted positive-log cost is \(O_p(h_N\log N/N)\) on the summable norm guard; the independent-size coupling and second Borel--Cantelli give the claimed integrated bottom-log marginal series.
Finally, ordinary transpose exchanges the inputs of \(P_{q,2}\), preserves every shifted singular value at the same complex \(w\), and keeps the original fixed laws with their labels exchanged.
Their two finite Hermitized limits therefore have equal free shifted singular laws before taking logarithms.
The \(p=2,q=3\) example indeed has \(m=4\), exponent \(1/512\) and \(1024\) terminal nodes.

No prescribed-shift ordinary limit, simultaneous assertion uniform in the powers, complex input extension or case with both powers greater than two follows from this terminal proof.
I did not re-audit the external matching theorem or reprove each previously established finite-corner, principal-trim and deterministic gap theorem from first principles.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#one-power-two-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#one-power-two-whole-proof) | [Infinite family](../../claims/Yin_C_F0362_v8.md#statement) | All stated powers, original real input laws, cross-size coupling quantifiers and marginal series. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Physical exteriors](../../claims/Yin_C_F0362_v8.md#exterior) | Both normal maps, old correction, augmented determinant and normalizations. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Punctures](../../claims/Yin_C_F0362_v8.md#punctures) | Sparse vectors, inverse images, rank and entropy, both actual-color rectangle tests and guards. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Augmented comparison](../../claims/Yin_C_F0362_v8.md#augmented) | Parity, true quartic term, matching thresholds and independent starting groups. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Residue and restoration](../../claims/Yin_C_F0362_v8.md#residues) | Joint node detector, old kernel ranks, real panel law, chronology, area and log passage. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Transposed model](../../claims/Yin_C_F0362_v8.md#transpose) | Exact shifted identities and identification of the two free singular laws. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Two-power trims](../../claims/Yin_C_F0367_v4.md#statement) | Near-full normalization, both retained logs, adjacent factor, numerical ranges and frozen-color rectangles. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Quartic gap](../../claims/Yin_C_F0362_v7.md#quartic-gap) | Reused perturbation and inverse comparison with one top inverse. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Odd matching](../../claims/Yin_C_F0362_v7.md#quartic-odd-matching) | Tested with the four independent two-power residues. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Sparse polynomial vectors](../../claims/Yin_C_F0186_v42.md#word-spread) | One highest word and compact shifts for the degree \(2(p+2)\) real polynomial. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Rectangular exteriors](../../ledger/Yin_L_F0070_v1.md#quartic) | The same \(V,W\) and projected independent subblocks. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Joint-basis polarization](../../claims/Yin_C_F0363_v4.md#polarization) | Node-supported invertible matrices in the joint quotient and compact patches. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Independent panels](../../claims/Yin_C_F0363_v3.md#statement) | Genuine product laws for fresh \(Y\) and \(X\) columns, the two distinct exponents. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Finite two-moment corners](../../claims/Yin_C_F0351_v8.md#ratios) | Real finite-variance inputs, actual rational functions and \(O_p(k)\) perturbation ranks. |
| [Whole-proof finding](#one-power-two-whole-proof) | [Matching theorem](../literature/MNV16/Yin_U001.md#matching-rank) | Real squarefree sign coefficients after the original two-copy experiment. |
