---
author: Yin
---

# Independent blocks of translated rows with shared abelian coordinates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC a way to relax the direct product hypothesis of C2993.
At each fixed block size the rows inside one block use independent copies.
Between blocks an entire abelian group of coordinates may be shared.
Evaluating those coordinates leaves independent algebras with a common matrix index and allows the different blocks to have different conditional laws.

## Statement

### Conditional projections

Use a discrete torsion-free abelian group \(Z\), arbitrary discrete groups \(U_j\) for \(1\le j\le n\), and the product \(Z\times\prod_j U_j\).
Let \(M_j\) be finite rectangular matrices with \(m\) columns over \(\mathcal N(U_j)\), with coefficients depending on the character of \(Z\) through a sum of at most \(s\) characters, as in C3054.
We identify these with matrices over the product algebra, taking the identity in the unused factors.
Write \(\sigma\) for the normalized regular matrix trace on the \(m\) input coordinates.
For \(0<b\le1,\ u>0\) suppose
\[
           \sigma\mathbf1_{[0,u]}(|M_j|)\le b/4
                             \quad (1\le j\le n).
\]
Put \(M_*=(n^{-1}\sum_j M_j^*M_j)^{1/2}\).
Then for \(t\ge0\) with \(ne^{-t/2}\le1/2\),
\[
         \sigma\mathbf1_{[0,u e^{-t}]}(M_*)
                  \le 4(mb)^n+C n e^{-ct},                          \tag{1}
\]
where \(C,c>0\) depend only on \(s,b\).
The \(U_j\) may even be trivial, independently of whether the frequencies in \(Z\) repeat across the blocks.

### Translates under a quadratic inequality

Let \(\Gamma=\langle a,b\rangle\) act by automorphisms of a discrete group \(G\), with regular left convolution.
Take
\[
      B=\sum_{i=1}^m B_i g_i,\qquad P=B B^*\le I,\qquad
      B_i\in M_{k,w}(\mathcal N(G)),\qquad \sum_i B_i B_i^*\ge\kappa I
\]
for \(\kappa>0\) and distinct \(g_i\in G\).
Require the inequality on all vectors
\[
        \langle P\xi,\xi\rangle
             \le e^d\sqrt{\langle (aP)\xi,\xi\rangle
                                \langle(bP)\xi,\xi\rangle},
                                  \qquad d\ge0 .
\]
Set \(x_i=g_1 g_i^{-1}\), \(D=\langle x_i:1\le i\le m\rangle\).
Fix \(\lambda>0\) and assume the following property for arbitrarily large integers \(L\).
For each \(n\ge1\) take elements \(h_{jl}\), \(1\le j\le n,\ 1\le l\le L\), fixing the tuple of \(B_i\) and given by words in \(a^{-1},b^{-1}\) of lengths at most
\[
                               \lambda L n+b_L                       \tag{2}
\]
for some \(b_L\ge0\) independent of \(n\).
Require both of the following properties.

* For each fixed \(j\), the map \(D^L\to G\) sending \((y_l)_l\) to \(\prod_l h_{jl}(y_l)\) is an injective homomorphism.
* There is an internal direct product \(Z\times\prod_{j=1}^n U_j\) in \(G\) as above, with \(h_{jl}(D)\subseteq Z\times U_j\) for all \(j,l\).
  The groups may depend on \(L,n\).

In the scalar regular trace of \(D\) put
\[
     \rho=\max_{\|v\|=1}
                \tau_D\mathbf1_{\{0\}}\left(
                           \left|\sum_i v_i x_i\right|\right),
                            \qquad v\in\mathbb C^m .
\]
Then for every \(q>0\) with \(2^{\lambda q}\rho<1\), \(P\) is injective and
\[
                          \tau((-\log P)^q)<\infty ,                 \tag{3}
\]
where \(\tau\) is the normalized regular trace on the \(k\) coordinates.
In particular \(\rho=0\) gives all positive orders.

For families use a common unbounded set of \(L\), common bounds in (2), a common positive lower bound for \(\kappa\), upper bound for \(d\), and fixed \(m,k,w\).
Replace \(\rho\) by
\[
  \rho_*=\lim_{v_0\downarrow0}\sup_{\rm family,\ \|v\|=1}
        \tau_D\mathbf1_{[0,v_0]}
                   \left(m^{-1}\left|\sum_i v_i x_i\right|^2\right).
                                                                        \tag{4}
\]
If \(2^{\lambda q}\rho_*<1\), (3) is uniformly bounded.
The bound may use the approach to the limit in (4).
It requires no bound on the abelian frequencies or on the number of shared coordinates.

