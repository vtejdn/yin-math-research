---
author: Yin
---
# Superlinear logarithmic loss with absolutely summable inverses at every exponential weight

A sparse integral matrix on a fixed torsion-free group can have a negative logarithmic determinant growing faster than its size even when its inverse is absolutely summable with every exponential word weight.
The inverse then works in every representation of the group by invertible elements of a unital Banach algebra.
For size \(M\) and any \(0<\theta<1\), the loss can occur at logarithmic depth of order \(M^\theta\), with the logarithm of the inverse norm of that same order.

I developed this project deduction for Yin as a delegated researcher on 24 December 2026 UTC under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The invertible output of [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) vanishes at augmentation, preventing an absolutely summable inverse.
Here the [rank-one matrix of C465](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) supplies a fixed kernel of trace one with invertible augmentation.
We use the arithmetic output on that kernel and make all high powers in the translation subgroup short in the ambient group.

## Statement

Use left convolution, the group trace \(\mathrm t\) summed on matrix diagonals and \(\mathcal P(B)=\mathrm t\log|B|\) for a boundedly invertible matrix.
For a finite generating list use the associated word length with inverses and write
\[
       \|Y\|_{\rho}=\sum_{i,j,g}|Y_{ij,g}|\exp(\rho|g|),
                            \qquad 0\le\rho<\infty .
\]
Call an inverse absolutely summable at every exponential weight if it is a two-sided convolution inverse of finite norm for every such \(\rho\).

