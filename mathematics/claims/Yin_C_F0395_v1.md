---
author: Yin
---

# Polynomial frequencies of solutions to a random block system with reflected entries

<a id="statement"></a>
## A uniform estimate for one observed coordinate

We give a sufficient condition for a linear system to produce coefficients with small concentration probabilities even for discrete test variables.
The inverse of the system need not have a polynomial norm bound.
The condition concerns a truncated inverse on a positive fraction of its singular directions.

Use \(m\) physical sites with \(a\) complex channels per site, and \(N\asymp m\).
Write \(E_{uv}\) for site matrix units.
For fixed finite lists of complex \(a\)-square matrices \(A_{j\nu}^\pm\), set
\[
 M=M_0+N^{-1/2}\sum_{u<v,j,\nu}
 \xi_{uvj,\nu}(A_{j\nu}^+\otimes E_{uv}+A_{j\nu}^-\otimes E_{vu}).
\]
For each color \(j\) the real vector \(\xi_{uvj}\) has a fixed law of finite second moment with positive definite covariance.
The vectors are independent over unordered pairs and colors.
The shift \(M_0\) and a complex subspace \(\mathcal H\) of dimension at most a fixed \(h\) may be jointly random, independently of these entries.
Fix a complex observation row \(c\) independent of \(m\).
The deterministic set \(I\) of output sites may depend on \(m\).
Use \(C=\pi_I(c\otimes I_m)\), where \(\pi_I\) restricts to these sites.

Fix \(B\ge1\), \(D>0\), \(0<\gamma<1\), and a positive constant \(b(t)\) for each reciprocal integer \(t\in(0,1)\).
There are \(\epsilon,\eta>0\) and a finite set of such \(t\)'s for the following tests.
Put \(\lambda=m^{-\epsilon}\) and take \(G_M\) to be the inverse retaining exactly the singular values of \(M\) at least \(\lambda\), with zero on the other directions.

1. At most \(\eta m/\log m\) singular values of \(M\) are below \(2\lambda\).
2. At each specified \(t\), for every complex unit \(z\in\mathbb C^a\), the horizontal concatenation
\[
       \left[C G_M\big((A_{j\nu}^+z)\otimes\iota_t\big)\right]_{j,\nu}       \tag{1}
\]
has at least \(b(t)m\) singular values at least \(b(t)\).
Here \(\iota_t\) includes the first \(\lfloor tm\rfloor\) sites.

Except on an event of probability \(O_D(m^{-D})\), whenever these two tests hold, **every** complex unit \(y\) satisfying
\[
          My\in\mathcal H,\qquad
 \|\pi_{J^c}y\|\ge\gamma\quad (|J|\le\gamma m)                           \tag{2}
\]
obeys
\[
 \operatorname{dist}\big(r C y,\mathbb Z^I\big)>\log m
             \qquad (m^{3/8}\le r\le m^B).                                \tag{3}
\]
In (2) restriction keeps whole sites.
The distance in (3) is Euclidean in the complex space, with the ordinary real integer lattice.
One may use sufficiently small \(\epsilon\) fixed in terms of \(B\) alone.
There is no claim that the two tests hold for arbitrary \(M_0\) or observation row.

<a id="proof"></a>
## Independent changes on a sparse set of old edges

Write \(K=\lceil 4B\rceil+1\), choose \(0<\epsilon<10^{-5}(K+1)^{-2}\), and set \(d=\sqrt m\).
For each \(s=1,\ldots,K\) we will use an initial interval \(U_s\) of relative size \(t_s\) and its complement \(V_s\).
These deterministic fractions will be chosen successively, with \(t_s\) small enough for the conclusion at step \(s-1\).
In particular the fractions are fixed before generating the matrix.

For each pair and color independently, mark it \(s\) with probability \(d/m\) for each \(s\) for which \(u\in U_s,\ v\in V_s\), using at most one mark.
Take no mark with the remaining probability.
In each law choose a bounded ball of probability \(p_j>0\) on which the conditional covariance is positive definite.
This is possible by second-moment convergence.
Sample the ball indicator independently of the mark and call a marked entry active if its indicator is one.
Reveal the marks, indicators, all inactive entries and an independent draw from the conditional ball law for each active entry.
Include \(M_0,\mathcal H\) in the revealed data.
This gives a base matrix \(M_*\).
The actual matrix is obtained by replacing each active draw independently from the same conditional law.
Thus it has the original distribution.
Conditionally on the revealed data write it as
\[
       M=M_*+m^{-1/4}\sum_{s=1}^K E_s .
\]
Here each active replacement difference in \(E_s\) carries factor
\(m^{1/4}N^{-1/2}=\sqrt{m/N}/\sqrt d\) in both orientations.
The \(K\) groups are conditionally independent.

