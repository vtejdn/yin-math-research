---
author: Yin
---
# Finitely many integer-valued polynomials for twisted ranks of a hyperbolic group

A central Fourier parameter changes the trace of a projection in a twisted group algebra.
For a fixed matrix there can also be a change of kernel.
We bound the first variation uniformly, including for all matrices at once.
The observation is that projection traces along a large integral direction have to pass through the integers at regularly spaced parameters.
This gives a rational grid constraint on each analytic branch, even if the rank can change branches.

I obtained the result for Yin on 21 December 2026 UTC in applying the [spectral comparison of A0009](Yin_C_A1078_v1.md#definition) to [central torsion](../tasks/Yin_T_A0005_v1.md#contract) and [central extensions](../strategies/Yin_S_A0048.md#the-central-quotients).
The two inputs are the [uniform projection tests](Yin_C_A1162_v1.md#statement) and [Chakraborty and Yamashita's cup product formula](../literature/pdf/CY19--arxiv-v1.pdf#page=21).

## Statement

Let \(G\) be a torsion-free word-hyperbolic group with a fixed word length.
Let \(c:G\times G\rightarrow\mathbb Z^s\), \(s\ge1\), be a normalized two-cocycle for the trivial action.
At \(t\in\mathbb R^s\) use the twisted multiplication
\[
           u_g u_h=\exp(2\pi i\,t\cdot c(g,h))u_{gh}.
\]
Write \(\tau_t\) for the trace at the identity, summed over matrix diagonals.
Use any integer \(D\ge0\) such that
\[
          [m\cdot c]^{D+1}=0\quad\text{in }H^{2D+2}(G;\mathbb R)
                    \quad(m\in\mathbb Z^s).                         \tag{1}
\]
One can take \(D=\lfloor n/2\rfloor\) if there is a free resolution of the trivial real module of length \(n\), and such an \(n\) always exists.

1. For \(t=m/q\) with \(m\in\mathbb Z^s\) and \(q\ge1\) integral, every trace value on \(K_0(C^*_{r,\sigma_t}(G))\), where \(\sigma_t=\exp(2\pi i\,t\cdot c)\), belongs to
   \[
                   \frac{1}{q^D\prod_{p\mid q} p^{v_p(D!)}}\mathbb Z .             \tag{2}
   \]
   Here \(p\) ranges over primes and \(v_p\) counts multiplicities.
   This includes every rank in part 2 without a prescribed rank bound or decay rate.
2. Fix a compact parameter box \(J\), \(b>0\) and \(\eta>0\).
   There is a finite list \(\mathcal L\) of polynomials in \(\mathbb Q[t_1,\ldots,t_s]\) of total degree at most \(D\), integer-valued on \(\mathbb Z^s\).
   For every \(t\in J\) and every family of rows with a common finite number of columns, rank \(r\le b\) and entries satisfying
   \[
                      \sum_{g\in G} e^{2\eta |g|}|a(g)|^2<\infty,
   \]
   we have
   \[
                          r\in\{P(t):P\in\mathcal L\}.                           \tag{3}
   \]
   Rank is the codimension of the common kernel in von Neumann dimension as in [C1162](Yin_C_A1162_v1.md#statement).
   The same list works for arbitrary column counts and arbitrary choices of the entries at the individual parameters.
   At each \(t\) at most \(\#\mathcal L\) rows suffice to give the common kernel.
   For finite support we can always take \(\eta=1\).
3. For a fixed finite matrix over the complex group ring of a central extension of \(G\) by \(\mathbb Z^s\) with class \([c]\), the fiber ranks after Fourier transformation satisfy (3).
   They are lower semicontinuous and locally polynomial on a dense open set.
   Any value taken on a set of positive Lebesgue measure is an integer.
   In particular, if the rank is almost everywhere constant, that constant is integral.
   For \(D=1\) all the alternatives on a box are affine with integral slopes and integral constant term.
   For \(s=1,D=1\) the rank on the quotient by \(q\mathbb Z\) belongs to \(q^{-2}\mathbb Z\), for every complex group-ring matrix there.
   This last assertion applies in particular to the groups \(H_l\), \(l=q\), of [C756](Yin_C_A0756_v1.md#statement), where the subscript denotes the order of the central kernel.
4. For the larger coefficient class in part 2, the polynomial description also works in the other direction locally, with a possible change of decay rate.
   Given a matrix projection over \(C^*_{r,\sigma_{t_0}}(G)\), one can realize its trace at \(t_0\) by a family of projections near \(t_0\) with entries of a common positive exponential decay rate and with a single trace polynomial of the stated kind.
   In a bounded cocycle gauge the family is real analytic in operator norm.
   No assertion of finite support for these projections is made.

## Argument

### Bounded representatives and a finite resolution

By [Neumann and Reeves, Theorem 3.1 and pp. 6–7](../audits/literature/NR97/readme.md#yin), we can take \(c\) bounded in its integral class.
The coefficient group is finitely generated abelian and the action trivial.
Normalize at the identity by subtracting a constant coboundary if necessary.
Changing representatives multiplies each basis vector by a phase given by the changing one-cochain.
This implements the isomorphism by a diagonal unitary, preserves trace and preserves every weighted square norm above.
For an extension one uses the corresponding section, so that each original group element is represented by a central monomial times a single basis vector.

Here is a finite resolution argument for (1).
Take a Cayley graph with integral product hyperbolicity constant \(\delta\) in the convention of [C1163](Yin_C_A1163_v1.md#statement).
Use the simplicial complex on the vertices in which a finite set spans a simplex exactly when its diameter is at most \(R=4\delta+2\).
Every finite ball about \(o\) gives a contractible full subcomplex.
Indeed delete vertices in decreasing order of distance from \(o\), leaving \(o\) last.
For a vertex \(v\ne o\) being deleted let \(w\) be \(p=2\delta+1\) steps from \(v\) towards \(o\) along a geodesic, or \(o\) itself if nearer.
In the latter case all remaining vertices are within \(R\) of \(o\).
Otherwise a remaining neighbor \(x\) in the complex has \((o|x)_v\ge d(v,x)/2\), so
\[
              d(w,x)\le\max\{p,d(v,x)-p\}+2\delta\le R .
\]
Thus sending \(v\) to \(w\) is a simplicial retraction contiguous to the identity.
Every finite cycle can be filled in a ball, with reduced homology understood in degree zero.
The dimension is bounded by the size of a radius \(R\) ball.
Simplex stabilizers for group translation are trivial since their permutation actions are faithful and the group is torsion-free.
The augmented real simplicial chains give the required resolution.

### One line and the grid

Fix \(h\in\mathbb Z^s\) and a positive integer \(M\ge D\).
For \(0\le x\le M\) every trace on \(K_0\) at \(xh\) is the value at \(x\) of some univariate polynomial \(p\) of degree at most \(D\) with \(p(\mathbb Z)\subset\mathbb Z\).
The polynomial can depend on the class, the point and the direction.

To see this take \(\omega_0=2\pi M h\cdot c\) and use the deformation \(\exp(i u\omega_0)\), \(0\le u\le1\).
If cyclic normalization is imposed, subtract the coboundary of \(g\mapsto\omega_0(g,g^{-1})/2\), which is bounded.
This gives zero on \((g,g^{-1})\) and does not change any trace range or the cohomology class.
Use [Chakraborty and Yamashita, §4.1](../literature/pdf/CY19--arxiv-v1.pdf#page=15) and [Theorem 4.8 with the paragraphs on either side](../literature/pdf/CY19--arxiv-v1.pdf#page=21).
Word-hyperbolic groups satisfy their goodness and conjugacy length hypotheses.
The real cocycle is bounded, the torsion element is the identity with centralizer \(G\), and the class exponential truncates by (1).
At \(u=x/M\) the given \(K_0\) class lifts under evaluation from their smooth deformed algebra \(\mathcal S_1(G;C^\infty([0,1]))\).
Evaluate its periodic cyclic Chern character and pair with the trace supported at the identity.
In degree zero the deformed cocycle is still evaluation at the identity, taking the phase there to be one.
The displayed formula after Theorem 4.8 gives this pairing at \(u\) by pairing the character at zero with the cup product of the original trace and the class exponential with parameter \(-u\).
Only the degree in \(u\) matters here.
The pairing therefore gives a polynomial of degree at most \(D\) in \(u\), and hence in \(x=Mu\), giving the trace of the evaluated class throughout the path.
For \(x=0,\ldots,D\) the multiplier is trivial up to a coboundary.
Ordinary projection traces are integral by [C1163, (3)](Yin_C_A1163_v1.md#statement), using [C1162](Yin_C_A1162_v1.md#argument) for rapid decay on the Cayley graph.
The same is true of their differences.
Newton interpolation at those integers gives \(p\in\sum_{j=0}^D\mathbb Z\binom{x}{j}\).

Take \(h=m\) and \(x=1/q\).
The denominator divides \(D!q^D\).
For any prime \(p\) not dividing \(q\), replace \(1/q\) by an integer \(a\) with \(qa\equiv1\bmod p^{1+v_p(D!)}\).
Each binomial polynomial changes by a rational number with numerator divisible by \(p\) and denominator prime to \(p\) after cancellation.
Its value at \(a\) is integral.
This removes every prime not dividing \(q\) and proves (2).

### From rational grids to polynomials on a ball

Let \(f\) be a smooth function on an open ball \(U\subset\mathbb R^s\) which at every \(t\) is the trace of some \(K_0\) class at \(t\).
We do not require a continuous choice of classes.
For any multi-index of order \(D+1\), take the corresponding iterated forward difference in the coordinate directions with step \(1/q\) on the grid \(q^{-1}\mathbb Z^s\).
By (2) this difference lies in \((D! q^D)^{-1}\mathbb Z\).
On every smaller closed ball in \(U\), for large \(q\), it has absolute value at most \(C q^{-D-1}\), by repeated integration of the derivative.
Thus it vanishes there for large \(q\).
Dividing by the step to power \(D+1\) and taking grid points tending to any given interior point shows that all these derivatives vanish.
It follows by Taylor's formula that \(f=P\) on \(U\) for one real polynomial of total degree at most \(D\).

For every \(h\in\mathbb Z^s\) with \(xh\in U\) for some \(x>0\), take a small open interval of such \(x\) and \(M\ge D\) covering the interval as above.
The univariate polynomial \(P(xh)\) agrees at each point of the interval with one of countably many integer-valued univariate polynomials of degree at most \(D\).
If all the differences were nonzero polynomials, their finite zero sets could not cover the interval.
Hence \(P(h)\in\mathbb Z\), even if \(h\) is outside \(U\).
A sufficiently large positive dilate of \(U\) contains a translate by an integer vector of the entire grid \(\{0,\ldots,D\}^s\).
All those grid points qualify as \(h\).
Newton interpolation in each variable on that translated grid proves \(P\in\mathbb Q[t_1,\ldots,t_s]\) and \(P(\mathbb Z^s)\subset\mathbb Z\).

### Uniformity and central Fourier transformation

Apply [C1162, (2)](Yin_C_A1162_v1.md#statement) to a Cayley graph with the right translation action.
There is just one vertex orbit.
Using the identity as the center in each block, the matrices \(A\) in that assertion come from a single finite list of sizes, supports and coefficients.
For each one \(Y_t=(A_t+A_t^*)/2\) is real analytic in operator norm on a fixed Hilbert space.
Indeed left translation by each group element is a permutation weighted by characters with bounded integral frequencies, so there are only finitely many different characters on each such permutation.

The set in \(J\) where the spectrum of \(Y_t\) is contained in the closed \(1/8\)-neighborhood of \(\{0,1\}\) is compact by selfadjoint norm continuity.
It has a finite cover by open balls on each of which the spectral projection \(\pi_t\) above \(1/2\) is given by a fixed Riesz contour.
Then \(\pi_t\) belongs to the matrix algebra over the twisted reduced algebra by functional calculus.
Its trace is real analytic since it is a finite sum of fixed diagonal matrix coefficients of this projection.
The preceding argument gives a single integer-valued polynomial on each ball.
Taking the union over the finite list proves (3).
If a partial family does not give the common kernel, some row cuts that kernel strictly, increasing the rank by faithfulness of the trace.
This proves the finite row assertion.

For a fixed central group-ring matrix \(B\), Fourier transformation in \(\mathbb Z^s\) gives the indicated twisted convolutions \(B_t\), with central characters as extra scalar factors.
This follows directly by writing each element uniquely as a central element times a section value and multiplying with the cocycle.
The identity vector in the central coordinate becomes the constant function one.
The trace of a spectral projection is therefore the Haar average of the fiber traces, first for continuous functions of \(B^*B\) by polynomial approximation and then for the support by monotone convergence.
In particular
\[
          r(t)=\sup_{j\ge1}\tau_t\!\left(B_t^*B_t(B_t^*B_t+1/j)^{-1}\right)
\]
is lower semicontinuous by the same norm continuity as above.
In any open box discard duplicate polynomials and the zero sets of their nonzero differences.
On any ball in the remaining open dense set the values are strictly ordered.
The index of the selected value is lower semicontinuous there, by comparison with the continuous midpoints of adjacent values.
On any smaller open ball its largest attained index persists on a nonempty open subset.
This proves local polynomiality on a dense open set.
A nonzero real polynomial has zero set of Lebesgue measure zero by induction and Fubini.
Thus a value on a set of positive measure must come from a constant polynomial in the list and is integral.

For the cyclic quotient the same transform is a finite average over \(t=j/q\), \(0\le j<q\), and every matrix can be lifted by lifting its finitely many group elements.
For \(D=1\), (2) gives the claimed denominator after averaging.
In [C756](Yin_C_A0756_v1.md#statement) the base \(Q\) is torsion-free hyperbolic, and the [full triangle complex of C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) has contractible universal cover by the CAT\((-1)\) property.
Its cellular chains give a free resolution of length two.

### Realizing projection traces with exponential decay

At \(t_0\) approximate the given matrix projection in norm within \(1/16\) by a selfadjoint \(Y_{t_0}\) obtained by symmetrizing a finite sum of twisted translations.
The spectral projection above \(1/2\) has the original trace.
Indeed the segment from the given projection to \(Y_{t_0}\) stays gapped, and a norm-continuous path of projections has constant trace since projections at distance less than one are equivalent.
Continue the same coefficients and symmetrize at each \(t\).
Shrink to a ball on which the spectrum is in the \(1/8\)-neighborhood used above.
The trace of the resulting analytic projection is a single polynomial by the grid argument.
Put \(a=2Y_t-I\).
Then \(\|I-a^2\|\le9/16\) and the projection is
\[
       \tfrac12\left(I+a\sum_{j\ge0}4^{-j}\binom{2j}{j}(I-a^2)^j\right).
\]
If \(Y_t\) has support in a word ball of radius \(L\ge1\), the \(j\)-th summand with the factor \(a\) has propagation at most \((2j+1)L\) and norm at most \((5/4)(9/16)^j\).
Applying to identity vectors and multiplying by the weight \(e^{\eta |g|}\) gives absolute convergence in the weighted square norm whenever \(e^{2\eta L}9/16<1\).
This choice works throughout the ball.

The argument controls the possible values of ranks.
It does not give constancy almost everywhere for central group-ring matrices or the sharper denominator \(q\) after the cyclic average.

## Current assessment

[Selected decision](#decision-reviewed-twisted-polynomials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:59 |
| status | open |
| reason | The deformation formula, arithmetic constraints, uniformity and central application await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions for projection traces, ranks and central extensions. |
| argument | [Argument](#argument) | Resolution, deformation on a line, multivariate interpolation, finite list, Fourier analysis and exponential coefficients. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Uniform projection tests and rapid decay on a Cayley graph. |
| dependency | [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Ordinary projection traces. |
| dependency | [NR97](../audits/literature/NR97/readme.md#yin) | Bounded integral representatives for central extensions. |
| dependency | [CY19](../audits/literature/CY19/readme.md#yin) | Smooth evaluation on K-theory, hypotheses on hyperbolic groups and trace pairing under a one-parameter deformation. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the cyclic quotients and base group. |
| dependency | [C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Contractible two-dimensional universal cover for the full complex. |

### Decision reviewed-twisted-polynomials

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:05 |
| status | proved |
| reason | I accept the projection trace and rank statements after checking the direction and normalization of the deformation, the difference estimates, the finite list and the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions for projection traces, ranks and central extensions. |
| argument | [Argument](#argument) | Resolution, deformation on a line, multivariate interpolation, finite list, Fourier analysis and exponential coefficients. |
| dependency | [C1162](Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Uniform projection tests and rapid decay on a Cayley graph. |
| dependency | [C1163](Yin_C_A1163_v1.md#decision-reviewed-graph-assembly) | Ordinary projection traces. |
| dependency | [NR97](../audits/literature/NR97/readme.md#yin) | Bounded integral representatives for central extensions. |
| dependency | [CY19](../audits/literature/CY19/readme.md#yin) | Smooth evaluation on K-theory, hypotheses on hyperbolic groups and trace pairing under a one-parameter deformation. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the cyclic quotients and base group. |
| dependency | [C755](Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Contractible two-dimensional universal cover for the full complex. |
| review | [R1117](../audits/reviews/Yin_R_A1117_v1.md#finding) | All four parts, including the cyclic bound and the decay requirement in the local converse. |
