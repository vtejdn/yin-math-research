---
author: Yin
---

# The exact contribution of a finite circuit to the logarithm in a fixed integral template

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I returned on 2 January 2027 UTC to the injective system of [C1114](Yin_C_A1114_v1.md#an-injective-template).
The lower bound there on mass near zero leaves open whether the auxiliary system already has infinite loss for one finite input.
Here the bit is an actual involution average.
The whole contribution apart from the input log can be computed without any decay information on the input spectrum.

## Statement

### A computable correction

Let \(A\) be an injective \(k\)-square matrix over \(\mathbb Z G\), with left convolution and regular trace \(\mathrm t\) summed on matrix diagonals.
Use a signed circuit of \(s\) gates as in [C482](Yin_C_A0482_v1.md#statement), with \(n=2k+3s\), or use \(n=k\) directly if every row and column has at most three terms counting signed multiplicity.
Write
\[
             d=\max(1,\lceil\log_2 n\rceil),\qquad D=2^d .
\]
Use the group extensions and the integral word matrix \(Y\) obtained in [C1114 (5)](Yin_C_A1114_v1.md#an-injective-template) with \(P_{\rm bit}=C_2\), using the explicit linearization below.
The size and all formal coefficients are fixed independently of \(G,A,k,s\).
Use the following numbers from the construction.

* \(T\) is the time period in [C491](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits), \(m\) the number of time bits, \(c_t\) the fraction of bit strings of full period.
* \(\delta=2^{-\lceil\log_2(2m)\rceil}\), and \(\pi=\delta^2(1-\delta)^{m-1}\) is the mass of the selected marker pattern.
  Write \(\beta=\pi c_t/T\).

The matrix \(Y\) is injective and for the omitted-zero logarithm one has
\[
          \boxed{\quad \mathcal P(Y)=\frac{2\beta}{D}\mathcal P(A)+\lambda ,
                     \qquad |\lambda|\le C .\quad}                    \tag{1}
\]
The constant \(C\) is computable and absolute for the chosen template, and
\[
          \frac{2\beta}{D}\ \ge\
                \frac{c}{n(d+1)^2(1+\log(d+1))^4}
\]
with \(c>0\) absolute.
The multiplier \(2\beta/D\) and the correction \(\lambda\) in (1) are computable to any prescribed accuracy given the finite construction data and a word algorithm for the group of the input labels.
This assertion includes inputs with logarithm minus infinity and does not require the value of \(\mathcal P(A)\).
There is a positive inverse moment of \(|Y|\) if and only if there is one of \(|A|\), with no assertion of a common exponent.
If all torsion in \(G\) has order dividing two then this holds for the new group.

Consequently there is a computable sequence of markings of one fixed integral word matrix on finitely generated groups with uniformly decidable word problems and only torsion of order dividing two, with injective evaluations \(Y_i\) such that
\[
                     -\infty<\mathcal P(Y_i)\longrightarrow-\infty .    \tag{2}
\]
Each has a positive inverse moment.
The finite values are uniformly computable.

## Argument

### Bounds for the inverses of the fixed expressions

Use \(\ell=\mathrm t\log|\cdot|\) counting the kernel.
On injective bounded matrices this is \(\mathcal P\).
Use [Haagerup and Schultz, Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
In the affiliated ring with integrable positive logarithm, \(\ell\) is additive on products, allowing minus infinity.
Elementary shears over it have log zero.
On each nonzero corner we rescale its normalized trace by its mass.

We will track estimates of the form
\[
             \mathrm t\mathbf1_{(R,\infty)}(|U|)\le C_0 R^{-a}
                              \qquad(R\ge1,\ a>0).                    \tag{3}
\]
They imply a finite positive moment of some order by integration, and conversely any such moment gives (3).
They pass to adjoints, sums and products, including rectangular blocks, with computable changes of constants and exponents.
For sums take the intersection of the subspaces bounded by \(R\) to obtain the bound \(2R\).
For \(UV\) restrict to the corresponding subspace for \(V\) and to the inverse image under \(V\) there of the subspace for \(U\).
The extra codimension is at most the trace of the discarded projection for \(U\), by polar decomposition after projecting the output of the restriction of \(V\).
The resulting bound is \(R^2\).
Use spectral subspace comparison as in [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), adjusting constants near one by total dimension.
These arguments apply to closed affiliated sums and products since the restricted operators are bounded on the indicated subspaces.
They also justify forming finite block matrices by addition with coordinate inclusions.

We use the formulas and notation of [C491](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) and [C1114](Yin_C_A1114_v1.md#an-injective-template).
For the involution average bit no inverse is needed in the bit itself.
The off-diagonal operator \(B_j\) in the address flip of C491 (2) has absolute value distributed as \(|\sin\theta|\) for uniform angle, so \(B_j^{-1}\) satisfies (3) with exponent one.
The inverse of \(z-1\) for the auxiliary infinite cyclic generator has the same estimate up to an absolute factor, by the chord bound.
These bounds hold for the fixed unshifted formulas and their unitary conjugates.

For a contraction \(U\) of degree one under a trace-preserving circle action in trace one,
\[
                 \|(I-rU)^{-1}\|_2^2\le(1-r^2)^{-1}\qquad(0<r<1)
\]
by orthogonality in the geometric series.
On the input spectral space of \(|I-U|\) up to \(u\in(0,1)\), the norm of \(I-(1-u)U\) is at most \(2u\).
Its inverse has norm ratio at least \(1/(2u)\) on the image of this subspace.
The image has the same dimension, so this dimension is at most \(4u^2/(1-(1-u)^2)\le4u\).
In particular \(I-U\) has an affiliated inverse satisfying (3) with absolute constants.

To apply this also to the **second** shift, first check the first marker expression globally.
In [C491 (4)](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift) take \(V=V_0,\ b=r_0,\ P_0=p_0,\ C=\rho p_{00}\), with \(\rho\) rotating the columns of the second factor.
The operator \(C\) is a contraction in a separate factor.
On each nonzero pattern of first marks beginning at a mark, let \(j\) be the number of steps to the next mark, counting the return after a full period.
The expression \(W_0\) acts there as \(V_0^{j-b} C^j\).
Indeed the cut at \(Q_0=V_0^{-1}p_0 V_0\) selects only the power \(j-1\) in the geometric inverse.
The expression vanishes on the other inputs.
The images for distinct initial patterns beginning at a mark are orthogonal, since passing to the next mark permutes such patterns with inverse the preceding mark.
This also holds for patterns of shorter period.
Now \((C^j)^* C^j\) is the product of the \(j\) consecutive bit projections of the second factor, by collecting the rotations.
Thus \(p_1=W_0^*W_0\) is a projection globally, and its translates under \(V_1\) commute.
On \(\Pi_0\) it gives precisely the row indicator in [C491 (5)](Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts).

Consequently every inverse in C491 (4) and C1114 (4) is of the preceding contraction form.
For the second use of C491 (4), \(C\) is a product of the time rotation with a choice between two free unitaries on complementary commuting projections.
The degree action of the relevant shift \(V_i\) fixes all other factors in each contraction, including \(p_1\) for \(i=1\).
The first-return expressions in C1114 (4) use \((1-p_i)V_i\).
This list exhausts the inverse gates before linearization, since the instruction formulas use the already discussed bit flip, the fixed inverse of \(z-1\), group inverses and the two reads, without an inversion of the data matrix.
All the intermediate formulas therefore satisfy (3) uniformly.

### The logarithm outside the selected marker pattern

For the additional equations of [C1114 (4)](Yin_C_A1114_v1.md#an-injective-template) we need a quantitative version of the [first-return calculation of C735 (4)–(5)](Yin_C_A0735_v1.md#one-position-per-period).
For period \(b\), mark \(p\) and shift \(V\), write
\[
           R=pV(1-(1-p)V)^{-1}p,\qquad
           J=\binom{1-p}{R-V^b p}.
\]
On the unmarked input \(J\) is isometric.
Partition the marked input by the number \(k'\) of marks per period.
On a part with \(k'\ge1\), the map \(U=V^{-b}R\) is unitary there by the permutation of successive marks using powers of \(V\).
One has
\[
                              U^{k'}=V^{b(1-k')}
\]
on this part, with identity return \(U=I\) when \(k'=1\).
Thus the kernel of \(J\) is exactly the event \(\Pi\) of a mark in the first position and none at the other positions, as in C735.
The computation will be used at stage zero and then at stage one restricted to \(\Pi_0\).

For \(k'\ge2\) the trace law of \(U\) in that part is uniform on the circle, scaled by the mass of the part.
Indeed each nonzero positive power \(U^l\) is a sum on starting patterns of translations by \(V^{j-lb}\), where \(j\) is the advance through \(l\) successive gaps.
Each gap is strictly less than \(b\).
The projections of the patterns have degree zero under the action rotating \(V\), so every such term has trace zero, and similarly for the adjoint powers.
This determines the law by trigonometric approximation.
For the second use, the projection \(\Pi_0\) also has degree zero for \(V_1\).
Consequently on the complement of \(\Pi\) the Gram of these two equations has an inverse satisfying (3) with exponent \(1/2\) and an absolute bound by the distribution of \(|1-e^{i\theta}|^2\).
The different parts are orthogonal after applying \(J\), since the second row acts inside the marked subspaces at each count and the first row vanishes on them.

Set \(S=\mathcal B^*\mathcal B\) for the full rectangular stack of C1114, and use \(P\) for the projection \(\Pi_1\) repeated on all its input coordinates.
The two tests of stage zero kill \(\Pi_0\).
The tests of stage one reduce \(\Pi_0\), and there kill \(\Pi_1\).
The evaluated original square block \(\mathcal B_0\) reduces \(P\), by the list identities on the selected pattern as in C1114.
Thus \(P\) reduces \(S\).
Replace the \(P\) block by the identity, writing
\[
                     S'=P+(I-P)S(I-P).
\]
Its inverse satisfies (3) uniformly.
Indeed on \(I-\Pi_0\) keep the stage zero Gram, on \(\Pi_0-\Pi_1\) keep the stage one Gram, and on \(P\) keep the identity.
The discarded terms are positive, and this block lower bound has the required inverse estimate.
For the comparison with an affiliated sum one can intersect a spectral subspace up to \(u\) with the domains of the summands by spectral truncation, at arbitrarily small cost in dimension.
No nonzero vector in these domains can belong also to the spectral space of the lower bound strictly above \(u\).
The trace comparison follows as in (3).

### Replacing the input and computing the difference

The kernel-free square expression \(S\) has a realization
\[
           S=d_0-c_0 a^{-1}b_0,\qquad
           H=\begin{pmatrix}a&b_0\\ c_0&d_0\end{pmatrix},
           \qquad Y=a_0 H,
\]
with fixed rational group-ring matrices and a fixed positive integer denominator \(a_0\), by [the auxiliary equations in C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Use the realization by recording each operation separately, taking adjoints down to the original gates and using the adjoints of their inverses.
Here \(a^{-1}\) satisfies (3) uniformly.
Indeed in parallel sums the auxiliary inverse is block diagonal, and for products the extra intermediate equation has identity pivot.
At an inverse gate the auxiliary block of the enlarged system is the previous whole matrix, up to permutations or signs.
Its inverse follows by block triangular elimination from the old auxiliary inverse and the inverse of the gate input.
The bounds just proved and the rules of (3) thus give this assertion inductively.
All uses of ordinary log additivity are consequently inside the logarithmic ring.

Consider a comparison matrix of the same size
\[
           H'=\begin{pmatrix}
                    a& b_0(I-P)\\
                    (I-P)c_0& P+(I-P)d_0(I-P)
               \end{pmatrix}.
\]
It is over the rational group ring, since \(\Pi_0\) is a product of the specified first bits and complements, and on it \(\Pi_1\) requires a product mark on one row and the complementary events on all other rows.
One uses this finite formula in \(H'\) alone.
In particular the number of its terms can grow.
The norm of \(H'\) is bounded by an absolute computable constant using the original blocks and the projection norms.
The Schur complement is \(S'\), so the inverse of \(H'\) satisfies (3) uniformly by the triangular formula.
It follows that \(|\ell(H')|\) is bounded by a computable constant.

The log of \(H'\) is computable with the stipulated word algorithm.
The extensions have uniform word tests as in [C1114](Yin_C_A1114_v1.md#groups-and-word-problems).
The free lists in each HNN extension are detected by the projected free words, with the remaining direct factors tested after lifting the list word.
This part needs only the word algorithm in the subgroup generated by the initial labels.
The actual finite bit patterns and lists are computable.
Hence one can compute every power trace of \(H'^*H'\) exactly.
For \(0<\epsilon<1\), replacing the log of a singular value \(u\) by \(\log\max(\epsilon,u)\) costs at most \(C_0\epsilon^a/a\) in trace using (3) for the inverse with constants \(C_0,a\) in that estimate.
As a function of \(u^2\) the replacement is Lipschitz with constant \(1/(2\epsilon^2)\).
On a known interval \([0,M]\) containing the squared spectrum use the polynomial at \(x\) obtained by taking the expectation of the function at \(M Z/n'\) for \(Z\) binomial with parameters \(n',x/M\).
Its uniform error is at most \(M/(4\epsilon^2\sqrt{n'})\) by variance.
The finitely many function values can be approximated by rationals with any desired common error, adding at most this error in the positive binomial average.
Taking account of the fixed total trace gives the required algorithm.

Let \(r\) be the size of \(H\).
The full logs of \(H,H'\) have the same finite contribution \(\ell(a)\) and identical logs on the complementary block of their Schur complements.
Thus
\[
              \mathcal P(Y)=r\log a_0+\ell(H')
                              +2\ell(\mathcal B_0|_P).               \tag{4}
\]
The last log uses the original trace restricted to \(P\).
The marker rows vanish there.
There is no subtraction of two infinite values.

On \(P\), the shorter time orbits give identities.
On the full orbits the lower pivot of [C1114 (3)](Yin_C_A1114_v1.md#an-injective-template) is unit triangular in time order since the last state is cut.
The entries may be unbounded, but belong to the logarithmic ring by (3), and there are only finitely many entries for each input.
The pivot has log zero by successive shears.
The top complement is the identity off the starting strings, and acts on them as
\[
                   -h_z^{2d}D_*\,\Phi(A')\,D_*^{-1},
                             \qquad h_z=(z-1)/2.
\]
Use the unrestricted address units of C1114, not the spectral cutoff there.
The trace fraction of the starting strings with the selected markers is \(\beta\).
The data factor is independent and its matrix-unit copy \(\Phi\) multiplies the summed trace by \(1/D\).
The \(D_*\) and its inverse are in the logarithmic ring by the finite product of the bit formulas.
Their logarithms cancel.
The infinite order of \(z\) gives \(\ell(h_z)=-\log 2\) in trace one by the [circle computation in C3012](Yin_C_A3012_v1.md#argument).
Also \(\ell(A')=\mathcal P(A)\) by the [acyclic circuit equations in C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) and identity padding.
This yields
\[
           \ell(\mathcal B_0|_P)
                        =\beta\big(D^{-1}\mathcal P(A)-2d\log2\big),
           \qquad
           \lambda=r\log a_0+\ell(H')-4d\beta\log2 .
\]
Use \(T_0=C_*(d+1)^2\) with a fixed positive integer \(C_*\) as in C491, so \(d\beta\le1\).
We have \(D\le2n\), \(T<2T_0\), \(m=O((1+\log(d+1))^2)\), \(c_t\) bounded below and \(\pi\ge1/(32m^2)\) by the same construction.
This proves (1) with the asserted constants.

### Inverse moments and effective large finite losses

For an injective square matrix a positive inverse moment is equivalent to (3) for its affiliated inverse.
The comparison between \(Y^{-1}\) and \(S^{-1}\) in this condition works in both directions by the block inverse formula, since \(a^{-1}\) satisfies (3) and \(S^{-1}\) occurs as a corner of \(H^{-1}\).
We already have (3) for the inverse of the complement.
On \(P\) we have the inverse of the Gram of \(\mathcal B_0\).
Its distribution is that of the square of the absolute value of \((\mathcal B_0|_P)^{-1}\), by taking the adjoint in the polar decomposition.
Squaring merely changes the exponent.
For this last inverse apply the block formula again, using the finite geometric inverse of the lower pivot.
The inverse in the starting strings is
\[
                        -D_*\,\Phi(A'^{-1})\,D_*^{-1}h_z^{-2d}.
\]
All factors except the copy of the input inverse satisfy (3), as do their inverses, with constants and exponents now allowed to depend on the circuit.
The starting strings have positive trace.
Thus (3) here is equivalent to (3) for \(A'^{-1}\), and then for \(A^{-1}\) by finite elimination with bounded invertible multipliers.
This proves the inverse moment assertion.

For (2) take the effective **searched** inputs \(A\) in [C1114](Yin_C_A1114_v1.md#effective-small-spaces) with \(P_0=2^m\) for sufficiently large multiples \(m\) of \(2000\).
Here \(P_0,m\) are the arithmetic parameters, unrelated to the earlier marker notation.
To specify an effective sequence without an initial threshold, run the searches for all such positive multiples in parallel, retaining successful certificates at successively larger parameters.
Use the dimensions \(k,n_0\) with \(n_0\) denoting the number of small directions called \(n\) in that argument.
Test also the displayed size bounds there, rounding by integer powers.
Then
\[
     n=2k+3s\le n_0 P_0^{1-9\cdot10^{-10}},\qquad n_0\le 2^{m^2},
     \qquad b_A(2^{-P_0/4})\ge n_0 .
\]
The word tests and the two certificates are as in C1114, including verification of the two supplied rational inverses.
The first certificate expresses \(A\) as a product of two such units with a diagonal of identities and \(\zeta-1\) between them.
Since \(\zeta\) has infinite order, the chord law of \(|\zeta-1|\) gives (3) for \(A^{-1}\) with effective constants, by multiplying by the known bounded inverses.
In particular \(\mathcal P(A)\) is finite and computable just as for \(H'\).

The padded sparse \(A'\) has norm at most three by the row and column sums and retains the \(n_0\) small directions by C482.
Hence
\[
               \mathcal P(A)=\mathcal P(A')
                     \le D\log 3-\tfrac14 n_0 P_0\log 2 .
\]
Since \(d=O(m^2)\), (1) gives (2).
The output values are computable by the preceding formula and the inverse moments exist.
The data groups are torsion-free with uniform word algorithms by C1114.
The output groups use the same free products, HNN extensions, direct products and actions by torsion-free groups as in that proof, with bits of order two.
All torsion orders therefore divide two, and restricting to the generated markings gives the asserted finitely generated groups.

## Current assessment

[Selected decision](#decision-reviewed-log-correction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:17 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One fixed integral template retaining the logarithm of every injective circuit with a specified trace factor, a uniformly bounded computable correction and preservation of the existence of an inverse moment. A computable sequence of finite logarithms tending to minus infinity. |
| argument | [Argument](#argument) | Power bounds for the fixed inverse gates and return tests, removal of the selected marker pattern, exact calculation in the remaining input sector and use of the certified finite circuits. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective template, start correction, two marker tests, exact complement at a full orbit, effective input certificates and the group algorithms. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Bit inverse and law, instructions, period estimates and the two reads. The bit used here is the projection for a group of order two. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definitions, identity pivots, padding and the list procedure. |
| dependency | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First return on a periodic marker pattern with any number of marks. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary equations for actual rational operations over a group ring. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison in finite trace. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Mean logarithm of the circle distance from one. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring with summed trace and block shear calculation. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The integrable positive logarithm ring and full determinant multiplicativity, including unbounded factors. |

### Decision reviewed-log-correction

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:24 |
| status | proved |
| reason | The first read gives a projection globally, so the two shift denominators admit uniform estimates. Off the chosen marker pattern the first-return Grams supply power tails for the inverse of the comparison. The input contributes with the stated trace factor, and all other terms have a computable bounded sum. This yields finite computable values tending to minus infinity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One fixed integral template retaining the logarithm of every injective circuit with a specified trace factor, a uniformly bounded computable correction and preservation of the existence of an inverse moment. A computable sequence of finite logarithms tending to minus infinity. |
| argument | [Argument](#argument) | Power bounds for the fixed inverse gates and return tests, removal of the selected marker pattern, exact calculation in the remaining input sector and use of the certified finite circuits. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective template, start correction, two marker tests, exact complement at a full orbit, effective input certificates and the group algorithms. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Bit inverse and law, instructions, period estimates and the two reads. The bit used here is the projection for a group of order two. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definitions, identity pivots, padding and the list procedure. |
| dependency | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First return on a periodic marker pattern with any number of marks. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Auxiliary equations for actual rational operations over a group ring. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison in finite trace. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Mean logarithm of the circle distance from one. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring with summed trace and block shear calculation. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | The integrable positive logarithm ring and full determinant multiplicativity, including unbounded factors. |
| review | [R3013](../audits/reviews/Yin_R_A3013_v1.md#finding) | Independent review of the full correction, inverse moment equivalence, effective sequence and applicability of the cited estimates. |
