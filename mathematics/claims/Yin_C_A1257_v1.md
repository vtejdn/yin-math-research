---
author: Yin
---
# One decreasing projection for each normal weight

Pass from a von Neumann algebra to its continuous core.
A single projection there records every observation of a normal weight, even on a type III algebra and even if the weight is infinite on every nonzero positive element.
The test for a projection to occur is that all its forward translates be smaller.
Their intersection measures the failure of semifiniteness.

I developed this description for Yin on 22 December 2026 UTC for the [weight calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It uses the trace and flow of a fixed presentation.
The proof starts with arbitrary normal weights and uses only bounded elements in the correspondence.
For comparison, [Hiai, Lemmas 11.2–11.3](../audits/literature/Hia20/Yin_U003.md#weights-and-the-reference-on-page-104) describe the semifinite case using homogeneous affiliated operators.

## Statement

### A projection and its translates

Let \(\mathcal N\) be a von Neumann algebra with a faithful normal semifinite trace \(\tau\) and a pointwise ultraweakly continuous flow \(\theta_s\) of automorphisms such that \(\tau\circ\theta_s=e^{-s}\tau\).
Write \(\mathcal M=\mathcal N^\theta\).
Assume there is a \(w\in\mathcal N_+\) satisfying
\[
             A_R(w):=\int_{-R}^R\theta_s(w)\,ds\uparrow 1
                              \qquad(R\rightarrow\infty).             \tag{1}
\]
Use Lebesgue measure and ultraweak integrals.
Every von Neumann algebra admits such a presentation as \(\mathcal M\).

The following three sets are in bijection.

1. All normal weights \(\psi\) on \(\mathcal M\).
2. Projections \(\pi\in\mathcal N\) with \(\theta_t(\pi)\le\pi\) for \(t\ge0\).
3. Positive contractions \(d\in\mathcal N\) with \(\theta_t(d)=m_{e^{-t}}(d)\) for all \(t\in\mathbb R\), where \(m_c(u)=cu/(1+(c-1)u)\).

Writing \(\ell(t)=e^t/(1+e^t)\), the formulas are
\[
 \begin{aligned}
        \psi(h)&=\tau(\pi h\pi) &&(h\in\mathcal M_+),\\
        d&=\int_{\mathbb R}\ell'(t)\theta_t(\pi)\,dt,\\
        \theta_t(\pi)&=1_{(\ell(t),1]}(d)=1_{[\ell(t),1]}(d)
                                           &&(t\in\mathbb R).       \tag{2}
 \end{aligned}
\]
Thus a state corresponds to \(\tau(\pi)=1\) among these normal weights.
For the [two marked observations of C1253](Yin_C_A1253_v1.md#recognition-and-finite-approximations), sum \(\tau(\pi H_{jj}\pi)\) over the diagonal of the respective positive matrix
\[
     H=C^*(I+BB^*)^{-1}C\qquad\text{or}\qquad
     H=C'(I+(B')^*B')^{-1}(C')^* .
\]

### Endpoints, operations and order

The projections
\[
    z=1-\bigvee_{t\in\mathbb R}\theta_t(\pi)=1_{\{0\}}(d),\qquad
    q=\bigwedge_{t\in\mathbb R}\theta_t(\pi)=1_{\{1\}}(d)
\]
belong to \(\mathcal M\).
The largest projection of weight zero is \(z\).
The ultraweak closure of \(\mathfrak n_\psi=\{x:\psi(x^*x)<\infty\}\) is \(\mathcal M(1-q)\).
In particular \(\psi\) is faithful exactly when \(z=0\) and semifinite exactly when \(q=0\).
If \(h\ge0\) and \(qhq\ne0\), then \(\psi(h)=\infty\).

Multiplication of \(\psi\) by \(c>0\) translates \(\pi\) by \(-\log c\).
Conjugation of the argument by a unitary \(u\in\mathcal M\), with \(h\mapsto u h u^*\), replaces \(\pi\) by \(u^*\pi u\).
Traces correspond precisely to \(\pi\in\mathcal M'\cap\mathcal N\) among the projections in the statement.
Order on weights is exactly operator order on \(d\).
Inclusion of the corresponding projections implies this order, and the converse fails already for \(\mathcal M=M_2(\mathbb C)\).

## Argument

### Existence of a presentation

Choose a faithful normal semifinite weight on the given algebra by [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281).
Use [Hiai (10.12), Theorem 10.15 and its proof](../audits/literature/Hia20/Yin_U003.md#hia20-u003) to take the crossed product by the modular group, its dual action and the indicated trace.
These give the required fixed algebra and trace scaling.
There is an injective positive self-adjoint operator \(A\) affiliated with \(\mathcal N\) satisfying \(\theta_s(A)=e^{-s}A\).
Take \(w=1_{[1,\exp(1))}(A)\).
For a spectral value \(a>0\), the set of \(s\) with \(1\le e^{-s}a<\exp(1)\) has length one.
Scalar spectral integration against each vector gives (1).

### Averaging a weight without an unbounded algebra element

Put \(F(a)=a(1+a)^{-1}\) and \(g_n(u)=u/(1-u+1/n)\).
Both are operator monotone on the respective intervals \(a\ge0\) and \(0\le u\le1\) by [order reversal under inversion](../literature/pdf/Bla06--author-2017-02-08.pdf#page=75).
For any increasing family \(a_R\in\mathcal N_+\), with no common bound required, define \(v=\sup_R F(a_R)\le1\).
For a normal weight \(\omega\) on \(\mathcal N\),
\[
             \sup_R\omega(a_R)=\sup_n\omega(g_n(v)).                \tag{3}
\]
Indeed \(g_n(F(a_R))\uparrow a_R\) in \(n\).
At fixed \(n\) the same expressions increase strongly to \(g_n(v)\) in \(R\), since the inverses are uniformly bounded and \(F(a_R)\) increases strongly to \(v\).
Normality allows the two suprema to be taken in either order.

For \(y\in\mathcal N_+\) write \(v_y=\sup_R F(A_R(y))\), with \(A_R\) as in (1).
Translation of the interval puts \(\theta_t(A_R(y))\) between \(A_{R-|t|}(y)\) and \(A_{R+|t|}(y)\) for \(R>|t|\).
It follows that \(v_y\in\mathcal M\).
Each \(A_R\) is normal.
In fact, for \(y_i\uparrow y\) and a normal positive functional, its evaluations on \(\theta_s(y_i)\) increase to its evaluation on \(\theta_s(y)\).
All these scalar functions are continuous, so on the compact interval the convergence is uniform.
For any positive tolerance take a finite subcover by the open sets on which the error is smaller and take an upper bound of the finitely many indices.

Represent \(\mathcal N\) faithfully and normally on a Hilbert space.
By [Hiai, Theorem 7.2(vi)](../audits/literature/Hia20/Yin_U001.md#hia20-u001), express \(\psi\) as a sum of vector functionals on the represented \(\mathcal M\).
The same sum defines a normal weight \(\bar\psi\) on \(\mathcal N\).
By (3),
\[
          W_\psi(y)=\sup_R\bar\psi(A_R(y))
                          =\sup_n\psi(g_n(v_y)).                   \tag{4}
\]
The first formula is a normal weight by directed increase and normality of each map.
The second shows independence of the extension and preservation of order.
Translating the integration interval proves invariance of \(W_\psi\).
Moreover
\[
                W_\psi(h^{1/2}wh^{1/2})=\psi(h)
                                       \qquad(h\in\mathcal M_+),    \tag{5}
\]
because the averages increase to \(h\).
This gives order reflection.

By [C1256, (1)–(3)](Yin_C_A1256_v1.md#bounded-density-coordinates), every normal weight on \(\mathcal N\) is
\[
             W_d(y)=\sup_n\tau(y^{1/2}g_n(d)y^{1/2})               \tag{6}
\]
for a unique positive contraction \(d\), in both directions preserving order.
The automorphism formula of C1256 gives
\(W_d\circ\theta_s=W_{m_{e^{-s}}(\theta_{-s}(d))}\).
Thus invariance is exactly the covariance in item 3.
We have obtained an order embedding of item 1 into item 3.

### One spectral cut suffices

For a covariant \(d\), set \(\pi=1_{(1/2,1]}(d)\).
Since \(m_{e^{-t}}(\ell(t))=1/2\), the strict cut in (2) is \(\theta_t(\pi)\), decreasing in \(t\).
The integral formula in (2) follows by integrating the strict cuts in scalar spectral calculus, including the two endpoints.

Conversely, for a projection as in item 2, the translates \(\pi_t=\theta_t(\pi)\) are totally ordered and commute.
Define \(d\) by the integral in (2).
It commutes with every \(\pi_t\).
On \(\pi_t\), the translates at \(s<t\) act as the identity, and on \(1-\pi_t\) those at \(s>t\) vanish.
Consequently
\[
            1_{(\ell(t),1]}(d)\le\pi_t\le 1_{[\ell(t),1]}(d).
\]
Apply these inequalities at \(t+\epsilon\) and \(t-\epsilon\) and let \(\epsilon\downarrow0\).
Ultraweak continuity of \(\pi_t\) and the one-sided limits of spectral projections give equality of both cuts with \(\pi_t\).
The cuts of \(\theta_s(d)\) at \(\ell(t)\) are therefore \(\pi_{t+s}\), the same as those of \(m_{e^{-s}}(d)\).
This proves covariance as well as both inverse identities.
The intersections and joins of these cuts give \(z,q\) as stated and both are fixed by the flow.

### Inverting the average by trace compression

Define \(\psi_\pi(h)=\tau(\pi h\pi)\), a normal weight, and use the same formula on \(\mathcal N\) for its extension in (4).
For \(y\in\mathcal N_+\), traciality and the trace scaling property give
\[
 \begin{aligned}
 \tau(\pi A_R(y)\pi)
 &=\int_{-R}^R\tau(\pi\theta_s(y)\pi)\,ds\\
 &=\int_{-R}^R e^t\tau(y^{1/2}\pi_t y^{1/2})\,dt\\
 &=\tau(y^{1/2}G_R(d)y^{1/2}),\qquad
             G_R(d)=\int_{-R}^R e^t\pi_t\,dt .                    \tag{7}
 \end{aligned}
\]
Indeed \(\theta_s(y^{1/2}\pi_{-s}y^{1/2})\) has trace \(\tau(\pi\theta_s(y)\pi)\), and \(t=-s\) gives the sign in the exponential.

Here integration over a compact interval commutes with the trace for bounded positive ultraweakly continuous integrands.
To see this, write the trace as a sum of vector functionals by the same theorem as in (4).
For countably many nonzero continuous scalar summands use [monotone convergence](../literature/pdf/Tao11--author-preliminary.pdf#page=123).
If there are uncountably many, each nonzero summand exceeds a positive rational on some nondegenerate open interval with rational endpoints inside the interval of integration.
Infinitely many share one such lower bound and interval.
Both expressions then equal infinity.
This argument imposes no countable decomposability assumption.

At \(0\le u\le1\), put \(a=u/(1-u)\), allowing \(a=\infty\) at one.
The cut formula gives
\[
          G_R(u)=\big(\min(e^R,a)-e^{-R}\big)_+,\qquad
                          F(G_R(d))\uparrow d .
\]
Apply (3) to \(G_R(d)\) and the normal weight \(b\mapsto\tau(y^{1/2}b y^{1/2})\).
Taking the supremum of (7) gives \(W_{\psi_\pi}=W_d\).
Hence every covariant \(d\) occurs, and (5) gives the asserted inverse and uniqueness.
The observation formulas follow from [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights).

### The finite ideal and the zero set

Since \(\pi z=0\) we have \(\psi(z)=0\).
For a projection \(e\in\mathcal M\) with \(\psi(e)=0\), (4) and \(A_R(e)=2Re\) give \(W_\psi(e)=0\).
The endpoint result in C1256 gives \(e\le z\).

Every nonzero fixed positive element of \(\mathcal N\) has infinite trace by faithfulness and scaling.
If \(qhq\ne0\) for \(h\in\mathcal M_+\), then
\[
             \psi(h)=\tau(h^{1/2}\pi h^{1/2})
                      \ge\tau(h^{1/2}qh^{1/2})=\tau(qhq)=\infty .
\]
By [Blackadar, printed p. 271 before III.2.2.22](../literature/pdf/Bla06--author-2017-02-08.pdf#page=279), the ultraweak closure of \(\mathfrak n_\psi\) is \(\mathcal M p\) for a projection \(p\).
Thus \(p\le1-q\).

For \(x\in\mathfrak n_{W_\psi}\), (4) shows that \(\psi(g_n(v_{x^*x}))<\infty\) for every \(n\).
The square roots of these elements belong to \(\mathcal M p\), so \(v_{x^*x}\) is supported on \(p\).
Since \(F(A_R(x^*x))\le v_{x^*x}\) and \(F\) preserves the support, the same holds for \(A_R(x^*x)\).
Each vector in the range of \(1-p\) now gives a nonnegative continuous integrand of integral zero, so its value at zero vanishes.
This says \(x(1-p)=0\).
The ultraweak closure of \(\mathfrak n_{W_\psi}\) is \(\mathcal N(1-q)\) by C1256, hence \(1-q\le p\).
The criteria for faithfulness and semifiniteness follow by [C1253](Yin_C_A1253_v1.md#recognition-and-finite-approximations).

### Operations and the failure of order reflection for the projection

Trace scaling and invariance of \(h\) give \(\psi_{\theta_s(\pi)}(h)=e^{-s}\psi_\pi(h)\).
Unitary conjugation follows by traciality and uniqueness.
A trace on \(\mathcal M\) is invariant under every such conjugation, so its projection commutes with every unitary in \(\mathcal M\), hence with \(\mathcal M\).
Conversely, for such a projection compression is a *-homomorphism into \(\pi\mathcal N\pi\), so the restriction of the trace along it is tracial.
Inclusion of projections gives order of weights by the integral for \(d\).

Use [Hiai, Remark 10.16](../audits/literature/Hia20/Yin_U003.md#hia20-u003) for the usual trace on \(M_2(\mathbb C)\).
Here \(\mathcal N=L^\infty(\mathbb R;M_2(\mathbb C))\), translation is \(f(r)\mapsto f(r+t)\), \(\mathcal M\) consists of the constants and \(\tau(f)=\int\operatorname{Tr}(f(r))e^r\,dr\) for \(f\ge0\).
For any \(A\ge0\) in \(M_2(\mathbb C)\), the decreasing projection \(r\mapsto1_{(e^r,\infty)}(A)\) gives \(\psi_A(h)=\operatorname{Tr}(Ah)\) by diagonalizing \(A\) and integrating.
Take
\[
      A=\begin{pmatrix}2&0\\0&0\end{pmatrix},\qquad
      B=\begin{pmatrix}3&1\\1&1\end{pmatrix}.
\]
Then \(B-A\ge0\), but for \(1<e^r<2\) both cuts have rank one and different ranges, since \(B\) has eigenvalues \(2\pm\sqrt2\) and its top eigenvector is not a coordinate vector.
Thus the projections are incomparable.

## Current assessment

[Selected decision](#decision-reviewed-decreasing-projection)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:27 |
| status | open |
| reason | I checked the trace scaling sign, both endpoint masses and the two inverse operations. Independent inspection of the full statement is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All normal weights on the fixed algebra, presentation, translates, observations, endpoints, operations and order. |
| argument | [Argument](#argument) | Bounded averaging, both inverses, trace integration, ideal closures and the two-dimensional example. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Bounded densities, order, covariance and endpoints in the semifinite algebra. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | The two matrix observations, faithfulness and the finite ideal criterion. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#hia20-u001) | Vector decompositions of arbitrary normal weights on a fixed concrete algebra. |
| dependency | [Hia20 U003](../audits/literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, trace scaling, fixed algebra, injective homogeneous generator and the translation model. |
| dependency | [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Existence of a faithful normal semifinite reference weight. |
| dependency | [Blackadar II.3.1.9(iii)](../literature/pdf/Bla06--author-2017-02-08.pdf#page=75) | Order reversal for inversion. |
| dependency | [Blackadar p. 271](../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) | Form of the ultraweak closure of the finite left ideal. |
| dependency | [Tao, Theorem 1.4.44](../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Scalar monotone convergence for countable sums. |

### Decision reviewed-decreasing-projection

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:32 |
| status | proved |
| reason | The averaging and compression formulas are inverse even in the presence of the fixed projection at one. I accept R1208 including its [source check](../audits/reviews/Yin_R_A1208_v1.md#sources). Hiai's semifinite comparison is independent of these inverse arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All normal weights on the fixed algebra, presentation, translates, observations, endpoints, operations and order. |
| argument | [Argument](#argument) | Bounded averaging, both inverses, trace integration, ideal closures and the two-dimensional example. |
| dependency | [C1256](Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Bounded densities, order, covariance and endpoints in the semifinite algebra. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | The two matrix observations, faithfulness and the finite ideal criterion. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#hia20-u001) | Vector decompositions of arbitrary normal weights on a fixed concrete algebra. |
| dependency | [Hia20 U003](../audits/literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, trace scaling, fixed algebra, injective homogeneous generator and the translation model. |
| dependency | [Blackadar III.2.2.28](../literature/pdf/Bla06--author-2017-02-08.pdf#page=281) | Existence of a faithful normal semifinite reference weight. |
| dependency | [Blackadar II.3.1.9(iii)](../literature/pdf/Bla06--author-2017-02-08.pdf#page=75) | Order reversal for inversion. |
| dependency | [Blackadar p. 271](../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) | Form of the ultraweak closure of the finite left ideal. |
| dependency | [Tao, Theorem 1.4.44](../literature/pdf/Tao11--author-preliminary.pdf#page=123) | Scalar monotone convergence for countable sums. |
| review | [R1208](../audits/reviews/Yin_R_A1208_v1.md#finding) | Full statement and argument including the existence of a presentation, trace integral, finite ideal and order, all eight declared inputs and the comparison. |
