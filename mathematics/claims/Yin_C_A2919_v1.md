---
author: Yin
---

# Two translates recover both log volumes and three force a deficit

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) on 1 January 2027 UTC, agent-S proposed a test of the common finite input space needed in one approach to the volume comparison.
The construction preserves the original omitted logarithm through polynomial measurements of a single integral matrix and its translates.
The first bound used a free tree on pairs and gave a fixed deficit with a long list.
I used the orientation on single vertices and an integral of variances to obtain a strict deficit from three translates and order \(1/n\) for the residual excess with \(n\) translates.
I also constructed simultaneous approximation for any two translates.
The comparison retains every off-diagonal entry of the compressed Gram matrices.

In [Ope26k, 9 December 2026, §B1, pp. 27–28](../literature/pdf/Ope26k.pdf#page=27), the calculation for one point at the origin gives the log volume per row of an ordinary full-row-rank array, multiplied by the local scale.
For an array of columns with positive Gram matrix \(D\), apply the calculation to its adjoint.
At scale one the loss in twice the log volume per column is \(-\log\det(D)/\dim D\).
[Proposition B.4, p. 30](../literature/pdf/Ope26k.pdf#page=30) compares presentations on common output spaces under its normalization.
The proposed transfer would first realize the separate regular volumes on a common finite input subspace, then compare the presentations there.
The first step already has a quantitative obstruction.
Only the elementary log volume formula is used below.
Neither that transfer nor a statement about regular traces is attributed to the preprint.

## Statement

### A single integral matrix

Let \(T\in M_k(\mathbb ZG)\) for any discrete group and put \(L=2\cdot 2^{\lceil\log_2\max(1,\|T\|_{\ell^1})\rceil}\), using the sum over all entries and labels.
Use left convolution and write \(\mathrm t\) for the group trace summed on matrix diagonals.
Let \(\mathcal P_G(T)\) be the integral of the logarithm on the strictly positive singular values omitting the kernel.
Set \(A=T^*T/L^2\), so \(0\le A\le I/4\).
Use \(H=G\times\mathbb F(a,b)\).
The two free generators commute with the original coefficients.
Put
\[
 a_j=b^jab^{-j},\qquad
 U_j=\begin{pmatrix}0&a_j^{-1}\\a_j&0\end{pmatrix},
 \qquad q_j=(I+U_j)/2,\qquad j\ge0,
\]
acting on the two copies with scalar entries on the \(k\) coordinates.
Take
\[
 B_j=(T+L I)+(T-L I)U_j=b^j B_0 b^{-j},
 \qquad X_j=B_j^*B_j/(4L^2)=I-q_j(I-A).
\]
In products with \(U_j\) or \(q_j\) the original matrices act on both copies.
Traces of functions of \(A\) or \(Z\) alone use the original \(k\) coordinates.
The operator \(B_0 b^{-j}\) applies a left group translation before \(B_0\).
Its Gram matrix is \(B_j^*B_j\), since left multiplication of the output by \(b^j\) is unitary.
The relative inverse of \(B_j\) is the corresponding conjugate of the relative inverse of \(B_0\).
The matrix size is \(2k\) and the coefficient sum is at most \(4(\|T\|_{\ell^1}+kL)\), independently of the number and length of the translations.
The group remains torsion-free when \(G\) is torsion-free.

For each even integer \(m\ge2\) take the finite group-ring matrices
\[
 Z=(I-A)-(I-A)^m,\qquad
 C_j=X_j+(I-X_j)^m=I-q_j Z,\qquad h(x)=-\log(1-x).
\]
Thus \(0\le Z\le(1-1/m)I\), by maximizing \(u-u^m\) on \([0,1]\).
In particular \(C_j\) is the Gram matrix of the dyadic group-ring column block
\[
        \begin{pmatrix} B_j/(2L) \\ (I-X_j)^{m/2}\end{pmatrix}.
\]
The polynomial is an auxiliary measurement, with no bound assumed on its coefficient sum as \(m\) increases.
It fills the kernel exactly at each step.
For \(\nu=\mathrm t\mathbf1_{\{0\}}(A)\), monotone convergence gives
\[
 S_m:=\frac{\mathrm t h(Z)}{2k}
 \ \uparrow\ (1-\nu/k)\log L-\mathcal P_G(T)/k.                    \tag{1}
\]
Indeed \(A+(I-A)^m\) stays one on the kernel and decreases to \(A\) on its complement.
For injective inputs the same calculations hold using only \(C_j=(X_j+\delta I)/(1+\delta)\), with \(Z=(I-A)/(1+\delta)\) and \(\delta\downarrow0\).
For this last regularization on singular inputs the separate loss includes the additional kernel term \(\nu\log((1+\delta)/\delta)/(2k)\).

### Finite selections

Allow \(d\) direct copies and the free product extension \(J=H*\mathbb F_2\) of [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
As in [C2874 (2)](Yin_C_A2874_v1.md#finite-selections), let \(P\) project onto any balanced finite selection of right translates of the columns of one admissible orthogonal word \(Q\) on \(2kd\ge5\) coordinates.
Balance requires the same positive number of distinct right translates in each input type.
Write \(D=\operatorname{Tr}P\) and suppress all direct copy symbols.
Allow all such positive integers \(d\).
The words on these \(2kd\) coordinates are products of permutations, signs, shifts by elements of \(J\) in individual coordinates and the orthogonal reflection \(I_4-\mathbf1\mathbf1^{\mathsf T}/2\) on any four coordinates.
Each column at the identity and all its right translates are in the Hilbert space of the left regular representation, with the input type recording its original coordinate among the \(2kd\) choices.
The selected vectors are orthonormal by unitarity.
For \(Y\) on the original \(2k\) coordinates the balance identity is
\[
 D^{-1}\operatorname{Tr}(PYP)=\mathrm t(Y)/(2k).
\]
Indeed right translations preserve the diagonal, and summing over types removes \(Q\) by traciality.
This applies to bounded group von Neumann algebra matrices, including spectral projections.
Here \(\operatorname{Tr}\) is the usual trace on the Hilbert space.

With logs of compressions taken on the range of \(P\), set
\[
 F_j(P)=D^{-1}\operatorname{Tr}h(Pq_j ZP),\qquad
 M_{m,n}=\sup_P\frac1n\sum_{j=0}^{n-1}F_j(P).
\]
The same subspace is used for every \(j\), with \(P\) allowed to depend on \(m,n\) and the whole list.
All sums indexed by \(j<n\) start at zero.
Each \(F_j(P)\) uses the full ordinary Gram matrix of the displayed dyadic block on the selection, namely the compression of \(C_j\).
In particular each cost is the negative ordinary log determinant of the compressed Gram matrix divided by \(D\).
The supremum varies the multiplicity, the word and the entire balanced selection.

### The deficit

Set
\[
       B_m=\frac{\mathrm t h(Z/2)}k,\qquad
       \rho_n=\frac{2\sqrt{n-1}}n .
\]
Then \(0\le B_m\le\min(S_m,\log 2)\).
For every \(j\) and every \(n\ge2\),
\[
 \sup_P F_j(P)=S_m,\qquad
 \boxed{\quad
     \frac2n(S_m-B_m)
      \ \le\ M_{m,n}-B_m\
      \le\ \min\left(\frac4n,1-\frac{1-\rho_n}3\right)(S_m-B_m).
       \quad}                                                         \tag{2}
\]
In fact the lower bound is obtained in the limit by choosing any two of the translates for simultaneous approximation of their separate suprema.
One column at the identity per type suffices for this approximation.
For \(n=2\) the separate and joint optima agree.
For every \(n\ge3\) and \(T\ne0\) the deficit \(S_m-M_{m,n}\) is strictly positive.
It measures the gap between the average of the separate suprema and the joint supremum.
At \(n=3\) already,
\[
  \frac{1-\rho_3}3(S_m-B_m)\le S_m-M_{m,3}\le\frac13(S_m-B_m).         \tag{3}
\]
The bounds in (2) also hold for the regularization with \(\delta>0\) above, defining \(S_m,B_m\) by its replacement for \(Z\).

Consequently bounding the three-translate deficit uniformly over even \(m\) at one input is equivalent to individual finiteness of its omitted logarithm.
A common bound depending only on \(k,\|T\|_{\ell^1}\) is equivalent to the corresponding lower bound in A0006, including the version with explicit bounds.
These equivalences use the displayed construction applied to each original input.
They hold in the torsion-free class.
The estimates also give joint boundedness for \(n\ge\max(2,\lceil\log m\rceil)\) without any assumption on the original loss.

## Argument

### The normalization and the trees

The identity \(B_j=2Tq_j+2L(I-q_j)\) gives the displayed \(X_j\) since the two factors act on different coordinates.
Powers of \(I-X_j=q_j(I-A)\) give the formula for \(C_j\), and \((I-A)^m\) is one on the kernel of \(A\).
Off the kernel the decreasing limit of \(A+(I-A)^m\) is \(A\).
This gives (1) with the coefficient \(1/(2k)\) since \(|T|\) is squared.
The assertions about the alternative regularization follow by splitting off the kernel and using monotone convergence on its complement.
The inequality for \(B_m\) follows from convexity and \(h(0)=0\), with \(B_m<S_m\) for \(T\ne0\) by strict convexity and \(0\le A\le I/4\).
For a unit eigenvector of \(P q_j Z P\) on the range of \(P\), scalar Jensen bounds its cost by the expectation of \(h(q_j Z)=q_j h(Z)\).
Balance then gives \(F_j(P)\le S_m\) because the two diagonal blocks of \(q_j\) equal \(I/2\).

The \(a_j\) freely generate by reduced words in \(a,b\).
The \(U_j\) are involutive permutations of the group and copy basis.
A nonempty product without adjacent repeated indices has no fixed basis vector.
For odd length it switches the two copies, and for even length it translates by a nonempty reduced word in the \(a_j\).
The simultaneous action on ordered pairs of basis vectors has the same property.
On the Hilbert space of Hilbert–Schmidt operators, the maps \(K\mapsto U_j K U_j\) permute the matrix units by that action.
On each orbit their sum is adjacency on an \(n\)-regular tree.
Its norm is at most \(2\sqrt{n-1}\), since orienting toward an end splits adjacency into the parent map and its adjoint, each of norm \(\sqrt{n-1}\).
This uses the same orientation argument as [C2865](Yin_C_A2865_v1.md#the-two-incidence-estimates).
The individual action also has this adjacency bound, on the Hilbert space itself and on each one of the two indices of the matrix units.
For \(n=2\) the components are lines.

### An upper bound from orientation

Orient each tree toward one end.
Choose the same orientations across the \(G\) coordinate, the \(k\) matrix types and all repetitions.
Indeed on each right coset of \(H\) in \(J\), the permutations act only on the free group coordinate and the choice of one of the two copies.
Let \(r_j\) project onto the basis vectors whose edge toward the end has label \(j\).
These projections sum to \(I\) for \(0\le j<n\), commute with \(Z\), and \(U_j r_j U_j=I-r_j\), since exactly one endpoint of an edge uses it toward the chosen end.

Write \(g(z)=h(z)/2-h(z/2)\) for \(0\le z<1\).
For \(w=z/(2-z)\), \(-1\le x\le1\) and \(0\le y\le1\) with \(x^2\le4y(1-y)\), one has
\[
  h\left(z\frac{1+x}2\right)-h(z/2)-wx
       =-\log(1-wx)-wx
       \le -(1-\sqrt{1-x^2})\log(1-w^2)
       \le 4y\,g(z).                                                 \tag{4}
\]
Indeed \(g(z)=-\tfrac12\log(1-w^2)\) and \(1-\sqrt{1-x^2}\le2y\).
For the first inequality start at zero and differentiate with respect to \(w\).
After cancelling \(w(1-\sqrt{1-x^2})\) when nonzero, the required inequality follows from
\[
        2(1-wx)-(1+\sqrt{1-x^2})(1-w^2)
           =(1+\sqrt{1-x^2})\left(w-\frac{x}{1+\sqrt{1-x^2}}\right)^2 .
\]

Fix a unit eigenvector \(v\) of the compression of \(q_j Z\).
In its spectral measure for \(Z\), write \(x(z),y(z)\) for the conditional expectations of \(U_j,r_j\).
Specifically, integrate each function over a Borel set to get the vector expectation of the corresponding operator times the spectral projection of that set.
These real densities exist by commutation, with \(|x|\le1,\ 0\le y\le1\).
They satisfy \(x^2\le4y(1-y)\).
Indeed for any spectral projection \(E\) of \(Z\), the interchange of \(r_j\) and its complement gives
\[
             |\langle U_j Ev,Ev\rangle|
                      \le2\|r_j Ev\|\,\|(I-r_j)Ev\|.
\]
Bound the latter by \(t\|r_j Ev\|^2+t^{-1}\|(I-r_j)Ev\|^2\) for all positive rational \(t\), and optimize the resulting inequalities on densities off one null set.

The compression eigenvalue is the average of \(z(1+x(z))/2\).
Jensen and (4) bound its cost by the vector expectation of
\[
                h(Z/2)+ U_j Z(2I-Z)^{-1}+4r_j g(Z).
\]
In the trace on \(P\) the middle term vanishes by balance and its zero diagonal blocks.
Sum over \(j\), using \(\sum r_j=I\) before taking the regular trace.
The estimates apply to the ordinary trace on \(P\) even though \(r_j\) itself need not belong to the group von Neumann algebra.
This proves the upper bound with \(4/n\).

### The deficit from three translates

For each \(j\), use an orthonormal eigenbasis of the compression of \(C_j=I-q_j Z\).
In any one vector let \(c\) be the spectral variable of the uncompressed \(C_j\), with an independent copy \(c'\) under the same vector law.
The Jensen difference satisfies
\[
   \log\mathbb E c-\mathbb E\log c
   \ \ge\ \mathbb E\log\frac{c+c'}{2\sqrt{cc'}}
   \ =\ \int_0^\infty \operatorname{Var}(e^{-u c})\,\frac{du}{u}.       \tag{5}
\]
Use concavity of \(\log\) on the average of \(c,c'\).
For the integral, expanding the squared difference of the two exponentials gives
\[
        \int_0^\infty(e^{-u a}-e^{-u b})^2\,\frac{du}{u}
                                =2\log\frac{a+b}{2\sqrt{ab}}\quad(a,b>0).
\]
Indeed the integral of \((e^{-u l}-e^{-u r})/u\) is \(\log(r/l)\) by first integrating \(e^{-u t}\) from \(l\) to \(r\).
Apply this twice and take the expectation of the nonnegative square divided by two.

Write
\[
             e^{-u C_j}=e^{-u}I+q_j H_u,\qquad
             H_u=e^{-u(I-Z)}-e^{-u}I\ge0 .
\]
The sum of the variances over this basis is at least
\(\|(I-P)q_j H_u P\|_{\rm HS}^2\), since the component off \(P\) is orthogonal to the mean times each basis vector.
The sum of the left sides in (5) over the basis is \(D(S_m-F_j(P))\) by balance.

On the Hilbert space of Hilbert–Schmidt operators let \(L_j,R_j\) be left and right multiplication by \(q_j\), respectively.
These two projections commute for each \(j\).
With \(\gamma=(n-2\sqrt{n-1})/2\), the tree bounds give
\[
        \sum_{j<n} L_j\ge\gamma I,\qquad
        \sum_{j<n} R_j\ge\gamma I,\qquad
        \sum_{j<n}(L_j-R_j)^2\ge\gamma I .
\]
For the last inequality the summands are one half of the identity minus one half of conjugation by \(U_j\).
For any scalars \(\alpha\ge\beta\ge0\), expand
\[
 \begin{split}
 \sum_{j<n}(\alpha L_j-\beta R_j)^2
    &=(\alpha-\beta)^2\sum_{j<n}L_j
        +\beta^2\sum_{j<n}(L_j-R_j)^2
        +2\beta(\alpha-\beta)\sum_{j<n} L_j(I-R_j)\\
    &\ge\frac{\gamma}{3}(\alpha^2+\beta^2)I .
 \end{split}                                                         \tag{6}
\]
Here \(\alpha^2+\beta^2\le3((\alpha-\beta)^2+\beta^2)\).
The reverse order of the scalars exchanges the two actions.
Apply (6) to left and right multiplication by \(H_u\) in place of the two scalars, by joint spectral approximation since both commute with all the displayed projections.
Apply the quadratic form to \(P\).
The left hand side becomes the sum of squared Hilbert–Schmidt norms of commutators with \(P\), each twice the squared norm off \(P\) by selfadjointness.
Thus
\[
             \sum_{j<n}\|(I-P)q_j H_u P\|_{\rm HS}^2
                     \ge \frac{\gamma}{3}\operatorname{Tr}(P H_u^2 P).
\]
Integrate, using the scalar identity after (5) with \(a=1-z,\ b=1\) to get \(\int H_u^2\,du/u=2g(Z)\).
Balance then gives
\[
      S_m-\frac1n\sum_{j<n} F_j(P)
            \ \ge\ \frac{2\gamma}{3n}(S_m-B_m).
\]
This is the other upper bound in (2).

### Removing a diagonal ambiguity in the orthogonal approximation

For the lower bound we need full approximation of real orthogonal matrices, including their effect on off-diagonal entries.
In the free product of any group by two free letters, and in size \(N\ge5\), every real orthogonal in the group von Neumann matrix algebra is in the trace square closure of the words.
Here real means fixed by conjugating the coefficients, the real structure of [C2870 v2](Yin_C_A2870_v2.md#spectral-intervals-of-trace-one).
We give the additional step beyond [approximation up to a diagonal orthogonal](Yin_C_A2870_v2.md#approximation-up-to-a-diagonal-orthogonal-matrix).

In the notation of that argument, the closure contains the exponentials of real skew-adjoint generators with zero diagonal.
It is a group since adjoints preserve trace square norm and a product difference is bounded in this norm by the sum of the factor differences for unitaries.
Among bounded skew-adjoint elements, those with all their real-parameter exponentials in the closure are closed under real linear combinations by the exponential product formula.
They are closed under brackets as well.
Indeed
\[
           e^{sX}e^{sY}e^{-sX}e^{-sY}=I+s^2[X,Y]+O(s^3)
\]
in operator norm for fixed bounded \(X,Y\).
Take the \(l\)-th power with \(s=\sqrt{t/l}\) and use telescoping against \(e^{(t/l)[X,Y]}\) to get \(e^{t[X,Y]}\) for \(t\ge0\), then take inverses.

Take such zero-diagonal skew generators in a pair of coordinates with entries \(gh,h\) respectively above the diagonal, for group elements \(g,h\).
Their bracket is diagonal with entries
\[
                     -(g-g^{-1}),\qquad h^{-1}(g-g^{-1})h .
\]
For \(g\ne e\) average the brackets over arbitrarily many \(h\) with distinct conjugates of \(g\).
They exist by the infinite conjugacy classes in this free product, as in C2870 v2.
The second entry tends to zero in trace square norm, since the averages for \(g\) and for \(g^{-1}\) separately have norm the reciprocal square root of the number of terms.
For skew-adjoint operators the exponential difference is bounded in trace square norm by the generator difference, by the integral identity of C2870 v2.
This gives single diagonal generators \(g-g^{-1}\) in any coordinate.
Finite real linear combinations approximate every bounded real skew-adjoint diagonal in trace square norm by truncating the coefficient lists in inverse pairs.
Thus all bounded real skew-adjoint generators are available.
Every real orthogonal has such a logarithm here, by the spectral argument of C2870 v2 using two equivalent halves of the real projection at \(-1\).
This proves the full approximation.

### Recovering two costs simultaneously

Choose the first two translates, using indices \(0,1\) for convenience.
Any chosen pair works by the same reasoning, since the \(a_j\) freely generate.
Use the subgroup
\[
         J_0=(G\times\langle a_0,a_1\rangle)*\mathbb F_2\ \le J
\]
with the same additional two free letters as in \(J\).
Take \(N=kd\) even and at least six, with \(d\) arbitrarily large.
In size \(2N\) use the word
\[
                         \operatorname{diag}(Q,a_0 Q)
\]
for a word \(Q\) of size \(N\) over \(J_0\).
The block word is allowed by performing all the operations of the two words separately and applying the last shifts.
Use the columns at the identity, so \(D=2N\).
Compression in this basis takes the identity coefficient of each conjugated matrix entry.

Suppressing \(d\) copies, the diagonal blocks of the conjugate of \(q_j Z\) are both \(Q^* Z Q/2\), and the lower left block is
\[
                       Q^* (a_0^{-1}a_j) Z Q/2 .
\]
For \(j\ge2\) it has zero identity coefficient, since \(a_0^{-1}a_j\notin J_0\).
For \(j=0\) it equals the diagonal block.
For \(j=1\) it uses \(V=a_0^{-1}a_1\), a unitary commuting with \(Z\).

We claim that \(Q\) can be taken so that \(Q^*ZQ,Q^*VQ\) approach constant real matrices in normalized trace square norm, with the constants allowed to vary with \(d\).
Here constant means supported only at the identity.
First use a real orthogonal in \(M_N(\mathcal N(J_0))\).
The commuting normal operators \(Z,V\) have joint spectral measure the product of the law of \(Z\) and Haar measure for the normalized trace, by the direct product before the free extension.
They are both real in coefficient conjugation, which sends the joint projection of a set to the projection of its reflection in the unitary coordinate.
The two real points of the unit circle have zero measure.

Partition the spectral interval of \(Z\) times the open upper semicircle into finitely many Borel cells of diameter at most \(\epsilon\), independently of \(d\).
In each cell take as many disjoint joint spectral pieces of trace one as possible, in the summed trace on \(N\) coordinates.
Such pieces exist by cutting the circle coordinate at suitable angles, since its distribution has no atoms.
Less than one unit of trace per cell remains.
Use the conjugate pieces on the lower semicircle.
For each upper piece use one pair of constant coordinates, sending the complex line projection onto \((1,i)/\sqrt2\) by a partial isometry to the spectral projection of the piece, and the conjugate line projection by the conjugate partial isometry to the reflected piece.
The complex comparison by trace holds since the algebra is a finite factor, as used in C2870 v2.
These pairs add to a real partial isometry.
Complete on the remaining real projections of equal trace by the real comparison there.
The resulting real orthogonal conjugates \(Z,V\) to within \(\epsilon\) on the matched coordinates of the constant matrices obtained by choosing one pair of spectral values per cell and the reflected values for the reflected cell.
Indeed these constants are scalar on the specified complex lines and respect conjugation.
Use zero on the remaining coordinates, whose proportion tends to zero as \(d\) grows with the partition fixed.
This proves the claimed approximation in normalized trace square norm by first taking sufficiently large \(d\) and then refining the partition.
The preceding word approximation supplies the same conclusion for \(Q\), since conjugating a contraction by two unitaries costs at most twice their trace square distance.

Products of these contractions also admit constant approximations by telescoping.
For \(j=0,1\) the conjugated matrix of \(q_j Z\) is therefore arbitrarily close in normalized trace square norm to its own identity coefficient, viewed as a constant matrix.
Indeed taking this coefficient is orthogonal projection onto the constant matrices.
Both operators have spectra in the same fixed compact subinterval of \([0,1)\) for fixed \(m\), since compression preserves order.
Their normalized trace costs differ by a quantity tending to zero, by uniform polynomial approximation to \(h\) and telescoping for powers.
The uncompressed normalized cost is \(S_m\).
For the other \(j\) use the same reasoning on the diagonal blocks alone, giving limit \(B_m\).
This proves the lower bound, including the individual suprema, and completes (2).

### Consequences for the original loss

All arguments for (2) used only \(Z\) real, supported on the original group, with spectrum in a compact subinterval of \([0,1)\), at each fixed measurement.
They apply equally to the indicated \(\delta\) version.
The individual and uniform equivalences follow by (1), (3) and \(B_m\le\log 2\).
In particular a bound \(D_*\) for the three-translate deficit gives
\[
                      \mathcal P_G(T)\ge
                     -k\left(\log2+\frac{3D_*}{1-\rho_3}\right).
\]
In the reverse direction a lower bound \(-C\) gives a deficit at most \(\log L+C/k\).
For the polynomial measurements \(S_m\le(\log m)/2\).
Thus the joint optimum is at most \(\log2+2\) when \(n\ge\max(2,\lceil\log m\rceil)\), and for each fixed \(m\) its limit is \(B_m\).
For \(T=1\) the separate limit as \(m\) increases is \(\log2\), whereas the many-translate limit followed by \(m\to\infty\) gives \(\log(8/5)\).

By [C1222](Yin_C_A1222_v1.md#consequences), three-translate deficits are unbounded on the sparse torsion-free examples when the original size grows and the precision is chosen for each input.
[C1114](Yin_C_A1114_v1.md#statement) gives unbounded deficits on one fixed input with torsion.
For the original torsion-free questions, requiring a bounded additive deficit in the common compression already entails the sought lower bounds.
The comparison leaves open a method using distinct input spaces or volumes conditional on a chosen subspace.
In particular it imposes no such approximation requirement on the joint translation test of [C2915](Yin_C_A2915_v1.md#two-choices-of-translations).

## Current assessment

[Selected decision](#decision-reviewed-three-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regularized separate and joint volume estimates for all balanced compressions, simultaneous recovery for two translates, the three-translate deficit, equivalences and bounds in the number of translations. |
| argument | [Argument](#argument) | Free involutions, orientation, logarithmic Jensen difference, estimates on Hilbert–Schmidt operators, real word approximation without diagonal ambiguity, paired spectral construction and implications. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Dyadic words, real spectral projections in the free product factor, comparison by trace and approximation of exponentials, with the additional diagonal argument here. |
| dependency | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Balanced selections and the ordinary matrix of coefficient columns. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Tree orientation estimate applied to the individual and paired actions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible torsion-free family with unbounded loss per coordinate at growing size. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A fixed integral scalar with divergent logarithm when torsion is allowed. |
| support | [C2915](Yin_C_A2915_v1.md#decision-reviewed-joint-translations) | Scope comparison with detection by translates of an affiliated inverse. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=27) | Section B1 on normalized log volume and Proposition B.4 on presentations for the motivation, without any regular trace transfer. |

### Decision reviewed-three-translates

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:13 |
| status | proved |
| reason | I accept the proof after R2909. The orientation and variance estimates control the joint upper bounds, and the approximation of real orthogonals gives simultaneous recovery for any two translates. The arithmetic tensor comparison motivates the question only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Regularized separate and joint volume estimates for all balanced compressions, simultaneous recovery for two translates, the three-translate deficit, equivalences and bounds in the number of translations. |
| argument | [Argument](#argument) | Free involutions, orientation, logarithmic Jensen difference, estimates on Hilbert–Schmidt operators, real word approximation without diagonal ambiguity, paired spectral construction and implications. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Dyadic words, real spectral projections in the free product factor, comparison by trace and approximation of exponentials, with the additional diagonal argument here. |
| dependency | [C2874](Yin_C_A2874_v1.md#decision-reviewed-copied-index) | Balanced selections and the ordinary matrix of coefficient columns. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Tree orientation estimate applied to the individual and paired actions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Sparse invertible torsion-free family with unbounded loss per coordinate at growing size. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A fixed integral scalar with divergent logarithm when torsion is allowed. |
| support | [C2915](Yin_C_A2915_v1.md#decision-reviewed-joint-translations) | Scope comparison with detection by translates of an affiliated inverse. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=27) | Section B1 on normalized log volume and Proposition B.4 on presentations for the motivation, without any regular trace transfer. |
| review | [R2909](../audits/reviews/Yin_R_A2909_v1.md#finding) | Independent review of the entire statement and argument, both measurement conventions, examples and use of Ope26k. |
