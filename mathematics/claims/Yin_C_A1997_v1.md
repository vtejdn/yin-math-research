---
author: Yin
---

# Cyclic traces on words in a matrix inverse and its adjoint at a prescribed regular rank

A delegated researcher for Yin derived this argument on 26 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#route).
[C1992](../claims/Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) constructs a formal two-sided inverse by testing against one group-ring matrix at a time.
Here the same construction allows an associative algebra with a cyclic trace on **all** finite words in the labels, the inverse and its adjoint.
The trace can take integer values on words with integer coefficients.
Another choice gives a bounded Hermitian trace, with exponential decay in a weighted \(\ell^p\) norm separately in any one label for prescribed \(p>2\).
Positivity of the trace would already force full regular rank.
I checked the reduction of the words, the mixed signs and the two norm estimates.

## Statement

Let \(A^{\rm in}\ne 0\) be an \(n\)-by-\(n\) matrix over \(\mathbb QG\) for a finitely generated group \(G\) with a fixed finite generating set.
Fix \(2<p<\infty\), \(q=p/(p-1)\) and \(R>1\).
For all sufficiently large even \(k\) use the [construction of C1992](../claims/Yin_C_A1992_v1.md#construction-and-preservation-of-rank).
It gives a finitely generated free group \(F\), \(\Gamma=G*F\) and a matrix \(B\in M_n(\mathbb Z\Gamma)\) of augmentation zero with
\[
             \operatorname{rk}_\Gamma B=\operatorname{rk}_G A^{\rm in}.
\]
Ranks use the unnormalized matrix trace, and length uses the given generators and the free basis.

Write \(B_+=B,\ B_-=B^*\).
For a commutative unital ring \(K\), let \(\mathcal R=M_n(K\Gamma)\) and form the unital associative \(K\)-algebra
\[
 \mathcal S=\mathcal R\langle z_+,z_-\rangle/
        (B_\epsilon z_\epsilon-I,\ z_\epsilon B_\epsilon-I:\epsilon=\pm).
\]
In the complex case the involution interchanges the two symbols.
Let \(t\) sum the coefficients at the identity on the diagonal of \(\mathcal R\).

* There exists a \(K\)-linear cyclic trace \(\varphi\) on \(\mathcal S\) extending \(t\), even for \(K=\mathbb Z\).
  In particular \(\mathcal R\) embeds, since pairing with individual matrix units times group elements recovers every coefficient.
* Over \(\mathbb C\), for each \(b=2,3\) there is such a trace with values in \(\mathbb Z[1/b]\) on words with integer coefficients.
  Put
  \[
     \|X\|_{s,D}=\left(\sum_{i,j,g}|X_{ij}(g)|^s D^{s|g|}\right)^{1/s}.
  \]
  For \(m\ge1\), arbitrary signs, \(X_i\in\mathcal R\), \(1\le j\le m\) and \(D=1,R\), the same trace satisfies
  \[
  \begin{split}
   |\varphi(z_{\epsilon_1}X_1\cdots z_{\epsilon_m}X_m)|
      &\le (C k^{-2/q})^m \|X_j\|_{q,D^{-1}}
                               \prod_{i\ne j}\|X_i\|_{1,D},\\
   |\varphi(z_{\epsilon_1}X_1\cdots z_{\epsilon_m}X_m)|
      &\le (C k^{-2})^m \prod_i\|X_i\|_{1,1}.
  \end{split}                                                     \tag{1}
  \]
  The constant is independent of \(k,m\), all signs and the choice of \(j\).
  For \(b=2\) one may also require \(\varphi(x^*)=\overline{\varphi(x)}\).
  The integral choice has no asserted norm bound.

Thus a single consistent trace treats arbitrary products.
For fixed other inputs, the values on \(X_j=E_{ab}g\) belong to \(\ell^p\) over \(a,b,g\) after multiplication by \(R^{|g|}\), by the first estimate and sequence space duality.
Joint summability over all labels would be impossible already for two inverses over an infinite group.
Indeed \(\varphi(z_+ B (gI) z_+ B (g^{-1}I))=n\) for every \(g\), whereas expanding both copies of \(B\) would give a finite sum of sequences tending to zero as \(g\) leaves finite sets.

The [bounded realization and positivity test](#the-group-labels-boundedness-and-positivity) and [consequence for minimal size](#consequence-for-the-least-rational-size) below are also part of the statement.
In particular, one can use the Hermitian trace in an actual Banach star algebra, preserving the group trace on the original labels.
There is no positivity assertion.

## Argument

### Reducing cyclic words

We first give the algebraic and norm arguments using a splitting proved below.
For each pair of signs set
\[
  \partial_{\epsilon\delta}(X,Y)=XB_\delta-B_\epsilon Y,\qquad
  \mathcal V_{\epsilon\delta}=\mathcal R B_\delta+B_\epsilon\mathcal R.
\]
We need two properties.

1. If \(XB_\delta=B_\epsilon Y\), then
   \[
             X=B_\epsilon T+cI,\qquad Y=T B_\delta+cI,               \tag{2}
   \]
   where \(T\in\mathcal R,\ c\in K\) and \(c=0\) when \(\epsilon\ne\delta\).
2. There is a linear map \(H_{\epsilon\delta}\) from \(\mathcal R\) to pairs with \(\pi_{\epsilon\delta}=\partial_{\epsilon\delta}H_{\epsilon\delta}\) a projection onto \(\mathcal V_{\epsilon\delta}\).
   For the localized choices, on each of the norms \((s,D')=(q,D^{-1}),(1,D)\) for \(D=1,R\),
   \[
         \|H_{\epsilon\delta}\|\le C_0 k^{-2/s},\qquad
         \|I-\pi_{\epsilon\delta}\|\le C_0.                          \tag{3}
   \]
   Use the sum norm on pairs.

Assume these properties.
We define the trace on a circle with \(m\) inverse symbols and \(m\) intervening coefficients, starting with \(t\) when \(m=0\).
At a coefficient \(X_i\) between \(z_\epsilon\) and \(z_\delta\), reduce \(B_\epsilon Y\) by erasing the preceding symbol and multiplying \(Y\) into the coefficient on its left.
Reduce \(XB_\delta\) by erasing the following symbol and multiplying \(X\) into the coefficient on its right.
With a single symbol the results are \(t(Y)\) and \(t(X)\), respectively.

Inductively assume cyclic multilinear values satisfying these reductions for shorter circles.
At any one position in \(\mathcal V_{\epsilon\delta}\) the two rules define a single linear prescription.
Indeed (2) reduces their agreement on the intersection to \(B_\epsilon T B_\delta\) and, for equal signs, \(cB_\epsilon\).
This also tests any ambiguity in just one factorization by taking the other side of \(XB_\delta=B_\epsilon Y\) to be the zero factorization of zero.
With at least two symbols the former allows a second erasure on either side, leaving the same product through \(T\).
If this exhausts the circle the two products agree under \(t\) by cyclicity.
The scalar term leaves one copy of the same symbol with the scalar free to move to either side.
With one symbol the agreement follows from \(t(B_\epsilon T)=t(T B_\epsilon)\).

The prescriptions at different positions also agree.
By linearity one may use a single prescribed factorization at each.
When the two erasures target the same symbol, both replace \(X B_\delta z_\delta B_\delta Y\) by \(X B_\delta Y\).
For distinct symbols the second factorization survives the first erasure, since a multiplication into that position is on the opposite side of the factor to be erased.
Performing both erasures gives the same product by associativity and, if no symbol remains, cyclicity of \(t\).

At each position split \(\mathcal R=\mathcal V_{\epsilon\delta}\oplus\ker\pi_{\epsilon\delta}\).
On the product of the complementary spaces set the value to zero.
Use the compatible prescriptions on every other summand and extend by multilinearity.
This definition is cyclic since each splitting depends only on the two adjacent signs in order.
An ordinary word with end coefficients \(X_0,X_m\) is evaluated by putting \(X_m X_0\) at the join.
This gives a cyclic functional on the free algebra by multilinearity, associativity and invariance under rotation.
The erasures make it vanish on every word containing either inverse relation as a difference, so it descends to \(\mathcal S\).

### Cost of the reductions

To evaluate a term choose a coefficient \(Z\) that has yet to be split, stopping at zero if all remaining positions have already been projected onto complements.
For its adjacent signs write \(H_{\epsilon\delta}Z=(X,Y)\) and expand
\[
              Z=(I-\pi_{\epsilon\delta})Z+X B_\delta-B_\epsilon Y .
\]
Keep the first coefficient in its complementary space until a merger changes it.
On the other two branches perform the indicated erasure immediately.
A coefficient already in a complementary space retains the same adjacent signs until it participates in a merger.
Along a nonzero branch there are \(m\) erasures and at most \(2m-1\) projections onto complements, one for each initial coefficient or newly merged coefficient.
There are at most \(3^{3m}\) leaves.

For the first line of (1) mark \(X_j\) and use \(\|\cdot\|_{q,D^{-1}}\) there.
All other positions use \(\|\cdot\|_{1,D}\).
In a merger involving the marked position, transfer the mark to the product, including when the marked position supplied the erased factor.
The remaining coefficient from \(H_{\epsilon\delta}\) in that case still has the marked norm.
Indeed for a marked \(P\) and an unmarked \(Q\),
\[
 \max(\|PQ\|_{q,D^{-1}},\|QP\|_{q,D^{-1}})
               \le\|P\|_{q,D^{-1}}\|Q\|_{1,D}.
\]
Multiplication by a single matrix unit times \(g\) on either side selects and translates one row or column, changing the weight by at most \(D^{|g|}\).
Summing these bounds proves the inequality.
The same reasoning gives submultiplicativity of the unmarked norm.
At the last erasure \(t\) has norm at most \(n^{1/p}\) for the marked input.
Thus (3) gives a factor at most \(C_0 k^{-2/q}\) per erasure, including those using the stronger \(k^{-2}\) bound.
The projection costs, number of leaves and last trace cost are absorbed in \(C^m\).
Using \(\|\cdot\|_{1,1}\) everywhere gives the second line of (1).

### Splitting the four difference maps

Use \(B=UAV\) from [C1992, equations (7)–(9)](../claims/Yin_C_A1992_v1.md#construction-and-preservation-of-rank).
The middle matrix over \(\mathbb Z H\) has entrywise content one with coefficient functionals \(l_{ab}\) as in (7) there.
For either sign write its summands in entry \(a,b\) as
\[
           \sigma_r\sigma_s A^\epsilon_{ab}(g)\,
                       u^\epsilon_{ar}g v^\epsilon_{bs}.
\]
For \(+\) use \(A,u,v,l\).
For \(-\) use \(A^*,v^{-1},u^{-1}\) and \(l^-_{ab}(g)=l_{ba}(g^{-1})\), with letter inverses taken index by index.
Thus \(\sum_g l^\epsilon_{ab}(g)A^\epsilon_{ab}(g)=1\) for both signs.

Fix \(\epsilon,\delta\), suppress them in \(\partial\) and write \(\mathcal L,\mathcal R_1\) for left multiplication by \(B_\epsilon\) and right multiplication by \(B_\delta\).
The degree counts the letters \(u_{ar}^{\pm1},v_{bs}^{\pm1}\) in reduced form relative to \(H\).
Let \(L_0,R_0\) be the respective parts raising degree by two, hence keeping precisely the terms with no cancellation.
They commute by taking highest degree in associativity.
Set
\[
 \partial_0(X,Y)=R_0X-L_0Y,\qquad
 J(T,c)=(\mathcal L T+cI,\mathcal R_1 T+cI).
\]
Omit the scalar coordinate for different signs.
Define \(J_0\) by using \(L_0,R_0\) in place of the exact multiplications.
Then \(\partial J=0\).
We construct maps \(h,s_0\) with
\[
                        h\partial_0+J_0s_0=I                         \tag{4}
\]
on pairs.

Use \(M=1\) over an arbitrary coefficient ring.
For the localized choice take \(M\) the largest power of the chosen base \(2\) or \(3\) at most \(k/3\), so \(M>k/9\).
Choose three disjoint sets \(S_0,S_1,S_2\) of \(M\) indices each.
As in [C1992, prefix and suffix extraction](../claims/Yin_C_A1992_v1.md#removing-a-prefix-or-suffix), put
\[
\begin{split}
 (D_L Z)_{bc}(w)&=\frac1{M^2}\sum_{r,s,g}\sigma_r\sigma_s
       l^\epsilon_{1b}(g) Z_{1c}(u^\epsilon_{1r} g v^\epsilon_{bs} w),\\
 (D_R Z)_{ca}(w)&=\frac1{M^2}\sum_{r,s,g}\sigma_r\sigma_s
       l^\delta_{a1}(g) Z_{c1}(w u^\delta_{ar} g v^\delta_{1s}).
\end{split}
\]
For \(D_L\) use \(r\in S_0\) and \(s\in S_0\), switching the entire \(s\)-set to \(S_1\) if \(w\) starts with \((v^\epsilon_{bs'})^{-1}\) for some \(s'\in S_0\).
For \(D_R\) use \(s\in S_0\) and \(r\in S_2\), switching the entire \(r\)-set to \(S_1\) if \(w\) ends with \((u^\delta_{ar'})^{-1}\) for some \(r'\in S_2\).
All sampled concatenations are reduced at the join.
Unique reading of the letters and the coefficient identities give
\(D_L L_0=D_R R_0=I\).

For pairs of degree zero with equal signs use [the degree zero identity in C1992](../claims/Yin_C_A1992_v1.md#degree-zero) with the signed data and both averaging sets \(S_0\).
For different signs the two ordered pairs of signed letter types are disjoint.
Hence on this degree \(D_L R_0=D_R L_0=0\), and (4) holds with \(s_0=0\) and \(hZ=(D_R Z,-D_L Z)\).
Set \(h=0\) on outputs of degree less than two.

### The overlap for opposite signs

On pairs of degree \(d\ge 1\) take \(s_0(X,Y)=(D_L X,0)\), omitting the scalar when appropriate.
Ordinarily \(D_L R_0 X=R_0 D_L X\).
At \(d=1\) the second letter after appending a suffix has type \(u^\delta\), never \(v^\epsilon\).
At \(d\ge2\) an uncancelled suffix leaves the first two letters untouched.
If they match the prefix, its removal leaves the suffix restriction unchanged whenever the remainder is nonempty, and appending the suffix preserves the choice of prefix indices.
For an empty remainder the same holds with equal signs.
The only exception to analyze is \(d=2,\ \delta=-\epsilon\) with empty remainder, since \(u^\delta_{ar}=(v^\epsilon_{ar})^{-1}\).

In that case define \(D_L^{(j)}\) using \(s\in S_j\), \(j=0,1\), only at the empty remainder or at words beginning with \(u^\delta_{ar}\) with \(r\in S_2\).
Both choices are admissible there.
Let \(\Delta X\) be the constant matrix supported at the identity with value
\[
                  (D_L^{(1)}X)(e)-(D_L^{(0)}X)(e).
\]
On matrices of degree two let \(P_0\) select in row \(b\) the words beginning with \(u^\delta_{br}\), \(r\in S_0\).
Let \(P_2\) select the words beginning with any \(u^\delta_{ar}\), \(r\in S_2\), with no row restriction.
We claim
\[
\begin{split}
      D_L R_0 X-R_0 D_L X &=P_0 R_0\Delta X,\\
      P_2(D_L^{(1)}-D_L^{(0)})(R_0X-L_0Y)&=P_2 R_0\Delta X.
\end{split}                                                        \tag{5}
\]
For the first identity an empty remainder uses \(S_0\) before appending.
After appending, precisely the positions selected by \(P_0\) use \(S_1\).
Every prefix sampled there with \(S_1\) admits that suffix, giving the indicated difference.
For the second identity each extraction on \(L_0Y\) gives \(Y\) on the selected positions.
On \(R_0 X\), a nonidentity \(H\)-remainder would precede the appended letters and hence be excluded by \(P_2\).
For the empty remainder both sets admit every selected suffix.
This proves (5).

Put
\[
       E=P_0 R_0 D_R P_2 (D_L^{(1)}-D_L^{(0)})
\]
on degree four outputs in this opposite-sign case and put \(E=0\) in all other cases.
Since \(D_R\) samples the first suffix index in \(S_2\) at the empty word,
\(D_R P_2 R_0\Delta X=\Delta X\).
For \(Z=\partial_0(X,Y)\), \(d\ge1\), it follows that
\[
   Y'=-D_L Z+EZ=Y-R_0 D_L X,\qquad
   X'=D_R(Z+L_0 Y')=X-L_0 D_L X .
\]
Indeed \(Z+L_0 Y'=R_0(X-L_0 D_L X)\) by \(L_0R_0=R_0L_0\).
Taking \(hZ=(X',Y')\) proves (4).

### Restoring all cancellations

As in [C1992](../claims/Yin_C_A1992_v1.md#exact-equations-with-all-cancellations), set
\[
    T_*=h\partial+Js_0=I+K_0,\qquad
    K_0=h(\partial-\partial_0)+(J-J_0)s_0.
\]
The scalar coordinate contributes nothing to \(J-J_0\).
Since \(h\) and the matrix component of \(s_0\) lower degree by two, \(K_0\) lowers degree by at least two.
The series for \((I+K_0)^{-1}\) is finite on every input and preserves \(\operatorname{im}J\), because \(T_*J=Js_0J\).
Consequently
\[
       H_{\epsilon\delta}=T_*^{-1}h,\qquad
       I-H_{\epsilon\delta}\partial=T_*^{-1}Js_0
\]
give (2) and \(\partial H_{\epsilon\delta}\partial=\partial\).
This proves the asserted splitting, with only powers of \(M\) in denominators.

For clarity, the [bounds of C1992](../claims/Yin_C_A1992_v1.md#decay) apply here also to \(s=1\) and to the increasing weight.
Each sampled prefix or suffix has uniformly bounded length and hence changes either weight by a bounded factor.
Each extraction has \(O(M^2)\) terms per output with uniformly bounded reuse of each sampled entry, by unique reading.
Hölder's inequality, or direct summation for \(s=1\), gives \(O(k^{-2/s})\) for each extraction when \(M>k/9\).
This includes the restricted extractions in (5) and the degree zero formulas of C1992.
The maps \(L_0,R_0\) have norms \(O(k^{2/s})\) by the same reading and the \(O(k^2)\) choices for each input.
Thus \(E,h\) and the matrix component of \(s_0\) all have norms \(O(k^{-2/s})\).
In a multiplication the first letter sum applied must cancel for any lower term.
Its cancelling part has norm \(O(k^{1-1/s})\) by disjoint input restrictions and at most \(k\) contributions per output.
The other letter sum has norm \(O(k^{1/s})\), using its disjoint uncancelled outputs and \(1-1/s\le1/s\).
The middle matrix has bounded norm on each space.
Hence each multiplication error is \(O(k)\) and \(\|K_0\|=O(k^{1-2/s})\).
For sufficiently large even \(k\) the inverse series has norm at most two simultaneously in all the indicated norms and sign pairs for both bases.
This proves (3), since \(\|\partial\|=O(k^{2/s})\).

### The group labels, boundedness and positivity

For base two replace the trace if necessary by
\[
             x\longmapsto
             \tfrac12\big(\varphi(x)+\overline{\varphi(x^*)}\big).
\]
Reversing the circle and taking adjoints preserves the estimates, with the marked position correspondingly reversed.
This gives the Hermitian trace without changing the coefficient ring \(\mathbb Z[1/2]\) on integral inputs.

Write \(a=Ck^{-2}\) with \(C\) as in (1).
On the complex algebra \(\mathcal S\) use the seminorm given by the infimum over representations as sums of words \(X_0 z_{\epsilon_1}X_1\cdots z_{\epsilon_m}X_m\) of the sum of their costs
\(a^m\prod_{i=0}^m\|X_i\|_{1,1}\).
Concatenation and reversal give submultiplicativity and invariance under the involution.
Cyclically joining the two end coefficients in (1) shows that the Hermitian trace is bounded by this seminorm, also for \(m=0\).
It therefore descends to the quotient by the zero seminorm ideal and extends to its Banach \(*\)-algebra completion \(\mathcal B\).

Take the corner with unit \(\pi=E_{11}\) and write \(\tau\) for the restricted trace.
The elements \(g\pi\) are unitaries of norm one since they and their inverses have norm at most one and \(\tau(\pi)=1\).
Here \(\|\pi\|=\|\tau\|=1\), and \(\tau((g\pi)(h\pi))=\mathbf1_{\{gh=e\}}\).
This embeds the group ring by the same coefficient pairing as before.
The map \(x\mapsto(E_{1i}xE_{j1})_{ij}\) is multiplicative since \(\sum_j E_{j1}E_{1j}=I\).
In particular \(z_+\) and \(z_-\) give actual mutually adjoint matrices over \(\pi\mathcal B\pi\) inverting \(B\) and \(B^*\), with each entry of norm at most \(a\).
For any \(x\) the sum of \(\tau(E_{1i}xE_{i1})\) over \(i\) equals \(\varphi(x)\) by cyclicity.
The same matrix-unit argument works in the purely algebraic case.
One can even use the positive group-ring matrix \(B^*B\) at unchanged regular rank and size since its regular kernel equals that of \(B\).
It has selfadjoint inverse \(z_+ z_-\) in the complex extension.
The estimate for words in this inverse follows by inserting \(I\) between the two symbols in (1).

If \(\tau\) were positive on squares \(x^*x\), then for every inverse entry \(y\) Bessel's inequality against the orthonormal labels in the trace inner product would give
\[
              \sum_g |\tau((g^{-1}\pi)y)|^2\le\tau(y^*y).
\]
This follows already by subtracting the finite orthogonal expansion from \(y\) and applying positivity to the resulting square.
Taking these coefficients in \(Bz_+=I\) would yield square-summable preimages of every identity basis column under regular convolution by \(B\).
Translation would give dense range and full regular rank.
Multiplication in the extension does not assert coefficientwise convolution of two infinite series.
For instance such a rule for each \(y^*y\) at the identity would itself force the same square summability.

### Consequence for the least rational size

The [least-size argument in C1992](../claims/Yin_C_A1992_v1.md#consequences-and-the-unresolved-step) applies unchanged.
If [A0001](../tasks/Yin_T_A0001_v1.md#contract) fails, there is a rational failure of least sum of row and column counts over torsion-free groups, necessarily square with nullity in \((0,1)\).
For any prescribed \(p,R\) as above, passing to \(B\) or \(B^*B\) preserves torsion-freeness of the ambient group, this size and the fractional regular rank.
Without the torsion-free hypothesis the construction applies unconditionally to \(1+h\) for an involution \(h\ne e\), of regular rank \(1/2\).
Consequently adding arbitrary inverse words, adjoints, cyclicity and the bounds (1) cannot on its own exclude a least-size failure.
The unresolved issue is how to obtain a condition such as positivity from hypotheses specific to the original problem.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:20 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic traces on all inverse and adjoint words, all coefficient rings and estimates in (1), the Banach algebra, positivity and the least-size consequence. |
| argument | [Argument](#argument) | Entire proof including compatibility of reductions, opposite signs and (5), bounds, matrix units, the endpoint and comparison with a prescribed fractional rank. |
| dependency | [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Prescribed-rank integral construction, the degree zero formulas for matching signs, extraction and norm estimates as adapted here, and the least-size implication. |

### Decision reviewed-cyclic-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:24 |
| status | proved |
| reason | I accept the algebraic and weighted extensions. Positivity or convolution at the identity of each inverse entry against its adjoint would force square summability. Neither condition follows here from cyclicity and the single-variable estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic traces on all inverse and adjoint words, all coefficient rings and estimates in (1), the Banach algebra, positivity and the least-size consequence. |
| argument | [Argument](#argument) | Entire proof including compatibility of reductions, opposite signs and (5), bounds, matrix units, the endpoint and comparison with a prescribed fractional rank. |
| dependency | [C1992](Yin_C_A1992_v1.md#decision-reviewed-formal-inverses) | Prescribed-rank integral construction, the degree zero formulas for matching signs, extraction and norm estimates as adapted here, and the least-size implication. |
| review | [R1964](../audits/reviews/Yin_R_A1964_v1.md#finding) | Independent review of the full construction with both signs, uniform norms, the Banach corner, least size and the separate positivity implication. |
