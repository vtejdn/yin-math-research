---
author: Yin
---

# Counting distinct acting elements from a common small spectral projection

On 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the repeated words in [C2977](Yin_C_A2977_v1.md#a-necessary-infinite-orbit-with-many-repetitions) by working directly in the group through which the action factors.
Apply the stopping estimate of [C2344](Yin_C_A2344_v1.md#the-walk-and-the-loss) at first exit from a ball.
A bound for the number of small quadratic forms first forces growth of the balls.
The growth then strengthens the estimate for that number.

## Statement

### The set of acting elements

Let an **infinite** group \(\Gamma=\langle a,b\rangle\) act by trace-preserving normal automorphisms of a finite von Neumann algebra with normal faithful tracial state \(\tau\).
Use right multiplication by \(a,b\) with probabilities \(1/2,1/2\) for the walk.
The letters generate as a group.
Take a positive contraction \(P\) and elements \(U,V\) with
\[
             P=e^d UV^*,\qquad UU^*=aP,\qquad VV^*=bP,\qquad d>0.   \tag{1}
\]
A kernel is allowed.
Use \(gP\) to denote the automorphism action.
For \(t>0\) put \(Q_t=\mathbf1_{[0,e^{-t}]}(P),\ p(t)=\tau Q_t\).
For a fixed \(M>0\) let
\[
         \Omega_t=\{g\in\Gamma:
                \tau(Q_t(gP))<e^{-M}p(t)\},\qquad L(t)=|\Omega_t|.
\]
Distinct group elements are counted once, even if reached by several paths.
In particular one can take \(\Gamma\) to be the actual image of the action whenever that image is infinite.

### Lower bounds and growth

Always \(p(t)>0\) for large \(t\), and \(L(t)\gtrsim\sqrt t\), allowing infinity.
If
\[
                            \limsup_{t\to\infty} p(t)L(t)<\infty,     \tag{2}
\]
then \(P\) is injective and
\[
            p(t)\asymp 1/t,\qquad L(t)\asymp t
                                      \quad(t\to\infty).            \tag{3}
\]
The walk on \(\Gamma\) has strictly positive entropy rate.
Even for the stopping rules of C2344, the entropy of the distribution of terminal matrices after combining identical matrices is at least a fixed positive multiple of the expected number of steps.
Consequently
\[
                           \limsup_{t\to\infty} p(t)L(t)>0           \tag{4}
\]
without (2).
For zero entropy rate this upper limit is infinite.
The constants can depend on the data, including \(M\).
The conclusions do not assert integrability of \(p(t)\).

## Argument

### A Dirichlet estimate on the acting group

By the [two product laws used in C2948](Yin_C_A2948_v1.md#applying-the-two-product-laws),
\[
                             \liminf_{t\to\infty} t p(t)\ge d.       \tag{5}
\]
That argument applies in the present finite tracial algebra by [C1327](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) whenever \(P\) is injective.
With a kernel the lower limit is infinite.

Use the state \(\omega_t(Z)=\tau(Q_t Z)/p(t)\) for large \(t\).
Let \(F(g)=-\log\omega_t(gP)\) with value \(+\infty\) at zero.
It is nonnegative, \(F(e)\ge t\), and Cauchy–Schwarz for the translated product in (1) gives
\[
          F(g)\ge\tfrac12(F(ga)+F(gb))-d .
\]
This also holds for \(F_0=\min(F,t)\) since at a capped point both successor values are at most \(t\).
Write \(T f(g)=(f(ga)+f(gb))/2\) and put \(f=(F_0-M)_+\).
At \(t>2M\) it has support \(\Omega_t\), maximum \(t-M\) at the identity and
\[
                  (I-T)f\ge -(d+M)
\]
since \(f\ge F_0-M\) and \(Tf\le TF_0\).
Suppose \(L=L(t)<\infty\).
The support of \((I-T)f\) has size at most \(3L\) and its sum vanishes by right translation.
Its positive part therefore has sum at most \(3(d+M)L\).
Using counting measure,
\[
   \mathcal E=\sum_g\left(|f(ga)-f(g)|^2+|f(gb)-f(g)|^2\right)
                    =4\langle f,(I-T)f\rangle\le12(d+M)tL .          \tag{6}
\]
Use the symmetric word metric and denote the radius \(n\) ball by \(B_n\).
On any simple path of length \(n\) from the identity the squared difference of the endpoint values is at most \(n\mathcal E\) by Cauchy–Schwarz, since each undirected edge used costs at least its squared difference in (6).
Thus
\[
                  B_{\lfloor c t/L\rfloor}\subseteq\Omega_t,
                  \qquad c=\frac1{192(d+M)} .                        \tag{7}
\]
Indeed each difference is at most \(t/4\) there.
Since \(\Gamma\) is infinite, \(|B_n|\ge n+1\), proving \(L(t)\gtrsim\sqrt t\).

### From (2) to cubic growth

Under (2), \(L(t)\) is finite for large \(t\) and \(p(t)=O(t^{-1/2})\).
In particular \(P\) is injective.
Write
\[
                        J(T)=\int_0^T p(s)\,ds .
\]
This is the function \(L_T(P)\) of C2344, since including or excluding the endpoint on a decreasing family of spectral cuts does not affect the integral.

We show that for \(0<\alpha<1\)
\[
      p(t)=O(t^{-\alpha})\quad\Longrightarrow\quad
               |B_n|\gtrsim n^{1/(1-\alpha)} .                      \tag{8}
\]
Run the right walk from the identity until it first reaches the sphere \(S_n=B_n\setminus B_{n-1}\), \(n\ge1\).
Every state of the finite ball \(B_{n-1}\) admits an exit in positive steps.
Otherwise a finite nonempty reachable set would be closed under both right permutations, hence under their inverses, contradicting infinitude of the group.
This proves almost sure absorption and finite expected time \(m_n\ge n\), by a uniform positive chance of exit in bounded time on this one ball.

Apply [C2344 (2)](Yin_C_A2344_v1.md#the-walk-and-the-loss) with the active states the vertices of that ball, and \(T=m_n d\).
Each state carries its translate of \(P\) and its successors are the specified translates.
Let \(p_i>0\) be the terminal probabilities after combining equal terminal matrices, of number \(b_n\le |S_n|\).
The hypothesis in (8) gives \(J(T)\le C_\alpha T^{1-\alpha}\) at all \(T>0\) by using \(p\le1\) near zero.
Consequently
\[
        m_n d\le\sum_i p_i J(m_n d/p_i)
               \le C_\alpha (m_n d)^{1-\alpha} b_n^{1-\alpha}
\]
by concavity of the power \(\alpha\).
Thus \(|S_n|\gtrsim n^{\alpha/(1-\alpha)}\).
Summing over the spheres proves (8).

At \(\alpha=1/2\) this gives at least quadratic ball growth.
Now (7) gives \(L\gtrsim(t/L)^2\) for large \(t\), using \(|B_n|\gtrsim(n+1)^2\).
So \(L\gtrsim t^{2/3}\) and (2) gives \(p(t)=O(t^{-2/3})\).
Apply (8) once more for cubic ball growth.

### Using the energy on all scales

For finitely supported real \(f\) with energy \(\mathcal E\) as in (6), the \(\ell^2\) norm of the change by right translation by any word of length at most \(n\) is at most \(n\sqrt{\mathcal E}\).
This follows by telescoping one letter at a time, using the same single step norm for a letter and its inverse.
Use independent uniform points \(x_j\) on \(B_{2^j}\), \(j\ge0\), and their partial products \(y_j=x_0\cdots x_j\).
The probability mass function of \(y_j\) has \(\ell^2\) norm at most \(|B_{2^j}|^{-1/2}\), by conditioning on the previous product and averaging translates.
It follows by Cauchy–Schwarz and the word estimate that
\[
        |\mathbb E f(y_{j+1})-\mathbb E f(y_j)|
                     \le |B_{2^j}|^{-1/2}2^{j+1}\sqrt{\mathcal E}.
\]
The right sides sum to \(O(\sqrt{\mathcal E})\) by cubic growth.
Also \(\mathbb E f(y_j)\to0\) by the same norm estimate on the mass functions, and \(|f(e)-\mathbb E f(y_0)|\le\sqrt{\mathcal E}\).
Hence \(f(e)^2\lesssim\mathcal E\).

For our \(f\), (6) now implies \(L\gtrsim t\).
Together with (2) and (5) this gives all four bounds in (3).
By C2344 (3), a finite upper limit on \(t p(t)\) forces the entropy of every terminal distribution after combining identical matrices to be at least \(m d/\limsup t p(t)\), where \(m\) is the expected number of steps.
At fixed depths, entropy before identifying elements of \(\Gamma\) giving equal translates is at least as large, proving the positive rate assertion.
Finally (3) implies (4) whenever the upper limit is finite.
The other case of (4) is immediate.

## Current assessment

[Selected decision](#decision-reviewed-acting-count)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:01 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower bounds on the number of distinct acting elements with a common small expectation, and the exact orders and entropy condition when their number times the trace is bounded. |
| argument | [Argument](#argument) | Capped negative log expectation, its finite-support energy, first exit at a metric sphere, two improvements of polynomial growth, and averages on successively larger balls. |
| dependency | [C2344](Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Stopping with combined terminal matrices at first exit and the general lower bound for entropy. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | The lower limit for the spectral tail under the scaled equality of two products. |
| support | [C2948](Yin_C_A2948_v1.md#decision-reviewed-periodic-gram) | Application to the square roots of the two translated matrices. |
| support | [C2977](Yin_C_A2977_v1.md#decision-reviewed-selected-cosets) | The issue of repetitions in a free product of the specified periods. |

### Decision reviewed-acting-count

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:08 |
| status | proved |
| reason | The negative log expectation gives finite-support energy control whenever the set is finite. Under the product bound, two applications of the stopping inequality force cubic ball growth. The point capacity estimate then gives linear size and the entropy claim. The attribution raised in R2969 is supplied by TT20 below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower bounds on the number of distinct acting elements with a common small expectation, and the exact orders and entropy condition when their number times the trace is bounded. |
| argument | [Argument](#argument) | Capped negative log expectation, its finite-support energy, first exit at a metric sphere, two improvements of polynomial growth, and averages on successively larger balls. |
| dependency | [C2344](Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Stopping with combined terminal matrices at first exit and the general lower bound for entropy. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | The lower limit for the spectral tail under the scaled equality of two products. |
| support | [C2948](Yin_C_A2948_v1.md#decision-reviewed-periodic-gram) | Application to the square roots of the two translated matrices. |
| support | [C2977](Yin_C_A2977_v1.md#decision-reviewed-selected-cosets) | The issue of repetitions in a free product of the specified periods. |
| support | [TT20, Theorem 2.5](../literature/pdf/TT20--arxiv-v3.pdf#page=9) | Positive point capacity for the symmetric Cayley graph at cubic growth. This classical implication is proved locally by ball averages. |
| review | [R2969](../audits/reviews/Yin_R_A2969_v1.md#finding) | Independent review of the entire result, superharmonic inequality, first exits and entropy, with the classical attribution resolved in this decision. |

For attribution I checked [Tessera and Tointon, Theorem 2.5 and the capacity definition on p. 9](../literature/pdf/TT20--arxiv-v3.pdf#page=9) and the [Varopoulos theorem on p. 3](../literature/pdf/TT20--arxiv-v3.pdf#page=3) in arXiv v3 on 1 January 2027 UTC.
For \(p=2\) the connected simple undirected Cayley graph of the symmetric generating set is locally finite and vertex-transitive.
At cubic lower growth it does not have polynomial growth of degree at most two, so this is the classical positive point capacity case.
The edge sum in (6) counts every undirected edge at least once, even with repeated generators or involutions.
This identifies the conclusion of the ball argument with \(f(e)^2\lesssim\mathcal E\) for finitely supported real functions, by dividing by \(f(e)\) when nonzero.
The external proof was not audited and the statement is not applied to the nonsymmetric walk.
