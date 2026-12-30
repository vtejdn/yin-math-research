---
author: Yin
---

# Independent review of the finite support growth test and nilpotent coset decomposition

## Finding

At 2026-12-30T01:52 UTC I independently reviewed the full statement and argument of [C2510 v1, initial decision](../../claims/Yin_C_A2510_v1.md#decision-initial) for Yin.
I was an isolated agent with no role in developing the proof.
I received the fixed proposal, the locations of its inputs and the review instructions, with no development discussion, author defense or prior review finding.
I find the argument sufficient for all the stated conclusions, including uniformity, the integral coefficient bound and the spectral application.
I checked the declared inputs at their points of use, without re-auditing the proofs of the cited theorems or assessing completion of any Task.

### Factorizations and the two product estimates

Reversing the columns of the coefficient matrix at a first occurrence gives a triangular matrix with nonzero diagonal.
For each fixed second factor \(y\) the first factor is \(gy^{-1}\), so all contributions for this \(y\) have combined rank at most \(k\).
Both powers in each product have exponent at most \(t\), even where their sum exceeds \(t\).
For a late set \(R\) as in the proof, Cauchy–Schwarz on the products in \(S_n\) gives
\[
 E(R,S_n^{-1})\ \ge\ \frac{(\delta^2 n^2/k)^2}{|S_n|}
 \ \ge\ \frac{\delta^4 n^3}{2Ck^2}.
\]
Thus \(K=16C^4 k^2/\delta^4\) suffices for the normalized energy hypothesis.

I checked [Tao08c, arXiv v3, Theorem 5.2, p. 15](../../literature/pdf/Tao08c.pdf#page=15) with Definition 2.1 on p. 3 and Definition 4.1 and Remark 4.2 on p. 9.
For nonempty finite \(U,V\) with counting measure the hypothesis is \(E(U,V)\ge (|U||V|)^{3/2}/K\), counting ordered equal products.
The theorem gives \(A\subseteq U,B\subseteq V\) with
\[
 |A|\ge |U|/(8\sqrt{2}K),\qquad |B|\ge |V|/(8K),\qquad
 |AB|\lesssim K^8\sqrt{|U||V|}.
\]
The two lower bounds allow replacement of the original sizes in the last estimate by the subset sizes at a cost depending only on \(K\).
I checked [BGT12, Corollary 1.7 and footnote 3, journal p. 120](../../literature/pdf/BGT12.pdf#page=6).
For nonempty finite subsets of a group satisfying \(|AB|\le K'\sqrt{|A||B|}\), the corollary covers \(A\) by \(O_{K'}(1)\) **right** translates of a subgroup with finite normal subgroup and nilpotent quotient of generator number and class \(O_{K'}(1)\).
Torsion-freeness kills the finite subgroup.
I accept both results at statement depth for these uses.
Each iteration covers a fixed positive multiple of \(n\) new elements, and the total possible omissions are at most \(C(\delta n+1)+\delta n<\epsilon n\) for large \(n\).

### Confinement and codimension

The weight \(j\) commutators generate the lower central factor and are multilinear there on abelianizations.
Consequently finite abelianization makes every factor finite in the finitely generated nilpotent case.
This leaves only the trivial subgroup to test in C513 part 1 for \(H\), with conjugation-stable field \(\mathbb C\).
The same factors for a group on \(b\) generators have at most \(b^j\) generators each, as do their abelian subgroups, so the stated bound survives arbitrary subgroup intersections.

The representatives for \(Hy\) give a left module over \(\mathbb C H\), with right multiplication acting by \(T\) on rows.
A fixed letter permutes the cosets, giving the required column bound as well as the row bound.
Writing \(A=T_{DD}\), \(B=T_{D,D^c}\), the recursion for \(U_{j+1}\) places each column in the span of columns of \(AU_j\) and \(B\), and subtraction gives the reverse containment after adjoining \(B\).
Left multiplication by \(A\) is right linear over the division ring.
The successive right spans therefore stabilize by dimension \(m\), and a row kills the limiting span precisely when it kills the selected actual columns.
This includes the zero-dimensional case.
For a confined row every step uses just \(T_{DD}\).

In (5) the unrestricted first term uses powers through \(n\) and one coordinate, so its possible dimension is bounded by the number of elements of \(S_n\) on that coordinate's coset.
The vector of all subtracted terms factors through a single projection of the row onto \(Z\), of dimension at most \(k n\sum_{Q\in Z}w(Q)\).
Counting each exterior coordinate once is valid even when it contributes to many equations.
The column bound for the powers makes the size of \(Z\) bounded independently of \(n\) once \(m\) is fixed.

### Uniformity and recovery of all powers

After fixing the list length and taking the common subsequence, each limiting weight sequence has sum at most \(2C\) by its finite partial sums.
At a fixed allowed threshold the counts stabilize since only the first \(2C/\theta\) positions can exceed it.
Any bounded number of exterior cosets costs at most the corresponding finite segment after \(r_I\), giving the claimed limiting tail bound even if mass escapes.
This applies separately to \(Z\) and to \(F_I\setminus D_I\), since a nonempty intersection of chosen right cosets with common point \(x\) equals \(H_I x\).
The upper bound for the limit superior of total codimension divided by \(n\) is
\[
 k^2\left(\epsilon+b\theta+
 \sum_{I\ne\varnothing}\left(r_I\theta+2\sum_{j>r_I}\alpha_{I,j}\right)\right).
\]
It tends to \(1/8\) by (7) as the threshold decreases.
One can thus fix the threshold before comparing with the \(n-m_*+1\) unknowns for large \(n\).

Selecting actual columns introduces no division-ring coefficients into the expanded scalar system.
For integral input its entries are bounded by \((1+2kCM)^n\) since restriction cannot increase the row sum of absolute coefficients.
The nonzero minor construction uses order at most \(n\), giving the bound \(n!(1+2kCM)^{n^2}\), sufficient for \(N=n^2\).
The zero-rank choice also satisfies it.
Over the coefficient field the same rank test yields a nonzero polynomial.

The vanishing requirements identify the restrictions to \(F_I\) and \(D_I\) exactly and remove the complement of the union, justifying inclusion and exclusion even for repeated subgroups.
Every retained coset has positive weight and meets \(S_n\).
Polynomial division leaves only powers of degree below \(\deg f\) in the remainder, including a zero remainder for constant \(f\).
The argument permits an empty list and \(f(X)=0\).
The bounded lists and intersections, together with at most \(C(n+1)\) singleton cosets, fit the proposed \(n^2\) bounds for large \(n\).
This contradicts failure at every \(N\) for fixed \(k,C\), without any fixed ambient group assumption.

### Spectral application

The choice \(C=9kL^{2(d-1)}\) fixes \(N\) before the common continuity margin for finitely many monic cosine polynomials is chosen.
Self-adjointness and real \(P\) give the asserted norm bound by functional calculus.
The new-position argument from C2505 uses only monicity and integrality at the first occurrence here.
It applies also for \(m=0\) with \(C_0=1\), including \(j=0\).
Testing on the \(k\) identity vectors sums the squared moduli of all matrix coefficients, so at most \(C\) new group elements occur per time.
No infinite-spectrum hypothesis enters this use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2510_v1.md#decision-initial) | Fixed proposal and selected inputs of 2026-12-30T01:50 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2510_v1.md#statement) | All quantifiers, cover and decomposition bounds, coefficients and spectral application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2510_v1.md#argument) | Whole proof including the division-ring test, simultaneous codimension estimates, polynomial division and spectral test. |
| [Finding](#finding) | [Tao08c](../literature/Tao08c/readme.md#yin) | Counting measure, ordered energy and Theorem 5.2 of arXiv v3 at statement depth. |
| [Finding](#finding) | [BGT12](../literature/BGT12/readme.md#yin) | Journal Corollary 1.7 and footnote 3 at statement depth, including right translates and generator bounds. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 1 for the complex group algebra of a torsion-free nilpotent subgroup. |
| [Finding](#finding) | [C2505](../../claims/Yin_C_A2505_v1.md#a-lower-bound-from-new-positions) | Monicity at new positions only. |
