---
author: Yin
---
# Realizing von Neumann rank by a reduced group algebra projection

<a id="bmm26-u001"></a>
## Theorem B and its scope

In [BMM26, arXiv:2612.29630v1](readme.md#yin), Theorem B (pp. 2–3) applies to every subgroup $H$ of a word-hyperbolic group $G$.
Use the restriction to $H$ of a word length on $G$ for a finite symmetric generating set.
The subgroup may have torsion and need have neither finite generation nor quasiconvexity.

<a id="bmm26-exponential-coefficients"></a>
**Exponential square summability** (§§1.1, 1.3, 8.4).
For $k$ finite and $J'$ any index set, let $B$ be a bounded operator from $\ell^2(H)^k$ to $\ell^2(J'\times H)$ intertwining right translations.
The theorem assumes some $t_0>0$ satisfies
$$
\sum_{i=1}^k\sum_{y\in H} e^{2t_0|y|}\big|(B^*\delta_{j,1})(i,y)\big|^2<\infty
\qquad(j\in J').
$$
The exponent is common to the rows, whose weighted norms may be unbounded.
A single row admitting such a positive exponent is exponentially square-summable.
For scalar left convolution with coefficient function $a$, the adjoint row has coefficients $\overline{a(y^{-1})}$.
Thus the scalar coefficient algebra is
$$
\mathcal E(H)=\bigcup_{t>0}\left\{a:H\to\mathbb C\ \middle|\ \sum_{h\in H}e^{2t|h|}|a(h)|^2<\infty\right\}.
$$
Every finite matrix over $\mathbb C[H]$ satisfies the hypotheses, as does every finite matrix over $\mathcal E(H)$ by the convolution estimate below.

Write $\mathcal N(H)$ for the commutant of right translations and $C_r^*(H)$ for the operator norm closure of the complex group algebra acting by left convolution.
Let $\Pi_N$ denote orthogonal projection onto a closed subspace $N$.
The trace $\tau_k$ sums the $k$ diagonal entries at the identity, with $\tau_k(I)=k$.
The conclusion is that some $n\ge1$, projection $R\in M_n(C_r^*(H))$ and partial isometry $W\in M_{n,k}(\mathcal N(H))$ satisfy
$$
W^*W=I-\Pi_{\ker B},\qquad WW^*=R,\qquad
\tau_n(R)=\operatorname{rk}_H B=k-\tau_k(\Pi_{\ker B}).
$$
The equivalence is in the von Neumann algebra.
It gives no membership assertion for $\Pi_{\ker B}$ in $M_k(C_r^*(H))$.

**Independent inspection.**
At 2026-12-21T21:25 UTC, an agent outside proof development checked the internal arguments of §§2–7 (pp. 5–16) directly against v1, including the auxiliary examples and the entire proof of Theorem B.
The agent formed the findings in isolation without prior assessments or proposer discussions.
The rendered pages confirm the formulas and the closures of ranges that can disappear in text extraction.
The inspection found no gap in those arguments, taking the usual Hilbert space, spectral calculus and operator ideal facts as background.
Section 3 proves the spherical estimate used in the argument.
The separate checks below of §8 (pp. 16–20) take its external theorems as conditional inputs.
This inspection did not check those primary sources, historical attributions, other editions or external errata.

## Trace and geometry in §§2–3

On $\mathcal H_I=\ell^2(I\times G)$ the source uses inner products linear in the second variable and $\rho_x\delta_{i,y}=\delta_{i,yx^{-1}}$.
An equivariant operator $A$ has block $A_{xy^{-1}}$ at positions $x,y$ and $(Av)(x)=(A\rho_xv)(1)$.
Set $|A|_t^2=\sum_g e^{2t|g|}\|A_g\|_{\mathrm{HS}}^2$, using Hilbert–Schmidt norms on the labels alone.
For an equivariant projection $P$ with label set $J$, Parseval gives $|P|_0^2=\tau_J(P)$, where $\tau_J$ sums the identity diagonal over all labels, allowing infinity.
Faithfulness follows because a positive operator of zero trace has square root killing every identity vector and its translates.
In Lemma 2.1 the diagonal expansion of $\tau_k(VU)$ is absolutely summable by Cauchy–Schwarz on each of the finitely many input labels.
Translating the pair of positions $1,g$ to $g^{-1},1$ gives the diagonal sum for $UV$ even with infinitely many intermediate labels.
This justifies both trace transfer under the equivariant polar partial isometry and $\tau_k(XC^*C)=\langle C^*\delta_1,XC^*\delta_1\rangle$ for an equivariant row $C$.

In Lemma 3.1 the left invariant metric is $d_L(x,y)=|x^{-1}y|$.
Write $\delta$ for a hyperbolicity constant in the inequality $(u|w)_o\ge\min((u|z)_o,(z|w)_o)-\delta$, where $(u|w)_o=(d_L(o,u)+d_L(o,w)-d_L(u,w))/2$.
For lengths $n,m,l$ of two factors and their product, the triangle inequalities put $p=\lfloor(n+l-m)/2\rfloor$ between $0$ and $\min(n,l)$ and $q=n-p$ between $0$ and $m$.
The two applications of the Gromov product inequality at each basepoint give distances at most $4\delta$ and $4\delta+2$ between the chosen split points, allowing for rounding at the second basepoint.
For fixed offsets $h,h'$ in the latter ball, the second factor's prescribed split $\alpha\beta$ recovers $t=h'\alpha^{-1}$ and $b'=h^{-1}h'\beta$ in the source's matrices.
This injectivity and the prescribed splits of the first factor and product justify the Hilbert–Schmidt product bound without a factor for the sphere size.
Outputs for distinct $m$ at fixed $l-m$ are orthogonal, and $|l-m|\le n$.
Inversion exchanges convolution orders.
For either convolution order with one factor supported on the sphere $S_n$, the output $\ell^2$ norm is bounded by $C(1+n)$ times the product of the two $\ell^2$ norms.
Pointwise domination by block norms and Cauchy–Schwarz over spheres give (3), with
$$
\|A\|\le C_t |A|_t,\qquad C_t=C\left(\sum_{m\ge0}(1+m)^2 e^{-2tm}\right)^{1/2}
\qquad(t>0).
$$
Restricting the scalar sum to the tail gives uniform norm approximation on the weighted unit ball.

Lemmas 3.2–3.3 use $d_R(x,y)=|xy^{-1}|$ and $(x|y)=(|x|+|y|-d_R(x,y))/2$.
For $e^{a\delta}\le\sqrt2$ and $a>0$, set $r=e^{-a(x|y)}$ off the diagonal and zero on it.
Splitting a chain at the edge crossing half its cost and applying the maximum inequality twice costs at most $e^{2a\delta}\le2$.
Induction therefore puts the chain metric $\sigma$ between $r/2$ and $r$.
Finite word balls give arbitrarily fine nets by geodesic prefixes.
For each center of a finite $1/32$-net, let $E_i,F_i$ consist of points at distances $\le1/32$ and $\ge1/4$, respectively.
The rectangles $E_i\times F_i$ cover all distinct pairs with $(x|y)=0$ since $\sigma(x,y)\ge1/2$ there.
The function $f_i$ of distance rises from zero to one on $[1/16,1/8]$ with slope $16$ and is constant on each side.
For $(E,f)=(E_i,f_i)$ take $Z_0$ at distances $\le3/64$, and for $(E,f)=(F_i,1-f_i)$ take distances $\ge3/16$.
Then $f$ vanishes on $Z_0\supseteq E$.
The $\sigma$-distance from $Z_0$ to $\{f\ne0\}$ and from $E$ to $Z_1=G\setminus Z_0$ is at least $1/64$ in each case.
Thus $B_0=\lceil a^{-1}\log64\rceil$ bounds the Gromov products in (5).
With $g=xz^{-1}$ fixed, $|z|=m$ and $(x|z)\le B_0$, the identity $(g|z^{-1})=m-(x|z)$ bounds the diameter of all candidate inverses by $2B_0+2\delta$.
The resulting multiplicity $N_0=|B_{2B_0+2\delta}|$ also works for fixed $|x|$ by inversion of $g$ and exchange of the pair.

## The variational argument in §4

Work first over $G$ with $N=\ker B$, $Q=I-\Pi_N$ and $d=\tau_k(Q)>0$.
For $d=0$ faithfulness allows $n=1$, $W=R=0$.
Choose $0<t\le t_0$ with $2t\le a$ and $c=\max(1,C_t^2)$.
Write $D_t$ for multiplication by $e^{t|y|}$ on the vectors for which the product is square-summable.
With $J=\{1,\ldots,k\}\times G$, an admissible bounded self-adjoint $M$ on $\mathcal H_k$ kills $N$ and satisfies the bound below for $T_M:\mathcal H_k\to\mathcal H_J$ defined by
$$
(T_M w)(x)=M\rho_x w,\qquad
c|T_M|_t^2=c\sum_{i,y} e^{2t|y|}\|M\delta_{i,y}\|^2\le1.
$$
Inequality (3) makes $T_M$ a contraction, and right invariance of $N$ gives $0\le T_M^*T_M\le Q$.
In Lemma 4.1 self-adjointness bounds both tails of $M$ outside a ball of radius $R$ by $c^{-1/2}e^{-tR}$ in Hilbert–Schmidt norm.
Finite corners and closedness of the constraints yield norm compactness.
Each block of $T_M$ has only $k$ columns, so its continuity and the uniform tail of (3) give norm continuity of $M\mapsto T_M$.
Taking the square root of a convex combination of $M^*M$ and $L^*L$ preserves admissibility and gives the same combination of the Gram operators after summing squared norms over translations.
Consequently their set $\mathcal A$ is compact and convex.

For $X=I-A$, Proposition 4.2 minimizes $\sum_{j=1}^n\tau_k(X^j)/j$ over $A\in\mathcal A$ at each fixed $n$.
Cyclicity and the one-sided derivative toward $I-D$ give
$$
\sum_{j=0}^{n-1}\tau_k(X^j D)\le\tau_k(I-X^n)\le d
\qquad(D\in\mathcal A)
$$
at that minimizer.
Here $X$ is a positive contraction fixing $N$.
Each summand equals $\tau_k(D^{1/2}X^j D^{1/2})\ge0$.
The closed sets satisfying the bound by $d$ for all $D$ are therefore nested in $n$.
Compactness gives one $X$ valid for every $n$, without requiring a common minimizer.
The norm-convergent resolvent series with weights $(1+\varepsilon)^{-j-1}$ gives the equivalent bound $\tau_k((A+\varepsilon I)^{-1}D)\le d$ for all $\varepsilon>0$.
For the reverse implication retain a finite partial sum before taking $\varepsilon\downarrow0$.

For $0\ne u\in N^\perp\cap\operatorname{Dom}D_t$, the row with identity functional $Lw=\langle u,w\rangle/(\sqrt c\|D_tu\|)$ yields an allowed test through $M_u=(L^*L)^{1/2}$.
Its weighted squared column sum is exactly $1/c$, and $\|M_uw\|=|Lw|$ makes the test Gram operator that of the equivariant row.
Lemma 2.1 and the resolvent bound yield $\langle u,(A+\varepsilon I)^{-1}u\rangle\le dc\|D_tu\|^2$.
For $T=T_M$ realizing the chosen $A$, Cauchy–Schwarz with the inverse and direct square roots of $A+\varepsilon I$ gives
$$
|\langle u,w\rangle|^2\le dc\|D_tu\|^2\big(\|Tw\|^2+\varepsilon\|w\|^2\big).
$$
Letting $\varepsilon\downarrow0$ gives a bounded functional on $\operatorname{ran}T$ with unique representing vector $v\in\overline{\operatorname{ran}T}$, so $T^*v=u$ and $\|v\|^2\le dc\|D_tu\|^2$.
The zero vector satisfies the same conclusion.
All $B^*\delta_{j,g}$ lie in this domain since translation costs a factor at most $e^{t|g|}$ in weighted norm.
Their closed span is $N^\perp$, proving $\ker T=N$.
For $P=\Pi_{\overline{\operatorname{ran}T}}$, Corollary 4.4 now gives $|P|_0^2=d$ and
$$
\|P\xi\|^2\le dc\|D_tT^*\xi\|^2
\qquad(T^*\xi\in\operatorname{Dom}D_t).
$$

In Remark 4.5 the normalized orbit sums for $1-\lambda(g)$ with $g$ of infinite order have image norm $\sqrt{2/m}$ although the kernel is zero.
Equality in Cauchy–Schwarz for $u=\delta_1$ forces $v=cT\delta_1$ and hence $T^*T=c^{-1}I$ by equivariance.
In Proposition 4.6, writing $S=A+\varepsilon I$, $F=D+\varepsilon I$, the resolvent identity gives
$$
\frac{\tau_k((D-A)^2)}{(1+\varepsilon)^2}
\le \|S^{-1/2}(D-A)F^{-1/2}\|_{2,\tau}^2
=\tau_k((S^{-1}-F^{-1})(D-A)).
$$
The last expression is at most $d-\tau_k(S^{-1}A)+\tau_k(F^{-1}(A-D))$.
Strong convergence of $S^{-1}A$ to $Q$ gives uniqueness whenever $\limsup_{\varepsilon\downarrow0}\tau_k(F^{-1}(A-D))\le0$.
For a second solution the same kernel argument gives $\tau_k(F^{-1}D)\to d$, while $\tau_k(F^{-1}A)\le d$.
Only existence is needed later.

## Localization and polynomial moments in §§5–6

For either orientation $(E,f)=(E_i,f_i)$ or $(F_i,1-f_i)$ put $v(m)=(1+\min(m,L))^p$ with $p,L\ge0$ finite.
Let $V$ multiply by $v(|x|)$ and set $Z^2=\sum_g v(|g|)^2\|P_g\|_{\mathrm{HS}}^2$.
The weight is submultiplicative and $Z^2\le(1+L)^{2p}d$.
Independently truncate $D_t$ to the radius $R$ ball, writing $D_{t,R}$.
With $U_R=(fT-Tf)D_{t,R}$, the identities $PT=T$ and $\chi_E f=0$ give equation (11),
$$
W_R=V\chi_E P fT D_{t,R}=V\chi_E(PU_R-U_R).
$$

For $Q_m^i=\chi_{S_m\cap Z_i}$ the two parts of the sum over the intermediate position $z$ require different norms.

* On $Z_0$, a nonzero block of $U_R$ implies $|y|\le|zy^{-1}|-m+2B_0$.
  Counting pairs with $|z|=m$ gives $\|Q_m^0U_R\|_{\mathrm{HS}}\le\alpha e^{-tm}|T|_t$ with $\alpha=\sqrt{N_0}e^{2tB_0}$.
  Right convolution by the sphere-supported input norms against $v(|g|)\|P_g\|_{\mathrm{HS}}$ gives $\|VPQ_m^0\|\le C(1+m)v(m)Z$.
* On $Z_1$ and $x\in E$, one has $|x|\le|xz^{-1}|-m+2B_0$.
  Counting gives $\|V\chi_E P Q_m^1\|_{\mathrm{HS}}\le\beta_p Z$ with $\beta_p=\sqrt{N_0}(1+2B_0)^p$.
  The ramp estimate and $2t\le a$ give $|f(z)-f(y)|e^{t|y|}\le16e^{-tm}e^{t|zy^{-1}|}$.
  In the dual pairing the scalar majorant at $y$ is a convolution of $b^\vee(g)=e^{t|g|}\|T_{g^{-1}}\|_{\mathrm{HS}}$ with the sphere-supported test norms on the right.
  Thus $\|Q_m^1U_R\|\le16C(1+m)e^{-tm}|T|_t$ even though only $b^\vee\in\ell^2(G)$ is known.

With $H_q=\sum_{m\ge0}(1+m)^qe^{-tm}$ these products sum absolutely in Hilbert–Schmidt norm and represent the required operator by strong summation of the $Q_m^i$.
The direct term uses $E\subset Z_0$.
Equations (12)–(16) consequently give
$$
\|W_R\|_{\mathrm{HS}}\le|T|_t(A_p+B_p Z),\qquad
A_p=\alpha H_p,\qquad B_p=C(\alpha H_{p+1}+16\beta_pH_1).
$$
The squared row norms are $v(|x|)^2\|D_{t,R}T^*fP\delta_{j,x}\|^2$ for $x\in E$.
Monotone convergence in $R$ proves the domain condition for each row before applying (9).
Since $c|T|_t^2\le1$, this yields $\|V\chi_E P fP\|_{\mathrm{HS}}\le\sqrt d(A_p+B_p Z)$ with constants independent of $R,L$ and the orientation.

In Lemma 6.1 splitting $P^2$ with $f_i$ and $1-f_i$ and taking the adjoint of the second term controls the two endpoint weights separately.
Using their minimum and $\|u+w\|^2\le2(\|u\|^2+\|w\|^2)$ gives the factor $4s$ in (17) for $s$ rectangles.
If $M_p=\sum_g(1+|g|)^{2p}\|P_g\|_{\mathrm{HS}}^2$ is finite, then $Z^2\le M_p$ and monotone convergence removes $L$.
For each $g$ of length $m\ge6$, cut a fixed geodesic spelling $g=uw$ at all integer suffix lengths $m/3\le|w|\le 2m/3$.
This gives at least $m/6$ pairs $(u,w^{-1})$ of Gromov product zero.
The pair recovers $g$ and the cut length, and its weight squared is at least $3^{-2p}(1+m)^{2p}$.
Hence $M_{p+1/2}<\infty$.
Starting from $M_0=d$ gives every polynomial moment.
Already $M_2$ bounds the sum of sphere operator norms by $C(\sum_m(1+m)^{-2})^{1/2}\sqrt{M_2}$.
Each sphere is finite with compact label blocks, so the norm limit is $P\in\mathcal K(\ell^2(J))\otimes_{\min}C_r^*(G)$ by its matrix entries.
In Remark 6.4 the $4n$-edge detour in $\mathbb Z^2$ forces variation at most $64ne^{-a(n-1/2)}$, and $n+1$ pairs of length $n$ yield the same difference $(n,n)$ and zero Gromov product.
These examples identify the two geometric estimates that fail there.

## Passage to subgroups in §7

On each right coset $Ha$, transport $B$ by $\delta_h\mapsto\delta_{ha}$.
Equivariance makes the copy independent of the representative and the direct sum $\widehat B$ equivariant over $G$.
Its identity rows extend those of $B$ by zero, and its kernel projection restricts on $H$ to $\Pi_{\ker B}$, so the rank is unchanged.

With $N=\ker\widehat B$, let $\mathsf E(S)=\sum_C\chi_C S\chi_C$ over the right cosets.
This strong sum is contractive and preserves equivariance.
For $D=T_{M_0}^*T_{M_0}$, the choice $M=\mathsf E(M_0^*M_0)^{1/2}$ preserves column norms and kills $N$ since each $\chi_C$ preserves it.
The identity $\chi_C\rho_x=\rho_x\chi_{Cx}$ permutes cosets at each position, giving $T_M^*T_M=\mathsf E(D)$ by polarization.
Proposition 4.2 applies to the compact convex image $\mathsf E(\mathcal A)$.
Its selected $X$ commutes with $\chi_H$, so $\tau_k(X^jD)=\tau_k(X^j\mathsf E(D))$.
Thus Lemma 7.2 retains the variational bound for every test, including the rows spanning several cosets.

At output label $(i,a)$ a nonzero coefficient of $T_g$ requires $g^{-1}\in Ha$, equivalently $ag\in H$.
Applying $\lambda(a)$ on this label defines a unitary $U$ for which $UT$ preserves the coset decomposition.
Each coset subspace therefore reduces $UPU^*$.
Conjugation replaces $g$ by $agb^{-1}$ in a matrix entry with labels $(i,a),(j,b)$, preserving the tensor product algebra by finite matrix approximation.
This argument needs no uniform length bound on the shifts.
The restriction $P_H$ at the identity coset has trace $d$ by constancy of each diagonal in group position.
Compression discards the terms outside $H$ in finite approximants, giving $P_H\in\mathcal K(\ell^2(J))\otimes_{\min}C_r^*(H)$.
The restriction of $UT$ to the identity coset has kernel $\ker B$ and $P_H$ projects onto the closure of its range.

In Lemma 7.1 a nonzero projection $P_H$ admits a finite coordinate inclusion $L$ with $\|(I-LL^*)P_H\|<1$.
Then $A=P_HLL^*P_H$ is invertible in the corner with unit $P_H$.
The partial isometry $V=L^*P_H A^{-1/2}$ satisfies $V^*V=P_H$ and $VV^*\in M_n(C_r^*(H))$.
Composing with the polar partial isometry of the restriction gives $W$ and Lemma 2.1 gives its trace identity.

Example 7.3 checks why the shift matters for $3\mathbb Z\le\mathbb Z$.
The two minimizing lengths $m,m+1$ for $m=3q+1$ yield the same minimum weight $w_*$ in the two orders.
The source's choice $\gamma=(2cw_*)^{-1/2}$ realizes $A=2\gamma^2 Q$.
The bound $\tau_2(D)\le2\gamma^2$ for every admissible Gram operator verifies the resolvent test since $D=QDQ$ and $d=1$.
Compression before the shift kills both off-diagonal translations by one step, leaving $I_2/2$ on the active two-dimensional label space tensored with $\ell^2(H)$.
Choosing just the line $\mathbb C u_{x_0}$ with scale $\sqrt{2}\gamma$ gives the same Gram operator and preserves cosets directly.
For the two-dimensional choice, shifting gives eight entries of size $1/4$ at length zero and eight at length $2m+1$.
This checks the two moments $(1+2^{2p})/2$ before and $(1+(2m+2)^{2p})/2$ after the shift.

<a id="bmm26-section-8"></a>
## Consequences and external inputs in §8

**Torsion-free subgroups (§8.1).**
Theorem A uses surjectivity of reduced assembly for $H$ from [MY02, Theorem 20] in the paper's notation.
It also needs the pairing $\tau_*\mu_H(x)=\operatorname{index}(x)\in\mathbb Z$ on all of $K_0(BH)$, taken as a direct limit over finite subcomplexes.
The source cites [Ati76, Theorem (3.8)], [LR05, diagram (2.8) and Consequence 38] and [Sch01, arXiv p. 2] for this interface.
Under these inputs every matrix projection over $C_r^*(H)$ has integral trace, so $\dim_{\mathcal N(H)}\ker B\in\{0,\ldots,k\}$ for every $B$ satisfying Theorem B's hypotheses.
A nonzero scalar convolution from $\mathbb C[H]$, or more generally from $\mathcal E(H)$ as in §8.4, has positive rank at most one, hence is injective by integrality and faithfulness.
A proposed zero product of nonzero group ring elements over a characteristic-zero field would persist under an embedding of the finitely generated coefficient field into $\mathbb C$.
Corollary A.1 invokes [Lin98, Lemma 12.3] on all square matrices over $\mathbb C[H]$ to deduce that the division closure in the affiliated ring $\mathcal U(H)$ is a skew field.

**Denominators (§8.2).**
Write $d_L$ for the least common multiple of orders of finite subgroups of $L$.
Its finiteness for $G$ is attributed in §1.3 to [MS02, Corollary 8], and $d_H$ divides $d_G$.
For $L=G,H$, assembly surjectivity and [Lüc02, Theorem 0.3] are used to put the trace image of $K_0(C_r^*(L))$ in $\mathbb Z[1/d_L]$.
For $G$, [MS02, Theorem 1] supplies a finite proper classifying model.
Given the equivariant cell computation by suspension and induction, each relative group is zero or a finite stabilizer's complex representation ring.
Exact sequences therefore give finite generation of equivariant $K$-homology and hence of the rational trace image.
A common denominator $N_G$ for its generators works for every subgroup because the right coset decomposition gives a trace-preserving inclusion of reduced algebras.
Corollary B.1 bounds both rank and kernel dimension by membership in
$$
N_G^{-1}\mathbb Z\cap\mathbb Z[1/d_H].
$$
The second factor restricts primes only.
For general $H$ this reasoning does not yield the sharper $d_H^{-1}\mathbb Z$.

<a id="bmm26-extended-division-closure"></a>
**Extended division closure (§§8.1–8.2).**
The division closure is the smallest subring of $\mathcal U(H)$ containing $\mathbb C[H]$ and closed under inversion of its elements invertible in $\mathcal U(H)$.
For the extended closure also require inclusion of each central idempotent $e$ of $\mathcal U(H)$ whenever an element $x$ of the subring satisfies $x\mathcal U(H)=e\mathcal U(H)$.
For $B\in M_n(\mathbb C[H])$ and $p=\Pi_{\overline{\operatorname{ran}B}}$, the affiliated pseudoinverse of $B$ gives $B\mathcal U(H)^n=p\mathcal U(H)^n$.
Using the dimension identity $\dim_{\mathcal N(H)}p\mathcal U(H)^n=\tau_n(p)$, the same $N_G$ clears these dimensions for every $n$.
Corollary B.2 then invokes [LS12, Theorem 2.7] for semisimple Artinian extended division closure.

**Row selection (§8.3).**
Given Corollary B.1, even an arbitrary family of bounded exponentially square-summable rows with individual exponents admits a finite subfamily with the same common kernel $N$.
Every finite subfamily has a common exponent.
Each strict kernel drop has dimension at least $1/N_G$ and at most one by polar decomposition of the new row restricted to the old kernel.
The total drop is bounded by $r=k-\dim_{\mathcal N(H)}N$, so at most $N_G r$ rows suffice, including the empty choice for $r=0$.
In the torsion-free case each drop equals one, so $r$ rows are necessary and sufficient and any such selection has dense image by faithfulness.
When $r>0$, applying this argument to the adjoint, whose finite rows retain exponential decay under inversion, selects $r$ columns giving an injective square matrix with dense image.

**Coefficient algebra and sharpness (§8.4).**
Equation (3) after zero extension bounds convolution on $H$.
For two coefficients in $\mathcal E(H)$ with common exponent $t$, weighting their absolute values at $0<u<t$ leaves exponent $t-u$ for the first factor and an $\ell^2$ second factor.
Subadditivity then proves closure under convolution.
Proposition 8.1 identifies ranks over $\mathcal E(H)$ with finite matrix projection traces over $C_r^*(H)$, allowing all sizes.
For the reverse inclusion approximate a projection by a self-adjoint group ring matrix $b$ within $1/8$.
The segment stays gapped at $1/2$, so the upper spectral projection of $b$ retains the trace.
For $a=2b-I$ and $D=I-a^2$, one has $\|D\|<9/16$.
The binomial expansion of $(I+a(I-D)^{-1/2})/2$ converges in $|\cdot|_t$ for $e^{2tR}\|D\|<1$ since $aD^j$ has radius at most $(2j+1)R$ and $|aD^j|_0\le\sqrt n\|a\|\|D\|^j$ for support radius $R\ge1$ of $a$.
Equation (3) identifies the limit with the projection.

Remark 8.2 gives an explicit rank $1/2$ counterexample to replacing exponential decay by all stretched exponential bounds on $\mathbb Z$.
Consider the sum of independent uniform variables on $[-a_j,a_j]$, where $a_j=c_0/(j\log^2(j+1))$ and $\sum_j a_j=\pi/2$.
For sufficiently small $c_2>0$ the first $\lfloor c_2|n|/\log^2(2+|n|)\rfloor$ Fourier factors have modulus at most $1/2$ because $|n|a_j\ge2$ in that range.
This yields a smooth density $\varphi$ satisfying $\sum_n e^{2t|n|^\alpha}|\widehat\varphi(n)|^2<\infty$ for every $0<\alpha<1$ and $t>0$.
The density of any finite sum of at least two of these variables is continuous and positive in the interior of its support, and at any interior point of the semicircle one can make the remaining tail smaller than the distance to the finite convolution's boundary.
The density thus has support projection of trace $1/2$, whereas continuous matrix projections on the circle have constant integer rank.
The coset and length arguments preserve the example on an infinite cyclic subgroup of any nontrivial torsion-free $H$ in scope.