## Argument

### Testing nearly common low spaces

Use Fourier transformation in \(Z\).
Only finitely many characters occur, and their subgroup is free abelian of finite rank.
In particular integration of the conditional spectral traces gives the product trace, by polynomial approximation on the bounded spectral intervals followed by bounded monotone approximation of indicators.
For each block (2) of C3054 gives, except on a set of probability at most \(C e^{-ct}\),
\[
      E_j=\mathbf1_{[0,u e^{-t/2}]}(|M_j(z)|),
              \qquad (\operatorname{tr}_m\otimes\tau_{U_j})(E_j)\le b ,
\]
where \(\operatorname{tr}_m\) is normalized.
We absorb the factor \(1/2\) of the parameter into \(c\).
Discard the union of exceptional sets, of probability at most \(C n e^{-ct}\).

At any remaining character take a vector \(\xi\) in the spectral space of \(M_*(z)\) through \(u e^{-t}\).
Then
\[
        \sum_j\|(I-E_j)\xi\|^2
               \le u^{-2}e^t\sum_j\|M_j(z)\xi\|^2
               \le n e^{-t}\|\xi\|^2 .
\]
For \(T=E_n\cdots E_1\) we obtain \(\|T\xi-\xi\|\le ne^{-t/2}\|\xi\|\).
Indeed telescope \(T-I\) with factors \(E_n\cdots E_{j+1}\) on the left of \(E_j-I\) and apply Cauchy–Schwarz.
Consequently the normalized trace of the low space is at most four times the conditional normalized trace of \(T^*T\), by compression.

Trace the \(U_n\) factor first, using
\[
             (\operatorname{id}_m\otimes\tau_{U_n}) E_n\le mb I_m .
\]
This follows because the left hand side is positive with ordinary matrix trace at most \(mb\).
All preceding \(E_j\) are independent of that factor in the sense of tensor legs.
Since \(E_n^*E_n=E_n\), this step bounds the trace of \(T^*T\) by \(mb\) times the trace of the shorter product's Gram matrix.
Iteration gives \((mb)^n\).
The unit upper bound on the discarded characters proves (1).

### Choosing the block size before the number of blocks

For a fixed tuple the laws of \(m^{-1}|\sum v_i x_i|^2\) form a weakly compact set by norm continuity on the unit sphere.
Thus (4) for a singleton family equals \(\rho\), by the argument for compact families in C2992.
Work henceforth with (4).
Let \(R=(x_1,\ldots,x_m)\), so \(C_0=R^*R/m\) is a positive contraction since \(R R^*=mI\).
For a block of length \(L\) take
\[
        M_j=(Lm)^{-1/2}\big(h_{jl}(x_i)\big)_{l,i}.
\]
By the first group assumption the law of \(M_j^*M_j\) before conditioning is exactly that of
\[
                    \frac1L\sum_{l=1}^L C_0^{(l)}
\]
on \(D^L\) with a single matrix index, by right coset decomposition.
Here the superscript inserts every entry into factor \(l\).
By the second assumption the matrices use the product of the preceding part with at most \(Lm\) characters per block.

