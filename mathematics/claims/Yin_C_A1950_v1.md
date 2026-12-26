---
author: Yin
---

# Exact domains and regularized norms in the free compression to integral rank

A single possibly unbounded scalar inverse in [C1698](Yin_C_A1698_v1.md#statement) gives a correction of rank at most one for an arbitrary number of outputs.
Can repeating the outputs make the loss of domain on the original subgroup negligible as a fraction of the number of copies?
A delegated researcher for Yin found that the actual right sides in that construction lose the whole rank of the input map, using two free projections of equal trace.
This happens even for a projection already in the group ring.

I obtained the exact domain for **all** right sides on the subgroup in the direct linearization, and a norm formula before letting the regularization tend to zero.
The formula also distinguishes the domains of the inverse and the inverse square root.
I include the direct proof with two projections as it locates the obstruction without regularization.
This is a test of [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#route) on 26 December 2026 UTC.
The [dense domain test of C1705](Yin_C_A1705_v1.md#statement) permits changing the realization.
A failure for this particular realization does not decide complete deletion.

## Statement

### Two classes of right sides

Let \(K\) be a discrete group, \(\Gamma=K*\mathbb F_2\), and \(\mathcal H_G=\ell^2(G)\).
Use the left regular representations, group traces, summed matrix trace \(\mathrm t\) and normalized matrix trace \(\tau_m=\mathrm t/m\) in size \(m\).
Let \(T\in M_{a,m}(\mathcal N(K))\) be a contraction with integral rank \(0<r<m\).
Use the first \(r\) columns \(V\) of the **constructed** unitary \(W\) of [C1693](Yin_C_A1693_v1.md#making-every-entry-of-a-centered-matrix-have-zero-trace), retaining its final diagonal of free letters.
Put
\[
  H=T^*T,\qquad p=\operatorname{supp}H,\qquad
  q=VV^*,\qquad \theta=r/m,\qquad J=V^* H V .
\]
Then \(p,q\) have normalized trace \(\theta\).
The algebra \(\mathcal B=M_m(\mathcal N(K))\) is free from \(W M_m(\mathbb C)W^*\) in normalized trace.
In particular \(q\) is free from \(\mathcal B\).
By [C1695](Yin_C_A1695_v1.md#statement) the positive contraction \(J\) is injective with boundedly invertible leading block of size \(r-1\) if present, since the rank of \(H\) is exactly \(r\).

For \(x>0\) define
\[
 u=\tau_m(H(H+xI)^{-1}),\qquad
       z=z(x)=x\frac{\theta-u}{1-u},\qquad
       l=\tau_m((H+xI)^{-1}).
\]
Here \(z\) increases strictly from zero to infinity and \(z'(x)\to0\) at zero.
For \(d\in\mathcal H_K^r,\ k\in\mathcal H_K^m\) and \(b=d+V^*k\in\mathcal H_\Gamma^r\),
\[
 \begin{split}
 \|(J+zI)^{-1/2}b\|^2
       &=\frac{l}{\theta}\|d\|^2+\|(H+xI)^{-1/2}k\|^2,\\
 z'(x)\|(J+zI)^{-1}b\|^2
       &=\frac{\tau_m((H+xI)^{-2})}{\theta}\|d\|^2
                                      +\|(H+xI)^{-1}k\|^2 .          \tag{1}
 \end{split}
\]
Consequently the **unclosed** ranges on \(\Gamma\) satisfy
\[
 \begin{aligned}
    b\in\operatorname{ran}J^{1/2}
      &\ \Longleftrightarrow\
         d=0,\quad k\in T^*\mathcal H_K^a ,\\
    b\in\operatorname{ran}J
      &\ \Longleftrightarrow\
         d=0,\quad k=0 .                                          \tag{2}
 \end{aligned}
\]
All range tests with these inputs remain the same after embedding \(\Gamma\) in any larger group, by projection onto \(\mathcal H_\Gamma\) along the other right cosets.

### The subgroup domain of the pencil

Consider the square system of size \(N=r+2m+a\) on inputs with block lengths \(r,m,a,m\), respectively,
\[
      L(v,y,w,h)=(y-Vv,\ Ty-w,\ h-T^*w,\ V^*h).
\]
This is an injective sum of matrices over the two free factors as in [C1703](Yin_C_A1703_v1.md#statement).
On the subgroup the inverse has domain
\[
 \boxed{
 \mathcal H_K^N\cap\operatorname{ran}L
   =\{(f,g,T^*(g-Tf),0): f\in\mathcal H_K^m,\ g\in\mathcal H_K^a\}.}  \tag{3}
\]
It is already closed and loses \(m+r\) units of summed dimension.
The analogous system using only \(s\) columns of \(W\), \(1\le s<r\), has a bounded inverse on the whole Hilbert space, with the original \(T\) unchanged.

### The final scalar inverse

Let \(M\in M_{a,k_0}(\mathcal N(K))\) have range in the closure of the range of \(T\).
For \(f\in\mathcal H_K^{k_0}\) put \(B=V^*T^*M\).
Then
\[
   B f\in\operatorname{ran}J
         \quad\Longleftrightarrow\quad
   M f\in\operatorname{ran}(TV)
         \quad\Longleftrightarrow\quad M f=0 .                     \tag{4}
\]
Nevertheless \(B f\in\operatorname{ran}J^{1/2}\) and
\[
  \|J^{-1/2}Bf\|=\|Mf\|,\qquad
  \lim_{x\downarrow0}\sqrt{z'(x)}\,\|(J+z(x)I)^{-1}Bf\|
                           =\|T^\dagger Mf\|,                       \tag{5}
\]
where the right side is infinite when \(Mf\) has no square-summable preimage, and \(T^\dagger\) is the inverse between the supports extended by zero.

Write the last pivot and denominator of [C1698](Yin_C_A1698_v1.md#bounded-rational-operations-and-the-denominator) as
\[
   J=\begin{pmatrix}A&v\\v^*&d_0\end{pmatrix},\qquad
   w=\binom{-A^{-1}v}{1},\quad
   s=d_0-v^*A^{-1}v,\quad h=(w^*w)^{-1},\quad
   D=shs(I+shs)^{-1}.
\]
In size one use \(s=J\) and \(w=h=1\).
The actual right multiplier of \(D^{-1}\) in [the final correction](Yin_C_A1698_v1.md#solving-by-one-final-pivot) is \(w^*B\).
Then
\[
 \{f\in\mathcal H_K^{k_0}:w^*Bf\in\operatorname{ran}D\}
  =\{f\in\mathcal H_K^{k_0}:w^*Bf\in\operatorname{ran}s\}
  =\ker(M|_{\mathcal H_K^{k_0}}).                                   \tag{6}
\]
In particular the loss of summed dimension is precisely the rank of \(M\).
These claims concern evaluating the displayed inverses before taking closures of products in the affiliated algebra.

## Argument

### Conditional resolvents

Here \(u=u(x)\) decreases from \(\theta\) to zero.
We have
\[
 l=(1-u)/x,\qquad z'=\frac{\theta-u}{1-u}
            +\frac{1-\theta}{(1-u)^2}\tau_m\big(xH(H+xI)^{-2}\big).
\]
Thus \(z'>0\), and \(z'\to0\) at zero by bounded convergence since \(x t/(x+t)^2\le1/4\) for \(t\ge0\), tending to zero at each fixed \(t\).
The asserted endpoints of \(z\) follow immediately.

Use the [centered inverse series in C1694](Yin_C_A1694_v1.md#an-explicit-inverse-at-each-parameter), with its \(E=0,\ F=q,\ a=0,\ c=\theta,\ t=u/\theta\).
Then \(0<t<1\), the variable there called \(z\) is precisely \(z(x)\), and with \(R=l^{-1}(H+xI)^{-1}-I,\ D_0=q/\theta-I\) we have
\[
     V(J+z I)^{-1} V^*
        =l(I+D_0)\sum_{j\ge0}(R D_0)^j(I+R).                       \tag{7}
\]
Indeed \(z+ux/(1-u)=\theta/l\), and the corner inverse on \(q\) is extended by zero.
The convergence is in trace square norm by that calculation.
Every expanded term containing \(D_0\) has trace pairing zero against \(\mathcal B\).
It is an alternating word in the two centered elements, and a test coefficient in \(\mathcal B\) can be combined with any initial and terminal \(R\)'s using cyclicity and then split into scalar and centered parts.
The words left between the two ends start and finish in the other centered letter \(D_0\), so both trace pairings vanish by freeness.
The remaining term is \(l(I+R)\).
Thus the conditional expectation onto \(\mathcal B\) gives
\[
                  E_{\mathcal B}\big(V(J+zI)^{-1} V^*\big)
                                   =(H+xI)^{-1}.                    \tag{8}
\]
Such expectations act entrywise by Fourier restriction to \(K\), equivalently by Hilbert space compression to the subgroup vectors.

We also need the compression of \((J+zI)^{-1}\) itself.
Write \(W=W_0 U^*\) as in [the proof of C1693](Yin_C_A1693_v1.md#the-pivots), where \(U\) is diagonal with entries \(u_i\) free letters absent from \(W_0\).
All calculations may first be made in the subgroup freely generated over \(K\) by the lists there, by the right coset decomposition.
Every entry of the resolvent has the form \(u_i C_{ij} u_j^{-1}\) with \(C_{ij}\) in the von Neumann algebra on \(K\) and the other letters, excluding the whole list in \(U\).
Consequently Fourier restriction to \(K\) gives zero off the diagonal and just the scalar trace on it, by free reduction, also for bounded coefficients by square norm approximation.
The restriction of each entry of \((J+zI)^{-1} V^*\) is zero by the same reasoning, since only the initial \(u_i\) remains.

All diagonal scalar traces of the resolvent are equal.
Indeed the joint law of \(W^*HW\) and the constant matrices is unchanged when only those matrices are conjugated by a permutation of the first \(r\) coordinates, since freeness determines mixed moments by expanding successive products into centered parts and traces.
This identifies the diagonal traces first for polynomials in the compression and then for its resolvent by continuous approximation.
Taking the normalized trace in (8) gives the common value \(l/\theta\).
Together with the vanishing cross terms and (8) this proves the first equality of (1).
Differentiation in \(x>0\) in operator norm proves the second one.

### Range and loss

For an injective positive \(J\), the limit at zero of the squared norm of \((J+zI)^{-\alpha}b\) is finite exactly on the range of \(J^\alpha\), by spectral calculus for \(\alpha>0\).
The \(d\) term on the first line of (1) diverges unless \(d=0\), because \(1-\theta>0\).
The remaining limit is finite exactly on the range of \(H^{1/2}\) in the subgroup space, including the requirement of orthogonality to its kernel.
That range equals \(T^*\mathcal H_K^a\) by polar decomposition.
On the second line the numerator on the right is bounded below for any nonzero pair \((d,k)\) as \(x\downarrow0\), since \(H\le I\).
Division by \(z'(x)\) now gives (2).

The homogeneous equations of \(L\) reduce to \(Jv=0\), then to zero in all other variables.
For a right side \((f,g,c,d)\) on the subgroup, elimination gives
\[
                Jv=d+V^*\big(T^*g-H f-c\big).
\]
Indeed \(y=Vv+f,\ w=Ty-g,\ h=T^*w+c\).
By (2) solvability requires \(d=0\) and \(c=T^*g-Hf\).
Conversely choose \(v=0,\ y=f,\ w=Tf-g,\ h=0\) in this case.
The graph in (3) is closed and is an injective bounded image of the first \(m+a\) subgroup coordinates with bounded coordinate inverse.
Its summed dimension is therefore \(m+a\) by polar decomposition.
When fewer columns are taken, [C1695](Yin_C_A1695_v1.md#statement) gives a boundedly invertible compression in place of \(J\), so the same elimination gives a bounded inverse on the full space.

Taking \(d=0,\ k=T^*M f\) proves the inverse range condition in (4), since on the closure of the range of \(T\) its adjoint is injective.
If \(TVv=M f\), then \(Jv=Bf\), and the reverse implication for the range test follows since the only possible \(Mf\) is zero.
By polar decomposition, \(\|H^{-1/2}T^* M f\|=\|Mf\|\) using the inverse on the support.
Likewise \(H^\dagger T^*M f=T^\dagger Mf\) on their common domain, as is seen on the positive spectral intervals bounded away from zero and then by taking limits.
This proves (5) from (1).
Eliminating the leading block of \(J\) gives \(Bf\in\operatorname{ran}J\) exactly when \(w^*Bf\in\operatorname{ran}s\).
Since \(\operatorname{ran}D\subseteq\operatorname{ran}s\) and \(Mf=0\) implies \(Bf=0\), (6) follows as well.

### A direct test at equal trace

We can also prove (4) directly from a restriction on the two free projections.
We claim
\[
                 p(q\mathcal H_\Gamma^m)\cap\mathcal H_K^m
                     =\{0\}.                                       \tag{9}
\]

Suppose \(y=qy\) and \(py=\xi\in\mathcal H_K^m\) with \(\|\xi\|=1\), after scaling.
Put \(\sigma=\sqrt{\theta(1-\theta)}\), \(a_0=(p-\theta)/\sigma\), \(b_0=(q-\theta)/\sigma\).
Starting at \(\xi_0=\xi\), form
\[
      \xi_{2i+1}=b_0\xi_{2i},\qquad
      \xi_{2i+2}=a_0\xi_{2i+1}\qquad(i\ge0).
\]
These vectors are orthonormal.
Indeed, writing \(\xi_j=U_j\xi\), the nonempty \(U_j\) are alternating words ending in \(b_0\).
For \(c=a_0,b_0\) the identity \(c^2=1+(1-2\theta)c/\sigma\) reduces \(U_i^*U_j\) to \(\delta_{ij}\) plus alternating words containing \(b_0\).
At a pair of equal adjacent letters, the scalar term shortens both words by one and the other term leaves an alternating word.
Only two matching words can reduce to the empty word.
Each remaining word has zero compression to \(\mathcal H_K^m\).
To see this, first put two columns over \(\mathcal N(K)\) into the first columns of matrices in \(\mathcal B\).
The inner product against the word is \(m\) times a normalized matrix trace with these coefficients on the two ends.
By cyclicity, combine the end coefficients and any adjacent letters from \(\mathcal B\) across the trace boundary.
Split this combined coefficient into its scalar and centered parts.
Freeness gives zero in both terms since all intervening letters are centered and the alternating string begins and ends in \(b_0\).
Density of these columns gives the compression assertion.

On each pair \((\xi_{2i},\xi_{2i+1})\) the projection \(q\) has matrix
\[
              \begin{pmatrix}\theta&\sigma\\
                        \sigma&1-\theta\end{pmatrix}.
\]
This follows from the recursion and the identity for \(b_0^2\).
The same matrix represents \(p\) on \((\xi_{2i+1},\xi_{2i+2})\).
Each indicated span reduces its projection by selfadjointness.
Let \(c_j\) be the coefficients of \(y\) on these orthonormal vectors.
Since \(p\xi=\xi\) and \(py=\xi\), we have \(c_0=1\).
Writing \(d=\sqrt{(1-\theta)/\theta}\), the two equations \(qy=y\) and \(py=\xi_0\) give
\[
                   c_{2i+1}=d c_{2i},\qquad
                   c_{2i+2}=-d^{-1}c_{2i+1}.
\]
Thus \(c_{2i}=(-1)^i\), contradicting Bessel's inequality.
This proves (9).

The closed range projections of \(TV\) and \(T\) agree by inclusion and equality of their summed traces \(r\), using injectivity of \(J\).
This also uses preservation of the subgroup range projection under inclusion, by the right coset decomposition.
Consequently \(Jz=Bf\) says that \(TVz-Mf\) belongs both to \(\overline{\operatorname{ran}T}\) and to its orthogonal complement.
This proves the first equivalence in (4).

Suppose now that \(TVz=Mf\) for \(f\in\mathcal H_K^{k_0}\).
Let \(P_K\) denote the projection onto the subgroup vectors in each matrix size.
Since \(T\) intertwines these projections and \(Mf\) is a subgroup vector, \(T(I-P_K)Vz=0\).
Hence \(p(I-P_K)Vz=0\), and \(pVz=pP_KVz\) belongs to \(\mathcal H_K^m\).
Also \(Vz=qVz\), so (9) gives \(pVz=0\) and \(Mf=0\).
The zero vector solves the equation when \(Mf=0\), proving (4).

### A rational kernel with arbitrarily large loss

Take \(K=\langle g\rangle\cong\mathbb Z\) and let \(X\) be the direct sum of \(n\) copies of \(\left(\begin{smallmatrix}1&g\\g^{-1}&1\end{smallmatrix}\right)\).
It satisfies \(X=X^*\) and \(X^2=2X\), so \(\pi_{\ker X}=I-X/2\) is already over the group ring and has summed trace \(n\).
Use
\[
               T=\tfrac13\begin{pmatrix}I&X\\X&0\end{pmatrix},
               \qquad M=\tfrac13\binom{I}{0}.
\]
Here \(\|T\|\le(1+\|X\|)/3=1\).
The equations for \((z,u)\) are \(z+Xu=f\) and \(Xz=0\).
They force \(z=\pi_{\ker X} f\) and have a solution with \(u=f/2\).
The homogeneous equations force \(z=0\) and leave \(u\in\ker X\), so \(m=4n\), \(r=3n\).
By (6) the single scalar inverse accepts only zero among the original inputs, losing summed dimension \(2n\).
The closed restricted domain of the displayed pencil loses exactly \(7n\).
The affiliated expression after closure still recovers the bounded projection.

This failure is independent of the rationality of the output and does not refute [complete deletion](Yin_C_A0131_v1.md#which-rationality-is-detected).
It rules out using the rank of the single correction to control the input domain in the equal-rank construction.
A descent argument using [the domain criterion](Yin_C_A1705_v1.md#statement) would need to change the realization before testing density or account for cancellation through the affiliated closures.

## Current assessment

[Selected decision](#decision-reviewed-compression-domain)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:58 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both quadratic identities, the two distinct unclosed ranges, the domain of the entire pencil, the last inverse with all right sides and the repeated projection example. |
| argument | [Argument](#argument) | Expectation of the corner series, the reserved free letters, differentiation, block elimination, an independent calculation using alternating vectors and the example. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The freeness from all constant matrices in normalized trace, the final diagonal of disjoint free letters and the embedding of the lists in two generators. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | The centered inverse series with no leading block and corner trace equal to the support trace. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Injectivity of the compression at equal trace and bounded invertibility at strictly smaller trace. |
| dependency | [C1698](Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | The free realization of the regular closure, its scalar Schur pivot and the single final denominator and its actual right multiplier. |
| support | [C1703](Yin_C_A1703_v1.md#statement) | The general free factor domain compared with the explicitly calculated domain. |
| support | [C1705](Yin_C_A1705_v1.md#statement) | The dense domain condition motivating the test on this particular realization. |

### Decision reviewed-compression-domain

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:01 |
| status | proved |
| reason | I accept the proof. The two compressed resolvents isolate the right sides with distinct behavior under the half inverse and the full inverse. The graph of the subgroup domain is already closed and the loss can be arbitrarily large even for a group-ring output. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both quadratic identities, the two distinct unclosed ranges, the domain of the entire pencil, the last inverse with all right sides and the repeated projection example. |
| argument | [Argument](#argument) | Expectation of the corner series, the reserved free letters, differentiation, block elimination, an independent calculation using alternating vectors and the example. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The freeness from all constant matrices in normalized trace, the final diagonal of disjoint free letters and the embedding of the lists in two generators. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | The centered inverse series with no leading block and corner trace equal to the support trace. |
| dependency | [C1695](Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Injectivity of the compression at equal trace and bounded invertibility at strictly smaller trace. |
| dependency | [C1698](Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | The free realization of the regular closure, its scalar Schur pivot and the single final denominator and its actual right multiplier. |
| support | [C1703](Yin_C_A1703_v1.md#statement) | The general free factor domain compared with the explicitly calculated domain. |
| support | [C1705](Yin_C_A1705_v1.md#statement) | The dense domain condition motivating the test on this particular realization. |
| review | [R1917](../audits/reviews/Yin_R_A1917_v1.md#finding) | Independent review of both identities, all actual domains, the second proof by free projections, linearization and the repeated projection example. |
