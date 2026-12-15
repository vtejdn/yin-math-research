---
author: Yin
---

# Independent review of coefficient restrictions with bounded finite subgroup orders

## Finding

At 2026-12-15T20:09 UTC I independently reviewed for Yin the [C678 v1 candidate](../../claims/Yin_C_A0678_v1.md#decision-initial) of 2026-12-15T20:02 UTC at unfiltered Git blob `f07ff0fdcda796d0e477ff53d1948d3f11d8bc5b`.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed input and the review scope without drafts, development dialogue, author defenses or prior verdicts.
I formed my initial findings from the candidate, [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), the necessary arguments and the cited abelian decomposition before consulting earlier reviews of those arguments and supplementing the attribution checks below.

**All three assertions hold, including the stronger denominator \(p^{v_p(|T|)}\) in (3).**
For the stated elementary amenable \(S\) of bounded finite subgroup orders, \(D(G)\) suffices for \(\mathrm{EF}_p(G)\) at every prime and for \(\mathrm{SF}_+(G)\).
I found no unresolved mathematical dependency.
This is a sufficient condition for the single-group implications and does not address the unrestricted case, permanence under products or the converse questions.
This finding makes no Task completion assessment.

### Relative conjugacy and isolation

In the group calculation of [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection), a finitely generated subgroup of \(\Delta(L)\) has center of finite index \(k\).
The determinant of the action over the group ring of the center kills the derived subgroup and sends a central \(z\) to \(z^k\).
Thus elements of the derived subgroup have trivial \(k^2\)-th power.
For torsion generators the determinant image is finite, so the finitely generated center is finite too.
This gives local finiteness of the torsion subgroup and hence finiteness of \(T(L)\) by the uniform order bound alone.
If a power lies in this finite subgroup, the original element has finite order, proving torsion-freeness of \(\Delta(L)/T(L)\).
For normal \(K\), \(T(K)\) is finite normal in \(L\), and for finite-index \(K\) a finite \(K\)-class has only finitely many translates under conjugation by coset representatives.
These are the two distinct reasons for the comparisons of torsion subgroups used below.

In (4), normality makes \(\Delta(K)\) invariant under \(C\).
A power of each of its elements is fixed by conjugation by \(c\in C\).
Unique roots in the torsion-free abelian quotient give \([\Delta(K),C]\subseteq T\).
Both \(C\) and \(K\) contain \(T\), so \(T(C)=T(K)=T\).
A torsion element with finite conjugacy class modulo \(T\) in \(C/T\) lifts to a torsion element with finite conjugacy class in \(C\).
It must therefore be trivial modulo \(T\).
If \(C/\Delta\) is finite, the center of \(C/T\) has finite index and every conjugacy class is finite, so all torsion and all commutators vanish.
If \(C/\Delta\) is abelian, the commutators are central and the commutator power identity first kills the commutators of a torsion element and then centrality excludes that element.
The same identity proves unique roots in the resulting torsion-free groups of class at most two.
For (5) conjugation by \(u\) preserves the characteristic subgroup \(T(K)\) of the normal subgroup \(K\), so the power test passes to the quotient.
In the reverse direction all conjugates by \(K\) lie in the finite set \(T(K)u\).

The equalizers for distinct cosets in (6) have infinite index even after intersection with the common finite-index subgroup of allowed right translations.
The disjoint-translate count in [C646](../../claims/Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) ensures that some point of a sufficiently invariant right Følner set lies outside the finite union of forbidden cosets.
At an interior coordinate the other coordinates of the chosen columns are disjoint, so the probability of missing every column is \((1-\epsilon^{s-1})^r\).
Choosing \(\epsilon\), then \(r\), then the Følner tolerance gives the stated strict rank bound for every required \(\delta\) before multiplication of the first component.
Here the identity coset ensures \(t\in L\), hence \(ct=tc\) for each remaining factor \(c\).

The deletion count gives \(|Y|\ge |X|/(1+2|D|)>\delta|X|\).
The selected columns therefore outnumber the rows left after deleting \(Y\) in the first component.
A primitive integral relation on those rows stays nonzero modulo \(p\) as a vector of multipliers.
Independence of the full columns forces a nonzero residue on \(Y\), while every term of the inputs outside \(C\) cancels over the integers at the level of its tuple component.
There is no reduction of rational coefficients.
If \(xbT=x'b'T\), then \(x^{-1}x'\in K\cap bT(b')^{-1}\), which forces \(x=x'\) by the forbidden set, and then \(b=b'\).
This protects the product modulo \(p\), including the identity-tuple case \(s=1\).

