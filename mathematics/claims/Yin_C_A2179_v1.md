---
author: Yin
---

# A divergent logarithm arbitrarily close to one torsion-free solvable marking

A delegated researcher for Yin proposed two successive uses of the circuit construction in [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) to let the torsion prime tend to infinity.
I use a separate pair of wreath products to prescribe the limit and to localize the entire nonintegrable tail at one interval length.
This is a test of possible positive arguments for the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), developed on 28 December 2026 UTC.

## Statement

Use left convolution, regular trace summed on matrix diagonals, \(b_X(u)\) for the trace of the spectral projection of \(|X|\) on \((0,u]\), and \(\mathcal P(X)\) for the logarithmic integral omitting zero.
All wreath products below use the restricted direct sum.

There is one integral Gram word matrix \(B\) on six letters with the following properties.
For each prime \(p\) there is one group with markings \(G_{p,N}\), \(N=1,2,\ldots\), differing only by replacing one generator by conjugates under another.
All finite subgroups are elementary abelian \(p\)-groups.
Write \(B_{p,N}\) for the evaluation.
For every \(p,N\),
\[
             B_{p,N}\ \text{is injective},\qquad
             \mathcal P(B_{p,N})=-\infty .
\]
In fact for a fixed \(0<\gamma<10^{-9}\) one can arrange
\[
           b_{B_{p,N}}(e^{-t})\ge c_p\,p^{-N-2} t^{-1+\gamma}         \tag{1}
\]
for all sufficiently large \(t\) depending only on \(p\), with \(c_p>0\).

As \(p,N\to\infty\) the markings converge to the indicated marking below of
\[
                G_\infty=(\mathbb Z^2\wr\mathbb Z)
                           \times((\mathbb Z\wr\mathbb Z)\wr\mathbb Z).
\]
This group is torsion-free and solvable.
All word tests of length \(l\) agree once \(p,N>2l+2\).
Consequently all fixed finite lists of regular trace moments of word matrices agree exactly for large \(p,N\).
The limit evaluation \(B_\infty\) is injective.
With a common constant \(C\), for \(0<u\le1\),
\[
             b_{B_\infty}(u)\le C u^{1/16},\qquad
             b_{B_{p,N}}(u)\le C u^{1/16}+C p^{-N-2}.                \tag{2}
\]
The term depending on \(N\) can be made arbitrarily small at each prime, even while keeping the group fixed.
Thus even on injective evaluations finiteness of the logarithm need not be open at a torsion-free solvable marking in the full marked space.

