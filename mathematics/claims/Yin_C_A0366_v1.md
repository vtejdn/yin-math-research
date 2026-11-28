---
author: Yin
---

# Simultaneous bounds and equality for diagonal coefficients outside a centralizer

## Statement

Use the two adapted local pencils for a complete traceless system of size two over a torsion-free group \(G\), and write \(P,Q\) for their two regular kernel projections as in the [path calculation](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths).
Index the two graphs by \(a,b\), and denote the distinguished \(ii\) and \(12\) entries of each projection by \(D_{i,s},T_s\), respectively, for \(s=a,b\).
Choose an actual common open label \(h\) at which the two \(12\) coefficients have positive real inner product.
Put \(t_s=|\widehat T_s(h)|\), let \(J\) be the intersection of the four anchor loop groups and set \(C=J\cap C_G(h)\).
Define the four signed totals
\[
 N_{su}=-\operatorname{Re}\sum_{g\in J\setminus C}
        \overline{\widehat D_{1,s}(g)}\,\widehat D_{2,u}(g)
       \qquad (s,u\in\{a,b\}).
\]
They are nonnegative and satisfy
\[
 N_{aa}\ge t_a^2,\quad N_{bb}\ge t_b^2,\qquad
 \sqrt{(N_{aa}-t_a^2)(N_{bb}-t_b^2)}
                  +\sqrt{N_{ab}N_{ba}}\ \ge\ t_at_b .                \tag{1}
\]
In particular, if the two same-graph totals just meet their separate bounds, the product of the two mixed totals must be at least \(t_a^2t_b^2\).
The finite version below incorporates both formal off-diagonal equations and removes coincident lifts in a prescribed one-relator cover.

Equality \(N_{ss}=t_s^2>0\) for even one graph forces a projection \(r\in\mathcal N(J)\) of trace one half with \(hrh^{-1}=1-r\).
In particular a positive power of \(h\) inverts a nonidentity element of \(J\), and together these elements generate a Klein bottle group in \(G\).
Without such an inversion, strict excess over the separate lower bound is compulsory.
At the largest possible open coefficient \(t_s=1/4\), the actual finite pencil yields a nonzero group-ring scalar with a kernel of dimension at least one half, up to adjoint.
There is a joint finite moment test below the extremal value as well.

## The four signed totals

For a subgroup \(V\), write \(E_V\) for the group von Neumann conditional expectation and \(\tau\) for the normalized group trace.
The two graphs have the same complementary diagonal supports \(p_1,p_2\), both in \(\mathcal N(J)\). [Support and trace identities](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer)
Thus \(E_J(D_{1,s})E_J(D_{2,u})=0\) for every \(s,u\), by bimodularity.
Put \(A_s=E_C(D_{1,s}), B_s=E_C(D_{2,s}), X_s=E_C(T_sh^{-1})\).
After conjugation by \(\operatorname{diag}(1,h)\) and expectation onto \(\mathcal N(C)\), the block with diagonals \(A_s,B_s\) and upper corner \(X_s\) is positive.
Also \(|\tau X_s|=t_s\).
Subtracting the trace over \(C\) from the vanishing trace over \(J\) gives \(N_{su}=\tau(A_s B_u)\ge0\).

For arbitrary \(x_s,y_s>0\), rescale the first and second coordinates of block \(s\) by \(\sqrt{x_s}\) and \(\sqrt{y_s}\), with an additional scalar phase that makes the trace of its upper corner nonnegative.
Add the two resulting positive blocks.
The [centralizer trace bound](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer) for this sum gives
\[
 \sum_{s,u}x_s y_u\,N_{su}\ \ge\
           \left(\sum_s t_s\sqrt{x_s y_s}\right)^2 .                 \tag{2}
\]
To minimize the mixed terms with \(z_s=\sqrt{x_s y_s}\) fixed, vary the ratio \(x_a/x_b\).
The infimum of \(x_a y_b N_{ab}+x_b y_a N_{ba}\) is \(2z_a z_b\sqrt{N_{ab}N_{ba}}\), including zero coefficients by a limit.
The resulting quadratic form in \(z_a,z_b\ge0\) is nonnegative precisely under (1), by minimizing its two diagonal terms at a fixed product \(z_a z_b\).

## Both affine equations at a finite heat order

Let \(P_m=(I-AA^*/L)^m\) and \(Q_m=(I-B^*B/L)^m\) with the common scale from the [finite heat estimate](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover).
Use the positive blocks of \(P_{2m},Q_{2m}\) in place of the kernel blocks above and use their finite \(t_s\).
Choose \(J=G\) for this test, \(C=C_G(h)\), and write \(d_{i,s}\) for these finite diagonal polynomials.
For any marked cover \(H\to G\), put
\[
 R_{su}=-\operatorname{Re}\sum_{\substack{\bar v=\bar w\notin C\\v\ne w}}
                \overline{\widehat d_{1,s,H}(v)}\,\widehat d_{2,u,H}(w),
 \qquad
 B^0_{su}=-\operatorname{Re}\sum_{\bar v\notin C}
                \overline{\widehat d_{1,s,H}(v)}\,\widehat d_{2,u,H}(v).
\]
Here \(v,w\in H\) and bars denote original group endpoints.
For \(H\) obtained by killing the maximal root of a known relation, \(R\) counts only distinct lifts after all consequences of that root have been imposed.
Let \(\eta_{su}=\tau(d_{1,s,G}d_{2,u,G})\).
The positive centralizer traces in (2) for these finite blocks are exactly \(R_{su}+B^0_{su}+\eta_{su}\), by expanding the two fiber sums.

