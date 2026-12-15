---
author: Yin
---

# Independent review of determinant bounds on a centralizer

## Finding

At 2026-12-15T14:25 UTC I independently reviewed for Yin the entire [C638 v1 candidate](../../claims/Yin_C_A0638_v1.md#decision-initial) of 2026-12-15T14:14 UTC, Git blob `4f945aa2d4ca1f48227099e0a08e1bb26f7a28a2`.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed locator, hash and scope without development dialogue, author defenses or prior review conclusions.
I formed my initial findings from this text, the [A0008 v1 contract](../../tasks/Yin_T_A0008_v1.md#contract) and the mathematical inputs before consulting the earlier reviews of those inputs.

**The proof establishes (1)–(3) and the stated implications for evaluation and stable finiteness at the fixed prime.**
The two group hypotheses apply to \(K\), whereas the determinant is tested on \(U\).
In particular the proof needs neither local finiteness of \(U\) nor a determinant hypothesis on higher direct powers of \(G\).
I found no mathematical gap.
The source checks below supply several attributions left implicit in the candidate.
This finding concerns a sufficient condition for part of A0008 and leaves general single-group implications, product permanence and the converse questions open.

### The integral combination

Normality of \(K\) makes conjugation a homomorphism \(U\to\operatorname{Aut}(K)\) with kernel \(H\).
If \(\alpha_i,\alpha_j\) agree on a finite-index subgroup, \(\beta=\alpha_j^{-1}\alpha_i\) fixes its finite-index normal core \(L\) pointwise.
The equality \(\beta(t)\ell\beta(t)^{-1}=t\ell t^{-1}\) for \(\ell\in L\) then puts \(t^{-1}\beta(t)\) in \(C_K(L)\).
That centralizer is trivial since every element in it has finite conjugacy class.
Thus distinct representatives give equalizers of infinite index.

Equality of the two ratios for \(t,t'\) is equivalent to \(\alpha_i(tt'^{-1})=\alpha_j(tt'^{-1})\).
For a nonempty list of \(N\) forbidden cosets the chosen finite subgroup contains representatives of \(N+1\) different cosets for each subgroup on the list.
Its intersection with any forbidden coset is empty or has relative size at most \(1/(N+1)\).
This proves the required avoidance for either side of a coset and also applies to the conjugacy equations in (5).

At \((i,x)\) the other coordinate in part \(j\) is \(x\alpha_i(t_l)^{-1}\alpha_j(t_l)\).
Independent marking and disjointness for different \(l\) give the failure probability \((1-\epsilon^{s-1})^r\) at this coordinate.
Summing the expectations requires no independence between the failure events at different coordinates.
One can fix \(r\) before choosing the finite subgroup since the size cancels from the desired expectation inequality.
The column equations make restriction to the final set injective on the orthogonal space, so its dimension is less than \(|F|\) over every \(\mathbb F_p\).
The selected columns therefore outnumber the rows outside the first part.
The primitive integral kernel vector on those rows stays nonzero modulo \(p\), so independence on all rows gives a nonzero first part modulo \(p\) and exact integral zeros elsewhere.
For a single part the identity suffices.

Writing \(a=\sum_i b_i g_i\) uses only \(b_i\) over \(H\).
They commute with \(u\) and all \(\alpha_i(t)\) even when the \(g_i\) do not commute with the coefficients.
The same combination gives \(w b_1\) for the entire list, and multiplication on both sides by \(\mathbb ZK\) gives \(Jb_1\subseteq A\) for every member.

### Powers of the ideal and the logarithm

The right multiple \(z\) can be fixed before choosing \(B\), and every \(\bar z^j\) is nonzero in the same finite group algebra.
Avoiding \(X^{-1}X\setminus\{1\}\) for the next conjugate makes the ordered product map injective because \(xu=x'u'\) gives \(x'^{-1}x=u'u^{-1}\).
Thus multiplication identifies the tensor product of the vector spaces on the \(B_i\) with the space on \(X\) by a bijection of group bases.
In the new bases a designated factor lifts to a conjugate of \(z^j\) in \(J^j\cap\mathbb ZB_i\), and arbitrary integral lifts of the other factors preserve membership in \(J^j\cap\mathbb ZF\).
The count \(b^r-(b-1)^r\) follows even for \(b=1\).
Every right translate of \(X\) supports at least that many independent vectors in the image.
Injectivity on a set of pivot coordinates forces each translate to contain at least that many pivots.
Each pivot occurs in exactly \(|X|\) translates counted with multiplicity, proving (5) with \(F\) independent of \(j\).

In (6) one can interleave the ordered factors of a product from \(J^{Lm}\) with the restricted factors in each monomial without permuting any two factors of \(J\).
An adjoint is permitted since restriction respects inversion and \(A\) is closed under the involution.
The integral part follows from \(p^{am}T^m=(p^aT)^m\).
For the chosen \(F\), a unit minor of size \(d\) yields an injection of \((\mathbb Z/p^{am})^d\) into the residues of the indicated lattice.
Hence its index is at most \(p^{am(|F|-d)}\), strictly below \((1+\lfloor p^{am\delta}\rfloor)^{|F|}\).
The difference of two distinct representatives in the same coset gives the stated norm bound by the coefficient sum.

Since \(K\cap H=Z(K)=1\), the regular operator on \(FH\) has absolute value \(|c_m|\otimes T^m\).
Right cosets preserve the spectral law in \(U\).
Each positive singular value \(\sigma\) of \(c_m\), counted with multiplicity, contributes \((v\log\sigma+m\mathcal P_H(T))/|F|\) with the unnormalized matrix trace on the \(H\) factor.
Zero singular values in either factor contribute zero.
The finite sum has no positive infinity, so its nonnegativity and \(u_m>0\) exclude \(\mathcal P_H(T)=-\infty\).
Division by \(m u_m\) gives
\[
 \mathcal P_H(T)\ge -v\left(\frac{\log|F|}{m}+a\delta\log p\right).
\]
No uniform lower bound on \(u_m\) is needed.
Taking \(m\) to infinity for fixed \(F\), then \(\delta\) to zero, proves (1) since the positive singular values of \(Y\) are squared in \(T\).
Rank zero gives zero on both sides.

### Iteration and the coefficient test

The starting rings of (3) are precisely those in C604, which uses only \(D(G)\) and preserves adjoints.
At a successor the ring in (3) is contained in the ring from (1) since each generator is a twice restricted element.
Equality of these rings is unnecessary.
At a limit only finitely many labels of the original generators are relevant to a given matrix.
Each excluded label drops out at an earlier stage, so one earlier stage works for all of them and still contains the integral coefficients on the intersection.
This gives the same matrix and logarithm, without an interchange of spectral and ordinal limits.

C587 permits division of \(h-t^{-1}x\) by \(p^j\) within the rational ring, and the quotient maps to \(h/p^j\) as in C604 (1).
The identity coefficient after restriction to the trivial group must be integral, since subtracting its floor would otherwise give a positive scalar below one in the ring.
For locally finite \(V\), take **any** \(F\le V\) finite and containing all labels visible at precision \(j\).
The lift can vanish on \(V\setminus F\).
The finite lattice argument of C604 applies because \(\mathcal A_V\) contains \(\mathbb ZF\) and excludes each nonzero element of norm below one.
The coefficient cube then gives finite index over \(\mathbb ZF\), and the integral trace of translated multiplication on the lattice bounds each denominator by a divisor of \(|F|\).
Its \(\mathbb Z_p\)-span is an algebra inside \(|F|^{-1}\mathbb Z_p F\), containing the divided lift and the integral difference to \(p^{-j}b_F\).
Thus C615 (1) holds for every required \(j,F\).

The geometric series of the normalized pivot uses at most \(j-1\) internal labels and two outer ones modulo \(p^j\).
Thus C597 (7) gives an exponential bound on each translated restriction, and the sum in C619 diverges by harmonic comparison.
Only the coefficient assertion of C619 is needed, with the original separating actions on \(V\) and the finite field actions in characteristic different from \(p\).
It gives \(b_1=x_t=0\) for every \(t\), just as does the general vanishing hypothesis in the statement.
C587 already gives the other implication and affiliated invertibility.
When \(XY\equiv I\bmod p\), finiteness makes the affiliated right inverse \(Y(XY)^{-1}\) of \(X\) a left inverse.
Each entry of the resulting defect is a rational expression, so injectivity kills it in the completion and reduction gives the reverse identity.
The specialization in C587 preserves a chosen nonzero defect coefficient by adjoining its inverse before reduction to a finite extension and then uses the faithful multiplication matrices of that extension.

### The modular condition and the special linear group

An inverse on one side restricts to that side in the finite subgroup algebra by the bimodule property of restriction, and finite dimension then gives an inverse on both sides.
The maximal right ideal criterion applies since a chain of proper right ideals has union missing the identity.
For \(x\) in the intersection of all maximal right ideals every \(1-xy\) generates the unit right ideal.
Conversely if a maximal right ideal misses \(x\), adding \(xR\) to it gives the whole ring \(R\) and puts some \(1-xy\) in the ideal.
If \(xy\) never has a zero power, an exponent beyond the periodicity threshold and divisible by the period produces a nonzero idempotent right multiple of \(x\).
Its complement is a nonunit.
The finite geometric series gives the converse, proving the radical equivalence.
For the obstruction in a locally finite \(p\)-group, work inside one finite subgroup containing \(g\) and the support of the multiplier.
If the augmentation ideal has \(d\)-th power zero in the quotient by a central element \(c\) of order \(p\), its \(d\)-th power upstairs lies in \((1-c)\), so its \(dp\)-th power vanishes.

The union in (2) is locally finite, and disjoint block moves with a spare coordinate for the determinant give infinitely many conjugates of every nonidentity element.
In (7) the last columns span the original coordinate space, so clearing the added terms preserves determinant and leaves a signed permutation.
The signs allow determinant one also in characteristic two.
The lower left block of the product with the embedded \(g\) is \(Cg\).
Eliminating \(I-XD\) therefore gives \(I-X^2B(I-XD)^{-1}Cg\).
The coefficient from the \(\ell\)-th link occurs at degree \(\ell+1\), and the final signs first occur at \(L+1\).
Since all \(d_{ij}\) are distinct and in \([M,2M)\), terms with two entries of \(R\) cannot affect \(-g_{ji}\) at degree \(d_{ij}\).
This separates the polynomials in a single finite block.
Triangularization over an algebraic closure shows that taking a \(p^a\)-th power applies the injective Frobenius to the coefficients even for repeated eigenvalues.
Cyclic rotation of words preserves their scalar weights and conjugates their products in that block.
Every nonconstant orbit has size divisible by \(p\), so each constant word leaves a nonzero sum in its own characteristic polynomial class.
The unbounded sequence of surviving powers rules out nilpotence.

### Sources and limits

I reproduced the candidate hashes in [R533](Yin_R_A0533_v1.md#finding), [R545](Yin_R_A0545_v1.md#finding), [R553](Yin_R_A0553_v1.md#finding), [R565](Yin_R_A0565_v1.md#finding), [R568](Yin_R_A0568_v1.md#finding) and [R569](Yin_R_A0569_v1.md#finding) by restoring the original selectors and omitting later decisions in memory.
I checked the invoked arguments and interfaces and reused those findings for unchanged supporting results at their recorded scopes.
In particular the direct count in C597 and the coefficient assertion of C619 require none of the stronger group assumptions in their applications.
The comparison with C618 is accurate because the normalized vector permutation character uses \(q^{-d}\) in dimension \(d\).
I did not re-audit the underlying determinant theory or finite group classification.

The coset avoidance in (4) and (5) is the locally finite case of B. H. Neumann's covering lemma.
I checked its statement for arbitrary groups in [Lettl and Sun, Theorem 1.1, p. 341](https://www.impan.pl/shop/en/publication/transaction/download/product/81933), with inversion converting right cosets to left cosets.
I checked the statements of [Zorn's lemma](../../literature/pdf/Hun74.pdf#page=39) and [Hungerford, IX.2.2–4](../../literature/pdf/Hun74.pdf#page=452) in the retained Springer printing.
In a unital ring the right ideal form of Theorem 2.3 applies to \(xR\) with right quasi-regularity tested on \(-xy\).
I also checked [II.5.1–3](../../literature/pdf/Hun74.pdf#page=119) for the conjugation orbit count and the order-\(p\) element in the center.
The cancellation after (7) is the scalar case of [Bass (7.2), p. 177](../../literature/pdf/Bas76.pdf#page=24), checked in the journal text and against [the recorded scalar formula](../literature/Bas76/Yin_U001.md#scalar-route).
One sums the resulting class coordinates over all conjugacy classes with a given characteristic polynomial.
The separation at this fixed prime comes from (7) itself.

I checked the statements in Passman's author manuscript of [Corollary 1.3(ii)](https://people.math.wisc.edu/~passman/jrad.pdf#page=4), [Lemma 7.1](https://people.math.wisc.edu/~passman/jrad.pdf#page=36) and [Corollary 12.7(iii)](https://people.math.wisc.edu/~passman/jrad.pdf#page=67).
The lemma gives nilness of the radical for locally finite groups.
The corollaries test vanishing in characteristic \(p\) on locally subnormal finite subgroups generated by their \(p\)-elements.
This covers the ordinary group algebra in (2).
Indeed a nontrivial finite subgroup in one block cannot be subnormal in every larger finite block.
For \(g\ne I\) in the subgroup, its commutator with a last-column translation by \(v\) gives a translation by \((g-I)v\), nonzero for suitable \(v\).
In a block with at least two spare coordinates, determinant-one changes of basis on all but the last coordinate carry this vector to every nonzero vector in that subspace.
Signed coordinate permutations then give all elementary matrices in the normal closure, and elementary elimination generates the full special linear group.
Thus no proper normal subgroup of that block contains the given subgroup, precluding subnormality there.
This comparison supplies attribution for the semiprimitivity conclusion only.
I did not audit Passman's proof or rely on it for the determinant bound.
The candidate supplies the needed algebraic arguments directly.
I found no unresolved source dependency and made no priority judgment or Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0638_v1.md#statement) | All hypotheses and conclusions of (1)–(3), the radical equivalence, chains, conditional evaluation faithfulness and stable finiteness at the given prime. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0638_v1.md#argument) | Whole proof including (4)–(7), the fixed finite subgroup, singular logarithms, all endpoint arguments, the special linear example, the obstruction and source scope. |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Initial rings and adjoints, (1), (6) and the [finite lattice argument](../../claims/Yin_C_A0604_v1.md#finite-subgroups-and-idempotents) applied to the endpoint ring. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Pivots, rational ring, division, evaluation under the single-group bound and [field specialization](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness). |
| [Finding](#finding) | [C597](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | The count (7) on each translated restriction. |
| [Finding](#finding) | [C615](../../claims/Yin_C_A0615_v1.md#statement) | Boundedness test (1) with every finite subgroup containing the visible support at the chosen precision. |
| [Finding](#finding) | [C619](../../claims/Yin_C_A0619_v1.md#statement) | Coefficient assertion (2) with trivial common kernel and the divergent sum. |
| [Finding](#finding) | [C618](../../claims/Yin_C_A0618_v1.md#testing-the-kernel-of-an-action) | Comparison of vector permutation trace denominators only. |
| [Finding](#finding) | [A0008 v1](../../tasks/Yin_T_A0008_v1.md#contract) | Conventions, the two evaluation directions, and the scope of the sufficient condition. |