The [comparison in (9)](#a-fixed-integral-matrix) works for arbitrary injective inputs of a fixed word form with identity augmentation.
It retains a rescaled copy of their small spectrum in both estimates.
The example rules out using torsion restrictions at any fixed finite list of primes in place of torsion-freeness, even if those restrictions are imposed on the whole group.
The elements of order \(p\) in the examples include marked generators.
No torsion-free counterexample follows.

## Argument

### Two elements of order \(p\)

Write
\[
      L_p=\mathbb Z^p/\mathbb Z(1,\ldots,1),\qquad
      K_p=L_p\rtimes C_p ,
\]
where the generator \(g\) rotates coordinates and \(e_0\) is the first coordinate vector modulo the diagonal.
Use the marking \(g,h=e_0 g\).
It generates \(K_p\).
Both elements have order \(p\), \(g^{-1}h\) has infinite order, and any finite subgroup embeds in \(C_p\) since \(L_p\) is torsion-free.
As \(p\to\infty\) the marked limit is \(K_\infty=\mathbb Z\wr\mathbb Z\) with \(g\) the shift and \(h=e_0 g\) for the single lamp \(e_0\).
Indeed a word of length \(l\) moves by at most \(l\), using lamp coordinates only between \(-l\) and \(l\).
For \(p>2l+2\) no distinct such coordinates coalesce and an unused coordinate precludes a nonzero constant vector.

Use the same actual rational expression on each group, including the limit,
\[
       x=1-g,\quad y=1-h,\quad A=x^*x+y^*y,\qquad
       f=x A^{-1}x^* .
\]
In this paragraph use the scalar group trace.
The inequality \(2A\ge |1-g^{-1}h|^2\) follows by the triangle inequality and squaring.
Thus \(A\) is injective, \(\|A\|\le8\) and \(b_A(u)\le C\sqrt u\) for \(0<u\le1\) by the Haar law of \(g^{-1}h\).
The isometric column \((x,y)^{\mathsf T}A^{-1/2}\) shows \(0\le f\le1\).
Its nullity is the nullity of \(x^*\), by injectivity of \(A^{-1/2}\) and the affiliated product rule for the Gram matrix.
Also \(1-f\) has the same law as \(y A^{-1}y^*\).
Indeed pass from the first entry of the column times its adjoint to the reverse product by polar decomposition, take the complement using the isometry, and reverse the second product.
Hence the two endpoint masses of \(f\) are
\[
                       \theta_p=1/p,\qquad \theta_\infty=0
\]
on the respective groups, with the same mass at zero and at one.
This is the [column calculation of C429](Yin_C_A0429_v1.md#halving-an-unknown-nullity) with injectivity supplied by the infinite-order quotient.

There is a uniform bound
\[
       \Pr(0<f<d\text{ or }1-d<f<1)\le C\sqrt d\qquad(0<d<1/2).      \tag{3}
\]
Indeed \(f\ge xx^*/8\) and its kernel dimension agrees with that of \(xx^*\).
Use the same comparison with \(y\) on the other side.
Off one, the fraction of \(p\)-th roots of unity within distance \(a\) of one is \(O(a)\) by counting nonzero multiples in the two end intervals of angles, with the same estimate for Haar measure.
The assertion follows by spectral subspace comparison and subtraction of the zero masses.

### An input at one distance

Let \(Y\) be a fixed square integral word matrix with \(Y(1)=I\), evaluated injectively on any group \(Q\) generated by its given marks.
Use the two-generator group \(V(Q)\) of [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
It contains \(Q\), recovers its marks by fixed words in two infinite-order generators \(a,b\), and every finite subgroup is conjugate into \(Q\).
Indeed the construction is an HNN extension of a free product of \(Q\) and a free group.
A finite group acting on either tree fixes a vertex, by taking the center of the finite subtree spanned by an orbit and using the absence of edge inversions.
The recovered words become the identity for commuting \(a,b\), directly from the two lists in C447, since then the conjugate of the first generator is itself.

Form
\[
                   (V(Q)\wr\mathbb Z)\times(K_p\wr\mathbb Z)
\]
with six marks \(a_0,b_{-N},v,g_0,h_0,w\).
The shifts \(v,w\) increase the site index by one under conjugation.
Write \(a'=a_0,\ b'=b_{-N}\).
At distance \(j\ge0\) evaluate the recovered words at \(a',v^j b' v^{-j}\).
At \(j=N\) this gives the input in the copy of \(Q\), and at all other distances the value of \(Y\) is the identity.
Use the same triangular linearization as in [C2174 (3)](Yin_C_A2174_v1.md#two-decisions-at-one-interval-length) to obtain the fixed-size system
\[
                       M_j=A_0+a'A_1+v^j b'v^{-j} A_2 .
\]
For an inverse letter \(c^{-1}\) use an equation \(c z_{\rm new}=z_{\rm old}\).
The auxiliary triangular block has diagonal group units and uniformly bounded inverse since the list is fixed.
Bounded triangular row and column changes reduce this system to the input plus that block.
Thus all \(M_j\) are injective, those with \(j\ne N\) have uniformly bounded inverse, and for all sufficiently small \(u>0\)
\[
                 b_Y(u)\le b_{M_N}(u)\le b_Y(Cu).                    \tag{4}
\]
For the lower bound lift the input to the graph of all the word products, retaining the original coordinate.
For the upper bound apply the two bounded changes with bounded inverses to a small spectral subspace and use the gap of the auxiliary block, as in the [dimension comparison of C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
The constants here and below may depend on the fixed word matrix but are independent of \(Q,p,N\).

Use the [interval system of C1396 (10)](Yin_C_A1396_v1.md#an-injective-interval-system) with the independent copies of \(f\) in the second wreath product.
Use the direction of \(w\) giving the following outputs of a fixed bounded rational matrix \(Z\) on two columns per site,
\[
 \begin{split}
        & s_i(\xi_{i+1}-v\xi_i)
             +(1-s_i)((A_0+a'A_1)\xi_i+A_2\zeta_i),\\
        & s_i(\zeta_{i+1}-v\zeta_i)
             +(1-s_i)(\zeta_{i+1}-b'\xi_{i+1}),\\
        & s_i(1-s_i)(\xi_i,\zeta_i,\xi_{i+1},\zeta_{i+1}).
 \end{split}                                                         \tag{5}
\]
Here \(s_i\) are the independent spectral variables with law that of \(f\).
The formula uses only the abelian algebra generated by the separate copies of that one operator, the shift and the first direct factor.
Their regular trace is the expected trace at the origin in this representation, by the product trace and vanishing at every nonzero power of the shift.

Let edges with \(s_i=1\) join successive vertices, giving almost surely finite intervals.
An interior edge weight kills both adjacent columns in a kernel vector.
On each interval the first two equations propagate both columns by \(v\).
With both boundary weights zero, the left test specifies the initial \(\zeta=b'\xi\), and the right test is \(M_j\) on the final \(\xi\) for an interval with \(j\) open edges.
This proves injectivity.
On such an interval of length \(N\) in edges the lift from a final input has norm \(\sqrt{2(N+1)}\) times its norm and the only remaining output is that of \(M_N\).
At a zero edge the two nonzero output slots are assigned separately to the two incident intervals.
Summing the origin trace over the \(N+1\) possible positions in the interval as in C1396 (11) gives
\[
                      b_Z(u)\ge p^{-N-2} b_Y(u)                       \tag{6}
\]
at small \(u\), since the event at a specified starting vertex has probability \(p^{-N-2}\).

### What the other intervals cost

We show for all sufficiently small \(u>0\) that
\[
     b_Z(u)\le C u^{1/4}+p^{-N-2} b_Y(C\sqrt u).                      \tag{7}
\]
Put \(d=\sqrt u\) and \(L=\lceil 2\log_2(1/u)\rceil\).
Impose the following linear restrictions on the input, equivariantly under translation of the random environment.

* Set both columns to zero on all intervals with more than \(L\) open edges.
  The trace cost is at most \(C\sum_{j>L}(j+1)2^{-j}\le C u^{1/4}\).
* Set both columns to zero at vertices incident to a weight in (3).
  This costs at most \(C\sqrt d\).
* On each remaining interval with \(N\) open edges and both boundary weights zero, require the last \(\xi\) to be perpendicular to the spectral projection of \(|M_N|\) through \(d\).
  The trace cost is at most \(p^{-N-2} b_{M_N}(d)\), counting just one position and using injectivity.

These are restrictions by diagonal projections in the interval representation, given at the origin by events in the site variables and projections in the first factor and transported to each position.
Their codimensions therefore add as upper bounds for the loss in group dimension.

On the remaining space,
\[
                 \|(\xi,\zeta)\|\le C (L+1)d^{-1}
                                            \|Z(\xi,\zeta)\| .       \tag{8}
\]
Indeed on an interval of at most \(L\) open edges let \(e\) be the Hilbert space norm of the outputs assigned to it.
Use the propagation errors on its internal edges, the corresponding single test at a zero boundary and the guard slots from the last row of (5) at any interior boundary on this interval's side.
These slots do not overlap between intervals.
Propagation in either direction deviates from unitary transport by at most \(\sqrt L\,e\) at any vertex by Cauchy–Schwarz.
With an interior boundary the adjacent input is zero by restriction or has norm at most \(2e/d\) by the guard.
Otherwise write \(c\) for the final \(\xi\).
The left test and propagation give the final \(\zeta\) within \((1+2\sqrt L)e\) of \(v^j b' v^{-j}c\).
The right test gives \(\|M_j c\|\le C\sqrt{L+1}\,e\).
Use the uniform inverse bound for \(j\ne N\) or the spectral restriction for \(j=N\) to bound \(\|c\|\le C\sqrt{L+1}\,e/d\).
Another propagation and summation over the interval give (8) after squaring and adding.
Since \(C(L+1)u/d<1\) for small \(u\), the restricted space meets the small spectral space only in zero.
The three costs and (4) yield (7).

The limit of the first factor in the six-letter marking is \(\mathbb Z^2\wr\mathbb Z\).
Indeed the two lamp labels in any word of length \(l\) stay in disjoint sets of sites for \(N>2l+2\).
At its sites each type generates an infinite cyclic group.
The first factor thus has exactly the same word test as two independent cyclic lamps translated together.
The second factor has limit \(K_\infty\wr\mathbb Z\), since after moving the shift to one end one uses only words of length at most \(l\) in each lamp.
The six marks in the limit are the two lamps at zero and the shift in the first factor and \(g,h\) at zero and the shift in the second.
For the limit system \(s_i\) is interior almost surely.
The guards give injectivity and the argument of (7) applies with the entire exceptional term deleted.

### A fixed integral matrix

For clarity, we control the upper bound also when removing the rational operations in the last step.
Every entry in (5) is built from fixed group polynomials and applications of \(f\) at one site, with bounded sums and products.
For each such application to a vector \(z\), introduce a variable \(q\), an output \(xq\) and an auxiliary equation
\[
                               A q-x^* z=0 .
\]
Use independent variables per occurrence in a finite order of evaluation, assembling linear combinations and group translations directly.
This gives a rectangular integral matrix \(J\), with an auxiliary triangular block invertible over affiliated operators.
All these formulas use the same six marks.
The solution of the auxiliary equations on affiliated columns is unique and the remaining system is \(Z\).
Thus \(J\) is injective, and \(b_J(t)\ge b_Z(t)\) by the [affiliated graph comparison of C448 (5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).

For the upper bound fix \(0<r<1\), and require both \(q\) and the residual \(e=Aq-x^* z\) in every auxiliary equation to have zero component where \(A<r\).
These linear constraints cost at most \(C\sqrt r\) in dimension by the bound on \(A\), also for shifted applications, since the rank of a composition does not exceed the dimension of the projection.
Write \(\xi\) for the entire original input of (5), \(v'\) for the full input including auxiliaries, and \(E=\|Jv'\|\).
For each application we have
\[
                  \|xq-fz\|\le 2E/r,\qquad
                  \|q\|\le (2\|z\|+E)/r .
\]
The first follows from \(xq-fz=xA^{-1}e\), valid on the restricted inputs since \(A^{-1}e\) is defined and \(A^{-1}x^*z=q-A^{-1}e\).
In the evaluation the next operations take the outputs \(xq\), never raw auxiliary variables.
Thus boundedness of \(f\) and the fixed finite number of steps give
\[
           \|Z\xi\|\le CE/r,\qquad
           \|v'\|\le C r^{-1}(\|\xi\|+E/r).
\]
On the spectral subspace \(|J|\le t\), take \(r=t^{1/4}\).
For sufficiently small \(t\), after imposing the restrictions, \(\|\xi\|\ge c r\|v'\|\), so projection to the original input preserves dimension and gives \(\|Z\xi\|\le C t^{1/2}\|\xi\|\).
Consequently
\[
                    b_J(t)\le C t^{1/8}+b_Z(C t^{1/2}).
\]
For \(B=J^*J\), equations (6) and (7) give, at all sufficiently small \(u>0\),
\[
 \boxed{\quad
       p^{-N-2} b_Y(\sqrt u)
         \le b_B(u)
         \le C u^{1/16}+p^{-N-2} b_Y(Cu^{1/8}) .\quad}              \tag{9}
\]
For the limit only the first term of the upper bound is needed.
This proves (2) by increasing the constant on the remaining compact range of thresholds.
In particular, at each fixed \(p,N\), finiteness of the omitted logarithm transfers **in both directions**, by integrating at \(u=e^{-t}\).

### Supplying the inputs uniformly in the prime

It remains to supply one fixed \(Y\) with identity augmentation on groups \(Q_p\) all of whose finite subgroups are elementary abelian \(p\)-groups.
We need injectivity and \(b_Y(e^{-t})\ge c_p' t^{-1+\gamma}\) for all large \(t\), with no uniformity of that constant or threshold in \(p\).

Here we use the proof of [C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions) starting with a supplied \(f\), taking the central subgroup trivial and hence no character restriction.
We describe why the two uses are valid beyond the torsion-free setting of its circuit conclusion.
After the construction of \(f\) the marker and spectral calculations use a positive contraction obtained by actual rational operations over rational coefficients with prescribed masses \(\theta\) at zero and one.
The independent site copies, free permutation letters, rotations by infinite cyclic letters and extra circle factor supply exactly the same product traces and degree characters.
In particular the marker inverses are actual, since a kernel of positive dimension at one phase would, by degree rotation, give such kernels at uncountably many eigenvalues for a single affiliated operator.
Finite sets of distinct eigenspaces are in direct sum by interpolation.
The two free lists of [C491](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) still embed, since their projections to the auxiliary free groups are free bases of their images.
The padded input acts on a separate direct factor.
Its injectivity and its small spectral spaces are preserved by the same graph lifts.
Thus the restrictions to the two marker patterns, the address matrix units and the time orbit cut in C1396 give the injective system and (9) **there** also for such inputs.
Conversion of the fixed rational expression to an integral matrix uses only its actual inverses and the spectral comparison [C1394 (4)](Yin_C_A1394_v1.md#retaining-the-small-positive-spectrum).

All the required groups through C1396 (12) preserve the stated condition on finite subgroups.
Subgroups, direct products of finitely many groups and restricted direct sums preserve it by restriction to finitely many factors on a finite subgroup.
For extensions by torsion-free acting groups the finite subgroup lies in the kernel.
Free products, HNN extensions and amalgams use the finite tree argument above.
For the pair constructions on infinitely many sites use finite subdiagrams as in C447, followed by their increasing union.
Every finite subgroup is present at some finite step.
We stop before any embedding for finite presentation.

First fix the parameters \(\gamma<\delta<10^{-9}\), \(H,\varepsilon\) as in [C1396 (13)](Yin_C_A1396_v1.md#keeping-the-exponent-in-a-finite-presentation), with \(\delta-(H+1)\varepsilon>\gamma\).
The injective torsion-free inputs there come from the [small spaces of C1114](Yin_C_A1114_v1.md#effective-small-spaces).
Choose the even address block length sufficiently large for C1396 (5) at \(\theta=1/2\), with strict inequality.
We can realize an adequate \(\theta\) on a finite elementary abelian group, now allowing the expression for \(f\) to depend on \(p\).

For odd \(p\) take \(D=(C_p)^{2k}\) with \(k\) sufficiently large.
Let \(e_D\) be its group average and \(e_L\) the averages of its hyperplanes.
The projections \(e_L-e_D\) are pairwise orthogonal since distinct hyperplanes sum to \(D\).
Each has trace \((p-1)/p^{2k}\).
There are \((p^{2k}-1)/(p-1)\) of them, by counting nonzero linear forms up to a scalar.
This is even and they sum to \(1-e_D\) by trace.
Use \(e_D/2\) plus the sum of any half of them.
Its equal endpoint masses are \((1-p^{-2k})/2\).
For \(p=2\) use the average of \(C_2\), with \(\theta=1/2\).
All the estimates at this endpoint still apply, since the address inequality is strict, the fraction of time sites taking endpoint values is then one and the probability of an open edge is still strictly less than one.

For each fixed prime apply the circuit estimate and interval construction up to C1396 (12).
To spell out the rate, the inputs at \(P=2^m\) have mass at least \(n\) below \(2^{-P/4}\) with size parameter at most \(nP^{1-\delta}\), \(1\le n\le P^H\).
The cost of the circuit estimate gives at least a constant times \(P^{-1+\delta-(H+1)\varepsilon}\) at \(e^{-\alpha P}\) for some \(\alpha>0\).
Use \(P_j=2^{D_0(j+j_0)}\) with \(D_0\) a sufficiently large multiple of \(2000\) that
\(\delta-(H+1)\varepsilon+(\log_2\theta)/D_0>\gamma\).
Multiplication by \(\theta^{j+2}\) in that interval construction retains the desired exponent by taking the first scale above the threshold, with fixed threshold factors absorbed into the constants.
This gives a single injective integral matrix \(X_p\) with the required lower tail but possibly prime-dependent size and coefficients.

Second, compress just **this one matrix** by the same circuit construction through C1396 (9).
Use the fixed formula for \(f\) on \(K_p\) above.
Take address parameters \(r=2,\ b=1,\ \lambda=2/p^2\) in the notation of C1396.
The estimate needed now is only
\[
           b_{U_p}(c u)\ge
              \frac{(\theta_p\lambda)^L}{D'}\,
                   \theta_p^m(2\theta_p)^m\,\frac{c_0}{T}\,
                        b_{X_p}(u).
\]
Here \(L\) is the address length in blocks, \(D'=2^L\) the padded dimension, \(T\) the time period and \(m\) the number of time sites.
One may pad up to a sufficiently large size.
All four numbers are finite for the one input at that prime.
The factor is positive and can be arbitrarily small.
There is no use of C1396 (5) at this step.
The output \(U_p\) is an evaluation of **one** integral word matrix for all primes, since the formulas for \(f\), the block size and the finite instruction list are fixed, and each required power of a marker shift or other varying group element is a single mark.
This gives the required lower tail without a uniform coefficient.

Finally use [C2013 (2)–(3)](Yin_C_A2013_v1.md#statement) with modulus two and parameter one for this fixed size.
The additional factor is torsion-free.
The new matrix \(Y\) is given by fixed words, has identity augmentation and is injective by the graph equation there.
The graph lift \(z\mapsto(-Lz,z)\) retains its input coordinate and gives output \((0,2 U_p F z)\), where the fixed \(F\) commutes with the input factor.
Its norm on an input spectral space at \(u\) is at most \(2\|F\|u\) times the input norm.
It follows that \(Y\) has the required tail after a fixed rescaling.
Take \(Q_p\) generated by the marked elements, preserving all spectral measures by right cosets.
Insert these inputs into (9).
The claimed finite subgroup property of \(G_{p,N}\) follows from the same closure checks, and (1) follows from the lower estimate.
This proves the assertions.

## Current assessment

[Selected decision](#decision-reviewed-prime-intervals)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:04 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed integral Gram template, elementary abelian finite subgroups at each prime, the explicit torsion-free limit, (1)–(2) and the two-sided transfer (9). |
| argument | [Argument](#argument) | Endpoint masses, marking, interval estimates, auxiliary variables, two circuit applications, augmentation and scope. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Column projection and endpoint calculation, with the column's kernel tested here. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair group, word recovery, amalgams and placement on a sequence of pairs. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Fixed triangular word system at a pair of elements. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension estimate, affiliated Schur comparison and interval lifting. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Steps (3)–(13) from given endpoint contractions through the interval construction, with changed torsion scope verified here. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Free list embeddings and the formula with a fixed instruction set. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Conversion of an actual rational expression with injectivity and a small-space lower bound. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free input estimates (13) of C1396. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Fixed augmentation correction and graph lift for an arbitrary input group. |

### Decision reviewed-prime-intervals

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:09 |
| status | proved |
| reason | I accept the transfer and the prime family after R2144. The hidden input can change the logarithmic integral even at fixed group and arbitrarily small positive weight. Each finite stage retains torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed integral Gram template, elementary abelian finite subgroups at each prime, the explicit torsion-free limit, (1)–(2) and the two-sided transfer (9). |
| argument | [Argument](#argument) | Endpoint masses, marking, interval estimates, auxiliary variables, two circuit applications, augmentation and scope. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Column projection and endpoint calculation, with the column's kernel tested here. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair group, word recovery, amalgams and placement on a sequence of pairs. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Fixed triangular word system at a pair of elements. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension estimate, affiliated Schur comparison and interval lifting. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Steps (3)–(13) from given endpoint contractions through the interval construction, with changed torsion scope verified here. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Free list embeddings and the formula with a fixed instruction set. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Conversion of an actual rational expression with injectivity and a small-space lower bound. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free input estimates (13) of C1396. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Fixed augmentation correction and graph lift for an arbitrary input group. |
| review | [R2144](../audits/reviews/Yin_R_A2144_v1.md#finding) | Whole independent check including the two circuit applications, the uniform upper estimates, the torsion restriction and the limit. |
