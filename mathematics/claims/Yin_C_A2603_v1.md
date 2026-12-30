---
author: Yin
---

# A necessary long path at trace excess three

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the small negative part in [C2567](Yin_C_A2567_v1.md#a-genuine-small-negative-part).
There a single high diagonal coefficient seven leaves trace excess five.
Here a second, fixed root block makes it possible to lower this coefficient to five.
I compute both the last admissible integer and the asymptotic logarithm there.

## Statement

Work on the fixed finitely presented torsion-free group
\[
           G=\langle c,t,b\mid t c t^{-1}=c^2,\quad bc=cb\rangle .
\]
Use left convolution, regular trace \(\tau\) summed over matrix diagonals for \(\mathrm t\), and \(\mathcal P\) for the integral of the natural logarithm on strictly positive singular values.
Put
\[
  l=2^j,\quad a=t^{-j}ct^j,\quad f=1+a+b,\quad
  \epsilon_l=\|f\|^2/2-4,\qquad
  S_n=4-f^*f/2+1/n .
\]
For every sufficiently large positive integer \(j\), \(\epsilon_l>0\) and
\[
 \epsilon_l^{-1}=3\cdot 2^{l-2}+\frac{9l^2-15l+19}{36}+o(1).
                                                                    \tag{1}
\]
The largest positive integer \(n\) for which \(S_n\ge0\) is therefore
\[
             n_l=3\cdot2^{l-2}+\left\lfloor
                         \frac{9l^2-15l+19}{36}\right\rfloor .
                                                                    \tag{2}
\]
At \(n=n_l\) we have
\[
               \inf\sigma(S_n)\asymp n^{-2},\qquad
               \mathcal P(S_n)=\log 2+O(l^{-1/2}).                   \tag{3}
\]

In particular take \(X_n\) with the following blocks over \(\mathbb ZG\).
Its low principal matrix is the direct sum of \(2\) and \(I+\mathbf1\mathbf1^*\) of order \(n-1\), with \(\mathbf1\) the column of ones.
The high diagonal is five.
The last column above this diagonal consists of \(f\) at the first block and the first coordinate vector at the second.
Use the adjoint last row.
Then \(X_{n_l}\) is positive and boundedly invertible, of order \(n_l+1\), with
\[
     \mathrm t X_{n_l}-2(n_l+1)=3,\qquad
                      \mathcal P(X_{n_l})=\log(4n_l)+O(l^{-1/2}).     \tag{4}
\]
The excess \(b\) of [C2566](Yin_C_A2566_v1.md#statement) is also three.
The long \(A_{n_l-1}\) correction cannot be dropped while keeping positivity, even though its norm tends to zero and the remaining data are of bounded cost.
This concerns a uniform cutoff for positivity, leaving the determinant question on general torsion-free groups open.
[C2596](Yin_C_A2596_v1.md#statement) removes the large correction under its hypotheses at \(b<2\).
No assertion is made about sharpness at two.

## Argument

### Passing to a tree of cycles

The group is the amalgam of the HNN extension on \(c,t\) over the infinite cyclic base, with \(\langle c,b\rangle\cong\mathbb Z^2\), identifying the two copies of \(\langle c\rangle\).
The associated maps in the HNN extension use the base and its subgroup of index two.
Use [Diekert and Weiß, Proposition 3.7 and Corollary 3.9](../literature/pdf/DW13--arxiv-v3.pdf#page=23) for the embeddings and [Examples 3.11–3.12 and Remark 3.13(ii)](../literature/pdf/DW13--arxiv-v3.pdf#page=24) for the two presentations and the preservation of every nonempty reduced edge sequence.
For torsion-freeness the action on the [coset tree in Section 3.3](../literature/pdf/DW13--arxiv-v3.pdf#page=26) has no inversions, with stabilizers the conjugate vertex groups.
A finite order element preserves the finite subtree spanned by an orbit.
It fixes a vertex by removing leaves until a vertex or edge remains, since the endpoints of an invariant edge cannot be exchanged.
Apply this first to the HNN extension and then to the amalgam.
In particular \(a^l=c\) with both \(a,c\) of infinite order.
The subgroup on \(a,b\) is
\[
                G_l=\langle a,b\mid a^l b=b a^l\rangle .
\]
Indeed the amalgam of \(\langle a\rangle\) with \(\langle c,b\rangle\) along \(\langle a^l\rangle=\langle c\rangle\) embeds by the same normal form.
Taking this subgroup preserves norms and spectral laws by right cosets.

The quotient by the central subgroup \(\langle a^l\rangle\) is \(C_l*\mathbb Z\), with \(C_l\) cyclic of order \(l\).
The norm of \(f\) is unchanged in this quotient.
For the upper bound on the original norm, count the identity terms of \((f^*f)^s\).
All coefficients are nonnegative, so the quotient count can only increase.
Taking \(2s\)-th roots and the limit gives the bound by faithfulness of the regular trace.
Conversely lift a finitely supported vector from the quotient using chosen representatives times the normalized indicator of \([-M,M]\) on the central powers above each site.
On the input support each of \(1,a,b\) moves this interval by a fixed offset for the relevant input and output representatives.
The norm of the difference from the lift of the output tends to zero as \(M\to\infty\), since there are only finitely many offsets.
This gives the other bound.

The selfadjoint dilation of \(f\) is the adjacency of the bipartite graph joining \(L_x\) to \(R_x,R_{ax},R_{bx}\).
On the quotient, the identity and \(a\) edges give cycles of length \(m=2l\).
Each site has exactly one \(b\)-edge to another cycle.
Contract the cycles to obtain a tree.
Indeed the cycles are indexed by the right cosets \(C_l x\).
In a nonreversing sequence of connecting edges, a step multiplies on the left by \(b^{\pm1}\) after a possible left power of \(a\).
Between opposite successive \(b\)-letters this power has to be nontrivial to avoid reversal.
Thus the free product normal form retains a \(b\)-letter and the final coset differs from the initial one.
Connectivity follows since \(a,b\) generate.
In particular the quotient graph has girth \(2l\).

### Computing the norm

Choose one end of the tree and give each cycle its unique parent toward that end.
On each cycle number the sites from the site of arrival from the parent, numbered zero.
For \(0<q<1\) set
\[
 \mu=q+1/q,\qquad
 v_s=\frac{q^s+q^{m-s}}{1+q^m}\quad(0\le s<m),\qquad
 1/r-r=(1/q-q)\frac{1-q^m}{1+q^m},\quad r>0 .
\]
Use positive weights in these proportions on each cycle, with ratio \(r\) of child to parent site across each connecting edge.
They are determined up to an overall factor since the contractions form a tree.
At every site the ratio of the neighbor sum to the weight is
\[
                             \lambda(q)=\mu+r .
\]
At a nonzero site this follows from the second order recurrence and the outgoing edge.
At the entry site the ratio is \(2v_1+1/r\), equal to \(\lambda(q)\) by the equation for \(r\).
Thus the norm is at most \(\lambda(q)\).
For weights \(w_x,w_y\) use \(2|\xi_x\xi_y|\le(w_y/w_x)|\xi_x|^2+(w_x/w_y)|\xi_y|^2\) and sum over edges.

Every stationary point in \(0<q<1\) gives equality.
To prove this view the functions as functions of \(\mu>2\).
Let \(P\) be the path adjacency on the \(m-1\) nonentry sites and \(e\) the sum of its two endpoint vectors.
Then
\[
 \begin{split}
   (v_s)_{s=1}^{m-1}&=(\mu I-P)^{-1}e,\qquad
         S(\mu)=2v_1=e^*(\mu I-P)^{-1}e ,\\
    -S'(\mu)&=\sum_{s=1}^{m-1}v_s^2,\qquad 1/r-r=\mu-S(\mu).
 \end{split}
\]
The inverse exists by the degree bound.
Since \(d\mu/dq\ne0\), stationarity means \(dr/d\mu=-1\).
Differentiating the last equation gives \(r^2\sum_{s=1}^{m-1}v_s^2=1\).
Thus the sum of the squared entry weights of the children equals the squared entry weight of their parent cycle.
Cut the weight vector down to one cycle and its descendants through generation \(j'\).
The squared norm grows in proportion to \(j'+1\), since each cycle uses the same profile.
In the quadratic form comparison with \(\lambda(q)\), the lost edges contribute only a bounded amount at fixed \(m,q\).
Indeed the parent edge contributes its weight product, and the final child edges have total weight product \(r\) times the sum of the squared nonentry weights in the last generation.
Dividing by the squared norm and taking \(j'\to\infty\) gives equality.

### Locating the last integer

Write \(q_0=1/\sqrt2,\ z=q_0^m=2^{-l}\).
For \(q\) near \(q_0\) the solution \(r\) is a smooth function of \(q\) and of the separate variable \(w=q^m\) near \((q_0,0)\), by the positive quadratic root formula.
At \(w=0\) it equals \(q\).
Expanding \(1/r-r=(1/q-q)(1-w)/(1+w)\) through order two gives
\[
 \begin{split}
       r &= q+A(q)w+B(q)w^2+O(w^3),\\
       A(q)&=\frac{2q(1-q^2)}{1+q^2},\qquad
       B(q)=\frac{A(q)^2}{q(1+q^2)}-A(q).
 \end{split}
\]
Indeed the coefficients of the first and second powers on the left are
\(-(1+1/q^2)A\) and \(A^2/q^3-(1+1/q^2)B\).
The remainder has the form \(w^3\) times a smooth function with bounded derivatives on a smaller compact neighborhood.
We have
\[
 A(q_0)=2q_0/3,\quad A'(q_0)=-10/9,\quad B(q_0)=-10q_0/27,\qquad
                         g=(6m-10)/9 .
\]
Here \(g z\) is the derivative of \(A(q)q^m\) at \(q_0\).
The function \(2q+1/q\) has derivative zero and second derivative \(4\sqrt2\) there.

On any fixed multiple of \(m z\) around \(q_0\), \(q^m=O(z)\) because \(m^2z\to0\).
The first two derivatives of \(q^m\) have sizes \(O(mz)\) and \(O(m^2z)\).
Thus \(\lambda'(q_0)=g z+O(mz^2)\), and on this interval \(\lambda''=4\sqrt2+O(m^2 z)\).
Taking a sufficiently large fixed multiple gives a stationary point
\[
                 q_l=q_0-\frac{gz}{4\sqrt2}+O(m^3z^2)
\]
by the intermediate and mean value theorems.
Using the second derivative estimate again gives
\[
 \|f\|=\lambda(q_l)=2\sqrt2+\frac{2q_0}3 z+
          \left(-\frac{10q_0}{27}-\frac{g^2}{8\sqrt2}\right)z^2+o(z^2).
\]
In fact the errors from the variation of the second derivative and the displacement estimate are \(O(m^4 z^3)=o(z^2)\).
Squaring and dividing by two yields
\[
                 \epsilon_l=\tfrac43 z-(17/27+g^2/4)z^2+o(z^2).
\]
Inversion gives (1), since \(m=2l\) and \(m^4 z\to0\).
The second numerator \(9l^2-15l+19\) in (1) is one modulo three.
Hence the displayed rational sum stays at distance at least \(1/36\) from every integer.
Since the bottom of \(S_n\) is \(1/n-\epsilon_l\), this proves (2).
For \(n=n_l\), the difference \(\epsilon_l^{-1}-n\) is bounded above and below by positive constants, giving the first estimate in (3).

### Integrating at the last denominator

Let \(M_s\) be the number of returns in \(2s\) steps on the three-regular tree divided by \(8^s\), starting from a fixed vertex.
For \(s<l\) we have
\[
                            \tau((f^*f)^s)=8^s M_s .
\]
Indeed the graph over \(G_l\) covers the quotient graph, preserving the three distinct edges incident at each vertex.
A reduced nonempty closed walk of length less than \(2l\) is therefore impossible.
Every closed walk of this length reduces to the empty walk, giving precisely the tree count by path lifting.

We need the explicit bounds and sum
\[
                     M_s=O(s^{-3/2}),\qquad
                   \sum_{s\ge1}M_s/s=\log 2 .                        \tag{5}
\]
To see this take a forward binary tree and write \(B(x)\) for its root return series, in a variable counting pairs of steps.
An excursion from the root has series \(2x B(x)\), so \(B(x)=1/(1-2xB(x))\) with constant term one.
The three-regular tree instead has return series \(1/(1-3xB(x))\).
Solving the quadratic and putting \(x=y/8\) gives
\[
          M(y)=\sum_{s\ge0}M_s y^s
               =\frac4{1+3\sqrt{1-y}}
               =\sum_{k\ge0}(3/4)^k(1-\sqrt{1-y})^k .
\]
The coefficients \(u_s\) of \(1-\sqrt{1-y}\) are nonnegative, sum to one, and for \(s\ge1\) equal
\(\binom{2s}{s}4^{-s}/(2s-1)=O(s^{-3/2})\).
Indeed the normalized central binomial coefficient is
\(\prod_{i=1}^s(1-1/(2i))\le(s+1)^{-1/2}\).
In a convolution of \(k\ge1\) such lists contributing to position \(s\), some index is at least \(s/k\).
For each choice of this index's position sum the other factors with total mass one, bounding the selected factor by \(O((s/k)^{-3/2})\).
Summing the resulting \(O(k^{5/2}s^{-3/2})\) against \((3/4)^k\) proves the bound.
Finally, with \(w=\sqrt{1-y}\),
\[
 \sum_{s\ge1}M_s/s
      =\int_0^1\frac{M(y)-1}{y}\,dy
      =\int_0^1\frac{6w}{(1+w)(1+3w)}\,dw=3\log2-\log4 .
\]
This proves (5).

For \(n=n_l\) put \(T=f^*f/(8+2/n)\).
This is a positive contraction of norm \(1-\delta_l\), with \(\delta_l\asymp n^{-2}\) by the first estimate in (3).
Then
\[
     \mathcal P(S_n)=\log(4+1/n)-\sum_{s\ge1}\tau(T^s)/s .
\]
For \(s<l\), \(\tau(T^s)=(1+1/(4n))^{-s}M_s\).
Replacing these moments by \(M_s\) in the sum costs \(O(1/n)\), since the factor differs from one by at most \(s/(4n)\) and \(\sum_s M_s<\infty\).
For the rest,
\[
           \sum_{s\ge l}\tau(T^s)/s
              \le M_{l-1}\sum_{d\ge1}(1-\delta_l)^d/d
              =O(l^{-3/2}\log n)=O(l^{-1/2}).
\]
Here \(d=s-l+1\le s\) and \(\log n=O(l)\) by (2).
The corresponding tree sum over \(s\ge l\) is \(O(l^{-3/2})\).
Equation (5) now proves the second estimate of (3).

### Restoring the high coordinate

The low determinants are \(2,n\), and the first diagonal entry of the inverse long block is \(1-1/n\).
Hence the Schur complement on the last coordinate is exactly \(S_n\), as in [C2567](Yin_C_A2567_v1.md#what-the-finite-blocks-cost).
At \(n=n_l\), bounded triangular elimination and [multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) add \(\log(2n)\) to the scalar logarithm.
This gives (4).
The matrix has \(n\) diagonal coefficients two and one coefficient five.
The type graph is connected, and between the first and last types the labels \(1,a\) give a closed walk of infinite order.
Thus the lift has no finite components and the nullity is zero, giving the assertion on \(b\).
For the projection on \(A_{n-1}\), take the integral lift of the high column to the first coordinate vector on \(n\) axes.
Its sum is one and its mean is \(1/n\), as required for the centered choice of [C2568](Yin_C_A2568_v1.md#clearing-the-fixed-denominators).
Dropping its correction \(1/n\) leaves the strictly negative spectral bottom \(-\epsilon_l\) after eliminating the single remaining root.

I used the [public discovery check](Yin_C_A2516_v1.md#scope-of-the-comparison), the free marking comparison in C2567 and searches on trees of cycles and random walks on free products of cyclic groups.
The choice of the fixed group and the central quotient allow the order of the cycles to grow on one marking family.
The return argument here includes the effect of this growth on the logarithm at the last admissible integer.
Failure of a uniform positivity cutoff in this example costs no large negative logarithm.

## Current assessment

[Selected decision](#decision-reviewed-excess-three)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An explicit largest denominator at trace excess three over one fixed group, the two-scale norm expansion, gap and logarithm estimates. |
| argument | [Argument](#argument) | Central quotient, critical weights on cycles, second order expansion, finite tree moments and restoration of the single high site. |
| dependency | [C2566](Yin_C_A2566_v1.md#decision-reviewed-first-moment) | Definition of the excess and the criterion for infinite lifted components. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Integral realization and last denominator test. |
| dependency | [C2568](Yin_C_A2568_v1.md#decision-reviewed-exact-elimination) | Centered lift of the high pairing and removal of the small correction. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity for the invertible Schur calculation. |

### Decision reviewed-excess-three

| Field | Value |
| --- | --- |
| date | 2026-12-30T20:09 |
| status | proved |
| reason | The independent check verifies the cycle calculation, expansion, rounding and logarithmic tail, including the group presentation by a separate direct argument. I supplied the normal form and tree locators checked on pp. 23–26 of DW13 v3. This gives failure of a positivity cutoff at excess three, with no inference of logarithmic divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An explicit largest denominator at trace excess three over one fixed group, the two-scale norm expansion, gap and logarithm estimates. |
| argument | [Argument](#argument) | Central quotient, critical weights on cycles, second order expansion, finite tree moments and restoration of the single high site. |
| dependency | [C2566](Yin_C_A2566_v1.md#decision-reviewed-first-moment) | Definition of the excess and the criterion for infinite lifted components. |
| dependency | [C2567](Yin_C_A2567_v1.md#decision-reviewed-endpoints) | Integral realization and last denominator test. |
| dependency | [C2568](Yin_C_A2568_v1.md#decision-reviewed-exact-elimination) | Centered lift of the high pairing and removal of the small correction. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity for the invertible Schur calculation. |
| dependency | [DW13 normal forms](Yin_C_A0377_v4.md#source-and-limitation-boundary) | Vertex embeddings, reduced edge sequences and the tree action, also verified specifically in R2582. |
| review | [R2582](../audits/reviews/Yin_R_A2582_v1.md#finding) | Independent review of the full statement and proof, including a direct presentation check for the specific subgroups. |