Take numerical witnesses \(U_{ij},V_{ij}\) for \(e_i f_j^*=AU_{ij}+V_{ij}B\), with \(e_i,f_j\) the respective anchor columns.
Let \(b_{ij}=\|U_{ij}\|_{\rm HS}+\|V_{ij}\|_{\rm HS}\) and \(\delta_{ij}^2=L b_{ij}^2/(2m+1)\).
The two nonnegative mixed traces have the separate upper bounds
\[
 \eta_{ab}=\|P_m e_1 f_2^*Q_m\|_2^2\le\delta_{12}^2,\qquad
 \eta_{ba}=\|P_m e_2 f_1^*Q_m\|_2^2\le\delta_{21}^2 .
\]
The norm uses unnormalized coordinate trace.
The bounds follow by inserting each [affine off-diagonal identity](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) and using \(\|P_m A\|,\|B Q_m\|\le\sqrt{L/(2m+1)}\).
In (1) one can therefore use \(R_{ss}+B^0_{ss}+\eta_{ss}\) on the diagonal and the two upper bounds \(R_{ab}+B^0_{ab}+\delta_{12}^2,\ R_{ba}+B^0_{ba}+\delta_{21}^2\) in the mixed positions.
A negative mixed upper bound, or failure of (1) with these upper bounds, excludes the proposed data at that same order.
Upper bounds on individual uncomputed signed totals can also be used by monotonicity on the nonnegative range.
This test uses only the original endpoints, the two formal multiplier pairs and finite coefficient sums.

## What equality at a nonzero open coefficient forces

