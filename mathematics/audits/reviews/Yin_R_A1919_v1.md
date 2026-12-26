---
author: Yin
---

# First logarithmic failure for a changed trace on a torus

## Finding

At 2026-12-26T12:14 UTC I independently reviewed the entire [statement](../../claims/Yin_C_A1952_v1.md#statement) and [argument](../../claims/Yin_C_A1952_v1.md#argument) of [Yin_C_A1952_v1](../../claims/Yin_C_A1952_v1.md#decision-initial), including all three direct dependencies in their uses below.
I was the isolated reviewing agent for Yin and took no part in developing the construction.
I formed my findings from the fixed mathematics, the relevant contract and the cited inputs before checking the selected decisions and review coverage of the dependencies.
I received no prior verdict on this claim, development discussion or author defense.

**Verdict.** The proof establishes the individual and varying-trace assertions for every \(d\ge2\), with the stated simultaneous choices and the sharp summability distinction.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) requires the group trace.
Neither the equivalent probability nor its separate polynomial approximations give a counterexample under that requirement.

### Geometry and uniform projection

The tangent form at the proposed point dominates
\[
  \left(1-\frac{(d-1)^2}{s_d b}\right)\sum_{i<d} w_i^2,
  \qquad s_d b=\frac{s_d^2+(d-1)^2}{2}>(d-1)^2.
\]
The graph Hessian therefore remains positive definite on a small closed ball.
The gradient is injective there by strict monotonicity and the passage to the upward normal is smooth with smooth inverse on its image.
This gives a bounded density for the pushed-forward patch on the sphere and an open set of possible normals.
The finite union of proper linear subspaces misses some such normal, even after including the coordinate hyperplanes.
Shrinking the patch after choosing the cones preserves both a positive angular separation from their complement and a positive lower bound for \(|k_d|/|k|\) inside them.

For a unit vector \(n\) spanning \(\ker P\), the spherical band costs \(O_U(\delta)\), including on the circle when \(d=2\).
Outside it, each projected point has at most two preimages by strict convexity along nonvertical lines and at most one along a vertical line.
The projection Jacobian is at least \(\delta\).
In \(n^\perp\) take the whole Borel subset of the fixed ball mapping into \(B_0\).
Its product with \([-1,1]n\) lies in a bounded number of period cubes and still maps into \(B_0\).
The full real row rank gives surjectivity on the tori even for nonprimitive rows, so Haar gives volume \((2\pi)^d m_{d-1}(B_0)\) per cube.
This proves the bound for the projected volume with no inverse minor of \(P\).
Balancing the band and the Jacobian cost gives (2), also for null sets by letting \(\delta\) decrease to zero.
Translation and probability averaging preserve it.

### Decay, positivity and divergent logarithms

For frequencies outside the cones, the normalized phase has gradient bounded away from zero on the compact support.
Inside them the derivative of the difference phase along \(v/\|v\|\) has modulus at least \(c|k|\|v\|\), by integrating the graph Hessian along the segment.
After division by \(|k|\|v\|\), the positive-order derivatives are uniformly bounded on the overlap of the two translated supports.
Repeated integration by parts there and the trivial bound for small \(|k|\|v\|\) give an integrable majorant \(C_j(1+|k|\|v\|)^{-j}\) for \(j>d-1\).
Its integral is \(O(|k|^{-(d-1)})\) for the squared modulus, giving precisely (3).

For \(2^r\le |k|<2^{r+1}\) only weights with \(j>r\) contribute.
Their sum is at most \(a_{r+1}\) even with the terminal weight \(a_{L_0}\).
Absolute convergence off the cones follows by taking \(j>d\) in (3).
The symmetric correction cancels exactly those frequencies, including the mean of the mixture.
All nonzero frequencies of each prescribed subgroup are among them, so the restricted trace agrees with Haar by uniqueness of the Fourier coefficients.
Its uniform supremum bound and \(\|f\|_1=1\) permit the same positive \(\epsilon\) for every truncation at fixed patch and tolerances.
In (4) the two contributions are bounded by \(3m_{d-1}(B_0)/2\) and \(m_{d-1}(B_0)^{1/2}\).
Thus all lower-rank tests have a common bound even as the patch changes.
The separate averaging argument also works since every nonempty product of the commuting subgroup projections first applies one with bounded output.

