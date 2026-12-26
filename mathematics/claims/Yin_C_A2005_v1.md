---
author: Yin
---

# How much information about a fractional part can come from distant integer parts?

A delegated researcher for Yin carried out the entropy comparison and the test by stationary signs on 26 December 2026 UTC for the torsion-free questions of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I checked these calculations and added the characterization of the finite information terms using the integer combinations supported on a prescribed set of inputs.

For an injective integral convolution the fractional parts of the outputs of a suitable independent input are independent uniforms.
The integer parts lie in a fixed finite set.
Can one bound how accurately the earlier outputs predict one more fractional part by allocating their information among the translated integer parts?
Every fixed pair of sites enters an information balance with finite total cost.
The loss in the Task is finite precisely when the remaining contribution from pairs at increasing distances is finite.

The test below rules out a bound for stationary integral coefficients depending only on the number of types, the permitted translations and the absolute coefficients.
Even on one torsion-free group, changing only signs periodically at two types permits arbitrarily large contributions.
A single ergodic choice gives divergence.
The test leaves the case of constant convolution coefficients open.

## Statement

1. For injective integral convolutions, (1)–(6) compare the negative logarithmic integral with the information from distant sites defined in (5).
   This gives the two finiteness tests below, with the original matrix size and coefficient sum as parameters for the uniform question.
   The finite comparison after (6) isolates the effect of using neighborhoods centered at different endpoints.
2. With the expected trace of a stationary field, the estimate (6) still holds.
   There are boundedly invertible periodic examples of unbounded negative logarithmic loss on a fixed torsion-free group with two types, fixed displacements and fixed absolute coefficients.
   One ergodic choice with the same absolute coefficients gives an injective operator with injective adjoint and infinite loss.
3. For each finite observation, (10) reduces the conditional entropy to a computation on the inputs of the fully observed rows.
   Two distances determined by integer combinations give (11).
   These assertions use ordinary real rows and hold also conditionally for the fields in part 2.

## Argument

### Integer parts in an invariant order

Let \(A\in M_k(\mathbb ZG)\) be injective in the regular representation of a countable group.
Use the group trace summed on matrix diagonals, without division by \(k\).
Write
\[
 L(A)=\int_{(0,1]}-\log t\,d\mu_{|A|}(t),\qquad
 \mathcal P(A)=\int_{(0,\infty)}\log t\,d\mu_{|A|}(t).
\]
Use any integer \(D\ge1\) bounding the absolute row and column sums, for instance the total coefficient sum of the Task.
Then \(\|A\|\le D\) by Cauchy–Schwarz in each row followed by the column bound.
By polar decomposition in the finite algebra, \(A^*\) is injective too and has the same singular law.

Index the rows and columns by \(I=G\times\{1,\ldots,k\}\).
Use independent inputs \(X_y=U_y+W_y\), with all components independent, \(U_y\) uniform on \((-1/2,1/2)\) and \(W_y\) of density
\[
             f(t)=2\cos^2(\pi t)\mathbf1_{[-1/2,1/2]}(t).
\]
Write \(Y=AX\) coordinatewise, \(K_x=\lfloor Y_x\rfloor\) and \(Z_x=Y_x-K_x\).
Each \(K_x\) has at most \(2D\) values.
All \(Z_x\) are independent uniforms on \([0,1)\).
Indeed for a nonzero finitely supported integer vector \(b\), the vector \(A^*b\) has a nonzero integer entry, so integration in its corresponding uniform input gives \(\mathbb E\exp(2\pi\mathrm i\langle b,Y\rangle)=0\).
This identifies every finite joint law by Fourier coefficients.

For a finite set \(F\) excluding \(x\) let \(d_x(F)\) be the Euclidean distance of row \(x\) from the span of the rows in \(F\).
It is positive by injectivity of \(A^*\).
With natural logarithms and Shannon entropy \(H\), define
\[
    J_x(F)=\mathsf I(Z_x;K_F\mid Z_F)
          =H(K_F\mid Z_F)-H(K_F\mid Z_F,Z_x).
\]
Here \(\mathsf I(\cdot\,;\cdot\mid\cdot)\) denotes conditional mutual information.
For differential entropy \(h\) we have
\[
 J_x(F)=-h(Z_x\mid Y_F)
        =H(K_x\mid Z_x,Y_F)-h(Y_x\mid Y_F).
 \tag{1}
\]
The first identity uses independence of \(Z_x\) and \(Z_F\), and the second splits the density into its unit intervals.
In particular \(J_x(F)\) increases under enlargement of \(F\).
For \(c_0=\tfrac12\log(2\pi e)\),
\[
 -\log d_x(F)-c_0\ \le\ J_x(F)
              \le -\log d_x(F)+\log(4\pi D).
 \tag{2}
\]

