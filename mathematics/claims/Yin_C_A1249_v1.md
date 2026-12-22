---
author: Yin
---
# Real quadratic observations, symmetric states and conjugation

Does comparison by real sums of squares suffice to see a real state and to decide whether it is tracial?
The issue lies in the meaning of positivity on a real algebra.
A real-valued linear functional can be nonnegative on squares without vanishing on skew-adjoint elements.
Once symmetry is required, the same observations suffice.
The entire real spectrum of quadratic valuations can also be identified by a matrix operation of size two.

I developed these tests for Yin on 22 December 2026 UTC for the [real calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
They concern real star algebras and their representations.
The space of orderings of a commutative ring asks for different information.

## Statement

### Real conventions

Let \(A\) be a unital real star algebra, with real-linear involution, and \(A_{\mathbb C}=A\oplus\mathrm i A\) its complexification with conjugate-linear involution.
Write \(\sigma\) for coefficient conjugation fixing \(A\).
Use the real versions of the following definitions, with all witnesses over \(A\).

* Take \(e=1\) and the [two sums of squares preorders of C1186 v2](Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples).
  Use its [bilateral valuations](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) with changes of marks by central contractions and its [tracial valuations](Yin_C_A1186_v2.md#tracial-valuations-and-the-tracial-spectrum) with the two comparisons of gains.
* Also use the [quadratic points \(F(C\mid S)\) of C1078](Yin_C_A1078_v1.md#definition), including continuity at zero as specified there.
* For a single marked column use the [affine comparison and bounds of C1060](Yin_C_A1060_v1.md#definition-of-the-comparison).

**Definition.**
Here a real state is a real-linear functional \(\varphi:A\rightarrow\mathbb R\) satisfying
\[
        \varphi(1)=1,\qquad \varphi(x^*x)\ge0,\qquad
                        \varphi(a^*)=\varphi(a)                     \tag{1}
\]
for every \(x,a\in A\).
Call it tracial if \(\varphi(ab)=\varphi(ba)\) for all \(a,b\in A\).
Use the real Hilbert space completion for the inner product \(\varphi(x^*y)\) after dividing by its radical.

### Recognition

All the following statements hold.

1. The real affine observations of C1060 correspond bijectively to the real states with bounded GNS action, with the same least squares formula, bounds and uniqueness.
   The same is true of **bounded** real bilateral valuations.
   For an arbitrary real bilateral valuation, even without bounds, there is one and only one real state satisfying
   \[
        V_{\rm L}(\varnothing,x)=\varphi(x^*x),\qquad
        V_{\rm R}(\varnothing,x)=\varphi(xx^*).                       \tag{2}
   \]
   Every real state occurs.
   The left and right bounds are equivalent, and in the bounded case the two full observations correspond under adjoint as in [C1186 v2, item 2](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity).
2. Equality of the two observations in (2) for every \(x\) is equivalent to traciality.
   In the bounded case the exchange test of [C1060, (3)](Yin_C_A1060_v1.md#integrating-the-observations) and the integral formula of [C1186 v2, (17)](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) hold over the reals.
   The bounded tracial valuations correspond bijectively to the tracial real states with bounded GNS action.
3. For each of the bilateral valuations, tracial valuations and quadratic points \(F\), restriction is an affine order-homeomorphism from the \(\sigma\)-invariant complex objects onto the real ones.
   Invariance means unchanged values upon applying \(\sigma\) to all matrix entries.
   The inverse on a real object \(W\) is
   \[
       \widehat W(X,\ldots)=\tfrac12 W(\mathcal R X,\ldots),\qquad
       \mathcal R(X_0+\mathrm iX_1)=
                      \begin{pmatrix}X_0&-X_1\\ X_1&X_0\end{pmatrix}. \tag{3}
   \]
   Apply \(\mathcal R\) simultaneously to all arguments.
   This also holds for tracial valuations with just the column or just the row comparison.
4. Either one of the two comparisons for tracial valuations implies the other under the corresponding boundedness condition or under zero-scale continuity.
   The latter points are precisely the restrictions of the conjugation-invariant tracial laws on \(A_{\mathbb C}\) in [C1186 v2, item 3](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), with finite positive logarithm for each element.
   Real \(F\) points are precisely the restrictions of invariant [tracial affiliated laws of C1078](Yin_C_A1078_v1.md#what-the-points-are), with no integrability assumption.
   In both statements invariance refers to the observations of the law, and the invariant complex law is unique.

Dropping symmetry in (1) leaves an arbitrary real-linear functional on the skew-adjoint part invisible to the values on squares.
Even traciality of such an unrestricted functional is not determined by the two lists of square values.

## Argument

### Real polarization and the two actions

Use the [recovery argument of C1060](Yin_C_A1060_v1.md#recovering-the-state) through its extension by differences.
The affine comparison with no variables makes the empty-fitting value on a column depend only on its squared length.
Direct sums make it additive on finite sums of squares, and nonnegativity gives homogeneity by monotonicity on each ray.
The identity \(4h=(1+h)^2-(1-h)^2\) for \(h=h^*\) gives the real-linear functional on the symmetric part.
Its unique symmetric extension evaluates \(a\) at \((a+a^*)/2\).
The resulting bilinear form satisfies
\[
    \varphi(x^* y)=\tfrac14\big(q(x+y)-q(x-y)\big),\qquad
                    q(x)=\varphi(x^*x).                            \tag{4}
\]
In particular a skew-adjoint \(k\) has \(\varphi(k)=0\), while all mixed products \(\varphi(k^*y)\) are measured.
In the real GNS construction the null space is a left ideal by Cauchy–Schwarz applied to \(x\) and \(a^*ax\) when \(q(x)=0\).
The bounds give bounded operators with the prescribed adjoints.

The two inequalities from [C1060, (5)](Yin_C_A1060_v1.md#two-bounds-from-affine-substitutions) use real coefficients and hold in the real Hilbert space.
Writing \(b\Omega\) for the marked column \(\eta\) and \(B\) for its represented fitting matrix, their optimizing vectors are \(d_0=(I+BB^*)^{-1}\eta\) and \(B^*d_0\).
Approximation by columns from \(A\Omega\) gives the same formula
\[
           Q(B,b)=\inf_z(q(b-Bz)+q(z))
                       =\langle \eta,(I+BB^*)^{-1}\eta\rangle .
\]
Conversely substitution into the infimum proves the real comparison, exactly as there.

If \(\varphi(x^*x)=\varphi(xx^*)\) for all \(x\), then (4) and symmetry give
\(\varphi(x^*y)=\varphi(xy^*)=\varphi(yx^*)\).
This gives traciality by replacing \(x\) by \(x^*\).
The reverse implication is immediate.
The restricted exchange computation in [C1060](Yin_C_A1060_v1.md#the-square-identity) uses the real columns \(\sqrt s\,x,\sqrt t\) and the resolvent identity.
It gives exactly this equality on squares, so the real polarization finishes the necessity argument.
For sufficiency a tracial real state extends complex linearly to a tracial complex state.
Indeed the cross term in the value of \((x+\mathrm i y)^*(x+\mathrm i y)\) is zero by symmetry, so positivity holds.
Its cyclic action is the complexification of the real one and the resolvent formula restricts to the real formula.
Hence the full exchange identity follows from C1060.

For the limitation take \(\mathbb C\) over \(\mathbb R\) with conjugation.
The functionals \(\operatorname{Re}x+c\operatorname{Im}x\), \(c\in\mathbb R\), all give the same squares.
More strongly on \(M_2(\mathbb R)\) with transpose take
\[
              \tfrac12\operatorname{Tr}(X)+c(X_{12}-X_{21}).
\]
Both lists in (2) are independent of \(c\), while the commutator of \(E_{11}\) and \(E_{12}\) has value \(c\).
Thus the limitation even concerns deciding whether such a functional is a trace.

### The block operation

First verify the formal invariances needed in (3).
For tracial valuations with the column comparison alone, left unitary changes preserve the Gram matrix and right unitary changes are invertible substitutions of equal cost.
Thus either preserves the value, and direct sums are an axiom.
For the row version use adjoints.
For \(F\) the same reasoning works on observations and backgrounds with a common input change.
For the direct sum \(F(C\oplus D\mid S\oplus T)\), split the two output blocks by [C1078, (1)](Yin_C_A1078_v1.md#definition).
The first term has observation \((C\ \ 0)\) with separate background \(S\) on the first input and \(T,D\) on the second.
Projection to the first input and its inclusion give both comparisons with \(F(C\mid S)\), since the extra input has nonnegative cost.
The second term gives \(F(D\mid T)\) in the same manner.

For the left bilateral observation the three unitary operations are a common left unitary on \(B,C\), an independent right unitary on \(B\), and a central right unitary on \(C\).
They preserve the value by (6) of C1186 v2 in both directions.
For the first use equality of the Gram matrices, for the second substitute the inverse in the fitted variables, and for the third use the change of marks.
Adjoining zero fitting columns leaves the value unchanged by inclusion and projection as in [C1186 v2](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions).
Thus the splitting of the marks is additive with the fitting matrix fixed.
It follows that
\[
 V_{\rm L}(B\oplus F,C\oplus H)=
                  V_{\rm L}(B,C)+V_{\rm L}(F,H).
\]
Indeed split the two groups of marks, then for the first group omit the unused fitting system with fitting matrix \(F\) and zero mark.
In one direction set those fitted variables to zero and in the other project them away, leaving the squares of their residual and of the variables as surplus in the comparison.
The other group works with the roles reversed.
Adjoints give these facts for the right observation.
These arguments use only the displayed comparisons and splittings, over either field.

Now the operation \(\mathcal R\) preserves products and adjoints.
It respects concatenations, direct sums and the fitting matrices of C1186 v2 up to coordinate permutations, with identities doubled.
Every complex sum of squares comparison thus gives a real comparison with the doubled witness.
The real and imaginary parts of a central element of \(A_{\mathbb C}\) lie in \(Z(A)\), so a central contraction on marks remains admissible.
Both splittings, the square-matrix coupling and zero-scale continuity when required pass to (3).
Normalization follows from the value on two copies of the unit.
Conjugation on complex inputs is implemented by real sign changes on the second blocks.
The restriction of (3) recovers \(W\) by direct sums.
Conversely restricting a complex object is legitimate, including the central changes since \(Z(A)\subset Z(A_{\mathbb C})\).
The complex scalar unitary change to the two eigenspaces of \(\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) turns all \(\mathcal R X\) simultaneously into \(X\oplus\sigma X\).
This gives the original object when it is invariant.
Both maps are affine, continuous and order preserving, proving item 3.

### Bilateral states

Apply [C1186 v2, item 2](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) to (3).
By uniqueness of the recovered complex state \(\psi\), conjugation invariance implies
\[
                         \psi(\sigma a)=\overline{\psi(a)} .
\]
Indeed the conjugated functional has the same square observations.
Restriction gives exactly (1) and (2), and uniqueness follows also from (4).
Conversely extend a real state complex linearly as above, use existence in C1186 v2 and restrict the resulting observations.
No uniqueness of the full observations for an unbounded action is asserted.
A real bound \(q(ax)\le K_a q(x)\) for all \(x\in A\) is precisely the bound on left multiplication by \(a\).
It gives the same bound on the complexification and the triangle inequality gives bounded action of each complex element.
Consequently C1186 v2 gives uniqueness of the lifted observations, the two adjoint formulas and equivalence of the two bounds.
The integral (17) there restricts under (2) when the state is tracial, and the real trace test already proved gives the converse.
In particular no choice of values on the skew-adjoint part enters the coupling.

### Tracial potentials and boundedness

The identity (3) transfers zero-scale continuity and the single comparison, so the zero-scale-continuous assertion follows directly from C1186 v2.
The assertion about \(F\) follows from [C1078](Yin_C_A1078_v1.md#what-the-points-are).
In particular one recovers the whole conjugation-invariant law even for matrices with complex coefficients by (3).

For completeness suppose only the column comparison and real left bounds
\(W(ax)\le W(R_a x)\) with \(R_a>0\) for every \(a\) and all \(x\in A\).
Check continuity at zero before applying complex recognition.
On scalar multiples of the unit the gain at background \(s\) for a measurement \(t\), with \(s,t\ge0\), is
\[
     W\big((s^2+t^2)^{1/2}\big)-W(s)
                       =W\big(t/(1+s^2)^{1/2}\big).
\]
The two comparisons use the changes of input \((1+s^2)^{1/2}\) and its inverse with equal total background costs.
Thus \(u\mapsto W((e^u-1)^{1/2})\) is additive and monotone on \(u\ge0\), giving \(W(t)=\log(1+t^2)/\log 2\).
Consequently \(W(ta)\rightarrow0\) as \(t\downarrow0\).
For a matrix, summing over rows bounds its value above by the sum of the row values, since adding background rows decreases gains.
For a row \(C=(a_j)_{j=1}^m\) with \(m>0\) one has
\[
   m\operatorname{diag}(a_j^*a_j)-C^*C
      =\sum_{j<l}(a_j e_j^{\mathsf T}-a_l e_l^{\mathsf T})^*
                     (a_j e_j^{\mathsf T}-a_l e_l^{\mathsf T})
\]
with coordinate columns \(e_j\).
This bounds the row by the sum of the values on \(\sqrt m\,a_j\) by comparison and additivity.
All values are nonnegative by comparison with zero.
This proves the required continuity.

In the resulting tracial affiliated representation of \(A_{\mathbb C}\), let \(H=\pi(a)^*\pi(a)\) for \(a\in A\).
Dividing \(W(\sqrt t\,b)\le W(\sqrt t\,R_b)\) by \(t\) and letting \(t\downarrow0\) gives \(\tau(\pi(b)^*\pi(b))\le R_b^2\) by monotone convergence in the logarithmic formula.
In particular all integer moments of \(H\) are finite, using \(b=(a^*a)^m\) and \(b=a(a^*a)^m\).
Use the real bound with \(x=\sqrt t\,(a^*a)^m\) to obtain
\[
                        \tau(H^{2m+1})\le R_a^2\tau(H^{2m})
                                         \qquad(m\ge0).
\]
Positive mass strictly above \(R_a^2\) contradicts these inequalities, since on an interval bounded away above \(R_a^2\) the positive part of \(\lambda^{2m}(\lambda-R_a^2)\) eventually outweighs the entire negative part.
Thus \(\|\pi(a)\|\le R_a\), and the complexification acts by bounded operators.
The bounded bijection now follows from C1186 v2 and the real state correspondence.
Conversely an operator norm bound gives the real bound by restriction.
Starting with the row comparison and right bounds, apply the same proof to \(M\mapsto W(M^*)\).
This completes item 4 and the bounded assertions of item 2.

As elementary checks, for the real algebra \(\mathbb C\) with conjugation and the real quaternions with their usual conjugation, the symmetric part consists of the real scalars.
In each case (1) therefore gives just the real part, which is tracial by multiplication of the standard basis units.
For \(M_2(\mathbb R)\) the vector state at the first coordinate is symmetric and positive, but the two square values of \(E_{12}\) are zero and one.
The scalar test detects this failure of traciality over the reals.

## Current assessment

[Selected decision](#decision-reviewed-real-points)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:05 |
| status | open |
| reason | The block operation and real polarization give the proposed calibration and leave the orderings question separate. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions for real star algebras and the failure without symmetry. |
| argument | [Argument](#argument) | Polarization, real affine comparison, block transfer on each definition, trace and boundedness, and examples. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | Definitions, real-compatible parts of the cone, fitting and exchange arguments, and sufficiency on complexification. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3, the zero fitting columns calculation, and complex recognition, trace, integration and unilateral equivalence in items 2–4. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The quadratic point definition and affiliated representation without moment conditions. |

### Decision reviewed-real-points

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:18 |
| status | proved |
| reason | Real polarization and the two by two block transfer establish the four assertions, including the trace test and the need for symmetry. I accept the independent check in R1200. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions for real star algebras and the failure without symmetry. |
| argument | [Argument](#argument) | Polarization, real affine comparison, block transfer on each definition, trace and boundedness, and examples. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | Definitions, real-compatible parts of the cone, fitting and exchange arguments, and sufficiency on complexification. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Definitions 1–3, the zero fitting columns calculation, and complex recognition, trace, integration and unilateral equivalence in items 2–4. |
| dependency | [C1078](Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | The quadratic point definition and affiliated representation without moment conditions. |
| review | [R1200](../audits/reviews/Yin_R_A1200_v1.md#finding) | All assertions, all three complex inputs at the stated scopes, the spectral limit and the counterexamples. |
