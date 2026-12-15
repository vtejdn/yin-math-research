---
author: Yin
---

# A zero Fuglede–Kadison determinant over the integral group ring from a nonconstant cyclic trace

On 15 December 2026 UTC a delegated researcher for Yin investigated the [character comparison in S39](../strategies/Yin_S_A0039.md#short-intervals-of-character-ratios) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The [cyclic trace hypothesis of C546](Yin_C_A0546_v1.md#statement) yields arbitrary symmetric measurable cuts in a rank closure.
Here two nested arcs suffice.
The [finite operations of C545](Yin_C_A0545_v1.md#spectral-projections-from-disjoint-copies) give a projection in the actual rational regular closure between the two arc projections.
We use two such projections in an overgroup of the integer Heisenberg group.
The main researcher and the delegate independently identified the use of the zero density estimate of [C544](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) to exclude the exact kernel.
Long intervals of a slow rotation then give the divergent sum.
I add the quantitative transfer to the injective test and the consequences for complete deletion and finite denominators.

## Statement

Let \(\mathcal G\) be either the class of all discrete groups or the class of all torsion-free discrete groups.
Use left convolution, the group trace \(\tau\) on the group von Neumann algebra \(\mathcal N(G)\) and its unnormalized matrix extension \(\operatorname{tr}\).
Write \(R_K(G)\) for the actual \(*\)-regular closure of \(K G\) in the affiliated algebra and \(E_K(G)\) for its closure in rank distance, as in [C546](Yin_C_A0546_v1.md#statement).
For a bounded matrix \(T\) write
\[
           b_T(s)=\operatorname{tr}\mathbf1_{(0,s]}(|T|),\qquad
           L(T)=\int_0^1 b_T(s)\,\frac{ds}{s}.
\]
Thus \(L\) omits zero.

Suppose there are \(G\in\mathcal G\), an infinite-order element \(h\in G\) and a finite matrix projection \(P\) over \(E_{\mathbb C}(G)\) commuting with the diagonal action of \(h\) such that
\[
                            \operatorname{tr}(h^{-1}P)\ne0.            \tag{1}
\]
Then there are a finitely generated group in \(\mathcal G\), a square integral group-ring matrix \(B\) there and \(c>0\) such that
\[
                  b_B(2^{-j})\ge c/j\qquad(j\ge1).                   \tag{2}
\]
In particular the omitted-zero logarithm of \(B\) is \(-\infty\).
In fact \(B\) in (2) may be taken to be an injective positive integral Gram matrix, allowing a change of group.

Consequently, individual determinant class throughout \(\mathcal G\) forces
\[
       \operatorname{tr}(h^a P)=0\qquad(0\ne a\in\mathbb Z)
\]
for every such commuting pair, by applying the contrapositive to \(h^{-a}\).
In the torsion-free case this implies [all five assertions of C545](Yin_C_A0545_v1.md#statement).
In particular all matrix projections over the complex rank closure have constant center-valued dimension, and the intersection of that closure with the affiliated algebra of any abelian subgroup is a field.
For these consequences it suffices to assume the following condition on the selected class.
For every injective positive integral Gram matrix \(B\) on every finitely generated member,
\[
                       \liminf_{j\to\infty} j b_B(2^{-j})=0.         \tag{8}
\]
Use [the rank denominator of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations), defined by the additive group of kernel dimensions of complex group-ring matrices.
Under (8) every group in the class with finite rank denominator satisfies \(D_G=R_{\mathbb C}(G)=E_{\mathbb C}(G)\), where \(D_G\) is the actual division closure of \(\mathbb CG\).
For a torsion-free member, the rank denominator equals the supremum of the nilpotence indices of scalar elements of \(R_{\mathbb C}(G)\), with infinity allowed.
In particular under (8) failure of complete deletion on a finitely generated torsion-free group requires arbitrarily large nilpotence indices there.
The [last section](#consequences-for-complete-deletion) also gives the unconditional alternative if a finite-denominator group fails equality of the two algebraic closures.

The hypothesis (1) is unresolved.
The argument does not prove that failure of strong Atiyah alone supplies (1).

## Argument

### Two nested arcs from a finite expression

By [C546, assertions 1 and 2](Yin_C_A0546_v1.md#decision-reviewed-integral-masks), (1) gives a finitely generated \(J\in\mathcal G\), an infinite-order central \(u\in J\) and an integral matrix whose kernel projection has nonzero trace pairing with \(u^{-1}\).
This projection is in the actual rational regular closure by taking a relative inverse.
The [scalar reduction of C545, (4)](Yin_C_A0545_v1.md#scalar-projections-with-the-same-summed-fourier-coefficients) uses only supports and subtraction.
Since it preserves the total pairing and uses finitely many coordinates, it gives a scalar projection \(p\in R_{\mathbb Q}(J)\) with \(\tau(u^{-1}p)\ne0\).
Let \(f\) be its trace-preserving expectation onto \(\mathcal N(\langle u\rangle)\), with \(u\) the Haar coordinate \(w\) on the circle.
Then \(0\le f\le1\) and \(c_1=\int \bar w f(w)\,dw\ne0\), using Haar probability.

For an independent infinite cyclic generator \(v\), form the amalgam of two groups \(J_i\times\langle v\rangle\) over \(\langle b,v\rangle\cong\mathbb Z^2\), with \(b\) identified with \(u_1\) and \(u_2v^{-1}\), respectively.
The generator \(v\) is the same in both and is central.
For the two copies \(p_i\) take \(p_1\wedge(1-p_2)\).
Its expectation onto \(\mathcal N(\langle v\rangle)\) is
\[
            H(\lambda)=\frac12\int |f(w)-f(w\lambda)|\,dw          \tag{3}
\]
by [C545, (5)–(6)](Yin_C_A0545_v1.md#translates-of-the-conditional-trace).
Here \(p_i\) commute with the amalgamated abelian algebra, and the expectations onto it are \(f(w)\) and \(f(w\lambda)\) in the \(b,v\) coordinates.
The positive part of their difference has integral (3) since both terms have the same integral.
Translation is continuous in \(L^1\) by continuous approximation, so \(H\) is continuous.
Also \(H(1)=0\) and \(2H(\lambda)\ge |1-\lambda||c_1|\), by pairing the difference with \(\bar w\).

Use \(\mathbb T=\mathbb R/\mathbb Z\) for angles, with \(\mathrm e(a)=\exp(2\pi\mathrm i a)\).
Write \(I_\beta=\{a\in\mathbb T:\operatorname{dist}(a,0)<\beta\}\) using the circle distance, and \(\pi_\beta(v)=\mathbf1_{\mathrm e(I_\beta)}(v)\).
For any \(0<\beta<1/2\) take \(j\ge2\) such that
\[
      H(\mathrm e(a))\ge2^{1-j}\quad(a\notin I_\beta),
\]
and then choose \(0<\alpha<\beta\) with \(H(\mathrm e(a))\le2^{-j}\) on \(I_\alpha\).
Over a finite amalgam of copies of the group for (3), this time over the common central \(\langle v\rangle\), there is a projection \(Z\) in the actual rational regular closure with expectation
\[
                      1-\min\{1,(2^j H-1)_+\}.                       \tag{4}
\]
Indeed the join of two disjoint copies of a projection of conditional trace \(g\) has conditional trace \(\min(1,2g)\) by [C545, (5)](Yin_C_A0545_v1.md#conditional-trace-of-the-meet).
Iterate \(j-1\) times on disjoint lists starting from (3).
The meet of two copies of the result has conditional trace \((2\min(1,2^{j-1}H)-1)_+\), so its complement gives (4).
All these meets and joins use only sums, complements and supports, the latter obtained by relative inverses.
No infinite join or limit in rank is used.

On \(I_\alpha\) the expectation in (4) is one and outside \(I_\beta\) it is zero.
By faithfulness applied to the compressions of \(1-Z\) and \(Z\), respectively,
\[
                          \pi_\alpha(v)\le Z\le\pi_\beta(v).         \tag{5}
\]
The two spectral cuts in this inequality need not themselves be rational expressions.
We use the [amalgam normal forms of C545](Yin_C_A0545_v1.md#conditional-trace-of-the-meet) throughout.
They embed the factors, and a finite-order element is conjugate into a vertex group, so these finite constructions preserve torsion-freeness.
Finite generation holds since each amalgam uses finitely many finitely generated groups.

### The two coordinates of the Heisenberg group

Take the integer Heisenberg group
\[
                 \mathcal H=\langle x,y,z:
                    z\text{ central},\quad xy=zyx\rangle .
\]
Equivalently use upper unitriangular \(3\)-by-\(3\) integer matrices with \(x,y,z\) the elementary generators in positions \(12,23,13\).
The relations reduce words to \(y^n x^a z^b\) and the matrices distinguish them.
Every nonidentity element has infinite order, as seen first on the two adjacent entries and then on the central entry.

Take (5) first for \(v=y\) with \(\beta_y=1/512\), getting an inner radius \(\alpha_y>0\).
Then take (5) for \(v=x\) with \(0<\beta_x<\alpha_y\), getting \(0<\alpha_x<\beta_x\).
Amalgamate each of the two constructed groups to \(\mathcal H\) over the indicated infinite cyclic subgroup.
This gives a single finitely generated group \(W\in\mathcal G\) and \(X,Y\in R_{\mathbb Q}(W)\) with
\[
        \pi_{\alpha_x}(x)\le X\le\pi_{\beta_x}(x),\qquad
        \pi_{\alpha_y}(y)\le Y\le\pi_{\beta_y}(y).
\]
The subgroup inclusions preserve the trace, spectral measures, relative inverses and meets by right coset decomposition of the regular representations.
We use \(T=YX\).
Neither \(X\) nor \(Y\) has to commute with \(z\).

We claim
\[
                 \pi_{\beta_x}(x)\wedge(1-\pi_{\alpha_y}(y))=0 .      \tag{6}
\]
It suffices to check this in \(\mathcal H\).
Fourier transform in the \(a,b\) indices of \(y^n x^a z^b\) gives coordinates \((w,t)\in\mathbb T^2\) with Haar measure and sequences indexed by \(n\in\mathbb Z\).
Left \(x\) multiplies the \(n\)-th term by \(\mathrm e(w+nt)\), left \(y\) shifts \(n\) to \(n+1\) and \(z\) acts by \(\mathrm e(t)\).
For almost every \(t\) the rotation by \(t\) has infinite order.
A vector in the meet vanishes at indices with \(w+nt\notin I_{\beta_x}\) and its index Fourier transform is supported on the complement of \(I_{\alpha_y}\).
Modulating the sequence by \((-1)^n\) centers that complementary arc without changing the zero set.
Apply the [rotation calculation of C544, (5)–(7)](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) at each such \(t\).
The prescribed zeros have logarithmically weighted density \(1-2\beta_x\) along the subsequence there for almost every \(w\).
The arc has length \(1-2\alpha_y<1-2\beta_x\).
In particular the Jensen estimate there at any nonzero sample bounds the weighted count, divided by twice the radius, by \(1-2\alpha_y+o(1)\), which is impossible.
This proves (6).
It follows that \(\ker T=\ker X\), since \(X\xi\) belongs to the meet in (6) whenever \(T\xi=0\).

### Long intervals of a slow rotation

Put \(a=\alpha_x\).
For each even \(N\ge2\) define the projection \(E_N\) in the algebra of \(\langle x,z\rangle\) by the angles
\[
       \arg(x)/(2\pi)\in[0,a/(8N)),\qquad
       \arg(z)/(2\pi)\in[a/(4N),a/(2N)).
\]
It has trace \(a^2/(32N^2)\).
The projections \(y^j E_N y^{-j}\) for \(0\le j<N\) are pairwise orthogonal and lie below \(\pi_{\alpha_x}(x)\).
Indeed conjugation sends \(x\) to \(z^{-j}x\), so at a fixed allowed \(t\) their intervals are translated by \(jt\), with step larger than their lengths and all endpoints strictly below \(a\).
Consequently \(y^i E_N y^{-j}\) are matrix units on their sum.

Take the subspace \(U_N\subset\mathbb C^N\) defined by the \(N/2\) conditions that
\[
                p_v(s)=\sum_{j=0}^{N-1}v_j s^j
                       \quad\text{is divisible by }(s-1)^{N/2}.
\]
It has dimension \(N/2\).
For every unit vector \(v\in U_N\) and \(s\in\mathrm e(I_{\beta_y})\), the binomial expansion at one gives
\[
           |p_v(s)|\le \sqrt N\,2^N(1/64)^{N/2}\le 2^{-N},
\]
since \(|s-1|\le2\pi/512<1/64\).
This is the small arc case of the truncation used in [C672](Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies).

For each member \(v\) of an orthonormal basis of \(U_N\) take \(A_v=p_v(y)E_N\).
The matrix units give \(A_v^* A_w=(\sum_j \bar v_j w_j) E_N\).
Hence \(P_N=\sum_v A_v A_v^*\) is a projection with
\[
                 P_N\le X,\qquad \tau(P_N)=a^2/(64N).
\]
For \(J_y=\pi_{\beta_y}(y)\) we have
\[
        A_v^* J_y A_v
             =E_N p_v(y)^*J_y p_v(y) E_N
             \le 4^{-N} E_N
\]
by the pointwise bound on the arc.
Since \(X P_N=P_N\) and \(Y\le J_y\), traciality gives
\[
              \tau(P_N T^*T P_N)\le 4^{-N}\tau(P_N).
\]
Cut \(P_N T^*T P_N\) on the \(P_N\)-space at and below \(2^{-N}\).
The retained projection has trace at least \((1-2^{-N})\tau(P_N)\).
On its range the norm of \(T\) is at most \(2^{-N/2}\), and the range is orthogonal to \(\ker T=\ker X\).
By the [spectral dimension comparison of C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold),
\[
                         b_T(2^{-N/2})\ge a^2/(128N).                \tag{7}
\]
The trace estimate does not require the images of the different \(A_v\) under \(Y\) to be orthogonal.

Use [C516, (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) on this single expression in \(R_{\mathbb Q}(W)\).
It gives an integral matrix over \(W\) whose positive singular count up to \(s\) is at least \(b_T(s)\), since the comparison threshold \(s/\sqrt{1+s^2}\) is at most \(s\).
Padding by zeros to a square matrix preserves the positive singular counts.
Taking \(N=2j\) in (7) proves (2) with \(c=a^2/256\).
Integrating on successive dyadic intervals gives \(L(B)=\infty\) by the harmonic series, while the positive logarithm is bounded on the spectrum.
To retain the rate for an injective positive integral Gram matrix, apply the [last, exact matching case of C461 (2)](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero).
Use \(B\) just obtained as the original matrix \(Y\) there and its actual nullity for the parameter \(d\).
If this nullity is an integer use the diagonal supplement there.
If it is nonintegral in the torsion-free case then \(B\) itself supplies the failure needed for that supplement construction.
C461 also treats arbitrary nullities in the class allowing torsion.
The resulting injective positive Gram matrix \(A\) in the same class satisfies \(b_A(v)\ge b_B(v)\) for \(0<v\le1\).
Indeed the added rows leave at least the excess dimension above the number of added constraints, which in the exact matching case is \(b_B(v)\) as in C461.
Passing to the finitely generated support subgroup preserves injectivity and the spectral measures.
This proves (2) for the asserted injective test.

### Finite comparison when torsion is allowed

There is a corresponding family with a single integral word matrix whose logarithms are unbounded below, using absolute phases instead of the ratios of C672.
The direct construction above already supplies individual divergence in both classes.
The finite calculation explains which trace gives the harmonic sum.

Take primes \(p_0\rightarrow\infty\) and use the Heisenberg group of order \(p_0^3\) with the same relations and all three letters of order \(p_0\).
Use the same finite expressions (3)–(5) with \(v\) cyclic of order \(p_0\).
The two edge maps from \(\mathbb Z\times C_{p_0}\) are still injective since \(u_i\) has infinite order.
The conditional trace calculation now integrates the same \(f\) over \(w\) for each \(p_0\)-th root \(\lambda\), so the clipping choices and the two pairs of radii remain unchanged.
The inequalities for \(H(\lambda)\) held pointwise.
Neither \(p_0\) nor an averaging projection of growing order enters the expressions.

Write \(\omega=\exp(2\pi\mathrm i/p_0)\).
At \(z=\omega^t\) with \(1\le t<p_0\), use [the matrix model of C672](Yin_C_A0672_v1.md#the-kernel-of-the-product), reindexing by the absolute \(x\)-exponent \(i\).
Thus \(x\) has entries \(\omega^i\), \(y\) shifts \(i\) to \(i+t\), and the change to the \(y\)-basis of eigenvalues \(\omega^j\) has entries \(p_0^{-1/2}\omega^{ij/t}\), with division modulo \(p_0\).
Each rank-one projection in this summand has trace \(p_0^{-2}\).
The rows in \(I_{\alpha_y}\) contain at least as many consecutive residues as the number of columns in \(I_{\beta_x}\) for large \(p_0\).
Their restriction to these columns is injective by the Vandermonde determinant at the distinct \(\omega^{i/t}\).
Therefore \(X\xi\) has zero component at all \(t\ne0\) if \(Y X\xi=0\).
Every projection in the finite subgroup below \(\pi_{\alpha_x}(x)\) and supported on these nontrivial summands is orthogonal to the kernel of \(Y X\), since \(X\) is the identity on that projection.
This does not require \(X,Y\) to preserve the summands.

For \(1\le t\le a p_0/8\) take the even integer \(N_t=2\lfloor a p_0/(4t)\rfloor\).
It satisfies \(N_t\ge a p_0/(4t)\).
There are \(t\) disjoint strings of columns
\[
           i=r+lt,\qquad 0\le r<t,\quad 0\le l<N_t ,
\]
all in \(I_{\alpha_x}\) after division by \(p_0\).
For each string use the \(N_t/2\) directions of \(U_{N_t}\).
In a row \(j\) the resulting entry on a unit vector has modulus \(p_0^{-1/2}|p_v(\omega^j)|\).
Hence on the direct sum of these subspaces the compression of \(J_y\) has trace at most \(4^{-N_t}\) times their dimension, in ordinary matrix trace.
The same spectral cut as above gives a subspace of dimension at least \(tN_t/4\) on which \(J_y\) has norm at most \(2^{-N_t/2}\).
Use these subspaces for all \(t\) at any common threshold, since \(J_y\) preserves the summands and \(Y\le J_y\).
The spectral dimension comparison and integration yield
\[
                L(YX)\ge \frac{\log 2}{8p_0^2}
                              \sum_{1\le t\le a p_0/8}t N_t^2
                         \ \ge\ c_a\log p_0
\]
for a constant \(c_a>0\) and all large \(p_0\).
The \(t\) disjoint strings at the same frequency supply the factor \(t\) in the sum.
The graph of C516 now gives one fixed integral word matrix by clearing its fixed rational coefficients and padding with zeros.
Indeed its equations use the same formal relative inverse operations throughout, and (1) of C516 transfers the lower bound on the positive singular counts to the resulting integral matrix at each threshold.
Its positive logarithm is uniformly bounded by its size and formal coefficient norm.
This finite realization uses torsion.

### Consequences for complete deletion

For each individual matrix with finite negative logarithmic integral, monotonicity of the singular count gives \(j b_B(2^{-j})\to0\).
Indeed the integral of the count over \([2^{-j},2^{-j/2}]\) against \(ds/s\) is at least \((j\log2/2)b_B(2^{-j})\) and tends to zero.
Thus (8) is necessary for universal determinant class.
Conversely (2) contradicts even (8) on the indicated tests.
It follows that (8) rules out (1) and implies all the stated vanishing conditions.
For every torsion-free group in the class they give [C545, assertions 1–5](Yin_C_A0545_v1.md#statement), including constancy of center-valued trace.
Use the [center-valued comparison in C417](Yin_C_A0417_v1.md#center-valued-comparison), specifically its last implication from constancy, for equality of the rank denominator and the index of nilpotence.
Here the denominator is [\(d(G)\) of C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations), using the unnormalized matrix trace, and the zero scalar contributes index one.

For clarity take any \(G\) in the selected class with \(d(G)<\infty\), including the case with torsion if the whole class is used.
The [calculation in C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) after its Fourier support assertion applies as follows, without a determinant sign assumption on any power.
By [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) the regular closure is semisimple Artinian.
Each central projection \(e\) of this ring is central in \(\mathcal N(G)\) because it commutes with the group.
Its coefficients vanish outside the subgroup of finite conjugacy classes by square summability, and under (8) they vanish at every infinite-order element by (1).
The torsion in that subgroup is finite by [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Thus \(e\) lies in the complex group algebra.
The [block criterion of C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) gives \(D_G=R_{\mathbb C}(G)\).
The latter ring is rank closed by the positive rank gap for nonzero differences, giving equality with \(E_{\mathbb C}(G)\).
For a torsion-free group with this finite denominator, the ring is a single matrix ring of size \(d(G)\) over a division ring, since its center has no nontrivial idempotent and the primitive projections have equal trace as in C451.
If also finitely generated, it satisfies complete deletion for arbitrary affiliated inputs by the [kernel projection criterion](Yin_C_A0131_v1.md#which-rationality-is-detected).
This does not require \(d(G)=1\).

In particular, without assuming (8), **any failure of equality \(D_G=R_{\mathbb C}(G)\) at finite \(d(G)\) forces (2) in the same class**.
Indeed some central projection then lies outside \(D_G\) by C412.
Its coefficients cannot all be supported on the finite subgroup above, so one obtains (1).
In the torsion-free class, existence of a pair as in (1) even at infinite denominator also supplies an instance of failure of complete deletion by [C545](Yin_C_A0545_v1.md#statement) and [C541](Yin_C_A0541_v1.md#statement), possibly on a different group.
Neither of the two consequences of a nonzero coefficient asserts that the integral matrix and the deletion obstruction occur on the original group.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-trace-divergence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:00 |
| status | open |
| reason | A finite sequence of projections suffices for the tail estimate without passing the final matrix through a rank limit. The strict comparison of arc lengths, the quantitative transfer to the injective test and the finite-denominator consequences need independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional divergence and its rate on one injective Gram matrix, both choices of group class, the weaker small-spectrum hypothesis and the algebraic consequences. |
| argument | [Argument](#argument) | Nested arcs in the actual rational regular closure, exclusion of the kernel on the first range and the positive small singular values of the product. |
| argument | [Finite comparison](#finite-comparison-when-torsion-is-allowed) | Fixed word matrix and harmonic loss using absolute phases in finite Heisenberg groups. |
| argument | [Consequences](#consequences-for-complete-deletion) | Central projections at finite rank denominator and the distinction between failures of deletion and individual determinant class. |
| dependency | [C546](Yin_C_A0546_v1.md#statement) | From the initial complex rank closure hypothesis to one finite integral system with a central coefficient. |
| dependency | [C545](Yin_C_A0545_v1.md#statement) | Scalar reduction, conditional free meets, translated trace formula and the five universal assertions in the torsion-free class. |
| dependency | [C544](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) | The logarithmically weighted count of zeros and Jensen bound at each irrational rotation. |
| dependency | [C672](Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies) | Small arc truncation and the [finite matrix model](Yin_C_A0672_v1.md#the-kernel-of-the-product). |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational estimate for the positive singular values. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One graph of a rational regular expression with an integral system giving the threshold bound. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Equation (2) there with the supplement for the actual nullity. |
| dependency | [C417](Yin_C_A0417_v1.md#center-valued-comparison) | The final implication from constancy to the nilpotence index and denominator comparison. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Semisimplicity, projection trace group and the rank gap. |
| dependency | [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Central idempotents, finite order elements of finite conjugacy class and equality of the two algebraic closures. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Consequences of the Fourier support condition after replacing the determinant assumptions by (8). |
| dependency | [C131](Yin_C_A0131_v1.md#which-rationality-is-detected) | Complete deletion from regularity on all affiliated inputs. |
| dependency | [C541](Yin_C_A0541_v1.md#statement) | Obstruction to complete deletion on a possibly different finitely generated torsion-free group. |

### Decision reviewed-cyclic-trace-divergence

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:08 |
| status | proved |
| reason | The nonzero Fourier coefficient forces one injective integral Gram matrix with divergent negative logarithm and the stated rate in the selected class. The independent review verifies the finite construction, the exclusion of the kernel and the algebraic consequences. No such nonzero coefficient is exhibited. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Conditional divergence and its rate on one injective Gram matrix, both choices of group class, the weaker small-spectrum hypothesis and the algebraic consequences. |
| argument | [Argument](#argument) | Nested arcs in the actual rational regular closure, exclusion of the kernel on the first range and the positive small singular values of the product. |
| argument | [Finite comparison](#finite-comparison-when-torsion-is-allowed) | Fixed word matrix and harmonic loss using absolute phases in finite Heisenberg groups. |
| argument | [Consequences](#consequences-for-complete-deletion) | Central projections at finite rank denominator and the distinction between failures of deletion and individual determinant class. |
| dependency | [C546](Yin_C_A0546_v1.md#statement) | From the initial complex rank closure hypothesis to one finite integral system with a central coefficient. |
| dependency | [C545](Yin_C_A0545_v1.md#statement) | Scalar reduction, conditional free meets, translated trace formula and the five universal assertions in the torsion-free class. |
| dependency | [C544](Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) | The logarithmically weighted count of zeros and Jensen bound at each irrational rotation. |
| dependency | [C672](Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies) | Small arc truncation and the [finite matrix model](Yin_C_A0672_v1.md#the-kernel-of-the-product). |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational estimate for the positive singular values. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One graph of a rational regular expression with an integral system giving the threshold bound. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Equation (2) there with the supplement for the actual nullity. |
| dependency | [C417](Yin_C_A0417_v1.md#center-valued-comparison) | The final implication from constancy to the nilpotence index and denominator comparison. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Semisimplicity, projection trace group and the rank gap. |
| dependency | [C412](Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Central idempotents, finite order elements of finite conjugacy class and equality of the two algebraic closures. |
| dependency | [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Consequences of the Fourier support condition after replacing the determinant assumptions by (8). |
| dependency | [C131](Yin_C_A0131_v1.md#which-rationality-is-detected) | Complete deletion from regularity on all affiliated inputs. |
| dependency | [C541](Yin_C_A0541_v1.md#statement) | Obstruction to complete deletion on a possibly different finitely generated torsion-free group. |
| support | [R645, sources](../audits/reviews/Yin_R_A0645_v1.md#source-verification) | Normal forms, the free projection input, Heisenberg coordinates, Jensen's formula and the spectral comparison and trace conventions of Lück. |
| review | [R645](../audits/reviews/Yin_R_A0645_v1.md#finding) | The whole argument, quantitative rate, finite comparison, finite denominator and deletion implications, including the scope of the upstream proofs. |