Write \(J_{sj}\) for the zero-one matrix of active edges across \(U_s,V_s\) in color \(j\).
Use the bounds
\[
 \|J_{sj}-p_j(d/m)\mathbf1\mathbf1^{\mathsf T}\|\le m^\epsilon\sqrt d,\qquad
 \max_u\sum_v J_{sj}(u,v)\le 3d,\qquad \|E_s\|\le m^\epsilon.                \tag{4}
\]
Their **unconditional** failure probability is \(O_D(m^{-D})\).
For the degree use the exponential Markov bound for a binomial.
For either centered scalar array before division by \(\sqrt d\), the independent entries are bounded and have absolute moments of every fixed order at least two bounded by \(O(d/m)\).
This includes the replacement differences before conditioning on base values.
In the trace of the \(l\)-th power of the array times its adjoint, surviving closed walks of length \(2l\) use at most \(l\) distinct edges, each at least twice.
A walk with \(e\) edges uses at most \(e+1\) vertices.
There are boundedly many patterns for fixed \(l\), so the expected trace is \(O_l(m d^l)\).
Taking \(l\) large and absorbing fixed channel factors proves (4).
No conditional norm tail is needed.

Suppose (4) and both tests hold.
Truncate \(M_*\) at \(\lambda\) to obtain \(G\).
The perturbation is \(O(m^{-1/4+\epsilon})\), so \(G\) omits at most \(\eta m/\log m\) directions.
The difference between \(G_M\) and \(G\) has rank \(O(\eta m/\log m)\) up to norm \(O(m^{-1/4+3\epsilon})\).
Indeed subtract the two retained inverses using
\[
            G_M-G=G_M(M_*-M)G+G_M(I-M_*G)-(I-G_M M)G .
\]
Thus (1) holds with \(G\) and \(b(t)/2\) on the finite list for all sufficiently large \(m\).
We may restrict the revealed data to these base properties and the first two bounds of (4).

For every \(y\) as in (2),
\[
       w=(I+m^{-1/4}G\textstyle\sum_s E_s)y
          \in G\mathcal H+\ker(GM_*), \qquad \|w-y\|=o(1).
\]
The displayed subspace is fixed by the revealed data.
In its ball of radius two take a net of mesh \(m^{-B-3}\), keeping only points with mass at least \(\gamma/2\) off every \(\gamma m\) sites.
One can use an ordinary net of the entire ball and discard the other points, since an approximant of \(w\) retains that much mass.
The net has size at most
\(\exp(O_B((h+\eta m/\log m)\log m))\) by the real volume bound.
For a net point \(v\) write
\[
       Y(v)=(I+m^{-1/4}G\textstyle\sum_s E_s)^{-1}v .
\]
Under the norm bounds of (4) this inverse has norm at most two.
We can also mesh \(r\) within \(m^{-2}\) separately in each range
\[
      r=m^{k/4+\theta},\qquad 1\le k\le K,\quad 1/8\le\theta\le3/8 .
\]
These ranges cover the interval in (3).
It suffices to bound the conditional probability of distance at most \(2\log m\) for \(r C Y(v)\) together with the norm bounds, for fixed net data \(v,r\).
We prove an exponential estimate uniform over those data.

<a id="difference"></a>
## Mixed differences and the lattice

Take two independent versions of each group \(1,\ldots,k\) and one version of the remaining groups.
For an event of conditional probability \(p\), the probability that it holds at all \(2^k\) choices of these versions is at least \(p^{2^k}\).
This follows by replacing one group at a time and squaring the conditional probability given all the others, then using Jensen's inequality.
Apply this to the event including the norm bounds.
On the resulting intersection all the versions have the required norms.
Use \(D_s=E_s^{(1)}-E_s^{(0)}\), so the base draws cancel.
The variables in each active position of \(D_s\), before its scale factor, are independent differences of two bounded conditional draws, with a fixed positive definite covariance.

