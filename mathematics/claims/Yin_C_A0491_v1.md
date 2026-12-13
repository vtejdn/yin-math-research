---
author: Yin
---

# Small singular values of circuits over torsion-free groups in the presence of a half projection

This argument was developed for Yin by the main agent on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract), [S24](../strategies/Yin_S_A0024.md#route) and [S25](../strategies/Yin_S_A0025.md#route).
A fixed rational projection of trace \(1/2\) lets us replace the finite groups in the [circuit construction of C482](Yin_C_A0482_v1.md#statement).
Two free projections implement a change of one bit up to similarity.
Independent commuting copies of the original projection record the steps of a computation.
All permutations of the copies are implemented by groups without torsion.

## Statement

Let \(\mathsf A\) be [complex strong Atiyah for all torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract).
Let \(\mathsf{DC}_{\rm tf}\) mean that each square integral group-ring matrix on each torsion-free group has finite logarithmic determinant with zero omitted.
Use left convolution and the trace summed on matrix diagonals.
For a size \(k\) matrix \(A\) write
\[
 b_A(u)=\operatorname{Tr}\mathbf1_{(0,u]}(|A|),\qquad
 L(A)=\int_0^1 b_A(u)\,\frac{du}{u}.
\]
Take either \(n=k\) if every row and column of \(A\) has sum of absolute coefficients at most three, or \(n=2k+3s\) for a circuit of \(s\) additions of at most two signed translates as in [C482](Yin_C_A0482_v1.md#statement).
In the following bounds \(k\ge1\).
Set
\[
 d=\max(1,\lceil\log_2 n\rceil),\qquad
 H(n)=n(d+1)^2\big(1+\log(d+1)\big)^4 .
\]

Assume there is a finitely generated torsion-free group \(P\) with a projection \(p\) of trace \(1/2\) in the division closure of \(\mathbb QP\) in the affiliated algebra.
This condition is equivalent to failure of \(\mathsf A\).
Then the following conclusions hold.

1. There are a fixed integral word matrix \(Y\) and fixed constants \(C,a\ge1\) such that for every integral input \(A\) over a torsion-free group, some torsion-free marking satisfies
   \[
                   b_Y\big(a(16d)^d u\big)
                        \ \ge\ \frac{b_A(u)}{C H(n)}
                                         \qquad(u>0).                \tag{1}
   \]
   The new group may depend on the input.
2. In this class \(\mathsf{DC}_{\rm tf}\) is equivalent to a uniform estimate \(L(A)\le C' H(n)\) with a finite constant independent of all the inputs.
   Unbounded ratios give a finitely generated torsion-free group with an injective positive integral Gram matrix of determinant zero.
3. Under \(\mathsf{DC}_{\rm tf}\) and the projection hypothesis, (1) of [C489](Yin_C_A0489_v1.md#statement) holds on all torsion-free groups, including the field and rational expression conclusions of its part 2.
   Ranks of fixed complex word matrices converge under torsion-free marked convergence.

In particular, **assuming just \(\mathsf{DC}_{\rm tf}\)**, each of \(\mathsf A\) and its [finitely presented version](../tasks/Yin_T_A0004_v1.md#contract) is equivalent to its own version over \(\overline{\mathbb Q}\).
For this last conclusion the projection assumption will be discharged by cases.
The proof gives neither individual determinant class nor failure of \(\mathsf A\).

## Argument

By [C414, (4)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections), failure of \(\mathsf A\) supplies the indicated \(P,p\).
Conversely such a projection gives a noninteger rank over the integral group ring by [actual Schur realization](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison), since rank changes by the integer pivot size and clearing scalar denominators preserves it.
Fix a rational expression for \(p\) using actual affiliated inverses.

All groups below are built using direct products, free products, semidirect products with free groups and HNN extensions along isomorphisms of subgroups.
These operations preserve torsion-freeness.
For the HNN step, the [normal form](Yin_C_A0377_v3.md#normal-form-source) embeds the base and a cyclically reduced word of positive stable-letter length has reduced positive powers of increasing length.
A shortest stable-letter representative up to conjugacy is cyclically reduced, since a pinch across the ends could be removed after cyclic permutation.
The free product case uses the ordinary reduced word argument.
We can start with the finitely generated group of the input and the circuit labels.
We always use right cosets to preserve the spectral measures of the original group under subgroup inclusion.

### A bit and its two directions

In \(P*P\) use the copies \(p,q\) and put
\[
        r=2p-1,\qquad s=2q-1,\qquad
        B=(s-rsr)/2=(1-p)sp+ps(1-p).
\]
The product \(rs\) is Haar unitary since all its nonzero moments are traces of alternating products of centered letters in the free factors.
Indeed the assertion for centered group-ring sums follows by the reduced words, and separate normality in each entry extends it to the von Neumann algebras.
Since
\[
               B^2=(2-(rs)^2-(sr)^2)/4 ,
\]
\(R=|B|\) has the distribution of \(|\sin\theta|\) for uniform angle \(\theta\).
It has zero kernel and \(\tau\{R<x\}\le x\) for \(0\le x\le1\), by the chord bound for the sine on \([0,\pi/2]\).
The self-adjoint unitary \(U=\operatorname{sgn}B\) interchanges \(p\) and \(1-p\) since \(rBr=-B\).
Both \(U\) and \(p\) commute with \(R\).
With \(D_0=p+R(1-p)\) we have
\[
        F=Bp+B^{-1}(1-p)=D_0 U D_0^{-1}.                           \tag{2}
\]
On the \(p\) input the right side is \(RU\), and on \(1-p\) it is \(UR^{-1}\).
Only \(F,p\) are used as instructions.
Both are given by fixed actual rational expressions.

Take \(d\) commuting copies, with an infinite cyclic generator rotating their positions, in
\(K=(P*P)^d\rtimes\mathbb Z\).
Write \(D=2^d\), use subscripts \(j\) for bit positions and let
\[
              E=\prod_{j=1}^d \mathbf1_{[1/(16d),1]}(R_j),
              \qquad D_*=\prod_{j=1}^d (D_0)_j .
\]
Then \(\tau(E)\ge15/16\) by the union bound.
The projection \(E\) commutes with the rotations, all \(p_j,U_j,F_j\) and \(D_*\).
On its range, \(D_*\) has norm at most one and inverse norm at most \((16d)^d\).

The products of the bit projections \(p_j,1-p_j\) give the \(D\) addresses.
On the \(E\) corner the commuting flips \(U_j\) give matrix units between these addresses, as in [C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations).
More explicitly, with \(p_0=\prod_j p_j\) and \(U^i=\prod_j U_j^{i_j}\) the units are \(E U^i p_0 U^l\) for bit strings \(i,l\).
Their diagonal traces all equal \(\tau(E)/D\).
In the direct product with the input group \(G\) this gives a copy \(\Phi\) of \(M_D(\mathcal N(G))\) with trace multiplied by \(\tau(E)/D\).
Using \(F_j\) in place of \(U_j\) implements conjugation of this copy by \(D_*\).

### A sequence of instructions

Use the [circuit elimination and five matchings of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column).
This produces a size \(D\) square matrix \(A'\) with \(b_{A'}(u)\ge b_A(u)\), a sum over five colors of permutations times diagonal matrices with entries zero or signed elements of \(G\).
We explain how to apply the five terms in parallel by at most \(T_0=C_0(d+1)^2\) steps for an absolute positive integer \(C_0\).
Each step on each color is a matrix of size three.
The entries are drawn from a fixed finite collection of formulas, each using a fixed number of variable **group elements**, sums, products and a fixed list of rational operators independent of the instruction.
We require no inverse of a variable entry.

Adjoin an independent infinite cyclic group with generator \(z\).
Use the [list construction of C482, (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) over \(G\times\langle z\rangle\times K\), fixing \(K\times\langle z\rangle\).
For a list \(g_i\in G\times\langle z\rangle\), take free letters \(a_0,a_1,x\), the binary words \(w_i\) of length \(d\), and a stable letter \(h\) satisfying
\[
     h c_i h^{-1}c_i^{-1}=g_i,\qquad c_i=w_i x w_i^{-1}.
\]
The same free letters can serve all the lists, with separate stable letters.
The two free subgroups in the HNN construction are detected by the free factor and commute with the group to be fixed.
The operator \(a_0 p_j+a_1(1-p_j)\) supplies a letter, and the formula with the inverse letters supplies its inverse.
Thus each diagonal list can be applied in \(4d+4\) steps, also when the stable letter changes from one list to another.
These factors commute with \(D_*,E\).
For a Boolean indicator, read \(z\) for true and the identity otherwise, subtract the identity and divide by two.
This gives the indicator times \(h_z=(z-1)/2\), a central contraction in this group with zero kernel by the infinite order of \(z\).

Starting with one input and two zero registers, apply the list of unsigned group elements with identity at the unused edges.
Copy the result to the two spare registers and apply the two scaled indicators of the positive and negative edges to these copies, keeping the original for the subtractions in the indicator formulas.
Return their difference in the first register and zero the others.
For the permutation use the [alternating routing proof of C482](Yin_C_A0482_v1.md#permutations-and-the-number-of-steps).
Using empty layers as necessary there are exactly \(2d-1\) layers, each interchanging a selected set of pairs that differ in bit \(j\).
On one layer apply its scaled indicator to a copy of the input \(u\) to obtain \(v\), and return \(h_z u+(F_j-1)v\) with the other registers zero.
The indicator is constant on each of the pairs.
Equation (2) gives the desired similarity on the whole layer with one additional factor of \(h_z\).
The fixed bit expressions at other positions are conjugates of the first by powers of the rotation, with each power a single group label.
This proves the claimed step count and the assertion about the formulas.

Call the group after these list constructions \(H_1\).
The inverses inside the formulas above can all be evaluated in advance on fixed group generators, including the inverses in the first bit.
Conjugation by a variable group label uses that label and its group inverse.
Let \(e=(1,0,0)^{\mathsf T}\).
Pad by identities to any length \(T\ge T_0\), writing \(R_{t,i}\) for the instructions at times \(0\le t<T\), colors \(1\le i\le5\).
On \(E\),
\[
                \sum_{i=1}^5 e^*R_{T-1,i}\cdots R_{0,i}e
                      =h_z^{2d} D_*\,\Phi(A')\,D_*^{-1}.                    \tag{3}
\]
Every step is bounded on this corner.

### Recording the times by permutations of independent bits

For \(b\) independent copies of \(P\) we use the commuting projections given by \(p\) at the \(b\) sites.
Products of each projection or its complement form the partition into bit strings, all of trace \(2^{-b}\).
Adjoining free generators acting by prescribed permutations of the sites implements the same permutations of the bit positions by conjugation.
The generators themselves have infinite order.

We can choose \(m=O((1+\log(d+1))^2)\), \(T_0\le T<2T_0\) and a permutation of \(m\) positions of order \(T\) for which at least an absolute positive proportion of the bit strings have orbit length \(T\).
Here is a construction.
For \(l=\lceil 6\log_2(2T_0)\rceil\), the least common multiple of \(1,\ldots,l\) is at least \(2^l/(l+1)\).
Indeed every binomial coefficient of order \(l\) divides it, since each prime power up to \(l\) contributes at most one to the factorial valuation difference at that prime.
Discarding its power of two leaves an odd product of distinct maximal odd prime powers at least \(T_0\).
Take the prefix just before reaching \(T_0\) and multiply it by the least power of two making the product at least \(T_0\).
This last power is at most \(2l\).
The resulting product is \(T\).
Use the individual prime powers as disjoint cycle lengths, with sum \(m\le l^2+2l\).
For a length \(b=p_1^a\), failure of full period on that cycle means invariance under the shift by \(b/p_1\), of probability \(2^{-b+b/p_1}\le2^{-b/2}\).
Independence and distinct lengths give probability at least
\[
                        c_0=\prod_{b=2}^\infty(1-2^{-b/2})>0
\]
that all cycles have full period, hence the whole string has period \(T\).

Adjoin a direct factor \(P^m\rtimes F(S,\sigma)\), with \(S\) implementing this permutation and \(\sigma\) rotating through all \(m\) positions.
Write \(f_y\) for the time projections indexed by strings \(y\in\{0,1\}^m\).
On each orbit of length \(T\), choose a starting string and assign times \(0,\ldots,T-1\) in the order of conjugation by \(S\).
Denote the sum of the time projections on these orbits by \(E_t\), of trace at least \(c_0\).
We want one operator applying \(R_{t,i}\) on the strings assigned time \(t\), and another testing the starting strings.
Even though the list lengths vary, a fixed number of formulas will suffice.

### Computing a power by a cyclic shift

We give a formula used twice to read time addresses.
Suppose \(V\) acts by a cyclic shift on \(b\) sites and \(P_0\) marks the first site.
More precisely let \(P_j=V^j P_0 V^{-j}\) be commuting projections with \(P_b=P_0\), and set \(Q_0=V^{-1}P_0V\).
Let \(C\) commute with them and \(V\).
On the projection
\[
                 \Pi=P_0\prod_{j=1}^{b-1}(1-P_j)
\]
we want \(C^b\).
Use the fixed expression
\[
 \mathcal W(V,b,P_0,C)
       = V^{1-b} C Q_0\big(1-VC(1-Q_0)\big)^{-1} P_0 .              \tag{4}
\]
The power \(V^{1-b}\) is one group label.
When using this formula in a larger algebra, the marker properties need only hold on a reducing corner for the displayed operators.

In both uses the shift \(V\) generates the infinite cyclic quotient of a separate semidirect factor.
Its degree character fixes \(P_0,C\) and sends \(V\) to \(\lambda V\) for any \(|\lambda|=1\).
Thus the inverse in (4) exists globally in the affiliated algebra.
Indeed a nonzero kernel would imply uncountably many eigenvalues of \(VC(1-Q_0)\) by the trace-preserving character automorphisms.
Distinct eigenvalues have independent kernels on affiliated columns by finite Lagrange interpolation, so at most countably many can have positive dimension.
This argument applies also to a square affiliated input, and zero kernel gives invertibility in the finite affiliated algebra.

On the sum of sectors with exactly one marker, \(VC(1-Q_0)\) moves one step and is cut off at the last position, so its \(b\)-th power is zero there.
This sum reduces (4).
On it the geometric inverse starting in \(P_0\) reaches \(Q_0\) only at step \(b-1\), and the factor \(V^{1-b}\) undoes the shift.
Consequently \(\Pi\) reduces (4) and its restriction is \(C^b\) there.
For the other starting positions in this sum (4) is zero.

### Reading the addresses with two additional cyclic shifts

Take two more independent direct factors.
Put \(r_0=\lceil\log_2(2m)\rceil\), so \(\delta=2^{-r_0}\) lies in \((1/(4m),1/(2m)]\).
The first factor has \(r_0\) independent sites and an infinite cyclic generator \(V_0\) rotating them.
Use the first bit projection as marker in (4).
The event \(\Pi_0\) with just the first bit marked has trace \(\delta\).

The second factor has \(m\) rows of \(r_0\) independent sites each, with commuting infinite cyclic generators \(V_1\) shifting rows and \(\rho\) rotating columns.
We use this factor to make a mark of probability \(\delta\) on each row.
With \(p_{00}\) the projection in row zero and column zero, use (4) on the first factor with \(b=r_0,\ C=\rho p_{00}\).
Call the result \(W_0\).
On \(\Pi_0\) it acts by \((\rho p_{00})^{r_0}\).
Consequently the expression \(P_1=W_0^*W_0\) is on this corner the product of the bit projections in row zero, since the total rotation \(\rho^{r_0}\) cancels.
The \(m\) row marks obtained by shifting with \(V_1\) there are independent, with probability \(\delta\) each.
Off this corner we only use the displayed expression as an affiliated operator.
The shifts \(V_1\) and \(V_0\) act on different direct factors.

Let \(\Pi_1\) inside \(\Pi_0\) specify that row zero alone is marked.
Its trace in the two factors satisfies
\[
           \operatorname{tr}(\Pi_1)
               =\delta^2(1-\delta)^{m-1}\ge\frac{1}{32m^2}.         \tag{5}
\]
In fact \((1-\delta)^{m-1}\ge1-(m-1)\delta\ge1/2\).
Use this row mark in (4) with \(V=V_1,\ b=m\).

For the operator \(C\) in this second use, adjoin fresh free letters \(a'_0,a'_1,x'\) to the data group as a direct free-group factor, keeping all the site groups used for time and the two cyclic shifts in separate direct factors.
Take \(Z\) to be the first bit projection of the time factor and put
\[
                   C=\sigma\big(a'_0 Z+a'_1(1-Z)\big).
\]
Call the resulting (4) \(W_1\).
On \(\Pi_1\) we have
\[
                   W_1=C^m=\sigma^m\sum_y f_y w_y ,
\]
where the \(w_y\) run over distinct positive words of length \(m\) in the two letters, in the order of the bit tests with the later letters on the left.
Although \(\sigma^m\) is not the identity, it commutes with the \(f_y\) and the data group.

### An operator with fixed formulas

For any list \(g_y\in H_1\), use the same free-list construction again on \(H_1\times F(a'_0,a'_1,x')\), with no subgroup to be fixed.
The stable letters are adjoined in the data factor, so they commute with the three time and marker factors.
For a stable letter \(h'\) corresponding to this list put
\[
               D_g=h' W_1 x' W_1^* (h')^{-1} W_1 (x')^{-1} W_1^* .
\]
On \(\Pi_1\) this equals \(\sum_y f_y g_y\), since conjugating \(x'\) by \(W_1\) cancels \(\sigma^m\).
Thus we may read any fixed finite number of group labels varying with the time string, at the cost of one stable letter per list.
Their adjoints give the inverse labels on this corner.

The choice among the fixed instruction formulas can also be made by lists.
For a set of strings take \(g_y=z\) there and \(g_y=1\) elsewhere.
On \(\Pi_1\) the expression \((D_g-1)(z-1)^{-1}\) is exactly the projection onto that set of strings.
Here \(z-1\) has an actual affiliated inverse on the whole group.
Use these projections to sum the fixed, separately evaluated formulas with the indicated labels, assigning arbitrary labels where a formula is unused.
There are no inversions of a newly read label sum.
On \(\Pi_1 E_t\) we get a matrix \(R_i\) acting by \(R_{t,i}\) at each assigned time, and the marker \(P_{\rm start}\) of the starting strings.
Set \(Q_{\rm last}=S^{-1}P_{\rm start}S\).
The evaluated operators on \(\Pi_1 E_t\) reduce \(E\) because they are the actual instructions of (3).
The individual stable letters in the second list construction need not preserve \(E\).

Take the following square matrix of affiliated expressions, with five lower blocks of size three.
\[
  \mathcal B=
   \begin{pmatrix}
    0 & (e^* S^{-T} S Q_{\rm last}R_i)_{i=1}^5\\
    (P_{\rm start}e)_{i=1}^5 &
                  \displaystyle\bigoplus_{i=1}^5
                               (I-S R_i(I-Q_{\rm last}))
   \end{pmatrix}.                                                   \tag{6}
\]
The upper right is a block row and the lower left a block column.
Use \(S^{-T}\) as one group label.
The formula for \(\mathcal B\) has fixed size, a fixed number of group labels and a fixed rational expression independent of \(A,n\) and the original group.
Each of its inverses was justified on the full algebra.

On \(E\Pi_1 E_t\) all entries in (6) are bounded.
Indeed (3) uses only bounded instructions on \(E\), the time operators are now the specified projections and the shifts are unitary.
The shift \(S\) preserves the sum \(E_t\), and the entire corner reduces (6).
In the lower diagonal blocks the subtracted operators have \(T\)-th power zero there by the cut at the last position.
The geometric inverse applied to the lower left column accumulates the partial products at successive times.
The top right row keeps the last step and returns the output to the starting position.
The correction \(S^{-T}\) cancels every shift since \(S\) commutes with the data group.
Thus on this corner the Schur complement is
\[
            -P_{\rm start}\, h_z^{2d}D_*\,\Phi(A')\,D_*^{-1}.       \tag{7}
\]
There is one starting string per orbit and hence the fraction of all time strings used by (7) is at least \(c_0/T\).

### Comparison of the positive singular values

First, on \(E\) the rank of the right side of (3) equals that of \(\Phi(A')\), since \(h_z\) has zero kernel and \(D_*\) is boundedly invertible there.
The image by \(D_*\) of the spectral subspace of \(|\Phi(A')|\) up to \(u\), including zero, has the same dimension, and on it the norm of (3) is at most \((16d)^d u\).
Use the spectral dimension comparison of [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and subtract the equal nullities.
This gives a positive singular mass at least \(\tau(E)b_{A'}(u)/D\) at that threshold.

On the reducing corner in (6) the bounded triangular elimination gives the same inequality from (7) to (6), by [C448, (5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
The complementary time strings of zero output in (7) do not count as positive mass.
The two additional factors have trace at least \(c_0/T\) for the time starts and \(1/(32m^2)\) for \(\Pi_1\), independently of the data.
The additional summands off the reducing corner can only increase the positive mass.
We obtain
\[
           b_{\mathcal B}((16d)^d u)
                   \ge \frac{15\,c_0}{16\cdot32\,D T m^2}\,b_A(u).
                                                                    \tag{8}
\]

Finally realize the actual rational matrix (6) by a fixed group-ring matrix with rational coefficients and an affiliated invertible pivot block, as in [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Adjoints can be pushed to the letters, using \((F^{-1})^*=(F^*)^{-1}\).
Clearing a fixed positive denominator \(a\) gives the integral word matrix \(Y\).
To spell out the comparison even for an unbounded output, write
\[
          Y/a=\begin{pmatrix}D'&C'\\ B'&L'\end{pmatrix},
          \qquad \mathcal B=D'-C'(L')^{-1}B' .
\]
For \(P'\) the spectral projection of \(|\mathcal B|\) up to \(v\), including zero, the column \((P',-(L')^{-1}B'P')^{\mathsf T}\) has right support \(P'\).
Its closed image therefore has trace dimension \(\operatorname{tr}P'\).
Multiplying the column by \(Y/a\) gives \((\mathcal B P',0)^{\mathsf T}\), bounded with norm on each input \(\xi\) at most \(v\|P'\xi\|\).
On the domain of the column this is at most \(v\) times the norm of the column applied to \(\xi\), so the estimate extends to its closed image by boundedness of \(Y/a\).
Equal nullities by affiliated elimination give \(b_Y(av)\ge b_{\mathcal B}(v)\).
Since \(D\le2n,\ T<2C_0(d+1)^2\) and \(m=O((1+\log(d+1))^2)\), (8) proves (1).
Restrict to the subgroup generated by the fixed marking, preserving spectral measures.

### Consequences

Integrating (1) gives
\[
             L(A)\le C H(n)L(Y)+k\log\big(a(16d)^d\big) .          \tag{9}
\]
Indeed only the part up to \(1/(a(16d)^d)\) in the integral for \(A\) is needed on the right, and above it the mass is at most \(k\).
The last summand is \(O(H(n))\).
Under the half projection hypothesis, [C448, (1) and (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) turns unbounded \(L(Y)\) across torsion-free markings into one integral matrix on a finitely generated torsion-free group with infinite \(L\).
The [reduction in C461](Yin_C_A0461_v1.md#statement) then gives the injective positive integral Gram example in the same class.
Conversely all finite integral matrices have some finite circuit, so the estimate implies individual finiteness.
This proves part 2.

Suppose \(\mathsf{DC}_{\rm tf}\) and the projection hypothesis both hold.
A one-parameter rank drop at a transcendental parameter on a torsion-free group gives the circuits of [C488, (5)–(6)](Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form) on that group.
With the side length denoted here by \(l\), they have \(L\) at least a positive constant times \(l^3\) and circuit parameter at most \(O(l^{\log_2 7}\log(2l))\).
The reduction from algebraic to rational pencils there uses no determinant hypothesis.
Since \(\log_2 7<3\), the additional logarithmic factors in \(H\) leave the ratio unbounded.
This contradicts part 2, proving single-parameter maximality.
The direct powers used in [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) are torsion-free and so are their products with the free abelian groups in that proof.
Apply parts 1 and 2 there.
For marked convergence the integral input in the [last section of C489](Yin_C_A0489_v1.md#consequences-for-fields-and-marked-convergence) is just a uniform bound on \(L\) for each fixed word matrix, now supplied by (9) and part 2.
The proof for algebraic coefficients and the uniform interpolation for complex coefficients apply unchanged.
This proves part 3.

Finally assume only \(\mathsf{DC}_{\rm tf}\).
If \(\mathsf A\) holds then both integrality statements hold over both fields.
If it fails then we have the half projection and part 3 applies.
On every torsion-free group a complex rank is then a limit of algebraic ranks in the same size on that group.
The integers are closed, proving both equivalences.
This step makes no assertion about single-parameter maximality in the case where \(\mathsf A\) holds without a half projection.

## Current assessment

[Selected decision](#decision-reviewed-torsion-free-circuit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:38 |
| status | open |
| reason | The torsion-free realization, the three independent time factors, global pivot inverses and the conditional coefficient implications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed template for positive singular values, circuit bound, divergence criterion and the two definite field reductions conditional on torsion-free determinant class. |
| argument | [Argument](#argument) | Whole proof including free projections, similarity estimates, list evaluation, both uses of (4), the correction for infinite shifts and the final rank implications. |
| dependency | [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The actual half projection in a rational division closure under failure of complex strong Atiyah. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit elimination, matching and permutation routing, the two list constructions and the block computation being modified. |
| dependency | [C377](Yin_C_A0377_v3.md#normal-form-source) | HNN normal forms ensuring embedding and preservation of torsion-freeness. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual Schur realization by fixed matrices over the rational group ring. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The spectral dimension bounds and the conversion from unbounded logarithmic losses on a fixed template to an individual infinite loss. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unconditional implication from a divergence in the torsion-free class to an injective positive integral Gram example there. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | The size and logarithmic loss of the companion circuits under any transcendental rank drop, before their use on general groups. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | The induction, the closed rank lattice transfer and the proof of marked convergence with a new integral input. |

### Decision reviewed-torsion-free-circuit

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:45 |
| status | proved |
| reason | The two free copies give a controlled similarity and the cyclic shifts have global affiliated pivots. The trace losses give (1) and the circuit estimate. The two field equivalences use only torsion-free determinant class by splitting on the truth of complex strong Atiyah. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed template for positive singular values, circuit bound, divergence criterion and the two definite field reductions conditional on torsion-free determinant class. |
| argument | [Argument](#argument) | Whole proof including free projections, similarity estimates, list evaluation, both uses of (4), the correction for infinite shifts and the final rank implications. |
| dependency | [C414](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The actual half projection in a rational division closure under failure of complex strong Atiyah. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit elimination, matching and permutation routing, the two list constructions and the block computation being modified. |
| dependency | [C377](Yin_C_A0377_v3.md#normal-form-source) | HNN normal forms ensuring embedding and preservation of torsion-freeness. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual Schur realization by fixed matrices over the rational group ring. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The spectral dimension bounds and the conversion from unbounded logarithmic losses on a fixed template to an individual infinite loss. |
| dependency | [C461](Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unconditional implication from a divergence in the torsion-free class to an injective positive integral Gram example there. |
| dependency | [C488](Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | The size and logarithmic loss of the companion circuits under any transcendental rank drop, before their use on general groups. |
| dependency | [C489](Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | The induction, the closed rank lattice transfer and the proof of marked convergence with a new integral input. |
| review | [Independent finding R433](../audits/reviews/Yin_R_A0433_v1.md#finding) | Whole proof including the fixed expression, all reducing projections, the clock sizes, both determinant implications and the distinct hypotheses of the coefficient statements. |