Use a single graph and omit its subscript.
Write \(A'=E_C(D_1), B'=E_C(D_2), X=E_C(Th^{-1})\) and \(z=\widehat T(h)/t\).
Suppose \(\tau(A' B')=t^2>0\).
In the proof of the centralizer bound, block positivity gives \(X=(A')^{1/2}V(B')^{1/2}\) with a contraction \(V\).
For \(Y=(B')^{1/2}(A')^{1/2}\), equality holds throughout
\[
         t=|\tau(VY)|\le\|Y\|_1\le\|Y\|_2=t .
\]
Equality in trace Cauchy--Schwarz gives \(|Y|=tI\).
Thus \((A')^{1/2}B'(A')^{1/2}=t^2I\), implying \(A'\ge t^2I/\|B'\|\) and \(B'=t^2(A')^{-1}\).
Now \(Y=tI\), and \(\tau(V)=z\) forces \(V=zI\) by faithfulness and contractivity.
The conditional block has \(X=ztI\) and annihilates \(w=(-zt(A')^{-1},1)^{\mathsf T}\).
Let \(U'\) be the positive conjugated anchor block before expectation.
Since \(w\) has entries in \(\mathcal N(C)\), \(E_C(w^*U'w)=0\).
Faithfulness gives \(U'w=0\).
Its two rows and self-adjointness yield
\[
    Th^{-1}=zt D_1(A')^{-1},\qquad
    hD_2h^{-1}=t^2(A')^{-1}D_1(A')^{-1}.
\]
The latter range projection is the projection onto the closure of \((A')^{-1}p_1\ell^2(G)\), and equals \(hp_2h^{-1}\).
It follows that \(p_1(A')^{-1}hp_1=0\).
Since \(h\) commutes with \(\mathcal N(C)\), the range projection \(r\) of \((A')^{-1/2}p_1\) is orthogonal to \(hrh^{-1}\).
It lies in \(\mathcal N(J)\), has trace one half by invertibility, and hence \(hrh^{-1}=1-r\).

The Fourier coefficients of \(2r-1\) are supported on \(J\), vanish at the identity and alternate in sign along every \(h\)-conjugacy orbit.
The orbit of any label with nonzero coefficient has even length \(2d\) by square summability and sign alternation.
Writing \(g'\ne g\) for its opposite point, conjugation by \(h^d\) exchanges \(g,g'\).
It thus sends \(g(g')^{-1}\ne e\) to its inverse, regardless of whether \(g\) and \(g'\) commute.
The torsion-free normal form argument gives the embedding. [Inversion subgroup](Yin_C_A0362_v1.md#a-central-overlap-and-a-sign-changing-fourier-vector)

## A finite moment restriction near the largest open coefficient

On either graph write \(K_s=A\) or \(B^*\), \(P_s\) for the full projection onto \(\ker K_s^*\), and \(e_{1,s},e_{2,s}\) for its two anchor coordinate columns.
For arbitrary phases \(|z_s|=1\), set \(R_s=(e_{1,s}^*+z_s h e_{2,s}^*)K_s\), a row over \(\mathbb CG\).
The symmetry \(2P_s-I\) is unitary, and \(p_1T_s=T_s\).
Consequently
\[
 \big\|p_1 e_{1,s}^*(2P_s-I)-z_s p_1 h e_{2,s}^*\big\|_2^2
        =1-4\operatorname{Re}\big(\overline z_s\widehat T_s(h)\big).
\]
In particular \(t_s\le1/4\).
Multiplying the row difference by \(K_s\) gives \(-p_1R_s\) since \(P_sK_s=0\).
No \(R_s\) can be the zero row in the original group ring.
Otherwise the isometric column \((e_{1,s}+e_{2,s}\overline z_s h^{-1})/\sqrt2\) would lie in \(\ker K_s^*\) over the full regular module, so \(D_{1,s}\ge I/2\), contradicting its right support \(p_1\).
At \(t_s=1/4\), the maximizing phase gives \(p_1R_s=0\), so the adjoint of any nonzero entry kills \(p_1\ell^2(G)\).

For a finite test at arbitrary phases put \(W=R_a R_a^*+R_b R_b^*\) and choose \(M>0\) bounding \(\|W\|\), for instance by the coefficient norm sums.
For every integer \(k\ge1\),
\[
 \sum_{s=a,b}\|K_s\|^2
       [1-4\operatorname{Re}(\overline z_s\widehat T_s(h))]
 \ \ge\ \tau(p_1 W)\ \ge\
 \frac{M}{k}\big[\tfrac12-\tau((I-W/M)^k)\big]_+ .
\]
The last inequality uses \((M/k-x)_+\le(M/k)(1-x/M)^k\) on \([0,M]\), Bernoulli's inequality and \(\tau(p_1)=1/2\).
The common \(p_1\) allows the two rows to be combined in a single moment.
One can use finite upper bounds on \(\|K_s\|\) and finite lower bounds on the real coefficients from [errors on the two projection columns](Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns).
If every nonzero complex group-ring scalar is injective then \(W\) has zero kernel, since one of the nonzero adjoint entries of the rows has zero kernel.
The moment is then strictly less than one half at some finite \(k\).
This gives a strict, coefficient-dependent reduction from the extremal open amplitude.

## Assessment history

### Decision signed-sums-and-equality-on-the-centralizer

| Field | Value |
| --- | --- |
| date | 2026-11-28T15:24 |
| status | proved |
| reason | The four signed sums satisfy a coupled inequality. Equality in either nonzero diagonal bound forces an inversion subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four signed sums satisfy a coupled inequality. Equality in either nonzero diagonal bound forces an inversion subgroup. |
| argument | [The four signed totals](#the-four-signed-totals) | Optimization of the scaled positive blocks on both graphs. |
| argument | [Both affine equations at a finite heat order](#both-affine-equations-at-a-finite-heat-order) | Mixed trace bounds and subtraction of equal reference lifts. |
| argument | [What equality at a nonzero open coefficient forces](#what-equality-at-a-nonzero-open-coefficient-forces) | Equality in trace Cauchy--Schwarz, transport of a half projection and inversion. |
| argument | [A finite moment restriction near the largest open coefficient](#a-finite-moment-restriction-near-the-largest-open-coefficient) | The open coefficient bound and the sheared group-ring rows. |
| dependency | [The diagonal difference pairs opposite paths](Yin_C_A0359_v1.md#the-diagonal-difference-pairs-opposite-paths) | Shared support projections and the two open coefficients. |
| dependency | [A trace bound on the centralizer](Yin_C_A0365_v1.md#a-trace-bound-on-the-centralizer) | Conditional positivity and the complementary anchors on the four-way intersection. |
| dependency | [A finite signed return beyond the cover](Yin_C_A0360_v1.md#a-finite-signed-return-beyond-the-cover) | Uniform heat bounds on a fixed affine identity and a common scale. |
| dependency | [Lifting the three witnessed tensors](Yin_C_A0358_v1.md#lifting-the-three-witnessed-tensors) | The two finite affine multiplier equations. |
| dependency | [A central overlap and a sign-changing Fourier vector](Yin_C_A0362_v1.md#a-central-overlap-and-a-sign-changing-fourier-vector) | Torsion-free inversion normal form. |
| dependency | [A finite exclusion from bounds on the two projection columns](Yin_C_A0365_v1.md#a-finite-exclusion-from-bounds-on-the-two-projection-columns) | Finite approximation errors at the two original anchors. |
| review | [Signed sums and equality on the centralizer](../audits/reviews/Yin_R_A0248_v1.md#signed-sums-and-equality-on-the-centralizer) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-signed-sums-and-equality-on-the-centralizer)
