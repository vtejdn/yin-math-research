---
author: Yin
---

# Exponentially small singular values of finite sections in cyclic extensions

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
The [angle estimate in C534](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero) controls the upper limit of the logarithm per site.
Here we compute the limit after removing a fixed amount of the smallest singular values.
This bounds the mass below exponential thresholds and isolates the part of the positive spectrum still needed for the [linear bound of C563](Yin_C_A0563_v1.md#tests-for-individual-and-uniform-bounds).
A separate example shows that this last part matters even when both angles have finite logarithms.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with a faithful normal tracial state, \(\alpha\) a trace-preserving automorphism and \(\mathcal N=\mathcal M\rtimes_\alpha\mathbb Z\), with implementing unitary \(t\) satisfying \(txt^{-1}=\alpha(x)\).
Use the crossed product trace and sum traces on matrix diagonals, without renormalizing on projections.
Write \(\operatorname{tr}\) for the applicable trace.
The group case uses left convolution and group traces for \(K\le K\rtimes_\alpha\mathbb Z\).

For a bounded matrix \(Z\) with input of trace \(b\) use the [decreasing singular values and initial logarithmic integral of C524](Yin_C_A0524_v1.md#statement),
\[
 \mu_y(Z)=\inf\{u\ge0:\operatorname{tr}\mathbf1_{(u,\infty)}(|Z|)\le y\},
 \qquad
 J_Z(c)=\int_0^c \log\mu_y(Z)\,dy\qquad(0\le c\le b).
\]
Use \(J_Z(0)=0,\ \log 0=-\infty\).
Let \(\operatorname{rk}Z\) denote the trace of the range projection.
Then \(\mathcal P(Z)=J_Z(\operatorname{rk}Z)\) is the logarithm with zero omitted.
The ordinary logarithm \(\ell(Z)=J_Z(b)\) includes any mass at zero.
Write \(L(Z)\) for the integral of \(\log^- u=\max(0,-\log u)\) over the positive singular values.

### The limit and exponential thresholds

For \(k\ge1,\ w\ge1\) take \(A_i\in M_k(\mathcal M)\) for \(0\le i\le w\) and zero otherwise.
Set
\[
 T_s=\sum_{i=0}^w s^i A_i t^i,\qquad
 F_N=\big(\alpha^{-i}(A_{i-j})\big)_{0\le i,j<N},\qquad
 M=\max\left(1,\sum_{i=0}^w\|A_i\|\right).
\]
Assume that \(T_1\) is injective.
For \(x\le0,\ h\ge0\), put
\[
      f(x)=\ell(T_{\exp x}),\qquad
      g(h)=\inf_{x\le0}\big(f(x)-hx\big).
\]
Then for every **fixed** \(h\ge0\),
\[
             \lim_{N\to\infty}\frac{J_{F_N}(Nk-h)}{N}
                            =g(h),                                 \tag{1}
\]
allowing \(-\infty\).
Use \(Nk\ge h\).
For a pencil, \(w=1\), one also has
\[
             J_{F_N}(Nk-h)\ \ge\ N g(h)-h\log M .                   \tag{2}
\]
If \(f(0)>-\infty\), \(f\) is finite, convex and nondecreasing on this half-line.
For \(0<r<1\) its one-sided derivatives satisfy
\[
 \begin{split}
 f'_-(\log r)
   &\le \liminf_N\operatorname{tr}\mathbf1_{[0,r^N)}(|F_N|)\\
   &\le \limsup_N\operatorname{tr}\mathbf1_{[0,r^N]}(|F_N|)
   \le f'_+(\log r).
 \end{split}                                                       \tag{3}
\]
There is **no division by \(N\)** in (3).
For \(T_s=U-st\) with central \(t\), the two derivatives are the Brown masses of the open and closed disks of radius \(r\) about zero for \(U\), with total mass \(k\).
Thus the two spectral counts converge to the same disk mass at every continuity radius in \((0,1)\).

### What the two angles determine

For the injective pencil \(A+sBt\) use [C534, (1)–(5)](Yin_C_A0534_v1.md#statement).
In detail let \(K_Z=\pi_{\ker Z}\), let \(\operatorname{lp}Z\) be the range projection, and form
\[
 \begin{split}
 X_0=Y_0&=0,\qquad X_{j+1}=K_{(I-Y_j)A},\qquad
              Y_{j+1}=\operatorname{lp}\big(B\alpha(X_{j+1})\big),\\
 X&=\bigvee_j X_j,\quad Y=\bigvee_j Y_j,\quad
 d_N=\operatorname{tr}X_N,\quad d=\operatorname{tr}X=\operatorname{tr}Y,\\
 R&=B\alpha(X),\qquad S=(I-Y)A .
 \end{split}
\]
One has \(\operatorname{rk}F_N=Nk-d_N\), and
\[
        g(d)=\mathcal P(R)+\mathcal P(S),\qquad
        J_{F_N}(Nk-d)\ge (N-1)\mathcal P(R)+N\mathcal P(S).          \tag{4}
\]
A term with zero multiplier contributes zero.
The positive singular values omitted from \(J_{F_N}(Nk-d)\) account for exactly the smallest \(d-d_N\) units of positive mass.
In particular, put
\[
                b_N=\int_{Nk-d}^{Nk-d_N}\log^-\mu_y(F_N)\,dy .
\]
Then
\[
 \sup_{N\ge1} L(F_N)/N<\infty
       \quad\Longleftrightarrow\quad
      g(d)>-\infty\ \text{ and }\ \sup_{N\ge1} b_N/N<\infty .        \tag{5}
\]
If \(g(d)>-\infty\) one has
\(\mathcal P(F_N)=N g(d)-b_N+o(N)\), using \(-\infty\) whenever \(b_N=\infty\).
If \(g(d)=-\infty\), then \(\mathcal P(F_N)/N\to-\infty\).
In particular when the input projections stabilize, \(\mathcal P(F_N)/N\) always converges to \(g(d)\).

When \(A,B\) are of determinant class, finiteness of \(g(d)\) is equivalent to finiteness of both angle logarithms
\[
               \mathcal P((I-\alpha(X))K_B),\qquad
               \mathcal P(YK_{A^*}).
\]
For integral group coefficients, either obstruction on the right of (5) suffices for an individual failure of determinant class in the corresponding group class by [C563, (4)](Yin_C_A0563_v1.md#consequences-on-products).
This implication allows a change of group and retains torsion-freeness in the torsion-free case.

### A corresponding formula for powers

For any bounded \(U\in M_k(\mathcal M)\), set
\[
 P=\bigvee_{n\ge1}K_{U^n},\qquad Q=I-P,\qquad q=\operatorname{tr}Q,
 \qquad D=PUP,\quad C=QUQ
\]
on the respective corners.
The subspace \(P\) is invariant under \(U\), the map \(C\) is injective on \(Q\), and
\[
 \begin{split}
       \lim_{N\to\infty} J_{U^N}(q)/N&=\mathcal P(C),\\
       \mathcal P(U^N)&=\mathcal P(D^N)+e_N,\qquad
              N\mathcal P(C)\le e_N\le J_{U^N}(q).
 \end{split}                                                       \tag{6}
\]
Here \(e_N\) is a separately defined logarithmic integral.
In particular \(\sup_{N\ge1}L(U^N)/N\) is finite exactly when \(\mathcal P(C)>-\infty\) and \(\sup_{N\ge1}L(D^N)/N\) is finite.
The logarithm of \(C\) is also that of the restriction of \(U\) to \(\bigcap_{n\ge1}\overline{\operatorname{ran}U^n}\), with its inherited trace.

For the monic pencil \(U-st\) with central variable, \(g(d)=\mathcal P(C)\).
In this case \(\mathcal P(F_N)=\mathcal P(U^N)+o(N)\), with a finite nonnegative correction specified in (14) below.
When \(\mathcal P(C)>-\infty\) one has \(b_N=-\mathcal P(D^N)+o(N)\), allowing infinite costs on both sides.

### A faithful noncanonical example

There is an injective unital \(*\)-representation of the complex group algebra of the free group \(F\) on four generators into a countable product of finite matrix algebras with a faithful normal tracial state such that every finite matrix over the algebraic group ring \(\overline{\mathbb Q}F\) has finite \(\mathcal P\).
In that representation there is a size-six integral pencil with independent central cyclic unitary, boundedly invertible at radius one, such that
\[
              g(d)>-\infty,\qquad
              \sup_{N\ge1} b_N/N=\infty .                          \tag{7}
\]
Every \(b_N\) is finite.
There is also a bounded rational expression \(U\) with coefficients in \(\mathbb Q(\mathrm i)\) in the represented generators for which \(\mathcal P(C)>-\infty\) in (6) and \(\sup_{N\ge1} L(D^N)/N=\infty\), with every \(L(D^N)\) finite.
The trace differs from the group trace on a generator.
This leaves open whether the separate obstruction in (7) occurs with the group trace.

## Argument

### Singular values and Brown projections

We record the source inputs for the analytic bounds.
A bounded search on 14 December 2026 UTC for singular Toeplitz sections, Fuglede–Kadison determinants, logarithmic majorization and roots of powers did not supply the stated limit in this setting.
We use the following singular value and invariant subspace results.
The formulas for the sections and the separation example are project arguments.

For bounded operators in a finite tracial algebra the product inequality is
\[
                      J_{UV}(a)\le J_U(a)+J_V(a).                   \tag{8}
\]
We checked [Fack and Kosaki, FK86, Theorem 4.2(ii), printed p. 286, PDF p. 19](../literature/pdf/FK86.pdf#page=19).
Their \(\Lambda_a\) is \(\exp J(a)\) by the definition preceding (5) on that page.
Bounded operators satisfy their condition (5), and the trace need not be normalized.
Taking logarithms gives (8) even with zero determinants.
Also, compression on the input or output cannot increase the decreasing singular values.
If \(\operatorname{rk}(U-V)\le\delta\), then \(\mu_{y+\delta}(U)\le\mu_y(V)\) in range.
Indeed intersect the spectral space of \(|U|\) strictly above a threshold with the kernel of the difference and compare by orthogonal projection with the corresponding space for \(|V|\), as in [C530](Yin_C_A0530_v1.md#the-cyclic-shift-and-the-lower-triangular-matrix).
The same comparison without an intersection works for a compression.
Replacing the lost dimension by a change in threshold by \(\|U-V\|\) instead gives \(|\mu_y(U)-\mu_y(V)|\le\|U-V\|\).
Consequently \(J_U(a)\) is upper semicontinuous in \(U\) in norm, by first capping the logarithm below.

We use the ordinary logarithm \(\ell\) for the [bounded product formula](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [bounded triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
For maps between matching projection ranges we use polar isometries to identify the ranges and the corresponding inputs and use inherited traces.
The logarithms agree with \(\mathcal P\) when the maps are injective on those inputs.

For the Brown projection argument an algebra with a faithful normal tracial state may be embedded trace-preservingly into a \(\mathrm{II}_1\) factor.
Indeed form its tracial free product with two copies of \(L^\infty(\mathbb T)\) with Haar probability measure using the [reduced words of C421](Yin_C_A0421_v1.md#the-two-systems-of-copies).
For the generating unitary \(v\) of the first circle, conjugation by \(v^n\) tends weakly to zero on the orthogonal complement of the first circle in trace \(L^2\).
To see this use reduced words with at least one letter outside that circle and integral powers as the circle letters.
Their two outer powers of \(v\), allowing exponent zero, are changed by \(n,-n\).
The resulting word is orthogonal to each fixed such word eventually by the tensor word decomposition.
Density and unitarity give the weak convergence.
Thus every central vector belongs to the first circle space and likewise to the second, so it is scalar.
The free product is therefore an infinite-dimensional finite factor.
We only need the algebra generated by finitely many coefficients and can use its separable trace space.
When applying this to a matrix algebra with total trace \(k\), normalize by \(k\) for the embedding and restore the original scale throughout.

For a bounded \(H\) write \(\nu_H\) for the Brown measure multiplied by the total trace of its algebra, so that
\[
                 \ell(H-\lambda)=\int\log|z-\lambda|\,d\nu_H(z)
                       \qquad(\lambda\in\mathbb C).
\]
We checked [Haagerup and Schultz, HS07, Theorem 2.7(ii), (2.17), author edition p. 8](../literature/pdf/HS07--author.pdf#page=8) for this logarithmic potential.
Under trace-preserving inclusion it gives the same measure by uniqueness.
In the factor, for a Borel set \(E\) there is an invariant projection \(p\) for \(H\) with trace \(\nu_H(E)\).
The compressions to \(p,1-p\) have Brown measures \(\nu_H|_E,\nu_H|_{\mathbb C\setminus E}\) with inherited traces.
This follows from [HS09, Main Theorem 1.1 and footnote, printed p. 20](../literature/pdf/HS09.pdf#page=2) for the two concentrations and the trace, and [Proposition 6.5, (6.11), printed p. 69](../literature/pdf/HS09.pdf#page=51) for their weighted sum under normalized traces.
A zero corner has zero mass.
We checked these published passages and the conventions on pp. 19–20 against the application here.
The indicated FK86, HS07 and HS09 statements are used as external results after statement and hypothesis checks, without a new audit of their full proofs.

### An upper bound from the change of radius

Write \(F_N(s)\) for \(F_N\) with \(A_i\) replaced by \(s^i A_i\).
For \(s\in(0,1]\) let \(D_s\) be the block diagonal with entries \(s^i I_k\), \(0\le i<N\).
Then \(F_N=D_s^{-1} F_N(s) D_s\).
The full logarithms of \(D_s^{-1}\) and \(D_s\) cancel.
Deleting the lowest \(h\) units of mass from each can raise the sum by at most \(-(N-1)h\log s\), since \(D_s^{-1}\ge I\) and \(D_s\ge s^{N-1}I\).
Thus (8) gives
\[
           J_{F_N}(Nk-h)
             \le J_{F_N(s)}(Nk-h)-(N-1)h\log s.                    \tag{9}
\]
The singular laws of \(F_N(s)\) divided by \(N\) converge weakly to the singular law of \(T_s\).
This is the [finite path argument of C534](Yin_C_A0534_v1.md#truncation-on-the-cyclic-quotient) for width \(w\).
In a Gram moment of order \(j\) the heights at distance more than \(2jw\) from both ends give the full moment on each diagonal block after tracing, by the formula for the crossed product and trace invariance under \(\alpha\).
After division by \(N\) the other heights contribute \(O_j(1/N)\), by the common norm bound.
Polynomial approximation on the common bounded interval for the Gram spectra proves the assertion.

For \(0<\epsilon<1\), \(J_{F_N(s)}(Nk-h)\) is at most the integral of \(\log\max(\epsilon,u)\) over the entire singular law minus \(h\log\epsilon\).
Divide (9) by \(N\), take the upper limit and then let \(\epsilon\downarrow0\).
The result is at most \(f(\log s)-h\log s\), proving the upper bound in (1).

### A central pencil with an invertible value

For a pencil put \(B_0=Bt\) in the crossed product, and for now work with any two bounded square matrices \(A,B_0\) in a finite tracial algebra of total trace \(k\).
Use the constant lower bidiagonal sections \(G_N\) with diagonal \(A\) and subdiagonal \(B_0\).
For the crossed product these have the same singular laws as \(F_N\).
Left multiplication by the diagonal of \(t^{-i}\) and right multiplication by that of \(t^j\) give the blocks defining \(F_N\).
Use
\[
 F(x)=\int_{\mathbb T}\ell(A+e^x\omega B_0)\,dm(\omega),
             \qquad G(h)=\inf_{x\le0}\big(F(x)-hx\big),
\]
where \(m\) is Haar probability measure.
For the crossed product \(F=f\), since multiplying the implementing unitary by a scalar phase preserves the trace.
Put \(M_0=\max(1,\|A\|+\|B_0\|)\).

Suppose first \(T=A+B_0\) has bounded inverse and set \(H=T^{-1}B_0\).
Then \(A+zB_0=T(I-H+zH)\).
By bounded multiplicativity and the Brown potential, followed by the scalar circle mean,
\[
        F(x)=\ell(T)+\int\log\max(|1-z|,e^x |z|)\,d\nu_H(z).        \tag{10}
\]
Indeed the potential for the second factor is the integral of \(\log|1-z+e^x\omega z|\), by factoring out the scalar \(e^x\omega-1\) when nonzero.
At \(e^x\omega=1\) the factor is the identity.
The positive parts are uniformly bounded on the compact support of the Brown measure at each fixed \(x\).
Thus the [circle integration used in C534](Yin_C_A0534_v1.md#a-measure-for-the-central-pencil) applies by nonnegative integration to the negative parts as well.
The maximum in (10) is bounded away from zero at each fixed \(x\), by \(|1-z|+|z|\ge1\).
It follows that \(F\) is finite, convex and nondecreasing, with Lipschitz constant \(k\).

Fix \(0<r\le1\) and let \(E\) be either of the sets
\[
                  |1-z|<r |z|,\qquad |1-z|\le r|z|.
\]
Take the Haagerup–Schultz projection \(p\) of \(H\) described above for \(E\), let \(b=\nu_H(E)\), and let \(p'=\operatorname{lp}(Tp)\).
The decompositions on the input by \(p\) and output by \(p'\) make \(T,A,B_0\) upper triangular since \(p\) is invariant for \(H\).
The two diagonal maps \(T_1,T_2\) of \(T\) in this decomposition are boundedly invertible between the corresponding subspaces.
Indeed \(T\) restricts to an isomorphism of the first spaces and induces an isomorphism on their quotients, identified with the orthogonal complements.
Write \(H_1,H_2\) for the corresponding diagonal compressions of \(H\).
Two relevant diagonal maps are
\[
           B_0p=T_1 H_1,\qquad
           (1-p')A(1-p)=T_2 (I-H_2).
\]
On \(E\) one has \(|z|\ge1/(1+r)\), and off \(E\) one has \(|1-z|\ge r/(1+r)\).
Thus these maps have finite ordinary logarithms on their respective inputs by the Brown potentials, so they are injective with dense range.
Denote these logarithms by \(b_1,b_2\).
The triangular formula for \(T\), and multiplicativity on the two pairs of spaces, give
\[
 \begin{split}
 b_1+b_2
    &=\ell(T)+\int_E\log|z|\,d\nu_H(z)
                  +\int_{E^c}\log|1-z|\,d\nu_H(z)\\
    &=F(\log r)-b\log r=G(b).
 \end{split}                                                       \tag{11}
\]
For the last equality the expression with \(x\) in place of \(\log r\) on the last line is at least this sum for every \(x\le0\), by the two entries of the maximum in (10).

In \(G_N\), retain the inputs in \(p\) at heights \(0,\ldots,N-2\) and all inputs in \(1-p\).
Retain the outputs in \(p'\) at heights \(1,\ldots,N-1\) and all outputs in \(1-p'\).
These two spaces have trace \(Nk-b\).
The compressed map has upper triangular form relative to the two groups of coordinates.
Its first diagonal map is upper triangular in height with \(N-1\) diagonal copies of \(B_0p\).
Its second is lower triangular in height with \(N\) copies of \((1-p')A(1-p)\) on the diagonal.
Thus the triangular formula and singular value comparison with the full map give
\[
       J_{G_N}(Nk-b)\ \ge\ (N-1)b_1+N b_2
                  \ \ge\ N G(b)-b\log M_0 .                       \tag{12}
\]
Here \(b_1\le b\log M_0\).
This estimate does not require a bound on \(T^{-1}\).

We explain why (12) covers every \(0\le b\le Nk\).
For \(0<r<1\), the two possible masses are the left and right derivatives of \(F\) at \(\log r\) by (10).
Between them \(G(b)=F(\log r)-b\log r\) by the supporting line inequality for convex functions.
Since \(J_{G_N}(Nk-b)\) is concave in \(b\), (12) follows there by interpolation.
For \(b\ge F'_-(0)\), \(G(b)=F(0)\).
Use the strict cut with \(r=1\) and delete the extra mass, losing at most its size times \(\log M_0\).
Finally set \(\beta=\nu_H(\{1\})\).
For \(b<\beta\) one has \(G(b)=-\infty\), by the contribution \(x\beta\) of this atom and an upper bound on the other terms as \(x\to-\infty\).
At \(b=\beta\) use the decreasing limit of the masses of the closed cuts as \(r\downarrow0\).
The initial integrals are continuous under this limit by monotone convergence after subtracting their integrands from \(\log M_0\).
The infimum \(G(b)\) is right continuous because it is nondecreasing and is the infimum of continuous affine functions.
All intermediate \(b\) are covered, since for \(\beta<b<F'_-(0)\) the function \(F(x)-b x\) tends to infinity at \(-\infty\) and achieves a minimum at an interior point.
Indeed the slopes there tend to \(\beta\) at \(-\infty\) by (10).

### Removing the invertibility assumption

Return to \(B_0=Bt\) and \(T=T_1=A+B_0\) assumed injective.
For \(h\) with \(g(h)=-\infty\) the lower estimate is empty.
For the other \(h\) all \(f(x)\) are finite.
More generally, whenever \(f(0)>-\infty\), [C534, (6)](Yin_C_A0534_v1.md#transfer-and-a-central-parameter) gives finiteness, convexity and the Lipschitz bound \(k\).
Apply it to \(A,B_0\) over the crossed product with a new independent central cyclic variable.
The matrices on each circle have the singular law of \(T_{\exp x}\), and the injectivity at all positive radii follows from C534, (2).

Assume now \(f(0)>-\infty\).
The polar part \(V\) of \(T\) is a unitary by injectivity and finiteness of the trace.
For nonreal \(\eta\), replace \(A\) by \(A+\eta V\).
The value at one becomes \(V(|T|+\eta I)\) and has a bounded inverse.
Use \(G_N^\eta,F_\eta,G_\eta\) for the corresponding sections, circle means and infima.
There are nonreal \(\eta_j\to0\) with
\[
                      F_{\eta_j}(x)\longrightarrow f(x)
                         \quad\text{locally uniformly on }(-\infty,0].
                                                                    \tag{13}
\]
To prove this fix \(x\).
As a function of \(\eta\), the mean \(F_\eta(x)\), with \(F_0(x)=f(x)\), is upper semicontinuous and satisfies the disk mean inequality.
Indeed regularize the logarithm of each singular value \(u\) by \(\frac12\log(u^2+\epsilon)\), apply [C468, the regularized comparison](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) in \(\eta\) and integrate in the phase.
The regularizations are continuous and decrease to the indicated function, bounded above on compact sets.
For any finite set of \(x\)'s the sum of those means has the same properties.
Take the first \(j\) points of a countable dense list.
On a sufficiently small circle of radius below \(1/j\), each mean is at most its value at zero plus \(1/j^2\).
There is a nonreal point of the circle where the sum is at least the sum at zero minus \(1/j\), by the mean inequality.
Each individual deficit is then at most \(2/j\).
This proves convergence on the list, hence (13) by the common Lipschitz bound.

For \(h<Nk\) with \(g(h)\) finite take \(h<h'\le Nk\).
Since \(f(x)\ge g(h)+hx\), there is \(x_0<0\) with
\[
                  \frac{f(0)-f(x_0)}{-x_0}<h'.
\]
This strict inequality persists for \(F_{\eta_j}\) by (13).
By convexity every secant slope to the left of \(x_0\) is then less than \(h'\).
Thus the infima for \(h'\), both before and after the perturbations for large \(j\), can be taken over the single compact interval \([x_0,0]\).
It follows that \(G_{\eta_j}(h')\to g(h')\).
Apply (12) at \(h'\), using \(M_0\le M+|\eta_j|\), and take the upper limit on the left by norm upper semicontinuity at this fixed \(N\).
The unperturbed sections have the law of \(F_N\), giving
\[
                  J_{F_N}(Nk-h')\ge N g(h')-h'\log M .
\]
Let \(h'\downarrow h\) using monotone convergence as in (12) and right continuity of \(g\).
For \(h=Nk\) the bound follows from \(g(h)\le f(0)\le k\log M\).
This proves (2), and proves (1) for pencils together with (9).

### Wider bands

For \(w>1\) use the pencil with \(w\) input blocks \(x_0,\ldots,x_{w-1}\), first output and remaining outputs
\[
           \sum_{i=0}^{w-1}A_i x_i+sA_w t x_{w-1},
                \qquad x_i-stx_{i-1}\quad(1\le i<w).
\]
Its auxiliary block is lower triangular with identity diagonal, so eliminating it gives \(T_s\) and identity blocks, up to invertible factors of ordinary logarithm zero by the triangular formula.
In particular the pencil is injective at one and has the same \(f\).
This is the [linearization of C534](Yin_C_A0534_v1.md#passing-determinant-class-to-the-extension) with the last power in the first output.

For the length \(N\) sections make the diagonal unitary changes used before (10), so the coefficient of degree \(i\) is \(A_i t^i\) multiplying the \(i\)-th power of the lower shift on \(N\) sites.
After grouping sites of each input type, the same elimination takes the enlarged section to \(F_N\oplus I_{(w-1)Nk}\) up to those unitary changes.
Indeed the lower shift has norm at most one, and replacing \(t\) by this shift times \(t\) in the displayed system at \(s=1\) computes exactly the lower diagonals.
The auxiliary inverse is the finite sum of powers through degree \(w-2\) of the shift between successive auxiliary types, including the site shift and \(t\).
Its norm is at most \(w-1\).
Thus the left and right triangular eliminations and their inverses have norms bounded by a constant depending only on \(w,M\), and their full logarithms are zero.

For an invertible factor with full logarithm zero and the norms of the factor and its inverse bounded by \(C_0\ge1\), dropping mass \(h\) gives initial logarithm at most \(h\log C_0\).
Apply (8) to the eliminations in both directions.
Hence at mass \(wNk-h\) the two initial integrals are bounded above by each other plus \(O_{w,M}(h)\).
At this adjusted mass the initial integral after adding identity blocks lies between \(J_{F_N}(Nk-h)\) and \(J_{F_N}(Nk-h)+h\log M\).
Indeed one can keep all the added ones, and replacing any of them by original singular values can add at most this much.
These comparisons remain valid for infinite losses.
After division by \(N\) the pencil case gives (1).

### Counting singular values on the exponential scale

For \(f(0)>-\infty\), the larger pencil gives the same finiteness and convexity for \(f\), now with Lipschitz bound \(wk\).
Fix \(x=\log r<0\).
The function \(g(h)+hx\) for \(h\ge0\) has maximum \(f(x)\), attained exactly for \(h\in[f'_-(x),f'_+(x)]\).
Indeed equality in the infimum defining \(g\) at \(x\) is precisely the supporting line condition with slope \(h\).

For each \(N\), the concave function
\[
                       N^{-1}J_{F_N}(Nk-h)+hx,\qquad 0\le h\le Nk,
\]
is maximized at all values between the two spectral counts in (3).
In fact the integral keeps the largest \(Nk-h\) units of mass, and each additional unit removed changes its integrand contribution from \(N^{-1}\log u\) to \(x\).
Thus one removes all singular values below \(r^N\) and any amount at \(r^N\).
For a fixed \(h<f'_-(x)\) with \(h\ge0\), (1) gives eventually a strictly smaller value at \(h\) than at \(f'_-(x)\), so concavity excludes a maximizer at or below \(h\).
For \(h>f'_+(x)\) the same comparison excludes maximizers at or above \(h\).
This proves (3), including a zero lower derivative.

For a monic pencil \(U-st\) with central variable, the Brown potential and circle mean give
\[
                     f(x)=\int\log\max(|z|,e^x)\,d\nu_U(z).
\]
The mean is finite, and the formula with the ordinary logarithm also shows injectivity at radius one since a nonzero kernel would give \(-\infty\).
The left and right derivatives are the two disk masses by bounded convergence.
For a general pencil one may subtract the actual kernel traces \(d_N\) in (3) and subtract \(d\) from both limiting bounds to count only positive singular values.

### The untrimmed part and the two angles

For a pencil, the ranks and the equality for \(g(d)\) in (4) follow from [C534, (2), (4) and (5)](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero).
Indeed the constant lower bound for \(\ell(T_s)-d\log s\) there is its limit at zero.
For the sharper finite inequality of (4), use constant sections for \(A,Bt\), and make the same compression as in (12) with input \(p=X\), output \(p'=Y\).
By C534, \(AX\) has image in \(Y\), \(BtX=Rt\) is injective on \(X\) with dense range in \(Y\), and \(S\) is injective on \(I-X\) with dense range in \(I-Y\).
The triangular argument gives (4), now also allowing infinite negative logarithms for the diagonal maps.

The positive logarithmic parts in the initial integral of (4) are bounded by \(Nk\log M\).
Thus when \(g(d)\) is finite the loss there is bounded linearly by (2).
The remaining positive singular mass is exactly \(d-d_N\), contributing \(b_N\) to \(L(F_N)\) and at most \((d-d_N)\log M\) in positive logarithms.
This proves (5) and the stated expansion by (1).
If \(g(d)=-\infty\), the last upper bound on the positive part still applies, so (1) gives the claimed divergence.
The angle equivalence is [C534, (3)](Yin_C_A0534_v1.md#the-costs-of-the-projection-products) with both coefficient logarithms finite, and the product consequence uses (4) of [C563](Yin_C_A0563_v1.md#decision-initial) on exactly these sections.

### Powers and the invariant part generated by kernels

Use \(P,Q,C,D\) of (6), and write \(P_m=K_{U^m}\), \(\delta_m=\operatorname{tr}(P-P_m)\downarrow0\).
The action of \(U\) preserves the increasing union of the kernels, hence also its closure.
If \(e\) is the kernel projection of \(C\) inside \(Q\), then \((P-P_m)U\) is injective on \(e\).
Indeed a vector there sent to zero is carried by \(U\) into \(P_m\), hence belongs to \(P_{m+1}\) and is zero by orthogonality.
Thus \(\operatorname{tr}e\le\delta_m\) for every \(m\), proving injectivity on \(Q\).

Compression of \(U^N\) to \(Q\) gives \(C^N\) by invariance of \(P\).
Hence \(J_{U^N}(q)\ge N\mathcal P(C)\) by multiplicativity.
If \(q=0\) both sides are zero.
Set \(M_1=\max(1,\|U\|)\).
For \(q>0\) fix \(m\) with \(\delta_m<q\).
For \(N>m\) split
\[
                 U^N=U^m Q U^{N-m}+U^m P U^{N-m}.
\]
The second term has rank at most \(\delta_m\), since \(U^m P_m=0\).
In the first term \(Q U^{N-m}\) is \(C^{N-m}\) extended by zero, and multiplication by \(U^m\) raises each singular value by at most a factor \(M_1^m\), by comparison of the Gram operators.
Thus the rank comparison and product inequality (8) give
\[
 \begin{split}
 J_{U^N}(q)
  &\le \delta_m N\log M_1+(q-\delta_m)m\log M_1+
                                      J_{C^{N-m}}(q-\delta_m)\\
  &\le \delta_m N\log M_1+(q-\delta_m)m\log M_1+
                                     (N-m)J_C(q-\delta_m).
 \end{split}
\]
Divide by \(N\), take the upper limit and then let \(m\to\infty\).
Here \(J_C(q-\delta_m)\) tends to \(\mathcal P(C)\) by monotone convergence of the differences from the constant upper logarithm, proving the limit in (6).

For its second assertion put \(Z_N=\operatorname{lp}(D^N)\le P\), and take
\[
               e_N=\mathcal P\big((I-Z_N)U^N Q\big).
\]
The displayed map is injective on \(Q\) since projecting its output to \(Q\) gives \(C^N\).
Its logarithm lies between the stated bounds by the two compressions, first from \(U^N\) and then to \(C^N\).
On \(P\) the original map \(U^N\) equals \(D^N\).
Remove its kernel in \(P\) and split the output into \(Z_N\) and the range projection of \((I-Z_N)U^N Q\).
These exhaust the original range projection since \(Z_N\) is already in it and all other contributions are accounted for by the projected range.
The resulting triangular map has diagonal logarithms \(\mathcal P(D^N)\) and \(e_N\), proving (6).
The criterion for linear bounds follows since the positive logarithms of all these maps are bounded by \(Nk\log M_1\).
If \(\mathcal P(C)=-\infty\), the first limit and \(\mathcal P(D^N)\le Nk\log M_1\) force \(\mathcal P(U^N)/N\to-\infty\).

Finally apply the first limit in (6) to \(U^*\).
The positive singular measures and the kernel traces of the powers agree with those for \(U\) by polar decomposition, hence so do \(q\) and the limit.
The complementary projection in that calculation is onto \(\bigcap_n\overline{\operatorname{ran}U^n}\).
The intersection is invariant under \(U\), so taking the adjoint of the complementary compression of \(U^*\) gives the asserted restriction of \(U\).

### The exact metric cost for a monic pencil

For \(U-st\) with central variable one has \(X_n=K_{U^n}\) and \(Y_n=X_n\), directly from the recursion.
Thus \(d=k-q,\ R=-P,\ S=QU=C\) extended by zero, and (4) gives \(g(d)=\mathcal P(C)\).
In particular the Brown mass at zero is at least \(d\).
Indeed if it were smaller, the circle formula following (13) would give \(f(x)-dx\to+\infty\) as \(x\to-\infty\) by bounded convergence after division by \(x\), contrary to [C534, (4)](Yin_C_A0534_v1.md#bounds-and-the-limit-at-zero).
If the mass is larger than \(d\), the same calculation gives \(\mathcal P(C)=-\infty\).
At equality, subtract the atom from the circle formula and apply monotone convergence to get
\[
                        \mathcal P(C)=\int_{z\ne0}\log|z|\,d\nu_U(z).
\]

For every bounded \(U\) the full section logarithm has an explicit sublinear correction to the logarithm of the power.
For a bounded \(V\) on the same input define
\[
        h_N(V)=\frac12\operatorname{tr}_{K_{V^N}}
         \log\left(K_{V^N}\sum_{l=0}^{N-1}(V^l)^*V^l K_{V^N}\right)
\]
using the inherited corner trace and value zero on a zero corner.
Then
\[
           \mathcal P(F_N)=\mathcal P(U^N)+h_N(U)+h_N(U^*).         \tag{14}
\]
To see this, for \(N\ge2\) move the last input to the first position, retaining the remaining input order and the full output order.
Write the result as
\[
      \begin{pmatrix}0&B'\\ C'&J\end{pmatrix}
       =
       \begin{pmatrix}I&B'J^{-1}\\0&I\end{pmatrix}
       \begin{pmatrix}U^N&0\\0&J\end{pmatrix}
       \begin{pmatrix}I&0\\J^{-1}C'&I\end{pmatrix}.
\]
Here \(J\) has \(-I\) on the diagonal and \(U\) on the superdiagonal, with all other blocks zero.
Its logarithm is zero, and \(-B'J^{-1}C'=U^N\) by solving the lower equations from the final input \(x\), giving the preceding inputs \(U^{N-1}x,\ldots,Ux\).

Denote the two outside factors by \(L_0,R_0\) in order.
Both have logarithm zero.
The [complementary formula of C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) uses only bounded multiplicativity in the finite tracial algebra.
For right multiplication of the middle matrix by \(R_0\) it adds the logarithm of \(R_0^{-1}\) restricted to the kernel of the middle matrix.
For left multiplication by \(L_0\) it adds the logarithm of \(L_0^{-*}\) on the adjoint kernel, which was unchanged by the invertible right multiplication.
On the input kernel the inverse gives the graph just displayed.
On the adjoint kernel the inverse adjoint gives the coordinates \(y,U^*y,\ldots,(U^*)^{N-1}y\) by the adjoint equations.
The Gram operators of the two graph maps on these kernels give exactly the two terms in (14).
For \(N=1\) the identity holds directly.

For fixed \(m\le N\) the graph Gram operator defining \(h_N(V)\) is at least the corner identity.
Its compression to \(K_{V^m}\) has norm at most \(m\max(1,\|V\|)^{2m}\) since all higher powers vanish there.
On the whole corner its norm is at most \(N\max(1,\|V\|)^{2N}\).
The spectral space above the first bound meets \(K_{V^m}\) trivially, so its trace is at most \(\operatorname{tr}(K_{V^N}-K_{V^m})\).
Divide the logarithmic integral by \(N\), let \(N\to\infty\) and then \(m\to\infty\).
This gives \(0\le h_N(V)=o(N)\).
Consequently (14) has finite nonnegative error \(o(N)\) even if \(\mathcal P(U^N)=-\infty\).
If \(\mathcal P(C)>-\infty\), (5)–(6) now give \(b_N=-\mathcal P(D^N)+o(N)\), since the two finite costs bounding \(e_N\) there have the same limit after division by \(N\).

### Two nilpotent blocks with one longer chain

We modify the [rank-preserving perturbations of C511](Yin_C_A0511_v1.md#preserving-a-finite-list-of-base-ranks) and the [characteristic polynomial construction of C534](Yin_C_A0534_v1.md#divergence-of-the-second-projection-cost-with-a-finite-pencil-logarithm).
This time all the perturbed eigenvalues in a selected block remain zero.
The power that first vanished in the unperturbed block survives with very small norm.

Use the free group \(F\) on \(g_1,\ldots,g_4\), and on each finite-dimensional block use algebraic Hermitian matrices \(S_i\) to define
\[
             g_i\mapsto (S_i+\mathrm i I)(S_i-\mathrm i I)^{-1},
           \qquad U=S_1+\mathrm i S_2 .
\]
Thus \(S_i=\mathrm i(g_i-I)^{-1}(g_i+I)\) on these blocks, and the same expression holds using affiliated inverses in their product.
Enumerate all square matrices over \(\overline{\mathbb Q}F\), starting at index one.
Fix the first \(j\) tests.

We recall the precise finite-dimensional inputs.
For each test, [C511, (4)](Yin_C_A0511_v1.md#preserving-a-finite-list-of-base-ranks) gives an affine linearization of size \(s_l\) in the four Hermitian variables, with a triangular coefficient form
\(\left(\begin{smallmatrix}Y&X'\\0&Z'\end{smallmatrix}\right)\), using rectangular diagonal blocks.
The extra pivots are invertible, so constant rank for the linearization gives constant rank for the test.
As in C534, take an arbitrarily large common size \(n=n_j>16\sum_{l\le j}s_l^2\), strictly increasing with \(j\), with all \(Y\) of full row rank, all \(Z'\) of full column rank and \(U'=S_1+\mathrm i S_2\) having distinct nonzero eigenvalues.
Invertibility here adds only the nonvanishing of the nonzero determinant polynomial to the simultaneous minor test of C511.
In an algebraic eigenbasis, replace the diagonal of these eigenvalues by the [rank-one update of C534](Yin_C_A0534_v1.md#divergence-of-the-second-projection-cost-with-a-finite-pencil-logarithm) with characteristic polynomial \(x^n\).
The resulting \(U_0\) has rank \(n-1\), since \(U'\) was invertible.
Thus \(U_0\) is a single nilpotent Jordan block up to similarity.

We can assume \(\|U_0\|<1/4\).
Indeed scale the first two Hermitian variables of the original tuple by the same small positive rational before the update.
The witnessing minors remain nonzero except at finitely many scales as they were nonzero at one.
Scale the updated matrix by the same scalar, preserving the rank-one difference and the nilpotent type.
Replace the first two Hermitian variables by the Hermitian real and imaginary parts of \(U_0\), keeping the other two fixed.
By the [coordinate span argument of C511](Yin_C_A0511_v1.md#a-singular-pencil-with-large-spans-of-null-vectors), the coordinate columns of all vectors in \(\ker Y^*\) and \(\ker Z'\) at this tuple span an algebraic subspace \(E\subset\mathbb C^n\) of dimension at most \(16\sum_{l\le j}s_l^2\).
Indeed the changes to the individual Hermitian variables have rank at most two, so each kernel dimension is at most \(8s_l\), with at most \(s_l\) coordinate columns per vector in a basis.

Choose a nonzero algebraic column \(v\in E^\perp\), double the tuple and replace the first two Hermitian variables by the Hermitian parts of
\[
                    U_\eta=\begin{pmatrix}
                         U_0 & \eta vv^*\\ 0&U_0
                                  \end{pmatrix}
                         \qquad(\eta\in\mathbb R).
\]
At zero all test kernels in the preceding span calculation are doubled.
Both Hermitian changes vanish on \(E\oplus E\).
Thus the old kernels of the two indicated blocks persist and remain equal to the new ones for sufficiently small \(|\eta|\), by persistence of the minors at zero.
Also \(X'\) is unchanged on \(\ker Z'\).
The rank of the triangular coefficient form is the sum of the two diagonal ranks and the rank of \(\pi_{\ker Y^*}X'|_{\ker Z'}\), by projecting the image to the bottom output.
This proves constant rank for all the first \(j\) tests.
Require also \(\|U_\eta\|\le1/2\).

Although \(U_\eta^{2n}=0\), its \(n\)-th power has a single possibly nonzero block
\[
                    \eta\sum_{l=0}^{n-1}
                           U_0^l vv^* U_0^{n-1-l}.                  \tag{15}
\]
It is nonzero for every \(\eta\ne0\).
Indeed in a similarity taking \(U_0\) to the Jordan shift with ones on the superdiagonal, the \((1,n)\) entry of the sum is the trace of the transformed \(vv^*\), since the \(l\)-th term takes its \((l+1,l+1)\) entry there.
This trace is \(\|v\|^2>0\).

### The trace and the pencil in the example

As in the [faithful representation of C511](Yin_C_A0511_v1.md#the-faithful-representation-and-the-logarithmic-sums), also take for each \(j\) an algebraic unitary tuple of the above form with the words of reduced length at most \(j\) linearly independent and \(U\) invertible.
We can again impose \(\|U\|\le1/2\).
Scale the first two Hermitian coordinates by the same positive rational, avoiding the finitely many zeros of a witnessing nonzero minor of the array of word matrices.
The minor is rational in the scaling parameter and the Cayley denominators are invertible for real parameters.

On this additional block and on the doubled block for \(|\eta|\) in a sufficiently small closed neighborhood of zero, bound the first \(j\) negative logarithmic integrals by some finite \(C_j\ge0\), using normalized internal matrix traces.
This is possible by continuity of singular values and constancy of all the indicated ranks.
Increase \(C_j\) to bound also \(L(U)\) on the additional invertible block.
Give each of the two blocks weight
\[
                         w_j=2^{-j-3}/(1+C_j).
\]
After fixing the weight choose rational \(\eta_j>0\) in the neighborhood so small that
\[
               0<\|U_{\eta_j}^{\,n_j}\|\le
                       \epsilon_j:=\exp(-4n_j^3/w_j).
\]
This is possible by (15).
Give the remaining weight, at least \(3/4\), to a scalar block with \(S_1=1/2,\ S_2=S_3=S_4=0\).

Use the product of these matrix algebras and the weighted sum of the normalized traces.
This is a faithful normal tracial state, and the representation is injective by the independent word tests.
The real part of the trace at \(g_2\) is at most \(-1/2\) because its scalar value is \(-1\).
Every fixed algebraic test has finite \(L\) by the finite initial blocks and \(\sum_j 2w_j C_j<\infty\).
Rectangular matrices follow by zero padding.
The operator \(U\) is bounded by \(1/2\).
The projection \(P\) of (6) selects exactly the doubled nilpotent blocks.
On its complement \(\mathcal P(C)>-\infty\) by the additional choice of \(C_j\).
On \(P\), (15) gives
\[
                 \operatorname{tr}\mathbf1_{(0,\epsilon_j]}
                     (|D^{n_j}|)\ge \frac{w_j}{2n_j},
                \qquad L(D^{n_j})/n_j\ge 2n_j.                     \tag{16}
\]
For each fixed power \(U^m\) the graph comparison of [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) gives finite \(L(U^m)\).
Indeed its proof only needs finite graph equations and dimension in a finite tracial algebra.
Here they are over the represented algebraic group ring by the displayed inverse Cayley expressions, and all their bounded matrix tests have finite \(L\).
Thus \(L(D^m)\) is finite as well, since these are direct summands.

Use exactly the size-six integral pencil \(W(z)\) of the [two Hermitian variable construction of C534](Yin_C_A0534_v1.md#divergence-of-the-second-projection-cost-with-a-finite-pencil-logarithm).
It replaces \(\mathrm i\) by the real two-by-two matrix with columns \((0,1)^{\mathsf T},(-1,0)^{\mathsf T}\) in
\[
       \begin{pmatrix}z&-\mathrm i(1,\mathrm i)\\ V_0&D_0\end{pmatrix},
       \quad V_0=\binom{g_1+1}{g_2+1},\qquad
                   D_0=\operatorname{diag}(g_1-1,g_2-1).
\]
A constant unitary diagonalizes that two-by-two matrix.
The two resulting Schur complements are \(z+U,z-U^*\), keeping \(z\) unchanged.
Here \(D_0\) is boundedly invertible since \((g_i-1)^{-1}=(S_i-\mathrm i I)/(2\mathrm i)\) for \(i=1,2\), with both \(S_i\) bounded by \(1/2\).
The two Schur complements have uniformly bounded inverses on \(|z|=1\), so \(W(t)\) is boundedly invertible for an independent central cyclic unitary.

On each constituent block [C534, (10)](Yin_C_A0534_v1.md#the-lamplighter-pencil) gives \(\mathcal P(R)+\mathcal P(S)\) as the logarithm of the modulus of the lowest nonzero determinant coefficient, divided here by the internal dimension.
On a nilpotent block the modulus is \(|\det D_0|^2\), since the two monic Schur determinants are pure powers.
On an invertible block the modulus is \(|\det D_0|^2|\det U|^2\).
Their normalized logarithms are summable with the chosen weights by the bound on \(D_0^{-1}\), bounded norms and the choice of \(C_j\).
All projections in (4) are computed blockwise, and both individual positive logarithmic parts are summable by their common norm bound.
Thus \(g(d)>-\infty\).

Finally in the \(N\)-site sections the same diagonalization and elimination use diagonal copies of \(D_0\), leaving the sections of \(z+U,z-U^*\).
The [Schur graph comparison of C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) bounds the positive singular count of the full section from below by that of the first Schur section alone.
For the latter use inputs \(x_i=(-U)^{N-1-i}x\), \(0\le i<N\).
All outputs except the first vanish and the norm of the first is \(\|U^N x\|\).
These inputs retain the original coordinate \(x\) and realize the entire kernel when \(x\in\ker U^N\).
Dimension comparison and subtraction of the equal kernel traces therefore bound the positive count at any threshold from below by the corresponding count for \(U^N\).
Taking \(N=n_j\) and threshold \(\epsilon_j\) gives \(L(F_{n_j})/n_j\ge2n_j\) by (16).
Every finite section is itself an algebraic base test, so every \(b_N\) is finite.
Now (5) gives (7).

## Current assessment

[Selected decision](#decision-reviewed-exponential-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:12 |
| status | open |
| reason | The limit at every fixed removed mass, exponential counts, residual loss, powers, and noncanonical example await independent proof review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assertions (1)–(7), the finite estimates, power comparison and limits of the example. |
| argument | [Argument](#argument) | Whole argument including (8)–(16), the perturbation at the endpoint of the infimum, linearization, two graph costs and preservation of the algebraic tests. |
| dependency | [FK86](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(ii) and the preceding definition and condition (5), used at bounded inputs in (8). |
| dependency | [HS07 potential](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7(ii) and uniqueness of the Brown measure for bounded inputs. |
| dependency | [HS09 invariant projection](../literature/pdf/HS09.pdf#page=2) | Main Theorem 1.1 at a bounded operator in a tracial factor of type II1 for the two Borel cuts in (11). |
| dependency | [HS09 decomposition](../literature/pdf/HS09.pdf#page=51) | Proposition 6.5, (6.11), restoring the summed trace for the two restricted measures. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with ordinary logarithms, including determinant zero. |
| dependency | [HS07 triangular factors](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Ordinary logarithms of bounded triangular operators with inherited traces on projection ranges. |
| dependency | [C421](Yin_C_A0421_v1.md#the-two-systems-of-copies) | Scalar tracial free product and reduced words for the factor embedding. |
| dependency | [C524](Yin_C_A0524_v1.md#statement) | Singular value distributions, initial logarithmic integrals and the omitted-zero convention. |
| dependency | [C530](Yin_C_A0530_v1.md#the-cyclic-shift-and-the-lower-triangular-matrix) | Comparison after a change of small rank and after compression. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Disk inequality for regularized trace logarithms in the proof of (13). |
| dependency | [C534](Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) | Circle means, crossed product heights, exact section nullities, flags, logarithms near zero, the finite coefficient formula and the size-six pencil. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | From unbounded normalized losses of the same integral sections to individual divergence on the relevant group class. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the omitted-zero determinant under an invertible multiplier for (14), independent of the arithmetic hypothesis there. |
| dependency | [C511](Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | Simultaneous maximal ranks, coordinate spans, fixed-rank perturbations and word separation for the noncanonical example. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite tracial graph comparison for the powers of the inverse Cayley expressions in the example. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Schur comparison and subtraction of the full kernel in the finite section example. |

### Decision reviewed-exponential-sections

| Field | Value |
| --- | --- |
| date | 2026-12-14T06:26 |
| status | proved |
| reason | The triangular restrictions and Brown projections give the lower estimate. Weighted similarity gives the upper estimate at each radius. The complementary mass is explicit and can carry superlinear loss even with two finite angle logarithms for the separate faithful trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All assertions (1)–(7), the finite estimates, power comparison and limits of the example. |
| argument | [Argument](#argument) | Whole argument including (8)–(16), the perturbation at the endpoint of the infimum, linearization, two graph costs and preservation of the algebraic tests. |
| dependency | [FK86](../literature/pdf/FK86.pdf#page=19) | Theorem 4.2(ii) and the preceding definition and condition (5), used at bounded inputs in (8). |
| dependency | [HS07 potential](../literature/pdf/HS07--author.pdf#page=8) | Theorem 2.7(ii) and uniqueness of the Brown measure for bounded inputs. |
| dependency | [HS09 invariant projection](../literature/pdf/HS09.pdf#page=2) | Main Theorem 1.1 at a bounded operator in a tracial factor of type II1 for the two Borel cuts in (11). |
| dependency | [HS09 decomposition](../literature/pdf/HS09.pdf#page=51) | Proposition 6.5, (6.11), restoring the summed trace for the two restricted measures. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity with ordinary logarithms, including determinant zero. |
| dependency | [HS07 triangular factors](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Ordinary logarithms of bounded triangular operators with inherited traces on projection ranges. |
| dependency | [C421](Yin_C_A0421_v1.md#the-two-systems-of-copies) | Scalar tracial free product and reduced words for the factor embedding. |
| dependency | [C524](Yin_C_A0524_v1.md#statement) | Singular value distributions, initial logarithmic integrals and the omitted-zero convention. |
| dependency | [C530](Yin_C_A0530_v1.md#the-cyclic-shift-and-the-lower-triangular-matrix) | Comparison after a change of small rank and after compression. |
| dependency | [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Disk inequality for regularized trace logarithms in the proof of (13). |
| dependency | [C534](Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) | Circle means, crossed product heights, exact section nullities, flags, logarithms near zero, the finite coefficient formula and the size-six pencil. |
| dependency | [C563](Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | From unbounded normalized losses of the same integral sections to individual divergence on the relevant group class. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of the omitted-zero determinant under an invertible multiplier for (14), independent of the arithmetic hypothesis there. |
| dependency | [C511](Yin_C_A0511_v1.md#decision-reviewed-noncanonical-transfer) | Simultaneous maximal ranks, coordinate spans, fixed-rank perturbations and word separation for the noncanonical example. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite tracial graph comparison for the powers of the inverse Cayley expressions in the example. |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Schur comparison and subtraction of the full kernel in the finite section example. |
| review | [Independent finding R510](../audits/reviews/Yin_R_A0510_v1.md#finding) | All results for pencils, higher polynomials, powers, the remaining trace interval, perturbations and the noncanonical example. |
