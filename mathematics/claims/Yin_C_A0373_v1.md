---
author: Yin
---

# Rational recovery from actual finite cyclic-coset tensor legs

## Statement

Let \(G\) be a discrete group with an infinite cyclic subgroup \(H=\langle h\rangle\).
Put
\[
 R=\mathbb CG,\quad \Lambda=\mathbb CH=\mathbb C[h^{\pm1}],
 \quad U=U_G,\quad U_H=L^0(\mathcal N(H)),\quad B=\mathbb C(h).
\]
The cyclic rational field \(B\) embeds in \(U_H\), and every nonzero element of \(B\) is an actual affiliated unit.
No torsion-freeness assumption on all of \(G\), scalar injectivity of \(R\), or flatness of \(U\) over \(R\) is required.

Define the finite-expression subspaces of the affiliated ring
\[
 \begin{split}
 \widetilde X&=\left\{\sum_{\nu=1}^k f_\nu g_\nu:
                f_\nu\in U_H,\ g_\nu\in G,\ k<\infty\right\},\\
 \widetilde Y&=\left\{\sum_{\nu=1}^k g_\nu f_\nu:
                f_\nu\in U_H,\ g_\nu\in G,\ k<\infty\right\},\\
 X_{\mathrm{rat}}^{\,0}&=\left\{\sum_{\nu=1}^k b_\nu g_\nu:
                b_\nu\in B,\ g_\nu\in G,\ k<\infty\right\},\\
 Y_{\mathrm{rat}}^{\,0}&=\left\{\sum_{\nu=1}^k g_\nu b_\nu:
                b_\nu\in B,\ g_\nu\in G,\ k<\infty\right\}.
 \end{split}                                                \tag{1}
\]
The expressions are algebraic, not limits.
For unbounded affiliated elements, “finite coset legs” below means exactly the expressions in (1), rather than an unqualified Fourier support assertion.

Suppose that an actual identity
\[
 u\otimes_{\mathbb C}1-1\otimes_{\mathbb C}u
    =\sum_{j=1}^N
        \left(l_jg_j\otimes_{\mathbb C}r_j
                    -l_j\otimes_{\mathbb C}g_jr_j\right)    \tag{2}
\]
holds in \(U\otimes_{\mathbb C}U\), with
\[
             l_j\in\widetilde X,\qquad
             r_j\in\widetilde Y,\qquad g_j\in G,
                         \qquad N<\infty.
\]
This condition concerns every tensor leg, including terms labelled inside \(H\).
Then
\[
               u\in X_{\mathrm{rat}}^{\,0}
                        \cap Y_{\mathrm{rat}}^{\,0}
                        \subseteq D_G.                    \tag{3}
\]
There is no bound on \(N\).

For square-integrable legs, let
\[
 H_2=\ell^2(H),\qquad B_2=H_2\cap B,
 \quad X=H_2\otimes_\Lambda R,\qquad
 Y=R\otimes_\Lambda H_2
\]
with the actual embeddings proved below.
If every \(l_j\in X\) and every \(r_j\in Y\), then the coefficients in both rational coset expressions in (3) belong to \(B_2\).
In particular \(u\) is bounded.

The hypothesis in (2) is imposed after restoring the outer denominators of the finite-rank equation.
It is not automatic from finite-coset legs of the original bounded finite-rank operators.
Actual cyclic outer denominators do preserve the enlarged spaces in (1); a concrete positive group-ring denominator below shows the failure for arbitrary outer denominators, even when their inverses are bounded.

## Argument

### The induced modules embed in the actual affiliated ring

Choose representatives of the right cosets \(H\backslash G\).
Then
\[
                         R=\bigoplus_{Hg}\Lambda g
\]
as a left \(\Lambda\)-module.
Consequently \(U_H\otimes_\Lambda R\) is the algebraic direct sum of one copy of \(U_H\) for each right coset.
The map
\[
        U_H\otimes_\Lambda R\longrightarrow U,\qquad
                         f\otimes r\longmapsto fr          \tag{4}
\]
is balanced and right \(R\)-linear.
It is injective, including for unbounded coefficients.

