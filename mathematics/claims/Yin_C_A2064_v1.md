---
author: Yin
---

# Uniform correction of mixed character differences at every scale

The [measurable decomposition](Yin_C_A2062_v1.md#statement) for abelian cosets allows arbitrary coefficients, but stability in probability for a fixed list gives no estimate on logarithmic tails.
Here the same correction controls clipped squares at **all** heights, with a constant depending only on the number of cosets.
It also controls rank.
We obtain a corresponding choice of summands, with estimates on the transfers when a sum vanishes.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), and the elimination problem in [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
For comparison see [Austin's Theorem C and the integrability problem in averaging](../audits/literature/Aus13/Yin_U001.md#approximate-solutions).
We use complex-valued functions and allow a separate character for each subgroup.
The proof of the estimate at one height is elementary.
We discard a set on which too many differences are large and enlarge it so every surviving vertex has few translates in the discarded set in every relevant direction.
Each surviving cube can then be subdivided using a common choice of random directions at its vertices.
We integrate only after cutting to a set on which the input is bounded.

## Statement

Let \(H\) be a countable discrete abelian group, \(X=\widehat H\), with additive notation and normalized Haar measure.
For a list \(h_j+E_j\), \(1\le j\le m\), of cosets in \(H\), use
\[
 U_j=E_j^\perp,\quad V_j=e_{h_j} L^0(X/U_j,\mathbb C),
 \quad e_h(z)=z(h),\qquad S=\sum_j V_j.
\]
Use the operators
\[
 T_{j,w}f(z)=w(h_j) f(z-w),\qquad
 \Delta f(w,z)=\left(\prod_{j=1}^m(T_{j,w_j}-1)\right) f(z),
                                \qquad w\in\prod_j U_j .
\]
For \(t>0\) put \(D_t(f)=\int\min(1,|f|^2/t^2)\), and let \(D_0(f)=\mu\{f\ne0\}\).
Use product Haar probability for \(D_t(\Delta f)\).
All assertions below have constants depending only on \(m\).

* For each measurable \(f\) there exists \(s\in S\) such that
  \[
               \boxed{\quad D_t(f-s)\le C_m D_t(\Delta f)
                                \qquad(0\le t<\infty).\quad}          \tag{1}
  \]
  The space \(S\) is closed in probability and equals the kernel of \(\Delta\).
* Each \(f\in S\) has **one** expression \(f=\sum_j b_j\) with \(b_j\in V_j\) and
  \[
                       \sum_j D_t(b_j)\le C_m D_t(f)
                                \qquad(0\le t<\infty).               \tag{2}
  \]
* For a zero sum of \(f_j\in V_j\), there exist \(a_{ij}=-a_{ji}\in V_i\cap V_j\) with
  \[
       f_i=\sum_{j\ne i}a_{ij},\qquad
       \sum_{i<j}D_t(a_{ij})\le C_m\sum_i D_t(f_i)
                               \qquad(0\le t<\infty).                \tag{3}
  \]
  The intersections correspond to the actual intersection cosets.

In (1) at a single prescribed \(t\), one may use
\[
                  2N(N+1)(4N^4)^m+4N^2,\qquad N=2^m,               \tag{4}
\]
and allow \(s\) to depend on \(t\).
The assertions include finite groups, coincident cosets, and subgroups of arbitrary indices.
They do not require a finitely generated group.
All three estimates also hold with \(D_t\) replaced by \(\int |f|^p\) for \(0<p\le2\) or \(\int\log(1+|f|^2/a^2)\) for any \(a>0\), on the same choices as in (1)–(3).

## Argument

### Notation for the cubes

For \(I\subseteq\{1,\ldots,m\}\) put
\[
       W_I=\sum_{j\in I} U_j,\qquad
       M_I b(z)=\int_{W_I} b(z-u)\,du .
\]
The empty sum is the trivial subgroup.
All \(W_I\) are closed by compactness, and \(M_I M_J=M_{I\cup J}\) by invariance of the image probability under addition.
The cube at \((w,z)\) has \(N\) vertices counted with multiplicity
\[
                     z_I=z-\sum_{j\in I} w_j .
\]
Each has conditional law given \(z\) equal to the uniform probability on \(z+W_I\).
Measurable representatives may be fixed, since each vertex has uniform marginal law.
We call the cube good for a set \(A\) if every vertex lies in \(A\).
All uses of equality on cubes are modulo null sets.

On \(L^2(X)\) the average of \(T_{j,w}\) over \(U_j\) is the orthogonal projection \(P_j\) onto \(V_j\cap L^2(X)\).
Indeed division by \(e_{h_j}\) gives ordinary averaging, which projects onto functions of the quotient by invariance and Fubini.
The operators commute and
\[
       P=\prod_j(1-P_j)=(-1)^m\int \Delta(\,\cdot\,)(w)\,dw
\]
is an orthogonal projection.
For \(b\in L^2(X)\), \(b-Pb\) belongs to the sum of the \(V_j\cap L^2(X)\), by expansion.
Every element of \(S\) is killed by \(\Delta\) since the factor indexed by \(j\) kills \(V_j\).

### Enlarging the exceptional set

Fix \(t\ge0\), \(d=D_t(\Delta f)\), and let
\[
           B_0=\{z:\Pr_w\{|\Delta f(w,z)|>t\}>1/(2N)\}.
\]
It has measure at most \(2Nd\), also for \(t=0\).
If \(d>0\), add a set \(\{|f|>M\}\) of measure at most \(d\) for some finite \(M\), obtaining \(B\).
For \(d=0\) use any prescribed positive upper bound for the added measure.
Put \(\eta=1/(4N^4)\) and define
\[
          B_J=\{M_J\mathbf1_B\ge\eta^{|J|}\},
                    \qquad A=X\setminus\bigcup_J B_J ,               \tag{5}
\]
where the subscript \(J\) denotes a subset, with \(B_{\varnothing}=B\).
Thus \(\mu(A^c)\le N\eta^{-m}\mu(B)\), and \(f\) is bounded on \(A\).

For almost every \(z\in A\), for each \(I\) the conditional probability of \(z_I\in B_J\) is zero if \(I\subseteq J\), by invariance under \(W_J\).
Otherwise it is at most
\[
  M_I\mathbf1_{B_J}(z)
       \le \eta^{-|J|} M_{I\cup J}\mathbf1_B(z)
       \le \eta^{|I\cup J|-|J|}\le\eta .
\]
In particular
\[
            \Pr_w\{\text{cube is not good for } A\}
                            \le N^2\eta=1/(4N^2)
                              \qquad\text{for a.e. } z\in A .         \tag{6}
\]
This handles directions generating a proper subgroup and repeated directions in the same way.

### Subdivision at the surviving vertices

If the cube is good for \(A\), then
\[
                          |\Delta f(w,z)|\le Nt .                     \tag{7}
\]
Indeed choose independent Haar elements \(v_j\in U_j\).
Use the identity
\[
        T_{j,w_j}-1=(T_{j,v_j}-1)-T_{j,w_j}(T_{j,v_j-w_j}-1).
\]
In the product expansion the term indexed by \(I\) is, up to a scalar of modulus one, \(\Delta f\) at \(z_I\) with increments \(v_j-w_j\) on \(I\) and \(v_j\) off \(I\).
For fixed \((w,z)\) those increments have the original product law for each term.
Since every \(z_I\) lies outside \(B_0\), the chance of any violation of the bound \(t\) among the \(N\) terms is at most \(1/2\).
A single choice works for all terms and gives (7).
When \(t=0\) the difference vanishes on the good cubes.

### Averaging only bounded functions

Set \(r_0=\mathbf1_A f\) and \(r_{l+1}=\mathbf1_A P r_l\).
These are in \(L^2(X)\), and
\[
   r_l=\mathbf1_A (f-s_l),\qquad
       s_l=\sum_{a<l}(1-P)r_a\in\sum_j (V_j\cap L^2(X)).
\]
On good cubes \(\Delta r_l=\Delta f\), since all vertices are in \(A\).
The \(L^2\) norm of this part of the difference on the product space is at most \(Nt\sqrt d\) by (7) and the definition of \(d\).
At \(t=0\) this uses the vanishing just proved.
The corresponding average in \(w\) has at most that norm.
For the remaining average on \(z\in A\) use Cauchy–Schwarz in \(w\) with (6), and then \(\|\Delta r_l\|_2\le N\|r_l\|_2\) on the whole product space.
Hence
\[
                  \|r_{l+1}\|_2\le Nt\sqrt d+\tfrac12\|r_l\|_2 .     \tag{8}
\]

If \(t,d>0\), the limit superior of \(\|r_l\|_2\) is at most \(2Nt\sqrt d\).
For a sufficiently large finite \(l\),
\[
             D_t(f-s_l)\le \mu(A^c)+t^{-2}\|r_l\|_2^2
                      \le \big(2N(N+1)\eta^{-m}+4N^2\big)d .
\]
Here \(\mu(A^c)\le N(2N+1)\eta^{-m}d\), leaving strict slack.
When \(t=0\) or \(d=0\), (8) gives a summable sequence of norms.
The series of \((1-P)r_l\) therefore converges in \(L^2\) to \(s\) with \(Ps=0\), and \(s=(1-P)s\) belongs to the sum of the square integrable spaces.
The residual on \(A\) is zero by (8).
For \(d>0\) this proves the rank estimate (4) at \(t=0\).
For \(d=0\) we obtain approximation in probability by \(S\) since the discarded measure can be taken arbitrarily small.
We prove closedness next, so in this last case \(f\in S\).

### Estimating the summands at one height and proving closedness

We give the induction explicitly to obtain an elementary proof of the kernel assertion independent of cohomology.
For any sum of \(l\) functions,
\[
                     D_t\left(\sum b_j\right)\le l\sum D_t(b_j)
\]
by Cauchy–Schwarz and clipping, also at rank.
For \(m=0\) the product is the identity and the sum space is zero.
Suppose the kernel assertion, closedness, (1) at a single height and (2) at a single height are known on every group for lists shorter than \(m\).

Take \(f=\sum_i f_i\) with \(f_i\in V_i\).
The product of the first \(m-1\) differences on \(f_m\) equals that product on \(f\).
For any fixed increments its \(D_t\) is at most \(4^{m-1}D_t(f)\) by the sum bound and Haar invariance.
Write \(f_m=e_{h_m}b\) on the quotient \(\widehat E_m\), as in the [restriction calculation for C2062 (2)](Yin_C_A2062_v1.md#removing-a-factor-and-intersecting-with-its-eigenspace).
For each earlier coset missed by \(h_m+E_m\), use an increment trivial on \(E_m+E_j\) with
\[
                       |w(h_j-h_m)-1|\ge1 .
\]
This is possible since the cyclic subgroup generated by the nonzero image admits a character with this property, and a character of a subgroup extends to the group by adjoining generators and taking roots.
The factor is then a scalar of modulus at least one.
For every meeting coset choose \(r_j\in E_m\) with \(h_m+r_j\in h_j+E_j\).
On \(b\) the factor is a character difference for \(r_j+(E_m\cap E_j)\) in \(E_m\).
Indeed the multiplier is \(w(h_j-h_m)=w(r_j)\), the shift restricts to \(w|_{E_m}\), and all characters killing \(E_m\cap E_j\) occur by extension from the image of \(E_m\) modulo \(E_j\).
For one factor the corresponding kernel is the intersection \(V_m\cap V_j\), by division by the monomial and averaging bounded radial truncations.

Thus for the list of the meeting cosets inside \(E_m\), \(D_t\) of the joint product on \(b\) is at most \(4^{m-1}D_t(f)\).
The bound holds for every tuple before integration.
By the shorter (1), \(f_m\) differs from a sum in \(\sum_{j<m}(V_m\cap V_j)\) by \(b_m\) satisfying
\[
                            D_t(b_m)\le C D_t(f) .
\]
All constants denoted by \(C\) may increase as functions only of \(m\).
Transfer the intersection terms to the earlier positions.
The new total at these positions is \(f-b_m\), with \(D_t\) at most \(C D_t(f)\).
The shorter (2) gives the rest of (2) at this height.
The argument includes an empty intersection list.

In particular \(S\) is closed in probability.
If a sequence in it converges, take a subsequence whose successive differences have summable square roots of \(D_1\).
Apply the single-height (2) to those differences.
Each component series converges for the complete metric \(\int\min(1,|b-b'|)\), since this distance to zero is at most \(\sqrt{D_1(b)}\).
Each \(V_j\) is closed by the eigencharacter equations.
Adding the limits and the initial term proves closedness.
This finishes the case \(d=0\) after (8) and the induction.

For a zero tuple sum, \(f_m\) itself belongs to \(\sum_{j<m}(V_m\cap V_j)\) by the single-height calculation with zero error.
Decompose it at the given height with cost at most \(C D_t(f_m)\) by (2) for this shorter list.
Take those pieces as \(a_{mj}\), and add them to the earlier entries.
Their new sum is zero, so induction gives (3) at that height with total cost at most \(C\sum_j D_t(f_j)\).
For one entry there is nothing to transfer.

### One choice for every height

Use [C1931 (5) and the argument combining scales](Yin_C_A1931_v1.md#combining-the-scales).
For a closed linear subspace \(\mathcal E\) it takes a bound on \(\inf_{B\in\mathcal E}D_t(Y-B)\) by \(K D_t(W)\) for every \(t>0\), an actual rank bound of the same form at zero and the following splitting at each height \(u>0\).
Every \(A\in\mathcal E\) should admit \(A=L+R\) in the space with
\[
           \|L\|_2^2\le K u^2 D_u(A),\qquad D_0(R)\le K D_u(A).
\]
It then gives one correction at all positive heights with a constant depending only on \(K\).
Letting the height decrease to zero gives the rank inequality for the same choice.

For (1) take \(\mathcal E=S\), \(Y=f\) and \(W=\Delta f\).
The bound at each height including zero has just been proved.
For the splitting use (2) at \(u\) and split each summand into the parts of modulus at most \(u\) and greater than \(u\).
Both remain in its space, since the modulus is invariant under the corresponding subgroup.
The square norm of the sum of small parts is at most \(m\) times the sum of their squared norms, and the rank of the remaining sum is at most the sum of their ranks.
This gives the required bounds.

For (2) take \(Y\) to be any tuple representing \(f\), \(W=f\), and \(\mathcal E\) the closed space of tuples in \(\bigoplus_j V_j\) with sum zero, with the direct sum trace.
Subtracting a member of this space gives exactly an alternative representation.
The bound at each height including rank is (2) at one height.
For the splitting of a zero tuple use (3) at \(u\), cutting each transfer through its modulus simultaneously at both ends.
The two resulting tuples are again zero sums.
The same norm and rank estimates apply, allowing for the two copies of each transfer.
This proves (2) simultaneously.
Applying this last result to the successive decompositions of the last entry in the proof of (3) gives the simultaneous version there as well.

Lastly the functions \(y^{p/2}\) for \(0<p<2\) and \(\log(1+y/a^2)\) are increasing concave functions \(F\) of \(y\ge0\), vanish at zero, and have derivative tending to zero at infinity.
They satisfy
\[
       F(y)=\int_0^\infty \min(1,y/r)\, r(-F''(r))\,dr
\]
by integration of the first derivative and Tonelli.
Apply this with \(y=|f|^2\), using the positive heights \(\sqrt r\).
For \(p=2\) take the limit of \(t^2D_t\) as \(t\to\infty\).
This gives all stated integral estimates, without an a priori finiteness assumption.

## Current assessment

[Selected decision](#decision-reviewed-uniform-correction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:15 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(4) for all probability spaces and twists specified, closedness, the joint kernel, one choice across heights, rank and integral consequences. |
| argument | [Argument](#argument) | Saturating exceptional sets for all subgroup sums, subdivision, averaging on surviving cubes, the induction on shorter lists and both applications of the scale selection lemma. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | The proof following (5) for combining estimates at single heights in a closed subspace into one choice at all heights. |
| support | [C2062](Yin_C_A2062_v1.md#removing-a-factor-and-intersecting-with-its-eigenspace) | Comparison with the previous exact result and the restriction computation, repeated here without cohomological input. |
| support | [Aus13 U001](../audits/literature/Aus13/Yin_U001.md#approximate-solutions) | The circle-valued comparison and the problem of averaging an unbounded Euclidean function. |

### Decision reviewed-uniform-correction

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:20 |
| status | proved |
| reason | I accept the bounds and the elementary kernel proof. The explicit expression (4) is for one height. The common choices in (1)–(3) work also at rank and for the integrals with constants depending only on the list length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Estimates (1)–(4) for all probability spaces and twists specified, closedness, the joint kernel, one choice across heights, rank and integral consequences. |
| argument | [Argument](#argument) | Saturating exceptional sets for all subgroup sums, subdivision, averaging on surviving cubes, the induction on shorter lists and both applications of the scale selection lemma. |
| dependency | [C1931](Yin_C_A1931_v1.md#decision-reviewed-common-direction) | The proof following (5) for combining estimates at single heights in a closed subspace into one choice at all heights. |
| support | [C2062](Yin_C_A2062_v1.md#removing-a-factor-and-intersecting-with-its-eigenspace) | Comparison with the previous exact result and the restriction computation, repeated here without cohomological input. |
| support | [Aus13 U001](../audits/literature/Aus13/Yin_U001.md#approximate-solutions) | The circle-valued comparison and the problem of averaging an unbounded Euclidean function. |
| review | [R2031](../audits/reviews/Yin_R_A2031_v1.md#finding) | Independent review of the cube argument, constants, restriction and transfer induction, both scale selections and the integral estimates. |