Here are the entropy estimates in detail.
All rows involved depend on finitely many coordinates, and the indicated real output vectors have bounded densities of compact support by linear independence of their rows.
Conditional entropies are averages over the conditioning variables.
Conditioning reduces entropy by concavity, and the discrete chain rule follows by factoring conditional probabilities.
For the upper bound on \(h(Y_x\mid Y_F)\), subtract the linear predictor defined by the orthogonal projection of the row and drop the conditioning.
The remaining variance is at most \(d_x(F)^2\) by independence and \(|X_y|\le1\).
Comparison with a Gaussian of this variance gives the upper bound \(\log d_x(F)+c_0\), by integrating \(p\log(p/q)\ge p-q\) against Lebesgue measure for densities \(p,q\).

For the lower bound write \(v\) for the residual row divided by \(d_x(F)\).
Condition also on \(U\) and on the component of \(W\) orthogonal to \(v\), in the finite coordinate space in use.
These observations already determine \(Y_F\).
The remaining variable in \(Y_x\) is a translate of \(d_x(F)\langle v,W\rangle\).
For the joint density \(p(w)=\prod_y f(w_y)\),
\[
 \int|\partial_v p(w)|\,dw\ \le
 \left(\int_{\{p>0\}}\frac{|\partial_v p|^2}{p}\,dw\right)^{1/2}
 =2\pi .
\]
Indeed \(\int f'=0\), \(\int_{\{f>0\}}(f')^2/f=4\pi^2\), and cross terms vanish by independence.
At an orthogonal coordinate \(z\in v^\perp\), the conditional density along the line is \(p(z+tv)/\int p(z+sv)\,ds\) wherever the denominator is positive.
Its expected supremum is at most \(2\pi\), since integrating over \(z\) cancels the denominator and \(\sup_t p(z+tv)\le\int|\partial_v p(z+tv)|\,dt\).
The entropy is bounded below by minus the logarithm of the supremum.
Jensen's inequality and rescaling give \(h(Y_x\mid Y_F)\ge\log d_x(F)-\log(2\pi)\).
This proves (2).

### What the capacity of an integer part controls

Give the sites independent uniform priorities, independently of the inputs, and denote their order by \(\prec\).
Write \(B_R(x)\) for nested finite neighborhoods exhausting \(I\) and equivariant under right translation.
For instance take \(B_R((g,i))=E_R g\times\{1,\ldots,k\}\) for a symmetric finite exhaustion \(E_R\) of \(G\) containing the identity.
Take \(F_R(x)=\{z\in B_R(x):z\prec x\}\).
For a fixed order and \(y\in F=F_R(x)\), set \(F_{<y}=\{z\in F:z\prec y\}\).
Define
\[
 q_R(x,y)=\mathbb E_{\prec}\left[
    \mathbf1_{\{y\in F\}} \mathsf I(Z_x;K_y\mid Z_F,K_{F_{<y}})
                              \right].
 \tag{3}
\]
Compute the information for the given sets before averaging.
The chain rule gives \(\sum_y q_R(x,y)=\mathbb E_{\prec}J_x(F_R(x))\).
Each fixed pair has a limit \(q_\infty(x,y)\).
Indeed, on \(y\prec x\) the two conditional entropies of \(K_y\) decrease to their limits and are bounded by \(\log(2D)\).
For infinite conditioning lists one may define each limiting entropy as the infimum over finite sublists.

For every \(y\) the limit satisfies
\[
                         \sum_x q_\infty(x,y)\le\log(2D).
 \tag{4}
\]
For a fixed order all terms with \(y\prec x\) use the same integer parts \(K_{<y}\).
The term at \(x\) before averaging is the drop in \(H(K_y\mid K_{<y}, Z_{<x})\) when \(Z_x\) is added.
On any finite ordered list of such \(x\)'s the drops sum to at most \(H(K_y)\) by nesting of the fractional parts.
Taking the supremum over finite lists and averaging proves (4).

