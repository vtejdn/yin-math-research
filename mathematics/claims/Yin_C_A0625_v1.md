---
author: Yin
---

# Combining cyclic coefficient stages with a tower of ordered quotients

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
The [cyclic stage argument of C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power) works when one can choose a rational direction separately for each matrix under test.
An outer ordered quotient may require infinitely many such tests on the inner ring.
We take a limit of normalized counts on a countable division subring.
This yields one weight for all inner tests and leaves the required determinant values unchanged.

## Statement

Take a group extension
\[
            1\longrightarrow K\longrightarrow G
                       \xrightarrow{\pi} B\longrightarrow1
\]
with \(K\) torsion-free abelian and \(B\) bi-ordered.
Use the conventions of [C624](Yin_C_A0624_v1.md#statement) for the action, left convolution, regular trace summed on matrix diagonals, logarithmic determinants and the ordered series on \(B\).
In particular, at a convex jump \(N_0<H_0\) of \(B\), put
\[
 \chi_0:H_0\longrightarrow\Lambda=H_0/N_0\subseteq\mathbb R,\qquad
 J_0=\{b\in N_B(H_0):b\text{ induces the identity on }\Lambda\}.
\]
Allow the following alternative at this jump.

Choose a convex subgroup \(W\) of \(B\) containing \(H_0\) such that
\[
     \text{for every finitely generated }\Delta\le W,\quad
      \operatorname{Hom}(\chi_0(\Delta\cap H_0),\mathbb Z)
                         \text{ separates points}.                   \tag{1}
\]
Put \(\Gamma=J_0/H_0\), \(\Pi=(W\cap J_0)/H_0\).
Require an increasing family of convex subgroups of \(\Gamma\) indexed by an ordinal interval from \(0\) to \(\lambda\), with
\[
 \begin{split}
   \Gamma_0&=\Pi,\qquad \Gamma_\lambda=\Gamma,\\
   \Gamma_\alpha&=\bigcup_{\beta<\alpha}\Gamma_\beta
                                 &&(0<\alpha\le\lambda\text{ a limit}),\\
   \Gamma_\alpha&\trianglelefteq\Gamma_{\alpha+1}
                                 &&(\alpha<\lambda).
 \end{split}                                                         \tag{2}
\]
In each \(\Gamma_{\alpha+1}/\Gamma_\alpha\) assume that the convex subgroups of **each finitely generated subgroup** are well ordered by inclusion, for the induced order.
This is [C623 v2 (1)](Yin_C_A0623_v2.md#statement) applied separately to the successive quotients.
In particular abelian factors are allowed.
The starting subgroup need not be normal in the entire group and has no further order restriction.

Keep all other jump alternatives of C624, including the provisions for finitely generated subgroups and equivariant quotients of \(K\).
In a countable comparison one may impose (1)–(2) separately for each \(P\) of [C624 (4)](Yin_C_A0624_v1.md#a-weight-and-a-finite-list-independent-of-the-direction), replacing \(J_0\) in the definitions of \(\Gamma,\Pi\) by \(\pi(J_{[P]})\).
Then
\[
 \begin{split}
            \ell_G(A)&\ge\ell_K(c(A)),\\
       \mathcal P_G(T)&\ge\ell_K(c(A))
                      \ge\sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\ge0.  \tag{3}
 \end{split}
\]
The first bound is for any full square matrix \(A\) over the finite crossed sums \(\mathbb C(K)*B\), with \(c(A)\) the first determinant coefficient.
The second is for an integral rectangular matrix \(T\) over the group ring of positive rank \(r\), any full submatrix \(A\) of size \(r\) and the [residue ranks of C567](Yin_C_A0567_v1.md#statement).
Nonnegativity of the omitted-zero logarithm includes rank zero and holds on every finite extension of \(G\).

The example below needs both parts of the criterion for its indicated order.
No assertion is made for unrestricted bi-ordered quotients with arbitrary actions.

## Argument

### Fixing the comparisons

Work first in a countable comparison.
Write \(H=\pi^{-1}H_0,\ F=D_{\mathbb C}(H),\ E=\mathbb C(K)\).
Fix the finite data of [C624 through (6)](Yin_C_A0624_v1.md#testing-one-power) for one jump, one transported sum and one simple class \(P\) of positive ratio in that sum.
In particular fix its finite lattice \(L\le\Lambda\) and its primitive direction \(\psi:L\to\mathbb Z\).
Write
\[
           J_*=J_{[P]},\quad U=\pi(J_*),\quad
           \Gamma=U/H_0=J_*/H,\quad \Pi=(W\cap U)/H_0 .
\]
Under the general hypothesis intersect the tower (2) with this \(\Gamma\).
Normality at each step and unions at limits are preserved.
Each new successive quotient is an ordered subgroup of the old one, so satisfies the same local order hypothesis.
In the more precise countable version use the given tower directly.
Choose representatives in \(J_*\) for the right series on \(\Gamma\).

For every extension \(\varphi:\Lambda\to\mathbb Q\) of \(\psi\) let \(v_\varphi\) be a normalized \(J_*\)-invariant weight of [C624 (4)](Yin_C_A0624_v1.md#a-weight-and-a-finite-list-independent-of-the-direction).
Write \(S'_\varphi\subset F\) for the ring there.
We use its invariance under \(J_*\) and the inclusion \(H\subseteq (S'_\varphi)^\times\).
By [C624 (5)–(7)](Yin_C_A0624_v1.md#testing-one-power) there are two fixed real numbers \(w_P,w_Q\) and, for each integer \(m\ge1\), one fixed full finite matrix \(D_m\) with entries in \(S'_\varphi((\Gamma))\) for every such choice, with
\[
        \widehat v_\varphi(\operatorname{Det}D_m)
                                    = w_P+m(w_Q-w_P).                \tag{4}
\]
The hat denotes application to the first coefficient in the crossed series, also on the Dieudonné determinant.
None of the calculations giving (4) or the support control in C624 uses its condition on the hull.
For each entry the support after expansion over \(B\) with coefficients in \(E\) lies in a finite union of sets
\[
                              P_1^* b\ \cap\ U,                      \tag{5}
\]
where \(b\in B\) and \(P_1^*\) is the monoid generated by a finite set \(P_1\) of strictly positive elements of \(B\).
The right series have this expansion by [C624](Yin_C_A0624_v1.md#supports-before-grouping-into-sites).

### A convergent sequence of weights

For any fixed \(x\in F^\times\), the values \(v_\varphi(x)\) are bounded uniformly in these choices.
Indeed choose a finite lattice \(L'\) containing \(L\) on which \(x\) has its finite signed divisor.
The weights on simple classes there are nonnegative, with
\[
                    v_{\varphi,L'}(\operatorname{Ind}_L^{L'}P)
                              = v_{\varphi,L}(P)=1 .                 \tag{6}
\]
This follows from compatibility with induction of the normalized restriction in [C572 (5)](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup), also after summing and normalizing the translates.
By [C572 (6)](Yin_C_A0572_v1.md#which-classes-the-weight-detects) every detected class is an \(H\)-translate of a constituent of that induction.
For the translated weights this uses precisely that \(J_*\) preserves the \(H\)-orbit of \(P\).
The weight is \(H\)-invariant on these classes, so each value on a simple class is at most one by (6).
The sum of the absolute multiplicities of the signed divisor bounds \(|v_\varphi(x)|\).

Exhaust \(W\) by an increasing sequence of finitely generated subgroups \(\Delta_i\).
By (1) choose extensions \(\varphi_i\) for which
\[
                   \varphi_i(\chi_0(\Delta_i\cap H_0))
                               \text{ is cyclic, possibly zero}.    \tag{7}
\]
This is exactly the [finite dimensional separation in C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power).
Take a countable division subring \(F_0\subset F\) containing \(H\) and all the coefficients of all entries of the \(D_m\) on \(\Gamma\), stable under conjugation by \(J_*\).
It exists by starting with the countably many elements listed, adjoining their \(J_*\)-translates and closing under the field operations in the division ring.
Write \(v_i=v_{\varphi_i},\ S_i=S'_{\varphi_i}\).
On \(F_0^\times\) pass to a subsequence along which all \(v_i\) converge, indexing by the original increasing indices.
Indeed successively take convergent subsequences for the enumerated elements by boundedness, then take the diagonal.
Put
\[
                  v(x)=\lim_i v_i(x),\qquad S_0=F_0\cap\bigcap_i S_i ,
\]
using just this subsequence in the intersection.
The limit is an additive-valued homomorphism, invariant under \(J_*\), vanishing on \(H\).
The subring \(S_0\) is invariant too and contains \(H\) in its units.
We make no discreteness or principal ideal assertion for this intersection or this limit.

For any ordered subgroup \(Y\le\Gamma\), use the crossed division ring \(\mathcal E_Y=F_0((Y))\) with the chosen lifts.
The factors belong to \(H\).
Let \(\nu_Y\) denote the first coefficient value for \(v\), also applied to determinants, and use \(\nu_{Y,i}\) for \(v_i\).
These are well defined homomorphisms by invariance and vanishing on factors.
For every fixed full matrix over \(\mathcal E_Y\),
\[
                             \nu_Y(D)=\lim_i\nu_{Y,i}(D).            \tag{8}
\]
In fact its Gaussian pivots can be taken once and have fixed first coefficients in \(F_0\).
Every \(D_m\) is full over \(\mathcal E_\Gamma\) by elimination over this division subring.
Thus (4) still holds with \(\nu_\Gamma\) on the left.

### Positivity over the starting subgroup

For a convex \(Y\le\Gamma\), let \(R_Y\) consist of those series in \(S_0((Y))\) whose full supports have the bound (5), allowing finite unions.
This is a unital subring of \(\mathcal E_Y\).
For a product, move the first right translate past the second alphabet by conjugation and combine the two finite positive alphabets.
Sums require only finite unions.
Every lift in \(J_*\) with degree in \(Y\) and its inverse are in \(R_Y\), since their full supports are singletons and their coefficients are elements of \(H\).
Conjugation by a lift of a normalizer of \(Y\) in \(\Gamma\) preserves the ring, by invariance of \(S_0\) and conjugation of the alphabets.

We prove
\[
              \nu_Y(D)\ge0\qquad
       (D\text{ square over }R_Y\text{ and full over }\mathcal E_Y)   \tag{9}
\]
first for \(Y=\Pi\).
All the full supports of this \(D\) lie in \(W\cap U\).
For the sets in (5) intersected with \(W\), follow the words from \(bW\) to \(W\) in \(B/W\).
The [finite itinerary calculation of C624](Yin_C_A0624_v1.md#supports-before-grouping-into-sites) uses only convexity of \(W\) and the given endpoints.
It gives a finitely generated subgroup of \(W\) containing all these supports.
Thus they lie in \(\Delta_i\cap U\) for all sufficiently large \(i\) of the subsequence.

Fix any such \(i\) and use as outer group the image of \(\Delta_i\cap U\) in \(U/H_0\), choosing lifts in \(J_*\) with \(B\)-degrees in \(\Delta_i\cap U\).
In the notation of [C624 (3)](Yin_C_A0624_v1.md#one-coefficient-stage) for \(\varphi_i\), take the cyclic stage generated by \(\mathbb Z\) and the group in (7).
All factors of the chosen lifts have degrees at this stage.
After removing each lift, the coefficient has full support in \(\Delta_i\cap H_0\), hence belongs to the stage division ring by C624 (3).
It is in \(S_i\) since the change of lifts uses elements of \(H\).
The [discrete calculation in C624](Yin_C_A0624_v1.md#a-discrete-coefficient-calculation) applies exactly as in the [proof for a single power](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power).
Here fullness passes to the new division subring of definition inside \(F((\Gamma))\), since the matrix is already invertible over \(\mathcal E_\Pi\).
The first coefficient value agrees with the original one by elimination and vanishing on changes of lifts.
This proves \(\nu_{\Pi,i}(D)\ge0\).
Now (8) proves (9) at \(\Pi\).
The starting index for this argument can depend on \(D\).
The weight in (9) is the same for all these matrices.

### Passing through the tower

The support on \(\Gamma\) of each series in \(R_Y\) has all three properties of [C622 (1)–(2)](Yin_C_A0622_v1.md#statement).
Indeed each nonzero coefficient contributes at least one full degree at its site and no other coefficient contributes at that site.
For each set (5), the occupied sites are among those reached from \(bH_0\) by words in \(P_1^*\), ending at \(H_0\gamma\) for \(\gamma\in\Gamma\).
This is the action of \(B\) on the left and \(\Gamma\) on the right on \(B/H_0\) of C622.
The right action is by order automorphisms since \(U\) normalizes \(H_0\) and the order on \(B\) is bi-invariant.
Left multiplication by a positive element cannot decrease a site, and the map \(\gamma\mapsto x\gamma\) is strictly increasing at every site by the order on \(U/H_0\).

Suppose (9) holds at \(Y=\Gamma_\alpha\) and put \(Z=\Gamma_{\alpha+1}\).
Regroup \(\mathcal E_Z\) by the ordered quotient \(Z/Y\), using lifts in \(J_*\) and coefficient division ring \(\mathcal E_Y\).
The cosets are convex, so well-ordered supports give well-ordered outer and inner supports, and conversely.
Multiplication agrees by finite convolution at each degree, as in [C623 v2](Yin_C_A0623_v2.md#one-step-of-the-descent).
An element of \(R_Z\) has all its new coefficients in \(R_Y\).
Indeed the coefficient at one coset restricts its full support and then translates by the inverse of one lift.
Both operations preserve a bound of type (5).
The new action preserves \(R_Y\) and \(\nu_Y\), and every factor of the new lifts is a unit of \(R_Y\) by the preceding construction.
The first coefficient value in the two successive orders equals \(\nu_Z\), since the first occupied outer coset contains the first degree, and extracting its lift costs zero.

The support conditions needed in [C623 v2 (3)](Yin_C_A0623_v2.md#statement) hold on \(Z/Y\).
A convex jump there lifts to a convex jump in \(Z\), hence in \(\Gamma\) by convexity of \(Z\).
Its projected degrees in any coset are the same as those obtained before grouping, with the corresponding ordered identification of the real quotients.
Finiteness below is preserved under such identification by cofinality.
A nested sequence of convex cosets in \(Z/Y\) likewise lifts to nested convex cosets in \(\Gamma\), and the intersections with the outer support are the images of the original intersections.
They therefore stabilize.
Apply C623 v2 with \(S=R_Y,\ F=\mathcal E_Y\), weight \(\nu_Y\), matrix hypothesis (9) and the given local order hypothesis on \(Z/Y\).
This proves (9) for \(Z\).

At a nonzero limit index the claim already holds if the union was attained earlier.
Otherwise put \(Z=\Gamma_\alpha\).
It is the union of proper convex subgroups.
The second support property of C622 applied to \(Z\) and the identity coset puts the support on \(\Gamma\) of each entry in one proper convex subgroup of \(Z\).
Each such subgroup lies in some earlier \(\Gamma_\beta\), since one can choose an element outside it in the union and convex subgroups form a chain.
Take the largest of the finitely many indices needed.
The matrix belongs to that earlier ring and is full over the corresponding division subring, with the same value.
This gives (9) at the limit.

Induction proves (9) at \(\Gamma\).
In particular \(D_m\) is over \(R_\Gamma\) by (4)–(5) and the definition of \(S_0\).
Hence \(w_P+m(w_Q-w_P)\ge0\) for all \(m\ge1\).
We obtain \(w_Q-w_P\ge0\), as required.
The [orbit sum and final passage of C624](Yin_C_A0624_v1.md#choosing-the-direction-after-the-power) give (3).

For the general hypothesis the inheritance needed in this last passage is as follows.
On restriction to a subgroup of \(B\) use the intersection with \(W\) at the restricted jump.
The new jump is obtained by intersection and its new stabilizer lies in the original \(J_0\), as explained in C624 using [C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel).
The new jump quotient is identified with a subgroup of the old one by restricting \(\chi_0\).
Then (1) follows by restriction and the new starting subgroup is exactly the intersection of the new right group with \(\Pi\).
The tower restricts as in the first paragraph of the argument.
Thus the same reductions to countable comparisons, equivariant quotients of the kernel, residue estimates and finite extensions apply.

### A central extension and a shift

Put \(D_*=\mathbb Z[1/2]\) and take two copies \(X,Y\) of \(\bigoplus_{\mathbb Z}\mathbb Z\), with bases \(x_i,y_i\).
Use the bilinear pairing \(\omega:X\times Y\to D_*\) with
\[
                            \omega(x_i,y_j)=2^{i-j}.
\]
On \(X\times Y\times D_*\) use the product
\[
          (a,b,c)(a',b',c')=(a+a',b+b',c+c'+\omega(a,b')).
\]
Bilinearity gives associativity, the zero triple is the identity and the inverse is \((-a,-b,-c+\omega(a,b))\).
Call the group \(V\), and write \(z_c\) for the central element \((0,0,c)\).
Shifting both basis indices up by one and fixing the third coordinate preserves the pairing.
Let \(t\) act by this shift, let \(F_2\) be free of rank two and take
\[
                          B=(V\rtimes\langle t\rangle)\times F_2 .
\]
This group is finitely generated.
Indeed \(x_0,y_0,t\) generate the first factor since all basis elements are then present and
\[
                    x_i y_j x_i^{-1}y_j^{-1}=z_{2^{i-j}}
\]
gives the entire central copy of \(D_*\).

Order first by the exponent of \(t\), then by the vector in \(X\oplus Y\) lexicographically by increasing index, with \(X\) first at a tie, then by a Magnus order of \(F_2\) as in [C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer), and finally by the central coordinate in \(D_*\).
These specifications compare elements with the identity.
Indeed the order on \((X\oplus Y)\rtimes\langle t\rangle\) is bi-invariant by shift invariance.
The remaining kernel is \(F_2\times D_*\) and conjugation preserves the given order there, since \(D_*\) is central and the action on \(F_2\) is inner.
This proves bi-invariance.
Every jump above the central copy of \(D_*\) has cyclic quotient, by the first nonzero vector coordinate, the exponent of \(t\) or the first differing Magnus coefficient as in C624.
For the vectors, positive elements with the same first coordinate position bound one another by integer multiples and elements with later first position are smaller than every positive element at that position.

At the bottom jump \(1<D_*\) we have \(H_0=D_*,\ J_0=B\).
Use \(W=F_2\times D_*\).
The projection of a finitely generated subgroup of \(W\) to \(D_*\) is cyclic, proving (1).
In \(\Gamma=B/D_*\) use the tower
\[
                   F_2\ \le\ F_2\times(X\oplus Y)\ \le\ \Gamma .
\]
Both steps are normal and convex with abelian quotients.
This gives (3) for every extension in the statement with this \(B\).

For comparison the whole hull condition of C624 fails for \(\Delta=B\), since \(D_*\) admits no nonzero integer character by divisibility by all powers of two.
The local order condition of C623 v2 fails for \(\Gamma\), already on \(F_2\) by the iterated commutators in C624.
Even \(\Gamma/F_2\) fails it.
This last group is finitely generated and the vectors supported on indices at least \(n\), with shift exponent zero, form an infinite strictly decreasing sequence of convex subgroups as \(n\) increases.
Thus the two abelian layers in this tower cannot be treated as a single factor by that condition.

For an action let \(C=\langle z_1\rangle,\ K=\mathbb Z^{(B/C)}\) with the left permutation action and \(G=K\rtimes B\).
The positive class of \(1-2z_1\) at the lattice generated by \(z_1\) has weight \(\log 2\) by the [cyclic computation of C623 v2](Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order).
Every element of the copy of \(B\) commutes with \(z_1\) and preserves the coefficient field.
Thus \(J_*/H=\Gamma\) for this class, and the same holds for the weight stabilizer of C572 since the simple at the initial cyclic stage is the class itself.
The vector \(e_C\) has period \(2^i\) under \(z_{2^{-i}}\).
By the [period argument of C624](Yin_C_A0624_v1.md#a-free-group-in-the-normalizer), any equivariant quotient satisfying the common period alternative at this jump identifies its image with that of \(e_{z_{1/2}C}\).
Consequently that alternative cannot give the separating quotients for this order.
These comparisons concern the stated hypotheses for this order only.

## Current assessment

[Selected decision](#decision-reviewed-ordered-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:05 |
| status | open |
| reason | The normalized divisor counts are bounded pointwise on the division ring. A diagonal limit gives one weight on the coefficients used for every power, and the restricted series rings pass the matrix inequality through successive ordered quotients. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions (1)–(2), both inequalities (3), the countable stabilizer variant, restriction, equivariant quotients and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (4)–(9), the limit on the countable division subring, the series subrings, tower induction and the example. |
| dependency | [C624](Yin_C_A0624_v1.md#one-coefficient-stage) | The cyclic stage and discrete calculation, the fixed list and power identity (4)–(6) there, support control (7), finite itineraries, choice of direction, final summation and the example. |
| dependency | [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Compatibility and the detection assertion (5)–(7) for the boundedness of normalized weights. |
| dependency | [C622](Yin_C_A0622_v1.md#statement) | All three support properties over the ordered right group. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#statement) | Matrix implication (3) applied at each successor, grouping of series and the cyclic Laurent class calculation. |
| dependency | [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Series conventions, actual division rings and residue ranks. |
| dependency | [C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Restricting the jump and its stabilizer, approximating the kernel and finite extensions. |
| support | [C620](Yin_C_A0620_v1.md#one-denominator-for-all-powers) | Finite determinant formula underlying (4) via C624. |
| support | [C621 v2](Yin_C_A0621_v2.md#the-need-for-a-condition-on-units) | The unit condition used inside C623 v2. |

### Decision reviewed-ordered-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-14T16:11 |
| status | proved |
| reason | Normalized simple class counts are bounded pointwise by the finite divisors. A single subsequential limit on the countable division subring gives positivity at the starting subgroup and retains the determinant values for all powers. The support properties allow passage through the tower. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditions (1)–(2), both inequalities (3), the countable stabilizer variant, restriction, equivariant quotients and finite extensions. |
| argument | [Argument](#argument) | Whole proof including (4)–(9), the limit on the countable division subring, the series subrings, tower induction and the example. |
| dependency | [C624](Yin_C_A0624_v1.md#one-coefficient-stage) | The cyclic stage and discrete calculation, the fixed list and power identity (4)–(6) there, support control (7), finite itineraries, choice of direction, final summation and the example. |
| dependency | [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Compatibility and the detection assertion (5)–(7) for the boundedness of normalized weights. |
| dependency | [C622](Yin_C_A0622_v1.md#statement) | All three support properties over the ordered right group. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#statement) | Matrix implication (3) applied at each successor, grouping of series and the cyclic Laurent class calculation. |
| dependency | [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Series conventions, actual division rings and residue ranks. |
| dependency | [C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Restricting the jump and its stabilizer, approximating the kernel and finite extensions. |
| support | [C620](Yin_C_A0620_v1.md#one-denominator-for-all-powers) | Finite determinant formula underlying (4) via C624. |
| support | [C621 v2](Yin_C_A0621_v2.md#the-need-for-a-condition-on-units) | The unit condition used inside C623 v2. |
| review | [Independent finding R576](../audits/reviews/Yin_R_A0576_v1.md#finding) | Whole proof of (1)–(9), including the common weight, restricted rings, induction at successors and limits, individual stabilizers, subgroups, equivariant quotients, finite extensions and the example for the indicated order. |