### The multiplier and the singular logarithm

Since \(B/T\) is torsion-free of class at most two, \([x^n,y]=[x,y]^n\) implies that the quotient by its center is torsion-free.
The center is finitely generated by the cyclic series in [C583](../../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups).
Comparing modulo the center and then in it is invariant on both sides, since the tie is measured by a central element.
The product of the two maximum cosets can arise only from those maxima.
Inside that coset the single term of \(v\) translates the whole coefficient vector of the other factor bijectively up to a nonzero scalar.
This proves both algebraic injections even for noncentral \(T\).
Iteration gives injectivity for right multiplication by \(\bar w^{dm}\) without imposing a support condition on the power itself.

For complex \(v\), compression of its range projection to \((\operatorname{supp}v)E\) fixes a subspace of dimension \(|E|\).
All diagonal entries are \(\tau_B(q)\) by right translation, so \(\tau_B(q)\ge |E|/|(\operatorname{supp}v)E|\).
Sorting words of length \(j\) in the quotient costs at most \(j^2\) commutators of finitely many types, and the fibers upstairs have size at most \(|T|\).
For a generating set containing \(\operatorname{supp}v\), polynomial growth gives a subsequence of balls \(E\) with \(|(\operatorname{supp}v)E|/|E|\) tending to one by comparison with the next ball.
The range projection has trace one, and equality of initial and final support traces gives injectivity on \(\ell^2(B)\).
Right cosets preserve this assertion and the subgroup traces in the ambient group.

