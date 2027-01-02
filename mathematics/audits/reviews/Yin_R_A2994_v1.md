---
author: Yin
---
# Independent review of the projection list and the fourth moment obstruction in C3001

## Finding

At 2027-01-02T02:04 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the full [statement](../../claims/Yin_C_A3001_v1.md#statement) and [argument](../../claims/Yin_C_A3001_v1.md#argument) of C3001 v1.
The initial review used the fixed mathematics, the Task contract and the cited inputs below, without proposer discussion, assessments or prior findings.
Both conclusions hold, including the gap uniform in matrix size at each fixed operator norm bound.

### Recovering the group relations

The three kinds of columns have squared lengths \(2,5,3\), respectively.
In particular the first and third entries of the last column give \(g(h^{-1})^*=gh\) in the upper right corner.
For the assigned projections, compressing a sum of projections equal to the unit by any summand forces all its cross products to vanish.
This applies first to the vertices and then to \(P^\pm\) inside \(p_i+p_j\), giving \(H^2=p_i+p_j\).
In the equation for \(L\), the constant terms cancel because \((4p_i+p_j)^2+4H^2=20p_i+5p_j\).
Substituting \(p_jH+Hp_j=2H-(p_iH+Hp_i)\) gives \(p_iH+Hp_i=H\), so both diagonal compressions vanish.
The two diagonal blocks of \(H^2\) now give exactly the final and initial projections of \(u_{ij}\).

In the \(13\) block of \((3Q)^2\) the only path through another vertex contributes \(u_{12}(g)u_{23}(h)\).
The other terms contribute \(2u_{13}(gh)\), yielding the required multiplication rule.
The identity pairs give \(v_{12}^*u_{13}(h)=u_{23}(h)\) and \(u_{13}(g)v_{13}^*=u_{12}(g)v_{12}^*\), which verify the product of the corner unitaries in the stated order.
The inverse pairs supply the adjoints, and induction along prefixes ends at the same identity label for every relator.
Extending by the identity outside \(p_1\) thus gives a homomorphism in the full ultraproduct even when the vertex sum is a smaller projection \(p\).
If \(p_1=0\), equivalence forces all vertices to vanish.
Otherwise triviality gives \(u_{12}(a)=v_{12}\), so \(2P^+_{12}(g)=p_1+p_2+u_{12}(g)+u_{12}(g)^*\) gives the same image at \(g=a,e\).

### Transferring the products

Of the six mixed words, four cyclically give \(\|AB\|_2^2\) and two give the real trace \(\tau(ABAB)\).
The latter is bounded in absolute value by \(\|AB\|_2\|BA\|_2=\|AB\|_2^2\).
Thus the mixed coefficient lies between \(2\|AB\|_2^2\) and \(6\|AB\|_2^2\).
Substitution of two arbitrary real directions preserves coefficient convergence, and the common norm bound permits simultaneous representatives in one matrix ultraproduct with probability traces.
Faithfulness there turns the zero coefficients into zero products.
For nonzero products the test detects positive trace \(L^2\)-norm, which is equivalent to nonvanishing for faithful traces.
Even if the target trace were allowed a null summand, both required witnesses have strictly positive squared norms.
For distinguished weight \(\alpha>0\) these are \(\alpha\lambda^4\) for \(T_rT_t\) with \(r\ne t\) and \(\alpha\lambda^4/3\) for the final difference product.
Indeed \(J^2=I\), the other summands contribute zero by disjointness of labels, and the two off-diagonal entries of \(P-P'\) each have squared regular norm \(2/4\) before dividing the matrix trace by three.

### The common corner

The identity \(T_r(T_t-T_v)=0\) for distinct labels makes each row of off-diagonal products constant, and taking adjoints does the same for columns.
With at least three labels every two rows share a column off both diagonals, giving one self-adjoint product and pairwise commutation.
Joint spectral calculus gives \(p=e_re_t\) for every distinct pair.
On \(p\) any third \(T_r\) is injective and annihilates the difference of the other two, so all restrictions agree.

The difference \(S_{P,1}-S_{P,2}\) annihilates the range of a third \(T_r\), whose closure contains the range of \(p\).
This gives \(S_{P,1}p=S_{P,2}p\) before compression.
Each copy has range in its own \(e_{(P,i)}\) by \(T_{(P,i)}^2=S_{P,i}^2+B_{P,i}^2\).
The common image therefore lies in the intersection \(p\), and self-adjointness gives reduction.
On this corner \((S_P-T)S_P=0\) gives \(S_P=Tq_P\) by closure of the range.
The label \((I,2)\) is disjoint from every first copy, including \((I,1)\), so the linear relations and the identity test give \(T(\sum c_Pq_P)T=0\) and \(T(p-q_I)T=0\).
Injectivity and dense range suffice to cancel \(T\) on the two sides.
Each term of the nonzero difference product factors through the product of its two support bounds, equal to \(p\), and both factors reduce \(p\).
Consequently \(T(q_P-q_{P'})T\ne0\), contradicting the group relations.
An infimum of zero for the maximum coefficient error at a fixed bound would yield the excluded sequence.

### Sources and limits

I found no missing substantive source for the new argument.
I used [C2964 v1](../../claims/Yin_C_A2964_v1.md#a-single-presentation) as given for \(a\ne e\) and triviality of all such homomorphisms, and checked the [prefix construction](../../claims/Yin_C_A2964_v1.md#a-table-instead-of-relators) at zero error.
I checked and accept the tracial construction in [AP18, §5.4, Proposition 5.4.1](../../literature/pdf/AP18.pdf#page=81), printed pp. 75–76, PDF pp. 81–82.
The quotient uses uniformly bounded sequences modulo ultralimit trace \(L^2\)-null sequences and has faithful ultralimit trace.
The unit ball completeness argument works for varying matrix sizes because one may retain the previous representative outside an ultrafilter-large set at each successive distance bound, then take limits in each coordinate ball.
I did not re-audit the underlying completeness criterion or use factoriality or growth of dimensions.

The [simultaneous tests in C3000 v1](../../claims/Yin_C_A3000_v1.md#simultaneous-tests) provide context only.
This review covers neither the upstream proofs in full nor a transfer to a single-position volume test.
The result gives no assertion for unbounded approximants and does not resolve either lower bound in the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3001 v1 statement](../../claims/Yin_C_A3001_v1.md#statement) | Both projection identification and fourth polynomial separation, including all summand assumptions and the fixed-bound quantifier. |
| [Finding](#finding) | [C3001 v1 argument](../../claims/Yin_C_A3001_v1.md#argument) | Entire proof, including the triangle products, representation, mixed coefficient, ultraproduct, two copies, support projections and contradiction. |
| [Finding](#finding) | [C2964 v1 presentation](../../claims/Yin_C_A2964_v1.md#a-single-presentation) | Applicability of the nonidentity and ultraproduct triviality conclusions. |
| [Finding](#finding) | [C2964 v1 table](../../claims/Yin_C_A2964_v1.md#a-table-instead-of-relators) | Exact inverse and relator-prefix tests used here. |
| [Finding](#finding) | [C3000 v1 simultaneous tests](../../claims/Yin_C_A3000_v1.md#simultaneous-tests) | Comparison of scope only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the two determinant questions only. |
