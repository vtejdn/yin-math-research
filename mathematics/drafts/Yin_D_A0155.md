---
author: Yin
---

# Separating translates with arbitrary stabilizers on shared cosets

For [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), this is a proposed extension of [C2516 v1](../claims/Yin_C_A2516_v1.md#statement), derived and checked by the investigating agent for Yin on 30 December 2026 UTC.
The proof uses an approximate minimum and two spectral levels for the left weights.
It requires no finite-dimensional approximation of those weights.

## Statement

Let \(K,H_1,\ldots,H_h\) be subgroups of a discrete group \(G\).
For each \(i\) let \(\Omega_i\) be a union of double cosets \(H_i xK\).
Assume the following bounds with \(d,b,j\ge1\).

* The graph joining \(H_i x\) to \(K y\) when \(xy^{-1}\in\Omega_i\) has at most \(d\) red edges at each first vertex and \(d\) blue ones at each second vertex in some coloring.
* For \(i\ne l\), the pair \(H_i,H_l\) has the coloring of [C2156 (1)](../claims/Yin_C_A2156_v1.md#statement) with bound \(d\), and \(|H_i\cap H_l|\le j\).
* Each \(\Omega_i\cap\Omega_l\), \(i\ne l\), contains at most \(b\) left \(K\)-cosets.

The groups \(H_i\cap xKx^{-1}\) may be infinite even on the overlaps.
No commutativity is required.

Write \(M_H\) for the group von Neumann algebra in the left regular representation, \(E_H\) for subgroup expectation, and \(\mathrm t\) for regular trace summed on matrix diagonals.
Use \(N_Y(r)=\mathrm t\mathbf1_{(r,\infty)}(|Y|)\), \(\|Y\|_2^2=\mathrm t(Y^*Y)\), and trace rank \(\operatorname{rk}Y\) on the support of \(|Y|\).
Let \(F=\sum_i X_i\), with \(X_i\) of size \(m\)-by-\(n\) over \(\mathbb CG\) supported on \(\Omega_i\).
For each \(r>0\) there are bounded \(Z_i\) supported on \(\Omega_i\) with
\[
           F=\sum_i Z_i,\qquad
           \sum_i N_{Z_i}(Cr)\le C N_F(r),                         \tag{1}
\]
where \(C\) depends only on \(h,m,n,d,b,j\).
Every change \(Z_i-X_i\) is a sum of \(xY_{ix}\) over shared cosets \(xK\) of \(\Omega_i\), with \(Y_{ix}\) over \(M_K\) summing to zero on each such coset.
The choices can depend on \(r\).
This holds also for the entrywise measure closures of the specified finite sums, allowing \(Z_i\) in the same closures and \(Y_{ix}\) affiliated to \(M_K\).

## Where the old estimate fails

Let \(H=\langle a,b\mid ab=ba\rangle\), \(G=H*\langle c\rangle\) with \(c\) of infinite order, \(K=\langle a,c\rangle\) and \(L=\langle a\rangle\).
Take \(H_1=H,\ H_2=cHc^{-1}\) and \(\Omega_1=HK,\ \Omega_2=cHK=H_2K\).
The presentation gives \(G=H*_L K\), and conjugating by \(c\) gives the second amalgam.
The individual graphs thus have bound one by [C2156](../claims/Yin_C_A2156_v1.md#coloring-the-cosets) and [C2159](../claims/Yin_C_A2159_v1.md#statement).
The two left subgroups generate their free product by the reduced words in \(H*\langle c\rangle\), so their pair coloring also has bound one, extended on right cosets of their generated subgroup.
The overlap is just \(K\), since for \(h_0\in H\setminus L\) the reduced word \(c^{-1}h_0\) cannot be in \(HK\).
Both intersections with \(K\) are infinite.
Already a nonzero projection \(p\in M_L\) of arbitrarily small trace, obtained from an arc on the circle, has \(\|E_K(p)\|=1\).
For scalar rows and \(A_1=I-p,\ A_2=I\), the compression of \(I-A\) on the single normalized zero-sum direction is \(p/2\).
Thus the norm estimate [C2516 (2)](../claims/Yin_C_A2516_v1.md#choosing-the-shared-coefficients) fails, and Fourier restriction to \(K\) preserves the whole vector \(p\) in the range of \(p\).
We replace both uses of small compression.

## Argument

Work first with polynomial data.
Write \(c_0\) for bounds depending only on the parameters of (1), allowed to increase.
For projections \(p_i,p_l\) over \(M_{H_i},M_{H_l}\) of size \(m\), with \(i\ne l\), we have
\[
           \|p_i p_l\|\le c_0\sqrt{\mathrm t p_i+\mathrm t p_l}.
                                                                    \tag{2}
\]
Indeed the two conditional squares in [C2156 (6)](../claims/Yin_C_A2156_v1.md#two-conditional-expectations-and-one-norm-bound) are \(p_i E_{H_i\cap H_l}(p_l)p_i\) and its counterpart with indices exchanged.
Each Fourier coefficient of a positive matrix has norm at most its trace by trace duality, and the intersection has at most \(j\) elements.
For any such family of projections of sufficiently small total trace, the Gram matrix of addition on their direct sum therefore differs from the identity by at most \(1/2\) in norm.

### A lower bound on the space of changes

Let \(A=\operatorname{diag}(A_i)\) consist of positive invertible contractions over \(M_m(M_{H_i})\) satisfying
\[
                \rho(A):=\sum_i\mathrm t(I-A_i)\le\alpha
\]
for a sufficiently small fixed \(\alpha>0\).
Use the column \(X=\operatorname{col}_i X_i\) and the matrix \(V\) of [C2516](../claims/Yin_C_A2516_v1.md#choosing-the-shared-coefficients).
For each shared coset \(xK\), take an orthonormal scalar basis of the zero-sum subspace on its indices and multiply each such column by \(xI_m\), extending by zero elsewhere.
Then \(E_K(V^*V)=I\) by coset orthogonality.
For a vector \(\xi\) over \(\ell^2(K)\) of the corresponding size, write \(w=V\xi\).
We have \(\|w\|=\|\xi\|\) and \(\sum_i w_i=0\).
Put \(f_i=\mathbf1_{[0,1/2)}(A_i)\), with total trace at most \(2\alpha\).
By (2) and the zero sum,
\[
   \frac12\sum_i\|f_i w_i\|^2
       \le\Big\|\sum_i f_iw_i\Big\|^2
       =\Big\|\sum_i(I-f_i)w_i\Big\|^2
       \le h\sum_i\|(I-f_i)w_i\|^2 .
\]
Compression to \(\ell^2(K)\) now gives
\[
                    E_K(V^* A V)\ge [2(1+2h)]^{-1}I.               \tag{3}
\]

### Taking an approximate minimum

Over these \(A\), positive invertible contractions \(B\in M_n(M_K)\), and \(Z=X+VY\) with bounded \(Y\) over \(M_K\), consider the nonnegative functional
\[
  \mathrm t(A-I-\log A)+\mathrm t(B-I-\log B)+\mathrm t(Z^* A Z B).
                                                                    \tag{4}
\]
Its infimum is finite by testing identities and \(Y=0\).
Take a sequence approaching this infimum.
We give three operations that can only decrease (4).

First set
\[
       Z=X-V E_K(V^* A V)^{-1}E_K(V^* A X).
                                                                    \tag{5}
\]
Omit the correction when there are no shared cosets.
This minimizes in \(Y\) because \(E_K(V^* A Z)=0\), so the cross terms against \(VY\) vanish by the bimodule property and trace duality.
The resulting \(Z_i\) remain on their specified sets and sum to \(F\).
Moreover \(E_K(x^{-1}A_i Z_i)\) agrees across all indices sharing \(xK\).
By (3) the norm of the stack is at most \(M\), a finite bound depending also on the input \(X\) but independent of the sequence.

Next set
\[
       B=\left(I+\sum_i E_K(Z_i^* A_i Z_i)\right)^{-1},
       \quad T_i=Z_i B^{1/2},\qquad M_i=E_{H_i}(T_i T_i^*).
\]
Finally the unconstrained and constrained minimizers in the left variable are respectively
\[
       A_i^0=(I+M_i)^{-1},\qquad
       \widehat A_i=(I+(M_i-\lambda)_+)^{-1}.                       \tag{6}
\]
Use \(\lambda=0\) when \(\rho(A^0)\le\alpha\).
Otherwise take a common \(\lambda>0\) with \(\rho(\widehat A)=\alpha\), possible by continuity since \(\widehat A=I\) at \(\lambda=\max_i\|M_i\|\).

Here are the minimization details.
For a positive invertible contraction \(D\) the derivative of \(-\mathrm t\log D\) in a selfadjoint direction \(H\) is \(-\mathrm t(D^{-1}H)\), by the norm series in \(I-D\) and cyclicity.
Along any segment of such contractions the second derivative is
\(\|D^{-1/2} H D^{-1/2}\|_2^2\ge\|H\|_2^2\), with \(D\) the current point.
The derivative in \(B\) vanishes at the indicated update.
At \(\widehat A_i\) the gradient in block \(i\) is
\[
          I+M_i-\widehat A_i^{-1}
             =\lambda I-(\lambda I-M_i)_+ .
\]
Paired with \(A_i-\widehat A_i\), the term involving \(-(\lambda I-M_i)_+\) contributes nonnegatively since \(\widehat A_i=I\) on its support and \(A_i\le I\).
The remaining contribution summed over \(i\) is \(\lambda(\rho(\widehat A)-\rho(A))\ge0\).
Thus the last update decreases (4) by at least \(\frac12\|A-\widehat A\|_2^2\).

Perform a preliminary cycle of the three updates so that the initial left weights too have a common lower bound \((1+M^2)^{-1}I\), by (5)–(6).
Now perform (5) and the \(B\) update once more and form (6) without replacing \(A\).
All four weights \(A,B,A^0,\widehat A\) have that lower bound, which may depend on \(X\).
The possible further decrease tends to zero, so
\[
 \|A-\widehat A\|_2=o(1),\qquad
 A^0\le\widehat A,\qquad
 \sum_i E_K(T_i^* A_i T_i)=I-B,\qquad
 \sum_i\mathrm t(\widehat A_i M_i)=\mathrm t(I-B)+o(1)\le n+o(1).   \tag{7}
\]
The right identity follows by conjugating the equation for \(B^{-1}\) by \(B^{1/2}\).
The last estimate uses the uniform input-dependent norm bound on \(T_i\).
All \(o(1)\) terms below refer to this sequence for the fixed input.

### Two levels for the left cuts

The Hilbert norm error in (7) need not be small in operator norm.
Let \(q_0\) be the spectral projection above \(1\) of
\[
           \sum_i E_K(T_i^*(\widehat A_i-A_i)T_i).
\]
Its trace is \(o(1)\), since this selfadjoint matrix tends to zero in trace Hilbert norm by (7).
Put \(T_i'=T_i(I-q_0)\), \(S_i=(A_i^0)^{1/2} T_i'\).
Then
\[
     \sum_i E_K(S_i^*S_i)\le 2I,\qquad
     E_{H_i}(S_iS_i^*)\le I-A_i^0.                                 \tag{8}
\]
Indeed the first inequality follows by replacing \(A_i^0\) by \(\widehat A_i\), compressing the right identity in (7) and adding the compressed error.
For the second, omitting the right cut gives equality by (6).
The omitted positive difference has trace \(o(1)\) since \(\|T_i q_0\|_2^2\le M^2\mathrm t q_0\).
The \(S_i\) retain the given supports because the operations act over \(H_i\) on the left and \(K\) on the right.
Thus \(\|S_i\|\le (1+\sqrt2)\sqrt d\) by [C2159 (1)](../claims/Yin_C_A2159_v1.md#conditional-norms-and-the-converse).

Choose \(0<\delta<\eta<1/2\) and put
\[
 p_i=\mathbf1_{[0,\delta)}(A_i^0),\qquad
 p_i^+=\mathbf1_{[0,\eta)}(A_i^0),\qquad
 e=\sum_i\mathrm t p_i,\qquad e_+=\sum_i\mathrm t p_i^+ .
\]
In the common functional calculus of \(M_i\), the region \(\widehat A_i<1/2\) costs total trace at most \(2\alpha\).
On the rest of \(p_i^+\) we have \(\widehat A_i M_i\ge(\eta^{-1}-1)/2\).
Consequently
\[
                       e\le e_+\le2\alpha+4\eta(n+o(1)).             \tag{9}
\]
Take \(\alpha,\eta\) sufficiently small, and then \(\delta/\eta\) sufficiently small, all independently of the input.

Let \(J\) add the ranges of the \(p_i\) from their Hilbert direct sum into the common output.
By (2) we have \(\|J^*J-I\|\le c_0\sqrt{e_+}\le1/2\).
Let \(P\) project onto the closed range of \(J\), so \(\mathrm t P\le e\).
On this range set \(R J=J U_0\) where \(U_0\) is the restriction of \(\operatorname{diag}((A_i^0)^{1/2})\) to the direct sum.
Set \(R=I\) on its orthogonal complement.
Then \(R\) is a matrix over \(M_G\) with
\[
              \|R\|\le c_0,\qquad
              \|R^*-R\|\le c_0\sqrt{\delta e_+}.                     \tag{10}
\]
In fact the first part of the operator is \(J U_0(J^*J)^{-1}J^*\) with the inverse in the direct sum corner.
In the difference from its adjoint one can subtract the identity from this inverse at a cost \(c_0\sqrt{e_+}\), while \(\|U_0\|\le\sqrt\delta\).

Define
\[
 D_i=p_i S_i,\qquad L_i'=(I-p_i)T_i',\qquad
 D=\sum_i D_i,\qquad L'=\sum_i L_i',\qquad
 W=R F B^{1/2}(I-q_0)=D+R L'.
\]
Here \(R p_i T_i'=D_i\).
We have
\[
  \|D\|\le c_0,\quad \operatorname{rk}D\le e,\quad
  \|L_i'\|\le c_0/\sqrt\delta,\quad
  \|D\|_2^2\ge\tfrac12\sum_i\|D_i\|_2^2
             \ge\tfrac12(1-\delta)e-o(1).
\]
For the last two inequalities use the lower bound on \(J^*J\) and the trace error after (8).

We now bound the pairing of \(D\) with \(R L'\).
Moving \(R\) to the other side and replacing \(R^*D\) by \(RD\) costs at most \(c_0\sqrt{e_+}\,e\) by (10), the norm bound on \(L'\) and the rank of \(D\).
Here and below a trace pairing is bounded by the two operator norms times the smaller rank, by polar decomposition and trace duality.
Each \(R D_i=(A_i^0)^{1/2}D_i\) has norm at most \(c_0\sqrt\delta\), range in \(p_i\) and zero pairing with \(L_i'\).
For \(l\ne i\), split \(L_l'\) on the left by \(p_l^+\).
The part on \(I-p_l^+\) has norm at most \(c_0/\sqrt\eta\) by the bound on \(S_l\).
For the other part, only \(p_i p_l^+L_l'\) enters the pairing, of norm at most \(c_0\sqrt{e_+}/\sqrt\delta\) by (2).
It follows that
\[
      |\langle D,R L'\rangle_2|
            \le c_0\big(\sqrt{e_+}+\sqrt{\delta/\eta}\big)e,
       \qquad
      \operatorname{Re}\langle D,W\rangle_2\ge e/4-o(1).             \tag{11}
\]
The choices after (9) ensure the second inequality for all sufficiently late terms.
Only the two left subgroup projections enter the small product estimate.

### Counting the cuts and removing the constraint

Fix \(0<\epsilon<1\) and put \(a=N_F(\epsilon)\).
In what follows \(c_1\) may depend also on \(\alpha,\eta,\delta\), already fixed.
Split \(F\) at \(\epsilon\) in the formula for \(W\) to write \(W=W_0+W_1\) with
\[
      \|W_0\|\le c_1\epsilon,\qquad
      \operatorname{rk}W_1\le a,\qquad \|W_1\|\le c_1 .
\]
The last bound follows from \(W=D+RL'\).
By (11), \(e/4\le c_1\epsilon e+c_1 a+o(1)\).
For sufficiently small \(\epsilon\) this gives
\[
     e\le c_1 a+o(1),\qquad
     \|LQ\|_2^2\le c_1(\epsilon^2\mathrm t Q+a)+o(1),
     \quad L=\sum_i (I-p_i)T_i,                                   \tag{12}
\]
for every input projection \(Q\) over \(M_K\).
Indeed \(L'=W_0+W_1-D+(I-R)L'\), and the last three terms together have bounded norm and rank at most \(a+e\) since the last two have range in \(P\).
Also \(\|L-L'\|_2\le h M\sqrt{\mathrm t q_0}=o(1)\).
All errors in (12) are uniform in \(Q\).

If \(\lambda\ge1/\delta\), then \(\widehat A_i<I\) only where \(M_i>\lambda\), inside \(p_i\).
This gives \(\alpha=\rho(\widehat A)\le e\), impossible by (12) for all sufficiently late terms once \(a\) is sufficiently small.
Thus we may assume \(\lambda<1/\delta\).

Set \(U_i=A_i T_i\).
The shared coefficients of the \(U_i\) agree by (5) and right multiplication by \(B^{1/2}\).
Define a single trace Hilbert space matrix \(U\) with restriction \(U_i\) on \(\Omega_i\), zero elsewhere.
Since right multiplication by \(Q\) preserves the coefficient subspace of each \(xK\), the restrictions of \(UQ\) are \(U_i Q\).
With \(\rho_Q=\mathrm t(Q(I-B))\), (7) gives
\[
  \|UQ\|_2^2\le\sum_i\|U_iQ\|_2^2\le\rho_Q,\qquad
  \operatorname{Re}\langle UQ,LQ\rangle_2
    =\rho_Q-\sum_i\operatorname{Re}\langle U_iQ,p_i T_i Q\rangle_2 .
\]
Indeed \((I-p_i)T_iQ\) is supported on \(\Omega_i\), and the pairing with its full counterpart \(T_i Q\) sums to \(\rho_Q\) by the exact right identity in (7).
In the subtracted terms we may replace \(A_i\) by \(\widehat A_i\) at total cost \(o(1)\) by (7) and the bound \(M\).
The matrix \(\widehat A_i\) commutes with \(p_i\), so the new sum is at most
\[
       \sum_i \mathrm t(p_i\widehat A_i M_i)\le(1+\lambda)e.
\]
Here we used \(Q\le I\), the left expectation, and \(s/(1+(s-\lambda)_+)\le1+\lambda\) for \(s\ge0\).
It follows by Cauchy–Schwarz and (12) that
\[
        \rho_Q\le 2(1+\lambda)e+\|LQ\|_2^2+o(1)
                  \le c_1(\epsilon^2\mathrm t Q+a)+o(1).            \tag{13}
\]
For \(Q=I\), (6) and (7) give
\[
         \rho(\widehat A)\le\sum_i\mathrm t(\widehat A_i M_i)
                            =\rho_I+o(1).
\]
Take \(\epsilon\) sufficiently small and then restrict \(a\) below a sufficiently small fixed positive bound.
Thus \(\rho(\widehat A)<\alpha\) eventually, so \(\lambda=0\).
For \(q=\mathbf1_{[0,1/2)}(B)\) we have \(\rho_q\ge\mathrm t q/2\), whence \(\mathrm t q\le c_1 a+o(1)\) by (13) with \(\epsilon\) small enough.
All choices of constants are independent of \(X\).

For each \(i\) the matrix
\[
         (I-p_i) Z_i B^{1/2}(I-q_0)B^{-1/2}(I-q)
               = L_i' B^{-1/2}(I-q)
\]
has norm at most \(c_1\).
It differs from \(Z_i\) by rank at most \(\mathrm t p_i+\mathrm t q_0+\mathrm t q\), by successively restoring the three cuts.
Thus \(\sum_i N_{Z_i}(c_1)\le c_1 a+o(1)\) by [C1867](../claims/Yin_C_A1867_v1.md#logarithms-and-singular-values).
For \(a>0\) take one sufficiently late term and increase the constant.
When \(a\) is at or above the fixed bound, keep the original splitting and use the trivial count \(hn\).
Applying this to \(\epsilon X_i/r\) and undoing the scaling proves (1) for polynomial data of positive count.

### Vanishing counts and measure limits

The [passage to measure closures in C2516](../claims/Yin_C_A2516_v1.md#passage-to-the-measure-closures) applies unchanged, including its zero-count argument for polynomial inputs.
In detail, if \(N_F(r)=0\), use the bounded cuts of [C2161 (5)](../claims/Yin_C_A2161_v1.md#bounded-pieces-of-measure-limits) with a common right cut of arbitrarily small trace.
By (2) the sum on the small left ranges has a bounded left inverse.
Since \(F\) is bounded, subtraction of the bounded compressions and application of this inverse give boundedness of each summand off the common right cut.
These right cut summands are supported on their respective sets by C2161.
Letting the cost tend to zero shows \(F\) is supported on the union by trace Hilbert convergence.
Divide each coefficient of \(F\) equally among the sets containing it.
The resulting norm bound is \((2\sqrt d+(h-1)b)r\) by C2159 (1) and the individual coset restrictions \(Y\mapsto xE_K(x^{-1}Y)\).
Off the common right cut, all changes occur on shared cosets and add to zero there.
They retain this form in the measure limit by [C2159 (2)](../claims/Yin_C_A2159_v1.md#bounds-on-the-given-support) with trivial first subgroup on a finite union of left \(K\)-cosets, as in C2516.
This uses no restriction on the stabilizers of those cosets.

For \(N_F(r)>0\) take polynomial approximants \(X_i'\) with \(\sum_i N_{X_i-X_i'}(r/h)\le N_F(r)\).
The count of their sum at \(2r\) is at most \(2 N_F(r)\) by the rank comparison of C1867.
Split at \(2r\) and restore the individual approximation errors.
This proves (1) with \(2C+1\) in place of the polynomial constant \(C\), preserving the allowed changes.

## Scope for the inverse problem

Use [C2164](../claims/Yin_C_A2164_v1.md#bounded-pieces-and-finitely-many-remaining-cosets) with the notation \(A=\sum_i a_i A_i\) there.
If \(A^\dagger=T_0+E\) with \(T_0\) in the indicated measure closure, apply (1) to \(X_i=a_i A_i T_0\), \(H_i=a_i H a_i^{-1}\), \(\Omega_i=a_i\Omega\).
The three graph conditions of [C2161](../claims/Yin_C_A2161_v1.md#statement) give the required hypotheses for this finite list, with common bounds obtained by taking maxima.
In particular a shared \(xK\) corresponds to the common neighbor \(Kx^{-1}\) of the vertices \(H a_i^{-1}\).
Since \(F=AA^\dagger-AE\), for \(r>1\) we have \(N_F(r)\le N_E((r-1)/\max(1,\|A\|))\).
Thus an error with integrable positive logarithm gives a majorant integrable against \(dr/r\) at infinity for the counts of the chosen summands at each level, also for the abelian alternative with infinite stabilizers.
This supplies neither a single allocation independent of the level nor the approximation for arbitrary relative inverses.
The bounds here retain the dependence on the graph constants and on \(j\).

The argument uses the earlier [search and scope in C2516](../claims/Yin_C_A2516_v1.md#scope-of-the-comparison) and its project inputs.
The finite-dimensional operator scaling settings in [Gur04](../audits/literature/Gur04/Yin_U002.md#gur04-u002) and [AZGL+18](../audits/literature/AZGL+18/readme.md) do not supply the constrained minimization over shared coefficients used here.
All required minimization estimates were derived above.