Set \(v_\varnothing=v\) and, for nonempty subsets of \([k]=\{1,\ldots,k\}\), put
\[
          v_S=\sum_{i\in S}G D_i v_{S\setminus\{i\}} .
\]
Under the norm bounds, \(\|v_S\|\le C_K m^{2|S|\epsilon}\).
The alternating sum of \(Y(v)\) over the choices, with sign positive on the all-one choice, is
\[
     (-m^{-1/4})^k v_{[k]}
      +O_K\big(m^{-(k+1)/4+2(k+1)\epsilon}\big)
\]
in Euclidean norm.
Expand the inverse by the norm-convergent geometric series.
All terms missing a changed group cancel, the terms of degree \(k\) use every group once, and the remaining series gives the error.

The integer lattice is closed under signed sums.
The asserted intersection would therefore put \((-1)^k m^\theta C v_{[k]}\) within
\[
      O_K(\log m)+O_K(m^{\theta-1/4+2(k+1)\epsilon})=o(m^\theta)
\]
of that lattice.
The vector has squared norm \(O_K(m^{2\theta+4k\epsilon})=o(m)\).
A nearest lattice vector then has \(o(m)\) nonzero coordinates.
It suffices to prove that, except with probability \(O(e^{-c_0m})\) on the norm event, \(C v_{[k]}\) retains fixed positive norm after deletion of any sufficiently small fixed fraction of the sites.

<a id="induction"></a>
## Keeping one direction independent of earlier terms

For \(s=0,\ldots,K\) put \(L_s=100(K+1)(K+1-s)\epsilon\).
We establish the following stronger assertion at each \(1\le s\le k\), with constants \(\delta_s,\beta_s>0\).
On \(\|D_i\|\le 2m^\epsilon\) for \(i\le s\), except for conditional probability \(O(e^{-c_s m})\), every vector
\[
       C v_{[s]} + \sum_{T\subsetneq [s]}\pi_I(\ell_T\otimes I_m)v_T,
                \qquad \|\ell_T\|\le m^{L_s},                              \tag{5}
\]
retains norm at least \(\beta_s\) after deletion of any \(\delta_s m\) sites.
The \(\ell_T\) are arbitrary complex rows.
For \(s=0\) use the full channel vector on all sites and the net point's bound with \(\delta_0=\gamma,\ \beta_0=\gamma/2\).
We will only use the asserted intersection with the norm event, so all conditional estimates can be made before imposing the new norm bound.

