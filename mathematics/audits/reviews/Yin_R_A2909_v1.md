---
author: Yin
---

# Independent review of the common compression in C2919 v1

## Finding

At 2027-01-01T14:10 UTC an isolated agent for Yin checked the full statement and argument of [C2919 v1](../../claims/Yin_C_A2919_v1.md#statement), including the use of sources in its introduction.
The reviewer had no part in developing the proof and received the fixed mathematics, the A0006 v2 contract, the specified source passages and the applicable rules without prior assessments, reviews or development dialogue.
The argument establishes (1)–(3), both regularizations at the stated scopes and the consequences for the original loss.
I found no mathematical gap or unsupported use of a cited result.
The review treats the earlier example constructions as given inputs and checks their applicability.
It does not certify their full proof chains or settle [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### Measurements and traces

The coefficient sum dominates the operator norm, so \(A\le I/4\).
The two summands in \(2Tq_j+2L(I-q_j)\) act on orthogonal reducing summands for \(T\), giving \(X_j=Aq_j+I-q_j\).
Conjugation by \(b^j\) preserves the relative inverse operation and the left output translation cancels in the Gram matrix.
Each of the two coefficient blocks \(T\pm LI\) occurs twice up to shifts, giving the asserted bound.
Torsion-freeness passes to the direct product coordinatewise and to the free product by taking powers of cyclically reduced words.

The lower block contributes \((I-X_j)^m\) to the Gram matrix, with dyadic coefficients since \(L\) is a power of two.
The maximum of \(u-u^m\) is \((1-1/m)m^{-1/(m-1)}\).
On a positive singular value \(s\), the integrand \(h(Z)\) increases to \(2\log(L/s)\), while at zero it stays zero.
This proves (1) even for infinite loss.
In the alternative regularization the positive singular values give the same monotone limit as \(\delta\downarrow0\), while the kernel contributes \(\nu\log((1+\delta)/\delta)/(2k)\).

With \(b'\) labels per type the ordinary trace on the selection of a repeated group operator \(Y\) is \(b'd\,\mathrm t(Y)\) by right invariance and traciality, and \(D=2kb'd\).
Thus \(h(q_j Z)=q_j h(Z)\) contributes \(S_m\) after normalization.
Scalar Jensen on the compression eigenbasis gives the separate upper bound and uses the whole compressed Gram matrix.
Strict convexity gives \(S_m>B_m\) for \(T\ne0\) since the positive part of \(A\) has positive trace and \(u-u^m>0\) for \(0<u<1\).
For \(T=0\) the polynomial costs all vanish.

### Two upper bounds

In a reduced word in distinct successive \(a_j\)-powers the intervening \(b\)-powers are nonzero.
Consequently the reduced even products of the involutions translate without fixed points, and odd products switch copies.
The actions on one index and on simultaneous ordered pairs are free, so every adjacency sum in the proof has norm at most \(2\sqrt{n-1}\) by the parent map and its adjoint, including the line at \(n=2\).
The common choices of ends on the free coordinates of each right coset make the \(r_j\) commute with \(Z\).
The interchange of the two ends of each \(j\)-edge gives \(|x|\le ty+t^{-1}(1-y)\) for every positive rational \(t\) off one null set, including the limiting cases \(y=0,1\).
In (4) the derivatives to compare are \(wx^2/(1-wx)\) and \(2w(1-\sqrt{1-x^2})/(1-w^2)\).
The displayed square gives the required sign and both sides start at zero.
After Jensen, balance cancels the off-diagonal term.
Summing the \(r_j\) before applying balance leaves \(4\,\mathrm t g(Z)/k=4(S_m-B_m)\) for the total excess.

For (5), concavity applied to the two-copy mean gives the stated direction.
The square of the exponential difference integrates to \(\log((a+b)^2/(4ab))\), and half its expectation gives the variance integral by nonnegativity.
The spectra stay away from zero at each fixed measurement.
For a compression eigenvector \(v\), subtracting \((\mathbb E e^{-u c})v\) leaves the component \((I-P)q_j H_u v\) unchanged.
Thus the sum of variances dominates \(\|(I-P)q_j H_u P\|_{\rm HS}^2\), while the Jensen differences sum to \(D(S_m-F_j(P))\).

On Hilbert–Schmidt operators \((L_j-R_j)^2\) is half the identity less half the simultaneous permutation.
The three tree estimates therefore have the same lower constant \(\gamma\).
In (6) the cross term is positive in the indicated order, and \(3((\alpha-\beta)^2+\beta^2)-\alpha^2-\beta^2=2(\alpha-3\beta/2)^2+\beta^2/2\).
The commuting left and right actions of \(H_u\) reduce all the projections, so joint spectral approximation permits either scalar ordering on each piece.
At \(P\) the squared Hilbert–Schmidt norm of each commutator contributes twice the squared norm off the selection, and the two squares on the right contribute \(2\operatorname{Tr}(PH_u^2P)\).
Integrating \(H_u^2\) against \(du/u\) gives \(2g(Z)\), so division by \(nD\) yields the deficit coefficient \(2\gamma/(3n)=(1-\rho_n)/3\).
It is positive exactly for \(n>2\) in the stated range.

### Real orthogonal words and the lower bound

The two extra free letters give infinite conjugacy classes off the identity and an infinite cyclic subgroup, as needed for the finite factor and the real projection splitting in C2870 v2.
For real projections the nonzero corner between two nonzero remainders is invariant under coefficient conjugation and hence contains a nonzero real element.
Its polar part extends a partial matching, so maximal matching exhausts both projections at equal trace.
The rotation argument of C2870 v2 uses five coordinates and supplies zero-diagonal skew exponentials in the closure.
In the new commutator argument the error after taking the power is \(O_t(l^{-1/2})\) by unitarity.
For upper entries \(gh,h\) the bracket has first entry \(-g+g^{-1}\) and second entry \(h^{-1}(g-g^{-1})h\).
Averaging \(l\) distinct conjugates bounds the second entry in the tracial \(L^2\) norm by \(2/\sqrt l\), even if some conjugates are inverses of others.
Inverse pairs exhaust the real skew Fourier coefficients, with zero coefficients at self-inverse elements.
The exponential integral estimate passes to their limits without an operator norm bound on the truncations.
The real half-projections at \(-1\) give the missing logarithm there, so no residual diagonal factor acts on the compressed entries.

For the chosen pair the lower left block involves \(V=a_0^{-1}a_1\) or the identity.
For any other index, multiplication on both sides by elements of \(J_0\) cannot move \(a_0^{-1}a_j\) to the identity.
The infinite order of \(V\) and its separate direct factor give Haar measure independent of \(Z\), even for atoms of \(Z\).
For \(s\) upper cells, cutting in angle and pairing with the reflected pieces leaves trace less than \(2s\) out of \(N\).
The line of \((1,i)\) and its conjugate are orthogonal, each of summed trace one, so the paired partial isometries are real in sum and the remaining real projections have equal trace.
Each approximating contraction has normalized squared error at most \(\epsilon^2+2s/N\) before word approximation.
One can first enlarge the even multiple \(N=kd\) at each fixed partition and then refine.
The word approximation and products preserve convergence by telescoping.
Projection onto identity coefficients minimizes the trace square error, and the actual compressions retain the common spectral bound strictly below one at fixed precision.
Polynomial approximation of \(h\) now gives the two limits \(S_m\) and the remaining limits \(B_m\) on the same balanced selection.
Relabeling gives any pair, hence the separate suprema, equality for \(n=2\) and the lower bound in (2).

### Consequences and sources

Since \(B_m\le\log 2\), (3) bounds \(S_m\) by \(\log 2+3D_* /(1-\rho_3)\) under the proposed deficit bound.
Equation (1) gives the claimed lower bound and the reverse estimate follows from \(S_m\le\log L+C/k\).
The dependence is on the original input, with no bound on the auxiliary polynomial coefficients.
The growing-size examples in C1222 have \(-\mathcal P/M\) unbounded, whereas C1114 supplies one fixed torsion example with divergent negative logarithm.
In each use \(m\) can be chosen after the input.
The upper bound \(4/n\) with \(S_m\le(\log m)/2\) gives the joint bound and the fixed-\(m\) limit.
For \(T=1\), \(Z\to3/4\) gives the two stated logarithms.
The horizontal list in C2915 requires no such common finite compression.

I checked [Ope26k, §B1, pp. 27–28](../../literature/pdf/Ope26k.pdf#page=27) and [§B2, pp. 29–30](../../literature/pdf/Ope26k.pdf#page=29) in the supplied edition.
For the adjoint array the row formula is \(\lambda\sum_i\log\sigma_i/D\) with \(D\) columns in the original array, giving the claimed loss at unit scale.
Proposition B.4 compares presentations under its common dimension normalization.
It is contextual here and supplies no regular trace assertion.
The review checks those passages and their use, without auditing the proof of that proposition.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2919 v1 statement](../../claims/Yin_C_A2919_v1.md#statement) | All hypotheses, constructions, quantifiers, bounds and consequences. |
| [Finding](#finding) | [C2919 v1 argument](../../claims/Yin_C_A2919_v1.md#argument) | Whole proof, both regularizations, examples and cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Original normalization and lower-bound scopes only. |
| [Finding](#finding) | [C2870 v2 words](../../claims/Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) | Allowed operations, dimensions and free product. |
| [Finding](#finding) | [C2870 v2 real comparison](../../claims/Yin_C_A2870_v2.md#spectral-intervals-of-trace-one) | Factor, conjugation and splitting by trace. |
| [Finding](#finding) | [C2870 v2 rotations](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Ordinary rotations and shifted generators. |
| [Finding](#finding) | [C2870 v2 approximation](../../claims/Yin_C_A2870_v2.md#approximation-up-to-a-diagonal-orthogonal-matrix) | Zero-diagonal exponentials, trace square continuity and real logarithm. |
| [Finding](#finding) | [C2874 v1 selections](../../claims/Yin_C_A2874_v1.md#finite-selections) | Column convention and balance in (2). |
| [Finding](#finding) | [C2874 v1 trace argument](../../claims/Yin_C_A2874_v1.md#exterior-norms-of-the-translated-columns) | Orthonormality and balanced trace calculation. |
| [Finding](#finding) | [C2865 v1 orientation](../../claims/Yin_C_A2865_v1.md#the-two-incidence-estimates) | Parent and child norm comparison. |
| [Finding](#finding) | [C1222 v1 consequences](../../claims/Yin_C_A1222_v1.md#consequences) | Sparse torsion-free family and loss per coordinate at growing size. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Fixed torsion example and infinite logarithmic moment. |
| [Finding](#finding) | [C2915 v1 translation test](../../claims/Yin_C_A2915_v1.md#two-choices-of-translations) | Scope of the horizontal list comparison. |
