---
author: Yin
---

# Integer kernel dimension under a restriction on abelian subgroups in the quotient

A competing product in the support of a kernel projection forces many commuting conjugates.
By preserving the differences in one prescribed direction and using later positive and negative translations of every earlier finite pattern, we can force a normalizing power whenever the resulting abelian subgroup is finitely generated.
That power must act with an eigenvalue of modulus greater than one.

I obtained the result for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
It uses [C2058 on the actual rectangles](Yin_C_A2058_v1.md#statement) and [C2069 on a third subgroup](Yin_C_A2069_v1.md#argument).
Here the cover can use any finite list of competing ordered products, **including the reversed pair**.

## Statement

Let \(G\) be torsion-free with finitely generated central subgroup \(Z\), possibly trivial.
Put \(Q=G/Z\) and use a finite list of finitely generated virtually abelian \(J_i\le G\) containing \(Z\).
Write \(B_i=J_i/Z\) and assume
\[
           |B_i\cap q B_j q^{-1}|<\infty
                      \quad\text{unless }i=j\text{ and }q\in B_i .   \tag{1}
\]
For \(M\in M_{l,n}(\mathbb CG)\) acting by left convolution suppose the entries of its orthogonal kernel projection together have Fourier support in a finite union of right cosets of the \(J_i\) and \(Z\), or a finite union of left cosets of them.

Suppose every abelian subgroup of \(Q\) is finitely generated and every finitely generated abelian subgroup of \(Q\) is undistorted in each finitely generated subgroup containing it.
The latter means that its word length is bounded above by a constant times one plus the ambient word length, for finite generating sets.
Then for the regular trace summed on the diagonal,
\[
                     \boxed{\quad\dim_G\ker M\in\mathbb Z.\quad}      \tag{2}
\]
All conclusions of [C2056](Yin_C_A2056_v1.md#statement) on the entries and the selfadjoint formal lift hold.
The number of infinite quotient subgroups is unrestricted.
The hypothesis on undistortion can be replaced by the condition that each finitely generated metabelian subgroup of \(Q\) is virtually nilpotent, still assuming finite generation of abelian subgroups.

Here is a more local version requiring neither global hypothesis.
Let \(Q_0=\langle B_i:i\rangle\) and call a conjugate in \(Q_0\) of an infinite \(B_i\) a listed conjugate.
Only indices with \(B_i\) infinite are considered in the following test.
Say an index \(i\) satisfies the test if at least one of the following holds.

* There is an infinitely generated abelian subgroup of \(Q_0\) meeting every listed conjugate finitely and containing infinitely many distinct conjugates of the same infinite-order element by powers of one infinite-order \(w\in B_i\).
* There is a finitely generated free abelian subgroup \(P\le Q_0\) of positive rank meeting every listed conjugate finitely, normalized by some infinite-order \(w\in B_i\), such that the action of \(w\) on \(P\) has no root of unity among its complex eigenvalues.

If **at most one index** satisfies the test, (2) and the lift still follow.
One can also restrict the test to the active indices in the support computation of [C2056](Yin_C_A2056_v1.md#a-test-for-a-longer-list), in the sense specified below.

## Argument

### Choosing the moving lattice for the whole list

Take distinct indices \(i,j\), thick sets \(E\subseteq B_i,\ F\subseteq B_j\) in the sense of [C2058 (1)–(3)](Yin_C_A2058_v1.md#statement), and suppose
\[
           EF\subseteq\bigcup_{(s,t)\in\mathcal P}B_sB_t,
          \qquad s\ne t,\quad (s,t)\ne(i,j)\quad((s,t)\in\mathcal P).
                                                                         \tag{3}
\]
Take only infinite \(B_s,B_t\) in the products, as in the application.
We show that at least one of \(i,j\) satisfies the test.

If \(E\subseteq\bigcup_{(s,j)\in\mathcal P}B_sB_j\), use \(E\) as moving set and just this union as the cover, with left multiplier \(w_0=e\).
All \(s\) here differ from both \(i\) and \(j\).
Otherwise fix \(w_0\in E\) outside that union and outside \(B_j\).
This is possible since every product in that union contains \(B_j\) when the union is nonempty, and \(B_i\cap B_j\) is finite.
For \(z\in F\), \(w_0 z\) cannot be in such a product by right multiplication by \(z^{-1}\in B_j\).
Use \(F\) as moving set, with only products having \(t\ne j\) as the cover of \(w_0 F\).

Write the moving set on its fixed lattice coset in \(B_k\), \(k=i\) or \(j\), with points \(\ell_v g\) for \(v\in L=\mathbb Z^r\), \(r>0\), where \(v\mapsto\ell_v\) is an embedding.
For each occupied position choose a decomposition
\[
                          w_0\ell_v g=p_v q_v,\quad
                                    p_v\in B_s,\quad q_v\in B_t .
\]
Keep a cell \(S_0\) of positive upper Banach density in \(L\) with the same pair \((s,t)\) and fixed right cosets for the two factors modulo finite-index free abelian subgroups.
Indeed each translated box supplied by thickness has a cell of proportion at least the reciprocal of the number of cells, and a fixed one recurs along unbounded side lengths.
Here upper Banach density uses translates of integer cubes of increasing side lengths.

As in [C2069 (2)](Yin_C_A2069_v1.md#obtaining-one-family-of-decompositions), choose a nonzero \(d\) with \(S_0\cap(S_0-d)\) of positive upper Banach density and \(v_0\) in that intersection.
Taking right quotients at \(v_0\) gives
\[
 \begin{split}
 t_v&=w_0\ell_v w_0^{-1}=a_v b_v,\qquad v\in S=S_0-v_0,\\
 a_v&=p_{v_0+v}p_{v_0}^{-1},\qquad
 b_v=p_{v_0}q_{v_0+v}q_{v_0}^{-1}p_{v_0}^{-1}.
 \end{split}                                                         \tag{4}
\]
The three ambient listed conjugates
\[
          D=w_0 B_k w_0^{-1},\qquad A=B_s,\qquad
                         B=p_{v_0} B_t p_{v_0}^{-1}
\]
are distinct by (1).
Indeed \(k\ne t,\ s\ne t\), and \(k=s\) can occur only in the second case with \(w_0\notin B_k\).
This includes \((s,t)=(j,i)\).
All \(t_v\) are defined on \(L\), and the \(a_v,b_v\) belong to free abelian subgroups in \(A,B\), respectively.
In particular \(b_d\ne e\) since \(t_d\) has infinite order, and \(b_d\notin D\) since \(b_d\) has infinite order.
Everything takes place inside \(Q_0\).

### An abelian subgroup containing a sequence of conjugates

Put \(P_0=S\cap(S-d)\), with positive upper Banach density, and
\[
                        c_v=[b_d^{-1},t_v],\qquad
                  [x,y]=xyx^{-1}y^{-1}\qquad(v\in L).
\]
For \(v\in P_0\) these elements commute pairwise.
Indeed \(c_v=[b_d^{-1},a_v]\) and
\[
                     b_d a_v=a_d^{-1}a_{d+v}b_{d+v} b_v^{-1}
\]
by (4).
The [mixed commutator calculation in C2055](Yin_C_A2055_v1.md#mixed-commutators) applies with the two first factors both \(b_d\).
As in [C2069 (3)](Yin_C_A2069_v1.md#an-infinite-abelian-subgroup-with-large-intersections),
\[
                      c_{x+y}=c_x t_x c_y t_x^{-1}.                  \tag{5}
\]
For \(v\ne0\), \(c_v\notin D\), since otherwise \(b_d^{-1}t_v b_d\) would lie in \(D\) and (1) would put \(b_d\) there.

Fix a basis vector \(e_1\) of \(L\) and put \(w=t_{e_1}\).
We choose nonzero integers \(k_1,k_2,\ldots\), with both signs occurring infinitely often, so that for
\[
          T_m=\left\{\sum_{j\in J} k_j:J\subseteq\{1,\ldots,m\}\right\},
                   \qquad T_0=\{0\},
\]
each set
\[
                         P_m=\bigcap_{a\in T_m}(P_0-a e_1)
\]
has positive upper Banach density.
Indeed \(P_{m+1}=P_m\cap(P_m-k_{m+1}e_1)\).
If \(P_m\) has proportion at least \(\delta>0\) along a sequence of boxes, take more than \(2/\delta\) distinct fixed translates in the \(e_1\) direction.
Each occupies proportion at least \(\delta/2\) in the same boxes for large side lengths by the boundary estimate.
Some fixed pair overlaps in positive proportion along a subsequence by summing the sizes and subtracting the size of the box.
Translating the intersection back gives the required difference, with either sign by reversing the pair.
We can also prescribe a lower bound for its absolute value by spacing the translates.

Set \(c=c_{k_1 e_1}\) and
\[
            N=\left\langle w^a c w^{-a}:
                  a\text{ is a finite subsum of }k_2,k_3,\ldots
                                    \right\rangle .                   \tag{6}
\]
Include the empty sum.
All generators commute.
For any finite selection take \(m\) containing their indices and \(x\in P_m\).
For each selected \(a\), both \(x+a e_1\) and \(x+(a+k_1)e_1\) lie in \(P_0\).
Thus the elements
\[
         c_{x+a e_1}^{-1} c_{x+(a+k_1)e_1}
                          =t_x(w^a c w^{-a})t_x^{-1}
\]
commute by (5), which proves the assertion.

These conjugates of \(c\) at distinct \(a\) are distinct, since an element centralizing a nonzero power of \(w\) belongs to \(D\) by (1), and \(c\notin D\).
They have infinite order.
In the central quotient of a torsion-free group any two commuting conjugates of an element of finite order must coincide.
Indeed choose conjugate lifts \(x,y\) with \(x^n=y^n\in Z\) and \([x,y]\in Z\).
Then \([x,y]^n=[x^n,y]=e\), giving commutation upstairs and \((xy^{-1})^n=e\), hence equality.
This is the [central lift argument of C2069](Yin_C_A2069_v1.md#an-infinite-abelian-subgroup-with-large-intersections).

The abelian group \(N\) meets every listed conjugate \(C\) finitely.
An infinite intersection would put \(N\) inside \(C\) by centralization and (1).
Two distinct generators in (6) would then put a nonzero power of \(w\) in \(C\), again by applying (1) to the infinite cyclic groups that are conjugated.
This forces \(C=D\), impossible since \(c\in N\).
If \(N\) is infinitely generated the first alternative of the test follows after conjugation by \(w_0^{-1}\).

### The finite generation alternative

Suppose \(N\) is finitely generated.
A finite subset of the displayed generators already generates it.
Every sufficiently late \(k_j\) translates each exponent in that finite subset to another allowed subsum, so
\[
                           w^{k_j}N w^{-k_j}\subseteq N .
\]
Choose two such later terms \(p,-q\) with \(p,q>0\).
Iterating the two inclusions gives both inclusions for equality under conjugation by \(w^{pq}\).

Take the subgroup \(P\) of all \(m_0\)-th powers in \(N\), with \(m_0\ge1\) divisible by the order of its torsion subgroup.
It is characteristic, free abelian of positive finite rank and normalized by \(w^{pq}\).
No positive power of this automorphism fixes a nonidentity element of \(P\), since that would place an infinite-order element in \(N\cap D\).
Thus the integral matrix of the automorphism has no eigenvalue a root of unity.
Indeed a power with eigenvalue one has a nonzero rational fixed vector and therefore a nonzero integral one.
Conjugating back by \(w_0^{-1}\) proves the second alternative of the test for the moving index \(k\).

### Integer rank and the two sufficient conditions

For a fixed matrix entry use \(E_{ab}\) of [C2056](Yin_C_A2056_v1.md#a-test-for-a-longer-list).
In the set \(D'_{ab}\) of [C2058](Yin_C_A2058_v1.md#statement), each pair satisfies (3) with the other pairs of \(E_{ab}\) as competitors.
Therefore it has at least one endpoint satisfying the test.
If at most one index among the endpoints in \(E_{ab}\) satisfies it, take both distinguished indices of C2058 (3) equal to that one.
If there is none, \(D'_{ab}\) is empty.
This entrywise hypothesis suffices for (2) and the lift by C2058.
In particular the global condition on at most one index suffices.

To verify the opening assertions, finite generation of abelian subgroups rules out the first alternative.
In the second, write \(T\) for the integral automorphism of \(P\).
The subgroup \(\langle w,P\rangle\) for the normalizing element in that alternative is \(P\rtimes\mathbb Z\), since \(P\) meets its listed group finitely and \(w\) has infinite order.
In particular it is finitely generated and metabelian.
The matrix \(T\) has an eigenvalue of modulus greater than one by [Kronecker's argument](../literature/pdf/Dam01--arxiv-v1.pdf#page=1).
Indeed otherwise the characteristic polynomials of all \(T^n\), \(n\ge1\), would be monic with bounded integer coefficients.
The positive powers of any eigenvalue would then lie in a finite set, contrary to the absence of roots of unity and invertibility.

Choose a nonzero complex left eigenvector for such an eigenvalue \(\lambda\), and a basis vector \(v\in P\) on which the eigenvector is nonzero.
The coordinate norm of \(T^n v\) is at least \(c|\lambda|^n\) for some \(c>0\), by evaluating that functional.
The ambient word \(w^n v w^{-n}\) has length at most \(2n+1\) in the generators just used, so \(P\) is distorted even in this subgroup.
Nor can this subgroup be virtually nilpotent.
A nilpotent finite-index subgroup would contain a positive power \(w^a\) and a finite-index subgroup of \(P\).
Iterated commutation with \(w^a\) acts on the latter vectors by powers of \(T^a-I\), which is invertible over \(\mathbb Q\).
It cannot vanish after any fixed number of steps.
Thus either opening hypothesis excludes the second alternative too.

This proves (2) under the stated assumptions.
We have not proved that a subgroup as in either alternative actually gives a competing rectangle, or that the Fourier cover and (1) hold for an arbitrary matrix.

## Current assessment

[Selected decision](#decision-reviewed-conjugates-and-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:55 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integer kernel dimension and formal lift for the stated families, the two group tests on the quotient and the stronger entrywise condition for any finite list. |
| argument | [Argument](#argument) | Handling all competitors, obtaining commuting conjugates on a sequence of finite subsums, the two opposite returns for finite generation, and exponential growth in the invariant lattice. |
| dependency | [C2058](Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | The entrywise criterion (3) using rectangles thick on fixed cosets, including the case of an empty obstructing set. |
| dependency | [C2056](Yin_C_A2056_v1.md#decision-reviewed-two-ends) | The hypotheses, active pairs and formal projection conclusions for the support test. |
| dependency | [C2055](Yin_C_A2055_v1.md#decision-reviewed-reversed-product) | The mixed commutator calculation with the two first factors equal and commuting second factors. |
| dependency | [C2069](Yin_C_A2069_v1.md#decision-reviewed-third-subgroup-obstructions) | The extraction of factors in distinct conjugates, the commutator identity and the central lift calculation, adapted to the present competitor set. |
| support | [Dam01](../literature/pdf/Dam01--arxiv-v1.pdf#page=1) | Kronecker's unit disk argument, also proved directly here for the integral automorphism. |

### Decision reviewed-conjugates-and-growth

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:01 |
| status | proved |
| reason | I accept the integer trace and the formal lift for the stated covers, the entrywise version, and both sufficient group hypotheses. They leave the intersection and support requirements in place. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integer kernel dimension and formal lift for the stated families, the two group tests on the quotient and the stronger entrywise condition for any finite list. |
| argument | [Argument](#argument) | Handling all competitors, obtaining commuting conjugates on a sequence of finite subsums, the two opposite returns for finite generation, and exponential growth in the invariant lattice. |
| dependency | [C2058](Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | The entrywise criterion (3) using rectangles thick on fixed cosets, including the case of an empty obstructing set. |
| dependency | [C2056](Yin_C_A2056_v1.md#decision-reviewed-two-ends) | The hypotheses, active pairs and formal projection conclusions for the support test. |
| dependency | [C2055](Yin_C_A2055_v1.md#decision-reviewed-reversed-product) | The mixed commutator calculation with the two first factors equal and commuting second factors. |
| dependency | [C2069](Yin_C_A2069_v1.md#decision-reviewed-third-subgroup-obstructions) | The extraction of factors in distinct conjugates, the commutator identity and the central lift calculation, adapted to the present competitor set. |
| support | [Dam01](../literature/pdf/Dam01--arxiv-v1.pdf#page=1) | Kronecker's unit disk argument, also proved directly here for the integral automorphism. |
| review | [R2037](../audits/reviews/Yin_R_A2037_v1.md#finding) | Independent review of the entire extraction, the recurrent commuting conjugates, opposite returns, spectrum and the application for every finite list. |