One can fix a two-generator torsion-free group \(J\) with no nontrivial finite-dimensional linear representations over any field.
One can require either finite presentability or a decidable word problem.
In the first case take [\(V_*\) of C561](Yin_C_A0561_v1.md#the-two-universal-groups).
For any fixed finite generating list \(s_1,\ldots,s_b\) of the chosen group use integral pencils
\[
 \begin{split}
       B&=A+\sum_{j=1}^b s_j P_j,\qquad A\in\{0,1,-1\}^{M\times M},\\
       \det\left(A+\sum_{j=1}^b X_jP_j\right)
            &=\pm E\prod_{j=1}^b X_j^{l_j},
             \qquad E\in\mathbb Z_{\ge1},\quad l_j\in\mathbb Z_{\ge0}.       \tag{1}
 \end{split}
\]
Here the \(P_j\) are disjoint diagonal projections with entries zero and one and the \(X_j\) commute.
Each row and column has at most three terms counting the labels separately, so \(\|B\|\le3\).
We allow the integer \(E\) to vary.
All the pencils below have inverses absolutely summable at every exponential weight.

### Size, depth and inverse norm

Put \(\alpha=7\cdot10^{-7}\).
For any \(0<\theta<1\) set
\[
             \beta=\min\{\theta,(1-\theta)/203.45\},\qquad
             \gamma=\alpha\beta .
\]
For every sufficiently large integer \(M\) there is such a pencil of size \(M\) with
\[
 \begin{split}
  \mathrm t\mathbf1_{(0,\exp(-cM^\theta)]}(|B|)
       &\ge c M^{1-\theta+\gamma},\\
  -\infty<\mathcal P(B)&\le -c M^{1+\gamma},\\
  c M^\theta\ \le\ \log\|B^{-1}\|_\rho&\le C_\rho M^\theta
                                  \qquad(0\le\rho<\infty).                 \tag{2}
 \end{split}
\]
The pencil is independent of \(\rho\).
Constants may depend on the list and \(\theta\), with \(c>0\).
For instance \(\theta=2/409\) gives \(\mathcal P(B)\le-M^{1+\alpha/205}\) for all sufficiently large \(M\).
This rules out a linear lower bound in total coefficient norm even with these inverses.
The sizes grow, leaving both the fixed-template problem and the individual determinant-class question on torsion-free groups open.

For any homomorphism from \(J\) to the invertible elements of a unital real or complex Banach algebra, substitution gives an invertible matrix there.
Indeed the inverse constructed below is real and the norms of images of the generators and their inverses are bounded by some \(e^\rho\).
Thus the substitution extends by absolutely convergent sums, preserving products.

### Prescribed lists and cubic covers

Let \(w_{B,L,D}\) be the [decreasing list in C1222](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace), the decreasing rearrangement of \(L^{-1}\log^-|B|\) in trace units of \(D\), extended by zero beyond \(M/D\).
For every nonnegative decreasing \(f\in L^1(0,\infty)\) and every sufficiently large real \(L\) one can choose (1) and an integer \(D\) with
\[
       L\le D\le M=L^{O(1)},\qquad
       M/(DL)=O(L^{-\eta}),\qquad
       \|w_{B,L,D}-f\|_1\rightarrow0,\qquad \eta=10^{-10}.               \tag{3}
\]
The limit is as \(L\rightarrow\infty\).
The error is \(O_f(L^{-\eta})\) for bounded step functions of compact support with finitely many steps.
The regular inverse also satisfies \(L^{-1}\log\|B^{-1}\|\rightarrow\|f\|_\infty\), allowing \(+\infty\).
For bounded \(f\) one has \(\log\|B^{-1}\|_\rho=O_{\rho,f}(L)\) at each fixed weight.

For \(J=V_*\) one can also realize (3) with \(\eta/2\) in place of \(\eta\), including the step function rate, for the biadjacency of a connected regular \(J*F(u,v)\)-cover in the [conventions of C1483](Yin_C_A1483_v1.md#graphs-and-traces).
Here \(M\) is replaced by the size \(N\) of each side of the simple connected cubic bipartite base of girth at least \(c_f\log N\) for some \(c_f>0\).
The labels use only the fixed letters, \(u,v\), inverses and the identity.
Both biadjacency and adjacency have inverses absolutely summable at every exponential weight, with the same limit for the regular inverse and the same weighted bound for bounded \(f\).
For arbitrarily large \(N\) such covers can have biadjacency logarithm at most \(-N^{1+\alpha/410}\).

## Argument

### A fixed kernel and the inverse on its group

Take the Promislow group \(K=\langle a,b\rangle\) and the integral matrix \(W\) in [C465 (4)](Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity).
We use just the elementary group and matrix calculations in that section, independently of the modular hypotheses elsewhere in C465.
The group is torsion-free and contains the free abelian group generated by \(a^2,b^2,(ab)^2\) as a normal subgroup of index four.
With \(S=W^*W\) we have
\[
               \mathrm t\mathbf1_{\{0\}}(S)=1,\qquad
               \varepsilon S=16 I_2
\]
where \(\varepsilon\) denotes augmentation.
The positive part of the spectrum has trace one and finite logarithmic integral by [C513](Yin_C_A0513_v1.md#statement), since the finite-index free abelian group is locally indicable.

There are fixed integral matrices \(E_a,E_b\) over \(K\) with
\[
                  16I_2-S=E_a(1-a)+E_b(1-b).
\]
Indeed each entry has augmentation zero and one can telescope differences of words using \(1-xy=(1-x)+x(1-y)\) and \(1-x^{-1}=-x^{-1}(1-x)\).
For \(0<\delta\le1/2\) put
\[
          F(\delta)=S+\delta(16I_2-S),\qquad
          \mathcal P(F(\delta))=\log\delta+O(1).                      \tag{4}
\]
The logarithm follows since the operator acts as \(16\delta\) on the kernel and lies between \(S/2\) and a fixed scalar bound on the orthogonal complement.

We use a single copy of \(K\) shared by all parameters.
Adjoin stable letters \(r_z\) with \(r_z z r_z^{-1}=z^2\) for each \(z\in\{a^2,b^2,(ab)^2\}\).
These identifications of infinite cyclic subgroups preserve the base and torsion-freeness by the [HNN argument in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
In any finitely generated overgroup of this fixed extension, each \(K\)-word of intrinsic length at most \(j\) has ambient length at most \(C\log(2+j)\).
Indeed with four fixed coset representatives, rewriting one letter changes the translation coordinates by a bounded amount, so the three exponents are \(O(1+j)\).
Each power \(z^d\) costs \(O(\log(2+|d|))\) letters by successive binary divisions using the stable letter for doubling.
The intrinsic ball has cardinality \(O((1+j)^3)\) by the same rewriting.

Choose \(d_0>16+\|S\|\) and set \(T_\delta=I_2-F(\delta)/d_0\).
Its regular norm is at most \(1-16\delta/d_0\).
Each entry of \(T_\delta^j\) is supported in an intrinsic ball of radius \(O(j)\), and its coefficient square sum is at most \(\|T_\delta\|^{2j}\) by applying it to a coordinate unit vector at the identity.
Cauchy–Schwarz and the two bounds on the ball give
\[
    \|T_\delta^j\|_\rho
          \le C_\rho (2+j)^{3/2+C\rho} e^{-16\delta j/d_0}.
\]
The series \(d_0^{-1}\sum_{j\ge0}T_\delta^j\) is therefore a two-sided inverse in every weighted norm, with
\[
                     \|F(\delta)^{-1}\|_\rho
                            \le C_\rho\delta^{-5/2-C\rho}.             \tag{5}
\]
For example one can sum first up to \(\delta^{-1}\) and then on dyadic intervals beyond that point.
All weighted norms here are submultiplicative by the word triangle inequality.

### Arithmetic input, repetitions and circuit depth

Use \(P=2^m\) for large multiples \(m\) of \(2000\), and the [arithmetic matrix of C1222 (5)–(6)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) before the two free copies.
Over a finitely presented torsion-free \(G_P\) with infinite central letter \(\zeta_P\) it has the form
\[
       D_0\begin{pmatrix} B_*&V\\ U&Z\end{pmatrix},\qquad
       Z-U B_*^{-1}V=(1-\zeta_P)\Xi\operatorname{diag}(c_i)/Q.        \tag{6}
\]
The repeated outer width is \(n\), \(B_*\) is positive diagonal integral, \(\Xi\) is diagonal with group labels and \(1\le D_0=P^{O(1)}\) is integral.
Use \(\ell=\log Q\asymp P\) and write \(\epsilon=10^{-9}\) for the exponent denoted by \(\delta\) in C1108.
The integers \(c_i\ne0\) have \(\log|c_i|=O(P^{1-\epsilon})\).
The matrix size plus its signed circuit cost is \(O(nP^{1-\epsilon})\), as is \(\log\det(D_0 B_*)\).
A gate adds at most two signed translates.

We record two more bounds for the implemented construction,
\[
       P\le n=O(P^{203.441}),\qquad
       \text{circuit depth}\ \le P^{0.9+o(1)} .                      \tag{7}
\]
Here depth counts gates on a longest directed path.
Use balanced sums and balanced trees for any necessary copying.
All arrays have polynomial length, so these choices cost logarithmic depth per sum or copying stage and linear size in the number of wires.

In the [parameters of C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights) the width before repetitions is
\[
       n_0=R(32PR+1)\lfloor P^{1-\epsilon}\rfloor^{21}
                        \le P^{22.001},\qquad R=\lfloor P^{10^{-6}}\rfloor .
\]
The [off-diagonal lists there](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms) use
\[
    W_{\rm list}=O\big(R^2(32PR+1)P^{21+0.109}(1+\log P)^{O(1)}\big),
    \qquad D_*=K_*^{32767}=O(P^{0.4455}).
\]
One can take at least one list and pad by empty lists within this bound since [C1110](Yin_C_A1110_v1.md#statement) allows any positive list count.
In the notation of that construction \(q=W_{\rm list}D_*\le P^{22.554503+o(1)}\) and \(M_*=K_*^{15}\).
Thus its repetition count satisfies
\[
       T=\big(M_*(3M_*q^2+1)^2\big)^2
         =O(M_*^6 q^8)\le P^{180.44}
\]
since \(90(0.4455)/32767+8(22.554503)<180.44\).

For the [remaining repetitions in C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) use the [fixed formulas of C1107](Yin_C_A1107_v1.md#fixed-rational-formulas-and-integer-additions).
The batch for a rectangular tile with shorter side \(m'\) is \(b_0^{\lceil\log_{b_0}m'\rceil}\) independent columns for a fixed dyadic \(b_0\).
A common batch is the largest such power since each stage returns all the scaled independent outputs and transposition reverses a batch on the same copies.
The convolution evaluations and interpolations require no further repetitions.
Here all shorter sides are \(O(P)\), as follows.

* For [ordinary convolutions](Yin_C_A1107_v1.md#a-list-of-ordinary-convolutions) choose C1107 also for the circulant stacks and corrections in [C1108 (10)](Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix).
  The bit bounds are at most \(H=O(P^{0.9}\log P)\), and both bit matrix sides are \(O(H^{0.775})\).
* For C1108 (14), the [retained terms of C1107](Yin_C_A1107_v1.md#cost-of-the-retained-terms) with digit width \(l\asymp H^{0.0475}\) have shorter sides bounded by \(O(l^2+H/l^4)\).
  The [error matrices](Yin_C_A1107_v1.md#restoring-the-error) have input side \(O(P)\).
* For [C1108 (21)](Yin_C_A1108_v1.md#computing-the-diagonal-lines) and the [four cyclic coordinates of C1110](Yin_C_A1110_v1.md#circuits-on-the-four-cyclic-coordinates), the square tile sides in C1107 (3a) are respectively \(O(P^{10^{-6}})\) and \(K_*^5\).

Hence taking \(O(P)\) further repetitions gives the upper bound on \(n\) in (7), and \(n_0\ge P\) gives the lower bound.

For depth, the fixed matrix formulas and recursive convolution evaluations and interpolations have \(O(\log P)\) levels of fixed linear maps with bounded coefficients, apart from adding overlaps and the scalar work at their leaves.
The leaf multipliers have \(O(H+\log P)\) bits and use binary additions.
In C1107 (1) and (2) the initial shifts and digit recombinations each use \(O(H)\) successive doublings and additions along a path, with only a bounded number of convolution stages.
For the stack recurrence in C1108 (10) the digit shifts each have width \(\lceil P^{0.89}\rceil\) and the total shift width on any path is \(O(H)\).
The stack maps supplying the recurrence are parallel and the final stack maps act on its outputs.
The digit shifts and recombination for (21) cost \(O(H)\) depth as well.
The box maps in C1110 use \(O(\log P)\) successive fixed subset maps and the same matrix formulas as above.
The routing corrections of C1108 (19) use separate precomputed kernels on the original inputs, so their depths enter by a maximum.
All direct scalar multiplications in the assembled matrix use \(O(H+\log P)\) bits, including the integral residual in [C1108 (13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) since \(\max|c_i|/Q=o(1)\).
The remaining translations, sums, fixed compositions and clearing multipliers therefore give depth \(O(H(1+\log P)^{O(1)})\).
Reversing wires for a transpose increases depth by at most a logarithmic factor using balanced sums at each former source of wires.
Binary copying incurs at most the same factor, and both operations take linear size in the wires.
This proves (7).

### A sharper count of the gates

For the size in (2) we use the margins in the actual cost estimates of C1108, also calculated in [R1065](../audits/reviews/Yin_R_A1065_v1.md#integer-circuit-estimates).
Put \(\omega=10^{-6}\), \(\nu=10^{-10}\).
Divide the gate count by \(nP\), or the per-copy cost by \(n_0P\).
The following upper exponents in \(P\) allow additional fixed powers of \(1+\log P\).
\[
 \begin{array}{ll}
   \text{C1108 (16), even with the extra diagonal shifts}
        & 2\omega+21\epsilon-10^{-5},\\
   \text{C1108 (17)} & 20\epsilon-\omega+2\nu,\\
   \text{digit matrices for C1108 (21)} & 20\epsilon-0.74\omega+\nu,\\
   \text{C1108 (22)} & \omega+21\epsilon+\nu-1.7(0.4455)/32767 .
 \end{array}
\]
Indeed the first uses the extra factor \(O(P^\omega)\) on top of (16).
In (17) the main width ratio is \(m_0/n_0=O(P^{20\epsilon-\omega})\), and \(0.891+2\omega<0.9\) for the error kernels.
The removed positions and direct final diagonal there have smaller exponents.
For (21), multiply the \(O(Rm_0P^{0.1})\) positions by \(O(H P^{-0.74\omega+\nu})\) per position using the tile side of order \(P^\omega\).
For (22), use \(W_{\rm list} D_*^2 K_*^{-1.7}P^\nu\) per copy and \(K_*\ge P^{0.4455/32767}\).
All four exponents are strictly below \(-\alpha\), the largest being \(-7.199\cdot10^{-7}\).
The arithmetic matrix itself has size \(O(nP^{0.1})\), and the common rescalings by polynomial integers add at most logarithmic factors per output.
Thus even after a further \(O(\log P)\) factor for writing labels as words, the matrix size plus gate cost is \(O(nP^{1-\alpha})\).
We keep the weaker exponent \(\epsilon\) in the logarithm errors coming from the \(c_i\).

### Conjugating the central differences

Start with the direct product of the fixed extension of \(K\) above and the free product of all \(G_P\).
For each \(P\) adjoin two stable letters \(t_{P,x}\) with
\[
                 t_{P,x}\zeta_P t_{P,x}^{-1}=x,\qquad x=a,b .
\]
All identifications are between infinite cyclic groups in the base, so the base embeds and torsion-freeness persists.
This countably marked group is recursively presentable and has decidable word problem.
Indeed [C1114](Yin_C_A1114_v1.md#effective-small-spaces) gives a uniform test modulo \(\langle\zeta_P\rangle\) and recovers the exponent there for a word in that subgroup.
Free product reduction and the direct product test therefore handle membership and rewriting on this side.
For \(K\) use the faithful affine coordinates in C465.
Membership in each required translation subgroup is an integer coordinate test, and for \(a,b\) one tests even and odd powers using their squares.
These tests first permit reduction in the fixed extension and then recognition of base elements there by absence of stable letters in reduced form.
Thus they also apply on the other side of each new identification.
Only the finitely many names in a given word enter its reductions.

Fix \(P\) and abbreviate \(t_{P,x}=t_x\).
Use four copies of (6), one for each \(x=a,b\) and each of two coordinates.
Give the copies separate pivot variables and keep all pivot equations.
For common outer inputs \(v_i\) of width two, use \(t_x^{-1}(v_i)_j\) in position \(i\) of copy \((x,j)\).
Multiply its outer output in that position on the left by \(\operatorname{sgn}(c_i)t_x\Xi_{ii}^{-1}\).
Collect the two resulting outputs for \(x\) as a vector \(w_{x,i}\).
Take the final two rows for position \(i\) to be
\[
                  D_0 S v_i+E_a w_{a,i}+E_b w_{b,i}.
\]
All these equations are integral and the extra signed cost is \(O(n\log P)\).
On eliminating the pivots we have \(w_{x,i}=D_0|c_i|(1-x)v_i/Q\) by centrality in (6) and the chosen order of conjugation.
The Schur complement is consequently
\[
         H_P=\bigoplus_{i=1}^n D_0 F(\delta_i),\qquad
         \delta_i=|c_i|/Q\in[e^{-\ell},e^{-\ell+O(P^{1-\epsilon})}].    \tag{8}
\]
In particular (4) gives \(\mathcal P(H_P)=-n\ell+O(nP^{1-\epsilon})\).
The pivot block \(B_0\) is the direct sum of four copies of \(D_0 B_*\).
It has a diagonal inverse over the rationals and contributes \(O(nP^{1-\epsilon})\) to the logarithm.

### Fixed generators, serial connection and inverse estimates

Apply the [countable code and embeddings of C1222](Yin_C_A1222_v1.md#one-fixed-pair-of-generators) to the group just constructed.
Enumerate the fixed generators of the extension of \(K\) first.
At each permitted \(P\) include the labels in (6), the signed circuit and the new stable letters for that parameter, together with a further generator from an independent enumeration.
There are polynomially many labels up to \(P\) by (7) and the cost bound, specified by finite words using the effective construction of C1108.
The code gives a balanced word of length \(O(\log P)\) for each of them, meaning zero total exponent in every letter.
It preserves torsion-freeness and decidability.
Use the two alternatives of [C561](Yin_C_A0561_v1.md#statement) as in C1222, then substitute fixed words for the code generators in the given list for \(J\).
The lengths still have the same bound and balance persists.
The fixed generators used in (5) have bounded lengths independently of \(P\).
Regular laws are preserved under all embeddings by decomposition into right cosets.

Write the integral matrix giving (8) as \(\left(\begin{smallmatrix}B_0&V_0\\ U_0&Z_0\end{smallmatrix}\right)\).
For \(r\ge1\) take \(r\) copies with distinct pivot variables \(y_i\), outer variables \(x_0,\ldots,x_{r-1}\) of width \(2n\), and equations
\[
    B_0 y_i+V_0 x_{i-1}=p_i,\qquad
    U_0 y_i+Z_0 x_{i-1}-x_i=q_i,\qquad
                1\le i\le r,\quad x_r=0 .
\]
The symbols \(p_i,q_i\) denote the prescribed outputs.
As in [C1222](Yin_C_A1222_v1.md#connecting-successive-outputs), forward elimination uses \(r\) pivots \(B_0\) and \(r-1\) signed identity pivots, leaving \(H_P^r\).
For the logarithm use [multiplicativity and the unit shear formula of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For a small subspace take \(x_0\in(\ker S)^n\) and impose \(p_i=0\) for all \(i\) and \(q_i=0\) for \(i<r\).
This gives a closed invariant graph of dimension \(n\) by bounded projection to \(x_0\) with bounded inverse and polar decomposition.
The only remaining output is \(H_P^r x_0\), of norm at most \(\exp(-r\ell+O(rP^{1-\epsilon}))\|x_0\|\) by (8).

Implement the signed circuits with fresh variables and defining rows, keeping the original variables and imposing the final outputs separately.
Use the [sparse word equations of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) as in C1222, with binary copy trees and separate leaves for repeated terms.
A positive or inverse letter uses \(s_j u-w=0\) or \(s_j w-u=0\) with a fresh source copy and a new output.
Thus label positions are in distinct rows and columns and can be permuted onto disjoint diagonals.
At most two terms enter each gate and at most two later uses follow any definition, giving the row and column bound.
The auxiliary triangular pivots are signed group elements.
Over commuting variables these pivots contribute a signed monomial with nonnegative powers, and balance reduces the remaining entries to augmentation.
By (8) the resulting determinant has the form (1) with
\[
                    E=\left(\det(D_0B_*)^4(16D_0)^{2n}\right)^r .
\]
The small graph lifts by solving the auxiliary rows, preserving its dimension and only increasing the input norm.
Intersection with the spectral subspace strictly above the norm ratio gives the spectral count below, since any nonzero vector in the intersection would violate that ratio.
Thus for the resulting pencil \(B_{P,r}\) of size \(m_{P,r}\),
\[
 \begin{split}
       m_{P,r}&=O(rnP^{1-\alpha}),\\
       \mathcal P(B_{P,r})&=-rn\ell+O(rnP^{1-\epsilon}),\\
       \mathrm t\mathbf1_{(0,\exp(-r\ell+C rP^{1-\epsilon})]}(|B_{P,r}|)
                            &\ge n .                                  \tag{9}
 \end{split}
\]

To check invertibility with the asserted control, use the same weighted coefficient sum maximized over rows instead of summed over rows.
This norm is submultiplicative even for compatible rectangular matrices.
By (7), inserting the word chains and copy trees gives depth \(P^{0.9+o(1)}=o(P)\) within one copy, since each step costs at most a further logarithmic factor.
All copies use their own input variables, so the auxiliary triangular system has the same depth independently of \(r\).
After division by the signed letter pivots its strictly triangular part has bounded weighted row norm for fixed \(\rho\).
Its powers vanish beyond the path depth.
Thus the auxiliary inverse has weighted row norm at most \(e^{o_\rho(P)}\) by the finite geometric sum.
The couplings to original variables and final rows are bounded in weighted row norm by sparsity.
It follows by substitution that \(U_0,V_0,Z_0\) each have weighted row norm at most \(e^{o_\rho(P)}\).

By (5) and (8), \(H_P^{-1}\) has weighted row norm at most \(e^{O_\rho(P)}\).
The pivot inverse \(B_0^{-1}\) has row norm at most one.
For the original system solve backwards using
\[
       x_{i-1}=H_P^{-1}(q_i+x_i-U_0B_0^{-1}p_i),\qquad
       y_i=B_0^{-1}(p_i-V_0x_{i-1}).
\]
These formulas give a two-sided inverse of weighted row norm at most \(e^{O_\rho(rP)}\) by induction.
Restoring the auxiliary rows adds only a bounded number of products and sums with their inverse and the couplings by the block inverse formula.
Finally \(\log m_{P,r}=O(\log(2rP))\) by (7) and (9), so summing the rows gives
\[
                        \|B_{P,r}^{-1}\|_\rho\le e^{O_\rho(rP)}.       \tag{10}
\]

For the regular operator norm the leading constant in the depth can be retained.
By (8) we have \(\|H_P^{-1}\|\le e^\ell\).
The other blocks in the backward recurrence have regular norm at most \(\exp(P^{0.9+o(1)})\) by the depth bound for the triangular inverse and the polynomial size of one copy.
The auxiliary rows for all copies can be solved in parallel, using a direct sum of such inverses with the same norm bound.
The backward recurrence therefore costs at most \(\exp(\ell+O(P^{1-\epsilon}))\) per stage, also absorbing the additions and the final recovery of the pivot variables.
Passing from the largest norm of an individual output block of the inverse to the norm of the whole solution costs at most a factor \(\sqrt{2r}\).
Together with the graph in (9) this gives
\[
                  \log\|B_{P,r}^{-1}\|=r\ell+O(rP^{1-\epsilon}).      \tag{11}
\]

### Choosing the size

Take the largest permitted \(P\le M^\beta\), so \(P\asymp M^\beta\), and \(r=\lceil M^\theta/P\rceil\).
Then \(rP\asymp M^\theta\), and
\[
       m_{P,r}=O(M^\theta P^{203.441-\alpha})=o(M)
\]
since \(\theta+203.45\beta\le1\).
Use \(\lfloor M/m_{P,r}\rfloor\) copies and pad with an identity to size \(M\).
At depth \(cM^\theta\) the resulting mass divided by \(M\) is at least
\[
              c'\frac{n}{m_{P,r}}
                \ge c''\frac{P^\alpha}{rP}
                \ge c'''M^{-\theta+\gamma}.
\]
Each copy contributes logarithmic loss at least a constant times \(nrP\) by (9), giving the second line of (2).
The norm bound (10) absorbs a factor \(M\) for repetition and padding.
The lower bound on the inverse norm follows from the positive small spectral mass and domination of the regular norm by the coefficient sum.
This proves (2).

### Choosing all depths and passing to graphs

For (3) follow the [averaging construction of C1222](Yin_C_A1222_v1.md#prescribing-all-depths-together).
Take the largest permitted \(P\le\sqrt L\), so \(P\asymp\sqrt L\).
Use \(j=\lceil L\rceil\) and \(h=\lceil L^{1/4}\rceil\).
Let \(f_L\) have the successive means \(a_i\) of \(f\) on the \(hj\) intervals of length \(1/j\) in \((0,h)\), with zero elsewhere.
The functions converge in \(L^1\) by contractivity and density of continuous compactly supported functions.
For the step functions in the statement the error is \(O_f(1/j)\).

Take \(r_i=\max(1,\lceil a_i L/\ell\rceil)\), \(B=\bigoplus_i B_{P,r_i}\) and \(D=nj\).
Then \(\sum_i r_i\le hj+(jL/\ell)\|f\|_1=O_f(jL/P)\).
Equations (7) and (9) give polynomial size with \(M\ge D\ge L\) and \(M/(DL)=O_f(P^{-\alpha})=O_f(L^{-\eta})\).
Each block supplies a trace of at least \(n\) at rescaled depth at least \(r_i(\ell-C P^{1-\epsilon})/L\).
Counting the first \(i\) blocks on interval \(i\) gives \(w_{B,L,D}\ge(1-O(P^{-\epsilon}))f_L\) almost everywhere.
By (9) and the bound on positive logarithms,
\[
       \left|\int w_{B,L,D}-\int f_L\right|
               \le h\ell/L+O_f(P^{-\epsilon})+M\log3/(DL)
               =O_f(L^{-\eta}).
\]
The first term allows for rounding.
The lower bound on the list controls the negative part of its difference from \(f_L\), proving (3).
The first mean \(a_1\) tends to the essential supremum by monotonicity.
Since \(r_1\) is the largest repetition and \(a_1\le r_1\ell/L\le a_1+\ell/L\), (11) proves the regular inverse limit by taking the maximum over blocks.
For bounded \(f\) we have \(r_1P=O_f(L)\), so (10) gives the weighted bound after summing over the polynomially many blocks.

Apply [C1483](Yin_C_A1483_v1.md#the-comparison) using the [edge replacements of C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements), of side size \(l_g\le e^{ag}\) for some absolute \(a>0\) and girth parameter \(g\).
The [factorization of C1483](Yin_C_A1483_v1.md#matrix-comparison) uses only permutations, finite group-ring shears, invertible constant matrices and nonzero scalars outside the original pencil and identity blocks.
Their inverses likewise have finite support, so the weighted inverse property passes to biadjacency and then to adjacency by taking adjoints and permuting blocks.
In the [list comparison of C1484](Yin_C_A1484_v1.md#effect-on-the-whole-list) the needed input is exactly the degree bound, polynomial size and estimates (3).
Taking \(g=\lfloor\kappa\log L\rfloor\) with \(0<a\kappa<\eta/4\) gives \(N=O(M L^{\eta/4})\) and list error from the comparison \(O(N l_g/(DL))=O(L^{-\eta/2})\).
This proves the graph version with the asserted girth.
The regular inverse logarithm changes by at most \(O(l_g)\) after stabilization by the identity, by the same comparison, and stabilization itself leaves the inverse norm unchanged for large \(L\) by (11).
For the weighted estimate the pre-existing factors and their inverses before the last edge replacement have bounded weighted row norms at fixed \(\rho\), by the bounded number of rounds, bounded degrees and fixed labels in C1483.
The last elimination uses a bounded number of block operations with connecting labels of bounded degree and ordinary pivots of size \(l_g\) with inverse norm at most \(3^{l_g}\).
Their weighted row norms are at most \(\exp(O_\rho(l_g))\), including the factor \(\sqrt{l_g}\) to convert an ordinary row square sum norm to a row sum.
This and a final factor \(N\) for summing rows preserve the bound for bounded \(f\).
The adjacency inverse has the two adjoint inverse blocks, so its regular norm agrees and its weighted sum doubles.

For the explicit power use instead the example after (2), writing \(\lambda=\alpha/205\), and take \(g=\lfloor(\lambda/(4a))\log M\rfloor\).
Now \(M\le N=O(M^{1+\lambda/4})\), still with \(g\ge c\log N\).
The correction in C1483 (4) is \(O(N)\) by \(\log|\det D_g|\le l_g\log3\) for the edge pivot and the count of its copies.
Thus the new logarithm is at most \(-M^{1+\lambda}+O(N)\le -N^{1+\lambda/2}\) for large \(M\), as claimed.

## Current assessment

[Selected decision](#decision-reviewed-weighted-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:26 |
| status | open |
| reason | The kernel construction, the sharper gate count, the estimates for repetitions and depth, and the inverse bounds through sparse and cubic substitutions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both fixed groups, pencils, powers in (2), all exponential weights, Banach algebra substitution, prescribed lists and cubic covers. |
| argument | [Argument](#argument) | Distorted translations, positive regularization, arithmetic costs, cyclic identifications, sparse serial systems, weighted inverses, parameter choices and graph transfer. |
| dependency | [C465](Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Only the unconditional affine model of the Promislow group and the rank and augmentation calculation (4) there. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Finite logarithmic integral on virtually locally indicable groups, determinant multiplication and unit shears. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Normal forms, base embeddings and torsion-freeness of HNN extensions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Arithmetic input (5)–(6), serial system, short balanced countable code, fixed groups, sparse implementation and averaging argument. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Effective arithmetic construction, signs and pivots in (13), list dimensions, repetitions, operations and multipliers for (6)–(7). |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Tile and batch sizes, bit counts, doubling steps, evaluation and transposition for the circuit estimates. |
| support | [R1065](../audits/reviews/Yin_R_A1065_v1.md#integer-circuit-estimates) | Earlier arithmetic exponent calculations for C1108, used here with their numerical margins. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Exact repetition count, box maps and four-coordinate convolution in (7). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the uniform quotient test and central exponent recovery for the arithmetic groups. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embeddings, absence of linear representations and the separate presentation and decidability choices. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Word equations with disjoint label positions and the commuting determinant. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Graph construction, factorization, connectedness and logarithmic correction for injective inputs. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Short edge replacements, determinant bounds and comparison of the full decreasing lists. |

### Decision reviewed-weighted-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:33 |
| status | proved |
| reason | I accept the proof after checking the augmentation differences, the lattice distortion, the gate and depth margins, the inverse estimates for both norms and the transition to cubic covers against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both fixed groups, pencils, powers in (2), all exponential weights, Banach algebra substitution, prescribed lists and cubic covers. |
| argument | [Argument](#argument) | Distorted translations, positive regularization, arithmetic costs, cyclic identifications, sparse serial systems, weighted inverses, parameter choices and graph transfer. |
| dependency | [C465](Yin_C_A0465_v1.md#decision-reviewed-rational-eigenvalue) | Only the unconditional affine model of the Promislow group and the rank and augmentation calculation (4) there. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Finite logarithmic integral on virtually locally indicable groups, determinant multiplication and unit shears. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Normal forms, base embeddings and torsion-freeness of HNN extensions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Arithmetic input (5)–(6), serial system, short balanced countable code, fixed groups, sparse implementation and averaging argument. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Effective arithmetic construction, signs and pivots in (13), list dimensions, repetitions, operations and multipliers for (6)–(7). |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Tile and batch sizes, bit counts, doubling steps, evaluation and transposition for the circuit estimates. |
| support | [R1065](../audits/reviews/Yin_R_A1065_v1.md#integer-circuit-estimates) | Earlier arithmetic exponent calculations for C1108, used here with their numerical margins. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Exact repetition count, box maps and four-coordinate convolution in (7). |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the uniform quotient test and central exponent recovery for the arithmetic groups. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embeddings, absence of linear representations and the separate presentation and decidability choices. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Word equations with disjoint label positions and the commuting determinant. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Graph construction, factorization, connectedness and logarithmic correction for injective inputs. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Short edge replacements, determinant bounds and comparison of the full decreasing lists. |
| review | [R1580](../audits/reviews/Yin_R_A1580_v1.md#finding) | Independent inspection of both groups, all exponential weights, Banach algebra evaluations, size and depth estimates, the full list and both graph operators. |
