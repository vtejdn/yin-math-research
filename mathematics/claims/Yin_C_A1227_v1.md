---
author: Yin
---
# A stationary potential for two-sided reflection and the order of the beta parameters

For a centered process confined to an interval, the mean loss through the upper end can be read from one convolution of the stationary law.
This gives optimal bounds within a factor of two for every interval.
The convolution also determines the limiting position and loss for power tails.
At exponent one the difference of the integrated tails supplies a drift parameter, even though the input has mean zero.

I derived these results for Yin on 22 December 2026 UTC from the stationary tests in [C1224](Yin_C_A1224_v1.md#decision-reviewed-asymmetric-loss), for the random walk associated with [A0006](../tasks/Yin_T_A0006_v2.md#contract) in [C1220](Yin_C_A1220_v1.md#estimates-without-a-tail-assumption).
For the Lévy model see [Andersen, Asmussen, Glynn and Pihlsgård, pp. 68–70](../literature/pdf/AAGP15.pdf#page=2).
Their [§15, in particular (195)](../literature/pdf/AAGP15.pdf#page=107) also uses varying test functions in stationary loss identities.
We prove the identity here by sampling and averaging positive parts, then identify the limiting laws by uniqueness of a potential.
The result for \(1<\alpha<2\) corrects the asymmetric pairing in [Example 8.8 and Theorem 12.1(b)](../audits/literature/AAGP15/Yin_U001.md#aagp15-u001).

## Statement

### Loss and position

Take a nonconstant real Lévy process \(X\) started at zero, with right-continuous paths having left limits, and specify its centered input by
\[
 \mathbb E e^{\mathrm i tX_s}
  =\exp\left(s\left[-\frac{\sigma^2 t^2}{2}
          +\int_{\mathbb R\setminus\{0\}}
              (e^{\mathrm i tz}-1-\mathrm i tz)\,\nu(dz)\right]\right),
 \qquad
 \sigma\ge0,\quad\int (z^2\wedge |z|)\,\nu(dz)<\infty .
\]
Here \(\nu\) is a positive measure.
For \(b>0\) reflect at zero and \(b\), writing
\[
             V_s=V_0+X_s+L_s-U_s\in[0,b].
\]
The right-continuous increasing regulators start at zero and increase only when \(V_s=0\) and \(V_s=b\), respectively, using the value after a jump.
Let \(\mu_b\) be the stationary probability law of \(V_s/b\), with initial value independent of the input.
Put \(\ell_b=\mathbb E U_1\) in stationarity.
This law exists uniquely and the expectation is finite.

The statements also apply to any nonconstant integrable centered random walk clipped at each step to \([0,b]\), with the expected upper loss per step.
In that case take \(\sigma=0\) and use as \(\nu\) the step law off zero.

Write, for \(d>0\),
\[
 \begin{split}
       P_\pm(d)&=\nu\{z:\pm z>d\},\qquad P=P_++P_-,\\
       R_\pm(d)&=\int_d^\infty P_\pm(s)\,ds,\qquad
       A(b)=\sigma^2/2+\int_0^b (R_-(d)+R_+(d))\,dd.
 \end{split}
\]
Use the limiting values at zero, possibly infinite.
On \([0,1]\) the following is an identity of measures in \(y\),
\[
 \ell_b\,dy=\frac{\sigma^2}{2b}\,\mu_b(dy)
  +\left[\int_{x>y} R_-(b(x-y))\,\mu_b(dx)
        +\int_{x<y} R_+(b(y-x))\,\mu_b(dx)\right]dy .                 \tag{1}
\]
The diagonal convention in the bracket is immaterial for Lebesgue measure.
In addition,
\[
 \begin{split}
   &\ell_b\ge \max\left(\int R_-(bx)\,\mu_b(dx),
                         \int R_+(b(1-x))\,\mu_b(dx)\right),\\
   &\frac{A(b)}{2b}\le\ell_b\le\frac{A(b)}{b}.                         \tag{2}
 \end{split}
\]
Both constants in the second line are sharp.

### The three limiting regimes

All limits below are as \(b\rightarrow\infty\).
Convergence of position laws is weak.
A positive function \(f\) is slowly varying at infinity if \(f(bd)/f(b)\rightarrow1\) for each \(d>0\).
The tail has exponent \(\alpha\) if \(P\) is eventually positive and \(b^\alpha P(b)\) is slowly varying.
In the second and third regimes assume \(P_\pm(b)/P(b)\rightarrow c_\pm\).

1. If \(A\) is slowly varying then
   \[
             \ell_b\sim A(b)/b,\qquad
             \mu_b\longrightarrow\text{uniform law on }[0,1].        \tag{3}
   \]
   This includes finite variance and exponent two.

2. At exponent \(1<\alpha<2\), put \(a=\alpha-1\) and use
   \[
      \rho=\tfrac12+\frac{\arctan((c_+-c_-)\tan(\pi\alpha/2))}{\pi\alpha},
      \qquad u=\alpha(1-\rho),\qquad v=\alpha\rho.
   \]
   With the usual beta integral \(B\) and the beta probability law having the first exponent at zero,
   \[
        \mu_b\longrightarrow\operatorname{Beta}(v,u),\qquad
        \frac{\ell_b}{bP(b)}
              \longrightarrow
               \gamma=\frac{c_- B(2-u,u)+c_+ B(2-v,v)}
                              {B(u,v)a(1-a)} .                        \tag{4}
   \]
   The extremes \(c_-=1\) and \(c_+=1\) are included.
   For the strictly stable input with \(\sigma=0\) and densities \(d_\pm |z|^{-1-\alpha}\) on the two half-lines, these formulas are exact at every \(b>0\), with \(c_\pm=d_\pm/(d_++d_-)\) and \(P(b)=(d_++d_-)/(\alpha b^\alpha)\).

3. At exponent one set
   \[
             H(b)=bP(b),\qquad
             \delta_b=\frac{R_-(b)-R_+(b)}{H(b)} .
   \]
   Along any sequence with \(\delta_b\rightarrow\delta\in\mathbb R\), necessarily \(c_+=c_-=1/2\).
   Put \(\rho=\tfrac12+\pi^{-1}\arctan(2\delta/\pi)\).
   Then
   \[
        \mu_b\longrightarrow\lambda_\rho:=\operatorname{Beta}(\rho,1-\rho),
        \qquad
        \frac{\ell_b-R_+(b)}{H(b)}
            \longrightarrow
                 \frac12\int_0^1\log\frac1{1-x}\,\lambda_\rho(dx).     \tag{5}
   \]
   If \(\delta_b\rightarrow+\infty\) along the sequence the limit position is one, and if \(\delta_b\rightarrow-\infty\) it is zero.
   In either of these two cases
   \[
                 \ell_b=\max(R_-(b),R_+(b))+o(H(b)).                  \tag{6}
   \]
   The arctangents in all formulas have values in \((-\pi/2,\pi/2)\).

## Argument

### Discrete balance and the sharp factors

For an integrable nonconstant centered step \(Z\), start with [C1224, (2)](Yin_C_A1224_v1.md#testing-the-position-by-positive-parts), including the stationary construction there.
Only centering, integrability and the presence of positive steps are needed for that identity.
With \(\mu\) the stationary law divided in position by \(b\), \(k\) the stationary upper loss, and \(R_\pm(d)=\mathbb E(\pm Z-d)_+\), we have for every \(0\le y\le1\)
\[
       k=\int_{x\ge y}R_-(b(x-y))\,\mu(dx)
                +\int_{x<y}R_+(b(y-x))\,\mu(dx).                     \tag{7}
\]
At equality the two values coincide by centering.
This is the stationary change of \((V-by)_+\), since the clipping at zero costs nothing and the clipping at \(b\) removes the upper loss.
The endpoint tests give the first line of (2) with equality in each integral.
Integrating (7) in \(y\) against Lebesgue measure gives \(bk\le A(b)\).

Instead integrate against the stationary law itself.
If \(Q,Q'\) are independent unscaled stationary positions, independent also of \(Z\), symmetry gives
\[
                2k=\mathbb E (|Z|-|Q-Q'|)_+ .                        \tag{8}
\]
For \(0\le z\le b\), the expectation of \((z-|Q-Q'|)_+\) is the integral of the square of \(s\mapsto\Pr(Q\le s\le Q+z)\).
This function is supported in \([0,b+z]\) and its integral is \(z\).
The expectation is therefore at least \(z^2/(b+z)\ge z^2/(2b)\).
For \(z\ge b\) the expectation is \(z-\mathbb E|Q-Q'|\ge z-b/2\) since
\[
          \mathbb E|Q-Q'|=2\int_0^b\Pr(Q\le s)\Pr(Q>s)\,ds\le b/2 .
\]
Both lower bounds equal or exceed \(b^{-1}f_b(z)\), where
\[
          f_b(z)=\int_0^b (|z|-s)_+\,ds
                 =\begin{cases}
                    z^2/2& |z|\le b,\\
                    b|z|-b^2/2& |z|\ge b .
                   \end{cases}
\]
Taking \(z=|Z|\) gives the lower bound in (2) since \(A(b)=\mathbb E f_b(Z)\) for this step.
The equiprobable steps \(\pm b\) send the process to independent endpoints and attain the lower bound.
Pure Brownian input attains the upper one by (1).

### Sampling the reflected path

Here are details justifying the passage from steps to the Lévy input.
For any right-continuous path with left limits starting at zero, work first on a fixed compact time interval.
For each \(\eta>0\) it has a finite partition into half-open intervals of oscillation at most \(\eta\), with the final point separate.
Indeed start a new interval at the first exit by more than \(\eta/2\) from the current initial value, using the infimum of exit times.
Right continuity gives positive lengths and successive starting values separated by at least \(\eta/2\) before the final point.
An infinite sequence of such cuts contradicts the left limit at its accumulation point.

For oscillation below \(b/3\), a piece starting in the lower half of the interval needs only lower reflection, using the running maximum of the deficit below zero and zero.
The upper half uses the reflected rule.
At each cut project the jumped value to \([0,b]\), charging the excess to the corresponding regulator.
This constructs the required path.
For uniqueness, the difference \(D\) of two positions for the same driver has bounded variation and satisfies
\[
           D(t)^2-D(0)^2=2\int_{(0,t]}D(s)\,dD(s)
                              -\sum_{0<s\le t}(\Delta D(s))^2\le0 .
\]
The identity is integration by parts with post-jump values.
Each of the four regulator measures has the required sign by its support.
The regulators are then determined by the positive and negative parts of their difference as measures, since their supports are disjoint.

The terminal position and pushes on a compact interval vary continuously under uniform convergence of the driver and convergence of the initial position.
On a fixed partition of sufficiently small oscillation, use the same one-sided formula on each piece for all nearby paths.
For instance if the initial position is at most \(b/2\), the nearby starts are eventually below \(2b/3\) and oscillations less than \(b/3\) suffice.
Running maxima, left limits at the cuts and the jump projections all preserve convergence by induction.
The formulas also commute with increasing time homeomorphisms.
Consequently the step path sampled on a dyadic mesh \(h=2^{-j}\) and held constant until the next sample gives convergence at each fixed dyadic terminal time.
Indeed for each fixed partition as above move each cut to its first mesh point at or after the cut, interpolating linearly and fixing both endpoints.
For sufficiently fine meshes the moved cuts are distinct, and on every original piece the sampled value at the changed time comes from that same piece.
This gives uniform error at most \(\eta\) after time change, with \(\eta\) arbitrary.

Write \(\mu_{b,h}\) for the stationary law in scaled coordinates of the walk with step \(X_h\), and \(k_{b,h}\) for its expected upper loss per step.
The increments are centered integrable and nonconstant, as also seen from the jump construction below.
On the compact interval of positions a subsequence of \(\mu_{b,h}\) has a weak limit.
At each dyadic time, expected continuous tests of the sampled position converge uniformly in the initial position, by the path convergence and the common contraction bound.
Thus the limit is stationary at dyadic times, and then at every time by right continuity.
For uniqueness take an integer \(m\) with \(\Pr(X_m>b)>0\), by repeating increments above a fixed positive number.
On this event the path started at zero must reach \(b\) during the block, since otherwise its upper push would be zero.
All starting points have then coalesced by order preservation and contraction, also obtained from the sampled paths.
Independent repetitions give uniqueness.
This proves \(\mu_{b,h}\rightarrow\mu_b\).

For a fixed initial \(v\), the sampled upper push through time one increases under mesh refinement.
In fact the two cumulative pushes at each successive mesh point \(s\) are updated from the previous values by
\[
       U'=\max(U,v+X_s-b+L),\qquad
       L'=\max(L,U-v-X_s).
\]
The two updates are increasing in both old pushes and an inserted update decreases neither.
Also the upper push is increasing and \(1\)-Lipschitz in the initial position.
For two ordered starts the gap in positions decreases at each projection by the additional upper push of the larger path and the additional lower push of the smaller path.
Their sum through time one is at most the initial gap.
By (2) for the steps, the sampled expected upper push is at most
\[
                  b+k_{b,h}/h\le b+\mathbb E f_b(X_h)/(bh).
\]
The last quantity stays bounded by the small-time calculation below.
Monotone convergence and the path convergence therefore give finite expectations and convergence uniform in \(v\) by the Lipschitz bound.
Integrating against the varying stationary laws gives \(k_{b,h}/h\rightarrow\ell_b\).
For a rate-one Poisson walk with centered step law the stationary discrete law is invariant in continuous time by conditioning on the jump count.
The expected total upper push in one unit is the loss per step by the same conditioning.

### The continuous potential

For fixed \(b\) and continuous \(w\) on \([0,1]\), define for \(0\le x\le1\)
\[
      g_x(z)=\int_0^1 w(y)
            \big[(b(x-y)+z)_+-(b(x-y))_+-z\mathbf 1_{\{x>y\}}\big]dy .
\]
Each function vanishes with its first derivative at zero.
Its derivative is bounded by \(\|w\|_\infty\) and Lipschitz with constant \(\|w\|_\infty/b\).
These properties with fixed bounds also hold for \(f_b\).
For either family \(g\) we claim, uniformly over its members,
\[
    \frac1h\mathbb E g(X_h)
       =\int g\,d\nu+\frac1h\mathbb E g(\sigma\sqrt h\,N)+o(1),
                                \qquad N\sim\mathcal N(0,1).           \tag{9}
\]
To see this split the jumps at fixed \(\epsilon>0\).
Take the sum of an independent normal variable as displayed, a centered variable of variance \(h\int_{|z|\le\epsilon} z^2\nu(dz)\), and a compound Poisson sum of jumps larger in absolute value than \(\epsilon\), less \(h\int_{|z|>\epsilon}z\nu(dz)\).
The jump intensity measure for that sum is \(h\mathbf1_{\{|z|>\epsilon\}}\nu(dz)\).
Construct the centered small variable by summing independent compensated Poisson sums on the successive annuli \(\epsilon 2^{-j-1}<|z|\le\epsilon 2^{-j}\).
Their variances sum to the indicated value, giving convergence in mean square.
Expanding the Poisson series gives the displayed input characteristic function by multiplication and passage to the limit.
This also verifies centering and integrability.

Dropping the small variable costs at most a constant times its variance in the expectation, by the Lipschitz bound on the derivative and independence.
With no large jump, the deterministic compensation affects the Gaussian term by \(O_\epsilon(h^{3/2}+h^2)\), since \(|g'(z)|\le C|z|\).
The probability factor for no jumps changes that term by \(O_\epsilon(h^2)\).
With one large jump the bounded derivative permits dropping the Gaussian and compensation at cost \(O_\epsilon(h^{3/2})\) including the probability.
The remaining term is \(h\int_{|z|>\epsilon}g(z)\nu(dz)+O_\epsilon(h^2)\).
Two or more large jumps contribute \(O_\epsilon(h^2)\) using the finite first moment away from zero.
As \(|g(z)|\le C z^2\), letting \(\epsilon\downarrow0\) proves (9).

In particular \(\mathbb E f_b(X_h)/h\rightarrow A(b)\), proving the bound used above and the second line of (2) by the discrete estimates.
For each endpoint test in (7) retain just a single jump larger in absolute value than a fixed \(\epsilon\).
The remaining increments perturb the positive part by \(o(1)\) in conditional mean uniformly in \(x\), by their absolute first moments.
Divide by \(h\), use weak convergence for the continuous truncated jump integral, and send \(\epsilon\downarrow0\) by monotone convergence.
This gives the first line of (2) even for infinite jump activity.

Testing (7) against \(w(y)dy\) gives
\[
         (k_{b,h}/h)\int_0^1 w(y)\,dy
                 =\int \mathbb E g_x(X_h)\,\mu_{b,h}(dx)/h .
\]
The jump term of (9) is continuous in \(x\) by domination.
After integrating in \(x\) it gives the bracket in (1) tested against \(w\), by changing the order of the integrations.
For \(w\) supported inside \((0,1)\) the Gaussian term tends uniformly to \(\sigma^2 w(x)/(2b)\).
Indeed extend \(w\) by zero and integrate the second derivative \(b^{-1}w(x+z/b)\) twice, using uniform continuity and the second moment.
This proves (1) in the interior.

If \(\sigma>0\), take any continuous nonnegative test on the closed interval.
For \(x\le1/2\) use the positive half of the normal variable with displacement at most \(b/2\).
For \(x\ge1/2\) use the negative half with the same bound on absolute displacement.
The same second derivative calculation on those half intervals gives a uniform lower bound \(\sigma^2w(x)/(4b)-o(1)\) for the Gaussian term.
All omitted terms are nonnegative.
It follows that \(\ell_b\,dy\ge\sigma^2\mu_b/(4b)\) on the closed interval, excluding endpoint atoms.
When \(\sigma=0\) the Gaussian measure term vanishes.
The jump contribution is absolutely continuous since the kernels have finite integrals there.
Thus (1) holds on the closed interval in all cases.

### Loss at the two ends of the convolution

By (1),
\[
 \begin{split}
       A(b)-b\ell_b
          &=\int \left(\int_{bx}^{b}R_-(d)\,dd
                         +\int_{b(1-x)}^{b}R_+(d)\,dd\right)\mu_b(dx)\\
          &\le 2\eta b\ell_b + A(b)-A(\eta b)
                                         \qquad(0<\eta<1).            \tag{10}
 \end{split}
\]
Indeed above \(\eta b\) bound the probabilities by one and below it use the endpoint bounds (2) and monotonicity.
If \(A\) is slowly varying this proves \(b\ell_b/A(b)\rightarrow1\), first fixing \(\eta\) and then sending it to zero.
Test (1) against any continuous \(w\).
In the jump integral multiplied by \(b\), replacing \(w(y)\) by \(w(x)\) costs at most
\[
      \omega_w(\eta) A(b)+2\|w\|_\infty(A(b)-A(\eta b))
\]
where \(\omega_w\) is the modulus of continuity.
Filling in the missing parts to give \(A(b)\int w\,d\mu_b\), including the Gaussian term, costs at most \(\|w\|_\infty(A(b)-b\ell_b)\).
This proves (3).

Under finite variance \(A(b)\) tends to half the variance in a time unit by monotone convergence.
If \(P\) has exponent two, \(R=R_-+R_+\) satisfies \(R(b)\sim bP(b)\).
This follows by integrating the tail at \(bs\) over \(s\ge1\) with the [dyadic bound of C1220 (10)](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass), using any exponent error less than one.
Now \(A(b)/(b R(b))\rightarrow\infty\), by restricting its integral to \([\eta b,b]\), passing to the limit there and letting \(\eta\downarrow0\).
The change in \(A\) over any fixed multiplicative interval is \(O(bR(b))\), proving slow variation.

### The two limiting kernels

For exponent \(1+a\), \(0<a<1\), we have
\[
        \frac{R_\pm(bd)}{bP(b)}\longrightarrow
                   \frac{c_\pm}{a}d^{-a}\quad\text{in }L^1(0,1).       \tag{11}
\]
For exponent one the corresponding assertion is
\[
        \frac{R_\pm(bd)-R_\pm(b)}{H(b)}
                  \longrightarrow c_\pm\log(1/d)
                                \quad\text{in }L^1(0,1).             \tag{12}
\]
For (11) integrate \(P_\pm(bs)/P(b)\) from \(d\) to infinity, and for (12) from \(d\) to one.
The dyadic bound just cited gives a majorant \(C s^{-\alpha-\epsilon}\) below one when \(bs\) exceeds a fixed cutoff, with \(\epsilon<2-\alpha\).
This is integrable after multiplication by \(s\), as needed by integrating first in \(d\).
Above one in (11) use \(C s^{-\alpha+\epsilon}\) with \(\epsilon<a\).
For each fixed cutoff \(d_0>0\), the integral of \(s P(bs)/P(b)\) over \(0<s<d_0/b\) is \(O(1/(b^2 P(b)))=o(1)\), by \(\int_0^1 z P(z)\,dz<\infty\) and the same dyadic bound.
This proves both assertions and also makes the Gaussian term negligible on either scale.
For exponent one \(R(b)/H(b)\rightarrow\infty\) by integrating on each fixed interval \([b,Mb]\) and sending \(M\rightarrow\infty\).
Since \(R_\pm(b)/R(b)\rightarrow c_\pm\) by tail comparison, bounded \(\delta_b\) requires both proportions to be \(1/2\).

Each kernel convergence may be used in (1) against bounded continuous tests in \(y\).
The \(L^1\) error times \(\|w\|_\infty\) bounds the error uniformly in \(x\).
Integration against the limiting one-sided kernel gives a continuous function of \(x\), by translation continuity in \(L^1\) after extension by zero.
Consequently weak limits of the position laws can be used after testing, without assuming densities.

### Uniqueness by the symmetric part

Here is the common uniqueness argument for the two kernels.
Suppose \(\mu\) is an atomless probability on \([0,1]\) whose potential \(U_\mu(y)=\int K(y,x)\,\mu(dx)\) equals a finite constant \(C\) for Lebesgue almost every \(y\).
We use either
\[
 K(y,x)=(c_-\mathbf1_{\{x>y\}}+c_+\mathbf1_{\{x<y\}})|x-y|^{-a},
 \quad\text{or}\quad
 K(y,x)=\delta\mathbf1_{\{x>y\}}+\tfrac12\log(1/|x-y|)                \tag{13}
\]
off the diagonal.
Suppose also that \(\lambda\) is an absolutely continuous probability giving a constant potential \(C_0\) on the open interval.
Both kernels are bounded below.
Approaching each \(y\) through points of equality and applying Fatou's lemma off the \(\mu\)-null singleton gives \(U_\mu(y)\le C\) everywhere.
The same reasoning applies to \(\lambda\).
With \(\xi=\mu-\lambda\) we obtain
\[
               \int(U_\mu-U_\lambda)\,d\xi\le0.                       \tag{14}
\]
In fact the integral against \(\mu\) is at most \(C-C_0\) and the one against \(\lambda\) equals \(C-C_0\).
All integrals against the two positive measures are finite by these bounds.

Symmetrizing twice the left side gives the energy of \(\xi\) with kernel \(d^{-a}\) or \(\log(1/d)\) at distance \(d\), since the extra constant in the logarithmic case integrates to zero.
It is nonnegative, with equality only if \(\xi=0\).
For a direct proof use the elementary formulas for \(0<d\le1\)
\[
 \begin{split}
 d^{-a}&=\frac{1}{\Gamma(a/2)}
            \int_0^\infty t^{a/2-1}e^{-td^2}\,dt,\\
 \log(1/d)&=\frac12\int_0^\infty(e^{-td^2}-e^{-t})\,\frac{dt}{t}.
 \end{split}
\]
The latter follows by integrating \(e^{-ts}\) over \(d^2\le s\le1\) and then over \(t\).
The nonnegative formulas against each pair of positive measures justify the exchanges.
At each \(t>0\) the constant subtracts zero in the signed energy, and
\[
      \iint e^{-t(x-y)^2}\,\xi(dx)\xi(dy)
         =\sum_{j\ge0}\frac{(2t)^j}{j!}
                 \left(\int x^j e^{-t x^2}\,\xi(dx)\right)^2 .
\]
The expansion is uniformly convergent at each \(t\).
Vanishing at even one \(t>0\) forces \(\xi=0\) by polynomial approximation on the interval.
This proves the uniqueness assertion.

### Power potentials

Take \(1<\alpha<2\).
By (1), (2) and (11), \(\ell_b/(bP(b))\) stays bounded.
Pass to a sequence on which this ratio tends to \(l\) and \(\mu_b\) tends to a probability \(\mu\).
Then (1) and (11) give \(U_\mu(y)=a l\) for almost every \(y\) with the first kernel in (13).
No interior atom is possible, since it would give an unbounded contribution on a one-sided neighborhood.
An atom at zero is excluded the same way if \(c_+>0\).
If \(c_->0\), the first endpoint inequality in (2) gives
\[
           \ell_b\ge R_-(b\epsilon)\mu_b([0,\epsilon))
\]
and (11) also holds pointwise at fixed \(\epsilon>0\) by its proof.
Hence \(\mu([0,\epsilon))\le C\epsilon^a\) by weak convergence on this relatively open set.
These two arguments cover zero in all cases.
Reflection interchanges the signs and excludes an atom at one.

The law \(\lambda=\operatorname{Beta}(v,u)\) has potential \(a\gamma\) on the open interval.
For both proportions positive this is [the beta calculation of C1224](Yin_C_A1224_v1.md#the-two-beta-factors) with the signs exchanged, since here the integration variable is the position \(x\) and the testing point is \(y\).
Equivalently the two unnormalized integrals are \(c_+ A_{v,u}(y)+c_- A_{u,v}(1-y)\) in that notation.
When \(c_-=1\) the density is \(a(1-x)^{a-1}\), giving the constant \(a B(a,1-a)\) directly by substitution on \(y<x<1\).
The remaining case follows by reflection.
Uniqueness in (14) now gives \(\mu=\lambda\) and \(l=\gamma\).
This identifies all subsequences.

In the strictly stable case the terms of (1) already have the limiting form after division by \(bP(b)\).
The proof excluding atoms, including the endpoint estimate, works directly at each \(b\).
Uniqueness therefore gives the stated exact identities.
In the notation of [AAGP15, Example 8.8, p. 115](../literature/pdf/AAGP15.pdf#page=49), the density at scaled position \(x\) is proportional to \(x^{\alpha\rho-1}(1-x)^{\alpha(1-\rho)-1}\).
The printed exponents there are interchanged.
With density coefficients the loss is
\[
        \ell_b=\frac{d_- B(2-u,u)+d_+ B(2-v,v)}
              {\alpha b^{\alpha-1} B(u,v)(\alpha-1)(2-\alpha)} .
\]
For general regularly varying tails (4) uses proportions of **tail** coefficients and gives the corresponding correction to [Theorem 12.1(b), pp. 140–141](../literature/pdf/AAGP15.pdf#page=74).
As shown in [C1224](Yin_C_A1224_v1.md#the-printed-coefficient-and-a-compound-poisson-example), the difference in the loss is strict for unequal proportions.

### The logarithmic potential

Let \(\alpha=1\).
By (1) and (12), in \(L^1(0,1)\) the following expansion holds, interpreting the Gaussian term as a measure of total mass \(o(1)\) after normalization,
\[
 \begin{split}
 \frac{\ell_b-R_+(b)}{H(b)}
      ={}&\delta_b\,\mu_b((y,1])\\
       &+\int_{x\ne y}
          (c_-\mathbf1_{\{x>y\}}+c_+\mathbf1_{\{x<y\}})
                  \log(1/|y-x|)\,\mu_b(dx)+o(1).                     \tag{15}
 \end{split}
\]
Indeed the possible singletons \(x=y\) affect a Lebesgue null set of \(y\)'s.
The logarithmic term is bounded in \(L^1\) uniformly in \(\mu_b\).

If \(\delta_b\rightarrow+\infty\), subtract \(\delta_b\).
The resulting left side is nonnegative by (2).
Integrating then gives \(\delta_b\int(1-x)\,\mu_b(dx)=O(1)\), so the positions tend to one.
The subtracted term on the right is now nonpositive.
Test against nonnegative continuous functions supported near zero.
The upper limit of \((\ell_b-R_-(b))/H(b)\) is at most the corresponding test average of \(c_-\log(1/(1-y))\) by (12) and the weak convergence.
Shrinking the support to zero proves (6).
Reflection proves the other infinite case.

For \(\delta_b\rightarrow\delta\) finite we have \(c_+=c_-=1/2\) by the tail estimate above.
Pass to subsequences on which the bounded left side of (15) and the position laws converge.
Testing gives the second potential in (13) equal to the limiting constant almost everywhere.
There are no atoms, even at the endpoints, since the logarithmic term would be unbounded on an adjacent interval and the other term is bounded.

To identify the candidate without differentiating a singular integral, in the preceding power calculation let \(a\downarrow0\), \(\alpha=1+a\),
\[
                c_-^{(a)}=(1+a\delta)/2,\qquad
                c_+^{(a)}=(1-a\delta)/2.
\]
For sufficiently small \(a\) both are positive.
The resulting \(v\) tends to \(\rho\) in (5), since \(-a\tan(\pi(1+a)/2)\rightarrow2/\pi\), and \(u\) tends to \(1-\rho\).
The power potential of the corresponding beta law is constant through both endpoints by the calculation in C1224.
Subtract \(c_+^{(a)}\) and divide by \(a\).
For \(x>y\) the new kernel is
\[
       \delta+c_-^{(a)}\frac{|x-y|^{-a}-1}{a},
\]
and for \(x<y\) it is the second term with \(c_+^{(a)}\) in place of \(c_-^{(a)}\).
At each fixed \(0<y\le1\) pass to the limit by domination.
Indeed if \(0<\zeta<\min(\rho,1-\rho)/4\), the densities are bounded by \(C x^{2\zeta-1}(1-x)^{2\zeta-1}\) and the difference quotient by \(C_\zeta |x-y|^{-\zeta}\) for \(a<\zeta/2\).
This gives a constant potential for \(\lambda_\rho\) on the open interval, with the value at \(y=1\) in (5).
Uniqueness in (14) again identifies every subsequential limit.
This proves (5).

## Current assessment

[Selected decision](#decision-reviewed-reflected-potential)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:49 |
| status | open |
| reason | The discrete energy, sampling, endpoint control and both limiting potential arguments need inspection, including the comparison to the two printed formulas. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary reflection and loss, (1)–(6), both optimal constants, exact stable formulas, critical tail imbalance and discrete steps. |
| argument | [Argument](#argument) | Sampling, small-time comparisons, convolution, limiting kernels, energy uniqueness and beta laws through the logarithmic endpoint. |
| dependency | [C1224](Yin_C_A1224_v1.md#decision-reviewed-asymmetric-loss) | The discrete positive part identity and stationary construction, the beta potential on the full interval and the comparison of the two asymmetric numerators. |
| dependency | [C1220](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) | The dyadic bound (10) applied to a monotone total tail of exponent one, two or strictly between them. |
| support | [AAGP15](../literature/pdf/AAGP15.pdf#page=49) | Model and stationary test context on pp. 68–70 and 172–173, Example 8.8 and Theorem 12.1(b) as objects of comparison on pp. 114–115 and 140–141. |

### Decision reviewed-reflected-potential

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:55 |
| status | proved |
| reason | The sampled balance gives the sharp bounds without a scaling assumption. The endpoint inequalities prevent loss of mass at the invisible end of a one-sided kernel. The symmetric energies give uniqueness, including the logarithmic kernel and the two stable exponents in the order stated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary reflection and loss, (1)–(6), both optimal constants, exact stable formulas, critical tail imbalance and discrete steps. |
| argument | [Argument](#argument) | Sampling, small-time comparisons, convolution, limiting kernels, energy uniqueness and beta laws through the logarithmic endpoint. |
| dependency | [C1224](Yin_C_A1224_v1.md#decision-reviewed-asymmetric-loss) | The discrete positive part identity and stationary construction, the beta potential on the full interval and the comparison of the two asymmetric numerators. |
| dependency | [C1220](Yin_C_A1220_v1.md#tail-estimates-and-recovery-of-the-mass) | The dyadic bound (10) applied to a monotone total tail of exponent one, two or strictly between them. |
| support | [AAGP15](../literature/pdf/AAGP15.pdf#page=49) | Model and stationary test context on pp. 68–70 and 172–173, Example 8.8 and Theorem 12.1(b) as objects of comparison on pp. 114–115 and 140–141. |
| review | [R1180](../audits/reviews/Yin_R_A1180_v1.md#finding) | The model and (1)–(6), both optimal constants, exact stable laws, the endpoint cases and both comparisons with the cited chapter. |
