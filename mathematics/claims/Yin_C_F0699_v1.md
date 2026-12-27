---
author: Yin
---

# Uniform finite observation systems for several classes of sites

<a id="statement"></a>
## Detection from one of the classes

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider finitely many classes of sites with different affine equations.
The input dimension of the original equations is \(l\ge1\).
There are \(m\ge1\) classes and \(g\ge1\) noises.
Write \(A_{r,j}\) for the \(l\)-square matrices for class \(1\le r\le m\), with \(j=0\) the drift and \(1\le j\le g\) the noises.
The output site specifies which tuple supplies the coefficients on all its incident edges.
Single out class \(p\) and a scalar row \(b\) for the observation.

Require for each \(r\) an invertible substitution
\[
          U_r=\sum_{j=0}^g A_{r,j}\otimes U_{r,j},
                        \qquad U_{r,0}=I ,
\]
where the auxiliary orders may differ.
Write \(F_{r,ab}\) for the channel blocks of \(U_r^{-1}\) and put
\[
             \mathcal A_r=\{F_{r,ab} A_{r,j}:a,b\text{ auxiliary indices},
                                                         \ j>0\}.
\]
In subscripts \(b\) may denote an auxiliary index rather than the observation row.
Assume
\[
       \operatorname{span}_{\mathbb C}
       \{ b H_1 H_2\cdots H_k :
             k\ge1,\ H_1\in\mathcal A_p,\
             H_i\in\textstyle\bigcup_r\mathcal A_r\ (i\ge2)\}
                            =\mathbb C^{1\times l}.                    \tag{1}
\]
In particular the first factor is a positive-index action from the observed class.
No uniform bound on the auxiliary orders is needed for the conclusion about the original tuples.

After splitting off sites for observation from class \(p\), use indices \(1,\ldots,m,o\), writing \(r(o)=p,\ r(s)=s\) for \(s\ne o\).
Take positive weights \(v_s\) summing to one and satisfying
\[
                         l v_o<\min_{s\ne o} v_s .                    \tag{2}
\]
Then there is a system depending just on \(l,g,m,p\) and the weights with finite complex input spaces \(V_s\), output spaces \(H_s\), a common space \(V\), surjections \(\pi_s:V_s\to V\), and maps
\[
         D_s:V_s\to H_s,\qquad B_{s,j}:V\to H_s\ (j>0),\qquad
                   T:V_o\to L .
\]
Use \(V_s=V,\ \pi_s=I\) for \(s\ne o\) and write \(\pi=\pi_o\).
All finite spaces use Euclidean coordinates.
The following properties hold.

* The stack of all the \(B_{s,j}\) has trivial kernel.
  Both \(T\) and \(D_o\) are injective on \(\ker\pi\).
* For every choice \(E_s\subseteq V_s\) with \(E_o\subseteq\ker T\) and not all zero, write \(E=\sum_t\pi_t E_t\).
  Then
  \[
               \sum_s v_s\left(\dim\left(D_s E_s+
                    \sum_{j>0} B_{s,j}E\right)-\dim E_s\right)>0 .     \tag{3}
  \]
* For every original tuple satisfying the hypotheses, there are maps
  \(Y:\mathbb C^l\to V,\ Y_o:\mathbb C^l\to V_o,\ Z_s:\mathbb C^l\to H_s,\ u:\mathbb C\to L\),
  with \(Y_s=Y\) for \(s\ne o\), solving
  \[
     \begin{split}
         \pi Y_o&=Y,\qquad T Y_o=u b,\\
         D_s Y_s&=Z_s A_{r(s),0},\qquad
         B_{s,j}Y=Z_s A_{r(s),j}\quad(j>0).
     \end{split}                                                     \tag{4}
  \]
  Normalize the maximum of the operator norms of these maps to one.
  In every such solution \(u,Y,Y_o\) and all \(Z_s\) for \(s\ne o\) are injective.
  On compact families satisfying the hypotheses they have uniformly bounded left inverses.
  There is no assertion of injectivity for \(Z_o\).

Over any compact subset of the weights satisfying strict positivity and (2) a finite list of systems suffices, with a uniform positive lower bound in (3) for the systems selected at each weight.
For applications one may always split off a small fixed fraction for \(o\) when the pre-split weights have a fixed positive lower bound and a fixed positive fraction of sites in class \(p\) can be observed.

<a id="argument"></a>
<a id="minimum"></a>
## One minimum with the noise images in a common space