Choose \(t_s<\delta_{s-1}/4\) a reciprocal integer.
Condition on the first \(s-1\) differences with their norm bounds and the preceding conclusion.
Fix the rows in (5) at stage \(s\) and a proposed output deletion.
As a function of \(D_s\) the resulting vector is a translate of a linear map.
For a site \(b\), collect the features
\[
     x_b=\sqrt m\,(v_{[s-1]}(b),\ (v_T(b))_{T\subsetneq[s-1]})
                      =(x_b^0,x_b') .
\]
Discard from the input sites \(V_s\) all \(b\) with \(\|x_b\|>m^{3(K+1)\epsilon}\).
Only \(o(m)\) sites are lost by the norm bounds.
In sums over \(V_s\) we give them weight zero.

There are complex weights \(|w_b|\le1\) on the remaining sites for which
\[
 \frac1m\sum_{b\in V_s} w_b x_b=(z,e),\qquad
              \|z\|\ge c_1,\quad \|e\|\le C m^{2K\epsilon-L_{s-1}} .          \tag{6}
\]
For \(s\ge2\) apply the previous conclusion on \(I\), with \(U_s\) and the discarded sites deleted.
For every row \(l\) on the remaining feature channels with \(\|l\|\le m^{L_{s-1}}\), the normalized sum of absolute values of \(c x_b^0+l x_b'\) over the retained \(b\in I\cap V_s\), divided by \(m\), is bounded below by a fixed positive number.
Indeed if that average is \(a_0\), deleting at most another \(\delta_{s-1}m/2\) sites bounds the remaining absolute values by \(3a_0/\delta_{s-1}\).
This contradicts the preceding squared-norm floor for small enough \(a_0\).
Separate this convex set of scalar arrays from a smaller open ball in the normalized \(\ell^1\) norm.
A real norm-one functional is the real part of pairing against complex weights of modulus at most one.
Extending by zero gives
\(\Re(cz)-m^{L_{s-1}}\|e\|\ge c_2>0\).
The upper estimate on \(\|z\|\) from the norm bound proves (6).
For \(s=1\), apply the same deletion argument to \(\|x_b^0\|\) on all retained \(V_s\) and select one channel with a positive absolute average, aligning its phases.
There are no earlier features in that case.

<a id="compression"></a>
## Compression of the two orientations

Call the unscaled real coordinates of the active differences the inputs.
The blocks indexed by active pairs and colors are independent, with no independence required within each block.
After multiplication of (5) by \(\sqrt m\), the complex column for the coordinate at \(u\in U_s,\ b\in V_s,\ j,\nu\) is
\[
       \frac{\sqrt{m/N}}{\sqrt d}
                 \big(H^+_{u,j\nu}x_b+H^-_{b,j\nu}x_u\big).                 \tag{7}
\]
Here \(H^\pm_{u,j\nu}\) are linear maps on the feature space, using the displayed site as the injection site.
In particular on the first feature the plus map is
\[
            H^+_{u,j\nu}(z,0)=C G(A^+_{j\nu}z\otimes e_u)
\]
with the proposed output deletion understood.
To verify (7), in each ordered product in (5) split at the unique \(D_s\) if present.
The factors to its right sum for each right-hand index set \(T\) to \(v_T\).
The only term with all \([s-1]\) on the right is the one just displayed.
The operators to the left, including the injection, use at most \(s\) copies of \(G\) and \(s-1\) other differences.
Consequently each matrix of columns \(H^\pm_{u,j\nu} f\) over the injection sites \(u\), for a unit feature basis vector \(f\), has norm at most \(C_K m^{2K\epsilon+L_s}\).
This is an operator bound on the whole matrix of columns.

For each \(u,j,\nu\) combine the columns over active \(b\)'s with coefficients \(w_b/\sqrt d\).
This right multiplication has norm bounded by \(\sqrt3\) by (4), since distinct groups use disjoint columns.
Suppress the common factor \(\sqrt{m/N}\).
The forward columns become
\[
       H^+_{u,j\nu}\left(\frac1d\sum_b J_{sj}(u,b) w_b x_b\right).
\]
Except on \(o(m)\) rows \(u\), the argument of \(H^+\) differs from \(p_j(z,e)\) by at most \(m^{-1/8}\).
Indeed the root mean square over the sites with denominator \(m\) is
\(O_K(m^{-1/4+(2K+1)\epsilon})\) by (4) and the norms of the features.
Delete these columns for all colors and also those \(u\) with \(\|x_u\|>m^{3(K+1)\epsilon}\), losing \(o(m)\) columns.
For each feature coordinate the column errors multiply the bounded matrix of injection columns by a diagonal matrix of norm at most \(m^{-1/8}\).
Thus the forward part differs in operator norm by \(o(1)\) from the columns \(p_jH^+_{u,j\nu}(z,0)\).
Here (6) and \(L_{s-1}-L_s=100(K+1)\epsilon\) pay for the earlier features, and all channel counts are fixed.

For the reflected columns, let \(H^-_f\) have columns \(H^-_{b,j\nu}f\) on \(V_s\) and write \(x_{u,f}\) for the feature coordinate.
The corresponding matrix before column restrictions is a sum over \(f\) of
\[
       H^-_f\operatorname{diag}(w_b) J_{sj}^{\mathsf T}
                 \operatorname{diag}(x_{u,f})/d .
\]
Replacing \(J_{sj}\) by its constant mean matrix gives bounded rank.
On the retained columns the error norm is
\(O_K(m^{2K\epsilon+L_s}m^{-1/4+\epsilon}m^{3(K+1)\epsilon})=o(1)\).
This accounts for the reflected entry of every active input, without any independence between the two orientations.

By (1) at the base, (6) and the fixed positive \(p_j\)'s, the compressed map has a fixed positive fraction of \(m\) singular values bounded below by a fixed positive number.
Choose the proposed deletion budget at most \(b(t_s)m/8\) so these directions survive all the row and column losses.
The original complex column matrix has the same type of lower bound by the norm of the compression.
For the real input interpretation, stack real and imaginary parts of this matrix.
Its real singular values are those of the complexification of this real stack.
The original complex matrix is obtained from that stack by a left map of norm at most \(\sqrt2\), so a proportional number of real directions still have a fixed floor.

<a id="probability"></a>
## Probability and uniformity

From the singular values of (7), the event of a small norm in (5) requires that the independent active input blocks lie within a small constant times \(\sqrt m\) of a fixed target after orthogonal projection onto at least \(c_3m\) real directions.
To see this, use those right singular vectors and divide the target coordinates by the corresponding singular values.
The translation includes all the terms missing \(D_s\).
The probability is \(O(e^{-c_4 m})\), uniformly in the target.
In fact the squared distance has expectation at least a constant times \(m\) by the covariance floor.
The distance is convex and 1-Lipschitz, so the [bounded-product convex concentration inequality](Yin_C_F0187_v2.md#argument) gives bounded second moment about its median by integration.
The median is therefore at least a fixed positive multiple of \(\sqrt m\), and the same inequality gives the lower tail.
This is the bounded-block case of the [projection estimate](Yin_C_F0363_v5.md#projection).

Choose \(\delta_s>0\) sufficiently small that the number of allowed output deletions is at most \(\exp(c_4m/3)\) for large \(m\).
All the estimates leading to \(c_4\) were uniform up to the preliminary deletion budget above.
Cover the fixed number of coefficient rows by a polynomial mesh of width \(m^{-2}\) in the stated balls.
On the norm event every approximation costs \(o(1)\) by the bounds on the \(v_T\).
This proves (5) for a small fixed \(\beta_s>0\), including the claimed exponential bound, after adding the preceding failure.
The constants may depend on the preceding ones and on \(b(t_s)\), but the preceding deletion budget is fixed **before** \(t_s\) is chosen.
This completes the finite induction.

Taking the rows zero in (5) at \(s=k\) gives the required contradiction to the lattice estimate on the intersection, except with exponentially small probability.
Taking the \(2^k\)-th root still gives \(\exp(-c_5m)\) uniformly over the finitely many \(k\) and all the revealed data satisfying the base bounds.
The \(D_s\) used in this probability estimate are computed from independent replacements given those data.
They have not been conditioned to satisfy the norm event.
Taking \(\eta\) sufficiently small pays for the net of the low space and the frequency mesh.
Adding the unconditional failure probability in (4) proves (3).

## Current assessment

[Selected decision](#decision-sparse-reviewed)

## Assessment history

### Decision sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:12 |
| status | open |
| reason | The candidate estimate uses repeated differences of exact solutions and compression of the two orientations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Observed solutions](#statement) | Conditional implication at every frequency in a fixed polynomial range, uniform over the solution set. |
| argument | [Base and perturbations](#proof) | Entire proof from active masks through the net bound. |
| support | [Mixed differences](#difference) | Conditional product estimate, cancellation, remainder and lattice loss. |
| support | [Induction](#induction) | Uniform separation from earlier terms and bounded weights. |
| support | [Two orientations](#compression) | Operator compression with arbitrary complex coefficients and real input blocks. |
| support | [Probability](#probability) | Concentration, deletion budgets, uniformity and return to the original distribution. |
| dependency | [Convex concentration](Yin_C_F0187_v2.md#argument) | Dimension-free inequality on uniformly bounded independent real vector blocks. |
| dependency | [Projection calculation](Yin_C_F0363_v5.md#projection) | Covariance, median and lower tail for translated targets. |

### Decision sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T12:18 |
| status | proved |
| reason | The two orientations compress to a map with a fixed singular margin up to bounded rank and vanishing norm error. Independent inspection checks the induction, conditioning, net and lattice conclusions under the stated tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Observed solutions](#statement) | Conditional implication at every frequency in a fixed polynomial range, uniform over the solution set. |
| argument | [Base and perturbations](#proof) | Entire proof from active masks through the net bound. |
| support | [Mixed differences](#difference) | Conditional product estimate, cancellation, remainder and lattice loss. |
| support | [Induction](#induction) | Uniform separation from earlier terms and bounded weights. |
| support | [Two orientations](#compression) | Operator compression with arbitrary complex coefficients and real input blocks. |
| support | [Probability](#probability) | Concentration, deletion budgets, uniformity and return to the original distribution. |
| dependency | [Convex concentration](Yin_C_F0187_v2.md#argument) | Dimension-free inequality on uniformly bounded independent real vector blocks. |
| dependency | [Projection calculation](Yin_C_F0363_v5.md#projection) | Covariance, median and lower tail for translated targets. |
| review | [Independent review](../audits/reviews/Yin_R_F0399_v1.md#finding) | Entire argument including uniformity in the exact solution set, with block independence and a fixed observation. |
