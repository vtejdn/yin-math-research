---
author: Yin
---
# Primitive closed walks required by a transfer to fixed width

A delegated researcher for Yin obtained these tests on 27 December 2026 UTC for the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
Consider translating the small input space of [C1222](Yin_C_A1222_v1.md#connecting-successive-outputs) into a group with one fixed number of input coordinates.
The number of extra output cosets can be arbitrary.
Even if the scalar transfer uses the original colors very many times, the identities of those colors must pass a test on primitive cyclic walks at every scale in (10).
One can discard every identity already valid in a free comparison and every repeated traversal.
The latter step uses torsion-freeness in the actual group.

For every candidate transfer the test can use only its actual group labels.
For a scalar it also needs no extra edge occurrences.
In particular a scalar family whose first nontrivial alternating relation has length of order \(P\) cannot work, where \(P\) is the arithmetic parameter of order \(\sqrt L\) at depth \(L\).
The stronger estimate (10) retains the signs and weights of the relations.
The same polynomials impose a separate test (12) on simultaneous translations at the first stages of the circuit.
Neither test constructs a transfer.

## Statement

Fix integers \(k,K\ge1\).
Let \(Y\in M_k(\mathbb ZG)\) have total absolute coefficient sum at most \(K\), with \(G\) torsion-free.
Use left convolution, regular group traces and the sum over matrix diagonals.
Write \(\mathcal P_G\) for the logarithmic integral on strictly positive singular values in this convention.
For spectral probability measures divide the summed trace by the matrix size.

Use the following finite bipartite graph with \(k\) input and \(k\) output types.
Each edge carries a sign and a group element.
It contributes the signed label in the corresponding output row and input column.
An edge traversed backwards carries the inverse label with the same sign.
In a walk the later labels multiply on the left.
Write \(S\) for the union of the supports of the entries and \(H=\langle S^{-1}S\rangle\).

* For general matrices represent \(2Y\) by two edges for each signed occurrence of a group element.
  Add three opposite-sign pairs at each diagonal position, one pair for each of the labels \(e,a,b\), where \(a,b\) freely generate an auxiliary direct factor \(F_2\).
  Complete all degrees to \(d=2K+6\) using opposite-sign pairs with label \(e\).
  Indeed all deficits are even and the total deficits on the two sides agree, so their half units can be paired arbitrarily.
  Put \(c=2\).
* Whenever \(H\) is not virtually cyclic, one may replace the three diagonal pairs at every coordinate by one opposite-sign pair for each \(s\in S\).
  Use \(d=2K+2|S|\) and any fixed member of \(S\) for the remaining pairs.
  This uses the original group alone.
* For scalars when \(H\) is not virtually cyclic one can instead take just the original signed occurrences, \(c=1\), \(d=\|Y\|_{\ell^1}\).
  In this case \(d\ge3\).

In every construction write \(q=d-1\).
The graph represents \(cY\), since the extra pairs cancel, and the auxiliary extension preserves the regular laws by right cosets.
In the free comparison \(Y^\circ\), assign one independent free group generator \(u_g\) per distinct \(g\in S\), including the identity if present.
Use that same generator for every occurrence of \(g\) across all positions, including any pairs added in the completion using \(S\).
Keep the auxiliary labels unchanged in their own direct factor.
In particular, for the first completion the identity on the auxiliary edges stays the identity, even if the original matrix uses an identity label.

Count oriented walks of length \(2l\) with a specified start at any of the \(2k\) types.
Require them to return to the same type and never reverse an edge immediately, including across the cyclic join.
Parallel edges are distinct.
Call such a walk primitive if its directed edge sequence is not a repetition of a shorter closed walk in the finite graph.
Let \(C_l\) be the sum of products of signs over the primitive walks whose label is the identity in the actual group and is nonidentity in the free comparison, divided by \(2k\).
When using the auxiliary direct factor both products include its labels.
Thus any difference between the two identity tests requires a nontrivial relation on the original labels.

For a positive integer \(R\) take the even polynomial
\[
 f_R(x)=\left(\frac{\sin(R\arcsin x)}{R x}\right)^2,\qquad f_R(0)=1.
\]
This is the [Fejér polynomial of C1757](Yin_C_A1757_v1.md#statement) evaluated at \(x^2\).
Define the real numbers \(b_{R,l}\) and the sum \(J_R\) by
\[
 \begin{split}
 f_R(2\sqrt q\,x/d)
     &=b_{R,0}+2\sum_{1\le l<R} b_{R,l}T_{2l}(x),\\
 J_R&=\sum_{1\le l<R} b_{R,l}q^{-l} C_l ,
 \qquad T_m(\cos v)=\cos(mv).
 \end{split}                                                        \tag{1}
\]
The scale \(d\) keeps the whole operator spectrum in the original Fejér bound, even for norms above \(2\sqrt q\).
In particular
\[
 |b_{R,l}|\le C_K/R.                                                   \tag{2}
\]
Indeed the left side in the first line at \(x=\cos v\) is bounded by
\(\min(1,d^2/(4q R^2\cos^2 v))\) by the finite geometric sum for \(f_R\).
The integral of this bound on \(0\le v\le\pi\) is \(O_K(1/R)\) by splitting at distance \(1/R\) from \(\pi/2\) and using \(|\cos v|\ge 2|v-\pi/2|/\pi\).
Cosine orthogonality proves (2).

Let \(I_R(Y)\) be the normalized trace of \(f_R(c|Y|/d)\), including the kernel.
Then
\[
 \left|I_R(Y)-I_R(Y^\circ)-J_R\right|
          \le C_{k,K}\,\frac{1+\log R}{R}.                          \tag{3}
\]
In particular, also for singular inputs,
\[
 \boxed{\quad
   \sum_{n\ge0}(n+1)|J_{2^n}-J_{2^{n+1}}|
                =\frac{-\mathcal P_G(Y)}{k\log 2}+O_{k,K}(1).
       \quad}                                                        \tag{4}
\]
An additive bounded error at infinity means two extended inequalities.
This characterizes both individual finiteness and uniform boundedness of the losses at fixed \(k,K\) by the indicated primitive sums.
For example, if
\(\sum_{1\le l<R} q^{-l}|C_l|\le A R/(1+\log R)^{2+\delta}\)
for all \(R\ge2\) and some \(\delta>0\), then (2) and (4) give a uniform lower bound depending on \(k,K,A,\delta\).
The absolute value in this sufficient test is taken after summing signs at each length.

The same free comparison has the [power bound (8)](#a-rate-at-fixed-width) for injective inputs.
Under the [arithmetic transfer hypothesis (9)](#consequences-for-the-arithmetic-transfer) the scale restrictions (10), the bound on the shortest primitive identity and the lower bound on the number of classes there hold.
For scalar transfers the [simultaneous translation estimates (11)–(12)](#simultaneous-translations-among-the-early-inputs) and their free-set and marked-limit consequences also hold.
All constants, quantifiers and hypotheses for these deductions are specified in those sections.

## Argument

### Counting the cyclic walks

We give the trace calculation to include parallel edges, signs and arbitrary discrete labels.
It adapts the [periodic Bass calculation in L16](../ledger/Yin_L_A0016_v1.md#a-finite-nonbacktracking-determinant-correction) and its [attribution to GIL07](../ledger/Yin_L_A0016_v1.md#setting-and-inspected-sources).
Let \(A\) be the selfadjoint adjacency with off-diagonal blocks \(cY,cY^*\).
Use unnormalized traces on the edge and vertex matrices during the calculation.
For directed edge coordinates let \(D\) copy a vertex value to its outgoing edges and let \(J\) reverse each edge, transporting its value by its signed label.
Thus \(J^2=I,\ \mathrm t J=0,\ D^*D=dI,\ D^*JD=A\).
The edge matrix \(B=(DD^*-I)J\) transports along an edge and then chooses any outgoing edge except the reverse.
Its trace at power \(m\) counts the signed cyclically nonbacktracking walks of length \(m\) closing with actual identity label, including repetitions.

As formal power series at zero,
\[
 \mathrm t\log(I-zB)
   = 2k(d/2-1)\log(1-z^2)
      +\mathrm t\log(I-zA+qz^2).
\]
Indeed factor \(I+zJ\) out on the right, using \((I+zJ)^{-1}=(I-zJ)/(1-z^2)\).
Passing the remaining rectangular product to the vertex coordinates gives
\(I-zD^*J(I+zJ)^{-1}D=(I-zA+qz^2)/(1-z^2)\).
Trace logarithms add for series starting at \(I\) by the derivative formula \(\mathrm t(M'M^{-1})\) and cyclicity.
Rectangular products can be interchanged inside the power traces by the same cyclicity.
The \(I+zJ\) term contributes \(kd\log(1-z^2)\) since there are \(2kd\) directed edges and all odd powers of \(J\) have trace zero.

Write \(N_l\) for the signed count with repetitions at length \(2l\), divided by \(2k\).
Using \(\log(1-2xu+u^2)=-2\sum_{m\ge1}T_m(x)u^m/m\), obtained by factoring at \(x=\cos v\), gives
\[
       N_l=(q-1)+2q^l\,\frac{\mathrm t(T_{2l}(A/(2\sqrt q)))}{2k}. \tag{5}
\]
Subtract the free version.
The difference \(N_l-N_l^\circ\) counts precisely the walks detected by the two identity tests with repetitions still included, since the free generators can be specialized to the original labels.
Even polynomials of \(A\) have the same normalized trace as the corresponding polynomials of \(c|Y|\), by cyclicity on the two diagonal blocks.
Consequently (1) with \(N_l-N_l^\circ\) in place of \(C_l\) gives \(I_R(Y)-I_R(Y^\circ)\) exactly.

### Removing proper powers

Let \(U_j\) be the walk count in (5) for the actual labels with all signs made positive.
We show
\[
                    U_j\le C_{k,K}\,q^{2j}/j .                      \tag{6}
\]
For \(A_+\) the unsigned adjacency, use its normalized spectral measure \(\mu_+\).
For \(|x|\le d\),
\[
  |T_{2j}(x/(2\sqrt q))|
    \le 1+q^j \exp\big(-c_d j(1-x^2/d^2)\big)
\]
with \(c_d>0\).
On \(|x|\le2\sqrt q\) use the cosine bound.
Beyond it use the hyperbolic cosine formula with
\(\operatorname{arcosh}(d/(2\sqrt q))=\tfrac12\log q\) and integrate the derivative \(1/\sqrt{x^2-4q}\) from \(|x|\) to \(d\), where it is bounded below by \(1/d\).
By (5) it suffices to show
\[
             \mu_+\{1-x^2/d^2\le u\}\le C_{k,K}u
                  \qquad(0<u\le1),
\]
since integrating the exponential then gives \(O_{k,K}(1/j)\).

In the graph with the auxiliary free group \(\|A_+\|\le d-\epsilon\) for an absolute \(\epsilon>0\).
Indeed the three diagonal pairs contribute \(2(I+a+b)\) on each input.
The squared norm of \((I+a+b)\xi\) for a unit vector is nine minus the sum of squared differences among \(\xi,a\xi,b\xi\).
The two differences from \(\xi\) cost at least \(4-2\sqrt3\) by the [free tree estimate used in C1483](Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends), so this block has norm strictly below six.
Every remaining row and column has coefficient sum \(d-6\), bounding the remaining norm by Cauchy–Schwarz.

For the two other constructions consider \(M=\sum_{s\in S}p_s s\) with probabilities \(p_s\ge 1/d\).
Take the spectral projection \(\pi\) of \(I-M^*M\) through \(u\) and put \(b_0=\tau_G(\pi)>0\), the zero case being immediate.
From the squared differences of the translates of \(\pi\),
\[
   \frac12\sum_{s,t\in S}p_s p_t
                    \|(s-t)\pi\|_2^2 \le u b_0 .
\]
Thus every element \(g\) of the ball of radius \(r\) in \(S^{-1}S\) satisfies
\(\|(1-g)\pi\|_2\le rd\sqrt{2ub_0}\) by telescoping.
For \(r=\lfloor(2d\sqrt{2u})^{-1}\rfloor\) we get \(|\tau_G(g\pi)|\ge b_0/2\) by pairing with \(\pi\).
Parseval bounds the ball size by \(4/b_0\).
The same ball has at least \((1+\lfloor r/2\rfloor)^2\) elements.
In fact a nontrivial generator \(h\) has infinite order, and \(\langle h\rangle\) has infinite index.
The connected infinite coset graph on left cosets has at least \(1+\lfloor r/2\rfloor\) vertices in that smaller radius.
Multiplying each representative on the right by \(h^i\), \(0\le i\le\lfloor r/2\rfloor\), gives the claimed distinct elements.
This proves \(b_0\le C_K u\).
For the unpadded scalar take \(p_s=|Y_s|/d\), so the law of \(x^2/d^2\) is that of \(M^*M\).
For the completion using \(S\) take the uniform probabilities.
The unsigned input-to-output matrix divided by \(d\) has form \(T=\gamma(I_k\otimes M)+(1-\gamma)V_0\) with \(\gamma=2|S|/d\) and \(\|V_0\|\le1\) by the remaining row and column sums.
Convexity of squared norm gives \(I-T^*T\ge\gamma I_k\otimes(I-M^*M)\).
Thus the normalized trace through \(u\) of the former is bounded by the scalar trace through \(u/\gamma\) of \(I-M^*M\), by intersection with the complementary spectral space.
Since the law of \(x^2/d^2\) is now that of \(T^*T\), this proves the required bound and (6).

Every repeated walk counted by the difference in (5) has a shorter period \(2j\) with \(j\mid l,\ j<l\), since a period returns to its starting type.
Its period has identity label by torsion-freeness, including in the auxiliary direct factor.
Keeping the marked start, each shorter walk determines its repetition.
Thus
\[
   \sum_{1\le l<R} q^{-l}\left|N_l-N_l^\circ-C_l\right|
      \le \sum_{1\le j<R/2} U_j\sum_{m\ge2}q^{-mj}
      \le C_{k,K}(1+\log R).                                         \tag{7}
\]
This proves (3) by (2).

### The omitted logarithm

For \(x\in[0,1]\), \(f_{2R}(x)=f_R(x)\cos^2(R\arcsin x)\).
Consequently the differences \(I_{2^n}-I_{2^{n+1}}\) are nonnegative and vanish on the kernel.
At \(x>0\) the sum of these scalar differences with weights \(n+1\) is \(\sum_{n\ge0}f_{2^n}(x)\), by summing the telescoping tails.
It is \(\log_2(1/x)+O(1)\) uniformly.
Indeed for \(2^n x\le1\) the difference from one is \(O((2^n x)^2)\) by the sine expansion and \(x\le\arcsin x\le\pi x/2\).
For \(2^n x>1\) sum the bound \(1/(2^n x)^2\).
Integration proves (4) with these nonnegative differences in place of the absolute differences of \(J\), since the scaling contributes at most \(\log_2(d/c)\).
For the free comparison this weighted sum is uniformly bounded by the [integral determinant bound for sofic groups in C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
A finite ball of a free group can be modeled by extending the partial generator permutations on a larger ball to permutations and using their finite image group with its regular action.
Indeed every nonempty reduced word in the chosen ball moves the identity in the larger ball.
The auxiliary factor does not affect the operator.
Finally (3) costs at most \(O_{k,K}(\sum_{n\ge0}(n+1)^2/2^n)\) in the weighted sum by the reverse triangle inequality.
This proves (4).

### A rate at fixed width

Suppose \(Y\) is injective.
With the same comparison on the distinct labels of the matrix,
\[
      I_R(Y^\circ)\le C_{k,K} R^{-\alpha},\qquad
       \alpha=1/k.                                                   \tag{8}
\]
Write \(Y=\sum_{g\in S}Y_g g\) with integral coefficient matrices \(Y_g\).
The free Haar pencil \(Y^\circ=\sum_{g\in S}Y_g u_g\) is injective by [C976 (1)](Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left).
Indeed with scalar coefficient algebra and zero constant term it attains the upper rank bound there, and the assignment \(u_g\mapsto g\) already has rank \(k\).
This argument only compares evaluations and does not assume that a map of von Neumann algebras exists.
Since the support uses positive letters of length one, [C1740 (2)](Yin_C_A1740_v1.md#statement) with \(r=k\) and word length bound one gives positive singular mass \(O_{k,K}(t^{1/k})\) through \(t\).
The constant can be taken uniformly because the finite list of integral coefficient matrices has only finitely many possibilities up to renaming the generators.
Rescaling by \(c/d\) preserves the bound with a changed constant.
Use it first through \(1/R\) and then on the intervals \((2^j/R,2^{j+1}/R]\) in the scaled variable for \(j\ge0\).
On each such interval \(f_R\le 2^{-2j}\), so summing the geometric series gives (8).

### Consequences for the arithmetic transfer

Take the actual columns of [C2006](Yin_C_A2006_v1.md#the-finite-input-columns) for the unit-interval profile.
Write \(\Gamma\) for the given subgroup, \(V\) for the \(N\)-by-\(D\) input array and \(P\asymp\sqrt L\) for the arithmetic parameter.
Keep \(k,K\) fixed, \(G\supseteq\Gamma\) torsion-free and \(Y\) injective as above.
Map input \(i\) into one of the \(k\) coordinates by left translation by \(w_i\), requiring only distinct pairs of coordinate and coset \(w_i\Gamma\).
This gives an isometry \(W\) of right \(\Gamma\)-spaces.
Suppose
\[
                        \|YWV\|_{2,\Gamma}\le e^{-a_0 L}              \tag{9}
\]
for a fixed \(a_0>0\), using the summed trace on the initial \(D\) coordinates.
In particular the scalar divisibility of [C2006 (2), (5)](Yin_C_A2006_v1.md#statement) gives (9) for every fixed \(0<a_0<\theta/2\) and sufficiently large \(L\).
The same applies to divisibility of every entry of the collected \(k\)-row output by \(h^m\) on the right, with \(h,m,\theta\) from that statement.
Indeed each output entry uses a subset of the input rows with boundedly many signed translations per row.
The support and unsigned coefficient estimates for [C2006 (12)](Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent) therefore hold entrywise, with the same denominators.
There are polynomially many entries and collection in distinct output cosets preserves the sum of squared norms.

Put \(\beta=5\cdot10^{-10}\).
For all sufficiently large \(L\) and every integer in the indicated range we have
\[
 \boxed{\quad
       J_R\ge c_0 P^{-1+\beta},\qquad
       \sum_{1\le l<R} q^{-l}|C_l|\ge c_1 R P^{-1+\beta},
       \quad
       P^{(1-\beta/2)/\alpha}\le R\le \exp(a_0 L/4).
       \quad}                                                        \tag{10}
\]
The constants are positive and may depend on \(a_0,k,K\) and the original circuit choices.
For scalar \(Y\) the unpadded construction applies automatically here.
Thus at \(R=\lceil P^{1-\beta/2}\rceil=o(P)\) the weighted sum of absolute signed counts must already grow at least as \(P^{\beta/2}\).
Some primitive cyclic walk of length \(<2R\) has to give an actual relation which survives free reduction as a nonempty word.
At fixed larger width the lower endpoint in (10) is still polynomial.
In both cases the requirement persists far beyond that endpoint.

The first primitive identity detected by \(C_l\), counting walks before summing the signs, must in fact have length \(O_{k,K,a_0}(P^{k(1-\beta)})\) for the fixed circuit.
Also put \(B_R=R P^{-1+\beta}\) in the range of (10).
There must be at least
\[
                   c_2 B_R^2/\log(2+B_R)
\]
distinct primitive directed edge sequences up to rotation and reversal contributing to the identity test, even when restricted to lengths \(2l\) with \(q^l\ge c_3 B_R\).
Here \(c_2,c_3>0\) have the same allowed dependences as in (10).
For an unpadded scalar with coefficients of modulus one these are distinct cyclic alternating strings of formal labels \(u_g^{\pm1}\) up to the stated symmetries, with the exponent recording orientation.
With repetitions of a coefficient the bound counts edge occurrences as distinct choices.

Indeed use the partial isometry \(U\) of [C2023 (1)–(2)](Yin_C_A2023_v1.md#concentration-at-the-first-stages).
Specifically \(U=V\pi(\pi V^*V\pi)^{-1/2}\), with inverse on the initial corner of summed trace \(d_0=2D/3\), and its right multiplier is a contraction because of the distinguished entries in \(V\).
There is a set \(I\) of \(n\le C D P^{1-\beta}\) early input rows with \(\|(1-E_I)U\|_{2,\Gamma}\le e^{-P}\), where \(E_I\) keeps precisely those rows.
These facts concern only the given array.
The original trace comparison applies with
\(Q=\mathbf1_{[0,\exp(-a_0 L/2)]}(|Y|)\).
In detail \(\|(1-Q)WU\|_{2,\Gamma}\le e^{-a_0 L/2}\) by (9).
In particular
\[
   \mathrm t_\Gamma(E_I W^* Q W E_I)
      \ge \|QWE_I U\|_{2,\Gamma}^2
      \ge \left(\sqrt{d_0}-e^{-a_0 L/2}-e^{-P}\right)^2
      =d_0-o(1).
\]
The first inequality uses \(UU^*\le I_N\), and the last equality uses the polynomial bound on \(D\) in C2006.
Each diagonal at a coordinate and coset contributes at most \(k\) times the normalized trace of \(Q\).
Thus the normalized mass is at least \(c' P^{-1+\beta}\).
This excludes virtually cyclic \(H\) at every width, since after a common left translation the matrix is over \(H\), and [C1895 (6)](Yin_C_A1895_v1.md#small-positive-mass-on-subgroups-of-polynomial-growth) would bound this mass by \(O_K(1/L)\).
On the small interval defining \(Q\), \(f_R(c x/d)\ge1/2\) uniformly up to the upper endpoint of (10) by the sine formula.
Consequently \(I_R(Y)\ge c' P^{-1+\beta}/2\).
Both errors in (3) and (8) are \(o(P^{-1+\beta})\) throughout the range.
This proves the first assertion of (10) and (2) gives the other one.

For the first identity take \(R=\lceil A P^{k(1-\beta)}\rceil\) with a sufficiently large fixed \(A\).
Then (8) is strictly below the lower bound for \(I_R(Y)\).
The exact comparison after (5) needs at least one identity of length \(<2R\) absent in the free comparison.
If it is a repetition, its shortest period still closes in the actual group by torsion-freeness and cannot close in the free comparison.
This proves the asserted length bound without the error in (3).

For the number of classes there are at most \(2kd q^{2l-1}\) marked walks before testing the endpoint.
Consequently the contribution to the second sum in (10) from \(q^l<c_3 B_R\) is at most \(C_K c_3 B_R\) by a geometric sum.
Take \(c_3\) sufficiently small to leave at least \(c_1 B_R/2\).
Each remaining class contributes at most \(4l q^{-l}\), since there are at most \(2l\) rotations in each direction and \(2k\ge1\).
This bound is \(O_{k,K,a_0}(\log(2+B_R)/B_R)\) for \(q^l\ge c_3 B_R\) because \(q\ge2\).
Division gives the required number.

### Simultaneous translations among the early inputs

In the scalar situation of (9) set
\[
    A_R=f_R(c|Y|/d),\qquad \rho_R=\tau_G(A_R),\qquad
    m(g)=|\{j\in I:g w_j\Gamma\in\{w_i\Gamma:i\in I\}\}|.
                                                                    \tag{11}
\]
The comparison below concerns actual products of colors with no auxiliary factor.
Since \(A_R\) is a polynomial of degree at most \(R-1\) in \(Y^*Y\), its coefficients are supported on products of at most \(R-1\) letters from \(S^{-1}S\).
Fix any set \(E\subset G\) for which the restriction of the Fourier coefficients of \(A_R\) to \(E\) gives an operator of norm at most \(1/4\).
One can always take any set of cardinality at most \(1/(4\rho_R)\), since positivity bounds each coefficient by \(\rho_R\).
For \(1\le R\le \exp(a_0 L/4)\) put
\[
     F=\{g\notin E:\widehat A_R(g)\ne0,\quad m(g)\ge d_0/(16\rho_R)\}.
\]
Then for all sufficiently large \(L\)
\[
 \boxed{\qquad
    \sum_{g\in F}m(g)|\widehat A_R(g)|^2\ge d_0/4,\qquad
    \left\|\sum_{g\in F}\widehat A_R(g)\lambda_G(g)\right\|\ge 1/2-o(1).
       \qquad}                                                      \tag{12}
\]
In particular, beyond the range of boundedly many exceptional labels, many translations must recur on large sets of inputs whenever \(\rho_R\) is small.
More precisely any bound \(\|\sum_{g\in F}z_g\lambda_G(g)\|\le C\|z\|_2\) for arbitrary scalar coefficients requires \(C\ge (1/2-o(1))/\sqrt{\rho_R}\).
Thus covering \(F\) by left or right translates of sets that freely generate their subgroups requires at least \((1/16-o(1))/\rho_R\) sets.
Indeed on such a free set one may take \(C=2\), the degree-one case of [Haagerup's inequality, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain).
In its free subgroup split the action of each generator into the part on reduced words starting with its inverse and the remaining part.
The first parts have disjoint initial subspaces, giving the bound \(\|z\|_2\) by Cauchy–Schwarz.
The remaining parts have disjoint final subspaces, giving the same bound by summing squared norms.
Pass to the ambient group by right cosets and translate by unitaries.
For \(r\) such sets partition the covered support among them and sum the estimates by Cauchy–Schwarz to obtain \(C=2\sqrt r\).

To prove (12) collect the early rows of \(U\) in the group von Neumann algebra as a row \(X\) with entries \(X_j=\sum_{i\in I}w_i U_{ij}\), \(1\le j\le D\), using the subgroup inclusion.
Put \(Z=XX^*\).
The summed squared norms of this row equal those of \(WE_IU\) by evaluating on the \(D\) identity vectors, so \(\tau_G Z=d_0-o(1)\).
The same equality applies after multiplying on the left by any bounded group von Neumann algebra element.
By the spectral estimate for \(Q\) above and uniform convergence of the Fejér polynomial to one on the interval defining \(Q\) in the stated range of \(R\),
\(\tau_G(A_R Z)\ge (1-o(1))d_0\).
Here truncation to early inputs occurs after testing \(Q\) on the full array.

Write \(B=E_I UU^*E_I\), viewed on the \(n\) retained coordinates.
It is a positive contraction of trace at most \(d_0\).
We have
\[
   Z=\sum_{i,j\in I} w_i B_{ij}w_j^{-1},\qquad
   \sum_{g:m(g)>0}\frac{|\widehat Z(g)|^2}{m(g)}
                   \le\sum_{i,j}\|B_{ij}\|_2^2\le d_0 .
\]
Indeed a given coefficient receives exactly \(m(g)\) possible terms, one per eligible \(j\) with its unique \(i\), and every subgroup coefficient occurs in just one sum.
Cauchy–Schwarz and Parseval give the bound, with zero contribution at \(m(g)=0\).
Since \(Z=Z^*\), the pairing \(\tau_G(A_R Z)\) sums \(\widehat A_R(g)\overline{\widehat Z(g)}\).
The part on \(E\) contributes at most \(d_0/4\) in absolute value by the norm assumption and positivity of \(Z\).
The part outside \(E\cup F\) contributes at most
\(\sqrt{d_0}\sqrt{d_0/(16\rho_R)}\|A_R\|_2\le d_0/4\), since \(A_R\) is a positive contraction.
Thus the contribution on \(F\) is at least \((1/2-o(1))d_0\) in absolute value.
The operator norm bound follows by positivity of \(Z\), and Cauchy–Schwarz gives the weighted bound with \(1/4-o(1)\) in place of \(1/4\).
For the exact constant in (12), when \(F\) carries less than \(d_0/4\) in weighted square norm, use Cauchy–Schwarz once on the whole complement of \(E\).
It would contribute at most \(d_0\sqrt{1/4+1/16}\), contradicting the lower bound \((3/4-o(1))d_0\) there.

If \(\rho_R\) stays bounded away from zero along a transfer sequence with \(R\to\infty\), a torsion-free marked limit already violates the scalar kernel assertion.
Indeed pass to fixed nonzero coefficients on a fixed list of distinct labels and diagonalize the truth values of all word identities.
The limit quotient is torsion-free by testing each power and its root, and the labels remain distinct.
The singular laws converge weakly by moments on a common bounded interval.
Outside any fixed neighborhood of zero the polynomials in (11) tend uniformly to zero.
Testing closed intervals through zero and then shrinking them gives a positive kernel in the limit.
The nonzero coefficients give strictly positive rank there, hence a nonintegral rank.
Thus under scalar injectivity on all torsion-free groups, (12) forces arbitrarily many distinct products moving at least \(d_0/(16\rho_R)\) early inputs back among those inputs.
It also excludes a uniform square-norm to operator-norm bound on those products.

The closed-walk condition concerns the support of the candidate matrix.
The simultaneous translation condition also uses the actual input placements, without a bound on the number of output cosets.
It leaves open highly repeated translations with large operator norms on their span, and the primitive counts may undergo large cancellations.
No general existence or impossibility of such a transfer is established here.

## Current assessment

[Selected decision](#decision-reviewed-primitive-walks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:32 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Primitive walk formula (1)–(4) with the three graph conventions, rate (8), and the scale, length, multiplicity, translation and marked-limit tests under (9). |
| argument | [Argument](#argument) | The formal edge calculation, spectral controls of repetitions, normalization of the logarithm, free pencil estimate, transfer of small singular mass, Fourier concentration and all consequences. |
| dependency | [C1757](Yin_C_A1757_v1.md#decision-reviewed-local-squares) | The Fejér filter, with its elementary bounds and dyadic differences calculated here. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The spectral gap at the ends on the free tree for the three auxiliary pairs. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for a sofic group, applied to the free comparison. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | The free Haar maximum rank for a scalar-coefficient pencil. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive-word bound (2) for the free group singular mass. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The prescribed arithmetic columns and circuit context. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | The exact input columns and parameters, divisibility and coefficient bounds at the first missing power. |
| dependency | [C2023](Yin_C_A2023_v1.md#decision-reviewed-synchronized-cosets) | The partial isometry and the size and complementary mass estimates for the early rows. |
| dependency | [C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | The small positive spectral mass estimate on subgroups of polynomial growth. |
| support | [L16](../ledger/Yin_L_A0016_v1.md#a-finite-nonbacktracking-determinant-correction) | Bass determinant calculation for comparison and original attribution in GIL07. The signed graph formula here is proved directly. |
| support | [DR97 U005](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Attribution of the degree-one estimate, proved here by initial and final subspaces. |

### Decision reviewed-primitive-walks

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:38 |
| status | proved |
| reason | I accept the formula including its normalization at singular inputs and the two necessary tests on the arithmetic transfer. The fixed width and the placement of the actual input columns are essential in the applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Primitive walk formula (1)–(4) with the three graph conventions, rate (8), and the scale, length, multiplicity, translation and marked-limit tests under (9). |
| argument | [Argument](#argument) | The formal edge calculation, spectral controls of repetitions, normalization of the logarithm, free pencil estimate, transfer of small singular mass, Fourier concentration and all consequences. |
| dependency | [C1757](Yin_C_A1757_v1.md#decision-reviewed-local-squares) | The Fejér filter, with its elementary bounds and dyadic differences calculated here. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | The spectral gap at the ends on the free tree for the three auxiliary pairs. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for a sofic group, applied to the free comparison. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | The free Haar maximum rank for a scalar-coefficient pencil. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive-word bound (2) for the free group singular mass. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The prescribed arithmetic columns and circuit context. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | The exact input columns and parameters, divisibility and coefficient bounds at the first missing power. |
| dependency | [C2023](Yin_C_A2023_v1.md#decision-reviewed-synchronized-cosets) | The partial isometry and the size and complementary mass estimates for the early rows. |
| dependency | [C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | The small positive spectral mass estimate on subgroups of polynomial growth. |
| support | [L16](../ledger/Yin_L_A0016_v1.md#a-finite-nonbacktracking-determinant-correction) | Bass determinant calculation for comparison and original attribution in GIL07. The signed graph formula here is proved directly. |
| support | [DR97 U005](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Attribution of the degree-one estimate, proved here by initial and final subspaces. |
| review | [R2020](../audits/reviews/Yin_R_A2020_v1.md#finding) | Independent review of the signed graph calculation, repetition bound, spectral and arithmetic comparisons and simultaneous translations, with the direct source interfaces. |
