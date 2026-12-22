---
author: Yin
---
# A classification of logarithmic limits for arbitrary sums of cyclic modules

Two different cyclic modules of dimension three may each fail to give a logarithmic limit while their sum gives one.
In the example below their multiplicities must be equal, even if cyclic modules of other dimensions are available to compensate.
We give a test by isomorphisms and multiplicities for all sums of cyclic modules at the trivial character of a free group.

I obtained the classification for Yin on 22 December 2026 UTC for the comparison of ranks and logarithmic precision in [A0008](../tasks/Yin_T_A0008_v2.md#contract).
It removes the distinct dimension hypothesis in [C1247](Yin_C_A1247_v1.md#sums-of-cyclic-modules).
The key point is that cutting off the same width at either end of a varying spectral interval gives equal dimensions even within a fixed summand of a system of equations.
The width may vary with the interval.

## Statement

Let \(A=\mathbb C F_d\) with free generators \(u_i,\ 1\le i\le d<\infty\), \(u_i^*=u_i^{-1}\), augmentation ideal \(J\), and \(h_i=(u_i-u_i^{-1})/(2\mathrm i)\).
Let \(M\ne0\) be a finite-dimensional left module killed by a power of \(J\) and given as a direct sum of nonzero cyclic modules \(B\).
Use \(r_M,\mathcal L,\mathcal C\) as in [C1244](Yin_C_A1244_v1.md#statement).
Thus \(r_M\) is ordinary matrix rank on \(M\) divided by \(N=\dim M\), and \(\mathcal L\) consists of pointwise limits on all rectangular matrices of the observations
\[
           B_L(X(U))=\int(1-L^{-1}\log^-s)_+\,d\sigma_{|X(U)|}(s)
\]
as \(L\rightarrow\infty\) along nets of unitary tuples in finite von Neumann algebras with faithful normal tracial states.
Use summed matrix trace, value zero at \(s=0\) and pointwise closed convex hull \(\mathcal C\).

Write \(B^\dagger\) for the conjugate dual, with action \(a\mapsto\rho_B(a^*)^*\) in coordinates.
Call a module selfdual if it is isomorphic to its conjugate dual.
Use the word chain for a module \(B\) whose nonzero layers \(J^iB/J^{i+1}B\) all have dimension one.
For a chain of dimension \(n\ge2\) put
\[
                         P(B)=B/J^{n-1}B,\qquad Q(B)=JB .
\]
These are the two chains obtained by dropping one end.

Then \(r_M\in\mathcal C\) if and only if \(r_M\in\mathcal L\), and both are equivalent to the following finite test.

1. Every summand \(B\) is a chain, and the multiset of summands is invariant under \(\dagger\) up to isomorphism.
2. For each \(n\ge2\) the multisets of \(P(B)\) and of \(Q(B)\) for \(\dim B=n\) coincide up to isomorphism.
3. For each odd \(n\) every \(B\) of dimension \(n\) is selfdual.
   For each even \(n\) every \(P(B)\) for \(\dim B=n\) is selfdual.

In particular each group of summands of one dimension can be realized separately.
If there are \(p_n>0\) summands of dimension \(n\), on their sum one can use coordinates on \((\mathbb C[t]/t^n)^{p_n}\) in which the \(h_i\) act by multiplication by Hermitian matrix polynomials with zero constant terms.
One can realize \(r_M\) by analytic unitary matrix arcs tending to the identity, with \(t=e^{-L/n}\) in the corresponding block and \(n\) copies of the block under normalized trace.

### Example

For \(d=2\), let \(B_\pm\) have basis \(e_0,e_1,e_2\), with nonzero actions
\[
         h_1 e_j=e_{j+1},\qquad h_2 e_j=\pm\mathrm i(-1)^j e_{j+1}
                                    \qquad(j=0,1).
\]
On a nonzero sum of \(B_\pm\) with arbitrary further cyclic summands of dimensions **other than three**, equality of the two indicated multiplicities is necessary.
With those further summands absent it is also sufficient.
Each of \(B_\pm\) alone is selfdual but its rank lies outside \(\mathcal C\).

## Argument

### Subquotients of systems of equations

Assume \(r_M\in\mathcal C\).
Item 1 follows from the [first branching argument of C1247](Yin_C_A1247_v1.md#the-first-layer-of-dimension-greater-than-one).
Use the same real linear combination \(T\) of the \(h_i\) acting by a single block on every chain, so \(T^jB=J^j B\).
Each chain has precisely those submodules.
Let \(E=\operatorname{End}_A M\).
We use the [scalar extension in C1244](Yin_C_A1244_v1.md#passing-to-an-algebra-with-a-variable-scalar), and the [spectral calculation (3)–(4) in C1247](Yin_C_A1247_v1.md#what-adjacent-lengths-detect).
The calculation there uses only the common \(T\), without distinct dimensions.
Here are the conventions.

* All \(E\)-invariant subspaces in a power of \(M\) have formulas over \(A\) given by projections of systems of homogeneous equations.
  On the variable module \(V\) over the product ring their dimensions are the ordinary dimensions on \(M\) divided by \(N\).
  Use equality and inclusion in dimension there, meaning that differences of dimension zero can be dropped.
  Dimensions add under projection and passage to the kernel, and for sums and intersections satisfy the modular identity.
* Each \(s_a=e^{-aL},\ a\ge0\), is central and preserves every such formula.
  Direct sums of \(E\)-invariant subspaces on \(M\), including on subquotients, give direct sums in dimension preserved by the scalars.
  In particular images and inverse images under a scalar on such a sum respect the splitting whenever the input is split.
  This follows by using the projected equations for the inverse images of the summands in the numerator, as in [C1245](Yin_C_A1245_v1.md#transferring-a-scalar-between-subquotients).
* Write \(x=\min(1,L^{-1}\log^-|T|)\) in functional calculus, with limiting measure \(\mu\) as in C1247, and use \(V_f=e^{-Lf(x)}V\) for continuous \(0\le f\le1\).
  Its dimension is \(\int(1-f)\,d\mu\).
  Sums and intersections correspond to minima and maxima of exponents.
  Multiplication by \(s_a\) adds \(a\), cutting off at one, and taking inverse image subtracts \(a\), cutting off at zero.
  For the inverse image formula the indicated preimage has the correct image after intersection with \(s_a V\), and contains the kernel \(s_{1-a}V\) for \(0\le a\le1\).
  In particular, with subscripts in the following formulas denoting exponents, we have
  \[
               T^j V=V_{\min(1,jx)},\qquad K_j=\ker T^j=V_{(1-jx)_+}.  \tag{1}
  \]

We develop the interval comparison before applying it to chains.

### Equal widths at opposite ends

Suppose \(H=V_f/V_g\) with \(0\le f\le g\le1\).
Use the coordinate \(0\le y<l(x)=g(x)-f(x)\) for the interval on each fiber.
A subgroup \(V_{f+b}/V_g\) for \(0\le b\le l\) corresponds to \(y\ge b(x)\), of dimension \(\int(l-b)\,d\mu\).
For a width \(0\le w=w(x)\le l\) put \(r=l-w\).
Let \(U\) correspond to \(y\ge w\), and \(Z\) to \(y\ge r\).
All three spaces are assumed to come from formulas.
If a direct decomposition of \(H\) in dimension is preserved by the scalars and splits \(U,Z\), then for every summand \(H_0\) in that decomposition,
\[
                     d(H_0)-d(H_0\cap U)=d(H_0\cap Z).               \tag{2}
\]
Here the summands also have formulas.
The decomposition need not be given by spectral projections of \(T\).

We give details to account for varying widths.
Use the terminal intervals \(y\ge b(x)\) from \(H,U,Z,0\), their scalar images and inverse images and finite sums and intersections.
The endpoints are obtained from \(0,w,r,l\) by shifts by constants clipped to \([0,l]\) and by minima and maxima.
All the subgroups split, and the dimension in \(H_0\) of each, given by intersection, satisfies the modular identity.
Finite Boolean combinations of the intervals thus have a nonnegative finitely additive size \(\nu_0\) bounded above by their ordinary size \(\nu\), the integral of length against \(\mu\).
Indeed each cell is a terminal interval minus a smaller one, intersecting the putative smaller one with the larger if needed.
Use the difference of the two dimensions in \(H_0\).
Further splitting a cell by a terminal interval preserves the sum by the modular identity.
The same construction in \(H\) gives \(\nu\), so any equality up to ordinary size zero is respected.
This justifies common refinements and the asserted bound.

Translation by a constant \(a\ge0\) preserves \(\nu_0\) on any such set remaining in the intervals.
For a cell \([b,c)\) first cut it at \(l-a\), dropping the part translated out.
When none leaves, its two subgroups have the same intersection with the kernel of \(s_a\) in \(H\), since that kernel is the interval starting at \((l-a)_+\).
Thus taking the two images under \(s_a\) preserves the difference of dimensions also in the summand.
Their difference is the translated cell, proving the assertion.

Fix \(\delta>0\).
On \(0\le y<w\) translate to the right by
\[
             a=\delta\max\big(0,\lfloor y/\delta\rfloor
                              -\lfloor(y-r)/\delta\rfloor-1\big).
\]
The finitely many level sets are available from the intervals just used, by cutting at constant levels of \(y\) and of \(y-r\).
We have \(r-2\delta\le a\le r\), so the translation remains in the interval.
The formula for \(a\) is invariant under shifts by integer multiples of \(\delta\) within each fiber.
Consequently the images of the pieces are disjoint and the total size in \(H_0\) is preserved.
The translated set lies in \(y\ge r-2\delta\) and has length \(w\) on every fiber.
It differs from \(y\ge r\) by ordinary size at most \(4\delta\).
Letting \(\delta\) tend to zero proves (2).

### Matching the two truncations

Fix \(n\ge2\) and define
\[
 \begin{split}
        F&=K_n+T^2 V,\qquad F'=K_{n-2}+T^2V,\qquad H=F/F',\\
        U&=\big(F\cap(K_{n-1}+TV)\big)/F',\qquad
        Z=(T K_n+F')/F'.
 \end{split}                                                         \tag{3}
\]
In each length \(m\) choose a cyclic vector and its successive \(T\)-images as basis, using transported choices for isomorphic copies.
Call these positions \(0,\ldots,m-1\).
On \(M\), the surviving positions of \(H\) are
\[
          (m,\text{position})=(n,0),(n,1),(n-1,0),(n+1,1).
\]
The quotient \(H/U\) keeps just \((n,0)\), and \(Z\) just \((n,1)\).

In (1) write \(f,g\) for the exponents of \(F,F'\).
They are the minima of \(2x\) with \((1-nx)_+\), \((1-(n-2)x)_+\), respectively.
Both end widths in (2) are
\[
             w=\min\{x,(1-(n-1)x)_+\}-\min\{x,(1-nx)_+\}.
\]
Indeed \(H/U\) is the increment from \(K_{n-1}+TV\) to \(K_n+TV\).
For \(Z\) the width is \(g-\min\{g,x+(1-nx)_+\}\).
These formulas agree, being zero off \([1/(n+1),1/(n-1)]\), equal to \((n+1)x-1\) on the portion up to \(1/n\), and equal to \(1-(n-1)x\) on the rest.

Label the four positions in the displayed order by isomorphism classes of chains of dimension \(n-1\).
For an original summand \(B\), the labels are respectively
\[
               P(B),\qquad Q(B),\qquad B,\qquad JB/J^nB .
\]
The subspaces of \(H\) spanned by positions with each label are \(E\)-invariant.
To verify this, a map between chains of dimensions \(m,m'\) takes position \(j\) into positions at least \(j+(m'-m)_+\), by uniseriality and commutation with \(T\).
For equal lengths it acts on the top only between isomorphic copies.
On two such copies subtract the corresponding scalar times the chosen identification, so the remaining map increases position by at least one.
For length \(n\) a term taking position zero to position one with nonzero coefficient in this remainder identifies the source modulo its last layer with the image \(JB'\) in the target \(B'\).
Thus the two labels agree.
Between lengths \(n-1,n\), a nonzero surviving map uses either a quotient onto the shorter chain or an injection as the last \(n-1\) layers of the longer.
Between lengths \(n,n+1\), it likewise uses an injection or quotient, now identifying the shorter truncation with the intermediate \(n-1\) layers of the longer chain.
Between \(n-1,n+1\) there is no surviving map.
This checks the decomposition, which also splits \(U,Z\).

Apply (2) to each label.
Multiplying the two dimensions by \(N\) counts the copies of that label at \((n,0)\) and at \((n,1)\), respectively.
This proves item 2 with multiplicities.

### Testing the middle position

For \(0\le j<n\), use the subquotient
\[
 \begin{split}
          L&=T^j V\cap K_{n-j},\\
          L'&=(T^{j+1}V\cap K_{n-j})+(T^j V\cap K_{n-j-1}).
 \end{split}                                                         \tag{4}
\]
On \(M\), \(L/L'\) keeps just position \(j\) in all summands of length \(n\).
The action of \(E\) on this space splits by isomorphism class, with the full matrix algebra on copies of one class.
Indeed every map contributing on the indicated position between chains of length \(n\) must be an isomorphism.
For a vector \(v\) at position \(j\) in one copy of \(B\) let \(P=Ev\subset L\).
Its image on the quotient is the entire nonzero summand for the class of \(B\).
Use \(P\) also for a formula on the product ring.

Write \(a,b\) for the exponents of \(L,L'\), so \(a\le b\).
Where \(a<b\), (1) gives
\[
       a=\max\{jx,1-(n-j)x\},\qquad
       b=\min\{(j+1)x,1-(n-j-1)x\}.                                 \tag{5}
\]
For \(G\) use any nonsingular invariant Hermitian form on \(M\), available by item 1 and the phase argument of [C1244](Yin_C_A1244_v1.md#the-extremal-dimensions-force-translations).
We need its [orthogonality estimate](Yin_C_A1244_v1.md#an-obstruction-from-orthogonality) on \(P\).
If \(s_c P\subset P^\perp\) in dimension for \(0\le c\le1\), then
\[
                              P\subset s_{(1-c)/2}V.                \tag{6}
\]
Here \(P^\perp\) denotes the adjoint formula, giving the ordinary orthogonal complement on \(M\).
In fact the bounded image matrix \(Y\) there gives \(r(s_cY^*Y)=0\), hence \(r(s_{(1+c)/2}Y)=0\).
The scalar kernel formula gives (6).

In using \(G\), pair a copy \(B\) with the whole of \(M\) by the induced map \(M\rightarrow B^\dagger\).
It is \(A\)-linear by invariance.
In particular \(G(Sv,Rv)=G(v,S^\# Rv)\) for \(R,S\in E\) uses the image of \(v\) under a module map \(B\rightarrow B^\dagger\), with \(\#\) the adjoint for \(G\).
If this map takes \(B\) into \(J^l B^\dagger\) then the pairing vanishes when \(2j+l\ge n\), by annihilation of \(J^n B\).

Suppose first \(n=2k+1,\ j=k\), and \(B\) is not selfdual.
All these maps increase position by at least one, so \(P\subset P^\perp\) on \(M\).
By (6) at \(c=0\), \(P\subset s_{1/2}V\) in dimension.
But (5) gives \(a+b=1\) on every nonempty interval of \(L/L'\).
Thus the image \(P_0\) of \(P\) in \(L/L'\) is contained in the last half of each interval in dimension.

This contradicts that \(P_0\) is a nonzero direct summand in dimension preserved together with a complement by the scalars.
Indeed write \(l=b-a\), \(H=L/L'\).
For \(\epsilon>0\),
\[
 \begin{split}
          d(P_0)-d(s_\epsilon P_0)
            &=d(P_0+s_\epsilon H)-d(s_\epsilon H)\\
            &\le\int(\min(\epsilon,l)-l/2)_+\,d\mu=o(\epsilon).
 \end{split}
\]
The integrand is at most \(\epsilon\) and vanishes unless \(0<l<2\epsilon\).
On the other hand \(s_\epsilon^{\lceil1/\epsilon\rceil}=0\).
Every successive dimension loss on \(P_0\) is at most the first, by the induced surjections between successive quotients.
Hence \(d(P_0)\le\lceil1/\epsilon\rceil o(\epsilon)\), impossible.

Now let \(n=2k,\ j=k-1\).
Suppose \(P(B)\) is not selfdual.
No map \(B\rightarrow B^\dagger\) can have image \(J B^\dagger\), since that would identify \(P(B)\) with \(J B^\dagger\simeq P(B)^\dagger\).
For \(Rv\in P\cap L'\), every map in the pairing with \(Sv\) above also has zero action on the top.
Indeed \(L'\) is \(E\)-invariant and \(Rv\) has zero class at position \(j\) in every length \(n\) summand.
The same is true after applying any map into \(B^\dagger\), by (4) and naturality for maps commuting with \(T\).
Thus the resulting map \(B\rightarrow B^\dagger\) cannot be invertible.
It increases position by at least two, so
\[
                              P\cap L'\subset P^\perp .
\]
If \(P\subset s_t V\) in dimension with \(0\le t\le1/2\), then \(s_{1/2-t}P\subset L'\).
Indeed \(P\subset L\), and (5) gives \(b=\min(kx,1-kx)\le1/2\) wherever \(a<b\).
Hence \(s_{1/2-t}P\subset P^\perp\), and (6) improves \(t\) to \(1/4+t/2\).
Starting at zero gives \(t\) arbitrarily close to \(1/2\).
The image of \(P\) in \(L/L'\) has dimension at most \(1/2-t\) by (5), a contradiction.
This proves item 3.

### Constructing a positive shift

Conversely fix a dimension \(n\ge2\) and let \(D\) be the sum of all the chains of length \(n\), with \(p_n>0\).
Item 1 gives \(D\) an invariant nonsingular Hermitian form \(G\).
Also \((J^i D)^\perp=J^{n-i}D\) by inclusion and dimension.
We use the [shift and positivity criterion of C1244, items 2–4](Yin_C_A1244_v1.md#a-complete-test).

If \(n=2k+1\), item 3 gives such a form separately on each chain.
The induced form on its middle layer is nonsingular and one-dimensional.
Choose its sign positive and take the orthogonal sum for \(G\).
By item 2 there is an isomorphism \(D/J^{n-1}D\rightarrow JD\).
It gives an endomorphism with image \(JD\) and kernel \(J^{n-1}D\).
Its \(G\)-adjoint has the same properties, so a generic selfadjoint phase combination does also, by the leading coefficient of the induced determinant.
This is the desired shift, with positive middle form.

If \(n=2k\), give \(D/J^{n-1}D\) an invariant nonsingular Hermitian form \(H\) positive on its middle layer, using item 3 and the odd-dimensional sign choice.
With \(\pi\) the quotient map define \(\theta\) by
\[
                            G(v,\theta w)=H(\pi v,\pi w).
\]
Invariance gives \(A\)-linearity, and \(\theta\) is selfadjoint for \(G\).
Its kernel is \(J^{n-1}D\) and hence its image is \(JD\).
The right side is positive definite on \(J^{k-1}D/J^kD\), as required.

In both cases C1244 gives the polynomial coordinates and the analytic realization.
Include the trivial summands at \(n=1\) and use the indicated copies to give the correct dimension weights.
The inclusion \(\mathcal L\subset\mathcal C\) completes the proof.

In the example the antidiagonal identity matrix gives an invariant form on each \(B_\pm\).
These actions use the [formal coordinates of C1213](Yin_C_A1213_v1.md#a-formal-unitary-identification).
The two quotients \(P(B_\pm)\) have distinct values \(\pm\mathrm i\) for the ratio of the two arrows, and \(Q(B_\pm)\simeq P(B_\mp)\).
This proves the assertion by item 2 and the converse.
For one pair the matrices for \(h_1,h_2\) can be taken to be
\[
               t\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
               t\begin{pmatrix}0&-\mathrm i\\\mathrm i&0\end{pmatrix}
                            \pmod {t^3}.
\]
The two chains start at the two coordinate vectors and alternate coordinates.

## Current assessment

[Selected decision](#decision-reviewed-chain-classification)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T06:54 |
| status | open |
| reason | The proposed interval comparison tracks multiplicities without separating the lengths in advance. The classification awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three finite conditions, both realizability equivalences, separate lengths, sizes, multiplicities and example. |
| argument | [Argument](#argument) | Equal widths on a summand, both truncations, orthogonality at both parities, positive shifts and explicit pair. |
| dependency | [C1247](Yin_C_A1247_v1.md#decision-reviewed-cyclic-summands) | First branching, duality and choice of a common block coordinate, and the spectral calculation (3)–(4) before using distinct lengths. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Product ring, projected systems, invariant forms and orthogonality estimate, shift and analytic realization. |
| dependency | [C1245](Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Transport on subquotients and direct sums in dimension. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Selfadjoint coordinates through finite order for the example. |

### Decision reviewed-chain-classification

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:00 |
| status | proved |
| reason | Equal widths within each summand force matching multiplicities after truncation. The middle layer tests and the resulting positive shifts give the converse at each length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three finite conditions, both realizability equivalences, separate lengths, sizes, multiplicities and example. |
| argument | [Argument](#argument) | Equal widths on a summand, both truncations, orthogonality at both parities, positive shifts and explicit pair. |
| dependency | [C1247](Yin_C_A1247_v1.md#decision-reviewed-cyclic-summands) | First branching, duality and choice of a common block coordinate, and the spectral calculation (3)–(4) before using distinct lengths. |
| dependency | [C1244](Yin_C_A1244_v1.md#decision-reviewed-positive-layer) | Product ring, projected systems, invariant forms and orthogonality estimate, shift and analytic realization. |
| dependency | [C1245](Yin_C_A1245_v1.md#decision-reviewed-doubled-order) | Transport on subquotients and direct sums in dimension. |
| dependency | [C1213](Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Selfadjoint coordinates through finite order for the example. |
| review | [R1199](../audits/reviews/Yin_R_A1199_v1.md#finding) | The complete classification and example, including the comparison of variable widths, both parity tests and all four dependencies. |