To see this, suppose \(\sum_{\nu=1}^k f_\nu g_\nu=0\) in \(U\), with distinct right cosets \(Hg_\nu\).
In the commutative affiliated algebra \(U_H\), choose
\[
               q=\left(1+\sum_{\nu=1}^k|f_\nu|^2\right)^{-1/2}.
\]
This is bounded and nonzero almost everywhere, hence an affiliated unit.
Each \(qf_\nu\) is bounded, in particular in \(\ell^2(H)\).
Left multiplication of the putative relation by \(q\) gives
\[
                         \sum_\nu(qf_\nu)g_\nu=0.
\]
These are orthogonal \(L^2(G)\) vectors on the distinct right cosets.
The canonical \(L^2(G)\)-to-affiliated inclusion is injective, so each \(qf_\nu=0\), and then each \(f_\nu=0\).
The affiliated operations and the \(L^2\) realization use the retained [finite-trace foundations](../audits/literature/MSY23/Yin_U004.md#ambient-algebra-domains-and-foundational-inputs).
The cutoff is chosen for this finite list only; no common cutoff for all of \(\widetilde X\) is claimed.
Thus (4) identifies its domain with \(\widetilde X\).

The mirror argument uses left cosets, the right \(\Lambda\)-module decomposition
\[
                         R=\bigoplus_{gH}g\Lambda,
\]
and a common cutoff on the right.
It gives
\[
       R\otimes_\Lambda U_H\longrightarrow U,\qquad
                         r\otimes f\longmapsto rf
                \quad\cong\quad\widetilde Y               \tag{5}
\]
as an injective left \(R\)-module map.
No normality of \(H\) is used.
The same decompositions identify \(B\otimes_\Lambda R\) and \(R\otimes_\Lambda B\) with the two rational subspaces in (1).
Both lie in \(D_G\), since \(B\subset D_G\), group elements belong to \(D_G\), and the sums are finite.

The square-integrable-coefficient versions of (4)--(5) are the induced-module identifications in [C370](../claims/Yin_C_A0370_v1.md#the-induced-modules-are-the-stated-subspaces).
The argument here explicitly checks the extra unbounded embedding and does not use C370's vertex intersection theorem.

### The quotient is flat on the needed side

The field \(B\) is the localization of the commutative domain \(\Lambda\) at its nonzero elements.
Every nonzero element of \(B\) acts invertibly on \(U_H\), so
\[
                              V=U_H/B
\]
is a vector space over \(B\), on either side.
In particular it is flat over \(\Lambda\).
Here is the algebra needed for that assertion.
Choose a \(B\)-basis of \(V\); as a \(\Lambda\)-module it is a direct sum of copies of \(B\).
Localization preserves an injection of \(\Lambda\)-modules: a localized element \(m/s\) becomes zero precisely when some nonzero \(t\in\Lambda\) kills \(m\), and an injective map reflects that equality.
Thus \(B\) is flat over \(\Lambda\); direct sums preserve injectivity of tensor maps.
This proves the required flatness of \(V\) without any assumption about the full group Hilbert module.

Because \(R\) is free as a left \(\Lambda\)-module, tensoring
\[
                  0\longrightarrow B\longrightarrow U_H
                         \longrightarrow V\longrightarrow0
\]
with \(R\) gives
\[
       N:=\widetilde X/X_{\mathrm{rat}}^{\,0}
                                  \cong V\otimes_\Lambda R. \tag{6}
\]
The quotient is a right \(R\)-module.
For every left \(R\)-module \(W\), associativity gives
\[
                N\otimes_R W\cong V\otimes_\Lambda W.
\]
Restriction of an injective map of left \(R\)-modules to \(\Lambda\) remains injective, and the last tensor product preserves it.
Therefore \(N\) is flat as a right \(R\)-module.
The mirror quotient
\[
                N_{\mathrm{left}}
                  :=\widetilde Y/Y_{\mathrm{rat}}^{\,0}
                         \cong R\otimes_\Lambda V          \tag{7}
\]
is flat as a left \(R\)-module.
The sides in (6)--(7) are essential.

The map
\[
                           R\longrightarrow\widetilde Y,
                             \qquad r\longmapsto r
\]
is an injective left \(R\)-module map.
It is also the tensor of \(\Lambda\hookrightarrow U_H\) with the right-free \(\Lambda\)-module \(R\).
Flatness of \(N\) consequently gives the injection
\[
           N=N\otimes_R R\longrightarrow N\otimes_R\widetilde Y,
                           \qquad n\longmapsto n\otimes1.  \tag{8}
\]
Similarly, the injective right \(R\)-module map \(R\hookrightarrow\widetilde X\) and the left flatness in (7) give
\[
       N_{\mathrm{left}}\longrightarrow
                   \widetilde X\otimes_R N_{\mathrm{left}},
                           \qquad n\longmapsto1\otimes n.  \tag{9}
\]

### First use the complex tensor product, then impose balancing

The right \(R\)-invariance of \(\widetilde X\) and the left \(R\)-invariance of \(\widetilde Y\) put the right side of (2) in
\(\widetilde X\otimes_{\mathbb C}\widetilde Y\).
This tensor product embeds in \(U\otimes_{\mathbb C}U\), since these are inclusions of complex vector spaces.
It follows first that \(u\in\widetilde X\cap\widetilde Y\).
Indeed, applying the quotient \(U\to U/\widetilde X\) on the first factor of (2) gives
\[
                         [u]\otimes_{\mathbb C}1=0,
\]
because \(1\in\widetilde X\).
A tensor with the nonzero vector \(1\) vanishes over \(\mathbb C\) only when \([u]=0\).
Applying \(U\to U/\widetilde Y\) on the second factor proves the other inclusion.
This argument also covers scalar \(u\).

Thus both sides of (2) are now an equality in the embedded complex tensor product
\(\widetilde X\otimes_{\mathbb C}\widetilde Y\).
Take the quotient of its first factor by \(X_{\mathrm{rat}}^{\,0}\), and then pass to the balanced tensor product over \(R\).
Every summand on the right becomes
\[
                 [l_j]g_j\otimes_Rr_j
                       -[l_j]\otimes_Rg_jr_j=0.
\]
Since \(1\in X_{\mathrm{rat}}^{\,0}\), the left side becomes
\[
                           [u]\otimes_R1=0
                       \quad\hbox{in }N\otimes_R\widetilde Y.
\]
Injection (8) gives \([u]=0\), so \(u\in X_{\mathrm{rat}}^{\,0}\).
The second-factor quotient and (9) similarly give \(u\in Y_{\mathrm{rat}}^{\,0}\).
This proves (3).

There is no map asserted from all of \(U\otimes_{\mathbb C}U\) into these smaller balanced tensor products.
The first complex-vector-space argument is what places \(u\) and the entire identity in the domains of the required quotient maps.
Nor is multiplication \(U\otimes_R U\to U\) used as an injective map.

### The square-integrable specialization and the original saturation test

Let \(X,Y\subset L^2(G)\) consist respectively of vectors supported on finitely many right and left \(H\)-cosets.
The induced-module proof identifies them with \(H_2\otimes_\Lambda R\) and \(R\otimes_\Lambda H_2\), as in C370.
Moreover
\[
                  \widetilde X\cap L^2(G)=X,\qquad
                  \widetilde Y\cap L^2(G)=Y.               \tag{10}
\]
For example, write \(x=\sum f_\nu g_\nu\in\widetilde X\cap L^2(G)\) and use the cutoff \(q\) from (4).
Each right-coset projection commutes with left multiplication by \(q\), which preserves that coset and is injective there.
The vector \(qx\) has support in only the displayed finite cosets, so the same is true of \(x\).
Its actual coset coefficients belong to \(H_2\), and the injectivity of (4) identifies them with the original \(f_\nu\).
The left-coset proof is the mirror argument.

If all legs of (2) are in \(X,Y\), the complex tensor argument already gives \(u\in X\cap Y\).
Its rational expressions from (3) then have coefficients in
\(B_2=B\cap H_2\), by their unique coset decompositions.
A rational function in \(B_2\) has no nonremovable pole on the unit circle: a pole of positive integer order gives a non-square-integrable local singularity.
After removing cancellations it is continuous and bounded on the circle.
Thus every coefficient in the finite rational coset expression is bounded, and \(u\in\mathcal N(G)\).

The quotient proposed in the initial \(L^2\) probe is also torsion-free:
\[
                              H_2/B_2.
\]
If \(0\ne p\in\Lambda\) and \(pf\in B_2\) for \(f\in H_2\), then the actual cyclic inverse gives \(f=p^{-1}(pf)\in B\), hence \(f\in B_2\).
This proves saturation, without assuming that multiplication by \(p^{-1}\) preserves arbitrary \(L^2\) vectors.
Over the principal ideal domain \(\Lambda\), the torsion-free quotient is flat by the finite-free-submodule argument retained in [C370](../claims/Yin_C_A0370_v1.md#flatness-uses-the-cyclic-edge).
It therefore also supports the original direct quotient proof.
The unbounded proof above avoids needing that \(L^2\) flatness step: its quotient is already a vector space over the localization field.

### Which original denominator transformations preserve the condition

For the original finite-rank equation, choose a decomposition
\[
                 T_j=-\sum_k\Theta(x_{jk}\otimes y_{jk}),
                         \qquad x_{jk},y_{jk}\in L^2(G),
\]
where \(\Theta(x\otimes y)\xi=x\tau(y\xi)\).
The sign convention and tensor identification are those of [C131](../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank).
For fractions with bounded entries \(u=s^{-1}a=bt^{-1}\), restoring the actual affiliated inverses gives exactly the tensor legs
\[
                    l_{jk}=s^{-1}x_{jk},\qquad
                    r_{jk}=y_{jk}t^{-1}.                  \tag{11}
\]
They are affiliated products and need not be square-integrable.
The condition for (3) is membership of these products in \(\widetilde X,\widetilde Y\), not merely membership of \(x_{jk},y_{jk}\) in \(X,Y\).

There is a useful sufficient preservation statement.
If the original legs satisfy \(x_{jk}\in X,\ y_{jk}\in Y\), and the actual outer denominators \(s,t\) belong to \(\mathcal N(H)\) and are affiliated units, then
\[
                  s^{-1}\widetilde X\subseteq\widetilde X,
                 \qquad\widetilde Yt^{-1}\subseteq\widetilde Y.
\]
Indeed their inverses are in \(U_H\), and they multiply the cyclic coefficients on the indicated outer sides of (1).
No bounded-inverse or further \(L^2\) assumption is needed.
Therefore these actual original witnesses recover \(u\in D_G\) at arbitrary finite rank.
This statement still requires the specified cyclic denominators and every finite-coset primitive leg.

More generally one may verify the memberships in (11) directly for a specified witness.
The module properties established above only supply arbitrary right \(R\)-multiplication on \(\widetilde X\) and left \(R\)-multiplication on \(\widetilde Y\).
The operations in (11) occur on the opposite outer sides, so those module properties alone do not justify them.

### A positive, boundedly invertible denominator that destroys the condition

Take the actual regular representation of
\[
                    G=\mathbb Z^2=\langle h,x\rangle,
                         \qquad H=\langle h\rangle,
\]
and set
\[
 u=(2-x)^{-1},\qquad
 s=t=\frac{5-2x-2x^{-1}}9,\qquad
 a=b=\frac{2-x^{-1}}9.                                   \tag{12}
\]
Then \(s=t=(2-x)^*(2-x)/9\) is a positive contraction with
\[
                           \frac19\le s\le1.
\]
Its inverse is bounded, and \(su=ut=a=b\).
All four original fraction entries are in \(\mathbb CG\).
Let
\[
                       T_x=-\Theta(a\otimes a),\qquad T_h=0.
\]
This is a rank-one finite-rank witness with both legs in the group ring, hence in \(X,Y\).
The identity \(ax=2a-s\) gives
\[
 \Psi_x(a,a)=ax\otimes a-a\otimes xa
                         =a\otimes s-s\otimes a.
\]
Therefore
\[
                   [\rho_x,T_x]=sP_e a-aP_e s,
\]
which is exactly the original equation for (12).

Restoring the denominators gives
\[
                           s^{-1}a=at^{-1}=u
\]
on both tensor legs.
But the norm-convergent expansion
\[
                       u=\sum_{k=0}^{\infty}2^{-k-1}x^k   \tag{13}
\]
has nonzero components in infinitely many distinct right and left \(H\)-cosets.
Hence \(u\notin X\cup Y\).
Since \(u\) is bounded, (10) also gives
\[
                       u\notin\widetilde X\cup\widetilde Y.
\]
Equivalently, any nonzero bounded cyclic cutoff \(q\in\mathcal N(H)\) leaves the nonzero coset components \(2^{-k-1}q x^k\) for all \(k\); it cannot turn (13) into a finite expression.

Thus original group-ring legs, finite-coset fraction entries, a positive common contraction denominator, and even a uniform bounded inverse do not imply the needed normalized finite-coset condition.
This is an exact obstruction to importing that condition through arbitrary denominator transformations, not an issue of approximation accuracy.
For this fixed \(H\), there cannot be any other normalized identity (2) with all legs in \(\widetilde X,\widetilde Y\): the first complex tensor step would already imply \(u\in\widetilde X\cap\widetilde Y\), contrary to (13).
The element \(u\) is explicitly rational, so none of this is a counterexample to rationality or to A0003.

### What this mechanism establishes

The quotient argument gives an arbitrary-rank recovery theorem for actual finite cyclic-coset tensor legs, and a direct original-witness criterion when the outer denominators are cyclic.
The rational coset expressions in (3) are stronger conclusions than abstract membership in \(D_G\).
The proof remains inside the actual affiliated ring and uses induced flat quotients, not an assertion that the whole Hilbert or affiliated module is flat over the group ring.

The unresolved step toward unrestricted A0003 is producing a certificate with the required restored legs, or replacing these induced modules by a larger controlled class that remains suitable for the quotient argument.
The example (12)--(13) shows that one cannot obtain such a certificate for every rational element while keeping the chosen cyclic subgroup fixed.
Thus this exact finite-coset condition cannot simply become a necessary universal rationality criterion at that fixed \(H\).
No extension to arbitrary original finite-rank witnesses, and no completion of the full deletion Task, is claimed.

The embeddings, saturation, module sides, tensor quotients, cyclic-denominator preservation and explicit obstruction have been checked in this development context.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:49 |
| status | open |
| reason | The arbitrary-rank finite-coset recovery, affiliated embeddings and explicit denominator boundary await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rational recovery from all actual finite cyclic-coset tensor legs, the square-integrable refinement and the exact original-denominator scope. |
| argument | [Argument](#argument) | Whole unbounded embedding, induced flat quotient, complex and balanced tensor steps, cyclic preservation and positive-denominator obstruction. |

### Decision reviewed-finite-coset-recovery

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:05 |
| status | proved |
| reason | Independent review verifies the actual unbounded embeddings, flat induced quotients and arbitrary-finite-rank recovery with its exact denominator obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Entire two-sided rational recovery, square-integrable refinement, cyclic-denominator preservation and positive-denominator control. |
| argument | [Argument](#argument) | Whole embeddings, module quotients, tensor maps, saturation and original-witness argument with its retained limits. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0273_v1.md#two-sided-finite-coset-recovery) | Complete statement and argument, all source interfaces and every stated example/control at the actual discrete-group scope. |

## Current assessment

[Selected decision](#decision-reviewed-finite-coset-recovery)
