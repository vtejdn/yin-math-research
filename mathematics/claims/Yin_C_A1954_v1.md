---
author: Yin
---

# Partial input domains and recovery over the center

A free inverse need not accept all the subgroup inputs used in an expression in order to certify rationality.
With a bounded index of nilpotence, one can use **positive maxima** of the surviving dimension.
There is a simultaneous condition at the points lying under a given maximal ideal.
The maximizing realization can depend on that ideal.

For a relative inverse on a central summand I also compute the infimum of loss as an ordinary distance to rational matrices.
Here the projection onto the summand itself need not be rational.
The distance calculation uses no nilpotence bound.
I obtained these results for Yin on 26 December 2026 UTC on [S13](../strategies/Yin_S_A0013.md#route) for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

Let \(G\) be a finitely generated torsion-free discrete group with a fixed finite symmetric generating set and word balls \(W_j\) including the identity.
Use left convolution, \(M=\mathcal N(G)\), \(U=L^0(M)\), the actual division and star-regular closures \(D,R\) of \(\mathbb CG\) in \(U\), the group trace \(\tau\) summed over matrix diagonals and the corresponding rank.
A rational matrix means a matrix over \(D\).
Write \(P_C\) for the kernel projection of an affiliated matrix \(C\), and use the relative inverse between supports extended by zero.

For a matrix \(Y\) over \(R\) with \(k\) columns, use all the [realizations of C1953 (1)](Yin_C_A1953_v1.md#prescribed-inputs).
Thus in the fixed free product \(\Gamma=G*H\) there we take
\[
  Y=\alpha T^{-1}\beta,\qquad T=A+B',\quad
  A\in M_n(\mathbb CG),\quad B'\in M_n(\mathbb CH),\quad \ker T=0
\]
with constant complex outside matrices of compatible sizes.
The projection \(E\) of a realization is onto the closure in \(\ell^2(G)^k\) of
\[
            \{f:\beta f\in T\ell^2(\Gamma)^n\}.
\]
In this definition the preimage must be an actual Hilbert space vector.
The loss is the rank of \(I_k-E\).
We use the following exact description of C1953 throughout.
\[
      E=P_C,\qquad C\in M_k(D),\qquad YE=ZE
                      \quad\text{for a rational matrix }Z.          \tag{1}
\]
Every such pair gives an attainable projection.

### The test for an individual element

For this test assume \(B=\iota(R)<\infty\), meaning that the \(B\)-th power of every nilpotent in \(R\) is zero.
Recall the [central ranks of C420](Yin_C_A0420_v1.md#central-ranks-and-points) and [space of C788](Yin_C_A0788_v1.md#statement).
On the compact space \(X\) of Boolean homomorphisms from the central projections of \(R\) to \(\{0,1\}\), put
\[
 \begin{split}
   [e]&=\{x:x(e)=1\},\qquad \mu([e])=\tau(e),\\
   P_x&=\{a\in D:x(z(a))=0\},\qquad x\preceq y\ \Longleftrightarrow\
                                                        P_x\subseteq P_y,\\
   \mathcal M&=\{y:P_y\text{ is a maximal two-sided ideal of }D\}.
 \end{split}
\]
Here \(z(a)\) is the central support in \(M\).
The \(P_x\) are ideals, distinguished by the point index from matrix kernel projections.
We use evaluation at \(x\) by quotienting \(R\) by all elements vanishing on some clopen neighborhood of \(x\).
Write \(r_x\) for the evaluation of the center-valued rank, taking the center-valued trace of the range projection and summing on the diagonal.
It is locally constant as a function of \(x\), with reduced denominators at most \(B\).
Use \(s(x)=r_x(E)\) for the surviving dimension of a realization.

For any \(u\in U\) the following is equivalent to \(u\in D\).
For each \(y\in\mathcal M\) there are \(k\ge1\) and a single free realization of the vertical stack
\[
                      Y=(u g I_k)_{g\in W_{B-1}}                     \tag{2}
\]
such that
\[
            s(x)=\max_{w\in X}s(w)>0\qquad(x\preceq y).             \tag{3}
\]
Here \(u g I_k\) has \(u g\) on the diagonal.
For central \(u\) one need only use \(Y=u I_k\).
For an output initially only over \(U\) we use just necessity in (1), which C1953 proves in this generality.
Alternatively restrict the test to solutions of the unrestricted equation, which are exactly \(R\) by [C131 v1](Yin_C_A0131_v1.md#statement).

In particular a **single** realization with positive constant surviving dimension suffices.
The constant can be any positive value allowed by the ranks, even if it is a small fraction of \(k\).
This also applies to the direct sum of finitely many realizations with constant parallel sum of their surviving dimensions, by permuting the output coordinates.
In (3) the maximum need only be taken over the points \(w\) for which \(x\preceq w\) for some \(x\preceq y\), with the same positive value still required at every \(x\preceq y\).

### Optimal loss on a central summand

Here allow arbitrary \(\iota(R)\).
Let \(b\in D\) have both supports equal to a central projection \(e\) of \(M\).
Fix \(k\ge1\), write \(L=b I_k\) and take \(Y=L^\dagger\).
For every \(Z\in M_k(D)\) one can realize the projection
\[
                        E_Z=P_{L(I_k-L Z)}.                          \tag{4}
\]
It contains the kernel projection of \(Y-Z\).
Every realizable projection is dominated by some \(E_Z\).
The loss at (4) is the rank of \(L-L Z L\).
Consequently the least loss in the infimum sense satisfies
\[
           d(Y)=\inf_{Z\in M_k(D)}\operatorname{rk}(Y-Z)
               =\inf_{Z\in M_k(D)}\operatorname{rk}(L-L Z L).       \tag{5}
\]
These comparisons, including equality of the three infima, work with any normalized Sylvester matrix rank on \(R\), using that rank also to measure the loss.

Now assume \(B<\infty\) again.
Set
\[
             F_e=\{x\in[e]:x\preceq y\text{ for some }y\notin[e]\}.
\]
For **every** realization and every \(x\in F_e\),
\[
 \begin{split}
            k-s(x)&\ge 1/B,\\
     s(x)>0\quad &\Longrightarrow\quad
                   s(w)>s(x)\text{ for some }w\succeq x.           \tag{6}
 \end{split}
\]
Moreover for every clopen neighborhood \(O\) of \(F_e\) some realization has \(s(x)=k\) off \(O\).
Thus the infimum of the trace of the central support of the loss projection is \(\mu(F_e)\).
Here for a matrix projection we use the smallest scalar central projection supporting all its entries.

It follows that complete deletion on \(G\) is equivalent to the following test just on positive contractions \(b\in D\) with both supports central and equal.
For every \(x\in[e]\), some \(k\) and some realization of \(b^\dagger I_k\) have positive surviving dimension at \(x\) **maximal among all \(w\succeq x\)**.
The realization here may depend on \(x\).
The test does not assume that any infimum of scalar trace losses is attained.
It does not establish that the test is passed by every such group.

## Argument

### Recovering a projection on a set of minima

Use the quotient and rank properties in [C788](Yin_C_A0788_v1.md#the-points-and-their-ranks).
In particular, vanishing on a clopen set is equivalent to vanishing at all its points, and the rank in each quotient is faithful.
The relation \(\preceq\) is closed.
If \(K,T_0\) are compact sets with no \(v\in K,\ w\in T_0\) satisfying \(v\preceq w\), there is a positive \(t\in D\) with both supports central, zero throughout \(K\) and invertible throughout \(T_0\).
Indeed for a pair \(v,w\) take \(a\in P_v\setminus P_w\).
By [C420 (2)](Yin_C_A0420_v1.md#central-ranks-and-points)
\[
                     H(a)=\sum_{g\in W_{B-1}}g a a^* g^{-1}
\]
has support \(z(a)\), so vanishes near \(v\) and is invertible near \(w\).
For fixed \(w\), take a product for a finite cover of \(K\) by such zero neighborhoods, and then sum finitely many products times their adjoints to cover \(T_0\) by the invertibility neighborhoods.
A product here is invertible on the intersection of its central supports and zero off it.
The empty product is one and the empty sum is zero.

Write \(\uparrow K=\{w:v\preceq w\text{ for some }v\in K\}\).
Suppose \(K\ne\varnothing\) is compact and \(s\) is constant positive on \(K\), equal to its maximum on \(\uparrow K\).
By (1) the matrix \(C\) has constant minimal rank on \(K\) relative to \(\uparrow K\).
I claim that \(E\) agrees on \(K\) with a rational matrix, and indeed on the entire minimum set in \(\uparrow K\).

Take a direct sum \(C_0\) of enough copies of \(C\) to make that minimum an integer \(a\).
If \(a>0\), use the [left multiplier of C420 (3)](Yin_C_A0420_v1.md#central-ranks-and-points) to make \(N=V C_0\) with \(a\) rows and ranks \(\min(a,r_w(C_0))\) throughout.
On the clopen set \(T_0\) where \(N\) fails to have full row rank, no point belongs to \(\uparrow K\).
Use \(t\) just constructed for \(K,T_0\).
Then \(NN^*+t I_a\) is a positive affiliated unit by full support on both cuts.
Thus
\[
                      N^*(NN^*+t I_a)^{-1}N
\]
is rational by the matrix inversion argument recalled in [C1953](Yin_C_A1953_v1.md#recovering-a-rational-matrix-on-the-surviving-inputs).
On \(K\) this gives the initial projection of \(C_0\), by inclusion and equality of ranks.
In fact \(t\) vanishes on all of \(\uparrow K\) by inclusion of ideals, so the same holds wherever the minimum occurs in \(\uparrow K\).
For \(a=0\) use the zero matrix.
Subtract from the identity and take the first diagonal block to obtain the rational matrix \(\widetilde E\) representing \(E\) on that minimum set.

Furthermore \(C\widetilde E\) vanishes on \(K\), hence on all of \(\uparrow K\) since it is rational.
The same is true of \(\widetilde E^2-\widetilde E\) and \(\widetilde E^*-\widetilde E\).
To see that \(s\) is constant on \(\uparrow K\), use the full direct sum projection in the preceding construction.
On \(\uparrow K\) its complementary projection has rank \(a\) everywhere since \(N\) has full row rank there.
Multiplication of the direct sum kernel candidate by \(C_0\) vanishes on \(K\), hence on \(\uparrow K\).
Thus \(r_w(C_0)\le a\) there, and equality follows from minimality.
This also covers \(a=0\).
Consequently \(\widetilde E=E\) on \(\uparrow K\).

### From the maximum to rationality

Assume (3), even with the smaller maximum set specified after it.
For a fixed \(y\in\mathcal M\) use \(K=\{x:x\preceq y\}\), which is compact, and the realization there.
Let \(U_0\) be the clopen level set of \(s\) through \(y\), intersected with the set where \(\widetilde E=E\).
This latter set is clopen using the central supports of the entries of their difference.
Since \(K\subseteq U_0\), the separation construction with \(X\setminus U_0\) and \(\{y\}\) gives a positive \(t_y\in D\) supported inside \(U_0\) and invertible at \(y\), with both supports equal to \(z(t_y)\).

Set
\[
      d=\sum_{g\in W_{B-1}} g\left(\sum_{i=1}^k
                                \widetilde E_{ii}\right)g^{-1}.
\]
On \(U_0\) the inner sum is positive and has full central support there.
Indeed its center-valued trace on that cut is the positive value of \(s\).
By C420 (2) on the support projection of this sum restricted to \(U_0\), the positive sum \(d\) on this cut has full support there.
The restriction is over \(R\), since the cut is clopen.
Consequently \(a_y=d t_y\in D\) has both supports equal to \(z(t_y)\).
Also \(u a_y\in D\).
In fact on the central projection for \(U_0\), the matrices \(u g\widetilde E\) agree with \(Z_g\widetilde E\) by (1), using the block rows of \(Z\) in (2).
After multiplying the sum of their diagonals on the right by \(g^{-1}t_y\), these identities hold globally.
Summing gives the claim.
For central \(u\) one uses \(u g\widetilde E=g u\widetilde E\).
The equalities here are identities on central cuts of affiliated operators, requiring no evaluation of \(u\) in a quotient of \(R\).

The clopen supports of the \(a_y\) cover \(X\).
Indeed each \(P_x\) is contained in some maximal two-sided ideal \(P_y\) by [C788 (1)](Yin_C_A0788_v1.md#statement), and \(a_y\notin P_y\) implies \(a_y\notin P_x\).
Take a finite subcover.
The positive sum of \(a_y a_y^*\) for this subcover has full support.
It follows that
\[
                     u=\left(\sum_y (u a_y)a_y^*\right)
                          \left(\sum_y a_y a_y^*\right)^{-1}\in D.
\]
Conversely for \(u\in D\) take \(k=1,\ C=0,\ Z=Y\) in (1).
The direct sum assertion follows either from (1) or directly by taking sums of the pencils and the outside maps.

### Realizing the best agreement on the summand

Return to arbitrary index and use \(L,Y\) in (4).
On \(e\), \(L\) is invertible with inverse \(Y\).
Hence on this cut the projection in (4) is the kernel projection of \(Y-Z\).
Off \(e\) it is the identity.
On \(e\) we have \(L Z E_Z=E_Z\), so there
\[
                       Z L Z E_Z= Z E_Z=Y E_Z .
\]
Off \(e\) the two outside expressions are zero.
Thus \(Z L Z\) witnesses (1) globally, so (4) is realizable.
Conversely (1) puts every attainable \(E\) below the projection in (4) for its own \(Z\).

A matrix over \(R\) has the rank of its initial support for each indicated rank, by the factorizations using its relative inverse.
The loss at \(E_Z\) therefore equals the rank of \(L(I_k-L Z)\).
This matrix and \(L-L Z L\) have equal ranks, since on the supported summand the two are related by conjugation by \(L\) and both vanish off it.
The conjugation can use the global unit \(L+(1-e)I_k\) over \(R\) with inverse \(Y+(1-e)I_k\).
Now the loss at \(E_Z\) is at most the rank of \(Y-Z\), and (1) bounds the distance to rational matrices from above by the loss of each realization.
This proves (5).

### What is forced at an inclusion of ideals

Assume finite \(B\), fix \(x\in F_e\) and take \(y\notin[e]\) with \(x\preceq y\).
Suppose \(s(x)>0\) and it is maximal on \(\uparrow\{x\}\).
The construction on a set of minima for \(K=\{x\}\) gives \(\widetilde E\) rational, agreeing with \(E\) throughout \(\uparrow\{x\}\), with \(s\) positive constant there.
At \(x\), (1) implies
\[
                        (I_k-L Z)\widetilde E=0
\]
since \(L Y=e I_k\).
This is a rational matrix identity at \(x\), so it holds at \(y\).
But \(L\) vanishes at \(y\), forcing \(E=0\) there.
This contradiction gives the second line of (6).
In particular \(s(x)<k\), and the positive rank gap for \(I_k-E\) gives the first line.

For a clopen \(O\supseteq F_e\) apply separation to \([e]\setminus O\) and \(X\setminus[e]\).
Obtain \(t\) vanishing on the former and invertible on the latter.
Then \(b b^*+t\) is a positive affiliated unit, so \(v=b^*(b b^*+t)^{-1}\in D\).
On \([e]\setminus O\) it is \(b^{-1}\) in that cut.
Use \(Z=v I_k\) in (4).
The loss vanishes off \(O\), as asserted.
The set \(F_e\) is closed and its measure is the infimum of measures of clopen neighborhoods by [C788](Yin_C_A0788_v1.md#countability-and-the-trace).
Together with (6) this proves the central support formula.

Finally, if \(D\ne R\), [C788 (2)–(3)](Yin_C_A0788_v1.md#statement) gives a positive contraction of the indicated kind with nonempty \(F_e\).
Then (6) prevents the proposed test at each point of \(F_e\).
If \(D=R\), all the relative inverses are rational and (1) allows full surviving dimension everywhere.
This proves the last assertion by C131 v1.

## Current assessment

[Selected decision](#decision-reviewed-positive-maxima)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:43 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual partial input tests, local and global maxima, exact loss for central supports, the obstruction on the closed set and the deletion test. |
| argument | [Argument](#argument) | Projection recovery on minima, gluing over ideals, replacement by Z L Z and pointwise loss comparisons. |
| dependency | [C1953](Yin_C_A1953_v1.md#decision-reviewed-input-closures) | The possible input closures, necessity for general subgroup outputs, and matrix inversion over the division closure. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central ranks with a gap, finite joins in the word ball and the left multiplier attaining the truncated rank. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Quotients and compact points, maximal ideals, the measure, and central witnesses to failure of regularity. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the unrestricted equation with membership in the regular closure for the deletion interpretation. |

### Decision reviewed-positive-maxima

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:48 |
| status | proved |
| reason | I accept the proof and the specified simultaneous maximum condition after R1921. The direct sum uses the ordinary sum \(\sum_j s_j(x)=c>0\). The individual test requires the stated finite nilpotence bound, whereas (4) and (5) do not. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual partial input tests, local and global maxima, exact loss for central supports, the obstruction on the closed set and the deletion test. |
| argument | [Argument](#argument) | Projection recovery on minima, gluing over ideals, replacement by Z L Z and pointwise loss comparisons. |
| dependency | [C1953](Yin_C_A1953_v1.md#decision-reviewed-input-closures) | The possible input closures, necessity for general subgroup outputs, and matrix inversion over the division closure. |
| dependency | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Central ranks with a gap, finite joins in the word ball and the left multiplier attaining the truncated rank. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Quotients and compact points, maximal ideals, the measure, and central witnesses to failure of regularity. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the unrestricted equation with membership in the regular closure for the deletion interpretation. |
| review | [R1921](../audits/reviews/Yin_R_A1921_v1.md#finding) | Independent check of propagation to every successor, recovery by rational weights, the central inverse infima and all four input scopes. |