We extend [the two-space minimum](Yin_C_F0693_v2.md#boundary) by using a drift condition for every type.
Work with the rational function field in independent entries of the \(m\) tuples and the row \(b\).
Use the very same generic tuple for type \(o\) as for type \(p\).
All row subspaces and duals in the construction are over \(\mathbb C\).
For \(a=m(g+1)l^2+l\) scalar variables write \(U[k]\) for the polynomials of degree at most \(k\) and \(h_k=\binom{k+a}{a}\).
Choose \(k\) so large that \(l(h_{k+1}-h_k)<v_o h_k\).

For subspaces \(Q_s\subseteq U[k+1]^{1\times l}\) with \(S=U[k]b\subseteq Q_o\), put
\[
 \begin{split}
    R_s&=\{w:w A_{r(s),0}\in Q_s,\
                      w A_{r(s),j}\in\bigcap_t Q_t\ (j>0)\},\\
    f&=\sum_s v_s(\dim Q_s-\dim R_s).
 \end{split}                                                         \tag{5}
\]
Allow rows \(w\) over the rational function field.
Each \(\dim R_s\le\dim Q_s\) since the generic drifts are invertible.
Take a minimizer of \(f\) with least total dimension \(\sum_s\dim Q_s\), which exists by the finite dimension lists.
The all-full trial has value at most \(l(h_{k+1}-h_k)\) since every \(R_s\) contains \(U[k]^{1\times l}\).
Put
\[
                              N=\sum_{s,j>0} R_s A_{r(s),j},
\]
where \(s\) ranges over all types and \(j\) over the noises.
If \(N=0\) then all \(R_s=0\) by the generic first noises, and \(f\ge v_o h_k\), a contradiction.

We have \(Q_s=N\) for \(s\ne o\) and \(Q_o=N+S\).
Indeed shrink any one space to the indicated subspace.
All the noise images remain allowed and only the drift of that type can lose dimensions.
Its row loss is at most the codimension imposed on the corresponding \(Q_s\), so the objective cannot increase.
The tie rule proves the identities.

<a id="dual"></a>
## Removing unused observations and testing the dimensions

Put
\[
             Q=N+R_o A_{p,0},\qquad S'=Q\cap S.
\]
Then \(N\subseteq Q\subseteq Q_o\) and \(Q=N+S'\).
Use \(V=N^*,\ V_o=Q^*,\ H_s=R_s^*,\ L=(S')^*\).
Take \(\pi,T\) to be the restrictions to \(N,S'\), respectively.
The drift \(D_s\) is the complex linear dual of \(w\mapsto w A_{r(s),0}\) from \(R_s\) into \(N\) for \(s\ne o\), into \(Q\) for \(s=o\).
Each \(B_{s,j}\) is the dual of the multiplication into \(N\) on \(R_s\).
These choices give the first property by the definitions of \(N,Q,S'\).

For the subspaces in (3) replace \(Q_s,\ s\ne o\), by the annihilator of \(E_s\) in \(N\), and replace \(Q_o\) by \(S+\operatorname{ann}_{Q}E_o\).
The codimensions are exactly the \(\dim E_s\), since \(Q+S=Q_o\) and \(S'\) is killed by \(E_o\).
For type \(s\) the rows in \(R_s\) retained after replacement must annihilate \(D_s E_s\) by the new drift condition and every \(B_{s,j}\pi_t E_t\) by the common intersection condition.
In fact the intersection of \(S+\operatorname{ann}_Q E_o\) with \(Q\) is \(\operatorname{ann}_Q E_o\) because \(E_o\) annihilates \(S'\).
Conversely these annihilations suffice.
Thus the dimension loss on each \(R_s\) is exactly the image dimension in (3).
The new objective minus the minimum is the left side in (3), strictly positive by the tie rule.

<a id="specialization"></a>
## Injectivity from a first factor in the observed class

Evaluate the row spaces on the original input and output vectors at a numerical tuple, with \(Y,Y_o,Z_s\) using \(N,Q,R_s\) respectively.
On \(S'\) take \(u(1)(f b)=f\), evaluating the multiplier of the generic row.
These evaluations satisfy (4) by construction.
They are defined and not all zero on a dense set by the nonzero rational entries of a nonzero row of \(N\) and the finite set of denominators on the chosen bases.
Normalize together and pass to a limit along this dense set at any numerical point as in [specialization of a finite system](Yin_C_F0693_v2.md#specialization).
This proves existence even at a point of rank loss for the evaluating rows before normalization.

Consider any normalized solution at a tuple satisfying the hypotheses.
For each \(s\) the images of \(\ker Y_s\) by all the \(A_{r(s),j}\) lie in \(\ker Z_s\), since \(\ker Y_o\subseteq\ker Y\).
Their span has dimension at least \(\dim\ker Y_s\) by applying the invertible substitution on the amplification of this subspace.
It follows that \(\operatorname{rank}Z_s\le\operatorname{rank}Y_s\).
If \(u=0\), use \(E_s={\rm ran}\,Y_s\) in (3).
All image sums lie in the corresponding \({\rm ran}\,Z_s\) by (4).
The dimension differences are nonpositive and at least one \(E_s\) is nonzero by normalization and the rank comparisons.
This contradicts (3).
Thus \(u\ne0\).

For every \(s\ne o\) we have
\[
                         \operatorname{rank} Z_s=\operatorname{rank}Y .
                                                                         \tag{7}
\]
If \(Y=0\) this already follows from the rank comparisons.
Otherwise take \(E_s={\rm ran}\,Y\) on all \(s\ne o\) and \(E_o=0\).
The differences on the former types are nonpositive and the one on the observed type is at most \(l\) by (4).
A loss of even one dimension in any rank comparison on the former types would contradict (2) and (3), proving (7).

Put \(K=\ker Y\).
For \(s\ne o\), the substitution \(U_s\) now maps the amplification of \(K\) onto the amplification of \(\ker Z_s\), by the image inclusion and (7).
In particular every \(F_{s,ab} A_{s,j}\) for \(j>0\) preserves \(K\).
The argument includes the ordinary, unobserved part of class \(p\).

We claim
\[
                            b\,\mathcal A_p K=0 .                     \tag{8}
\]
To see this take a noise \(A_{p,j}\) on \(K\), \(j>0\), place its image in a single auxiliary coordinate and apply \(U_p^{-1}\).
Every resulting coordinate belongs to \(K\).
All noises \(A_{p,i},\ i>0\), on these coordinates are killed by \(Z_o\), by (4) for \(o\).
The same is true of the original image used on the right.
The substitution identity with auxiliary drift the identity therefore gives \(Z_o A_{p,0}=0\) on each resulting coordinate.
Thus \(D_oY_o\) vanishes there.
But \(\pi Y_o=Y\) vanishes there too and \(D_o\) is injective on \(\ker\pi\).
It follows that \(Y_o\) vanishes on the coordinates, so \(T Y_o=u b\) and \(u\ne0\) give (8).

Every word on the right of the first factor in (1) maps \(K\) into \(K\).
By (8) the row for every such product kills \(K\).
Condition (1) then gives \(K=0\).
Equation (7) and \(\pi Y_o=Y\) give the asserted remaining injections.
Uniform left inverses on compact families follow by taking limits of the normalized solutions, a closed set over the compact family.
This argument uses existence of the stated substitutions and the spanning property at each limit point, without taking any limits of the substitutions themselves.

<a id="weights"></a>
## Varying proportions

For each fixed weight list as in (2), only finitely many dimension lists enter (3).
Thus the system constructed at this weight works with a fixed positive margin on a neighborhood.
The finite maps in (4) do not change on that neighborhood.
Shrink the neighborhoods to keep (2) strict.
A finite subcover of any indicated compact set proves the last assertion, with uniform constants by the minimum over this finite list.
In the splitting convention, take the fraction for the observed type small enough that \(l\) times that fraction is below the lower bound on every remaining weight.
The observed sites can be chosen in the prescribed class without using the values of any other class for this count.

## Current assessment

[Selected decision](#decision-several-classes-reviewed)

## Assessment history

### Decision several-classes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:11 |
| status | open |
| reason | The proposed finite family uses one drift constraint per class with a common space for the noises. The low weight of the observed sites should prevent rank loss on every unobserved class. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform systems](#statement) | All finite equation properties, one observed class, normalized maps and the finite list across the indicated weights. |
| argument | [Proof](#argument) | Whole argument through generic equations, loss of dimensions, specialization and compact families. |
| support | [Common space](#dual) | Rank differences for the intersection of noise rows and individual drift tests. |
| support | [Recovery](#specialization) | Why the observed first factor removes the kernel even without an injectivity conclusion for the corresponding output transfer. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different site classes in the Moore–Penrose comparison. |
| dependency | [the two-space minimum](Yin_C_F0693_v2.md#boundary) | Minimum on simultaneous spaces with the intersection condition for noises. |
| dependency | [specialization of a finite system](Yin_C_F0693_v2.md#specialization) | Evaluation on the dense parameter set and compactness of normalized maps. |

### Decision several-classes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:15 |
| status | proved |
| reason | The independent review verifies the class weights, the common input on the noise rows and the order of the first factor in the observed class. This proves the claimed transfers uniformly without assuming that the additional output map is injective. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform systems](#statement) | All finite equation properties, one observed class, normalized maps and the finite list across the indicated weights. |
| argument | [Proof](#argument) | Whole argument through generic equations, loss of dimensions, specialization and compact families. |
| support | [Common space](#dual) | Rank differences for the intersection of noise rows and individual drift tests. |
| support | [Recovery](#specialization) | Why the observed first factor removes the kernel even without an injectivity conclusion for the corresponding output transfer. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for different site classes in the Moore–Penrose comparison. |
| dependency | [the two-space minimum](Yin_C_F0693_v2.md#boundary) | Minimum on simultaneous spaces with the intersection condition for noises. |
| dependency | [specialization of a finite system](Yin_C_F0693_v2.md#specialization) | Evaluation on the dense parameter set and compactness of normalized maps. |
| review | [Independent review](../audits/reviews/Yin_R_F0703_v1.md#finding) | Independent review of the finite systems for an observation in one of several classes. |
