---
author: Yin
---

# Sharp marked ranks after changing the two kernel equations in the long centered chain

<a id="statement"></a>
## The original letters and weights

Use the [longer chain and the row weights](Yin_C_F0821_v1.md#statement) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The twenty-five independent real symmetric letters have zero diagonals and independent strict upper entries \(a(M-p)\), with \(M\) Bernoulli of probability \(p=p_n\asymp(\log n)/n\) and \(a=(np(1-p))^{-1/2}\).
Allow every coupling across sizes.
Keep \(X=W_1\), \(Y=\sum_{j=1}^{24}W_j-24W_{25}\) and \(Z=W_3-W_4\).
With \(E\) inserting the first channel of \(A\), the model is
\[
 \Gamma=\operatorname{col}_{i=1}^4(W_{2i-1}-W_{2i}),\qquad
 A=\begin{pmatrix}0&\Gamma^*\\ \Gamma&I_4\end{pmatrix},\qquad
 Q=\begin{pmatrix}
 A&EX&0&0\\ 0&I&Y&0\\ 0&0&I&Z\\ 0&0&0&I
 \end{pmatrix}.
\]
Take \(B=\operatorname{col}_{i=10}^{17}W_i\), \(C=[W_{18}\ \cdots\ W_{25}]\), \(S_t=\operatorname{diag}(I_5,t^{-1/2}I_3)\), \(R_t=W_9-C(S_tQ)^\dagger S_t B\).
The conclusions below include the original weight \(t=1\).

Consider [the two changes of the kernel equations](Yin_C_F0660_v1.md#statement), allowing arbitrary fixed outer orders, both shears, and the prescribed freedom of basis.
For each single mark the minimum possible rank of the full physical coefficient exceeds the rank of the strict middle coefficient by exactly one, three or four, as given [below](#ranks).
The minima for universal identities persist for fixed schemes on the entire Bernoulli support.
In fact any fixed scheme below its minimum fails with probability at least an inverse power of \(n\).
For the first eight marks at \(p=7\log n/(64n)\), even the probability of satisfying the dimension condition under (R) tends to zero.

These arguments were obtained by a development agent for Yin on 27 December 2026 UTC.
The rank bounds concern the fixed middle pencil in the stated test.
They leave open the [scalar cancellation](Yin_C_F0822_v1.md#single) needed at a specified exceptional weight.

<a id="argument"></a>
<a id="ranks"></a>
## The exact coefficient ranks for two changes of the kernel equations

The universal rank bounds use only the algebraic identities.
Use the [two changes (1) and the physical pencil (2)](Yin_C_F0660_v1.md#statement) for \(R_t\).
Use the [kernel columns and solution maps](Yin_C_F0821_v1.md#reference) of the row weight argument.
Multiplying the middle denominator equations back by \(S_t^{-1}\) restores \(M_z\) and takes the embedded left kernel columns to \(JL_t\), with \(J\) inserting all denominator outputs.
Indeed the original weighted left kernel is \(S_t^{-1}L_1\) and \(S_t^{-2}L_1=L_t\).
The right kernel is unchanged.
These invertible channel changes preserve every marked rank and the two-shear identity after changing coordinates in it.

Denote the mark by \(j\), the rank of the coefficient of \(W_j\) in \(M_z\) by \(r_j\), and the corresponding rank in the entire physical pencil by \(h_j\).
Ranks are over \(\mathbb C(z)\).
The [strictness argument](Yin_C_F0804_v1.md#statement) gives just one nonconstant middle type.
Thus (R) would require \(h_j=r_j\).
Among the representations satisfying the dimension and shear identities for every finite Hermitian tuple, the following minima hold **separately** for each mark.

| Mark | \(r_j\) | Minimum \(h_j\) |
| --- | ---: | ---: |
| \(1,2,5,6,7,8\) | 3 | 6 |
| \(3,4\) | 4 | 8 |
| \(15,24\) | 1 | 2 |
| \(9,\ldots,25\) except \(15,24\) | 2 | 3 |

Indeed the first eight coefficients have the two slots from their difference and one from \(Y\), with a further independent slot from \(Z\) on \(3,4\).
The \(X\) slot shares the first row of \(A\).
The remaining coefficients have the \(Y\) slot and one output row or column entry, sharing the \(Y\) row at \(15\) or its column at \(24\).

### Attaining the ranks

Write \(\Delta_i=W_{2i-1}-W_{2i}\), \(1\le i\le4\), and write \(E\) for insertion in the first channel of \(A\).
Use a square pencil \(N\) whose kernel and adjoint kernel both consist of \((u,0)\) for \(u\in\ker\Gamma\).
For \(j\ge9\) take \(N=A\).
For a mark in pair \(i\) take, with \(\Gamma'\) the stack omitting that pair,
\[
                 N=\begin{pmatrix}
                    \Delta_i&-\mathrm i(\Gamma')^*\\
                    \Gamma'&I_3
                   \end{pmatrix}.
\]
The Schur complement \(\Delta_i+\mathrm i(\Gamma')^*\Gamma'\) and its adjoint have the required kernel by the imaginary part of the quadratic form.
At the free tuple both are bounded below by the [free Gram estimate](Yin_C_F0740_v1.md#pencil) as follows.
Otherwise a sequence of unit vectors with images tending to zero would by the same imaginary part have \(\Gamma'\)-images tending to zero, then also \(\Delta_i\)-images tending to zero, contrary to the free lower bound for \(\Gamma\).
Thus the free evaluations are invertible.

Use \(N_R=N\), and append to \(N\) in \(N_L\) the equations \(a'=X'u\), \(b'=Ya'\), reading \(u\) from the first channel.
Take \(X'=W_2\) for \(j=1\) and \(X'=W_1\) otherwise.
Then \(X'u=Xu\) on the kernel.
Take \(F_L\) to insert
\[
                        (Eu,-t a',t b',-t Z b')
\]
in the denominator outputs, \(F_R\) to read the first denominator input in the first channel of \(N_R\) with all other channels zero, and \(F_{RL}=0\).
These give the two embedded bases with zero shears, using any measurable common basis of \(\ker\Gamma\).
The extra ranks are at most one from \(Y\), two from the two copies of \(N\) for the first eight marks, and one from \(Z\) at \(3,4\).
The lower bounds below prove equality.

<a id="degree"></a>
### A degree bound that allows arbitrary basis choices

Along a line \(W_j(x)=W_j(0)+x vv^*\) with real parameter \(x\), suppose the identities hold at finitely many test points with common nullity \(k\).
Border the physical pencil by a constant column group of width \(k\) supported on the \(N_L\) rows and a constant row group of height \(k\) supported on the \(N_R\) columns, with zero corner.
Thus use
\[
      \begin{pmatrix}
       N_L &0&0&U_b\\
       -F_L&M_z&0&0\\
       F_{RL}&-F_R&N_R&0\\
       0&0&V_b^*&0
      \end{pmatrix}.
\]
Choose the two lists \(U_b,V_b\) transverse at every test point by intersecting the finitely many nonempty determinant open sets.
By the [border elimination](Yin_C_F0660_v1.md#shearproof) the determinant at each such point is
\[
                    c(x)\det(R_t(x)-z),\qquad c(x)\ne0,
\]
with \(c(x)\) independent of the level.
In fact the eliminated factors use only the two outer pencils and the constant lists.
In the homogeneous first and last equations transversality forces the extra unknown to vanish, puts the first unknown in the prescribed kernel, and fixes the last original unknown on a complement of the other kernel.
The two shears have determinant one, and all kernel basis changes are level independent.

As a rational function of the level this determinant is polynomial in \(x\) of degree at most \(h_j\), since the coefficient of \(x\) has rank \(h_j\).
There is an extra saving when the two outer nullities at \(x=0\) are at least \(k+1\).
One can choose a nonzero left null row of \(N_L(0)\) annihilating the added column list and a nonzero right null column of \(N_R(0)\) killed by the added row list.
Use these in constant row and column bases.
The resulting row and column vanish at zero, and their intersection is identically zero by triangularity.
Thus the determinant is divisible by \(x^2\).
Use this saving only for nonzero test points.

After any such division take the Laurent coefficients at infinity at powers \(z^m,z^{m-1}\), with \(m\) the output size at the test points.
The negative ratio of the second to the first equals \(T(x)=\operatorname{Tr} R_t(x)\), and the first coefficient is nonzero at every point.
Hence the trace data admit a rational interpolant of degree at most \(h_j\), or \(h_j-2\) with the saving, taking the larger of numerator and denominator degrees.
This argument permits arbitrary rational level dependence in the off-diagonal coefficients and no regularity in the choice of bases along the line.
A reduced rational trace of degree \(D\) rules out any bound below \(D\) already on \(2D\) distinct regular samples, by cross multiplication.

<a id="lines"></a>
### Two-dimensional tests

The following computation uses real symmetric letters of size two.
Let \(u=e_1\), \(P=e_2e_2^{\mathsf T}\), and \(J_2=e_1e_2^{\mathsf T}+e_2e_1^{\mathsf T}\).
The kernel of \(\Gamma\) will be spanned by \(u\) at each test point.
Write \(B_A,C_A\) for the first five slots indexed by \(0,\ldots,4\), then use subscripts \(6,7,8\) for the last three.
Define
\[
\begin{aligned}
 h&=Xu,& G&=B_7-ZB_8,& b&=u^*E^*B_A-h^*B_6,\\
 d_0&=C_6-C_A A^\dagger E X,& e&=C_7,& f&=C_8-C_7Z,\\
 D_0&=W_9-C_A A^\dagger B_A-d_0 B_6-e B_7-f B_8,\\
 g&=1+t\|h\|^2+t h^*Y(I+Z^2)Yh.
\end{aligned}
\]
The reference solution on \(B\) has last components \(B_6-YG,G,B_8\) and first block \(A^\dagger(B_A-EX(B_6-YG))\).
On \(L_t\) the last components are \(t(-h-Y(I+Z^2)Yh),t(I+Z^2)Yh,-t ZYh\), and \(A^\dagger E u=0\).
Using \(L_1^*B=b+h^*YG\) in the formula for \(T_t\) gives
\[
 R_t=D_0+d_0YG+
       \frac{t}{g}\big(-d_0 h+(e-fZ)Yh-d_0Y(I+Z^2)Yh\big)
                    (b+h^*YG).                                       \tag{3}
\]

**First eight marks.**
Choose a pair index \(l\in\{3,4\}\) different from the marked pair.
At \(x=0\) set \(W_1=W_2=J_2\), the two letters of pair \(l\) equal to \(I\), and the other first eight letters zero.
Set \(B_A=E,\ C_A=E^*,\ C_6=J_2,\ C_8=(4I+3J_2)/24\), with remaining entries zero, including \(W_9\).
This gives \(Y(0)=0\).
Add \(xP\) to the mark.
For \(x\ne0\) exactly one difference is \(\pm xP\), so \(E^*A^\dagger E=-P/x^2\).
At zero the common kernel dimension increases from one to two.

Write \(Z=\eta xP\), \(\eta\in\{0,1,-1\}\), so \(\eta^2=1\) exactly on marks three and four.
Then \(h=e_2\) even if \(X\) varies, \(Y=xP\), \(b=u^*\), \(G=0\), \(u^*d_0 h=1\).
By (3),
\[
 g=1+t+t(x^2+\eta^2 x^4),\qquad
 T(x)=\frac1{x^2}
       -\frac{t}{g}\left(1+x^2+\eta^2 x^4+\frac{\eta x^2}{8}\right).
\]
There is a pole of order two at zero.
At a root of \(g\) the parenthesis equals \(-1/t+\eta x^2/8\), which is nonzero since for \(\eta\ne0\) the quadratic in \(x^2\) has negative discriminant.
Thus the reduced degree is \(4+2\eta^2\).
The saving of two proves the first two rank bounds.

**Remaining marks.**
Now set \(v=(1,1)^{\mathsf T}\) and use the following base tuple, listing blocks in their given order.
\[
\begin{aligned}
 (W_1,\ldots,W_8)&=(I,I,P,0,2I,2I,2I-3P/2,2I-3P/2),\qquad W_9=I,\\
 B_A&=\operatorname{col}(I,I,I,I,I),& (B_6,B_7,B_8)&=(0,P,I),\\
 C_A&=[I\ I\ 2I\ I\ I],& (C_6,C_7,C_8)&=(P,I,I).
\end{aligned}
\]
Add \(xvv^{\mathsf T}\) to the mark.
Here \(h=u\), \(Z=P\), \(Y=c x vv^{\mathsf T}\), with \(c=1\) except \(c=-24\) for mark twenty-five.
Thus \(g=1+t+3tc^2x^2\).
At zero \(G=d_0=0,\ b=u^*,\ w=(e-fZ)v=v\).
At least one of \(G,d_0\) stays zero on each line.
Equation (3) yields
\[
 gT=g\operatorname{Tr}D_0+
      t\big(-b d_0 u+cx b w-3c^2x^2 b d_0 v+c^2x^2v^*G w\big).          \tag{4}
\]
For clarity, the following table gives the coefficient of \(x^3\) divided by \(3tc^2\).
Lists within each row follow the mark order.

| Marks | Coefficient after division |
| --- | --- |
| \(9\) | \(2\) |
| \(10,\ldots,14\) | \(-1,-2,-3,-2,-2\) |
| \(15,16,17\) | \(0,-2/3,-5/3\) |
| \(18,\ldots,22\) | \(-1,-2,-1,-2,-2\) |
| \(23,24,25\) | \(-2,0,-2\) |

Indeed \(A^\dagger\) on channels \(0,2\) is the block matrix with rows \((-P,P)\) and \((P,I-P)\), and is the identity on the other channels.
Writing \(E_i\) for the channel insertions, the first five \(B\)-changes give \(-v^* C_A A^\dagger E_i v\).
For \(16,17\) the slopes of \(\operatorname{Tr}D_0\) are \(-2,-1\) and \(v^*G w=4x,-2x\), respectively.
For \(18,\ldots,23\), \(A^\dagger B_A=\operatorname{col}(0,I,I,I,I)\) and \(d_0=xv r^*\) with \(r=e_2,0,-e_2,0,0,v\), respectively.
Subtract \(r^*v\) from the slopes \(0,-2,-2,-2,-2,0\).
For the remaining marks \(9,15,24,25\) only the slopes of \(\operatorname{Tr} D_0\) contribute.

At the two imaginary roots of \(g\), (4) has nonzero values.
For \(16,17\) they are \(-(4+t)x/3,(2+5t)x/3\), respectively.
For \(18,\ldots,23\) they equal \(x(t(1-r^*u)+(1+t)r^*v)\), nonzero for every listed \(r\).
Otherwise they are \(tcx b w\) with \(b w\) real affine and equal to one at zero.
Thus the degree of the reduced trace is three except at \(15,24\), where it is two.
This proves the remaining bounds.

<a id="support"></a>
## Which restrictions to the random samples remain possible

Fix the two outer pencils and all physical coefficients as in the [size-indicator variant](Yin_C_F0660_v1.md#indicator).
Assume their stated free injectivity.
If a marked rank is below the minimum in the table, then for all large \(n\) the probability of failure of the dimension or shear identities is at least \(n^{-C}\) for some finite \(C\) depending on the scheme and degree bounds.
We prove this even if the dimension bound on the shear images is removed.
Together with the explicit constructions this gives the same minima when the identities are required only on the entire support of the given laws at all sufficiently large sizes.

### Realizing the test points on normalized block indicators

Set \(b_0=127\) and use two blocks of \(b_0\) vertices each.
In the appropriate [two-dimensional test](#lines) denote the letters by \(T_i(x)\) for \(1\le i\le25\).
Use \(x=j'/24\), \(1\le j'\le12\), and also \(x=0\).
For each letter choose its success graph on these two blocks with degree matrix \(48T_i(x)\).
This means that from each vertex of block \(a_1\) the degree into block \(a_2\) is the corresponding entry.
All entries are integers between zero and \(120\), with even diagonal entries.
Use unions of cyclic steps and their negatives inside each block and disjoint cyclic matchings between blocks.
The normalized block indicators span a reducing space on which these adjacency matrices act by the indicated degree matrices.

Use one pair of letters with equal degree matrices \(48I\), namely pair \(l\) chosen above for the first eight marks or pair one in the other test.
For this pair use common steps \(3,\ldots,25\) and their negatives and add steps \(\pm1\) in one graph and \(\pm2\) in the other.
Their difference is invertible on the orthogonal complement of the two indicators.
Indeed equality of the cosine eigenvalues at a frequency \(r\) would require \(r\equiv\pm2r\pmod{127}\), hence \(r=0\) modulo \(127\).
In a second configuration add the complete bipartite graph between the two blocks to the first of this pair.
This changes only the two-dimensional restriction and makes the difference invertible there as well.
Call these the original and modified configurations at \(x\).

### Ensuring that the auxiliary kernels lie in the same reducing space

We use a fixed number \(M\) of copies of the two blocks, a total of \(m_0=254M\) sites.
Prescribe zero success edges between copies and from these sites to the remaining sites called the padding.
The padding itself keeps its original random law.
Centering produces a common dense term, so a restriction to the two normalized indicators alone would generally give incorrect equations.

First choose \(M\) large enough for \(M/4+2\max(q_L,q_R)<M\), where \(q_L,q_R\) are the orders of the two outer pencils.
We also choose it large enough for a comparison graph tuple on the \(m_0\) sites with the following property.
If \(A_i'\) are its adjacency matrices, the nullities of both outer pencils at \(a(A_i'+pI)\) are at most \(M/4\) for every sufficiently large \(n\).
To see existence, first use the [weak singular limit](Yin_C_F0477_v1.md#arrays) at sizes \(254M\) tending to infinity.
Free injectivity gives nullities \(o(M)\) almost surely for the centered letters.
Removing the common rank-one subtraction in each letter changes each nullity by at most the order of its pencil, since all the perturbations have the same site matrix.
Fix one sufficiently large size and a sample there meeting the bounds after this removal.
For each pencil a witnessing minor is then a nonzero polynomial in the two independent scalars \(a,p\).
It remains nonzero eventually at the actual \(a_n,p_n\).
Indeed factor out the lowest power of \(p\) and use the lowest nonzero power of \(a\) at \(p=0\), since \(p_n=o(a_n^K)\) for each fixed \(K>0\).

For each fixed padding suppose all the required identities hold on the following finite list.

1. Use the comparison tuple with zero edges to the padding.
2. At each test value use \(M\) copies of the modified configuration there.
3. At each test value use the original configuration on the first copy and the modified configuration at zero on every other copy.

For either outer pencil let \(d_{\rm pad}\) be its nullity on the padding with the common rank-one subtraction removed, and let \(k_{\rm pad}\) be the kernel dimension of the padding stack of differences.
The first configuration implies
\[
             d_{\rm pad}\ge k_{\rm pad}-M/4-\max(q_L,q_R).
\]
In fact the total true nullity is at least \(k_{\rm pad}\), and restoring the common subtraction costs at most the pencil order.
If at any test value that outer pencil had nonzero nullity on the orthogonal complement of the two indicators inside a copy, the same would hold in the modified configuration.
Then the second configuration would have outer nullity at least \(d_{\rm pad}+M-\max(q_L,q_R)>k_{\rm pad}\), whereas all its copies have injective stacks.
This contradiction proves the assertion for both outer pencils, hence also for the adjoint of the second.

In the third configuration take the common site space consisting of the two indicators of the first copy and **all** other sites.
Every letter reduces this space, including after centering.
All four kernel lists are supported there, by the preceding argument and the invertible difference on the discarded space.
On restricting the smaller bordered determinants to this space, the two sides still agree.
Indeed the shears have determinant one on the full system, and the two smaller determinants have the identical complementary factor \(\det M_z^\perp\), nonzero over the level field since \(Q^\perp\) is invertible.
The affine maps before multiplication by the kernel bases preserve the decomposition.
No invariance of the shears themselves is needed.

On the retained space only the marked letter varies, by a rank-one line in \(x\).
The common nullity at the positive test points is \(k_{\rm pad}+1\), increasing at zero by one in the first test.
Consequently the [degree bound](#degree) applies to the restricted trace, including the saving at zero.
Here the determinant agreement just proved replaces use of any restricted shear identity.

### Stability of the finite interpolation test

We show that with probability tending to one over the padding these restricted traces cannot admit the interpolant just obtained if \(h_j\) is below the minimum.
The [inverse bounds](Yin_C_F0826_v1.md#inverse) are used here to leave the entire padding random.

For comparison only, make the letters on the retained space block diagonal between the first two indicators and everything else, putting \(48aT_i(x)\) on the first two indicators and leaving the other principal block unchanged.
The differences, \(Y\) and \(Z\) do not change, since the correction is identical in each letter.
Its rank is bounded and its norm is \(O(ap\sqrt n)=n^{-1/2+o(1)}\), since it removes the common centering entries touching two fixed-size blocks, including the diagonal correction there.

On the padding alone the letter norms are bounded and \(\|A^\dagger\|\le n^{o(1)}\) with probability tending to one in the sense of every fixed positive power bound.
Indeed the normalization differs from that at size \(n-m_0\) with the same probability by the factor \(\sqrt{(n-m_0)/n}\) and the differences scale together.
Use the block formula for \(A^\dagger\) in [the moment argument](Yin_C_F0826_v1.md#tests).
The fixed modified copies add bounded letter norms and inverse bounds polynomial in \(1/a\) for their stacks of differences.
The dense terms between fixed copies and the padding have norm \(O(ap\sqrt n)\).
The same estimates hold for the two indicators at the positive test points, where the difference stack has a fixed one-dimensional kernel.
Thus all letters in the comparison and original restrictions have bounded norms on these events and the common \(A^\dagger\) has norm \(n^{o(1)}\).

Use the same orthonormal kernel basis of \(\Gamma\) in both evaluations.
In the formulas for \(T_0,T_t,R_t\) in [the moment argument](Yin_C_F0826_v1.md#tests) the changing factors differ by bounded rank and norm at most \(n^{-1/2+o(1)}\).
For \(V\) this follows by expanding its three products.
For \((I_k+tV^*V)^{-1}\) use the difference of the two Gram matrices between the two inverses of norm at most one.
The fixed factor \(A^\dagger\) costs \(n^{o(1)}\) in the products.
Thus the output difference has bounded rank and norm \(n^{-1/2+o(1)}\), and its **unnormalized trace** is bounded in modulus by the same order.
All these estimates hold simultaneously on the finite test set.
Equivalently one can take a sufficiently small fixed power bound on \(\|A^\dagger\|\) to get a trace error at most \(n^{-1/3}\) with probability tending to one.

Subtract the trace of the unchanged complementary output in the block diagonal comparison, a scalar independent of \(x\).
This preserves the bound on interpolation degree.
Let \(D\) be the reduced trace degree in the corresponding two-dimensional test.
Use the first \(2D\) positive test points, which exist since \(D\le6\).
With trace data \(y(x)\) form the square matrix with rows
\[
       (1,x,\ldots,x^{D-1},\,y(x),xy(x),\ldots,x^{D-1}y(x)).
\]
An interpolant of degree below \(D\) makes it singular.
For the comparison traces \(y(x)=\operatorname{Tr} R_t((48aT_i(x))_i)\) its determinant is rational in \(a>0\), by the constant ranks in the displayed solution formulas.
At \(a=1/48\) it is nonzero by the reduced degree and cross multiplication.
Hence at the actual \(a_n\) its modulus is bounded below by an inverse power of \(\log n\) eventually, and all its entries are bounded by powers of \(\log n\).
The trace errors therefore preserve nonsingularity with probability tending to one.
This contradicts simultaneous validity on the finite list.

Each prescribed pattern on the \(m_0\) sites together with the absent edges to the padding has probability at least \(n^{-C'}\) for some fixed \(C'\).
Indeed there are only a fixed number of required successes and \(O(n)\) required failures.
The padding is independent of these prescriptions.
On a set of paddings of probability tending to one at least one of the finite patterns must fail, so integration gives the claimed inverse power lower bound.

<a id="first-eight"></a>
### The first eight marks on events of nonvanishing probability

For \(p=7\log n/(64n)\), condition on all letters except one marked letter among the first eight.
Let \(F\) be the sites with no success in any of the other seven among those eight.
Then \(|F|/n^{15/64}\rightarrow1\) in probability.
Indeed the one-site probability is \((1-p)^{7(n-1)}\), and the ratio of the two-site probability to its square is \((1-p)^{-7}\).
The second moment bound gives the claim.

With probability tending to one the true kernel dimension equals the number of sites with no success in all eight.
The [isolation and parity test](Yin_C_F0804_v1.md#parity) gives equality with the number of common mismatch isolates.
For each of the four pairs the expected number of successful incidences on these isolates is \(O(n^{1/8} n p^2)=o(1)\) by the same conditional calculation there.
Also with probability tending to one the marked letter has no success internal to \(F\), by the conditional union bound on the typical sizes.

The number of sites of \(F\) with no marked edge to its complement has conditional law
\[
             \operatorname{Bin}(|F|,(1-p)^{n-|F|}).
\]
Only the exterior edges enter this count and they are disjoint between sites.
On the typical sizes its mean and variance are comparable to \(n^{1/8}\), so every atom is \(O(n^{-1/16})\).
For example Fourier inversion bounds each atom for parameters \(m,\beta\) by the average of \(\exp(-2m\beta(1-\beta)\sin^2(\theta/2))\) on \([-\pi,\pi]\), giving this bound.
Under (R) both outer marked coefficients must vanish, since their ranks add to the middle rank as a lower bound by triangularity.
Thus the prescribed outer nullity is known before revealing the mark.
It agrees with the actual nullity with probability tending to zero, even allowing a list of \(o(n^{1/16})\) guesses measurable before that revelation.

For the other marks the inverse power lower bound on failure may be summable.
It leaves open the use of (R) on events with summable complements, as well as the [different matching tests](Yin_C_F0660_v1.md#options), a change of the middle realization, and the actual almost sure spectral limit at \(t=1\).

## Current assessment

[Selected decision](#decision-rank-minima-reviewed)

## Assessment history

### Decision rank-minima-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:18 |
| status | open |
| reason | The exact rank values at all marks, their necessity on the whole Bernoulli support and quantitative failures await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp coefficient ranks](#statement) | Minima for each mark in the two changes at the fixed middle pencil, on every tuple and on the whole Bernoulli support. |
| argument | [Upper bounds](#argument) | Construction of the two outer pencils at each mark. |
| argument | [Lower bounds](#degree) | Degree of a restricted trace and the double zero at a change of rank. |
| argument | [Small tuples](#lines) | Interpolants and the two families of test points. |
| argument | [Bernoulli support](#support) | Regular graphs, random padding and a polynomial lower probability for failure. |
| argument | [Probable failure](#first-eight) | First eight marks and matching the random kernel dimension at the stated probability. |
| dependency | [longer chain and the row weights](Yin_C_F0821_v1.md#statement) | Input laws, weighted chain and normalization. |
| support | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention at singular sizes. |
| dependency | [two changes (1) and the physical pencil (2)](Yin_C_F0660_v1.md#statement) | Admissible shears, kernel dimensions and rank condition. |
| support | [scalar cancellation](Yin_C_F0822_v1.md#single) | Boundary of the unresolved weak limit. |
| dependency | [kernel columns and solution maps](Yin_C_F0821_v1.md#reference) | Embedded bases and formula for the weighted solution. |
| dependency | [strictness argument](Yin_C_F0804_v1.md#statement) | Single nonconstant middle type. |
| dependency | [free Gram estimate](Yin_C_F0740_v1.md#pencil) | Free lower bound for the difference stack. |
| dependency | [border elimination](Yin_C_F0660_v1.md#shearproof) | Transversality, level-independent factors and determinant preservation. |
| dependency | [size-indicator variant](Yin_C_F0660_v1.md#indicator) | Restriction to events and fixed coefficients. |
| dependency | [weak singular limit](Yin_C_F0477_v1.md#arrays) | Comparison configuration of large fixed size. |
| dependency | [inverse bounds](Yin_C_F0826_v1.md#inverse) | Subpower estimate on the random padding. |
| dependency | [the moment argument](Yin_C_F0826_v1.md#tests) | Range and projection formulas used to bound the trace perturbation. |
| dependency | [isolation and parity test](Yin_C_F0804_v1.md#parity) | Actual kernel count up to a probability tending to zero. |
| support | [different matching tests](Yin_C_F0660_v1.md#options) | Scope of the rank obstruction. |

### Decision rank-minima-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:25 |
| status | proved |
| reason | Independent review verifies the marked ranks and attaining pencils, the double zero in the interpolation test, all numerical lines and the reduction to positive-probability Bernoulli patterns. The lower bound at the last seventeen marks need not be nonsummable. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sharp coefficient ranks](#statement) | Minima for each mark in the two changes at the fixed middle pencil, on every tuple and on the whole Bernoulli support. |
| argument | [Upper bounds](#argument) | Construction of the two outer pencils at each mark. |
| argument | [Lower bounds](#degree) | Degree of a restricted trace and the double zero at a change of rank. |
| argument | [Small tuples](#lines) | Interpolants and the two families of test points. |
| argument | [Bernoulli support](#support) | Regular graphs, random padding and a polynomial lower probability for failure. |
| argument | [Probable failure](#first-eight) | First eight marks and matching the random kernel dimension at the stated probability. |
| dependency | [longer chain and the row weights](Yin_C_F0821_v1.md#statement) | Input laws, weighted chain and normalization. |
| support | [F0012](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention at singular sizes. |
| dependency | [two changes (1) and the physical pencil (2)](Yin_C_F0660_v1.md#statement) | Admissible shears, kernel dimensions and rank condition. |
| support | [scalar cancellation](Yin_C_F0822_v1.md#single) | Boundary of the unresolved weak limit. |
| dependency | [kernel columns and solution maps](Yin_C_F0821_v1.md#reference) | Embedded bases and formula for the weighted solution. |
| dependency | [strictness argument](Yin_C_F0804_v1.md#statement) | Single nonconstant middle type. |
| dependency | [free Gram estimate](Yin_C_F0740_v1.md#pencil) | Free lower bound for the difference stack. |
| dependency | [border elimination](Yin_C_F0660_v1.md#shearproof) | Transversality, level-independent factors and determinant preservation. |
| dependency | [size-indicator variant](Yin_C_F0660_v1.md#indicator) | Restriction to events and fixed coefficients. |
| dependency | [weak singular limit](Yin_C_F0477_v1.md#arrays) | Comparison configuration of large fixed size. |
| dependency | [inverse bounds](Yin_C_F0826_v1.md#inverse) | Subpower estimate on the random padding. |
| dependency | [the moment argument](Yin_C_F0826_v1.md#tests) | Range and projection formulas used to bound the trace perturbation. |
| dependency | [isolation and parity test](Yin_C_F0804_v1.md#parity) | Actual kernel count up to a probability tending to zero. |
| support | [different matching tests](Yin_C_F0660_v1.md#options) | Scope of the rank obstruction. |
| review | [Independent review](../audits/reviews/Yin_R_F0833_v1.md#finding) | Independent review of the minimum marked ranks, interpolation degrees and Bernoulli support obstructions. |
