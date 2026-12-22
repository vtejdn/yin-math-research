---
author: Yin
---
# A limiting amplitude and the depth of a small singular value

In a geometric mixture of iterated wreath products, what depth is responsible for a singular value below \(e^{-t}\)?
Conditionally on this event the depth is asymptotically normal after centering at a multiple of \(\log t\) and scaling by \(\sqrt{\log t}\).
The normal limit and the leading constant in the spectral tail follow from a locally uniform equivalent at deterministic depths.

This is a project deduction for Yin in [A0006](../tasks/Yin_T_A0006_v2.md#contract), developed by a delegated researcher on 22 December 2026 UTC.
The starting point is the [two-sided estimate of C1226](Yin_C_A1226_v1.md#statement).
After division by that estimate, the remaining amplitude has a positive continuous limit.
The proof constructs a random transition from each depth to the preceding one.
The logarithmic threshold divided by the depth is a martingale under these transitions.
A coupling shows that starting arbitrarily far in the future at a specified limiting ratio determines a unique law at every fixed depth.

## Statement

Take \(Y_0:=1-v_0\) in the group ring of \(\langle v_0\rangle\cong\mathbb Z\).
At step \(n+1\) put \(Y_n\) at the origin of the restricted wreath product of the preceding group with \(\mathbb Z\), let \(v_{n+1}\) be the new shift and form \(Y_{n+1}:=1-Y_n v_{n+1}\).
As in [C1226](Yin_C_A1226_v1.md#statement), let \(W_n\) have the law of \((-\log|Y_n|)_+\) under the group trace and put
\[
\begin{split}
 F_n(t)&:=\Pr(W_n>t),\qquad R_n(t):=\mathbb E(W_n-t)_+,\\
 G_a&:=\pi a/\sin(\pi a),\qquad \Lambda(a):=\log G_a,\qquad
 g(x):=\log\Gamma(x),\\
 \kappa(a)&:=g''(1+a)/\Lambda''(a),\qquad
 \beta(a):=1/2-\kappa(a).
\end{split}
\]
Here \(t\ge0,\ 0<a<1,\ x>0\).
Use the correspondence
\[
        v=\Lambda'(a),\qquad a=a_*(v):=(\Lambda')^{-1}(v),
        \qquad I(v):=av-\Lambda(a),\qquad D_a:=\Lambda''(a).
\]

There is a continuous function \(C:(0,\infty)\rightarrow(0,\infty)\) such that, locally uniformly for \(v>0\),
\[
 \begin{split}
 R_n(e^{nv})&\sim C(v)n^{-\beta(a)}e^{-nI(v)},\\
 e^{nv} F_n(e^{nv})&\sim a R_n(e^{nv}) \qquad(n\rightarrow\infty).      \tag{1}
 \end{split}
\]
In particular the first limit specifies \(C\) in terms of the initial lamp and the iteration.
For \(a\) in each compact subinterval of \((0,1)\), uniformly,
\[
      \mathbb E W_n^{1+a}\sim a(1+a)\sqrt{2\pi D_a}\,
                               C(v)n^{\kappa(a)}G_a^n .                \tag{2}
\]

Fix \(a\), a real \(\theta\) and a random depth \(N\ge0\) with probabilities
\[
                      \Pr(N=n)\sim c n^\theta G_a^{-n},\qquad c>0.
\]
Let \(W\) conditionally on \(N=n\) have the law of \(W_n\).
Then
\[
\begin{split}
  \mathbb E(W-t)_+
     &\sim c\, C(v)\sqrt{2\pi D_a}\, v^{-1-\theta-\kappa(a)}
                                      t^{-a}(\log t)^{\theta+\kappa(a)},\\
  t\Pr(W>t)&\sim a\,\mathbb E(W-t)_+ \qquad(t\rightarrow\infty).        \tag{3}
\end{split}
\]
In particular the geometric distribution with ratio \(1/G_a\) uses \(\theta=0,\ c=1-1/G_a\).
Conditionally on \(W>t\), the pair
\[
                   \left(\frac{N-(\log t)/v}{\sqrt{\log t}},
                                         \frac{W}{t}\right)           \tag{4}
\]
converges in distribution to independent variables of laws \(\mathcal N(0,D_a/v^3)\) and the probability law with survival function \(y^{-1-a}\) for \(y\ge1\).

## Argument

### Normalization and the walk

Put
\[
 \gamma(v):=\beta(a_*(v)),\qquad
 \rho_n(s):=e^{-nI(s/n)} n^{-\gamma(s/n)},\qquad
 U_n(s):=R_n(e^s)/\rho_n(s) \qquad(s>0,\ n\ge1).
\]
Choose compact intervals \(V,V'\) inside \((0,\infty)\), with \(V\) in the interior of \(V'\).
We prove (1) on the interior of \(V\).
By [C1226 (1)](Yin_C_A1226_v1.md#statement) there are constants \(0<c_0<C_0<\infty\) such that
\[
                      c_0\le U_n(s)\le C_0
\]
for \(s/n\in V'\) and all sufficiently large \(n\).
For this proof extend \(U_n\) to all other arguments and the remaining finite depths by a constant in this interval.
The positive constants in bounds below may depend on \(V,V'\) and may change between estimates.
The assertion about the limit will be independent of the extension.

We first construct a transition from a large depth \(n+1\) at logarithmic threshold \(s\) with \(s/(n+1)\in V\).
In this construction write
\[
          v:=s/n,\qquad u:=a_*(v),\qquad D:=\Lambda''(u),\qquad
          a:=u+\gamma'(v)(\log n)/n,\qquad t:=e^s .
\]
Thus \(v\) lies in a fixed compact subinterval of the interior of \(V'\).
The letter \(a\) here includes the small slope correction used in [C1226 (11)–(12)](Yin_C_A1226_v1.md#comparing-on-an-interval-of-slopes).
With \(L:=K_0\log n\) for any sufficiently large fixed \(K_0\), those Taylor expansions, omitting the auxiliary factors \(\exp(\pm A_n)\) and taking the extra function \(f\) zero here, give
\[
\begin{split}
 \frac{\rho_n(s-w)}{\rho_n(s)}
     &= e^{aw}\left(1-\frac{w^2}{2nD}
                         +O((\log n)^4/n^2)\right)\quad(0\le w\le2L),\\
 \frac{\rho_{n+1}(s)}{G_a\rho_n(s)}
     &=1-\frac{\beta(u)+v^2/(2D)}{n}+O((\log n)^2/n^2).               \tag{5}
\end{split}
\]

Use [the stationary walk of C1226 (6)–(7)](Yin_C_A1226_v1.md#the-walk-at-a-fixed-depth) on \([0,t]\), with position \(q\), independent increment \(Z_n\) of law \(\log|Y_n|\), and mean upper overshoot \(k:=k_{n,t}\).
The increment has mean zero and is bounded above by \(\log(n+2)\).
We have
\[
          k=\mathbb E R_n(q)=R_{n+1}(t)+O(e^{-c_1 n}\rho_n(s)),
                        \qquad k\asymp\rho_n(s)                       \tag{6}
\]
for some \(c_1>0\).
Indeed the lower bound on \(R_{n+1}(t)\) in C1226 (6) loses \(O(\log(n+3)/t)\).
For the other direction apply its upper bound at \(t+3\log t\) with shift \(3\log t\).
The difference \(R_{n+1}(t)-R_{n+1}(t+3\log t)\) is at most \(3(\log t)F_{n+1}(t)\).
Now use C1226 (1), (5) above and the uniform positive lower bound for \(v-I(v)\).

Set \(X:=-\log(q/t)\) with value \(+\infty\) at zero.
Independently take \(Z\) in \((0,1)\) of density \(z^{-a}(1-z)^{a-1}/B(1-a,a)\), where \(B\) denotes the beta integral.
Write
\[
               Y:=-\log Z,\qquad B':=-\log(1-Z).
\]
Use \(\mathbb P_0,\mathbb E_0\) for the joint law and expectation after conditioning on \(X\le L,\ Y\le L\).
Independence of \(X\) and \(Z\) persists after conditioning.
Write \(T:=X+Y\), \(H:=X+B'\).

### Uniform bounds on the transition

Under \(\mathbb P_0\) the variables \(X,Y,B'\) have uniformly bounded exponential moments of some positive order.
For \(Y,B'\) this follows from the beta density and compactness of the range of \(a\) in \((0,1)\).
For \(0\le x\le L\), before conditioning we have
\[
           \Pr(X\ge x)\le k/R_n(e^{s-x})\le C_1 e^{-c_2 x}
\]
by (6), the two-sided bounds for \(U_n\) and (5).
By [C1226 (9)](Yin_C_A1226_v1.md#truncating-the-tests) and the beta density the probability removed in conditioning is \(O(n^{-12})\) when \(K_0\) is sufficiently large.

We also need a lower bound for \(\mathbb P_0(X\le\delta)\) for every fixed \(\delta>0\).
For \(0\le y\le1\) test the stationary walk by \(z\mapsto(z-ty)_+\).
The uncorrected mean increase equals \(k\), since clipping below zero leaves the test unchanged and clipping above \(t\) removes the upper overshoot.
For \(q\ge ty\) the conditional mean increase before correction is \(R_n(q-ty)\) by centering.
For \(q<ty\) it is \(\mathbb E(Z_n-(ty-q))_+\).
Integrating in \(y\) from \(e^{-\delta}\) to one gives
\[
  (1-e^{-\delta}) k
       \le \Pr(X\le\delta)\int_0^1 R_n(tz)\,dz
                       +\frac{\log^2(n+2)}{2t}.
\]
The integral is \(O(\rho_n(s))\).
Indeed on \(z\ge e^{-L}\) use (5) with \(w=-\log z\) to bound the integrand by \(C_1\rho_n(s)z^{-a}\).
On the remaining interval [C1226 (4)](Yin_C_A1226_v1.md#preliminary-estimates) gives \(C_1 e^{-nI(v)} z^{-u}\), whose integral there is \(o(\rho_n(s))\) for large \(K_0\).
This proves the required lower bound by (6), also after conditioning.

Let \(x:=s/(n+1)\).
For some \(r>0\) and \(c_3>0\) the law of \(T\) under \(\mathbb P_0\) dominates \(c_3\) times Lebesgue measure on \([x-2r,x+2r]\), uniformly for \(x\in V\).
Choose \(r,\delta\) so \(\min V>2r+\delta\).
On \(X\le\delta\), the values of \(Y\) needed to cover this interval are in a fixed compact subinterval of \((0,\infty)\), where the conditional density is bounded below.

### Tests at three powers

Set
\[
         U:=U_n(s-T),\qquad A:=e^{-aT} R_n(e^{s-T})/\rho_n(s).
\]
On the conditioned region,
\[
                 A=U\left(1-\frac{T^2}{2nD}
                                 +O((\log n)^4/n^2)\right) .           \tag{7}
\]
For \(h=0,\ \pm n^{-2}\) test C1226 (7) at \(b=a+h\).
The two bounds there give the same result up to exponentially small relative error by (6) and \(b v-I(v)\) bounded away from zero.
Truncating as in [C1226 (9)](Yin_C_A1226_v1.md#truncating-the-tests) and dividing by \(G_a\rho_n(s)\) gives
\[
     \frac{k}{G_a\rho_n(s)}
        =(1+h/a)\mathbb E_0[e^{-hH}A]+O(n^{-10}).                     \tag{8}
\]
In fact in the truncated integral \(b(q/t)^b(1-z)^{b-1}\,dz\), dividing by \(G_a\) and the beta density leaves \((1+h/a)e^{-aT}e^{-hH}\).
The conditioning factor differs from one by \(O(n^{-12})\).

Divide (8) by \(1+h/a\) and take centered first and second differences at zero.
Since \(A\) is bounded and \(H\) has a uniform positive exponential moment, the Taylor errors after division by the step or its square are \(O(n^{-4})\).
The \(O(n^{-10})\) term contributes \(O(n^{-6})\) at most.
Thus
\[
       \mathbb E_0[AH]=a^{-1}\mathbb E_0 A+O(n^{-4}),\qquad
       \mathbb E_0[AH^2]=2a^{-2}\mathbb E_0 A+O(n^{-4}).
\]
Write \(\Delta^2:=\operatorname{Var}_0 U\).
By (7) and the fourth moment of \(T\), the standard deviation of \(A\) is at most \(\Delta+O(1/n)\).
Its mean is bounded away from zero.
Cauchy–Schwarz therefore gives
\[
        \mathbb E_0 H=a^{-1}+O(\Delta+1/n),\qquad
        \operatorname{Var}_0 H=a^{-2}+O(\Delta+1/n).
\]

The differences of the means and of the variances of \(T\) and \(H\) equal those of \(Y\) and \(B'\) by independence from \(X\).
Before conditioning the latter two differences are \(g'(a)-g'(1-a)\) and \(g''(1-a)-g''(a)\) by differentiating the beta integral.
Conditioning changes them by \(O(n^{-6})\) by Cauchy–Schwarz and the tail bound.
Since \(g(1+a)=\log a+g(a)\), we conclude
\[
 \begin{split}
 \mathbb E_0 T &=v+O(\Delta+(\log n)/n),\\
 \mathbb E_0 T^2&=v^2+2D\beta(u)+O(\Delta+(\log n)/n).                 \tag{9}
 \end{split}
\]
Here the leading mean at \(a\) is \(\Lambda'(a)\), and the leading variance is \(\Lambda''(a)-2g''(1+a)\).
Replacing \(a\) by \(u\) costs \(O((\log n)/n)\).

Now (8) at zero, (6), (7) and the second ratio in (5) give
\[
      U_{n+1}(s)=\mathbb E_0 U+O(\Delta/n+(\log n)^4/n^2).              \tag{10}
\]
Indeed the term of order \(1/n\) before the cancellation is
\[
          \frac{(v^2+2D\beta(u))\mathbb E_0 U-\mathbb E_0[UT^2]}
                     {2nD}.
\]
Use (9) and the bound \(C_1\Delta\) for the covariance with \(T^2\).

### An exact mean and two averaging inequalities

Change the law of \(T\) so its mean is exactly \(x=s/(n+1)\).
If its current mean \(\mu:=\mathbb E_0 T\) exceeds \(x\), mix its law with its conditional law on \([x-2r,x-r]\).
If \(\mu<x\) use \([x+r,x+2r]\).
Use no change at equality.
For the conditional mean \(m\) the required mixing probability is \(|\mu-x|/|\mu-m|\).
It is bounded away from one and is \(O(|\mu-x|)\), since \(|x-m|\ge r\) and \(\mu,x\) are bounded.
The two conditioning events have uniformly positive probabilities by the density bound.
Writing \(\mathbb P_1,\mathbb E_1\) for the new law and expectation on \(T\), the ratio \(J:=d\mathbb P_0/d\mathbb P_1\) of the marginal laws of \(T\) is bounded above and below by positive constants.
By (9),
\[
                   \mathbb E_1(J-1)^2\le C_1(\Delta^2+(\log n)^2/n^2).
\]
Under \(\mathbb P_1\) the centered increment \(T-x\) still has a uniform exponential moment in absolute value and its law dominates a fixed positive multiple of Lebesgue measure on \([-r,r]\).

For some fixed sufficiently large \(p>0\), both signs satisfy
\[
            U_{n+1}(s)^{\pm p}
                   \le\mathbb E_1 U^{\pm p}+C_1(\log n)^4/n^2.         \tag{11}
\]
To see this take \(l=2\) or \(-2\).
The second derivative of the \(l\)-th power has a positive minimum on \([c_0,C_0]\).
Taylor's inequality with (10) gives
\[
    \mathbb E_0 U^l\ge U_{n+1}(s)^l+c_4\Delta^2-C_1(\log n)^4/n^2,
\]
absorbing a multiple of \(\Delta/n\) into half the variance gain and \(O(n^{-2})\).
For \(p\ge4\), \(b:=p/(p-2)\), Hölder's inequality gives
\[
 \begin{split}
 \mathbb E_0 U^l
      &\le(\mathbb E_1 U^{lp/2})^{2/p}(\mathbb E_1 J^b)^{1/b}\\
      &\le(\mathbb E_1 U^{lp/2})^{2/p}
                    +\frac{C_2}{p}(\Delta^2+(\log n)^2/n^2).
 \end{split}
\]
Indeed \(\mathbb E_1 J=1\), and the second derivative of the \(b\)-th power on the range between \(J\) and one is \(O(1/p)\).
The first factor stays bounded independently of \(p\).
Choose \(p\) so \(C_2/p<c_4\), combine the bounds, and raise to \(p/2\) on a bounded interval to obtain (11).

### Coupling the backward transitions

For \(m=n+1\) let \(K_m(s,\cdot)\) be the law of \(s-T\) under \(\mathbb P_1\) whenever the preceding construction applies.
These kernels can be taken measurable in \(s\).
Indeed the stationary position can be obtained by starting the walk in the remote past with fixed position zero and taking the eventual value, since a sufficiently long run of increments above a fixed positive value erases the starting position.
This is the construction in [C1220](Yin_C_A1220_v1.md#reduction-to-independent-scalar-weights), with measurable finite iterations and a measurable limit where it exists.
All subsequent restrictions, integrations and mixtures preserve measurability.
For \(s/m\notin V\) or the remaining finite depths \(m\ge2\) take the transition to \((1-1/m)s+\xi\) with \(\xi\) uniform on \([-r,r]\).

In the chain \(S_m\) run in decreasing order of \(m\), every transition now has form
\[
        S_{m-1}=(1-1/m)S_m+\xi_m,\qquad
        S_{m-1}/(m-1)=S_m/m+\xi_m/(m-1).
\]
Conditionally on the current state the noise is centered, has a uniformly bounded positive exponential moment in absolute value, and has a fixed uniform component on \([-r,r]\).
The latter means its law dominates some \(\epsilon_0>0\) times the uniform probability measure there.
Write \(K_{n,m}:=K_n K_{n-1}\cdots K_{m+1}\) for the transition from \(n\) to \(m<n\), also acting on functions by integration.

We show that for each fixed \(m\) and each \(v\), the laws \(K_{n,m}(s_n,\cdot)\) converge in total variation to a common \(\mu_m^v\) whenever \(s_n/n\rightarrow v\).
First compare two chains at equal depth \(j\), with positions \(S_j,S'_j\) and difference \(d_j:=S_j-S'_j\).
Use independent transitions until \(|d_j|\le K\) for a sufficiently large fixed \(K\).
Until that time \(\sqrt{|d_j|/j}\) is a supermartingale in decreasing depth.
Indeed the difference \(Z'\) of the two independent noises is centered, has variance bounded below by the uniform components, and has uniform exponential tails.
For large \(d>0\),
\[
        \mathbb E\sqrt{|d+Z'|}
           =\sqrt d\left(1-\frac{\mathbb E[(Z')^2]}{8d^2}
                               +O(d^{-3})\right)
           \le\sqrt d
\]
conditionally, also with \(Z'\) negated.
Use Taylor expansion on \(|Z'|\le d/2\) and the tail bound elsewhere.
Take \(d=(1-1/j)|d_j|\ge |d_j|/2\) and divide by \(\sqrt{j-1}\).

Consequently for a start at \(n>M\) the probability of failing to reach \(|d_j|\le K\) by depth \(M\) is at most
\[
                          \sqrt{M/K}\ \mathbb E\sqrt{|d_n|/n} .        \tag{12}
\]
This follows by stopping at the first such visit or depth \(M\), when on failure the stopped variable is at least \(\sqrt{K/M}\).
If the initial expected square root tends to zero, the first visit occurs at a depth tending to infinity in probability.

At such a visit there is a fixed positive probability of meeting exactly in a bounded number \(B\) of steps.
When \(|d_j|>r\), use independent transitions.
With uniformly positive probability the noises point toward one another and each has magnitude between \(r/4\) and \(r/2\), reducing the distance by at least \(r/2\) or bringing it below \(r\).
When \(|d_j|\le r\), the two translated uniform components overlap on an interval of length at least \(r\).
Couple on that common part, using the residual laws on failure.
After meeting use identical transitions.
Thus one can take \(B>2K/r+2\), with a success probability bounded below by a number \(\epsilon_1>0\) whenever there are \(B\) steps available.

After these \(B\) steps the conditional expectation of the square root of the distance, given the states at the visit, is uniformly bounded, since the initial distance is at most \(K\) and all noises have bounded first moments.
On failure resume independent transitions until the next visit.
For any fixed \(M\), the probability of failing to return by depth \(M\) after a failed trial at depth \(j>M+B\), counted jointly with failure of the trial, is at most \(C_M/\sqrt{j-B}\) conditionally on the states at the visit.
This is (12) applied after the trial with the preceding moment bound.
Thus for any fixed number of trials, on the paths still uncoupled the probability of running out of steps before depth \(M\) tends to zero.
Indeed the first visit depth tends to infinity in probability, and the same assertion on surviving paths follows inductively for each subsequent visit by the last bound.
For \(k\) trials the upper limit of the probability of remaining uncoupled is therefore at most \((1-\epsilon_1)^k\).
Let \(k\rightarrow\infty\).

For starts at different depths \(n'\ge n\), run the higher one down to depth \(n\) first.
The change in its position divided by depth has mean square at most \(C_1/n\), by the martingale increments.
If both initial ratios tend to \(v\), then \(\mathbb E\sqrt{|d_n|/n}\rightarrow0\).
The coupling just proved shows that the laws at each fixed \(m\) are Cauchy in total variation, also when comparing different starting sequences.
This gives the claimed limits, with \(\mu_n^v K_{n,m}=\mu_m^v\) by contraction of total variation under a kernel.

### The two powers determine the amplitude

For a deterministic start at \(S_n=s_n\),
\[
                  \mathbb E|S_m/m-s_n/n|^4\le C_1/m^2.                \tag{13}
\]
Indeed the second moment is \(O(1/m)\) by orthogonality.
For the fourth moment expand the fourth power at a step \(j\) using centering.
The expected increase is at most a constant times \(j^{-2}\) times the current second moment plus \(j^{-3}\) times the current absolute first moment plus \(j^{-4}\).
Summing gives (13).
The same bound for the fourth moment about \(v\) holds under \(\mu_m^v\) by taking starts with \(s_n=nv\), first truncating the fourth power.

Fix \(v\) in the interior of \(V\) and abbreviate \(\mu_m:=\mu_m^v\).
For either \(Z_m^*:=U_m^p\) or \(Z_m^*:=U_m^{-p}\), (11) gives
\[
           Z_m^*(s)\le (K_m Z_{m-1}^*)(s)+e_m(s).
\]
Here \(e_m\) is nonnegative, bounded by \(C_1(\log m)^4/m^2\) for large \(m\) with \(s/m\in V\), and bounded by a fixed constant elsewhere.
Hence \(\mu_m e_m\) is summable by (13), writing \(\mu f:=\int f\,d\mu\).
For deterministic starts \(s_n/n\rightarrow v\) the same summable bound holds for the expectations of \(e_m(S_m)\) uniformly over all sufficiently large \(n\ge m\), since the initial ratios stay a fixed positive distance inside \(V\).

Set \(A_m^*:=\mu_m Z_m^*\).
The inequalities \(A_m^*\le A_{m-1}^*+\mu_m e_m\) and boundedness give a limit \(A^*\), by subtracting the partial sums of the errors.
Iteration yields
\[
           \mu_n\big(Z_n^*-K_{n,m}Z_m^*\big)_+
                         \le\sum_{j>m}\mu_j e_j .
\]
Thus
\[
       \mu_n\big|Z_n^*-K_{n,m}Z_m^*\big|
                      \le2\sum_{j>m}\mu_j e_j+|A_n^*-A_m^*|.           \tag{14}
\]
For fixed \(m\), \(K_{n,m}Z_m^*(s_n)\rightarrow A_m^*\) for every \(s_n/n\rightarrow v\) by total variation convergence.
It follows that \(\mu_n|K_{n,m}Z_m^*-A_m^*|\rightarrow0\).
Indeed the convergence is uniform on \(|s_n/n-v|\le n^{-1/4}\) by the sequential assertion, and the complement has vanishing probability by (13).
In (14) take \(n\rightarrow\infty\) and then \(m\rightarrow\infty\).
This gives
\[
                           \mu_n|Z_n^*-A^*|\rightarrow0 .
\]
Since the two functions \(U_n^{\pm p}\) are reciprocal and uniformly bounded above and below, the two limits \(A^*_+,A^*_-\) have product one.

Finally, for any deterministic \(s_n/n\rightarrow v\), iterate from \(n\) to \(m\) and take the upper limit in \(n\).
Total variation convergence and the summable error bounds give
\[
                \limsup Z_n^*(s_n)\le A_m^*
                             +C_v\sum_{j>m}(\log j)^4/j^2
\]
for each large \(m\).
Let \(m\rightarrow\infty\).
The two signs force \(U_n(s_n)\rightarrow C(v):=(A^*_+)^{1/p}\).
This limit is continuous in \(v\).
Indeed for \(v_i\rightarrow v\), choose strictly increasing \(n_i\) so \(U_{n_i}(n_i v_i)\) differs from \(C(v_i)\) by less than \(1/i\), and use the assertion for convergent ratios.
The same assertion and compactness give locally uniform convergence.
As \(V\) was arbitrary this proves the first equivalent in (1).

At \(t=e^{nv}\) the equivalent and (5), or the direct Taylor expansion of \(\rho_n\), give \(R_n(bt)/R_n(t)\rightarrow b^{-a_*(v)}\) for fixed \(b>0\), locally uniformly in \(v\).
Bound \(F_n(t)\) by the averages of \(F_n\) on \([t,bt]\) and \([t/b,t]\) for \(b>1\), using \(R_n\) as the integrated tail.
Let \(b\downarrow1\) to get the second equivalent in (1).

### Integration and the conditional depth

Return to \(v=\Lambda'(a)\).
With \(s=nv+z\sqrt n\), (1) gives
\[
            n^{\beta(a)}e^{as-n\Lambda(a)}R_n(e^s)
                    \longrightarrow C(v)e^{-z^2/(2D_a)}              \tag{15}
\]
uniformly on bounded intervals of \(z\) and compact subintervals of \(0<a<1\).
Indeed \(I'(v)=a,\ I''(v)=1/D_a\), and the change in \(\gamma\) times \(\log n\) tends to zero there.
The [bounds for (17) in C1226](Yin_C_A1226_v1.md#integrating-in-the-threshold) dominate the left side by \(C_1 e^{-c_1 z^2}\) in a compact interval of ratios \(s/n\) with all \(v\)'s in its interior.
The integral outside that region is exponentially small.
Integrate (15) using \(ds=\sqrt n\,dz\) and
\[
                \mathbb E W_n^{1+a}
                     =a(1+a)\int_{\mathbb R}e^{as} R_n(e^s)\,ds
\]
to get (2).

Now set \(s=\log t\) and \(y_n:=(n-s/v)/\sqrt s\).
For bounded \(y_n\), \(n\sim s/v\) and \((s-nv)/\sqrt n=-v^{3/2}y_n+o(1)\), uniformly.
Thus
\[
 \frac{t^a\Pr(N=n)R_n(t)}{s^{\theta-\beta(a)}}
       = c\,C(v)v^{\beta(a)-\theta}e^{-v^3 y_n^2/(2D_a)}+o(1).
\]
Replacing \(R_n(t)\) on the left by \(t F_n(t)\) multiplies the leading term by \(a\).
The [bounds for the depth sum in C1226](Yin_C_A1226_v1.md#summing-in-the-depth) give a dominating Gaussian in \(y_n\) for the first expression in the central range \(s/n\) in a fixed compact interval about \(v\).
They apply to the second there by C1226 (1).
The exterior terms sum to an exponentially small error after this normalization for both expressions.
For the second use \(t F_n(t)\le2R_n(t/2)\) and the exterior estimate of C1226 at \(s-\log2\), which keeps the same exponential bound since the distance from \(s\) to \(nv\) there is at least a positive multiple of \(s+n\).

The mesh in \(y_n\) is \(1/\sqrt s\).
Riemann summation gives the additional factor \(\sqrt s\sqrt{2\pi D_a/v^3}\), proving (3).
Restricting to \(y_n\) in any bounded interval gives the asserted normal limit conditionally on \(W>t\).
For every fixed \(b\ge1\) repeat at \(bt\).
The bounded change from \(s\) to \(s+\log b\) leaves the normalized depth limit unchanged, and \(\Pr(W>bt)/\Pr(W>t)\rightarrow b^{-1-a}\) by (3).
This gives convergence on products of intervals with upper rays and proves the joint limit and independence in (4).

## Current assessment

[Selected decision](#decision-reviewed-amplitude)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:45 |
| status | open |
| reason | The proposed equivalents need review of the two moment tests, the change to exact mean, the coupling and concentration argument, and the final normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Continuous limiting amplitude, locally uniform equivalents, geometric mixtures and conditional laws for the depth and the rescaled negative logarithm, (1)–(4). |
| argument | [Argument](#argument) | Construction of a centered transition, estimates for both powers, uniqueness of the limiting laws, convergence, integration and depth sum. |
| dependency | [C1226](Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) | The two-sided estimate (1), power bounds, truncation and local expansions (4)–(12), and the Gaussian and exterior bounds at (17). |
| dependency | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | The stationary construction from a two-sided sequence of increments, used to obtain measurable transition kernels. |

### Decision reviewed-amplitude

| Field | Value |
| --- | --- |
| date | 2026-12-22T04:50 |
| status | proved |
| reason | The two tests of nearby powers permit a change of the transition law with a controlled cost. After centering, the coupling gives one common law at every fixed depth. The reciprocal powers then determine the amplitude and the depth sum fixes the normalization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Continuous limiting amplitude, locally uniform equivalents, geometric mixtures and conditional laws for the depth and the rescaled negative logarithm, (1)–(4). |
| argument | [Argument](#argument) | Construction of a centered transition, estimates for both powers, uniqueness of the limiting laws, convergence, integration and depth sum. |
| dependency | [C1226](Yin_C_A1226_v1.md#decision-reviewed-logarithmic-power) | The two-sided estimate (1), power bounds, truncation and local expansions (4)–(12), and the Gaussian and exterior bounds at (17). |
| dependency | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | The stationary construction from a two-sided sequence of increments, used to obtain measurable transition kernels. |
| review | [R1179](../audits/reviews/Yin_R_A1179_v1.md#finding) | All four formulas, compact uniformity, the change to centered transitions, coupling, the two powers and the geometric sum with conditional convergence. |
