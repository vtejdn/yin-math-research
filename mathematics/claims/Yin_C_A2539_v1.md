---
author: Yin
---

# Logarithmic costs of Bernoulli choices from integral lamp rings

On 30 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S42](../strategies/Yin_S_A0042.md#route) I asked for a parallel test of the determinant bound on the Bernoulli action of [C2535](Yin_C_A2535_v1.md#statement) from bounds on the cyclic wreath products used in [C587](Yin_C_A0587_v1.md#statement).
This is a test of the extra hypothesis needed in the measured argument, even when the ordinary determinant sign holds for the entire tower.
The principal issue is the cost of the rational diagonal projections after Fourier transformation of finite lamps.
The parallel investigation obtained the estimates below.
I checked the height inequalities, the rounding for the simultaneous models, the lattice volumes and the Fourier extraction.

## Statement

For a countable torsion-free \(J\), suppose every group obtained from \(J\) by finitely many nonempty finite direct products and regular restricted wreath products by finite or infinite cyclic lamps satisfies \(D\), including \(J\) itself.
I tested the implication from this assumption to \(\mathsf B(J)\) of [C2535](Yin_C_A2535_v1.md#conclusions).
Here \(D\) requires \(\mathcal P\ge0\) on integral group-ring matrices of all sizes, using the left regular representation, its probability trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and the logarithm \(\mathcal P\) omitting zero.
An affirmative implication would let [C2536](Yin_C_A2536_v1.md#statement) handle arbitrary numbers of edge traversals with these vertex hypotheses.
If one allows arbitrary changes of representation, the simultaneous approximation of the translations and one bit in (3) is equivalent to soficity.
This prevents even the mixed star moments of the displayed four by four unipotent matrix from having such approximations on the indicated nonsofic examples.
In the fixed lamp representation, (6) computes the intersection of the integral measured ring with the approximation ring, and (4) and (7) give positive costs even for a single fair bit.
These assertions use the precise hypotheses below, including in (1)–(5) some without the tower or torsion restrictions.
The implication itself remains undecided.

## Argument

### A bound for projections of any size

Let \(H\) be countable and assume \(D(W)\) for \(W=\mathbb Z\wr H\).
Take any height of [C676](Yin_C_A0676_v1.md#statement) on \(W\) and its restriction \(h\) to \(H\).
Write \(M_H\) for the group von Neumann algebra and \(R_H\) for the actual star-regular closure of \(\mathbb QH\) in its affiliated algebra.
Use the graph cost of [C2401 (3)](Yin_C_A2401_v1.md#a-bound-for-contractions) and the logarithmic convergence of [C2423 (5)–(7)](Yin_C_A2423_v1.md#singular-counts),
\[
 q(X)=h(\operatorname{graph}X)-\tfrac12\mathrm t\log(I+X^*X),
 \qquad L(X)=\mathrm t\log(I+|X|),\qquad b_1(X)=\mathrm t\log^+|X|.
\]
In the definition of \(q\), \(X\) is over \(R_H\).
Use \(q\) also on the larger group with the chosen height there.
It is nonnegative, vanishes on integral matrices, is unchanged by taking adjoints and is subadditive under sums and products.
The cost of a direct sum is the sum of the costs by the graph formula.
It is bounded above by the cost \(a\) of each expression in [C2423 (8)](Yin_C_A2423_v1.md#the-ring-over-one-group).

For an orthogonal projection \(P\in M_n(R_H)\) put
\[
      p_i=\tau(P_{ii}),\qquad r=\sum_i p_i,\qquad s=\sum_i p_i^2 .
\]
Then
\[
            4h(P)\ \ge\ r\log(r/s)\ \ge\ \sum_i p_i(1-p_i),          \tag{1}
\]
with zero on the right of the first inequality when \(r=0\).
The same holds for the complementary projection.
There is no dimension factor in the constants.
The argument uses specialization as in [C2443](Yin_C_A2443_v1.md#the-commutator-with-one-lamp), with different powers on the different coordinates.

Indeed let \(u\) be the infinite cyclic lamp at the identity of \(H\), \(U=\operatorname{diag}(u^i)_{1\le i\le n}\) and
\[
                             A=I-P+UP.
\]
This matrix is injective.
At all lamps equal to one, \(A\) becomes \(I\).
For [C468 (1)](Yin_C_A0468_v1.md#statement), approximate \(P\) in trace square norm by uniformly bounded complex group polynomials over \(H\).
One may clip selfadjoint Fourier approximants into \([0,1]\) by continuous functional calculus and approximate each clipping by a polynomial.
Clipping decreases the squared distance to \(P\), by spectral decomposition of the approximant and \(0\le P\le I\).
The row degree sum is at most \(\sum_i i\) for all these approximants.
At fixed regularization the traces converge by polynomial approximation on a common bounded Gram interval.
The regularized logarithm of \(A\) is therefore bounded below by \(-\sum_i i\log 2\), which excludes a kernel of positive trace.
Only finiteness at each fixed \(n\) is used.

The integral row \([U,I]\) on \(\operatorname{im}P\oplus\operatorname{im}(I-P)\) has the same singular values on this domain as \(A\), via the isometry \(x\mapsto(Px,(I-P)x)\).
The height inequality gives \(\mathcal P(A)\ge-2h(P)\).
In the orthogonal splitting by \(P,I-P\) the matrix \(A\) is triangular with diagonal \(PUP\) on \(\operatorname{im}P\) and the identity on the complement.
The first diagonal is injective there, since a kernel vector can be completed using the identity block to give a kernel vector of \(A\).
Its range is dense in that corner by equality of the initial and final traces.
Thus [C675](Yin_C_A0675_v1.md#maps-between-subspaces) gives \(\mathcal P(A)=\mathcal P(PUP)\).
The expectation onto \(M_H\) of \(u^{-i}P_{ij}u^j\) is zero except for \(i=j\), when it is \(p_i\).
In fact the two nonzero lamp powers in \(u^{-i}g u^j\) occur at \(1,g\), so cancellation requires \(g=1\) and \(i=j\).
Consequently \(\mathrm t(PU^*PUP)=s\).
Concavity of the logarithm on the squared singular law of mass \(r>0\) gives
\[
                   -2h(P)\le\mathcal P(A)\le\tfrac r2\log(s/r).
\]
This proves (1) by \(-\log x\ge 1-x\).

### Stability under logarithmic approximation

Allow \(H,n,h\) to vary along a sequence as above.
Write \(\|Y\|_{2,n}^2=\mathrm t(Y^*Y)/n\).
Suppose \(P\in M_n(M_H)\) is a projection, \(X\in M_n(R_H)\), and \(X-P\) tends to zero in measure for the traces divided by \(n\).
Then
\[
 \liminf\left(\frac{q(X)+b_1(X)}n
                -\frac1{2n}\sum_i p_i(1-p_i)\right)\ge0.            \tag{2}
\]
If \(q(X)=o(n)\) and \(L(X-P)=o(n)\), then \(P\) is within \(o(1)\) of a diagonal coordinate projection in \(\|\cdot\|_{2,n}\).
The target need not be over \(R_H\).

To see this, work along any subsequence with \((q(X)+b_1(X))/n\) bounded.
By C2401 the initial and final projections \(P_0,P_1\) of \(X\) satisfy
\[
        h(P_0)+h(P_1)\le q(X)+\mathcal P(X)\le q(X)+b_1(X).
\]
The normalized mass of \(0<|X|\le\epsilon<1\) is at most
\((q(X)+b_1(X))/(n|\log\epsilon|)\).
The singular count comparison of C2423 at fixed cutoffs between zero and one therefore gives \((\mathrm t(P_j)-\mathrm t(P))/n\to0\) for \(j=0,1\), by then sending \(\epsilon\) down to zero.
Also \((I-P_1)P=(I-P_1)(P-X)\) tends to zero in measure, hence in normalized trace square norm by boundedness.
Together with the trace comparison this gives \(\|P_1-P\|_{2,n}\to0\), and taking adjoints gives the same assertion for \(P_0\).
The mean squared differences of the diagonal traces are bounded by these squared norms.
Apply (1) to both projections to get (2).
For logarithmic convergence \(b_1(X)=o(n)\) by the tail estimates in C2423 and contractivity of \(P\).
Rounding \(p_i\) to the nearest of zero and one costs exactly \(n^{-1}\sum_i\min(p_i,1-p_i)\) in squared distance to \(P\), at most twice the mean of \(p_i(1-p_i)\).

### A single bit already forces soficity of simultaneous models

For a countable group \(J\), the following condition is equivalent to soficity.
For each finite test in \(J\), use sequences of the above \(H,n,h\), unitaries \(V_g\in M_n(M_H)\) for the tested elements with \(V_1=I\), and one projection \(P\in M_n(M_H)\).
Require
\[
 \|V_g V_l - V_{gl}\|_{2,n}\longrightarrow0,\qquad
 \liminf\|V_gP-PV_g\|_{2,n}^2\ \ge\ 1/2\quad(g\ne 1),               \tag{3}
\]
using the first condition for each tested product.
For each of \(V_g,P\) require an approximation \(X\) over \(R_H\) with \(q(X)/n\to0\) and \(L(X-V_g)/n\to0\) or \(L(X-P)/n\to0\), respectively.
For the Bernoulli bit of probability \(1/2\), the squared commutator norm in (3) is exactly the probability of disagreement of independent bits.
Neither mutual independence of the whole family of translates nor any prior monomial form of \(V_g\) is required.

Suppose the condition holds.
By (2) we can replace \(P\) by a coordinate projection at vanishing error.
For each \(V=V_g\) and any sequence of coordinate projections \(E\), \(VEV^*\) has approximants \(XEX^*\) of cost at most \(2q(X)\).
The logarithmic errors divided by \(n\) tend to zero by [C2423 (5)–(7)](Yin_C_A2423_v1.md#singular-counts), since the comparison factors are contractions.
Thus with \(w_{ij}=\tau(V_{ij}^*V_{ij})\), for \(E\) selecting \(S\) one has
\[
     \frac1n\sum_i a_i(1-a_i)\longrightarrow0,\qquad
                  a_i=\sum_{j\in S}w_{ij}.
\]
The convergence is uniform in \(S\), since one can choose a maximizing set at each index.
The matrix \(w\) is doubly stochastic by unitarity.
Choosing each column independently with probability \(1/2\) now gives
\[
        \frac1n\sum_i\big(1-\sum_j w_{ij}^2\big)\longrightarrow0
\]
by taking expectations, which contribute one quarter of this expression.
As \(\max_j w_{ij}\ge\sum_j w_{ij}^2\), all but \(o(n)\) rows have a maximum above \(1/2\).
Those positions use distinct columns.
Complete them to a permutation \(\sigma_g\) from columns to rows, keeping \(\sigma_1=1\).
Keep just the entries of \(V_g\) in these permutation positions, obtaining a contraction \(B_g\) with \(\|B_g-V_g\|_{2,n}=o(1)\).

Then \(\|B_g B_l-B_{gl}\|_{2,n}=o(1)\).
Where the permutation positions disagree, the full squared norm of the retained entry of \(B_{gl}\) is charged to this difference.
Their total deficit from one over all columns is \(o(n)\), so the normalized Hamming product error tends to zero.
The squared commutator norm of \(B_g\) with a coordinate projection is at most the proportion moved by \(\sigma_g\).
Thus (3) gives a lower limit of at least \(1/2\) for this proportion at each nonidentity test.
On the diagonal action on a fixed \(k\)-fold Cartesian power the fixed fraction is raised to the \(k\)-th power and the product error increases by at most a factor \(k\).
Choosing \(k\) first gives the required sofic tests.

Conversely take ordinary permutation tests and use \(H=\{1\}\), for which the larger group is infinite cyclic and satisfies \(D\) by [C2535](Yin_C_A2535_v1.md#conclusions).
Repeat each permutation simultaneously on a separate copy of the test set for each possible binary labeling, and take \(P\) to be the indicated diagonal bit on each copy.
The disagreement proportion is exactly half the moved proportion.
All these matrices are integral and have cost zero.
This proves the equivalence.

In particular allowing coefficient groups from the entire tower, arbitrary matrix sizes, integral matrix operations and the inverses and limits of C2423 cannot give these simultaneous models for the nonsofic examples of C2535.
For matrices over the ring of C2423 one can first take common repetitions as in its (10), preserving (3) and making both errors arbitrarily small at each stage.
Those examples satisfy both the ordinary tower hypotheses and \(\mathsf B\).
Thus this requirement on the method is strictly stronger than the proposed conclusion on the given class.

### A single matrix with no prescribed representation

For the two-generator groups of C2535 one can even ask for all star moments of **one** matrix.
Take generators \(s,t\), write \(p\) for the first fair bit at the identity, and in the integral action ring let
\[
        T=I+N,\qquad
        N=\begin{pmatrix}
          0&1&u_s&u_t\\
          0&0&1&p\\
          0&0&0&1\\
          0&0&0&0
        \end{pmatrix}.
\]
This matrix has an integral inverse by nilpotence and \(\mathcal P(T)=0\) by triangularity.
Indeed factor it by elimination into elementary shears, each conjugate to its inverse by a sign, and use multiplicativity as in C675.
At a nonhalting index of C2535 its star moments for the **normalized** matrix trace cannot be limits of those of bounded matrices \(Y\in M_n(R_H)\) with the above \(H,n,h\) and \(q(Y)/n\to0\).
This allows the norm bounds on \(Y\) to vary.

Indeed integer star polynomials in \(T\) recover all the matrix units.
First \(N^3=E_{14}\), giving \(E_{44}\) by multiplication by the adjoint on the left.
In increasing order of \(i\), \(N^{4-i}E_{44}\) has column four supported on rows at most \(i\), with entry one in row \(i\).
Left multiplication by \(I-\sum_{j<i}E_{jj}\) gives \(E_{i4}\), and taking products with adjoints gives the other units.
Extracting the three longer entries of \(N\) and repeating them on the diagonal therefore gives \(I_4\otimes u_s,I_4\otimes u_t,I_4\otimes p\) by integer star polynomials.
For any finite group test use fixed word lifts for its translations, taking \(I\) for the identity.

Evaluating these finitely many polynomials at \(Y\) gives matrices of cost \(o(n)\).
All their joint star moments converge by expansion.
In particular the normalized trace square norms of the unitarity, product, selfadjointness and projection defects tend to zero where each relation applies.
For the bit take the selfadjoint part and cut at \(1/2\), with vanishing trace square error since \(\operatorname{dist}(x,\{0,1\})\le2|x^2-x|\) for real \(x\).
For a translation matrix \(B\) take the unitary extension of its polar part in the finite algebra as in [C1065](Yin_C_A1065_v1.md#finite-projections-and-central-cuts).
Its trace square distance to \(B\) is at most \(\|B^*B-I\|_{2,n}\) by the scalar inequality on singular values.
These changes give vanishing normalized \(L\) errors.
They also preserve the limiting product and commutator tests in trace square norm.
In fact each error tends to zero in normalized \(L^4\) by interpolation between \(L^2\) and \(L^6\), since the sixth moments of the original matrices are bounded and the replacements are contractions.
Use trace Cauchy–Schwarz on the squared product norms.
This yields (3) and hence soficity, a contradiction.
The same obstruction applies if the matrices modelling \(T\) only admit logarithmic approximations of vanishing normalized graph cost.
Indeed their bounded normalized second moments give uniformly small logarithmic tails.
The product and tail estimates of C2423 therefore transfer the approximation to each fixed polynomial before rounding the bit and the translations.
This test uses the mixed moments of \(Y,Y^*\), leaving open methods using only the singular law.

### What one operator costs in the lamp representation

The preceding obstruction needs simultaneous models.
Here no other operators have to be approximated.
The price is that the target is specified inside the actual group von Neumann algebra, with repetitions allowed.

### Sharp bound for one fair bit

Use the height on \(H\) supplied by [C2523 (2)](Yin_C_A2523_v1.md#statement) under \(D(\mathbb Z\wr H)\).
In this paragraph no extension of this height is needed.
Take projections \(P\) as in (2) over **finite subgroups** of \(H\), real in the group basis, with all \(p_i=\alpha\) for a fixed \(0<\alpha<1\).
The subgroups, \(H,n,P\) can vary.
Then for \(X-P\to0\) in normalized measure,
\[
       \liminf\frac{q(X)+b_1(X)}n
            \ \ge\ \max\{-\alpha\log\alpha,-(1-\alpha)\log(1-\alpha)\}.       \tag{4}
\]
The bound also applies to a fixed scalar real projection over a countable locally finite subgroup repeated \(n\) times.

Indeed set \(R=\delta I+(1-\delta)P/\alpha\) for \(0<\delta<1\).
In the finite regular representation every coordinate diagonal of \(R\) is one.
Every independent integral column list \(B\) has \(\det(B^* R^{-1} B)\ge1\) there.
Choose a square nonsingular row minor \(B_I\) of full column size.
Restriction to \(I\) with metric \((R_{I,I})^{-1}\) is contractive from \(R^{-1}\), since the restriction matrix \(S\) has \(SRS^*=R_{I,I}\).
Thus the determinant is at least \(|\det B_I|^2/\det R_{I,I}\ge1\) by integrality and Hadamard's inequality.
The finite minimum at parameter zero is zero, so C2523 gives \(2h(Q)\ge-\ell_Q(R^{-1})\) for every admissible projection \(Q\), with \(\ell_Q\) the trace logarithm of the compression.

Apply this to \(P_0,P_1\) from the proof of (2) along a subsequence of bounded normalized cost plus positive logarithm.
Their normalized trace square convergence to \(P\) transfers the compression logarithms divided by \(n\), by polynomial approximation on a common strictly positive interval after adjoining the identity on the complement.
Thus each \(2h(P_j)/n\) has lower limit at least \(\alpha\log(\delta+(1-\delta)/\alpha)\).
Let \(\delta\downarrow0\) and repeat for the complementary projections, whose heights are unchanged.
This proves (4).
For a fixed projection over a locally finite subgroup, take expectations onto increasing finite subgroups and cut them spectrally at \(1/2\).
These real projections converge in trace square norm to the given one, since the expectations do and their idempotent defects tend to zero in that norm.
Their traces tend to \(\alpha\), so the argument with their actual traces in \(R\) has the same limit.

For the projection onto the constants of a finite group \(K\) of order \(m\ge2\) take \(P=m^{-1}\sum_{a\in K}a\).
The height is \((\log m)/(2m)\) by [C2523 (1)](Yin_C_A2523_v1.md#statement) and the all-ones lattice vector.
For a projection in the regular closure, \(q(P)=2h(P)\) by the two inequalities of [C2401](Yin_C_A2401_v1.md#adding-a-graph-to-a-system).
So (4) is attained for \(\alpha=1/m\), in particular with cost \((\log 2)/2\) per fair bit.
The lower bound holds even if the approximation mixes the copies and uses the rest of \(H\).

### A fractional Fourier coefficient of a bounded multiplier

Keep the height of C2523 on \(H\).
Let \(K\le H\) be finite, and \(A\in M_K\) a scalar operator real in the group basis.
Suppose \(\|A\|_2\le M\) and some Fourier coefficient is at distance at least \(\eta>0\) from the integers.
Thus \(0<\eta\le1/2\) and \(M\ge\eta\).
Put
\[
        p=\left(\frac{\eta\log2}{4M}\right)^2,\qquad
        c=\tfrac12 p\log2 .
\]
For any \(X\in M_n(R_H)\),
\[
    q(X)+\tfrac12\mathrm t\log(I+4\eta^{-2}|X-I_n\otimes A|^2)
                      \ \ge\ cn .                                  \tag{5}
\]
This bound controls a single coefficient without a permutation approximation of \(H\).
The choice of a sparse principal restriction is suggested by [C2396 (8)–(10)](Yin_C_A2396_v1.md#recovering-one-separated-coefficient).
Here the restriction is applied to a lattice metric in the exact minimum of C2523.

Multiply both \(A\) and \(X\) on the left by the inverse of the indicated group label, repeated as needed.
This leaves \(q(X)\) unchanged by the product inequality in both directions.
The coefficient now at the identity is \(d\).
Use \(A\) also for its \(n\)-fold repetition and consider the squared metric
\[
                D(x,y)=\tfrac14\|x\|^2+\eta^{-2}\|y-Ax\|^2 .
\]
In the finite regular representation write \(N=n|K|\).
The \(N\)-square matrix for \(A\) has diagonal \(d\) and squared Hilbert–Schmidt norm at most \(NM^2\).
I claim that the logarithm of the volume in \(D\) of **every** independent integral column list is at least \(N(-\log2+c)\).

For a set \(S\) of coordinates, first project to \(x_{S^c}\) with lengths scaled by \(1/2\).
On its kernel project to \((x_S,y_S)\) with the metric given by \(A_{S,S}\) in place of \(A\).
On the remaining kernel keep \(y_{S^c}\) with lengths scaled by \(\eta^{-1}\).
All three maps on their respective domains are contractive.
At each step choose an integral basis of the column lattice adapted to the kernel and its image, possible since the coordinate images are free abelian.
The volume is at least the product of the image volume and the kernel volume, by orthogonal projection off the kernel before using contractivity.
Thus the first step contributes at least \(-(N-|S|)\log2\) to log volume and the last contributes at least zero, by nonzero integral minors.

For the middle step with \(dI\) in place of \(A_{S,S}\) every integral lattice has nonnegative log volume.
In each pair of coordinates a nonzero integral vector has length at least one.
For \(|x|\ge2\) this follows from the first term, for \(|x|=1\) from the distance of \(d\) to the integers, and for \(x=0\) from the second term.
In dimension two the full area multiplier is \(1/(2\eta)\ge1\).
Project to the consecutive coordinate pairs and use the same kernel argument.
Passing from \(dI\) to \(A_{S,S}\) in Euclidean coordinates \((x/2,(y-dx)/\eta)\) is a shear with lower left block \(-2(A_{S,S}-dI)/\eta\).
Along the shear \(I+tB\), where \(B\) has only that block, the derivative of log volume is \(\operatorname{Tr}(\pi_t B)\) by the Gram formula and \(B^2=0\), with \(\pi_t\) the orthogonal projection onto the moving span.
Its absolute value is at most \(\|B\|_1\le 2\eta^{-1}\sqrt{|S|}\|A_{S,S}-dI\|_{\rm HS}\) by the trace norm bound.

Choose \(S\) by independent sampling with probability \(p\).
The expected squared Hilbert–Schmidt norm of \(A_{S,S}-dI\) is at most \(p^2 NM^2\), since the diagonal vanishes.
Averaging the lower bounds for the same lattice and using Cauchy–Schwarz gives
\[
       -N\log2+Np\log2-2\eta^{-1}Np^{3/2}M=N(-\log2+c),
\]
as claimed.

By C2523 at parameter zero, dividing the log volume by \(|K|\) gives the lower bound \(n(-\log2+c)\) for \(h(\Gamma)+\tfrac12\ell_\Gamma(D)\) on every admissible graph \(\Gamma\) over \(H\).
The factor \(1/2\) comes from using volume in place of squared volume.
On the graph of \(X\) the expression equals
\[
       q(X)-n\log2+\tfrac12\mathrm t\log(I+4\eta^{-2}|X-A|^2).
\]
Indeed the isometry to the graph is \(\binom I X (I+X^*X)^{-1/2}\).
Its compressed Gram for \(D\) is \(\tfrac14 I+\eta^{-2}|X-A|^2\) multiplied on both sides by \((I+X^*X)^{-1/2}\).
The [affiliated logarithm product rule](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) applies since \(A\) is bounded and \(L(X)\) is finite.
This proves (5).

### The intersection for all bounded measurable coefficients and finitely many translations

Write
\[
     L_0=\bigoplus_{J\times\mathbb N} C_2,\qquad
     G=L_0\rtimes J,\qquad \Omega=\widehat{L_0}.
\]
The regular shifts on the first index make this the Bernoulli action of C2535 by the binary digit identification.
For \(J\) trivial use the same nonatomic space.
The Fourier transform on \(L_0\) identifies its group elements with the finite Walsh characters, the products of finitely many signs.
On the crossed product it identifies the trace with the expected diagonal at the identity, since only the identity shift and the constant character have nonzero trace.
Thus the [finite translation ring of C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) is a subring of \(M_G\).

Under the tower hypothesis in the statement,
\[
              \mathcal A(\Omega,J)\ \cap\ \mathcal B(G)=\mathbb ZG, \tag{6}
\]
where \(\mathcal B(G)\) is the ring of C2423, distinct from the condition \(\mathsf B(J)\).
In fact, let \(H\) contain \(G\), \(W=\mathbb Z\wr H\), assume \(D(\mathbb Z\wr W)\) and choose the height of C2523 on \(W\).
One may take \(H=G\) under the tower hypothesis.
Indeed the groups on finitely many bit positions embed in finite products of \(C_2\wr J\) by the diagonal copy of \(J\).
Both subsequent wreath operations preserve inclusions and increasing unions, and each determinant test uses only finitely many group elements.
Use any
\[
          T=\sum_{g\in F} f_g g,\qquad f_g\in L^\infty(\Omega,\mathbb Z),
                      \qquad 1\le d=|F|<\infty .
\]
If one \(f_g\) has a Walsh coefficient at distance \(\eta>0\) from the integers, take \(M\ge\|f_g\|_2\) and \(c\) as in (5).
For any \(X\) over \(R_W\) of size \(n\), along sequences with \(L(X-I_n\otimes T)/n\to0\) one has
\[
                     \liminf q(X)/n\ \ge\ c/d .                    \tag{7}
\]
If one \(f_g\) is the indicator of an event of probability \(\alpha\in(0,1)\), one may replace \(c\) by the right side of (4).
The ambient groups \(H\) may vary and the copies can be mixed.
The estimate also applies to an individual entry of a matrix test by coordinate selection, which does not increase \(q\) or \(L\) of the error.

To prove (7), at successive sequence indices take increasing finite subgroups \(K\) exhausting \(L_0\) and use Fourier expectations \(f_{g,K}\) onto \(M_K\).
These converge in trace square norm by the Walsh expansion and are real in the group basis.
Keep the specified Walsh label in \(K\) for the application of (5).
Put \(T_K=\sum_g f_{g,K} g\).
The logarithmic approximation still holds with \(T_K\) by trace square convergence.

In \(H\) let \(B\) be the finite subgroup generated by all \(g^{-1}Kg\), which lie in the locally finite group \(L_0\).
Use \(z\) equal to the product of the infinite cyclic lamps in \(W\) at all elements of \(B\).
The elements \(z_g=gzg^{-1}\) are products on the disjoint sets \(gB\) for \(g\in F\), since those sets in \(G\) have distinct singleton images under \(G\to J\).
They commute with \(K\) because \(g^{-1}Kg\le B\).
Their joint law is that of independent Haar variables, by the disjoint nonempty supports.
Hence, with rows \(0\le j<d\), the integral Vandermonde matrix \(V_{jg}=z_g^j\) has full rank and \(\mathcal P(V)=0\).
Indeed its ordinary determinant on the torus is a product of differences, each having mean log modulus zero as in [C2523 (4)–(5)](Yin_C_A2523_v1.md#the-heights-and-the-minimum).
Therefore \(q(V^{-1})=0\) by C2401.
The singular law of \(V^{-1}\) is fixed for this \(d\) and has an integrable positive logarithm.

Use the column of powers \(Z=(z^j)_j\).
The identities
\[
      T_K z^j=\sum_g z_g^j f_{g,K} g,\qquad
      V^{-1}(I_d\otimes T_K)Z=(f_{g,K}g)_{g\in F}
\]
give the [interpolation of C587](Yin_C_A0587_v1.md#interpolation-with-one-infinite-cyclic-coordinate-at-every-site) with the whole lamp coefficient at each translation retained.
Repeat the coefficients of \(V^{-1},Z\) on \(n\) coordinates.
Using \(I_d\otimes X\) in the middle, selecting the designated row and multiplying on the right by \(g^{-1}\) gives a matrix \(Y\) with \(q(Y)\le d q(X)\).
All multipliers used in this step have zero cost.
Also \(L(Y-I_n\otimes f_g)/n\to0\) by [C2423 (5)–(7)](Yin_C_A2423_v1.md#singular-counts), since the comparison factors have uniformly small logarithmic tails and \(d\) is fixed.
Apply (5) to \(Y\) and \(f_{g,K}\), using \(L(Y-I_n\otimes f_{g,K})/n\to0\) to make the logarithmic error in (5) negligible.
For indicators apply (4) directly to the target \(I_n\otimes f_g\), since \(b_1(Y)/n\to0\).
This proves (7).

If all Walsh coefficients of each \(f_g\) are integers, each expansion is finite by square summability and \(T\in\mathbb ZG\).
Otherwise (7) excludes \(T\) from \(\mathcal B(G)\), since the defining approximations of C2423 preserve their expression costs on inclusion in \(W\) and these costs dominate \(q\).
This proves (6).

### Scope of the obstruction

The one-operator estimate concerns logarithmic approximation of the prescribed operator itself.
The simultaneous test permits changing the representation, but needs the same approximation to respect the products and the bit in (3), as happens for the mixed moments of the displayed unipotent matrix.
Neither argument excludes a comparison that only preserves a determinant inequality for an individual test, or a method amortizing a positive cost over powers.
In particular (6) gives no violation of \(\mathsf B(J)\).
The general implication from the tower and the torsion-free questions of A0006 remain open in this calculation.

The parallel investigation reused the Bernoulli definitions and search in [C2535](Yin_C_A2535_v1.md#source-scope-and-remaining-question), including its inspection of [LSW10](../audits/literature/LSW10/readme.md#yin), and the ring, height and lamp arguments linked above.
A bounded public search for measured determinant inequalities, Bernoulli wreath products and sofic unitary models supplied no further input to the estimates.
The proof of (3) uses only elementary permutation rounding after (2).
The finite permutation models in [C542](Yin_C_A0542_v1.md#finite-permutation-models) require soficity at the outset.

## Current assessment

[Selected decision](#decision-reviewed-lamp-costs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:34 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The projection inequalities, equivalence with soficity, one unipotent matrix, sharp fair bit example, fractional coefficient bound and intersection (6). |
| argument | [Argument](#argument) | The height test, trace and tail limits, rounding, integer extraction, lattice argument and interpolation. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height on the regular closure, integral maps and orthogonal complements. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Graph cost, support comparison, operations in (3) and graph calculation for a projection. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | The approximation ring, singular counts and logarithmic limits, operations, expression costs and embeddings. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Specialization (1) at fixed regularization. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Triangular matrices on complementary projections and elimination. |
| dependency | [C1065](Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Polar extension in a finite algebra. |
| dependency | [C2523](Yin_C_A2523_v1.md#decision-reviewed-finite-subgroup-minimum) | Exact heights and exact minimizing values on finite groups, and the commuting Vandermonde logarithm. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Bernoulli action, nonsofic examples with simultaneous signs, and the sofic case. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for affiliated operators with finite logarithmic tails. |
| support | [C2443](Yin_C_A2443_v1.md#decision-reviewed-unitary-laws) | Specialization with operator coefficients. |
| support | [C2396](Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Sparse principal restriction. |
| support | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Vandermonde extraction. |
| support | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Graph application motivating the question. |

### Decision reviewed-lamp-costs

| Field | Value |
| --- | --- |
| date | 2026-12-30T11:39 |
| status | proved |
| reason | I accept the cost bounds, the equivalence with soficity for simultaneous tests and the fixed representation intersection. These rule out the stated approximation methods even on selected examples with the measured sign. They do not decide if the tower sign suffices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The projection inequalities, equivalence with soficity, one unipotent matrix, sharp fair bit example, fractional coefficient bound and intersection (6). |
| argument | [Argument](#argument) | The height test, trace and tail limits, rounding, integer extraction, lattice argument and interpolation. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height on the regular closure, integral maps and orthogonal complements. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Graph cost, support comparison, operations in (3) and graph calculation for a projection. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | The approximation ring, singular counts and logarithmic limits, operations, expression costs and embeddings. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Specialization (1) at fixed regularization. |
| dependency | [C675](Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Triangular matrices on complementary projections and elimination. |
| dependency | [C1065](Yin_C_A1065_v1.md#decision-reviewed-scalar-oscillation) | Polar extension in a finite algebra. |
| dependency | [C2523](Yin_C_A2523_v1.md#decision-reviewed-finite-subgroup-minimum) | Exact heights and exact minimizing values on finite groups, and the commuting Vandermonde logarithm. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Bernoulli action, nonsofic examples with simultaneous signs, and the sofic case. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for affiliated operators with finite logarithmic tails. |
| support | [C2443](Yin_C_A2443_v1.md#decision-reviewed-unitary-laws) | Specialization with operator coefficients. |
| support | [C2396](Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Sparse principal restriction. |
| support | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Vandermonde extraction. |
| support | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Graph application motivating the question. |
| review | [R2518](../audits/reviews/Yin_R_A2518_v1.md#finding) | Independent review of the complete argument, examples and direct uses of the project and source estimates. |
