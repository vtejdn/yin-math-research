---
author: Yin
---

# Exact decay exponents force an infinite-dimensional space of translates

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
After accounting for the size of the exceptional spectral space, the decay exponent cannot decrease under left multiplication by a matrix with integrable positive logarithm.
This gives a module obstruction at every width.
For three columns it rules out full rank in [C2302 (3)](Yin_C_A2302_v1.md#statement) and excludes dimension two as well.

## Statement

### Rows of positive decay exponent

Take an infinite signed Gram string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) in a torsion-free group \(G\).
Use \(A_i=I-T_i\) of width \(k\), \(S_i=I-T_i^2\), the descending \(H_i\) of [C2075](Yin_C_A2075_v1.md#the-iteration), and the regular trace \(\mathrm t\) summed on matrix diagonals.
Let \(\mathscr L_G\) be the ring of affiliated operators with integrable positive logarithm and \(p_t=\mathbf1_{[0,e^{-t}]}(|A_0|)\).
For a matrix \(Y\) over this ring with \(k\) inputs and any finite number of outputs set
\[
  \lambda(Y)=\sup\left(\{0\}\cup
     \left\{\delta>0:\quad
       \mathrm t\,\mathbf1_{(e^{-\delta t},\infty)}(|Yp_t|)
                             =o(1/t)\ \text{as }t\to\infty\right\}\right).
\]
Use the usual closed affiliated products.
Write \(\mathcal J\) for the rows of strictly positive exponent.
For bounded rows this is [C2242 (5)](Yin_C_A2242_v1.md#errors-on-the-first-small-space).
Let \(R_i\) be the column of blocks formed by separating the left cosets of \(H_i\) in \(A_i\) and translating each to \(H_i\) as in [C2236](Yin_C_A2236_v1.md#choosing-the-entries-in-the-descending-subgroups).

Then
\[
 \begin{split}
 \lambda(VY)&\ge\lambda(Y),\qquad
 \lambda(Y+Z)\ge\min(\lambda(Y),\lambda(Z)),\\
 \lambda(A_i)&=\lambda(R_i)=\lambda(S_i)=\lambda(E_{H_i}S_i)=2^{-i}.
                                                                    \tag{1}
 \end{split}
\]
Here the first two bounds allow all compatible matrices over \(\mathscr L_G\).
Stacking takes the minimum of the exponents.
In particular \(\mathcal J\) is a left submodule, and any finitely generated part of it has a uniform positive lower bound on the exponent.

Let \(H\) be a finitely generated subgroup of \(G\) and \(D\) a division subring of \(\mathscr L_G\) with the same identity, normalized by \(H\).
Use \(\mathcal A=\sum_{s\in H} D s\) with finite sums, allowing linear dependencies.
In
\[
              \mathcal M=\mathscr L_G^{1\times k}/\mathcal J
\]
write \(\xi\) for the column of classes of the coordinate rows.
Suppose matrices over \(\mathcal A\) with \(k\) inputs have strictly positive exponents tending to zero.
Then
\[
       \mathcal J\cap\mathcal A^{1\times k}
          \ \text{is not finitely generated over }\mathcal A,
       \qquad
       \dim_D \operatorname{span}_D\{s\xi_l:s\in H,\ 1\le l\le k\}
                      =\infty.                                     \tag{2}
\]
In fact the first assertion allows an arbitrary subring with identity in place of \(\mathcal A\) under the same condition on exponents.
For **every** \(H=H_j\), (2) holds for every such \(D\), by taking all the later \(R_i\).

### Three columns

Use the hypotheses and notation of [C2302](Yin_C_A2302_v1.md#statement) with abelian \(K\), including the minimal \(Q\), dimensions \(p,d\) and order of \(g,h\) at each selected level \(j\).
In \(\mathcal M\) use the field \(F=\operatorname{Frac}(\mathbb Q K)\), the \(F\)-span \(W\) of the entries of \(\xi\), and the \(F\)-span \(Y\) of the entries of \(B_2\xi\).
Put
\[
 \begin{gathered}
 w=gh,\qquad U=W+gW+g^2W+g^3W,\qquad V=U\cap wU,\\
 t_0=\dim_F Y,\quad e=\dim_F(W+gW)-p,\quad q_0=\dim_F U,\quad b_0=\dim_F V.
 \end{gathered}
\]
These dimensions satisfy
\[
 \begin{split}
    &\dim_F W=p\ge3,\qquad 1\le d<p,\qquad 0\le e\le t_0-d,\qquad
        2t_0-d\le k,\\
    &4\mid q_0,\qquad p+e\le q_0\le p+3e,\qquad
      Y+wY\subseteq V,\quad 2\mid b_0,\quad b_0\le q_0-2.              \tag{3}
 \end{split}
\]
At \(p=3\) only the following possibilities remain.
\[
 \begin{array}{c|ccccc}
             & d & e & t_0 & q_0 & b_0\\ \hline
   \mathrm{I}  &1&1&2&4&2\\
   \mathrm{II} &1&2&3&8&6
 \end{array}
\]
In I we have \(wY=Y\), while II requires \(k\ge5\).
For \(k=4\) only I is possible since \(p<k\).
This does not settle either remaining case or the existence of an infinite string.

## Argument

### Multiplication and the exact rates

We use the ring and matrix facts of [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For a given exponent in the defining set one can restrict to a subprojection of \(p_t\) losing \(o(1/t)\) in trace on which the norm is at most \(e^{-\delta t}\).
Take the low spectral cut of \(|Yp_t|\) inside \(p_t\).
Conversely such a restriction gives the trace bound by dimension comparison with the open upper cut.
These statements also apply to affiliated matrices by their polar decomposition, with finite spectral cutoffs on the upper space before passing to the limit if needed.

For \(V\) in (1), the input projection for \(|V|>e^{\epsilon t}\) has trace \(o(1/t)\) for every fixed \(\epsilon>0\), by integrability of \(\log^+|V|\).
On a good restriction for \(Y\), intersect further with the kernel of this projection times the restricted \(Y\).
The additional loss is at most the trace of the projection.
Now \(VY\) has norm at most \(e^{-(\delta-\epsilon)t}\) there.
All products on these cuts agree with the affiliated products by associativity, since the restrictions are bounded.
Letting \(\epsilon\) decrease to zero proves the first inequality.
Intersection and an arbitrarily small loss in exponent to absorb constants give the sum and stacking bounds, with the reverse stacking comparison by coordinate projection.

The inequality
\[
           a\|A_{i+1}x\|^2\le\langle S_i x,x\rangle
                         \le L\|A_i x\|\|x\|
\]
uses the fixed bounds of C2074.
Thus \(\lambda(A_i)\ge 2^{-i}\) by iteration from \(p_t\), and \(\lambda(S_i)\ge 2^{-i}\) by multiplication.
By [C2075 (2), (5)](Yin_C_A2075_v1.md#the-iteration), \(\|R_i x\|\) is comparable to \(\|A_i x\|\).
Also
\[
                 (E_{H_i}S_i)^2\le E_{H_i}(S_i^2)\le c S_i^2
\]
by the estimates preceding [C2075 (8)](Yin_C_A2075_v1.md#the-estimate-at-a-single-signed-square), with a finite \(c\).
These give all the lower bounds for the exponents.

For the other direction choose \(1<\mu<\rho<2\).
Use [C2236 (1)–(2)](Yin_C_A2236_v1.md#a-common-spectral-interval) from level zero through \(i+1\).
At arbitrarily large \(s\) there is a subprojection of \(p_s\) of trace at least \(c'/s\), for some \(c'>0\), on which every unit vector \(x\) satisfies
\[
           \|A_i x\|\ge e^{-\rho s/2^i},
           \qquad
           \|A_{i+1}x\|^2\ge e^{-\rho s/2^i}.
\]
The first estimate also applies up to a constant to \(R_i\).
The second gives the same lower bound up to constants for \(\langle S_i x,x\rangle\) and for \(\langle E_{H_i}S_i x,x\rangle\).
Indeed \(S_i\ge a A_{i+1}^*A_{i+1}\), and restriction to \(H_i\) retains at least a constant multiple of this latter Gram by [C2075 (2)](Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form) applied to \(A_{i+1}\).
A restriction of \(p_s\) losing \(o(1/s)\) still meets the indicated space nontrivially.
No exponent greater than \(\rho/2^i\) is possible for any of the four matrices.
Letting \(\rho\) decrease to one gives (1).

### Why a finite-dimensional span is impossible

Finite generation of the indicated rows would give a positive lower bound for all their exponents by (1), which excludes the assumed sequence by stacking.
Suppose now that the span in (2) has finite dimension.
Choose a left \(D\)-basis \(z_1,\ldots,z_m\) among the translates of the coordinate classes.
Represent the basis by rows \(r_i\) over \(\mathcal A\).
Express each coordinate class and each \(s z_i\) for \(s\) in a finite symmetric generating set of \(H\) in this basis.
These finitely many expressions give relations by subtracting the indicated left \(D\)-combinations of the \(r_i\) from the coordinate rows and the \(s r_i\).

Modulo the left \(\mathcal A\)-span of those relations, every row over \(\mathcal A\) is a left \(D\)-combination of the \(r_i\).
Indeed the coordinate rows reduce this way, and multiplying by a generator preserves the reduction since coefficients can pass through it by conjugation.
If the original row belongs to \(\mathcal J\), the resulting combination vanishes by independence of the \(z_i\).
This gives the forbidden finite generation.
For \(H_j\), [C2075](Yin_C_A2075_v1.md#the-iteration) gives finite generation and \(H_i\le H_j\) for \(i\ge j\), so the rows of the later \(R_i\) are available.

### Dimensions around an element of order four

By [C2302](Yin_C_A2302_v1.md#an-abelian-coefficient-group) and C513, \(F\) is a subfield of \(\mathscr L_G\), normalized by \(H_j\).
The localized module of C2302 embeds in \(\mathcal M\).
Indeed the original row quotient embeds by agreement on bounded rows, and clearing a common denominator reduces any relation after localization to one in that quotient.
Thus \(\dim_F W=p\) and
\[
                        \xi=g B_1\xi+h B_2\xi .
\]
An \(s\)-invariant finite-dimensional space over \(F\) has dimension divisible by the order of \(sK\) when that order is finite.
This is the cyclic division ring argument at the end of C2302.
It applies here since the division ring spanned over \(F\) by the powers acts in \(\mathcal M\) by left multiplication, with its finite sums and all inverses still in \(\mathscr L_G\).

Write \(W_1\) for the span of the entries of \(B_1\xi\).
The common span of the entries of \((I-Q)g B_1\xi\) and \((I-Q)h B_2\xi\) has dimension \(d\) by [C2302 (7) and the range calculation](Yin_C_A2302_v1.md#an-abelian-coefficient-group).
It lies in \(gW_1\cap hY\).
Since \(W\subset gW_1+hY\) we obtain
\[
              W+gW=gW+hY,\qquad
              e=t_0-\dim_F(gW\cap hY)\le t_0-d .                    \tag{4}
\]
Here \(hY\subset W+gW\) follows by solving for \(hB_2\xi\).
If \(d=p\), the common span is all of \(gW\) and \(hW\), hence equals \(W\) as in C2302.
Then \(H_j=\langle K,g,h\rangle\) preserves \(W\), contradicting (2).

The closed range of \(B Q=h B_2 Q\) has dimension \(t_0\) by C2302 (7).
Its projection to the complement of \(Q\) has rank \(d\), so \(QBQ\) has rank at least \(t_0-d\).
Now \(Q B^2 Q=0\) by [C2242 (3)](Yin_C_A2242_v1.md#a-normal-subgroup-carrying-the-fixed-coefficients) and \(Q\le P\).
Thus the ranges of \(BQ\) and \(B^*Q\) are orthogonal, and the second has dimension at least \(t_0-d\).
This gives \(2t_0-d\le k\).

Consecutive translates of \(W\) by \(g\) meet in dimension \(p-e\), giving the two bounds for \(q_0\).
The space \(U\) is \(g\)-invariant since \(g^4\in K\), so \(4\mid q_0\).
Multiplying (4) by \(g\) gives
\[
                gW+g^2W=g^2W+wY.                                   \tag{5}
\]
This contains \(wY\) and is inside \(U\).
As \(w^2\in K\), \(V\) contains \(Y+wY\) and is \(w\)-invariant, of even dimension.
It is proper in \(U\) since otherwise \(U\) would be invariant under both \(g\) and \(w\), again contradicting (2) for \(H_j\).
Hence \(b_0\le q_0-2\).

### The two smallest possible dimensions

We know \(p\ge2\) by C2302.
If \(p=2\), (4) and \(d\ge1\) give \(e\le1\).
Divisibility and \(p\le q_0\le p+3e\) give \(e=1,q_0=4\), so \(t_0=2\) and \(Y=W\).
Then \(W\subset V\) forces \(V=W=wW\).
Equation (5) now places \(W\) in \(gW+g^2W\).
Iterating this inclusion backwards, \(g^{-1}W\subset W+gW\subset gW+g^2W\).
Thus \(U\) lies in a three-dimensional space, a contradiction.

For \(p=3\) we have \(e\le2\) and \(e\ne0\) by divisibility.
If \(e=1\), then \(q_0=4\) and \(b_0\le2\).
Consequently \(2\le d+1\le t_0\le b_0\le2\), giving I, including \(Y=V=wY\).
If \(e=2\), then \(d=1,t_0=3,Y=W\) and \(5\le q_0\le9\), so \(q_0=8\).

In this last case take a nonzero \(x\in W\) with \(gx\in W\), using \(\dim_F(W\cap gW)=1\).
The four translates of \(x\) by \(1,g,g^2,g^3\) are independent by the cyclic division ring argument.
Complete \(x,gx\) to a basis of \(W\) by \(y\).
The four translates of \(x\) and the four of \(y\) then form a basis of \(U\) by dimension.
In this basis
\[
             W\cap(gW+g^2W)=F gx .
\]
By (5), \(W\cap wW\) lies in this line.
It is \(w\)-invariant and therefore even-dimensional, so it vanishes.
This forces \(b_0=6\) since \(V\) contains \(W+wW\) and \(b_0\le6\).
Finally \(2t_0-d=5\), proving the last restriction in II.

## Current assessment

[Selected decision](#decision-reviewed-decay-exponents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:20 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact exponents, the obstruction to finite generation and finite-dimensional translates, dimension bounds and the two cases at dimension three. |
| argument | [Argument](#argument) | Affiliated cut estimates, a common band, finite generation from a basis and dimensions of spaces invariant under cyclic extensions. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram identities, positivity and bounds. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Restrictions to subgroups, generation and comparison of squares. |
| dependency | [C2236](Yin_C_A2236_v1.md#decision-reviewed-common-band) | Common interval and the matrices obtained by separating cosets. |
| dependency | [C2242](Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Original small-space condition, the missing square, quotient structure and generators. |
| dependency | [C2302](Yin_C_A2302_v1.md#decision-reviewed-common-kernel) | Minimal kernel, the localized module, dimensions and division rings of cyclic extensions. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Affiliated logarithmic ring and inverses over locally indicable groups. |

### Decision reviewed-decay-exponents

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:23 |
| status | proved |
| reason | The common interval gives the reverse exponent bounds. Finite generation would then contradict the strictly positive exponents tending to zero. The resulting infinite-dimensional span and the cyclic division rings give the listed dimensions. R2272 checked the proof independently, including the direction of the multiplier bound clarified in the introduction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact exponents, the obstruction to finite generation and finite-dimensional translates, dimension bounds and the two cases at dimension three. |
| argument | [Argument](#argument) | Affiliated cut estimates, a common band, finite generation from a basis and dimensions of spaces invariant under cyclic extensions. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram identities, positivity and bounds. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Restrictions to subgroups, generation and comparison of squares. |
| dependency | [C2236](Yin_C_A2236_v1.md#decision-reviewed-common-band) | Common interval and the matrices obtained by separating cosets. |
| dependency | [C2242](Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Original small-space condition, the missing square, quotient structure and generators. |
| dependency | [C2302](Yin_C_A2302_v1.md#decision-reviewed-common-kernel) | Minimal kernel, the localized module, dimensions and division rings of cyclic extensions. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Affiliated logarithmic ring and inverses over locally indicable groups. |
| review | [R2272](../audits/reviews/Yin_R_A2272_v1.md#finding) | Independent inspection of all exponents, the submodule and translate obstructions, the dimensions and six input interfaces. |
