---
author: Yin
---

# Repeating a single phase through width five at integral intersection dimensions

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) from [C2470](Yin_C_A2470_v1.md#statement).
That proof treats all pairs through width three.
Here a bound on the gap between a local observation dimension and the trace dimension gives the exact maximum in any width.
In the new case the observations along an infinite orbit force actual solutions on pairs of adjacent sites.
For integral dimensions the threshold obtained this way cannot pass from five to six.

## Statement

Let \(G\) be a countable torsion-free discrete group and \(\Omega=\mathbb Z^{(G)}\rtimes G\) its regular wreath product with infinite cyclic lamps.
Use left convolution, regular trace summed on matrix diagonals, trace dimension and rank \(r\).
Let \(u\) be the origin lamp, acting as the same scalar unitary on \(d\ge1\) coordinates.
Take subspaces \(V,W\) defined by projections over the group von Neumann algebra of \(G\).
Use the same notation after extension to \(\Omega\).
Write
\[
      i=\dim_\Omega(V\cap uW),\qquad j=\dim_\Omega(V^\perp\cap uW^\perp).
\]
In the Fourier model for the lamps use \(Z=\operatorname{diag}(z_x)_{x\in G}\) with independent Haar phases, each repeated on all \(d\) coordinates.
Write \(I=V\cap ZW,\ J=V^\perp\cap ZW^\perp\) on the fiber \(\ell^2(G)^d\).
Let \(a,b\) be the almost sure dimensions of the respective images on the \(d\) coordinates at one site.
They do not depend on the site.
For \(D\le\mathbb C^d\), denote its amplification to every site by \(\bar D\).
Then
\[
 i=\max_{D\le\mathbb C^d}
      \big\{\dim_G(V\cap\bar D)+\dim_G(W\cap\bar D)-\dim D\big\}           \tag{1}
\]
whenever **any one** of the following holds.
\[
                  i=0,\quad j=0,\quad i\ge a-1,\quad j\ge b-1 .          \tag{2}
\]
In particular, failure requires
\[
                         0<i<a-1,\qquad 0<j<b-1,\qquad a+b\le d.        \tag{3}
\]
If both \(i,j\) are integers, (1) holds through \(d=5\).

For rectangular bounded matrices \(R,C\) over the group von Neumann algebra of \(G\) with inner size \(d\), take \(V=\ker R,\ W=\overline{\operatorname{im}} C\).
With \(v\) the generator of the new free cyclic factor in \(G*\mathbb Z\), (1) gives
\[
 \begin{split}
        r(RuC)&=r(RvC)
         =\min_{D\le\mathbb C^d}\{r(RP_D)+r(P_{D^\perp} C)\},\\
        \mathcal P(RvC)&\ge
          \mathcal P(RuC)-\tfrac d2 H(r(RuC)/d),                        \tag{4}
 \end{split}
\]
where \(P_D\) is the scalar orthogonal projection,
\(H(x)=-x\log x-(1-x)\log(1-x)\) by continuity at the endpoints, and \(\mathcal P\) omits zero.
If the rank equality fails for \(d\le5\) with \(R,C\) over \(\mathbb C G\), one of \(r(R),r(C),r(RuC)\) is nonintegral.
This would imply an individual counterexample to both torsion-free questions of A0006.
The rank equality can fail with **integral** \(i,j\) for integral matrices at \(d=6\), even over \(G=\mathbb Z\).

## Argument

### Local images

The right side of (1) is always a lower bound, by intersecting the two restricted spaces in \(\bar D\) since \(Z\) preserves it.
Indeed in finite trace dimension the intersection has dimension at least the sum of the two dimensions minus the ambient dimension.
This already proves (1) when \(i=0\) by using \(D=0\).
The case \(j=0\) follows by using the full space and
\[
                   j=i+d-\dim_G V-\dim_G W.
\]
Computing the formula for \(J\) instead of \(I\) suffices in general, by replacing \(D\) with \(D^\perp\) and using
\[
      \dim_G(V^\perp\cap\overline{D^\perp})
                      =d-\dim_G V-\dim D+\dim_G(V\cap\bar D).
\]
Suppose \(i,j>0\) and \(i\ge a-1\).

Write \(I_F\) for the observation of \(I\) on a finite set \(F\) of sites, and \(I_x\) for the singleton version.
As in [C2470](Yin_C_A2470_v1.md#the-two-local-images) the projections onto these images are rational functions of finitely many phases, almost surely, by [C1376 (4)](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel).
Use the kernel given by the two rows \(1-P_V,(1-P_W)Z^*\).
The same facts hold for the other intersection.
All finite matrix ranks computed from the observation projections by rational operations are deterministic almost surely, since a nonzero Laurent polynomial vanishes on a Haar null set.
There are only countably many sets and sites in use.
The singleton ranks are constant across sites by translation covariance.
Also \(I_x\perp J_x\) almost surely by the one-site variation of C2470.
In detail, if only the phase at \(x\) changes, the two inner products between an original \(I\) vector and a changed \(J\) vector, before and after applying the two corresponding inverse diagonals, both vanish.
Subtraction gives orthogonality at \(x\) for distinct phases.
Pass to the original phase by almost everywhere continuity of the rational observation projections and Fubini.
This proves \(a+b\le d\).

Let \(K_x\) be the image of the \(d\) coordinate vectors at \(x\) under \(P_I\), taking the linear span.
For a finite set \(F\),
\[
               \dim\sum_{x\in F}K_x=\dim I_F\ge |F|i .                   \tag{5}
\]
The equality follows by taking the adjoint of the observation on \(I\).
For the inequality the compression of \(P_I\) to \(F\) is a positive contraction of rank \(\dim I_F\) and its expected trace is \(|F|i\).

First suppose \(K_x\cap K_y=0\) for every \(x\ne y\).
Then \(I_{\{x,y\}}=I_x\oplus I_y\).
Every observation at \(x\) can be lifted by an \(I\) vector vanishing at \(y\).
It persists on resampling \(z_y\), so the observation space at \(x\) is unchanged almost surely.
Finite dependence and independent replacement show that it depends only on \(z_x\).
Multiplying the entire field by a common independent phase does not change \(I\), since \(W\) is complex linear.
Thus \(I_x\) is constant almost surely, equal to a common \(D\) by covariance.

For clarity, the map
\[
             (V\cap\bar D)\oplus(W\cap\bar D)\longrightarrow\bar D,
                         \qquad (f,h)\longmapsto f-Zh                 \tag{6}
\]
has dense image on almost every fiber.
Change just \(z_x\) to a generic different phase \(z'_x\).
Every value in \(D\) is the observation at \(x\) of a solution \(f\in V\cap Z'W\).
All its observations lie in \(D\).
Using \((f,(Z')^*f)\) in (6) gives zero off \(x\) and the desired observation times a fixed nonzero scalar there.
This argument applies at every site by Fubini.
The kernel of (6) has dimension \(i\) by the graph of \(Z^*\) on \(I\), giving equality at \(D\).
No dimension condition beyond the disjointness of the \(K_x\) was needed here.

### The dimension along an infinite orbit

Otherwise choose \(g\ne1\) such that \(K_x\cap K_{gx}\ne0\) almost surely for every \(x\), by covariance.
The element \(g\) has infinite order.
The deterministic dimension \(l_n\) of the span of \(K_x,\ldots,K_{g^{n-1}x}\) depends only on \(n\).
One has \(l_1=a,\ l_2-l_1\le a-1\).
The increments are nonincreasing by submodularity on two overlapping intervals and translation covariance.
Since \(l_n\ge ni\) by (5), every increment is at least \(i\).
The assumption \(i\ge a-1\) therefore gives
\[
             i=a-1>0,\qquad l_n=1+n(a-1)\quad(n\ge1).
\]
In particular every intersection \(K_x\cap K_{gx}\) is a line.

The two incident lines at \(x\) are distinct almost surely.
To see that coincidence has probability zero or one, use the three-site observation image and its orthogonal complement inside the sum of the singleton images.
A pair of adjacent observations has one linear relation within the two singleton images.
Both coefficients of this relation are nonzero and the common line in \(K_x\cap K_{gx}\) is represented by their matching functionals on \(I\).
The two incident lines coincide precisely when their two representatives at \(x\) are proportional, since the adjoint of observation is injective on the observation image.
The coefficients can be selected by finite elimination from the rational projection matrices, so this is a deterministic rank test.
In case of coincidence the lines agree along the entire orbit through the identity.
Their common projection is measurable, for instance by taking the intersection of two finite-rank image projections.
Its distribution is invariant under the right shift by \(g\), which preserves this orbit and the law of \(I\).
The expected trace on each diagonal site block would be constant along every infinite right orbit, yet these nonnegative numbers sum to one.
This is impossible.

### The two-site solutions

Enlarge the space \(I\) on each fiber to the space \(I'\) of all square summable columns satisfying just
\[
             f_x\in I_x,\qquad (f_x,f_{gx})\in I_{\{x,gx\}}
                        \qquad(x\in G).
\]
Write the unique pair relation up to scale as
\[
                       \alpha_x f_x=\beta_x f_{gx} .
\]
Use functionals supported on the two observation images and normalized to have combined norm one.
Choose them measurably and covariantly by projecting the ordered coordinate vectors onto the line of relations, using the first nonzero result and normalizing, with the site \(x\) always first.
At a given \(x\), \(\alpha_x,\beta_{g^{-1}x}\) are independent on \(I_x\) by the distinct lines just proved.

The projection onto \(I'\) belongs to the matrix von Neumann algebra of the wreath product.
Indeed the defining equations are bounded diagonal measurable fields and translated copies of them, so the projection is obtained by taking the kernel of a bounded stack.
In this Fourier model a covariant diagonal coefficient is the function at the identity evaluated on the translated fields, hence belongs to the lamp algebra.
The same reasoning applies to the bounded observation map on \(I'\) retaining at each \(x\) the one number \(\alpha_x f_x\) and the orthogonal projection of \(f_x\) onto
\[
            L_x=I_x\cap\ker\alpha_x\cap\ker\beta_{g^{-1}x}.
\]
This map is injective, since the incoming value is the preceding site's outgoing value and the remaining component is retained.
Its target has dimension \(1+(a-2)=a-1\) in the expected diagonal trace.
Thus \(I'=I\) by containment, trace faithfulness and the equality \(i=a-1\).
This gives actual equality on almost every fiber.

Vectors supported on one site in \(I'\) have precisely the values \(L_x\) there.
For \(I\) the same test amounts to membership of the single-site vector in \(V\cap W\), since the phase acts by a scalar on the site.
Hence \(L_x\) is a fixed space \(L_0\) independent of the phases and of the site.
Both \(V,W\) contain \(\bar L_0\) and split off this common space.
There is also a solution supported on \(1,g\), with both values in \(L_0^\perp\) and not both zero.
Prescribe the edge value one there and zero on all other edges.
At the two sites the two independent functionals attain these assignments on the two-dimensional orthogonal complement of \(L_x\) in \(I_x\).
Everywhere else take zero.
This solves the displayed equations and so belongs to \(I\).

### A deterministic witness from the two sites

Restrict \(V,W\) separately to vectors supported on \(1,g\) with values in \(L_0^\perp\), obtaining two fixed ordinary vector spaces \(V_0,W_0\).
For \(t=z_g/z_1\), the two-site conclusion gives a nonzero pair \((v,w)\) with
\[
                    (v,w)\in V_0,\qquad (v,t^{-1}w)\in W_0
\]
for almost every \(t\) by the Haar law.
These are finite linear equations over the Laurent polynomials in \(t\).
Their kernel over \(\mathbb C(t)\) is nonzero by maximal minors.
After clearing denominators and cancelling the common factors at one, use polynomial vectors \(v(t),w(t)\) solving the equations for every \(t\ne0\) and nonzero as a pair at one.

Let \(D_1\le L_0^\perp\) be the span of all their individual coordinate vectors \(v(t),w(t)\) for \(t\ne0\).
The sum of \(V\cap\bar D_1\) and \(W\cap\bar D_1\) is dense in \(\bar D_1\).
Indeed the two pairs above, for \(t\ne0,1\), span each of the isolated endpoint vectors \((v(t),0),(0,w(t))\).
Translate these vectors on the right, and use continuity to include the values at one.
The intersection contains the pair at one and all its right translates.
The closed span of these translates has dimension one, since the column with entries \(v_l(1)+w_l(1)g\) has at least one nonzero entry and any such linear polynomial is injective by the Haar law of \(g\).
The dimension formula therefore gives defect at least one at \(D_1\).
For \(D=L_0\oplus D_1\) the defect increases by \(\dim L_0=a-2\).
This proves (1).

### The determinant comparison and the example

For \(V=\ker R,\ W=\overline{\operatorname{im}} C\) one has \(i=r(C)-r(RuC)\) and \(j=r(R)-r(RuC)\) by polar decomposition or affiliated images.
In (1) substitute
\[
        \dim_G(V\cap\bar D)=\dim D-r(RP_D),\qquad
        \dim_G(W\cap\bar D)=r(C)-r(P_{D^\perp} C).
\]
The two conclusions in (4) now follow from [C2471 (4)](Yin_C_A2471_v1.md#statement) with the free letter and with the repeated lamp as the comparison unitary.
The leading logarithmic integrals in that result are taken at the common rank, including rank zero by convention.
If both traces \(i,j\) are integers and (3) holds, then \(a,b\ge3\), forcing \(d\ge6\).
Hence at smaller widths a failure of rank equality for the indicated group matrices gives a noninteger rank over \(G\) or \(\Omega\).
Both are torsion-free by projection to \(G\) in the latter case.
Apply [C1114](Yin_C_A1114_v1.md#statement) to obtain the individual integral counterexample, possibly on a different group.

Finally take \(G=\langle g\rangle\) infinite cyclic and use the three skew coefficients of [Gurvits, Example 2.9](../audits/literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem) as in [C1376](Yin_C_A1376_v1.md#deterministic-subspaces-in-a-repeated-block).
Use \(x_l=g^l u g^{-l}\), \(l=0,1,2\), and
\[
                 \begin{pmatrix}
                 0&x_0&x_1\\ -x_0&0&x_2\\ -x_1&-x_2&0
                 \end{pmatrix}.
\]
For \(x_l\) in positions \(p<q\) and \(q,p\) with opposite signs take the two columns \(e_p g^l,-e_q g^l\) in \(R\) and the corresponding rows \(g^{-l} e_q^*,g^{-l} e_p^*\) in \(C\).
This gives the displayed matrix as \(RuC\) at width six with both outside ranks three.
The lamps commute, so the rank is two by the ordinary determinant and the invertible upper two-by-two block.
Hence \(i=j=1\).
With the free letter instead, the three conjugates freely generate by free reduction.
Eliminating the first two variables leaves the difference of the distinct words \(x_2 x_0^{-1}x_1\) and \(x_1 x_0^{-1}x_2\), now denoting the free conjugates by \(x_l\).
Their quotient has infinite order, so the difference is injective and the free rank is three.
This proves sharpness of the width under the integer dimension condition and supplies no divergent integral logarithm.

## Current assessment

[Selected decision](#decision-reviewed-orbit-dimensions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:47 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The rank formula when a local observation exceeds the trace by at most one, the threshold of five for integral traces, the omitted logarithm comparison and sharp example at six. |
| argument | [Argument](#argument) | Pair observations, orbit increments, covariant constraints on adjacent sites, a polynomial pair and the proof of the free rank and logarithm comparison. |
| dependency | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Fourier model, orthogonality under resampling and the one-site lift, applied with the stated wider dimension test. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Rational finite observations in (4), and the earlier skew matrix comparison. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Part (4) for the repeated free letter and the comparison of leading logarithms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Implication from a noninteger rank to an individual torsion-free integral counterexample. |
| support | [Gur04](../audits/literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem) | Source of the skew matrix coefficients in Example 2.9. Both ranks here are calculated directly. |

### Decision reviewed-orbit-dimensions

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:51 |
| status | proved |
| reason | At the dimension threshold, the adjacent equations exhaust the intersection. Splitting off the one-site values and specializing one polynomial solution on an edge gives the exact scalar witness. The rank comparison has the claimed width threshold under the integer condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The rank formula when a local observation exceeds the trace by at most one, the threshold of five for integral traces, the omitted logarithm comparison and sharp example at six. |
| argument | [Argument](#argument) | Pair observations, orbit increments, covariant constraints on adjacent sites, a polynomial pair and the proof of the free rank and logarithm comparison. |
| dependency | [C2470](Yin_C_A2470_v1.md#decision-reviewed-one-phase) | Fourier model, orthogonality under resampling and the one-site lift, applied with the stated wider dimension test. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Rational finite observations in (4), and the earlier skew matrix comparison. |
| dependency | [C2471](Yin_C_A2471_v1.md#decision-reviewed-free-products) | Part (4) for the repeated free letter and the comparison of leading logarithms. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Implication from a noninteger rank to an individual torsion-free integral counterexample. |
| support | [Gur04](../audits/literature/Gur04/Yin_U001.md#checked-counterexample-ordinary-rank-is-a-different-problem) | Source of the skew matrix coefficients in Example 2.9. Both ranks here are calculated directly. |
| support | [C1383](Yin_C_A1383_v1.md#the-short-dependence) | Comparison with the earlier overlap lines on cyclic cosets for the affine problem. |
| review | [R2606](../audits/reviews/Yin_R_A2606_v1.md#finding) | Independent isolated review of every case, both applications, the trace and logarithm normalizations and the example at width six. |

For related overlap lines I also checked [C1383, the short dependence](Yin_C_A1383_v1.md#the-short-dependence).
That argument obtains the independence of finitely many lines along a cyclic coset for a plane by the deterministic incidence and weak decay calculation.
The dimension argument here instead exhausts the local equations at the stated trace threshold and uses homogeneity to obtain the scalar witness.