Choose numbers \(\rho_*<R_1<R_2<2^{-\lambda q}\).
By C2992 (4), for all large enough \(L\) the normalized mass through \(1/L\) of that average is at most \(R_1^L\), uniformly in the family.
This is the limit at zero for the repeated copies in **one** block.
Fix such an available \(L\) with \(b'=4R_1^L\le1\) and \(m b'\le R_2^L\).
Use \(u=L^{-1/2}\) in (1), with \(b'\) in place of its \(b\).
For the stack \(M_*\) this gives
\[
          \sigma\mathbf1_{[0,u e^{-t}]}(M_*)
                    \le 4 R_2^{Ln}+C n e^{-ct},
                          \qquad n e^{-t/2}\le 1/2 .                  \tag{5}
\]
Here the notation \(M_*\) still denotes the square root of the average of Grams.
All constants may now depend on this fixed \(L\).

### Returning to the original cut

Set \(Q_s=\mathbf1_{[0,e^{-s}]}(P)\) and let \(V\) be the column of the \(B_i^*\), with \(V^*V\ge\kappa I\).
On \(Q_s\) the inverse step as in C2993 gives
\[
        \|(M_*\otimes I_w)V\xi\|^2
                 \le m^{-1}\exp(2d-2^{-\lambda L n-b_L}s)\|\xi\|^2.
\]
Indeed each inverse letter takes the current upper bound on a unit vector to at most \(e^d\) times its square root, since the other form is a contraction.
In row \(jl\) of the unscaled stack the map on \(V\xi\) is \(h_{jl}(g_1)(h_{jl}B)^*\xi\).
This uses the fixed tuple and puts the group elements on the left without commuting them past the coefficients.
Taking the mean of the squared norms gives the displayed bound.

Use \(t=n^2\) in (5) for large \(n\).
Choose \(A_1>0\) and set
\[
      s_n=A_1 n^2 2^{\lambda L n+b_L}.
\]
Require \(m^{-1}\exp(2d-A_1 n^2)<\kappa u^2 e^{-2n^2}\) for all large \(n\).
For instance \(A_1=3\) suffices after increasing the initial \(n\).
The projection onto the lower cut of \(M_*\otimes I_w\) at \(u e^{-n^2}\) is then injective on the images by \(V\) of the space of \(Q_{s_n}\), by the lower bound on \(V^*V\).
Rank comparison as in C2993 (6), with \(w\) copies of the input trace in size \(m\), yields
\[
            \tau Q_{s_n}\le (wm/k)(4 R_2^{Ln}+C n e^{-c n^2}).
\]
This proves injectivity by normality of the trace.
The tail integral for the \(q\)-th moment on each interval \([s_n,s_{n+1}]\) is at most \(s_{n+1}^q \tau Q_{s_n}\).
These bounds are summable because \(2^{\lambda q}R_2<1\).
The initial interval costs at most its right endpoint to the power \(q\), proving (3) including the stated uniformity.

## Current assessment

[Selected decision](#decision-reviewed-shared-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower singular cut of a stack when distinct blocks can use the same abelian variables. Transfer to every logarithmic moment below the scalar rate threshold under the inverse word assumptions, including the uniform version. |
| argument | [Argument](#argument) | Discarding exceptional characters at a fixed trace level, estimating an ordered product of conditional projections, using the rate inside one block and projecting the images of a low cut in the original group. |
| dependency | [C3054](Yin_C_A3054_v1.md#statement) | A single averaged quantile controls the conditional mass on all but an exponentially small set at smaller thresholds. |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Limit (4) for a family of identical copies with one common matrix index and the compact scalar law argument. |
| dependency | [C2993](Yin_C_A2993_v1.md#decision-reviewed-independent-words) | Translation of rows into a direct product within each block, inverse step and spectral projection comparison (6). |

### Decision reviewed-shared-coordinates

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:40 |
| status | proved |
| reason | One averaged cut per block gives exponentially small exceptional parameter sets. The conditional projections can then be traced over separate factors. R3050 checks the fixed block length, the two rates and the factor restoring the input traces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower singular cut of a stack when distinct blocks can use the same abelian variables. Transfer to every logarithmic moment below the scalar rate threshold under the inverse word assumptions, including the uniform version. |
| argument | [Argument](#argument) | Discarding exceptional characters at a fixed trace level, estimating an ordered product of conditional projections, using the rate inside one block and projecting the images of a low cut in the original group. |
| dependency | [C3054](Yin_C_A3054_v1.md#decision-reviewed-two-torus-cuts) | A single averaged quantile controls the conditional mass on all but an exponentially small set at smaller thresholds. |
| dependency | [C2992](Yin_C_A2992_v1.md#decision-reviewed-independent-rows) | Limit (4) for a family of identical copies with one common matrix index and the compact scalar law argument. |
| dependency | [C2993](Yin_C_A2993_v1.md#decision-reviewed-independent-words) | Translation of rows into a direct product within each block, inverse step and spectral projection comparison (6). |
| review | [R3050](../audits/reviews/Yin_R_A3050_v1.md#finding) | Independent review of both estimates, including the conditional product, the choice of block length, the common constants and the projection comparison. |
