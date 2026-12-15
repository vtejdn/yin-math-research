---
author: Yin
---

# Algebraic functions on a cyclic subgroup and individual determinant class

On 15 December 2026 UTC the main researcher for Yin suggested using the position on each of several relatively prime cycles to cut a long orbit into intervals.
The delegated researcher developed the interpolation test, the localized polynomial estimates, the specialization of a measurable algebraic branch and the two realizations below for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The [cyclic trace test of C694](Yin_C_A0694_v1.md#statement) rules out characteristic functions other than constants on the cyclic subgroup under the determinant hypothesis.
We show that its rational function field is also relatively algebraically closed in the indicated intersection.
This includes algebraic functions with an arbitrary measurable choice between their branches.
We use many cycles at once, with the [list construction of C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) specifying the selected positions.

## Statement

Let \(\mathcal G\) be one of the following classes.

* All discrete groups.
* All torsion-free discrete groups, under the additional assumption that [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails.

Write \(\mathsf{DC}\) for individual determinant class throughout the selected class in the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract).
Use left convolution, the group trace \(\tau\) summed on matrix diagonals as \(\operatorname{tr}\), and \(\operatorname{rk}\) for the trace of the range projection.
For an affiliated matrix \(T\) write \(b_T(s)=\operatorname{tr}\mathbf1_{(0,s]}(|T|)\) for \(s>0\), and \(L(T)=\int_0^1 b_T(s)\,ds/s\).
Use \(U_G=L^0(\mathcal N(G))\), the actual \(*\)-regular closure \(R_K(G)\) of \(K G\) there and its rank closure \(E_K(G)\) as in [C694](Yin_C_A0694_v1.md#statement).
Put \(k=\overline{\mathbb Q}\subset\mathbb C\).

Assume \(\mathsf{DC}\).
For every \(G\in\mathcal G\) and every \(h\in G\) of infinite order, identify \(U_{\langle h\rangle}\) with measurable functions of the Haar coordinate \(h\) on the unit circle, finite almost everywhere and identified up to null sets.

1. If \(f(h)\in E_{\mathbb C}(G)\cap U_{\langle h\rangle}\) satisfies a nonzero polynomial relation over \(\mathbb C(h)\), then \(f(h)\in\mathbb C(h)\).
2. If \(f(h)\in E_k(G)\cap U_{\langle h\rangle}\) agrees on a set of positive Haar measure with a function holomorphic in a neighborhood of that set, then \(f(h)\in\mathbb C(h)\).
   In the unrestricted class a smooth function of the angle on a neighborhood suffices in place of the holomorphic function.
   More generally agreement satisfying [(4)](#small-singular-values-on-many-directions) suffices in the respective class.

In particular any failure of the indicated conclusion, retaining the additional assumption in the torsion-free case, gives an injective positive integral Gram matrix of determinant zero over a finitely generated group in the same class by [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero).
We do not deduce that the whole field \(E_{\mathbb C}(G)\cap U_{\langle h\rangle}\) equals \(\mathbb C(h)\).
The proof uses the half projection in the torsion-free case for the construction of the cycles, and also uses its consequences for integral circuits and complex coefficients.

## Argument

### What is needed on a finite orbit

Let \(q\ge2\).
Use the cyclic shift \(S\) of \(q\) positions, with a Haar parameter \(\lambda\) multiplying the wrap from the last position to the first.
Index positions by \(0,\ldots,q-1\).
This is multiplication by \(X\) modulo \(X^q-\lambda\), in the coefficient basis.
The unitary change to the spectral model evaluates a polynomial at the \(q\) roots of \(\lambda\), using the uniform probability on those roots for the squared norm.
In this model \(f(S)\) multiplies the values by \(f(\xi)\) at the respective roots \(\xi\).
We use the ordinary matrix trace divided by \(q\) and integrate in \(\lambda\).
Measurable functions are evaluated on a common full-measure set of fibers.

Take a set of positions \(I\) which is a union of disjoint consecutive intervals of a common length \(l\) without wrapping.
Let \(Q\) be the coordinate projection to \(I\).
We will use
\[
                        (1-Q) f(S) Q .                               \tag{1}
\]
For a sequence \(q\rightarrow\infty\), we require the following two properties with some fixed \(\beta>0\).
\[
 \begin{split}
          l&\ge\sqrt q/4,\qquad |I|\ge\beta q,\\
          \ker ((1-Q)f(S)Q)\cap\operatorname{ran}Q
                          &=\{0\}\quad\text{for almost every }\lambda .
 \end{split}                                                         \tag{2}
\]
We give two ways to obtain the injectivity.

#### A measurable algebraic function

Suppose \(P(X,Y)=\sum_{j=0}^r p_j(X)Y^j\in\mathbb C[X,Y]\), \(r\ge2\), has no root in \(\mathbb C(X)\) and \(P(X,f(X))=0\) almost everywhere.
Take one initial interval of length \(l=\lfloor q/(r+1)\rfloor\), so \(\beta=1/(2(r+1))\) works for large \(q\).
If polynomials \(A,B\) of degrees less than \(l\) satisfy \(A(\xi)=f(\xi) B(\xi)\) at all roots \(\xi\) of \(\lambda\), then
\[
                        \sum_{j=0}^r p_j(X)A(X)^j B(X)^{r-j}
\]
vanishes at all those roots, even at any zeros of \(B\).
Its degree is at most \(\max_j\deg p_j+r(l-1)<q\) for large \(q\), so it vanishes identically.
A nonzero \(B\) would give a rational root.
This proves (2) for every sufficiently large period.

#### A function in the cyclic intersection

For the second method let \(f(h)\in E_{\mathbb C}(G)\cap U_{\langle h\rangle}\) be nonrational.
Under \(\mathsf{DC}\) every cyclic intersection for the class is a field.
Indeed a projection in it commutes with the generator, so by [C694](Yin_C_A0694_v1.md#statement) all its nonconstant Fourier coefficients vanish.
Thus it is constant, and a nonzero member of the intersection has full support and its relative inverse there.
The argument applies also to the amalgam of countably many copies of \(G\) over \(\langle h^q\rangle\), which belongs to the class by the amalgam normal form used in [C545](Yin_C_A0545_v1.md#conditional-trace-of-the-meet).

These are precisely the field hypotheses used in [C548, (11)](Yin_C_A0548_v1.md#a-rational-equation-at-every-period).
The argument there expresses \(f\) as a quotient \(A_q(h)/B_q(h)\) of degree \(d_q\le\lfloor q/2\rfloor\) over functions of \(h^q\), with reduced monic denominator.
The larger of the two polynomial degrees equals \(d_q\) and coprimality holds on almost every fiber \(h^q=\lambda\).
The denominator does not vanish at any of the \(q\) roots for almost every \(\lambda\).
For this use of C548 the coefficients are obtained by taking the support of the expectation of the right support of \((1,h,\ldots,h^{q-1},f)\) onto \(\langle h^q\rangle\).
The [join of the copies of a projection](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) puts that support in the complex rank closure of the amalgam.
The field property in the amalgam supplies the almost everywhere assertions.
No almost invariant unit vectors are assumed here.

For any strictly increasing unbounded sequence of periods with \(q_i\mid q_{i+1}\) there are infinitely many \(i\) with
\[
                              d_{q_i}+d_{q_{i+1}}\ge q_i .           \tag{3}
\]
Otherwise [C548, passing between periods](Yin_C_A0548_v1.md#passing-between-periods) gives the same reduced rational function for every sufficiently late period, by cross multiplication and independence of the first \(q_i\) powers over functions of \(h^{q_i}\).
The common coefficients are constant since their bounded injective transforms have Fourier support in \(\bigcap_{i\ge i_0}q_i\mathbb Z=\{0\}\).
That would make \(f\) rational.

Both sequences used below have \(q_{i+1}\le 4q_i^2\) eventually.
By (3) there are arbitrarily large periods \(q\) in the sequence with \(l=d_q\ge\sqrt q/4\).
Otherwise eventually \(d_{q_i}+d_{q_{i+1}}<\sqrt{q_i}/4+q_i/2<q_i\).
Take the first \(l\) positions of each of the first \(\lfloor q/(2l)\rfloor\) successive blocks of length \(2l\).
This gives \(\beta=1/4\).
As in [C548, (12)](Yin_C_A0548_v1.md#the-loss-of-dimension-on-each-interval), the relation \(A_q v=B_q w\bmod (X^q-\lambda)\) for two vectors supported on \(I\) separates into ordinary polynomial identities on these blocks.
Each product extends its interval at most \(l\) places to the right, with no wrap and no overlap.
After removing the common initial powers of \(X\), the two input polynomials on each block have degrees below \(l\).
Coprimality forces them to be multiples of \(B_q,A_q\) by the same polynomial.
Since one of \(A_q,B_q\) has degree \(l\), both inputs vanish.
This proves (2) along the selected subsequence.

### Small singular values on many directions

We give a quantitative statement for (1) with (2).
Define a growth scale \(H(m)\) for \(m\ge2\).
In the unrestricted case take \(H(m)=\log m\).
In the torsion-free case take \(H(m)=(\log m)^{2+\varepsilon}\) for any fixed \(\varepsilon>0\).

Suppose that \(f\) has finitely many disjoint compact sets \(K_i\) on the circle, of measures \(b_i>0\) with \(\sum_i b_i=b>0\).
Suppose there are Laurent polynomials \(p_{i,m}\) with exponents between \(-m\) and \(m\), with
\[
      \sup_{\mathbb T}|p_{i,m}|\le e^{C m},\qquad
      \sup_{K_i}|f-p_{i,m}|\le e^{-s(m)},\qquad
                                s(m)/H(m)\rightarrow\infty .         \tag{4}
\]
Null subsets can be omitted from these estimates.
The constants and rates may depend on the whole finite family.
Under (2) and (4), there exist numbers \(s_q'\) with \(s_q'/H(q)\rightarrow\infty\) such that at least \(b\beta/40\) of the integrated normalized singular measure of (1) lies in
\[
                             (0,\exp(-s_q')] .                       \tag{5}
\]
The lower mass bound depends only on \(b,\beta\).
The rate can depend on all preceding data.

Take disjoint open neighborhoods \(O_i\supset K_i\) such that the sum of the measures of \(O_i\setminus K_i\) is less than \(b\beta/2000\).
Choose \(M\) so large that the measure of \(\{|f|>M\}\) is also less than \(b\beta/2000\).
Let \(D_0\) be the union of these exceptional sets.
For uniform \(\lambda\), the expected fraction of \(q\)-th roots lying in \(D_0\) is \(|D_0|\) by Haar measure.
Thus on a set of \(\lambda\) of measure at least \(1/2\) the number of such roots is at most \(b\beta q/100\).

Choose trigonometric polynomials \(P_i\) with
\[
                |P_i|\le1,\qquad
                |P_i|\ge3/4\text{ on }K_i,\qquad
                |P_i|\le1/4\text{ off }O_i .
\]
For example, convolve the indicator of an intermediate neighborhood whose closure lies inside \(O_i\) with \(N^{-1}|1+z+\cdots+z^{N-1}|^2\), using normalized Haar measure.
This nonnegative kernel has integral one and tends uniformly to zero away from each neighborhood of one by the geometric sum.
The positive distances of the compact sets from the respective boundaries give the inequalities for large \(N\).
Let \(D\ge1\) bound the absolute exponents in all the \(P_i\).
Put
\[
        L=\lfloor l/4\rfloor,\quad a=\lfloor l/(32D)\rfloor,\quad
                       m=\lfloor\kappa l\rfloor ,
\]
where \(0<\kappa<1/32\) is fixed sufficiently small that \(C m\le a\log(3)/2\) for large \(l\).

For each \(i\) there is a subspace of the polynomials of degree below \(L\) of dimension at least \(b_i L/2\) on which
\[
                         \int_{K_i}|v|^2\ge (b_i/2)\|v\|_2^2 .
\]
Indeed the form on the left is a positive contraction of trace \(b_i L\) in the coefficient basis, so its spectral space at and above \(b_i/2\) has at least that dimension.
Here the norm is the Haar probability norm, equal to the Euclidean coefficient norm.

In each selected interval starting at position \(t\), and for each \(i\), choose \(v_{t,i}\) independently as a vector in its indicated subspace.
Set
\[
      u_{t,i}=X^{t+L}P_i^a v_{t,i},\qquad
      u_i=\sum_t u_{t,i},\qquad u=\sum_i u_i,\qquad
      w=\sum_i p_{i,m}u_i .
\]
Both \(u_{t,i}\) and \(p_{i,m}u_{t,i}\) have exponents confined to that interval, since \(aD+m\le l/16\) and the original exponents before multiplication range from \(t+L\) to \(t+2L-1\).
For each \(i\), disjoint coefficient intervals give \(\|u_i\|_2^2=\sum_t\|u_{t,i}\|_2^2\).
On \(K_i\) the lower bound above gives
\[
           \|u_{t,i}\|_2\ge(3/4)^a\sqrt{b_i/2}\,\|v_{t,i}\|_2 .
\]
Consequently off \(O_i\) the norm estimate on each polynomial by \(\sqrt L\) times its coefficient norm and Cauchy–Schwarz over the intervals yield
\[
              |u_i|\le \sqrt{2q/b_i}\,3^{-a}\|u_i\|_2.              \tag{6}
\]
Because the \(O_i\) are disjoint, restricting \(u_i\) to \(O_i\) gives mutually orthogonal functions with a total norm error \(o(1)(\sum_i\|u_i\|_2^2)^{1/2}\), by (6) and \(l\ge\sqrt q/4\).
In particular \(\|u\|_2\ge\frac12(\sum_i\|u_i\|_2^2)^{1/2}\) eventually.
The map to \(u\) is injective and its image has dimension at least \(b|I|/10\), since \(L\ge l/5\) for large \(l\).

At each good \(\lambda\), impose the additional linear conditions \(f(\xi)u(\xi)-w(\xi)=0\) at the roots in \(D_0\).
At least \(b\beta q/20\) dimensions remain.
On the other roots, for each \(i\) use (4) on \(K_i\) and (6) off \(O_i\).
In the uniform probability norm on the roots, the resulting error is at most
\[
          C'\big(e^{-s(m)}+\sqrt q\,3^{-a}(M+e^{Cm})\big)\|u\|_2 .   \tag{7}
\]
Indeed before restriction to the roots of \(K_i\) the norm of \(u_i\) on the full grid is exactly its coefficient norm.
The constant \(C'\) is fixed for the chosen compacts.
The factor multiplying \(\|u\|_2\) is at most \(\exp(-s_q')\) with the claimed growth, since \(m\) is comparable to \(l\), \(\log l\) is comparable to \(\log q\) and \(a\) is at least a constant times \(\sqrt q\).
The output \(w\) is supported on \(I\), so (7) bounds (1) on the subspace just constructed.
By (2) it is orthogonal to the kernel of (1).
The ordinary singular value comparison at each good \(\lambda\), then integration, gives (5).
Only the counts of singular values need to be integrated, since the finite matrices are measurable in \(\lambda\).

#### Functions permitting the approximation

A holomorphic agreement on a set of positive measure gives (4) with some \(b>0\).
Take a compact subset of positive measure inside a disk strictly smaller than a disk of convergence of one Taylor expansion.
Its degree \(m\) Taylor polynomials give a geometric error bound there and a global bound \(e^{Cm}\) on the circle, by bounding their coefficients at an intermediate radius.
For smooth agreement in the unrestricted case, take a compact subset of positive measure in one small arc and multiply the smooth function by a smooth cutoff in that arc equal to one on the compact.
Fourier truncations to \([-m,m]\) have uniform error \(O_N(m^{-N})\) for each \(N\) by repeated integration by parts.
The Fourier series represents the function since it converges absolutely and the convolutions by the preceding kernels converge uniformly to the function.
This gives (4) with \(H(m)=\log m\).

If \(P\) in the first method of proving (2) also has nonzero discriminant in \(Y\), any measurable selection of its roots has (4) with \(b\ge1/2\) in either class.
Outside the finitely many zeros of the leading coefficient and discriminant on the circle, all roots are locally given by holomorphic functions.
For instance isolate them by disjoint small circles in the \(Y\)-plane with no boundary zeros for nearby \(X\).
The integral of \(P_Y/P\) on each circle divided by \(2\pi i\) counts roots with multiplicity by factoring the polynomial and integrating the simple fractions.
It is continuous in \(X\) and thus stays equal to one.
The same integral with an extra factor \(Y\) gives the root and is holomorphic by the uniformly convergent local power series of the integrand.
Use countably many smaller disks in the \(X\)-plane as in the Taylor approximation above, assigning each point measurably to its first matching branch on this cover.
Finite truncation of the partition and inner regularity give finitely many disjoint compacts as required.
This also gives a measurable choice of roots whenever one is needed.
In this argument the lower bound on \(b\) is independent of the number and shapes of the sets and of the choice of branch.

### Intervals in group extensions

Set \(H=\langle h\rangle\).
First choose a group \(K\) and an action of \(H\) on \(K\), with a partition in \(\mathcal N(K)\) into \(2^m\) equal trace projections \(e_y\) indexed by \(m\)-bit strings.
The partition comes from \(m\) independent commuting half projections \(p_j\), with \(e_y\) the product of \(p_j\) for \(y_j=1\) and \(1-p_j\) for \(y_j=0\).
Conjugation by \(h\) permutes this partition.
For each successive period \(q\) below, a fraction at least \(c_0>0\) of the strings lie in orbits of length \(q\), where \(c_0\) is independent of \(q\).

* In the torsion-free case take the distinct terms of \(q=\operatorname{lcm}(1,\ldots,n)\) in increasing order.
  Every binomial coefficient of order \(n\) divides \(q\), since for each prime the contribution to its valuation from each prime power up to \(n\) is at most one by the factorial formula.
  Thus \(q\ge2^n/(n+1)\), and a change of period at \(n+1\) increases it by a factor at most \(n+1\).
  Use the maximal powers of each prime up to \(n\) as disjoint cycle lengths of a permutation of \(m\le n^2=O((\log q)^2)\) sites.
  By [C491](Yin_C_A0491_v1.md#argument) there is a fixed torsion-free group \(P\) carrying a half projection given by a rational expression over \(\mathbb QP\) with actual inverses.
  Use \(K=P^m\), with \(h\) permuting these factors according to the given permutation and \(p_j\) the copies of that projection.
  On a cycle of length \(a\) a power of a prime \(p\), lack of full period requires invariance under the shift by \(a/p\), of probability \(2^{-a+a/p}\le2^{-a/2}\).
  Independence across the distinct lengths gives the [bound from C491](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) by the positive product \(\prod_{a\ge2}(1-2^{-a/2})\).
* In the unrestricted case take \(m=2^i\), \(i\ge1\), and \(q=2^m-1\).
  The next period is \(q(q+2)\).
  Take \(K=(\mathbb Z/2\mathbb Z)^m\), with coordinate generators \(\eta_j\) giving \(p_j=(1-\eta_j)/2\).
  As in [C482](Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit), on the dual group identified with the additive group of the field of order \(2^m\) let conjugation act by multiplication by a generator of its multiplicative group.
  The corresponding automorphism of \(K\) is obtained by inverse transpose.
  All nonzero strings form one orbit, giving a proportion at least \(1/2\).

Take the smaller of the two lower bounds for \(c_0\).
Both sequences satisfy the divisibility and growth requirements used after (3).
For the first one use the last \(n\) giving the current period \(q\), so that the next term is at most \((n+1)q\) and \(n=O(\log q)\).
Form
\[
                        W=G*_{H}(K\rtimes H).
\]
The two groups embed, and this remains torsion-free in the second class by the amalgam normal form.
In all subsequent extensions we also preserve torsion-freeness in that class by the [HNN normal form and the elementary closure properties in C491](Yin_C_A0491_v1.md#argument).
Subgroup inclusions preserve spectral measures by right coset decomposition.

For each orbit of length \(q\) choose a starting string and order the orbit by successive conjugations by \(h\).
Let \(Q\) now denote the sum of the \(e_y\) at positions in \(I\) over all these orbits, with no contribution from shorter orbits.
Inside the algebra generated by the \(e_y\) and \(h\), the sum on a single orbit of length \(q\) is central.
With normalized trace on that orbit the model is exactly the cyclic shift above with its diagonal coordinate projections.
Indeed products reduce to sums of \(e_y h^j\).
Their traces vanish for \(j\ne0\) by the quotient \(K\rtimes H\to H\), while for \(j=0\) a single atom on the orbit has conditional trace \(1/q\).
The same traces hold for the matrices, by the zero diagonal of a shift not divisible by \(q\) and Haar integration of the nonconstant powers of \(\lambda\).
The trace identities identify the two trace Hilbert spaces of the generated algebras and intertwine left multiplication, hence identify their von Neumann closures.
Measurable functional calculus follows by spectral truncation.
Consequently (5) gives
\[
                     b_{(1-Q) f(h) Q}(\exp(-s_q'))
                               \ \ge\ c_0 b\beta/40 .                 \tag{8}
\]

#### Selecting the positions

We now account for the full cost of \(Q\) as a regular expression.
Enlarge \(W\) by a direct product with an infinite cyclic group generated by \(c\) and a free group on \(a_0,a_1,x\).
For \(y=(y_1,\ldots,y_m)\) put
\[
        w_y=a_{y_1}\cdots a_{y_m},\qquad d_y=w_y x w_y^{-1}.
\]
Let \(\chi_y\) be the indicator that \(e_y\) occurs in \(Q\).
As in [C482, (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses), adjoin a stable letter \(r\) fixing \(K\) by conjugation and satisfying \(r d_y r^{-1}=c^{\chi_y}d_y\).
The \(d_y\) freely generate by the reduced words between successive powers of \(x\).
Projection onto the free factor proves the same for the second family and proves trivial intersection of each subgroup with \(K\).
Both commute with \(K\), so the prescriptions give an isomorphism of their direct products with \(K\).
Put
\[
 \begin{split}
   U&=\prod_{j=1}^m\big(a_0(1-p_j)+a_1p_j\big)
                          =\sum_y e_y w_y,\\
   D&=U x U^*=\sum_y e_y d_y,\qquad
   Q=(r D r^{-1} D^*-1)(c-1)^{-1}.                                  \tag{9}
 \end{split}
\]
Indeed \(r D r^{-1}D^*=\sum_y e_y c^{\chi_y}\) and \(c-1\) has an actual affiliated inverse since \(c\) is Haar.
Each occurrence of \(Q\) in (9) costs \(O(m)\) occurrences of fixed expressions connected by sums and products, including all repetitions in adjoints.
This suffices in the torsion-free case.

In the unrestricted case adjoin a further stable letter \(\sigma\) rotating the \(m\) coordinate generators in order and fixing \(a_0,a_1,x\).
This acts on the indicated direct product of subgroups, so no relation with \(h\) is required.
For \(V=(a_0(1-p_1)+a_1p_1)\sigma\) we have \(U=V^m\sigma^{-m}\).
Use as a separate direct factor the first cyclic coordinate of [C599, (5)](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula).
Here \(m\) is already a power of two.
Take the direct product of cyclic groups generated by \(\zeta,Z\), each of order \(m\), extended by a cyclic shift \(S_0\) of order \(m\) with \(S_0^{-1} Z S_0=\zeta Z\) and fixing \(\zeta\).
Put
\[
               e=(1-\zeta^{m/2})/2,\qquad E=e\,\pi_{\ker(Z-1)} .
\]
On \(e\) the eigenvalues of \(\zeta\) are primitive \(m\)-th roots.
Thus the shifts \(S_0^j E S_0^{-j}\) for \(0\le j<m\) partition \(e\) and \(\tau(E)=1/(2m)\).
Write \({}^\dagger\) for the affiliated relative inverse.
Then
\[
              E U=E S_0^{-(m-1)} V
                         (e-(e-E) S_0 V)^\dagger E\,\sigma^{-m}.       \tag{10}
\]
The operator \((e-E)S_0 V\) dies on reaching the first position, so is nilpotent of order at most \(m\) on \(e\).
The inverse there is a finite geometric sum and only the power \(m-1\) survives the final selection.
Formula (10) has fixed size since each power of a group element counts as one group label.
The same fixed size bound holds for \(E\), using \(\pi_{\ker(Z-1)}=1-(Z-1)^\dagger(Z-1)\), and \(E Q\) by (9) with every operation restricted to \(E\).
In the torsion-free case use \(E=1\).

### Cost of a single approximation in rank

We claim that (2) along the specified periods and (4) exclude even one \(g\in R_k(G)\) with
\[
                        \operatorname{rk}(g-f(h))\le c_0 b\beta/1000 . \tag{11}
\]
In this assertion \(f(h)\) may be any element of \(U_H\).
We need no prior membership of \(f(h)\) in a rank closure.

For affiliated operators \(T,T'\) of the same size, if \(\operatorname{rk}(T-T')\le\delta\), then
\[
                           b_{T'}(u)\ge b_T(u)-2\delta.
\]
Indeed the singular subspace of \(T\) in \([0,u]\) meets \(\ker(T'-T)\) in codimension at most \(\delta\) within that subspace.
On the intersection \(T'\) agrees with \(T\), since the affiliated sum \(T+(T'-T)\) extends the sum on the common domain.
This intersection cannot meet the singular subspace of \(T'\) in \((u,\infty)\) nontrivially by the norm comparison.
Subtract the kernel dimensions, which differ by at most \(\delta\) by the rank inequality.
Apply this to (8), using the fact that multiplying the difference by projections on both sides does not increase its rank.
Then take the direct factor with \(E\), multiplying the positive spectral counts by exactly \(\tau(E)\).
Thus the single operator
\[
                       T_q=E(1-Q)g Q
\]
satisfies
\[
                       b_{T_q}(\exp(-s'_q))
                                 \ge (c_0 b\beta/50)\tau(E).         \tag{12}
\]
In particular the error in replacing \(f(h)\) is paid once, before the trace reduction.

Let \(N=1\) in the unrestricted case and \(N=m\) in the torsion-free case.
There is an integral square group-ring matrix \(B_q\) of size \(O(N)\) and total sum of absolute coefficients \(O(N)\), and a constant \(C_1\ge1\) independent of \(q\), such that
\[
                         b_{B_q}(C_1 u)\ge b_{T_q}(u)
                                  \qquad(u>0).                       \tag{13}
\]
Here the constants may depend on the fixed expression for \(g\).
To see this, write \(T_q=(E-E Q)g(E Q)\).
In (9) and (10), and in the fixed expressions for the bits and \(g\), use the [graph equations of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
There are fixed systems for the individual formulas, including the relative inverses in (10), with coefficients in a fixed number field closed under conjugation.
Connecting two systems by a sum or product takes a bounded number of extra equations with coefficients \(0,\pm1\), adding outputs or identifying an output with the next input.
The only product with a growing number of factors in the torsion-free case is \(U\) or its adjoint in (9), with a bounded number of occurrences.
In particular no relative inverse of a growing formula is required.
The whole graph therefore has \(O(N)\) variables, equations and individual terms, with scalar coefficients from a fixed finite set.
Adjoining the output selection row and padding with zeros gives a square matrix \(B_y\) over that number field with \(b_{B_y}(u)\ge b_{T_q}(u)\) by [C516, (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension).

Replace each coefficient by its matrix of multiplication in a fixed rational basis, then clear the common denominator for the finite set of such matrices.
This gives the integral matrix \(B_q\) with the asserted size and coefficient sum.
As in [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal), the matrix of all embeddings on the chosen basis is invertible by the Vandermonde determinant on a primitive element basis.
Hence before clearing denominators the enlarged matrix is similar to the direct sum of all the conjugates of \(B_y\), with similarity and inverse norms independent of \(q\).
For \(A'=L A R\) with invertible bounded \(L,R\), the inverse image under \(R\) of the singular subspace of \(A\) in \([0,u]\) has the same dimension and gives the norm bound \(\|L\|\|R\|u\) on \(A'\).
Comparison of dimensions and subtraction of the equal kernel dimensions prove the corresponding lower bound for positive counts.
The identity embedding alone now gives (13), including the fixed scalar clearing denominators.

Each row of \(B_q\) can be computed by adding the signed group translates term by term, with repetition for the integer coefficients and a zero gate if necessary.
This uses \(O(N)\) gates in total.
By [C482, (3)](Yin_C_A0482_v1.md#statement) in the unrestricted case and [C491, part 2](Yin_C_A0491_v1.md#statement) in the torsion-free case, \(\mathsf{DC}\) implies
\[
                  L(B_q)\le C_2 N\log^2(2+N)(1+\log\log(4+N))^4 .
\]
On the other hand (12) and (13) give
\[
                  L(B_q)\ge (s_q'-\log C_1)(c_0 b\beta/50)\tau(E).
\]
In the unrestricted case \(N=1\) and \(\tau(E)=1/(2m)\) with \(m=O(\log q)\).
In the torsion-free case \(\tau(E)=1\) and \(N=O((\log q)^2)\).
Both inequalities contradict \(s'_q/H(q)\to\infty\), proving the claim about (11).
If \(f(h)\in E_k(G)\cap U_H\) is nonrational, we have (2) by (3) and can choose a single \(g\) satisfying (11).
Thus (4) is impossible for this \(f\), proving part 2 of the statement.

### Specializing the complex coefficients

Suppose now that \(f(h)\) in part 1 is nonrational.
Since \(E_{\mathbb C}(G)\cap U_H\) is a field, take its minimal polynomial over \(\mathbb C(h)\) and clear denominators.
Write the result as \(P(X,Y)=\sum_{j=0}^r p_j(X)Y^j\) as above, with \(r\ge2\).
It has nonzero constant and leading coefficients in \(Y\), nonzero discriminant and no root in \(\mathbb C(X)\).
Fix \(\delta>0\) sufficiently small that
\[
                  (4r+4)\delta\le\frac{c_0}{4000(r+1)} .              \tag{14}
\]
Choose \(a\in R_{\mathbb C}(G)\) with \(\operatorname{rk}(a-f(h))\le\delta\).
In \(\Omega=G*_{H}G\), write \(a_i\) for the two copies.
The element \(f(h)\) is common to the copies, so
\[
            \operatorname{rk}(a_1-a_2)\le2\delta,\qquad
            \operatorname{rk}(P(h,a))\le r\delta .                   \tag{15}
\]
Here \(P(h,a)=\sum_j p_j(h)a^j\) with coefficients on the left, also when the arguments do not commute.
For the second bound evaluate by Horner's rule, multiplying on the right by \(a\).
Changing the multiplier from \(f(h)\) at each step costs at most \(\delta\) in rank and multiplying any previous difference does not increase its rank.

#### Real parameters and specialization

Use one real tuple \(z\) of the real and imaginary parts of the complex coefficients in \(a\) and in \(P\).
We show that there are nearby algebraic choices \(a'\in R_k(G)\) and \(P'\in k[X,Y]\) with the same degree in \(Y\), nonzero constant and leading coefficients, nonzero discriminant and no root in \(\mathbb C(X)\), such that
\[
          \operatorname{rk}(a'_1-a'_2)\le3\delta,\qquad
          \operatorname{rk}(P'(h,a'))\le(r+1)\delta .                \tag{16}
\]
For each expression in (15) the graph construction of C516 works at every real tuple, using polynomial matrices over \(k\) and the given group.
Adjoints just conjugate scalar coefficients and invert group elements in those matrices, since all parameters are real.
The kernel dimension of the output operator is the nullity of the graph equations with output zero, minus their nullity with both input and output zero.
Indeed the first module projects onto the kernel on the input coordinate, with the second module as its kernel.
Thus the two ranks in (15) are constant terms plus differences of ranks of polynomial matrices.

By [C489, (1) and part 3](Yin_C_A0489_v1.md#statement) or [C491, part 3](Yin_C_A0491_v1.md#statement), applied to \(G\) and \(\Omega\), all these polynomial matrix ranks attain their maxima at \(z\) on the common zero set \(V_z\) of all relations of \(z\) over \(k\).
They are lower semicontinuous in the usual topology, for instance by restricting to singular subspaces bounded away from zero and using norm continuity of the matrices.
Consequently every one converges to its original value for tuples tending to \(z\) inside \(V_z\).

There are real algebraic tuples of this kind.
For detail, choose a transcendence basis \(x\) among the entries of \(z\) over the real algebraic numbers \(k_0=k\cap\mathbb R\).
As in [the primitive element argument of C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field), write the finite separable extension \(k_0(z)/k_0(x)\) using a real primitive element \(y\).
Take its monic irreducible equation in \(Y\) over \(k_0(x)\), and express the entries of \(z\) by polynomials in \(y\) with coefficients in \(k_0(x)\).
Approximate \(x\) by real algebraic tuples avoiding the finitely many denominators in these expressions and the equation.
The simple real root \(y\) can be approached by real roots of the specialized equations by the sign change on arbitrarily small intervals about \(y\).
These roots and the specialized entries are algebraic.
Every relation over \(k_0\) of \(z\) holds throughout this specialization, since substitution followed by division by the monic equation has zero remainder and introduces no new denominator zeros.
Taking real and imaginary parts gives the same assertion for every relation over \(k\).
When \(z\) is algebraic we may simply leave it unchanged.

Finally the absence of a rational root persists in a neighborhood for these fixed degree bounds.
Otherwise take a sequence of reduced roots \(A/B\) for polynomials tending to \(P\).
Their constant and leading coefficients in \(Y\) stay nonzero, and the respective divisibilities of those coefficients by \(A,B\) bound the degrees of both polynomials uniformly.
Normalize the joint coefficient vector to length one and take a convergent subsequence.
The homogenized equation \(\sum_j p_j A^j B^{r-j}=0\) holds at the limit.
Neither limit polynomial can vanish identically, since the nonzero outer coefficients would force the other to vanish too.
This gives a rational root of \(P\), a contradiction.
Nonvanishing of the outer coefficients and discriminant is open as well.
These facts and the simultaneous convergence of the ranks give (16).

#### Recovering a measurable algebraic function after specialization

Let \(D\) be the graph projection of \(a'\), of trace one, and \(D_i\) its two copies.
Write
\[
                        d=\operatorname{rk}(a'_1-a'_2)\le3\delta .
\]
On affiliated columns the graph intersection projects injectively onto the kernel of \(a'_1-a'_2\), with full image there, so \(\operatorname{tr}(D_1\wedge D_2)=1-d\).
Set \(V=s(\mathbb E_H(D_1\wedge D_2))\), where \(s\) denotes support and \(\mathbb E_H\) the entrywise trace-preserving expectation.
By the [two-copy identity of C417, (13)](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) applied to \(1-D_i\),
\[
                2\operatorname{tr}(D\wedge V)-\operatorname{tr}V=1-d,
                \qquad\operatorname{rk}(D-V)=d .                    \tag{17}
\]
This numerical identity uses just the two factors free over \(H\).
We need no descent statement about the coefficients of \(V\).

There is \(v\in U_H\) with \(\operatorname{rk}(a'-v)\le d\).
Indeed the image of \(V\) on the first coordinate has dimension \(s_0\ge\operatorname{tr}(D\wedge V)\) since that coordinate is injective on the graph.
Remove from \(V\) its vertical part, of dimension \(\operatorname{tr}V-s_0\), by orthogonal difference.
Then add the horizontal subspace over the complement of the first-coordinate image, of dimension \(1-s_0\).
These are measurable fiber operations in two dimensions over \(H\).
The resulting projection \(D_v\) is a graph, since the first coordinate is now fiberwise bijective.
Its rank distance to \(V\) is at most
\[
                 \operatorname{tr}V+1-2s_0
                          \le\operatorname{tr}V+1-2\operatorname{tr}(D\wedge V)=d .
\]
Hence \(\operatorname{rk}(D-D_v)\le2d\).
For two graphs this distance is twice the rank of the difference of the operators by the intersection formula above and the projection distance formula used in (17).
This proves the assertion about \(v\).

Applying Horner's rule again gives
\[
                    \operatorname{rk}(P'(h,v))
                                  \le(r+1)\delta+rd\le(4r+1)\delta .
\]
The left side is the measure where the algebraic equation fails.
Change \(v\) on that set to a measurable choice of roots of \(P'\), disregarding its finitely many exceptional base points.
This gives \(\widetilde f(h)\in U_H\) with
\[
          P'(h,\widetilde f(h))=0,\qquad
                   \operatorname{rk}(a'-\widetilde f(h))\le(4r+4)\delta .
\]
The measurable algebraic function test gives (2) for \(\widetilde f\) with \(\beta=1/(2(r+1))\).
The holomorphic branches give (4) with \(b\ge1/2\).
By (14), \(g=a'\) satisfies (11) for this function, contradicting the single approximation exclusion.
This proves part 1.
The argument specializes only a finite expression and two rank bounds.
It makes no assertion that a whole sequence converging in rank can be specialized with a common error estimate.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-algebraic-functions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:27 |
| status | open |
| reason | The singular counts use the same fixed rank approximation throughout the sequence. The cost of the selecting projection and the simultaneous specialization require review in both classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, relative algebraic closure, local agreement for the rank closure over the algebraic numbers and the precise role of the half projection. |
| argument | [Argument](#argument) | Interpolation on the orbit, singular estimates, group models and both implications. |
| argument | [Cost](#cost-of-a-single-approximation-in-rank) | Transfer of positive counts for one fixed approximation and bounds on the integral systems. |
| argument | [Specialization](#specializing-the-complex-coefficients) | Two rank conditions, preservation of the algebraic test, a graph over the subgroup and a measurable choice of roots. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Cyclic traces of commuting projections under individual determinant class. |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Support of a conditional expectation from a countable amalgam. |
| dependency | [C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Equations (11) and (12) and passage between periods using only the field inputs identified here. |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | Half projection, independent binary coordinates, preservation of torsion-freeness, circuit bound and maximal ranks for complex coefficients. |
| dependency | [C482](Yin_C_A0482_v1.md#statement) | Bound (3), finite field orbit and [reading a list](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses). |
| dependency | [C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | Single cyclic coordinate from (5) for the shortened expression. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph of an affiliated expression and comparison (1) with the output constrained to zero. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Multiplication representation of a fixed number field. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Rank maximality for polynomial matrices on the algebraic locus of the coefficient tuple. |
| dependency | [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element argument for specialization. |
| dependency | [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Two-copy numerical identity (13) and rank distance for projections, without the descent assumption there. |
| dependency | [C461](Yin_C_A0461_v1.md#statement) | Reduction to injective integral Gram matrices. |

### Decision reviewed-cyclic-algebraic-functions

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:46 |
| status | proved |
| reason | The orbit comparison leaves a positive fraction of small nonzero singular values after a single fixed approximation in rank. Specializing the two rank tests preserves the degree obstruction, with a bound independent of the choices of branches. I accept both conclusions with the extra torsion-free hypothesis as stated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes, relative algebraic closure, local agreement for the rank closure over the algebraic numbers and the precise role of the half projection. |
| argument | [Argument](#argument) | Interpolation on the orbit, singular estimates, group models and both implications. |
| argument | [Cost](#cost-of-a-single-approximation-in-rank) | Transfer of positive counts for one fixed approximation and bounds on the integral systems. |
| argument | [Specialization](#specializing-the-complex-coefficients) | Two rank conditions, preservation of the algebraic test, a graph over the subgroup and a measurable choice of roots. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Cyclic traces of commuting projections under individual determinant class. |
| dependency | [C545](Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Support of a conditional expectation from a countable amalgam. |
| dependency | [C548](Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Equations (11) and (12) and passage between periods using only the field inputs identified here. |
| dependency | [C491](Yin_C_A0491_v1.md#statement) | Half projection, independent binary coordinates, preservation of torsion-freeness, circuit bound and maximal ranks for complex coefficients. |
| dependency | [C482](Yin_C_A0482_v1.md#statement) | Bound (3), finite field orbit and [reading a list](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses). |
| dependency | [C599](Yin_C_A0599_v1.md#two-cyclic-coordinates-and-the-product-formula) | Single cyclic coordinate from (5) for the shortened expression. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph of an affiliated expression and comparison (1) with the output constrained to zero. |
| dependency | [C471](Yin_C_A0471_v1.md#paying-only-for-the-denominator-ideal) | Multiplication representation of a fixed number field. |
| dependency | [C489](Yin_C_A0489_v1.md#statement) | Rank maximality for polynomial matrices on the algebraic locus of the coefficient tuple. |
| dependency | [C476](Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element argument for specialization. |
| dependency | [C417](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Two-copy numerical identity (13) and rank distance for projections, without the descent assumption there. |
| dependency | [C461](Yin_C_A0461_v1.md#statement) | Reduction to injective integral Gram matrices. |
| support | [Source comparisons in R649](../audits/reviews/Yin_R_A0649_v1.md#source-coverage) | Tao09, Exercise 26 for the Fejér kernel and DLM26, (1.10.1), (1.10.9) and (1.10.10) for Taylor expansion and the integrals used to identify a local root. |
| review | [R649](../audits/reviews/Yin_R_A0649_v1.md#finding) | Independent review of both claims, their quantitative prerequisites, specialization and source comparisons. |