For \(P=Y^*Y\) the involution condition permits the fixed expressions using the same list.
The \(dm\) copies of \(w\) may be distributed among the listed factors because \(L\) commutes with \(H\), and \(p^{am}P^m=(p^aP)^m\).
This gives (7) with the arbitrary left coefficient kept on the left.
The product of the \(m\) volume ratios is \(|B_{dm^2}|\), bounded by a polynomial in \(m\), so \(\eta=o(1)\) and \(\log b=o(m)\).
The unit minor supplies at least \(p^{am|B_j|}\) residues modulo \(p^{am}\).
On the \(b'\) representatives alone the number of vectors is
\[
        (1+\lfloor p^{am\eta b/b'}\rfloor)^{b'}>p^{am(b-|B_j|)} .
\]
This strict inequality also covers \(\eta=0\).
The nonzero difference is supported on those representatives and has norm between one and \(b p^{am\eta |T|}\), using the identity vector for the lower bound.
It is injective by the preceding argument.

Both \(c_m\) and \(c_m^*\) commute with \(P\).
The square root of \(P^m c_m^*c_mP^m\) is \(|c_m|P^m\), with precisely the support of \(P\).
On that support the joint logarithm is at most \(\log\|c_m\|+m\log P\).
The positive parts are integrable by boundedness and finiteness of the sum trace, so (1) excludes a negative infinite integral for \(P\).
The constant costs \(\operatorname{rk}_H(P)\log\|c_m\|=o(m)\) with the unnormalized matrix trace.
Division by \(m\) gives \(\mathcal P_H(P)=2\mathcal P_H(Y)\ge0\), also for zero or singular \(Y\).
This is the estimate at the end of the [class two section of C646](../../claims/Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two), following its membership formula (6).
It requires no product trace on \(L,H\).

### Induction and restriction

For any single matrix over \(A_C\) only finitely many restrictions and group elements are needed, and adjoining adjoints still gives a finite list since restriction commutes with adjoints.
The subgroup \(L\) in (6) centralizes the resulting \(H\).
Here \(T(L)=L\cap T(K)\) by finite index.
Avoiding \(T(K)\setminus\{1\}\) yields (2), and \(L/T(L)\) embeds into \(K/T(K)\).
This proves the class two case of part 1 before the general induction and the full part 1 after it.

The [stages in C646](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) are closed under subgroups and quotients by intersection and image.
Every subgroup of \(L\) is elementary amenable and inherits the order bound, with no amenability hypothesis on \(H\) or \(U\).
The induction parameter concerns \(L/Z\), so no bound for finite subgroup orders of this quotient is needed.
If \(L=Z\), then \(L/T\) is abelian, and torsion there would lift to torsion with a conjugacy class contained in one finite fiber.
At a directed union there are only finitely many differences of distinct residue labels.
Each such torsion difference lies outside \(T\) and has infinitely many conjugates.
Choosing more witnesses than the uniform bound forces it outside \(T(L')\) in any one earlier preimage containing all those conjugators and the full support.
Indeed \(T(L')\) is normal and cannot contain all the witnessed conjugates.
Infinite-order differences are automatically excluded.
As \(T\le T(L')\), the subgroup \(ZT(L')/T(L')\) is central in \(L'/T(L')\), and \(L'/ZT(L')\) is a quotient of the earlier group \(L'/Z\).

In the extension step \(Z\le\Delta(K)\) because the \(K\)-conjugates of each \(z\in Z\) lie in \(Tz\).
Left translation preserves (2) and gives a unit coefficient modulo \(p\) at the identity.
Use (6) on \(w\) with \(B=\operatorname{supp}\overline{w|_C}\).
The right translations commute with all \(y_i\), and the preceding product check proves (8) in \(M=KC\).
Another left translation in \(M\) places the identity in the new reduced support.
The ring \(A\cap\mathbb Q[MH]\) satisfies (1) by right cosets, and \(C\) is normal in \(MH\) with \(T(C)=T\).
Only the already established class two restriction is needed at this step.

Since \(H\) centralizes \(C\), (5) yields \(L_1H\) and \(M\cap H\le L_1\).
Thus \(M\cap L_1H=L_1\), and membership of \(mh\) in \(L_1H\) for \(m\in M,h\in H\) is equivalent to \(m\in L_1\).
This proves the product restriction even when supports overlap.
Normality of \(M,C,T\) in \(L\) makes \(L_1\) normal there, and \(T\subseteq L_1\) implies \(T(L_1)=T\).
Hence restriction preserves the injectivity required in (2).
For \(Z_1=L_1\cap C\), the definition of \(L_1\) gives \([L_1,Z_1]\le T\).
Restriction of \(M\to M/C\) to \(L_1\) has kernel \(Z_1\) and restriction to \(K\) has kernel \(\Delta\) and full image.
Consequently \(L_1/Z_1\) embeds in \(K/\Delta\), a quotient of the earlier group \(K/Z\).
This closes the induction with the unchanged \(H,y_i\).

### Denominators and evaluation

For \(D=\Delta(K)\), part 1 gives the scalar inequality on \(A_D\).
The finite-support dimension sum in [C614](../../claims/Yin_C_A0614_v1.md#a-lower-bound-from-translates) applies before the common-residue assumption on successive translates is used.
For nonempty \(F\) of size \(f\), two distinct classes of the coefficient lattice modulo \(\mathbb Z^F\) in the same box of side \(1/f\) would give a nonzero operator of norm below one and hence a negative logarithm.
The successive \(p^j\)-torsion quotients have dimensions equal to the displayed residue dimensions, giving the bound \(f\log_p f\).
For \(d_m>0\), the largest occupied coset and largest shift give a unique maximum with a nonzero coefficient vector.
Thus the \((2m+1)^r\) translates are independent at every level \(1\le j\le d_m\), since the divided translates are right translates of \(p^{d_m-j}a^m\).
The ratio \(|F_m|/(2m+1)^r\) stays bounded, giving (9) also in rank zero.
When \(d_m=0\) the required inequality is automatic.

Centrality makes the character substitution on \(P\) multiplicative, with all twisting factors still units times labels of \(Q\).
One cyclotomic level suffices for the exponent of \(P\).
After scaling a nonzero \(a_\chi\) by the inverse of a coefficient of least valuation, its reduction is nonzero.
The geometric sums on cyclic factors of \(Q\) separate those coefficients over an algebraic closure of the residue field since \(p\nmid |Q|\).
After choosing a detecting character the highest surviving degree has a nonzero coefficient in every power at the multiple of that degree, since all other products are lower and all twists evaluate to units.
Thus the minimum coefficient valuation of the original power is exactly \(mv_0\).
It is at least \(-d_m\), so \(v_0\ge0\).
Zero character components cause no term in inversion.
The same cyclic sums on \(P\) in characteristic zero give \(|P|a_{u q s_x}\) of nonnegative valuation, hence integral in \(\mathbb Z[1/p]\).
This includes either trivial factor and allows the support subgroup to vary.

The characteristic subgroup \(T(S)\) of \(S\) is normal in \(G\).
Its automorphism group is finite and sofic, so \(S\) centralizes \(T(S)\).
[C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) gives both pivot inverses and the homomorphism under \(D(G)\).
Division of \(h-t^{-1}x\) by \(p^j\) stays in \(R_p(G)\) by iteration of its formula (6).
For [C604](../../claims/Yin_C_A0604_v1.md#restricting-coefficients-to-the-sofic-radical) the determinant on the product with the auxiliary sofic factor follows from \(D(G)\) alone.
The positive-trace projection there has a fixed denominator for all powers, giving the bound on \(\mathcal A_S\), which is closed under adjoints.
Restriction of the divided lift first to \(S\) and then to \(\Delta(S)\) retains its identity coefficient.
Consequently \(p^j\) divides \(|T(S)|h_e\) at every precision, with \(h_e\equiv x_t\bmod p^j\).
The loss is at most \(v_p(|T(S)|)\), independently of \(j,t,h\), so every coefficient of \(x\) vanishes.

For \(XY\equiv I\bmod p\) the pivot \(XY\) is admissible and \(Y(XY)^{-1}\) is a right inverse of \(X\) in the finite affiliated matrix ring.
It is also a left inverse, so entrywise injectivity transfers \(Y(XY)^{-1}X=I\) to the completion.
Reduction gives \(\bar Y\bar X=I\) in every size.
Taking the normal core of a torsion-free finite-index subgroup makes all finite subgroups inject into the same finite quotient.
With a finite kernel and torsion-free quotient every finite subgroup lies in that kernel.
Both extensions are elementary amenable under the stated hypotheses.
A fixed transposition in the ascending finite symmetric groups has an unbounded conjugacy class in the union.
For a central involution the factors \(1-g,1+g\) annihilate each other, and at \(p=2\) they coincide modulo \(p\).
These examples verify the two stated limitations.

### Source checks and prior coverage

I matched the reviewed candidate blobs for C583, C587, C597, C604, C614, C638, C646 and C663 by restoring the original selectors and excluding later decisions in memory.
For C412 I matched the dated v1 argument and rechecked the group calculation independently of its trace hypothesis.
I reused the independent findings linked below only for the unchanged inputs indicated there.
The column argument in C638 is a precedent, and the common zero set in C663 follows from convergence of the nonnegative increasing rank averages to the faithful analytic rank.
Neither supplies an extra hypothesis on the groups.

I checked the retained Springer printing of [Hungerford, II.2.1–2.2, p. 76](../../literature/pdf/Hun74.pdf#page=102) and accept the cyclic decompositions for the finitely generated abelian layers and the finite factors.
For comparison [IX.5.7–5.8, pp. 453–454](../../literature/pdf/Hun74.pdf#page=479) gives the splitting of the commutative group algebra of \(Q\) over the algebraically closed residue extension.
The direct character sums in C678 supply the precise inverse formulas.
I checked [Knebusch, Linnell and Schick, Definition 1.9, p. 662](../../literature/pdf/KLS17.pdf#page=4) for \(T=\Delta^+\), since bounded orders give a finite least common multiple.
The finite-index center step is covered by [Schur's theorem as stated in DG21, §1](../../literature/pdf/DG21--arxiv-v2.pdf#page=1).
The direct determinant calculation in C412 suffices here.

For the order on \(B/T\) I checked Giles Gardam's *Group rings of infinite groups*, Bonn winter 2023/2024 lecture notes, [Proposition 1.172 and Lemmas 1.174–1.175, pp. 43–44](https://www.math.uni-bonn.de/people/gardam/notes/groig.pdf#page=47).
[Proposition 1.24 and Remark 1.25, p. 4](https://www.math.uni-bonn.de/people/gardam/notes/groig.pdf#page=8) distinguish uniqueness of the maximum product for a left order from multiplication of the two maxima, justified here by invariance on both sides.
I also checked [Elek, arXiv v1, Theorem 1 and Proposition 1, pp. 2–4](../../literature/pdf/Ele03--arxiv-v1.pdf#page=2) against [the source unit](../literature/Ele03/Yin_U001.md#ele03-u001).
Its contrapositive gives the analytic injection from the algebraic one for the finitely generated amenable group \(B\), including torsion.
These are attributions for steps proved directly in C678.
I found no outstanding mathematical source identification at this scope.
I did not re-audit all external proofs, reproduce the author's literature search or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0678_v1.md#decision-initial) | Initial decision of 2026-12-15T20:02 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0678_v1.md#statement) | All quantifiers of (1)–(3), both single-group consequences and the extension examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0678_v1.md#argument) | Whole proof including (4)–(9), the prescribed product, singular and overlapping cases, every induction step, the character calculation, evaluation and limits. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace conventions, the two single-group implications and their limits only. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Finite conjugacy calculation in [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks) with the order bound given directly. |
| [Finding](#finding) | [C583](../../claims/Yin_C_A0583_v1.md#chains-for-nilpotent-groups) | Cyclic series and finite generation of subgroups as in [R529](Yin_R_A0529_v1.md#finding). |
| [Finding](#finding) | [C646 columns](../../claims/Yin_C_A0646_v1.md#exact-isolation-using-følner-sets) | Unmodified column rank at arbitrary positive tolerance for amenable normal subgroups as in [R597](Yin_R_A0597_v1.md#finding). |
| [Finding](#finding) | [C646 multipliers](../../claims/Yin_C_A0646_v1.md#multipliers-of-nilpotency-class-at-most-two) | Growth in class two, volume ratios and the joint logarithmic bound after (6), without its division-ring input. |
| [Finding](#finding) | [C646 hierarchy](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Closure of stages, finite and abelian extensions, directed unions and right Følner sets as checked in R597. |
| [Finding](#finding) | [C614](../../claims/Yin_C_A0614_v1.md#a-lower-bound-from-translates) | Dimension sum on nonempty finite support under the scalar inequality as in [R564](Yin_R_A0564_v1.md#finding). |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Finite cyclotomic valuation with \(v(p)=1\) as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Matrix bound on the ring at \(S\) and (1) at every precision as in [R553](Yin_R_A0553_v1.md#finding). |
| [Finding](#finding) | [C587 evaluations](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Inverses and the evaluation homomorphism under \(D(G)\) alone as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C587 stable finiteness](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | One-sided inverse test using injectivity at the chosen prime. |
| [Finding](#finding) | [C638](../../claims/Yin_C_A0638_v1.md#obtaining-one-nonzero-coefficient-modulo-the-prime) | Precedent for primitive column relations in [R589](Yin_R_A0589_v1.md#finding). |
| [Finding](#finding) | [C663](../../claims/Yin_C_A0663_v1.md#completed-rational-evaluations) | Common kernel interpretation only, as in [R614](Yin_R_A0614_v1.md#finding). |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=102) | II.2.1–2.2 on finitely generated abelian groups in the retained printing. |
| [Finding](#finding) | [Elek](../literature/Ele03/Yin_U001.md#ele03-u001) | Theorem 1 at the finite generation and amenability scope, for attribution. |
