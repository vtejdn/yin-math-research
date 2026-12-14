---
author: Yin
---

# Angles between ranges and kernels of powers and a sharp summability condition

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#fixed-powers-and-finite-sections).
The [power criterion of C563](Yin_C_A0563_v1.md#tests-for-individual-and-uniform-bounds) asks for a linear bound on the negative logarithmic integral of the powers of one matrix.
The [decomposition in C565](Yin_C_A0565_v1.md#a-corresponding-formula-for-powers) leaves a possible loss on a shrinking part of the positive spectrum.
We give an exact test using a sum of angles between projections at finite stages.
For the simpler angles obtained by splitting each power into two factors we determine exactly which increasing upper bounds suffice by themselves.
The examples use the group trace and have absolutely summable rational coefficients.
The example with superlinear loss lies outside the actual rational regular closure.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state, extended to matrices by summing the diagonal traces.
Denote the applicable trace by \(\operatorname{tr}\), retaining it on corners.
Use left convolution and the canonical trace for groups.
Write \(\operatorname{lp} T\) for the projection onto the closure of the range, and put
\[
 b_T(u)=\operatorname{tr}\mathbf1_{(0,u]}(|T|),\qquad
 L(T)=\int_0^1 b_T(u)\,\frac{du}{u}.
\]
This is the integral of the negative part of the logarithm on the positive singular values, with [zero omitted](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
For a contraction \(T\) it equals \(-\mathcal P(T)\), where \(\mathcal P\) denotes the omitted-zero logarithmic determinant.
In particular \(L(0)=0\).
For a product of projections we use this same convention, so a zero singular value makes no contribution to the cost of the angle.

Let \(U\) be a square contraction over \(\mathcal M\).
For \(i,j\ge0\) put
\[
 K_j=\pi_{\ker U^j},\qquad R_i=\operatorname{lp} U^i,\qquad
 r_i=\operatorname{tr}R_i,\qquad Q_{i,j}=R_i-(R_i\wedge K_j).
\]
Here \(U^0=I\) and a meet projects onto the intersection.

### A criterion using the successive projections

For \(j\ge1\) set
\[
 P_{i,j}=\operatorname{lp}(U^*Q_{i+1,j-1}),\qquad
 B_N=\sum_{i=0}^{N-1} L(R_i P_{i,N-i}),\qquad
 E_U(d)=\int_0^1\min(d,b_U(u))\,\frac{du}{u}.
\]
Then for every \(N\ge1\),
\[
 \begin{split}
 L(U^N)&= B_N+\sum_{i=0}^{N-1}L(U^*Q_{i+1,N-i-1}),\\
 B_N&\le L(U^N)\le B_N+N E_U(r_N).
 \end{split}                                                     \tag{1}
\]
If \(L(U)<\infty\), a linear bound on \(L(U^N)\) is equivalent to one on \(B_N\).
If also \(\bigvee_j K_j=I\), the error in replacing \(L(U^N)\) by \(B_N\) is bounded by \(o(N)\).
This last estimate applies in particular on the invariant corner \(D\) in [C565, (6)](Yin_C_A0565_v1.md#a-corresponding-formula-for-powers) when \(L(U)<\infty\).

For a discrete group \(H\), take a bounded contraction \(U\) over the [actual rational regular closure](Yin_C_A0516_v1.md#statement) \(R_{\mathbb Q}(H)\), using finite expressions with relative inverses.
All projections in \(B_N\) then belong to matrices over this same ring.
If \(B_N/N\) is unbounded, an integral matrix with infinite \(L\) exists on \(H\) or on a product \(H\times V\) as in [C563, (2)](Yin_C_A0563_v1.md#sampling-prescribed-lengths).
For torsion-free \(H\) the group carrying the divergence can be taken torsion-free.
In particular this test applies to integral matrices after division by a fixed positive integer bounding their norm.

### Splitting each power into two factors

Use the simpler costs
\[
 a(i,j)=L((I-K_j)R_i),\qquad
 A(N)=\max\{a(i,j): i,j\ge1,\ i+j\le N\},
 \qquad A(1)=0.
\]
Then
\[
 \begin{split}
  a(i,j)&\le L(U^{i+j})\le L(U^i)+L(U^j)+a(i,j),\\
  \frac{L(U^N)}{N}
    &\le L(U)+2\sum_{h=1}^{\lceil\log_2 N\rceil}\frac{A(2^h)}{2^h}.
 \end{split}                                                     \tag{2}
\]
In particular a linear bound on \(L(U^N)\) implies \(A(N)=O(N)\).

Let \(F\) be any nondecreasing function from the positive integers to \([0,\infty)\) with \(F(1)=0\).
The following conditions are equivalent.

1. \(\displaystyle\sum_{h\ge1}2^{-h}F(2^h)<\infty\).
2. Every contraction as above with \(L(U)<\infty\) and \(A(N)\le F(N)\) for all \(N\) has \(\sup_N L(U^N)/N<\infty\).
3. The same implication holds just for scalar contractions on
   \[
                  G=D_8\wr\mathbb Z=D_8^{(\mathbb Z)}\rtimes\mathbb Z,
   \]
   where \(D_8\) is the dihedral group of order eight and \(\mathbb Z\) shifts the sites.
   Require in this test that the coefficients be rational and absolutely summable, the contraction be a rank limit of elements of \(\mathbb Q G\), all individual powers have finite \(L\), and \(\bigvee_j K_j=I\).
   Rank convergence means that the trace of the range projection of the difference tends to zero.

Indeed, when the series diverges there is one contraction of the kind in 3 with
\[
  \|U\|_{\ell^1}\le1,\qquad L(U)\le1,\qquad A(N)\le F(N),\qquad
  \frac{L(U^N)}N\ge
          \frac1{32}\sum_{\substack{h\ge1\\2^{h+1}\le N}}\frac{F(2^h)}{2^h}
                           \qquad(N\ge1).                           \tag{3}
\]
Its normalized loss tends to infinity.
For example \(F(N)=N/(1+\log N)\) for \(N\ge2\) gives \(A(N)=o(N)\) and still permits divergence.
In the opposite direction there is a contraction of the kind in 3 with linear power losses although \(\sum_{h\ge1}2^{-h}A(2^h)=\infty\).
Thus the equivalence concerns the guarantee supplied by an upper bound.

The group \(G\) is fixed, finitely generated and solvable.
Every square integral matrix on \(G\) has \(\mathcal P\ge0\), and every bounded contraction over \(R_{\mathbb Q}(G)\) has linear power losses.
Consequently (3) separates rank limits from actual finite expressions even under absolute summability and rationality of the Fourier coefficients.
The question of an integral example with unbounded normalized loss on another group remains open here.

## Argument

### Factoring through the range projections

On an injective map between two projection ranges with dense image, \(L\) for a contraction is the negative ordinary logarithm with the inherited trace.
These costs add under composition, allowing infinity, by [bounded multiplicativity in finite tracial algebras](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
Indeed the polar parts identify the successive projections isometrically with the first one.
Normalize on this corner for the product formula and restore its trace afterwards.
Maps between zero corners have cost zero.

If a contraction \(T\) is restricted to a subprojection of its initial support of trace \(d\), its cost is at most \(E_T(d)\).
In fact the spectral subspace for singular values at most \(u\) of this restriction lies in the initial support of \(T\) and meets the spectral space of \(|T|\) above \(u\) trivially.
Projection onto the complementary space in that support is injective there, giving the dimension bound \(b_T(u)\), in addition to \(d\).
Apply the same argument to the adjoint for a projection of the output onto a subprojection of the range support.
Polar decomposition identifies the positive singular distributions of a map and its adjoint.

For \(j\ge1\) consider the map
\[
 T_{i,j}=Q_{i+1,j-1} U|_{Q_{i,j}}\colon
                      Q_{i,j}\longrightarrow Q_{i+1,j-1},
\]
writing a projection also for its range.
Its kernel is zero since \(Ux\) lies in \(R_{i+1}\) and \(Ux\in K_{j-1}\) implies \(x\in K_j\).
Its image is dense since \(U R_i\) has dense image in \(R_{i+1}\) and the projection on the output kills \(U(R_i\wedge K_j)\).
For \(i+j=N\) the successive maps run from \(I-K_N\) to \(R_N\), so all their spaces have trace \(r_N\).
Their composition is \(U^N\) on \(I-K_N\), since a component discarded at step \(i+1\) belongs to \(K_{N-i-1}\) and dies in the remaining steps.

The adjoint of \(T_{i,j}\) equals \(R_i U^*|_{Q_{i+1,j-1}}\), because its image is already orthogonal to \(R_i\wedge K_j\).
The first map \(U^*|_{Q_{i+1,j-1}}\) is injective as \(Q_{i+1,j-1}\le R_1\).
Its range support \(P_{i,j}\) therefore has trace \(r_N\).
The second map \(R_i|_{P_{i,j}}\) has dense image in \(Q_{i,j}\) by the adjoint formula, hence is injective by equality of the traces.
The two applications of multiplicativity and the restriction estimate prove (1).
If \(\bigvee_j K_j=I\), then \(r_N\to0\), and \(E_U(r_N)\to0\) by dominated convergence when \(L(U)<\infty\).
For the restriction \(D\) of \(U\) to \(\bigvee_j K_j\), this projection contains \(K_1\) and is invariant.
Thus the restriction estimate on its complement of \(K_1\) gives \(L(D)\le L(U)\), and the power kernels of \(D\) exhaust the corner.

For the group consequence, supports are obtained by relative inversion and intersections by taking the kernel of the column of the complementary projections.
These are finite matrix operations in the regular closure by [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms).
By (1), unbounded \(B_N/N\) gives unbounded \(L(U^N)/N\).
The [power comparison and graph construction in C563](Yin_C_A0563_v1.md#sections-and-powers-in-the-actual-regular-closure) bound the latter losses by those of length-\(N\) sections of one fixed integral list over \(H\), with the same divisor \(N\).
Apply the [product consequence there](Yin_C_A0563_v1.md#consequences-on-products), including its torsion-free alternative.
Scalar normalization \(U=T/m\), \(m\ge\max(1,\|T\|)\), leaves the projections unchanged and alters \(L(T^N)\) by at most \(N\operatorname{tr}(I)\log m\).

### The cost at a single split

Put \(E=R_i,\ P=Q_{i,j},\ F_0=I-K_j,\ Q=\operatorname{lp}(F_0E)\).
On the support of \(U^{i+j}\) factor it as
\[
                     (U^j|_Q)\,(F_0|_P)\,(P U^i).
\]
Indeed \(F_0\) kills \(E\wedge K_j\) and \(U^j F_0=U^j\).
The last factor on the right has kernel \(K_{i+j}\) on the original space and dense image in \(P\).
The middle map has zero kernel and range support \(Q\), with cost \(a(i,j)\).
Finally \(U^j\) is injective on \(Q\le F_0\) and the image has support \(R_{i+j}\).
The outer two costs are bounded by \(L(U^j)\) and \(L(U^i)\) by restriction on the input and output respectively.
This gives the first line of (2).

To obtain the second line, repeatedly split an integer \(m>1\) into \(\lfloor m/2\rfloor,\lceil m/2\rceil\).
There are \(N\) leaves of length one.
Put \(d=\lceil\log_2 N\rceil\).
At depth \(l<d\) there are at most \(2^l\) splits, each of length at most \(\lceil N/2^l\rceil\le2^{d-l}\).
Use the first line of (2) at each split and divide by \(N\), using \(2^d/N<2\).
This proves (2), hence the implications \(1\Rightarrow2\Rightarrow3\).

### A finite shift with a prescribed delay

Take \(h\ge1,\ a=2^h,\ n=a/2\) and a power of two \(M\ge2\).
Use \(2n+1\) copies of \(\mathbb C^M\) in order
\[
                     L_n,\ldots,L_1,H,R'_1,\ldots,R'_n .
\]
Here \(L_l,R'_l,H\) are names of summands only.
Let \(S\) be the backward shift of size \(M\), killing the first basis vector.
Choose \(0<\eta<1\) rational with \(\sqrt{1-\eta^2}\) rational.
Define \(V\) by the identity shifts from \(L_l\) to \(L_{l-1}\) for \(l>1\) and from \(R'_l\) to \(R'_{l+1}\) for \(l<n\), killing \(R'_n\).
From \(H\oplus L_1\) to \(H\oplus R'_1\) use the matrix
\[
 W=\begin{pmatrix}
       \eta S&(I-\eta^2 SS^*)^{1/2}\\
       (I-\eta^2 S^*S)^{1/2}&-\eta S^*
    \end{pmatrix}.                                                 \tag{4}
\]
This is the Halmos dilation of the contraction \(\eta S\), as in [P. L. Robinson, *Julia operators and Halmos dilations*, arXiv:1803.09329v1, Theorem 2, p. 2](https://arxiv.org/pdf/1803.09329v1#page=2).
We checked that statement and its proof, including Theorem 0 on p. 1, for attribution.
Here the square roots are diagonal with entries \(1,\sqrt{1-\eta^2}\).
On each pair of coordinates linked by \(S\) the matrix is
\(\left(\begin{smallmatrix}\eta&\sqrt{1-\eta^2}\\\sqrt{1-\eta^2}&-\eta\end{smallmatrix}\right)\), and on the two unmatched coordinates it acts by the corresponding single entries \(1\).
Thus \(W\) is unitary directly, and \(V\) has rational entries.
Extend \(V\) by zero to size \(D=2aM\), a power of two.

Use \(\operatorname{rank}\) for the ordinary matrix rank on this block.
For every \(m\ge1\) all positive singular values of \(V^m\) equal
\[
                  \eta^{f(m)},\qquad f(m)=(m-a)_+ .
\]
For \(m\ge a\) their number is \((M-f(m))_+\).
Indeed, writing \(L'=\bigoplus L_l,\ R'=\bigoplus R'_l\), the map \(V^n\) takes \(L'\oplus H\) isometrically onto \(H\oplus R'\), killing \(R'\).
Until the last output, no component starting in \(L'\oplus H\) can reach \(R'_n\), the sole summand killed on the unpadded space at a single step.
After \(n\) steps every such component has left \(L'\), and the dimensions agree.
For \(s\le n\), \(V^s\) on the unpadded space is a partial isometry killing just the last \(s\) outgoing summands.
This follows from the same observation and the identity shifts on the other outgoing summands, with orthogonal images.
Thus \(V^{n+s}=V^s V^n\) is again a partial isometry for \(0\le s\le n\), since the initial projection of \(V^s\) commutes with the projection onto \(H\oplus R'\).
For \(m\ge2n\) we have
\[
                  V^m=(V^n|_H)\,(\eta S)^{m-2n}\,(\pi_H V^n).       \tag{5}
\]
In fact the first \(n\) steps land in \(H\oplus R'\), from which the \(H\)-component evolves by \(\eta S\) without any return from \(R'\).
The last \(n\) steps kill \(R'\).
The outside factors in (5) are an isometry and a coisometry, proving the singular value and rank formulas.
In particular \(V^{a+M}=0\).

For \(i,j\ge1\) take the projections of this \(V\) in the definition of \(a(i,j)\) and denote the resulting cost by \(a_V(i,j)\) with the ordinary matrix trace.
The positive singular values of \(V^{i+j}\) are those of \((I-K_j)R_i\) multiplied by \(\eta^{f(i)+f(j)}\).
Indeed after their scalar factors are removed, the two powers are partial isometries, one onto \(R_i\) and the other with initial space \(I-K_j\).
This also gives rank zero for the projection product when the full power vanishes.
Consequently
\[
 \begin{split}
 a_V(i,j)&=\operatorname{rank}(V^{i+j})
            \big(f(i+j)-f(i)-f(j)\big)\log(1/\eta),\\
 a_V(i,j)&=0\quad(i+j\le a),\qquad
 a_V(i,j)\le M a\log(1/\eta)\quad(i+j>a).                          \tag{6}
 \end{split}
\]
For the bound, the difference of the three exponents lies between zero and \(a\), as follows by writing \(f(m)=m-\min(m,a)\).

### Putting all the shifts in one group algebra with summable coefficients

We describe a construction for any nonnegative finite numbers \(c_h\), \(h\ge1\), and any choices of \(M_h\) as above.
Omit indices with \(c_h=0\).
At a retained index write \(a_h=2^h,\ D_h=2a_h M_h\).
Use a copy of the preceding \(V_h\) with \(\eta_h\) still to be chosen.

We use the [matrix units of C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) with one bit at a time.
Write \(D_8=(\langle z\rangle\times\langle Z\rangle)\rtimes\langle X\rangle\) with three involutions, \(z\) central and \(XZX=zZ\).
In \(\mathbb QD_8\) put \(p=(1-z)/2,\ p_0=p(1+Z)/2\).
The projections \(p_0,Xp_0X\) are orthogonal of trace \(1/4\) and sum to \(p\).
Thus \(X^i p_0 X^j\), \(i,j\in\{0,1\}\), are two-by-two matrix units, each of coefficient norm at most one.
On \(\log_2 D_h\) distinct sites take tensor products of these units.
They give a copy \(\Phi_h\) of the \(D_h\)-square matrices on a corner of trace \(1/D_h\), each diagonal unit having trace \(D_h^{-2}\).
All index sets of sites for these copies are pairwise disjoint.

Reserve another sequence of sites with central involutions \(z_l\).
For \(b\ge1\) put
\[
                 e_b=\frac{1-z_b}{2}\prod_{l=1}^{b-1}\frac{1+z_l}{2}.
\]
These projections are mutually orthogonal, each of coefficient norm one and trace \(2^{-b}\).
The trace statements use the product trace of the direct sum of the lamps, which is the restriction of the group trace by right coset decomposition.
Every \(e_b\) commutes with every matrix unit above.

Put \(s_h=2^{-h}/D_h^2\).
Choose strictly increasing integers \(b_h\ge1\) large enough that with \(\theta_h=2^{-b_h}D_h^{-2}\) we have
\[
                     \theta_h D_h\log(1/s_h)\le2^{-h}.
\]
Then choose \(\eta_h\) satisfying the rationality requirements of (4) and
\[
           c_h/2\le w_h:=\theta_h M_h\log(1/\eta_h)\le c_h.         \tag{7}
\]
This is possible since \(2t/(1+t^2)\) for rational \(0<t<1\) is dense in \((0,1)\) and its complementary square root equals \((1-t^2)/(1+t^2)\).

Set
\[
                        U=\sum_h s_h e_{b_h}\Phi_h(V_h).
\]
Each summand has coefficient norm at most \(s_h D_h^2=2^{-h}\) since each entry of the contraction \(V_h\) has modulus at most one.
Its group coefficients are rational, and the supports of distinct summands are disjoint.
Indeed \(V_h\) has zero diagonal, including on the \(H\)-summand where its diagonal block is a strict shift times a scalar.
Every off-diagonal matrix unit has zero identity coefficient on its own group of sites, and the \(e_{b_h}\) use separate sites.
Thus each label of the \(h\)-th summand is nonidentity on those matrix sites and every other summand is identity there.
In particular the sum has rational coefficients and \(\|U\|_{\ell^1}\le1\).
The supporting corners \(e_{b_h}\Phi_h(I)\) are orthogonal with traces \(\theta_h D_h\).
Their trace sum is at most one, so the partial sums converge in rank as well.
On the remaining corner \(U\) is zero.
The individual blocks are nilpotent, whence \(\bigvee_j K_j=I\).

The trace on each block is \(\theta_h\) times the ordinary matrix trace.
All powers and projections in (1) and (2) decompose over these corners.
Positive rescaling preserves the kernels and ranges of the powers.
Consequently (6) and (7) give
\[
 \begin{split}
 A(N)&\le\sum_{a_h<N} a_h c_h,\\
 \frac{L(U^N)}N
   &=\sum_h\theta_h\operatorname{rank}(V_h^N)\log(1/s_h)
       +\sum_{a_h<N} w_h\frac{N-a_h}{N}
                      \left(1-\frac{N-a_h}{M_h}\right)_+ .          \tag{8}
 \end{split}
\]
The first sum of costs is at most one by the choice of \(b_h\), and the second is finite at each \(N\) and vanishes at \(N=1\).

### Choosing the delays and widths

Suppose the series for \(F\) diverges.
Put
\[
 c_h=2^{-h}\big(F(2^h)-F(2^{h-1})\big),\qquad
 C(x)=\sum_{2^h\le x,\ h\ge1} c_h .
\]
For \(d\ge1\), using \(F(1)=0\), we have
\[
 C(2^d)=\tfrac12\sum_{h=1}^d 2^{-h}F(2^h)
                           +\tfrac12\,2^{-d}F(2^d).
\]
Thus \(C(x)\to\infty\).
Choose the powers of two \(M_h\) strictly increasing with \(M_h\ge4a_h\) and \(C(M_h/4)\ge2C(a_h)\).
The first line of (8) telescopes to a bound at most \(F(N)\).

For any \(N\), retain the terms with \(a_h\le N/2\) and \(M_h\ge2N\) in the second sum of costs in (8).
Their \(c_h\) sum is at least \(C(N/2)/2\).
Indeed if any term with \(a_h\le N/2\) is lost, take the largest such lost index \(l\).
The lost sum is at most \(C(a_l)\le C(M_l/4)/2\le C(N/2)/2\).
Each retained term contributes at least \(w_h/4\ge c_h/8\).
This proves (3) and \(3\Rightarrow1\).

For the other direction of separation use \(c_h=1\) and \(M_h=4a_h\) at all indices.
Only \(N/5<a_h<N\) can contribute to the second sum in (8), hence at most three terms each bounded by one.
But (6) at \(i=j=a_h\) gives a contribution to \(A(2a_h)\) from this one block equal to \(3a_h w_h/4\ge3a_h/8\).
This proves the asserted divergence of the series for the actual envelope despite linear power losses.

### Linear bounds on the actual regular closure

The finite lamp group has central commutator subgroup and the quotient by the lamp base in \(G\) is cyclic.
Thus \(G\) is solvable, and one site together with the shift generates it.
For every fixed finite list of word tests its marked multiplication agrees for all sufficiently large \(l\) with the tests in the finite groups \(D_8\wr(\mathbb Z/l\mathbb Z)\).
Indeed the shift coordinate and every site visited while reading the words are in a fixed bounded interval.
Reduction modulo \(l\) eventually keeps all distinct sites separate and detects every nonzero final shift on that list.

A finite group has \(\mathcal P\ge0\) on integral matrices.
The product of the positive eigenvalues of the finite integral Gram matrix is the absolute value of a nonzero characteristic polynomial coefficient, with empty product one.
Divide its logarithm by twice the group order.
Each [polynomial trace test of C466, (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) depends on only finitely many of the preceding word equalities, so the same nonnegativity holds on \(G\).

For a fixed bounded contraction over \(R_{\mathbb Q}(G)\), the [graph comparison of C563](Yin_C_A0563_v1.md#sections-and-powers-in-the-actual-regular-closure) bounds \(L(U^N)\) above by \(L\) of the length-\(N\) section of one fixed integral list.
Its input size is \(kN\) for a fixed \(k\), and its norm is bounded by the sum of the norms in the list, enlarged to a constant \(M_0\ge1\).
Pad by zeros for the integral determinant bound if necessary.
The positive logarithmic integral is at most \(kN\log M_0\), so the negative one satisfies the same bound.
This excludes the example in (3) from \(R_{\mathbb Q}(G)\).

## Current assessment

[Selected decision](#decision-reviewed-power-angles)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T10:44 |
| status | open |
| reason | The two angle estimates, sharpness on a fixed group and exclusion from its actual rational regular closure await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The power comparisons, group consequence, equivalence for every nondecreasing upper bound, quantitative divergence and converse separation. |
| argument | [Argument](#argument) | Support factorizations, balanced splitting, finite shifts, rational matrix units, choice of widths and exclusion from the actual closure. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded multiplicativity with inherited traces on isometrically identified support corners, including zero determinant. |
| dependency | [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Matrix supports and kernel projections given by finite regular operations. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Power and integral section comparison for actual rational regular expressions and promotion of superlinear losses to a single divergent integral matrix, including the torsion-free case. |
| dependency | [C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | The one-bit rational matrix units and their traces, used on separate lamp sites. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Finite polynomial trace tests for nonnegativity of the omitted-zero integral under marked convergence. |
| support | [C565](Yin_C_A0565_v1.md#a-corresponding-formula-for-powers) | The invariant corner to which the error estimate in (1) applies. |
| support | [Robinson, Theorem 2, checked passage](#a-finite-shift-with-a-prescribed-delay) | Attribution of the unitary dilation in (4), verified directly here for the finite weighted shift. |

### Decision reviewed-power-angles

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:07 |
| status | proved |
| reason | The range restrictions give the exact sum. Balanced splitting supplies the sufficient estimate. Rational blocks on disjoint projections give both examples with the specified angles and trace, and the argument for the actual regular closure excludes the divergent one there. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The power comparisons, group consequence, equivalence for every nondecreasing upper bound, quantitative divergence and converse separation. |
| argument | [Argument](#argument) | Support factorizations, balanced splitting, finite shifts, rational matrix units, choice of widths and exclusion from the actual closure. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded multiplicativity with inherited traces on isometrically identified support corners, including zero determinant. |
| dependency | [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Matrix supports and kernel projections given by finite regular operations. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Power and integral section comparison for actual rational regular expressions and promotion of superlinear losses to a single divergent integral matrix, including the torsion-free case. |
| dependency | [C482](Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | The one-bit rational matrix units and their traces, used on separate lamp sites. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Finite polynomial trace tests for nonnegativity of the omitted-zero integral under marked convergence. |
| support | [C565](Yin_C_A0565_v1.md#a-corresponding-formula-for-powers) | The invariant corner to which the error estimate in (1) applies. |
| support | [Robinson, Theorem 2, checked passage](#a-finite-shift-with-a-prescribed-delay) | Attribution of the unitary dilation in (4), verified directly here for the finite weighted shift. |
| support | [Rob18](../literature/pdf/Rob18.pdf#page=2) | Theorem 2 with Theorem 0, as checked for the finite dilation. |
| review | [Independent finding R541](../audits/reviews/Yin_R_A0541_v1.md#finding) | All of (1)–(3), both examples, regular closures and the distinction between an envelope and an individual sequence of losses. |
