---
author: Yin
---
# Right division and logarithmic bounds over an ordered quotient

Order only the quotient of a group and keep coefficients in an invariant division ring over the kernel.
Even with twisted multiplication, the intersections that control a sum of right fractions can be taken in the quotient.
The scalar leading term now contributes the logarithm of an operator on the kernel.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines the [finite division argument of C1423](Yin_C_A1423_v1.md#statement) with the [ordered coset comparison of C1425](Yin_C_A1425_v1.md#levels-and-ordered-cosets).
The algebraic argument does not require an involution.

## Statement

### Twisted coefficients

Let \(Q\) be a right-orderable group and \(B\) any division ring.
Use a [crossed product](../audits/literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions)
\[
            R=B*Q=\bigoplus_{s\in Q}B u_s,\qquad
            u_1=1,\quad u_s B u_s^{-1}=B,\quad
            u_su_tu_{st}^{-1}\in B^\times .
\]
The support of a polynomial in \(R\) consists of its nonzero labels in \(Q\).
Write \(R_J=B*J\) for the corresponding subring on a subgroup.
Here all these rings are domains.
Use \(D_J\) for the right fraction division ring whenever \(R_J\) is right Ore, including every amenable \(J\).
For a right order on \(Q\) use the left \(B\)-space \(E(Q)\) of series with terms in \(B u_s\) and reverse well-ordered support.
Only finite polynomials and the actions specified below are multiplied on the right of a series.
Write \(v\) for its largest label when nonzero.
Every nonzero polynomial \(p\) acts bijectively and takes largest labels by \(F_p(x)=\max_{s\in\operatorname{supp}p}x s\).

Use \(\mathcal V\) for finite sums of terms \(d u_t\) with \(d\in D_J\) for a right Ore \(R_J\) and \(t\in Q\).
Write \(U(V)\) for the union of the right cosets \(Jt\) used in a given presentation of \(V\in\mathcal V\).
Consider
\[
           S=\sum_i V_i p_i^{-1},\qquad V_i\in\mathcal V,\qquad
           0\ne p_i\in R_{H_i},\quad W_i=U(V_i)H_i.                 \tag{1}
\]
Assume that each \(W_i\cap W_j\) with \(i\ne j\) is contained in a finite union of right cosets of subgroups \(J\) with \(R_J\) right Ore.
For polynomial \(V_i\) written term by term it suffices that each \(R_{H_i\cap H_j}\) be right Ore.

Then \(S\) acts by zero in every right order or bijectively in every right order, with largest label given by a strictly increasing bijection in the latter case.
Testing \(1 S=0\) in one order distinguishes the alternatives.
A zero has a finite proof using ring identities in \(R\) and two-sided scalar inverse rules for nonzero polynomials.
In the nonzero case for each right order one has a finite identity by the same rules
\[
           S=a u_z+\sum_j q_j b_j^{-1} c_j^{-1},\qquad
           v(q_j)<F_{b_j}(F_{c_j}(z)),                              \tag{2}
\]
where \(a\in B^\times\) and all displayed polynomials \(q_j,b_j,c_j\) are nonzero.
The corresponding cut assertion (3) of [C1423](Yin_C_A1423_v1.md#the-finite-identity-for-a-cut) holds over \(R\).

### Affiliated evaluation

Let \(N\lhd G\), \(G/N=Q\), with \(B\subseteq U_N\) a unital division subring containing \(N\) and invariant under conjugation by \(G\).
Take the \(u_s\) to be group lifts, with \(u_1=1\).
Use the [summed regular trace and logarithmic convention of C1425](Yin_C_A1425_v1.md#statement).
Every nonzero polynomial of \(R\) is a unit in \(U_G\).
Thus the crossed product embeds there, and (1) evaluates to zero or an affiliated unit in agreement with its series action.

If \(B\subseteq\mathscr L_N\), every unit just obtained is a unit of \(\mathscr L_G\).
For \(p=\sum p_s u_s\ne0\) one has \(\ell_G(p)\ge\ell_N(p_{v(p)})\).
In (2) choose \(s_j,t_j\) by
\[
                      z s_j=F_{c_j}(z),\qquad
                      z s_j t_j=F_{b_j}(z s_j).
\]
Then
\[
 \ell_G(S)\ \ge\ \ell_N(a)+\sum_j
       \big(\ell_N((b_j)_{t_j})+\ell_N((c_j)_{s_j})
                         -\ell_G(b_j)-\ell_G(c_j)\big).             \tag{3}
\]
No order on \(N\) or splitting of the extension is needed.

## Argument

### Right actions and retractions

Each nonzero homogeneous term is a unit.
In a product of a series by a nonzero polynomial the unique contribution at the maximum is the product of the leading input term and the unique polynomial term giving that maximum there.
Right translation of the labels preserves the order.
Thus the [scalar proof of C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label) gives the domain property, the stated leading map and bijectivity.
For clarity, the inverse label is \(\min_{s\in\operatorname{supp}p} y s^{-1}\) at \(y\).
At that label the input coefficient can be chosen uniquely by multiplication on the left by an element of \(B\), since a nonzero homogeneous component generates its fibre as a left \(B\)-space.
The same leading cancellation works for any left \(B\)-linear map with a strictly increasing bijective leading map.
At a limit ordinal the residual lies below every preceding cancelled label by applying the leading rule to the corresponding tail of the partial solution, exactly as there.

For right Ore \(R_J\), common right multiples give the fraction action making \(E(Q)\) a right \(D_J\)-space.
Indeed clear common right denominators for sums and use \(b^{-1}c=u v^{-1}\) for \(c v=b u\), \(v\ne0\), for products.
The identity \(1 d=0\) forces \(d=0\) since any nonzero fraction acts bijectively.
Right Ore descends to subgroups by decomposing a nonzero common right multiple into right cosets of the smaller subgroup and multiplying a nonzero component on the right by the inverse of its representative.
Conjugation by homogeneous units also preserves this condition.
The [Følner argument for crossed products](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) gives it for amenable \(J\), using right \(B\)-dimensions for the map \((u,v)\mapsto a u-b v\).
In particular the polynomial specialization of the hypothesis follows by intersecting the left cosets through a common point \(y\), which gives \(y(H_i\cap H_j)\).

Use a finite list of the right Ore subgroups needed for the numerators and the intersection covers, closed under intersections and including the trivial subgroup.
Here the condition on a subgroup always refers to its crossed product.
On \(E(J)\) one has compatible right \(D_J\)-linear retractions \(P_J\) onto \(1 D_J\), identified with \(D_J\).
We give the details where twisting matters in [the proof of C1421](Yin_C_A1421_v1.md#relations-among-the-cosets).
Start with the identity on \(B\) and work up the finite list by inclusion.
For smaller members \(L<J\) prescribe on the sum of all \(E(L)u_t\), \(t\in J\),
\[
                               y u_t\longmapsto P_L(y)u_t.
\]
Partition each finite relation by exactly which cosets contain a point.
On a part through \(w\) the terms have form \(b u_w\), with \(b\in E(I)\) for the intersection \(I\) of the listed subgroups there.
Their old expressions use \(b u_w u_t^{-1}\) before \(u_t\).
The unit \(u_w u_t^{-1}\) belongs to \(R_L\), so compatibility and right linearity give \(P_I(b)u_w\) from every old expression.
The relation is respected by additivity on each part.
Right multiplication by any homogeneous term of degree \(s\) changes the representative to \(u_{ts}\) with a correcting coefficient in \(B\) before that representative.
Right \(B\)-linearity therefore gives right \(R_J\)-linearity.
Clearing common right denominators extends the map to the right \(D_J\)-span.
Extend over a right vector space complement and use the fact that \(1\) is fixed.

With the same prescription on finite unions of the listed cosets in \(Q\), this gives a right \(R\)-linear map \(P\) to \(\mathcal V\) fixing \(1 V\) as \(V\) for sums from this list.
All the equalities of projected expressions just used are finite fraction identities.
Indeed each relation uses only finitely many parts, the projected fractions on each part sum to zero in \(D_I\), and reassembly of a term takes place in its own \(D_L\) after undoing the representative.
Each such equality is witnessed by finitely many common multiples.
There is no assertion of a finite procedure for choosing a vector space complement.

### Cuts and leading terms

For a lower segment \(D\) put \(D p=\bigcup_{s\in\operatorname{supp}p} D s=F_p(D)\).
Apply the [finite division equations of C1423](Yin_C_A1423_v1.md#the-division-equations-above-the-cut) to \(\xi p=\eta\).
Their construction uses only the ordered labels.
In detail, start at \(F_p^{-1}(\operatorname{supp}\eta)\) and use the moves \(x\mapsto F_p^{-1}(x s)\le x\).
The largest exception argument places all of \(\operatorname{supp}\xi\) among the reachable points, since the homogeneous term at the maximum cannot vanish on its own.
The reverse well ordering and the finite partition by languages of words reaching \(D\) are unchanged.
If \(p_{I J}\) consists of the homogeneous terms taking a class \(I\) into \(J\) under those moves, the actual products give
\[
                        \sum_{I\ge J}\xi|_I\,p_{I J}=\eta|_{F_p(J)} .
\]
In particular the diagonal polynomial is nonzero and the equations determine each restriction uniquely starting at the highest class.
In a right Ore subgroup a quotient of two polynomials therefore has each interval restriction on input \(1\) represented by another fraction, using two cuts and subtraction if necessary.
This applies after a right translation too.
Thus interval restrictions of \(1 V\) with \(V\) from the list are fixed by projection followed by evaluation.
Moreover, if \(1 V\) is supported on a lower segment \(L\), we have the finite identity
\[
                        V=\sum_j q_j b_j^{-1},\qquad
                        \operatorname{supp}q_j\subseteq L b_j .
\]
Indeed restrict each term separately and use \(P\) to reassemble.
Move the representative into each fraction by conjugating the denominator.
The support test follows from the leading rule for the resulting single fraction.

If \(1 S\) is supported on \(D\), put \(\xi_i=(1 V_i)p_i^{-1}\) and write \(Y_i\) for its part outside \(D\).
Each \(\xi_i\) is supported on \(W_i\) by restriction of its equation to the left cosets of \(H_i\).
All restrictions of \(Y_i\) are in the domain of \(P\) by cancellation outside \(D\) and the intersection covers.
Apply \(P\) to the division equations above \(D\) and evaluate again on \(1\).
The right sides are unchanged because they are interval restrictions of \(1 V_i\) relative to a set containing its support.
The left sides use only classes outside \(D\) and right polynomial multiplication.
Uniqueness therefore gives \(1 P(Y_i)=Y_i\).
Now \(\sum_iP(Y_i)=0\), and replacing each \(V_i\) by \(V_i-P(Y_i)p_i\) makes its evaluation supported on \(D p_i\).
Using the preceding finite identity with \(L=D p_i\) proves
\[
                   S=\sum_j q_j b_j^{-1} c_j^{-1},\qquad
                   \operatorname{supp}q_j\subseteq (D c_j)b_j .       \tag{4}
\]
The right side keeps its support on input \(1\) in \(D\) for any right order making \(D\) a lower segment.
For the empty segment this is the finite zero proof, after dropping zero terms.

Otherwise, when \(1 S\ne0\), subtract its leading term as an extra summand and use the strict lower segment at its label to get (2).
For an arbitrary \(x\) the same works for \(u_x S\), since conjugating subgroup fractions by \(u_x\) and multiplying representatives preserves the hypotheses.
An identity \(1(u_x S)=0\) would give \(S=0\) by the finite zero proof.
As in [C1423](Yin_C_A1423_v1.md#leading-terms-and-changes-of-order), apply the resulting identity to \(\xi u_x^{-1}\) for \(v(\xi)=x\), then to \(u_yu_x^{-1}\) for \(y<x\).
This gives a strictly increasing leading map \(m(x)=v(u_x S)\) and local constancy of the largest label on input \(1\) under finite order comparisons.

To check surjectivity, the [cut argument of C1423](Yin_C_A1423_v1.md#an-increasing-leading-map-cannot-skip-a-label) applies exactly to these labels.
For the change of order comparing \(x g,x h\) instead of \(g,h\), **left** multiplication by \(u_x\) is an additive bijection on series between the corresponding ordered supports and intertwines the right actions.
It need not be left \(B\)-linear.
This also gives the countable reduction there on each left coset of the subgroup generated by the finitely many polynomial labels and representatives, keeping the whole coefficient ring \(B\).
The leading label at \(1\) takes finitely many values on the space of orders of that countable subgroup by local constancy and diagonal extraction.
For a missed label the complementary segments below and above its preimage cut are therefore nonempty.
The cofinal and coinitial orders at that cut refine the same strict comparisons of translated initial segments.
By (4) the two resulting leading labels translate the initial segment to the same set, giving the contradiction there.
The leading cancellation argument now proves bijectivity.

### Operator comparison

In the affiliated setting multiplication gives a homomorphism of \(R\) into \(U_G\) since the chosen lifts implement the conjugations and twisting in \(B\).
Use [C1425, (5)](Yin_C_A1425_v1.md#levels-and-ordered-cosets) with \(K=N\) and levels in \(Q\).
Its scalar case gives full rank for every nonzero polynomial by using its largest label, since the corresponding coefficient is a unit.
This proves the embedding and permits all finite inverse identities in \(U_G\).
If \(B\subseteq\mathscr L_N\), each nonzero coefficient is a logarithmic unit since its inverse is also in \(B\).
The same scalar comparison proves the stated logarithmic bound for polynomials, giving logarithmic units by the [inverse criterion](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).

For (2) form the square matrix of [C1423](Yin_C_A1423_v1.md#evaluation-and-logarithmic-cost) with diagonal blocks
\[
                        \begin{pmatrix}b_j&-1\\0&c_j\end{pmatrix},
\]
last column blocks \((0,-1)^t\), last row blocks \((q_j,0)\), and final entry \(a u_z\).
Its last Schur complement is \(S\).
Assign row levels \(z s_j,z\), column levels \(z s_j t_j,z s_j\) and final levels \(1,z\), in each case multiplying on the right by the site label in \(Q\).
These comparisons depend only on the quotient.
By (2) the blocks \(q_j\) go strictly below, and only the indicated homogeneous terms survive on the diagonal.
Thus the equal-level matrix is upper triangular with unit diagonal entries in the sense that each is invertible.
By (5) of C1425 the original matrix has full rank as well.
Block elimination gives the unit assertion for \(S\).

Under the logarithmic hypothesis the retained matrix has ordinary logarithm equal to the sum of those of the diagonal terms, by [multiplicativity and elementary shears](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Group lifts have logarithm zero.
The equal-rank comparison in C1425 and elimination of the original diagonal blocks therefore give (3).
All terms of \(S\) already lie in the logarithmic ring, so its inverse belongs to that ring too.

## Current assessment

[Selected decision](#decision-reviewed-division-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:04 |
| status | open |
| reason | The extension to twisted division coefficients and its analytic evaluation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite identities, leading and cut alternatives over a division crossed product and affiliated rank and logarithmic conclusions over a right-orderable quotient. |
| argument | [Argument](#argument) | Homogeneous units and right retractions, division equations, order transport, level comparison and Schur complements. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Ordered right division, cut equations and compatible retractions. |
| dependency | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Projection argument on intersections, cuts, leading labels and surjectivity. |
| dependency | [Lin06, U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable crossed-product domains and right Ore fractions. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Ordered coset deletion for affiliated coefficients, (5), and rank and logarithmic comparisons. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, summed matrix trace and multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Trace convention and elementary shears. |

### Decision reviewed-division-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:07 |
| status | proved |
| reason | I accept the proof after R1382. The sum in (1) is finite. Homogeneous changes of representatives respect right linearity and the actual lifts give the required analytic multiplication. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite identities, leading and cut alternatives over a division crossed product and affiliated rank and logarithmic conclusions over a right-orderable quotient. |
| argument | [Argument](#argument) | Homogeneous units and right retractions, division equations, order transport, level comparison and Schur complements. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Ordered right division, cut equations and compatible retractions. |
| dependency | [C1423](Yin_C_A1423_v1.md#decision-reviewed-support-intersections) | Projection argument on intersections, cuts, leading labels and surjectivity. |
| dependency | [Lin06, U001](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Amenable crossed-product domains and right Ore fractions. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Ordered coset deletion for affiliated coefficients, (5), and rank and logarithmic comparisons. |
| dependency | [HS07, U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion, summed matrix trace and multiplicativity. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Trace convention and elementary shears. |
| review | [R1382](../audits/reviews/Yin_R_A1382_v1.md#finding) | Independent inspection of the full statement and argument, including the cut identities, order transport, twisted multiplication and (3). |