The real part estimate for the geometric sums gives fixed positive kernel mass in the indicated box.
The patch stays away from all poles, so on its displacements the negative logarithm of \(|R|\) is at least \(j\log 2-O_U(1)\) for large \(j\).
Nonnegative summation gives the first moment \(\sum_{j\ge1}a_j\), or its partial sum through \(L_0\).
As \(d\mu/dm\ge1/2+\epsilon f\) and \(|\det X|\le 2^d |R|\), the determinant inequality transfers this divergence to \(J(X^{-1})\).
Indeed the endpoint pairs generate \(l,v_i\), the cross terms in \(MN^*\) cancel, and removing \(1-g_i\) from each column leaves determinant \(R\).
The formula \(Y=-XD^*S^{-1}\) gives the same conclusion for \(Y\).
Both determinants are nonzero Laurent polynomials, hence nonvanishing almost everywhere.
For the sequence one chooses the list, tolerances, patch and \(\epsilon>0\) before taking \(L_0\) large enough for each desired lower bound.
Each resulting density is a positive trigonometric polynomial with finite supremum, which need not be uniform.

### Short lists and quotient tests

For a nonzero maximal \(r\)-minor, the exterior power estimate on the positive singular event gives the sublevel threshold \(h\max(1,\|X'\|)^{r-1}\).
The largest coefficient after collection has a uniform positive lower bound by the finite subset sums or integrality.
Write \(s\) for a bound on the number of terms in a minor, \(b\) for its largest coefficient modulus and \(p\) for the Haar measure of its sublevel set.
The translation argument of [C1614 (6)](../../claims/Yin_C_A1614_v1.md#a-power-bound-independent-of-the-exponents) retains a coefficient at least \(bp\) on a shift giving overlap at least \(p^2/2\), independently of the frequencies.
Using (4) after that Haar estimate gives exponent \(1/(2(2^s-1))\) for at most \(s\) terms, with at most \(r\) positive values per point.
For a fixed bounded density on the full torus the Haar estimate alone suffices after multiplying by the density bound.
Rank zero is vacuous and every other rank equals the generic rank almost everywhere by equivalence.
Every shorter list generates a subgroup of rank at most \(d-1\), proving minimality for the changed trace.

In the quotient by the columns indexed by \(I\), eliminate \(v_i\) as \(-ly_i\) for \(i\in I\).
The single relation among all \(v_i\) then leaves \(l\) and any \(d-|I|-1\) remaining \(v_i\) as a basis after projection.
The signed sum in the argument is a unit by the strict inequality \(s_d>d-1\) for empty \(I\), and otherwise by conditioning under Haar and transferring null sets.
This proves spanning by every transversal, even for one remaining pair.
A whole pair in one part puts the line of \(l\) in that span, forcing a nonzero intersection through any whole or split pair meeting the other part.
If every pair splits, both spans are full.
In quotient dimension two, any two endpoints therefore span, by the pair and transversal tests.
For \(d=3\) a triple containing one pair spans because a different \(v_k\) lies outside its plane, while all other triples are transversals.

### Omitted columns and logarithmic tails

Evaluating \(F_i\) on the basis formed by \(l\) and \(v_k\) for \(k\ne i\) gives a nonzero affine expression for every nonzero constant column.
After clearing poles, both it and its reciprocal are controlled by the short tests.
The surviving columns span the kernel of the row, so each replacement is invertible and the short estimates apply to its inverse for both pencils.
For \(i\ne j\) the rows \(D_{ij},F_j\) on the two-dimensional quotient evaluate on \(v_i,l\) as the rows of a triangular matrix with diagonal \(1,1\).
The numerator in (5) after removing \(R\) is the corresponding two-column determinant.
Its vanishing gives the multiplier \(F_j a/(F_j c)\), and a nonzero numerator is again a controlled unit using only the coordinates off \(j\).
Equation (2) excludes the cleared denominator zero sets on the patch simultaneously for each finite list.

Row \(k\) of \(X^{-1}\) is \(F_k/(R(1-g_k))\).
Conjugation changes the signs of \(y_k,R\), so the two blocks of \(N^*F_i^*\) are the corresponding blocks of \(2u\) minus \(R e_i/s_i\) in each.
This verifies the sign and factor of two in (6).
In particular the coefficient in (6) changes by a multiple of \(R\) when either omission changes, since \(h_i-h_{i'}=R(H_{i'}-H_i)\) and \(F_j-F_{j'}=R D_{jj'}\).
The substitutions \(F_k=F_j+R D_{kj}\) and \(2u=h_i+R H_i\) leave a controlled error for every independent pair \(i,j\).
Both scalar normalizers in (7) are controlled units and the normalized factors belong to the respective algebras omitting \(i\) and \(j\).
Their evaluations on other surviving constant directions are ratios of controlled units, with zero evaluations in the corresponding kernels.

The positive expansion bound underlying [C1312 (4)–(5)](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) applies with the summed finite trace here.
Pointwise, for \(P\ge I\) the singular values of \(PU\) dominate those of \(U\).
With \(r=\operatorname{rank} U\), the ratio of the products of positive singular values is at most \(\|\bigwedge^r P\|\le\det P\) since all eigenvalues of \(P\) are at least one.
Integration of the ordered tail differences thus costs at most \(\int\log\det P\,d\mu\) even for infinite individual logarithmic moments.
Contractions and the block sum argument give the stated directed bounds.
Solving (7) for \(R^{-1}\) uses the reciprocal normalizers, and recovering \(X^{-1}\) from \(T\) uses \(V^*V=2I\) and the constant right inverse of \(M\).
Together with the defining compression for \(t\), these reverse inequalities give both asserted \(L\) bounds without subtracting infinities.

### Summability and sources

A shell of size \(H\) receives at most \(\sum_{i\le H}i^{1/p_d-1}\le C_d H^{1/p_d}\) in rearrangement weights.
Thus the [C1951 sum](../../claims/Yin_C_A1951_v1.md#statement) is at most \(1+C_d\kappa\sum_j a_j\), including the origin.
Its fixed-pattern conclusion allows arbitrary relations between the \(d\) substituted characters.
For \(a_j=1/(1+j)\), discarding a box of radius comparable to \(i^{1/d}\) with fewer than \(i\) frequencies yields the displayed rearrangement bound, with bounded indices absorbed in the constant.
The remaining series is bounded by a multiple of \(\sum_i 1/(i(1+\log i)^q)\), finite for every \(q>1\).

The selected independent findings [R1574](Yin_R_A1574_v1.md#finding), [R1265](Yin_R_A1265_v1.md#finding) and [R1918](Yin_R_A1918_v1.md#finding) cover the respective uses of C1614, C1312 and C1951 here.
I checked the cited arguments at these interfaces, including the change of trace for the directed comparison.
For attribution of the classical decay orders in (3), I checked Terence Tao, [Lecture Notes 8 for 247B](https://www.math.ucla.edu/~tao/247b.1.07w/notes8.pdf), Lemma 3.1 on p. 9 and Lemma 3.3, (12), with the uniformity remarks on pp. 10–11.
For each fixed direction the graph phase either has no stationary point on the support or has a unique one with nonsingular Hessian by strict convexity and the nonzero last component.
The reference identifies the classical orders only.
The local difference argument proves their uniformity directly and uses no asymptotic coefficient from the notes.
The reviewed text lacked this attribution, which can be added without changing the proof.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1952 v1 statement](../../claims/Yin_C_A1952_v1.md#statement) | All lengths, both trace constructions, spectral and Fourier bounds, all replacements, omissions and sharpness. |
| [Finding](#finding) | [C1952 v1 argument](../../claims/Yin_C_A1952_v1.md#argument) | Whole proof including (2)–(7), uniformity in projections, order of choices, quotient tests and the endpoint comparison. |
| [Finding](#finding) | [C1614 v1 decision](../../claims/Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Haar estimate (6) for nonzero sparse minors with arbitrary exponents on the lower-dimensional and full tori. |
| [Finding](#finding) | [C1312 v1 decision](../../claims/Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed comparisons (4)–(5) for rectangular factors and sums under the changed finite trace. |
| [Finding](#finding) | [C1951 v1 decision](../../claims/Yin_C_A1951_v1.md#decision-reviewed-character-bounds) | Lorentz summability including the origin and its uniform logarithmic consequence for fixed expressions in arbitrary commuting labels. |
| [Finding](#finding) | [C1920 v1 tests](../../claims/Yin_C_A1920_v1.md#independent-choices-on-the-two-sides) | Interpretation of the two independently omitted labels, scalar directions, normalizations and tail comparison in (3). |
| [Finding](#finding) | [C1927 v1 rows](../../claims/Yin_C_A1927_v1.md#comparing-two-omitted-positions) | Row normalization and quotient criterion compared with (5). |
| [Finding](#finding) | [C1935 v1 pattern](../../claims/Yin_C_A1935_v1.md#the-exceptional-real-three-column-case) | Origin of the endpoint pattern and scalar reduction at three columns, with the general construction verified directly. |
