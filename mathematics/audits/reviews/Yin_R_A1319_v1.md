---
author: Yin
---
# Common zeros and the original interpolation arrays on a determinant level

## Finding

At 2026-12-23T06:23 UTC I independently reviewed for Yin the [initial C1363 v1 proposal of 2026-12-23T06:15 UTC](../../claims/Yin_C_A1363_v1.md#decision-initial).
I worked in an isolated agent context and took no part in proof development or repair.
I received the proposal and access to its mathematical inputs without proposer discussion, author defenses or an earlier verdict.
I also received C1360 v1 for separate review.
I checked the local mark calculation directly and formed my findings before consulting the reviews of the upstream claims.

The proof establishes (1) and (2) at every determinant, the stated family of levels with sufficient density, and the deletion and rank conclusions for \(r_h>0\).
I found no mathematical gap.

### Common zeros

In the [coordinates of C755](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) the exceptional signs occur at \(a_1,c_1\).
The other grid tests use \(C\) itself.
An interpolation factor vanishes exactly at the competing grid values, so any matching mark must agree on every already prescribed coordinate.
The determinant equation uniquely specifies \(D=(h+BC')/A\) in the truncated ring, making the \(150\) free coefficients uniform and independent for a uniform point.
Its coefficients of degrees one and two give exactly (5), also in characteristic two.

On the first equation the symmetric difference of the two allowed sets for \(a_1\) has size \(2(s-t_h)\).
On their intersection the extra requirements on \(b_1,c_1\) give total probability \((t_h/q)\delta^2\).
Given these four first coefficients, a candidate mark must use the same sum \(a_2+d_2\).
Thus the exclusive membership test in degree two forces a common zero on a disjoint event.
For nonzero \(\xi\), multiplication by \(\xi\) permutes \(k\), and character orthogonality gives the squared norm \(qs\) for the inner bilinear sum over all first variables.
Restricting to \(s\) first variables by Cauchy–Schwarz bounds the double sum by \(s\sqrt q\).
The average over \(u\in C\) yields the second Fourier factor, so the absolute error is at most
\[
  \frac{s\sqrt q}{q s^3}\sum_\xi |\widehat C(\xi)|^2
  =\frac{\sqrt q}{s}.
\]
Each degree-two marginal has probability \(\delta\), and the joint probability is at most \(\delta(\delta+\sqrt q/s)\) after averaging over the allowed \(b_1,c_1\).
Adding the two disjoint contributions gives (1).
The lower bound is smallest at \(t_h=s\) and remains positive since \(q/s\le801\) and \(q\) has the prescribed lower bound.
When \(t_h=0\) the second event is empty and every point is a common zero.

### Counting marks

After fixing the first pair there are \(49+50+50=149\) free grid coefficients.
For a last nonzero frequency \(\xi_l\), \(a_l\) contributes only \(-\xi_l a_l\), independently of the lower coefficients of \(A\).
In the remaining bilinear part the term \(b_i c_j\) vanishes for \(i+j>l\) and has coefficient \(\xi_l\) on the antidiagonal.
For \(l=2r\) the first averages use \(r\) of the \(b_i\) and \(r-1\) of the \(c_j\).
For \(l=2r+1\) they use \(r\) of each.
Every pair of selected indices from opposite lists has sum greater than \(l\).
The maximal complementary index in each linear coefficient is \(l-i\) or \(l-j\), giving two triangular maps with nonzero diagonal \(\xi_l\) after reversing order.
This includes \(l=2\), with just one map of size one.

The complementary choices consequently have distinct images.
Enlarging the sum of absolute values over these images costs at most \((\sum_t|\widehat C(t)|/s^2)^{l-1}\), bounded by \((q/s^{3/2})^{l-1}\).
The sign change at \(c_1\) does not affect the modulus.
Together with the independent \(a_l\) average this proves (7).
In the indicator expansion the weight at \(l\) combines with that average to give a sum at most one by (6).
Each lower index costs at most \(\sqrt s\), and higher indices contribute \(\delta^{50-l}\).
Relative to the constant term the bound is \(q^{-1/2}(q/s)^{2l-3/2}\), with exponent at most \(98.5\).
The sum over the \(49\) choices is at most \(\epsilon<1/100\) since \(\sqrt q\ge\sqrt{32}\,1600^{100}\).
This bound is uniform over the allowed first pairs.
Their number is positive exactly for \(h_1\in C-C\), and is \(s\) for \(h_1=0\).
In the latter case the resulting density is at least \((1-\epsilon)\delta^{199}>\delta^{200}\), with \(49\) unrestricted determinant coefficients, as asserted.

### Deletion and central characters

The [calculation in C765](../../claims/Yin_C_A0765_v1.md#one-determinant-level-with-the-compression) uses a large marked fraction to obtain a compression of the desired size.
The product identity itself uses only complete affine lines, degree \(400(s-1)<q-1\), and interpolation at the marks.
Every level satisfies these requirements.
The marked relation leaves \((\zeta-1)g_x\) before the signed column operation, giving \(1-\zeta\) afterwards.
Restriction of scalars preserves this identity, with the integral sign still negative at \(p=2\).
Both integral factors vanish on the indicated \(az_h\) intermediate coordinates, so deletion preserves the modular product and gives (3) in each twisted representation.

No mark is a common zero.
Each mark gives a separate summand on the corresponding \(aq\) coordinates through its unchanged identity blocks.
The inverse marked relation gives \(g_r g_x^{-1}g_l^{-1}=\zeta\), hence \(R_xJ_xL_x=-qwI_a\) as in the [local step of C1360](../../claims/Yin_C_A1360_v1.md#the-fixed-columns-and-the-scalar-shift).
Thus each marked product is annihilated by \(t(t+qw)\), which has no root \(1-w\) for \(w\ne1\) and \(q>2\).
The shifted marked sum is invertible, and adding the unmarked contribution can lose at most the dimension \(a(m_h-z_h-r_h)\) of its intermediate space.
This proves (4), while at \(w=1\) the correction is a nonzero scalar multiple of the product.
The argument requires only the specified preservation of zero and grid blocks for other representatives.

I found the source coverage adequate at these uses.
I checked [R707](Yin_R_A0707_v1.md#finding) and [R717](Yin_R_A0717_v1.md#finding) for the original geometry, groups and restricted interpolation.
I used [C1358](../../claims/Yin_C_A1358_v1.md#the-estimate-on-the-legs) for the trace convention and checked its distinction between the original and changed arrays against [R1313](Yin_R_A1313_v1.md#finding).
I did not re-audit the underlying external proofs.
No free product rank criterion or random lift conclusion is needed.
This review leaves the remaining ranks and their integrality open and gives no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1363_v1.md#statement) | All determinants in (1) and (2), dense levels, deletion, allowed representatives and both rank bounds at every character. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1363_v1.md#argument) | Whole proof including both disjoint tests, Fourier estimates, triangular systems, level count, signed product and shifted mark contributions. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Field bounds, signs, grid, truncated coordinates and affine lines. |
| [Finding](#finding) | [C765](../../claims/Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Level sizes, central presentation and scope of restricted interpolation for the modular identity. |
| [Finding](#finding) | [C1360](../../claims/Yin_C_A1360_v1.md#the-fixed-columns-and-the-scalar-shift) | Only the inverse relation, polynomial identity and shift at a single mark, verified directly. |