Write \(o_i=(e,i)\).
By translating the second endpoint of each pair to the root and interchanging nonnegative sums, (4) gives
\[
   \sum_i\sum_y q_\infty(o_i,y)\le k\log(2D).
\]
The remaining quantity is
\[
 \mathcal E(A)=
  \lim_{r\rightarrow\infty}\lim_{R\rightarrow\infty}
       \sum_i\sum_{y\notin B_r(o_i)}q_R(o_i,y).
 \tag{5}
\]
Before any removal the sum \(\sum_i\mathbb E_{\prec}J_{o_i}(F_R(o_i))\) increases to a limit \(J\in[0,\infty]\).
For fixed \(r\) the removed finite sum converges.
Consequently both limits in (5) exist and
\[
             J=\mathcal E(A)+\sum_i\sum_y q_\infty(o_i,y).
\]
One must take the limits in this order.

Use [C1414 (1)](../claims/Yin_C_A1414_v1.md#distances) on \(A^*/D\) and rescale back.
With \(d_x=\lim_R d_x(F_R(x))\), this gives \(\sum_i\mathbb E[-\log d_{o_i}]=-\mathcal P(A)\).
The proof in [C1414](../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) uses the regular trace on the original group.
By (2), (4) and \(\int\log^+t\,d\mu_{|A|}(t)\le k\log D\),
\[
 \boxed{\quad
   \mathcal E(A)\le L(A)+k\log(4\pi D),\qquad
   L(A)\le\mathcal E(A)+k\big(\log D+\log(2D)+c_0\big).
 \quad}
 \tag{6}
\]
All limits of negative logarithms here have the common lower bound \(-\log D\).
Thus the inequalities include infinity.
By [C1397, parts 1 and 3](../claims/Yin_C_A1397_v1.md#statement) at trivial finite subgroup, finiteness of (5) on all torsion-free injective tests is equivalent to individual determinant class.
Bounds for (5) at all fixed sizes and coefficient sums give the corresponding uniform bounds, and conversely.
These uses of C1414 and C1397 have the scope checked in [R1372](../audits/reviews/Yin_R_A1372_v1.md#finding) and [R1352](../audits/reviews/Yin_R_A1352_v1.md#finding).

In particular, on the actual boundedly invertible torsion-free examples of [C1222 (4)](../claims/Yin_C_A1222_v1.md#consequences), (5) per type grows at least as \(M^\gamma-O(1)\) for arbitrarily large sizes \(M\), since \(D=3\) suffices for the row and column bounds.
Even the assertion that (5) vanishes for each boundedly invertible convolution fails.
An argument that spends only the entropy of each revealed integer part misses this contribution.

There is a finite comparison showing where one would need a further estimate.
Take the symmetric neighborhoods just described.
For \(y\in F_R(x)\), compute the same information as in (3) using \(B_R(y)\) as the common observation set in place of \(B_R(x)\).
Explicitly put
\[
 r_R(x,y)=\mathbb E_\prec\!\left[
 \mathbf1_{\{y\in F_R(x)\}}\mathsf I
 \big(Z_x;K_y\mid Z_{B_R(y)\cap\{z:z\prec x\}},K_{F_R(y)}\big)\right].
\]
Then \(\sum_x r_R(x,y)\le\log(2D)\) already at finite \(R\), since for each \(y\) the fractional parts now form one nested list as \(x\) varies.
For each fixed pair both quantities have the same limit.
Putting \(J_R=\sum_i\mathbb E_{\prec}J_{o_i}(F_R(o_i))\), we have
\[
 J_R-k\log(2D)\ \le
 \sum_i\sum_y\big(q_R(o_i,y)-r_R(o_i,y)\big)_+
 \ \le J_R.
\]
Indeed the first inequality uses the summed bound for \(r_R\) by translation, and the second uses nonnegativity.
The cost of changing the center of the observation set is therefore the missing finite estimate.

### Fixed displacements and periodically varying signs

In (1)–(5) allow a stationary field of integer coefficients with finite displacement support and a common absolute row and column bound \(D\).
Assume the operator and its adjoint are injective almost surely.
The group still acts freely on its sites by right translations.
Take each information term conditional on the coefficient field, averaging over this field as well as over the order.
The proof of (4) and its summed version is unchanged.
We test the stronger premise that stationarity on a torsion-free group, fixed matrix size, a fixed list of allowed displacements and fixed absolute coefficients suffice to bound (5).
For a field \(T\) use the expected root diagonal sum as trace \(\mathrm t\).
Here (6) still holds.
For clarity, the following is the adaptation of the closed path argument of C1414.

For \(\varepsilon>0\) put \(C=TT^*+\varepsilon I\), \(b=D^2+\varepsilon\) and \(V=I-C/b\).
Then \(\|V\|\le q=1-\varepsilon/b<1\).
For \(F=F_R(x)\) the increment of \(\log\det C[F,F]\) on adjoining \(x\) equals the log of the minimum of \(\langle Cu,u\rangle\) over vectors supported on \(F\cup\{x\}\) with \(u_x=1\), by the Schur complement.
The same increment is \(\log b\) minus the sum over \(j\ge1\) of the increments of the traces of the \(j\)-th powers of the compressions of \(V\), divided by \(j\).
Extending the smaller compression by zero, the difference has rank at most two and norm at most \(2q\).
Telescoping the powers thus bounds each trace increment by \(4j q^j\).
At each fixed \(j\) the increment stabilizes as \(R\) increases.
It counts the weights of all closed walks of length \(j\) whose largest site in the order is \(x\), with starting position distinguished.
Each walk retains its weight when assigned from its start to that largest site.
Joint stationarity and the exchange of endpoints used for (4) show that the expected sum over root types is \(\mathrm t(V^j)\).
All sums at a fixed length have boundedly many terms at each endpoint by finite propagation.
The common summable bound gives \(\mathrm t\log C\) as the sum of the expected limiting log minima.
As \(\varepsilon\downarrow0\) the minima decrease to the squared row distances, by testing fixed finite vectors.
Monotone convergence after subtracting from a constant proves the identity used in (6), since \(TT^*\) and \(T^*T\) have the same averaged law by cycling the positive powers in the trace and approximating continuous functions by polynomials.

### A periodic scalar field

Take the fixed finitely presented torsion-free group \(\Lambda\) of [C1222](../claims/Yin_C_A1222_v1.md#statement), with its fixed generating list.
For arbitrarily large \(M\), use the boundedly invertible \(M\)-square matrix there with logarithm at most \(-M^{1+\gamma}\) for some fixed \(\gamma>0\).
The terms come from a fixed alphabet of signed group elements with at most three terms at each row and column.
These are the conclusions checked in [R1173](../audits/reviews/Yin_R_A1173_v1.md#finding).
Pad with an identity to size \(N=2^m\) with \(M\le N<2M\), calling the resulting matrix \(B\).

Use the three matchings and the routing of [C1478](../claims/Yin_C_A1478_v1.md#routing-and-equations), with the [Beneš permutation theorem and attribution in C482](../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps).
The matching, permutation and determinant inputs are also checked in [R1435](../audits/reviews/Yin_R_A1435_v1.md#finding).
In detail, complete the bipartite graph of terms to degree three with zero weights and split it into three perfect matchings.
Each permutation is a sequence of \(\ell=2m-1\) layers of simultaneous swaps on selected pairs of addresses, using one bit at a time in the order
\[
           (i_0,\ldots,i_{\ell-1})=(0,1,\ldots,m-1,m-2,\ldots,0).
\]
Set \(i_\ell=0\).
Here the addresses are the \(m\)-bit strings.
The change from C1478 is to place the entire network on representatives of a finite quotient, using the same fixed displacements at every size and without cutting off any rows.

Let \(H=\mathbb Z^{(\mathbb Z)}\rtimes\mathbb Z\), with the second coordinate shifting the lamp indices by its value.
It is torsion-free by projection to the second coordinate, and finitely generated by the unit lamp and the unit shift.
Map \(H\) onto
\[
     Q_m=(\mathbb Z/2)^{\mathbb Z/m\mathbb Z}\rtimes\mathbb Z/m
\]
by reducing the pointer modulo \(m\) and summing lamp values modulo two in each residue class.
This is a homomorphism since the two shifts intertwine.
For \(a\in\{0,1\}^m\) and \(0\le p<m\) take representatives
\[
                  r(a,p)=\left(\sum_{j=0}^{m-1}a_j e_j,p\right).
\]
Here \(e_j\) is the unit lamp at \(j\).
A step from \(a\) to \(a'\) at bit \(p=i_t\), with next pointer \(p'=i_{t+1}\), has
\[
       r(a',p')=r(a,p)\,(\delta e_0,p'-p),
       \qquad \delta=a'_p-a_p\in\{-1,0,1\},\quad |p'-p|\le1.
 \tag{7}
\]
Use sites \((n r(a,p))^{-1}\) for \(n\) in the kernel of the quotient map.
They partition \(H\) into cells, one per \(n\).
Equation (7) uses the left displacement \((\delta e_0,p'-p)^{-1}\) on these sites, independently of \(n\).

At each \((a,p)\) use seven slots.

* Slot zero at \(p=0\) holds the input \(u_a\).
* For each matching reserve two slots.
  Its variable \(w_{t,c,a}\) at stage \(1\le t\le\ell\) and address \(a\) occupies a slot of matching \(c\) at \(p=i_t\).
  Two suffice because every pointer occurs at most twice in \(i_1,\ldots,i_\ell\).
* Put the identity on all unused slots.

Write \(w_{0,c,a}=u_a\).
The row of a new variable reads \(w_{t+1,c,a'}-w_{t,c,a}\) for its routed step.
The row at \(u_a\) takes the sum of the three final variables there, with the respective signed \(\Lambda\)-labels prescribed by the edges entering \(a\), including zero on dummy edges.
These labels act by left convolution on the \(\Lambda\)-coordinate.
The auxiliary block is triangular with identity diagonal in stage order.
Elimination leaves \(B\), so the entire \(7mN\)-square matrix \(T_m\) over \(\Lambda\) is boundedly invertible and
\[
                         \mathcal P_{\Lambda}(T_m)=\mathcal P_{\Lambda}(B).
 \tag{8}
\]
This uses precisely the triangular elimination in [C1478](../claims/Yin_C_A1478_v1.md#routing-and-equations), where the unit triangular factors have zero logarithm.

Embed the slots as \(7b+s\), \(b\in\mathbb Z\), \(0\le s<7\), in another infinite cyclic factor.
At every \(b,n\) put the same block \(T_m\), with no interaction between blocks.
This gives a scalar operator \(T\) on \(\Lambda\times H\times\mathbb Z\) with terms
\[
                        (T\xi)(x)=\sum_{d\in S} a_d(x)\xi(d^{-1}x),
        \qquad a_d(x)\in\{0,1,-1\}.
\]
The finite set \(S\) is fixed by the alphabet of \(\Lambda\), (7) and the slot displacements between \(-6\) and \(6\).
Distinct terms in a row use distinct slots or sites, and the absolute row and column sums are at most three.
Right translation by \(\Lambda\), the kernel in \(H\), or \(7\mathbb Z\) preserves the field, permuting whole cells.
In particular a kernel element \(h\) sends \((n r(a,p))^{-1}\) to \((h^{-1}n r(a,p))^{-1}\).
Choose a uniform right translate using the finite quotient \(Q_m\times\mathbb Z/7\).
The translate by \(v\) has coefficients \(a_d(xv^{-1})\).
Its law is stationary and the root is uniform on the \(7mN\) positions in a block.
The expected root logarithm is therefore
\[
                  \frac{\mathcal P_{\Lambda}(T_m)}{7mN}
                  \le -\frac{M^{1+\gamma}}{7mN}
                  \longrightarrow-\infty.
 \tag{9}
\]
Thus (6) already gives unbounded (5) for these scalar fields with varying supports contained in \(S\).

### Keeping every absolute coefficient fixed

Choose a label \(\theta\) from \(\Lambda\) outside \(S\), and set \(C=|S|+1\).
The group \(\Lambda\) is infinite since it is torsion-free and the negative logarithm excludes the trivial group.
For two types take the coefficient at \(d\in S\) to be
\[
   \begin{pmatrix}a_d+b_d&a_d-b_d\\a_d-b_d&a_d+b_d\end{pmatrix},
                 \qquad b_d=1-|a_d|,
\]
and add the coefficient \(C\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\) at \(\theta\).
Every entry at every \(d\in S\) is a sign.
The common absolute row and column sum is \(2(|S|+C)\).
The constant orthogonal change to the sum and difference of the two coordinates gives
\[
             (2T)\ \oplus
             2\left(C\lambda_\theta+\sum_{d\in S} b_d\lambda_d\right).
\]
Here coefficients act by multiplication at the output.
The second term has bounded inverse of norm at most \(1/2\) by the geometric series since \(\|\sum_d b_d\lambda_d\|\le |S|\).
This term can connect different blocks of (8).
It contributes zero to the negative logarithmic integral, and the sum over the two types is unchanged by the constant orthogonal transformation.
Consequently the two-type field is boundedly invertible for each period, and its negative logarithmic integral in the summed root trace is at least \(L(T)-\log 2\).
By (9) and (6) its value of (5) tends to infinity.

This sign dependence is detectable even after arbitrary sign changes at the individual input and output sites.
For a fixed input type the product of the two output coefficients at \(\theta\) is the constant \(-C^2\).
If all coefficients were obtained from constant coefficients by such changes, the product of the two output sign changes would thus be constant.
At the identity displacement the corresponding product \(2|a_e(x)|-1\) varies between the original input rows and the auxiliary rows, which contradicts that conclusion.

### One stationary field

For the individual test take periods indexed by \(j\ge1\) with negative logarithmic integral at least \(2^j\) in the preceding two-type construction.
Use one more infinite cyclic coordinate \(r\), with no interactions between slices.
Choose independent fair binary digits defining a random coherent residue \(z\) modulo all powers of two.
In slice \(r\) use index \(j=1+v_2(r-z)\), where \(v_2\) counts the consecutive vanishing low bits.
The exceptional equality \(r=z\) has probability zero simultaneously for all integer \(r\).
For each fixed slice the probability of index \(j\) is \(2^{-j}\).

Choose the phases of all periods independently of \(z\) but coherently with each other.
For the first \(h\) periods take the uniform distribution on the simultaneous image of \(H\times\mathbb Z\) in the product of their finite phase groups.
These distributions are consistent since every fiber of a surjective homomorphism between finite groups has equal size.
One can sample successively by uniform lifts.
Right translation changes the phases by simultaneous right translation and adds the slice displacement to \(z\).
The resulting law is stationary and ergodic.
Indeed on every finite list of initial phases and initial binary digits the action is transitive, with the slice translation independent of the other translations.
The conditional expectation of an invariant event on each such finite partition is constant, and cylinder events generate the entire probability space.

Almost surely the operator on each slice is boundedly invertible, so the operator on all slices and its adjoint are injective.
Its negative logarithmic integral for the expected root trace is at least \(\sum_j 2^{-j}2^j=\infty\).
Inequality (6) gives infinite (5).
Truncating all indices larger than \(h\) to index one gives a periodic field of bounded inverse agreeing at the root with probability at least \(1-2^{-h}\).
No inverse bound uniform in \(h\) follows.

### An exact integer test for a finite observation

There is a further restriction on each term before averaging in (3).
For \(H\subseteq F\) define
\[
                J_x(F,H)=-h(Z_x\mid Y_H,Z_F).
\]
Here \(H\) denotes a set of observed sites, unrelated to the group used later in the periodic example.
This is nonnegative since a uniform variable on the circle has maximal entropy zero.
It lies between zero and \(J_x(F)=J_x(F,F)\).
The contribution at \(y\) before averaging is the difference of these quantities for \(H=F_{<y}\cup\{y\}\) and \(H=F_{<y}\).
For the comparison using the other center it is the same difference with the corresponding sets.

Write \(a_i\) for the integral row at \(i\), let \(U\) be the union of the supports of the rows in \(H\), and define
\[
 \begin{split}
       v(b)&=\sum_{i\in F\cup\{x\}} b_i a_i,\\
       \mathcal K&=\{b\in\mathbb Z^{F\cup\{x\}}:
                         \operatorname{supp}v(b)\subset U\},\qquad
       \mathcal K_0=\{b\in\mathcal K:b_x=0\}.
 \end{split}
\]
If all \(b_x\) are zero on \(\mathcal K\), then \(J_x(F,H)=0\).
Otherwise let \(m>0\) generate the subgroup of values of \(b_x\) and choose \(b\in\mathcal K\) with \(b_x=m\).
Write \(\{t\}\) for the fractional part and set \(\theta=\{\langle v(b),X\rangle\}\).
Then
\[
  J_x(F,H)=-h\big(\theta\mid Y_H,
         (\{\langle v(c),X\rangle\})_{c\in\mathcal K_0}\big).          \tag{10}
\]
All characters in this conditioning are determined by \(Z_F\).
Put \(W_H=\operatorname{span}_{\mathbb R}\{a_i:i\in H\}\), and use Euclidean distances
\[
 \begin{split}
     \rho&=\operatorname{dist}
         (v(b),\operatorname{span}_{\mathbb R} v(\mathcal K_0)),\\
     \rho'&=\operatorname{dist}(v(b),W_H+v(\mathcal K_0)).
 \end{split}
\]
Neither distance depends on the choice at \(m\), and \(\rho'\ge\rho\ge m d_x(F)>0\).
In fact the two sets subtracted lie in the real span over \(F\), and the first span contains \(W_H\).
We have
\[
       -\log\rho'-c_0\le J_x(F,H)
                    \le\log(1+2\pi/\rho).                            \tag{11}
\]

To prove (10), test the conditional Fourier coefficients of \(Z_x\) given \(X_U,Z_F\).
Against any bounded function of \(X_U\) times a character of \(Z_F\), the expectation at frequency \(j\) of \(Z_x\) vanishes unless the combined integer vector belongs to \(\mathcal K\).
Indeed the coefficient at any site outside \(U\) must vanish by integration of that independent uniform fractional part.
This proves independence and uniformity in the zero subgroup case, and in the remaining case kills every frequency outside \(m\mathbb Z\).
The same vanishing holds given \(Y_H,Z_F\), which is less information.
The law is thus invariant under adding \(1/m\) conditionally, by uniqueness of the Fourier coefficients.
The point of the factor \(m\) is that
\[
                   m Z_x=\theta-\sum_{i\in F}b_i Z_i
                             \pmod{1}.
\]
The conditional density of \(Z_x\) is therefore obtained by composing a translated density of \(\theta\) with the map multiplying by \(m\) on the circle.
Indeed each of the \(m\) preimages has equal conditional weight and the Jacobian is \(m\).
This preserves the differential entropy.
These densities exist by the finite joint density of \(Y_{F\cup\{x\}}\), folding into unit intervals and then taking the finite-to-one image.

For each bounded function of \(X_U\) the conditional expectation given \(Y_H,Z_F\) is already its conditional expectation given the list on the right of (10).
Subtract the latter and test against a bounded function of \(Y_H\) times a character of \(Z_F\).
For a character indexed outside \(\mathcal K_0\) the integral is zero by the same integration outside \(U\).
For one in \(\mathcal K_0\) the test is in the smaller conditioning list.
These tests suffice by uniqueness of Fourier coefficients on the finite torus, for instance by uniform approximation of continuous functions by trigonometric polynomials.
This proves (10).

Subtracting any vector from \(W_H+v(\mathcal K_0)\) in the definition of \(\theta\) only translates its conditional law by a known amount modulo one.
Dropping the conditioning and unfolding the fractional part can only increase the entropy, the latter by the conditional entropy of the integer part.
The variance comparison in (2) and taking the infimum give the first bound of (11).
For the other bound, take the normalized residual defining \(\rho\).
Condition on all uniform inputs in use and on the component of the smooth independent inputs orthogonal to this direction, as in (2).
This determines the conditioning list in (10), including the real observations.
Along the remaining line the argument before taking a fractional part has slope \(\rho\).
The expected integral of the absolute derivative of its conditional density is at most \(2\pi/\rho\), by exactly the directional integral bound for \(p\) used in (2) with the change of scale.
Periodizing does not increase this bound.
A continuous piecewise differentiable density on the circle has supremum at most one plus the integral of the absolute derivative, by starting at a point of value at most one.
The entropy lower bound by minus the logarithm of the supremum and Jensen's inequality give (11).
Thus finite observation costs depend on the exact integer combinations confined to the observed input coordinates, even though (2) itself uses a real span.

### Scope of the test

The group of sites in the last example is torsion-free, the displacement operators are its regular shifts, and the absolute coefficients are fixed throughout.
The sign multipliers depend on the site.
The trace includes the average over the field, and the matrix lies outside the constant-coefficient problem in the Task.
In particular the example cannot show divergence on a torsion-free group-ring matrix.

For [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), (3)–(6) identify exactly where a finite entropy argument can lose the logarithmic integral.
The [cycle counts in S7](../strategies/Yin_S_A0007.md#route) and the [weighted circle test in C1894](../claims/Yin_C_A1894_v1.md#a-model-with-ordinary-integer-gram-matrices) motivated retaining the entire integer map on independent site inputs.
Unlike the determinantal sample in [C1631](../claims/Yin_C_A1631_v1.md#law-order-and-pattern-matrix), the discrete variables here are the integer parts of those linear outputs.
The proof uses integer coefficients before prediction and avoids replacing the original trace by a trace on an approximating quotient.
The finite quotients in the test only index varying coefficients.
The estimates in (4) use no torsion restriction.
The unresolved issue is whether exact repetition of the signed coefficients under every translation on a torsion-free group limits the information in (5).
An argument based on stationarity, the finite alphabet and the fixed displacement list alone should be set aside.
A reason to reopen this route would be a comparison of the finite conditional entropies at different centers that uses exact translation of the same signed rows and fails for the periodic signs above.

## Current assessment

[Selected decision](#decision-reviewed-integer-parts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:49 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy criterion and endpoint comparison, integer observations, stationary fields with injective operators and adjoints, and all restrictions of the examples. |
| argument | [Argument](#argument) | The complete argument including (1)–(11), stationarity, the finite transitive actions, the lattice calculation and both entropy bounds. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Column distances for an invariant order and the closed path argument adapted here. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Reduction to injective tests on the torsion-free class for the original two questions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Boundedly invertible sparse matrices of growing size at a fixed alphabet with superlinear negative logarithm. |
| dependency | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Matching decomposition, placement of the permutation network and determinant under triangular elimination. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The permutation construction including its attribution to Leiserson. |
| support | [C1894](Yin_C_A1894_v1.md#a-model-with-ordinary-integer-gram-matrices) | Comparison with integral Gram matrices at a different trace. |
| support | [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix) | Comparison with entropy of a determinantal sample. |
| support | [S7](../strategies/Yin_S_A0007.md#route) | Motivation only, the comparison here uses independent continuous inputs. |

### Decision reviewed-integer-parts

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:54 |
| status | proved |
| reason | I accept the proof. The order of the two limits in (5) is essential. The examples with fixed absolute coefficients have nonconstant signs, with the trace averaged over the field. The entropy and integer tests leave the constant-coefficient questions open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entropy criterion and endpoint comparison, integer observations, stationary fields with injective operators and adjoints, and all restrictions of the examples. |
| argument | [Argument](#argument) | The complete argument including (1)–(11), stationarity, the finite transitive actions, the lattice calculation and both entropy bounds. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Column distances for an invariant order and the closed path argument adapted here. |
| dependency | [C1397](Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Reduction to injective tests on the torsion-free class for the original two questions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Boundedly invertible sparse matrices of growing size at a fixed alphabet with superlinear negative logarithm. |
| dependency | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Matching decomposition, placement of the permutation network and determinant under triangular elimination. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | The permutation construction including its attribution to Leiserson. |
| support | [C1894](Yin_C_A1894_v1.md#a-model-with-ordinary-integer-gram-matrices) | Comparison with integral Gram matrices at a different trace. |
| support | [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix) | Comparison with entropy of a determinantal sample. |
| support | [S7](../strategies/Yin_S_A0007.md#route) | Motivation only, the comparison here uses independent continuous inputs. |
| review | [R1972](../audits/reviews/Yin_R_A1972_v1.md#finding) | Independent check of the full statement and argument including (1)–(11), all trace and entropy conventions, and all five direct dependencies. |
