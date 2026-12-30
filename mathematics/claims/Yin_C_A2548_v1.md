---
author: Yin
---

# A test by translates at zero and uniform separation on wreath products

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) an investigating agent proposed computing the cost of the slow scales using many translates of one column.
That investigation gave the sufficient condition (1) below and excluded one range of its exponent on a wreath product by the known decay of the trace.
I checked the condition and computed a uniform separation on the same example.
It excludes every exponent of the proposed test there if no exceptional scales are allowed.

## Statement

For the omitted-zero logarithm use the sufficient condition below with regular trace summed on matrix diagonals.
It concerns the lines of the normalized columns of the square root of the resolvent with the kernel removed.
On a wreath product with torsion-free abelian lamps, every nonidentity translate of the line of \(R_t^{1/2}\delta_e\) in (3) stays a uniform distance from this line, even at unbounded word length.
The estimate in (4) holds at **every** positive regularization and has a constant depending only on the indicated coefficient bound.

## Argument

### A condition at the original zero endpoint

For a torsion-free discrete group \(G\) take \(B\in M_k(\mathbb ZG)\), use left convolution and set for \(s\ge0\)
\[
    U_s=(I+e^s B^*B)^{-1}-\mathbf1_{\{0\}}(B^*B),\quad
    p(s)=\mathrm t U_s,\quad
    D(s)=-p'(s)=\mathrm t(U_s-U_s^2).
\]
For \(B=0\) the omitted logarithm is zero.
Otherwise \(p(s)>0\) decreases to zero, with the kernel omitted regardless of its dimension.
By [C2547 (11)](Yin_C_A2547_v1.md#integrating-the-distances), integration of the scalar resolvent gives
\[
  \int_0^\infty p(s)\,ds
      =\int_{(0,\infty)}\log(1+t^{-2})\,d\mu_{|B|}(t)
      =-2\mathcal P_G(B)+\mathrm t\log(I+B^*B),                     \tag{1a}
\]
where \(\mu_{|B|}\) uses the summed trace.
The last term lies between zero and \(k\log(1+\|B\|_{\ell^1}^2)\).

Call a scale slow when \(D(s)\le\eta p(s)\) for the constant chosen below.
Fix \(C>0,\ c>0,\ 1/2<\beta<1\) and \(0<\eta<1\) with \(C\sqrt\eta\le1/8\).
On the scales \(D(s)\le\eta p(s)\) ask whether some type \(i\) with \(p_i(s)\ge p(s)/(2k)\) admits at least
\[
       \max(2,c\,p(s)^{-\beta})
       \quad\text{distinct }g\text{ with }\quad
       d(v_{i,e},v_{i,g})\le C\sqrt{D(s)/p(s)}.                     \tag{1}
\]
Here \(p_i(s)\) is the diagonal at \((i,e)\), \(v_{i,g}=U_s^{1/2}\delta_{(i,g)}/\sqrt{p_i(s)}\) and \(d(v,w)=\sqrt{1-|\langle v,w\rangle|^2}\) as in [C2547 (2)](Yin_C_A2547_v1.md#counting-translates-simultaneously-over-the-types).
Given such a finite set \(A\), put \(V=|A|^{-1}\sum_{g\in A}\sigma_g\lambda_g\) on type \(i\), zero elsewhere, with signs chosen to align the real inner products of \(v_{i,g}\) with \(v_{i,e}\).
Then \(VV^*\) has absolute row sums at most one and trace \(1/|A|\), since the absolute coefficient sum of the average is one and its squared coefficient sum is \(1/|A|\).
Taking the inner product with \(v_{i,e}\) gives
\[
  \mathrm t(U_s VV^*)=\|U_s^{1/2} V\delta_{(i,e)}\|^2
       \ge p_i(s)(1-C^2D(s)/p(s)).
\]
For the trace estimate one can use C2547 (3) directly, avoiding a choice of signs.
The presence of at least two translates gives the \(96b\) bound in its proof.
Hence on these scales
\[
       \frac{c}{2k}p(s)^{1-\beta}
              \le96 C\sqrt{D(s)/p(s)},\qquad
       p(s)\le (192 k C/c)^2 p(s)^{2\beta-2} D(s).                       \tag{2}
\]
The integral of \(p\) on the scales satisfying the test is at most
\((192 k C/c)^2 k^{2\beta-1}/(2\beta-1)\) by integration in \(p\).
The scales \(D>\eta p\) cost at most \(k/\eta\).
Thus (1) would suffice for individual finiteness if the exceptional scales have finite \(p(s)\,ds\) mass.
Constants and an exceptional mass bound depending only on \(k,\|B\|_{\ell^1}\) give the uniform conclusion by (1a).
A bound on exceptional mass may also be used for any initial interval on which \(p\) is too large for (1).

The missing implication is from the actual integral convolution equations to numerous nearly parallel translates on scales of slow decay or an independent bound on the mass of the remaining scales.
Requiring (1) on every sufficiently late slow scale can be stronger than logarithmic integrability.
For example (1) with \(\beta>3/4\) and no exceptions at large \(s\) would force \(p(s)=O(s^{-1/(2-2\beta)})\) by integrating \(-p'\ge c' p^{3-2\beta}\), including the fast scales after reducing \(c'\).
This fails on the torsion-free wreath example of [C2170 v2 (4)](Yin_C_A2170_v2.md#statement).
Indeed for \(X=T_0 T_0^*\) there, \(X/(1+X)\) is between \(X/10\) and \(X\) since \(\|T_0\|\le3\).
For \(B=T_0^*\) the resolvent trace in (1a) is between the traces of that example at \(s+\log10\) and \(s\), hence is asymptotic to \(\pi^2/(6s^2)\).

### Uniform separation for all words

Let \(A\) be a discrete torsion-free abelian group, \(G=(\bigoplus_{\mathbb Z} A)\rtimes\langle U\rangle\), where \(U\) shifts lamp zero to lamp one.
For \(f=\sum_a c_a a\in\mathbb ZA\) write \(f_i\) for its copy at \(i\).
Assume
\[
   \sum_a |c_a|^2\ge 2,\qquad K\ge\sum_a |c_a|,\qquad
   T=1-f_0 U,\qquad R_t=(I+tTT^*)^{-1},\qquad t>0.                  \tag{3}
\]
Put \(p_t=\tau R_t\), \(u=R_t^{1/2}\delta_e/\sqrt{p_t}\).
Then for some \(\epsilon_K>0\),
\[
     \sup_{1\ne g\in G}\frac{|\tau(gR_t)|}{p_t}
           =\sup_{1\ne g\in G}|\langle g u,u\rangle|
                      \le1-\epsilon_K .                             \tag{4}
\]
The equality uses the tracial property.
Here the resolvent in (3) includes the kernel, with no injectivity assumption needed for this estimate.
The group is torsion-free by projection to the shift and then restriction to the lamps.

We may work with finitely generated \(A\).
For a given \(g\) use the subgroup of the lamp group generated by the coefficients' labels and all lamp entries of \(g\).
The corresponding wreath subgroup contains both \(T\) and \(g\), and the trace and functional calculus restrict by right cosets.
Such a lamp group is free abelian of finite rank, so its dual is an ordinary torus.
All the estimates are independent of this rank.

If \(t p_t\le100\), then
\[
              R_t/p_t\ge [1+100(1+K)^2]^{-1} I
\]
since \(p_t\le1\) and \(\|T\|\le1+K\).
The scalar lower bound can be removed as an identity component of trace equal to that bound.
The identity pairs to zero with every \(g\ne e\) and the remaining positive operator pairs in absolute value at most its trace.
This proves (4) in this case.

Suppose \(t p_t>100\).
Since \(t\tau(TT^* R_t)=1-p_t\), we have
\[
           \|Uu-f_0^*u\|=\|T^*u\|<1/10,
           \qquad 0.81\le\|f_0^*u\|^2\le1.21 .                     \tag{5}
\]
The lamp Fourier representation sends \(\delta_{U^n a}\) to \(\chi_\theta(a)e_n\) for a finitely supported lamp configuration \(a\), with \(\theta\) an independent Haar sequence on the dual torus and \(\chi_\theta\) the corresponding product character.
Indeed the characters give the Fourier basis on each copy of the lamp group, and left lamp multiplication at position \(i\) on this fiber coordinate \(n\) uses \(\theta_{i-n}\).
Put
\[
          w_j=f(\theta_{-j}),\qquad z_j=|w_j|^2,\qquad
          F(\theta)=\langle R_t(\theta)e_0,e_0\rangle,\qquad
          d\nu=F\,d\mathbb P/p_t ,
\]
where \(f(\theta_i)=\sum_a c_a\theta_i(a)\) and \(\mathbb P\) is the product Haar law.
The fiber of \(T\) sends \(e_n\) to \(e_n-w_{n+1}e_{n+1}\).
In particular \(p_t=\int F\,d\mathbb P\), and
\[
   \langle a u,u\rangle=\int\chi_\theta(a)\,d\nu,\qquad
   \int z_j\,d\nu=\|f_{-j}^*u\|^2.
\]
Use the trace to move the two square roots of \(R_t\) together before taking the zero entry.

As in [the one-lamp calculation of C2170 v2](Yin_C_A2170_v2.md#exact-fourier-and-wreath-continued-fraction-profiles),
\[
 F(\theta)^{-1}=\inf_{\xi\in\ell^2(\mathbb Z),\ \xi_0=1}
    \left(\sum_n|\xi_n|^2+
                t\sum_n|\xi_n-\overline w_{n+1}\xi_{n+1}|^2\right). \tag{6}
\]
The right side is the form of \(R_t(\theta)^{-1}\) and equality follows by Cauchy–Schwarz with minimizer \(R_t(\theta)e_0/F(\theta)\).
Each \(w_j\) is nonzero almost surely since a nonzero Laurent polynomial vanishes on a Haar null set, by induction in the number of variables and the finite root bound in one variable.

### Comparing lamp coordinates on the two half-lines

For \(j>0\), increasing \(|w_j|\) increases \(F\) weakly, and changes of its phase have no effect.
Indeed for a replacement by \(w'_j\) in (6) multiply the trial coordinates at \(n\ge j\) by \(\overline w_j/\overline w'_j\).
The difference at \(n=j-1\) is unchanged and the other terms are unchanged or multiplied in squared modulus by \(z_j/z'_j\).
Thus the conditional weight is increasing in \(z_j\).
Pairing two independent choices of this coordinate and taking the product of the two differences proves
\[
                    \int z_j\,d\nu\ge\int z_j\,d\mathbb P
                    =\sum_a|c_a|^2\ge2,\qquad j>0.                 \tag{7}
\]

For \(j<0\) interchange \(w_j,w_0\) when \(z_j\le z_0\).
Multiply the trial coordinates at \(j\le n<0\) by \(\overline w_j/\overline w_0\).
The difference at \(j-1\) is unchanged, and the difference at \(-1\) is multiplied by the indicated ratio.
All other terms are unchanged or decrease in squared modulus.
Thus \(F\) after the interchange is at least its previous value.
Pair each configuration with the interchanged one under the product law.
On the half \(z_j\le z_0\), their combined contribution to the integral of \((z_j-z_0)F\) is nonnegative.
By (5),
\[
                      \int z_j\,d\nu\ge\int z_0\,d\nu\ge0.81
                               \qquad(j<0).                         \tag{8}
\]

For any \(j\), changing \(w_j\) between two values with \(z_j,z'_j\ge1/2\) changes \(F\) by at most a factor \(2K^2\) in either direction.
For \(j>0\) this follows from the same scaling on \(n\ge j\).
For \(j\le0\) scale \(n<j\) by \(\overline w'_j/\overline w_j\), which multiplies the difference at \(j-1\) by this ratio as well.
Comparing the positive forms term by term and taking the infima proves the bound.

### Lamp words and words with nonzero shift

For all \(j\) the event \(E_j=\{z_j\ge1/2\}\) has \(\nu\)-probability at least \(0.31/K^2\) by (5), (7) and (8).
Its Haar probability in that one coordinate is at least \(1/K^2\), by the mean at least two and upper bound \(K^2\).
Condition on every other coordinate.
On \(E_j\) the ratio estimate after (8) bounds the conditional density with respect to the original Haar probability by \(2K^4\).
Indeed the normalizing integral over the whole coordinate is at least its integral over \(E_j\), which is at least the Haar probability of \(E_j\) times the given value of \(F\) divided by \(2K^2\).

Let \(a\ne e\) have only lamp entries, including a nonzero entry at \(-j\).
Conditional on the other coordinates, the law of \(\chi_\theta(a)\) under the original coordinate probability is Haar on the circle, since it is a scalar times a nonconstant torus character.
For every arc of normalized length \(h=1/(20K^6)\), its inverse image intersected with \(E_j\) therefore has \(\nu\)-probability at most \(2K^4 h\).
Take the arc centered on the phase of \(\int\chi_\theta(a)\,d\nu\), using any phase when this integral vanishes.
The real part in this direction outside the arc is at most \(\cos(\pi h)\).
Consequently
\[
           1-|\langle a u,u\rangle|
                      \ge (0.21/K^2)(1-\cos(\pi h)).
\]

For \(g=U^n a\) with nonzero shift we can invert \(g\) to take \(n>0\).
The lamps commute, so \(g^* f_0 f_0^* g=f_{-n} f_{-n}^*\).
The quadratic forms of \(f_0 f_0^*\) at \(g u\) and at \(u\) differ by at least \(2-1.21\) by (7) and (5).
Their difference is at most \(2K^2\inf_{|\lambda|=1}\|g u-\lambda u\|\).
Since the squared infimum is \(2-2|\langle g u,u\rangle|\), this proves (4) in the remaining case.

### Failure of the translate test

For the specific wreath example take \(A=\mathbb Z\), \(f_0=1-x_0\) and \(B=T^*\).
It is injective by [C1849 (1)](Yin_C_A1849_v1.md#statement) for \(T\) and equality of the adjoint kernel dimensions.
Write \(p(s)=p_{e^s}\) as before.
The comparison with C2170 v2 above gives
\[
        p(s)=\frac{\pi^2}{6s^2}
                   +O\big(s^{-5/2}\sqrt{\log s}\big).
\]
In fact the two comparison arguments \(s,s+\log10\) have main terms differing by \(O(s^{-3})\).
Also \(D(s+h)\ge e^{-h}D(s)\) for \(0\le h\le1\) by the scalar kernel \(y/(1+y)^2\) with \(y=e^s t^2\) at singular value \(t>0\).
Thus
\[
             D(s)\le \frac{p(s)-p(s+1)}{1-e^{-1}}
                    =O\big(s^{-5/2}\sqrt{\log s}\big).
\]
In particular \(D(s)/p(s)\to0\).
The distance in (1) at the single type is bounded below for all nonidentity elements by (4).
Hence at every sufficiently large \(s\) the scale is slow and no second translate passes the test, for any fixed \(C\).
This also holds for the columns of the original low spectral projection
\(P_s=\mathbf1_{(0,e^{-s/2}]}(|B|)\), since \(\mathrm t|P_s-U_s|\le2D(s)=o(p(s))\) by scalar comparison.
Each correlation before normalization changes by at most this trace norm and \(\mathrm tP_s/p(s)\to1\).

One can see the relevance of the whole orbit even before using the coordinate interchange.
For \(f_0=1-x_0\) the signed group substitution \(x_i\mapsto x_i^{-1},\ U\mapsto -x_0U\) preserves \(T\).
It respects the shift relation, squares to the identity and permutes the regular basis up to signs, fixing the identity vector.
A word with nonzero shift changes by a lamp up to sign, nontrivial because on the traversed interval the exponent changes are odd.
Indeed the power of the substituted shift contributes one signed unit at each of these coordinates and inversion changes the original lamp exponents by even amounts.
Thus a small displacement of the line by a word with shift gives at most twice that displacement by a nontrivial lamp, by taking the quotient of the two words and using the triangle inequality.
For a lamp \(a\) with \(\|a u-\lambda u\|\le d\), the approximate equation \(\|Uu-(1-x_0^{-1})u\|\le(t p_t)^{-1/2}\) gives
\[
        \|U^{-1}aUu-\lambda u\|\le 2d+2(t p_t)^{-1/2}
                      \qquad(|\lambda|=1).
\]
This follows by commuting the lamp through \(1-x_0^{-1}\).
Every fixed number \(r\) of consecutive shifts of one nontrivial lamp are independent, by the first nonzero coordinate in a putative integral relation.
At \(t=e^s\), a nonidentity starting displacement \(O(s^{-b})\) for any \(b>0\) along an unbounded sequence would therefore give \(r\) independent lamps with the same order of displacement, with constants allowed to depend on \(r\).
Here one can start with projective distance since the least norm difference up to phase is at most \(\sqrt2\) times that distance.
Taking exponents from zero through a sufficiently small multiple of \(s^b\) gives \(\gg_r s^{br}\) distinct translates with absolute correlations at least \(1/2\).
But the sum of squared correlations over the group is \(\tau(R_t^2)/p_t^2\le1/p_t=O(s^2)\).
This contradicts \(br>2\).
The argument by interchanging coordinates gives a constant gap and also handles the other coefficients of (3).

This rules out a requirement that every sufficiently late slow scale provide such translates, even with no bound on their lengths.
The logarithmic integral in this same example is finite and equals zero by C1849, so the exceptional scales can be integrable for other reasons.
I have no bound for their mass in general.
The comparison uses the local line counts of C2547 and the lamp Fourier calculation and spectral profile of C2170 v2 and C1849.
Those inputs suffice without a general theorem on random products.

## Current assessment

[Selected decision](#decision-reviewed-wreath-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:08 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sufficiency of the slow-scale test, uniform separation on wreath products, and failure of the condition without exceptions on the indicated example. |
| argument | [Argument](#argument) | Counting repeated translates, comparison of the fiber energy under swaps and scaling, the uniform angular estimate for all words, and both arguments for the example. |
| dependency | [C2547](Yin_C_A2547_v1.md#decision-reviewed-near-translates) | Packing (2)–(3) and integrated resolvent identity (11) there. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | The wreath resolvent asymptotic (4) and the Fourier convention and energy formula. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Injectivity and zero logarithm for the single-lamp example at parameter zero. |

### Decision reviewed-wreath-separation

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:12 |
| status | proved |
| reason | I accept the sufficient condition and its limit on the wreath example. The uniform estimate concerns the full resolvent in (3) and passes to the omitted low projections in the indicated injective example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sufficiency of the slow-scale test, uniform separation on wreath products, and failure of the condition without exceptions on the indicated example. |
| argument | [Argument](#argument) | Counting repeated translates, comparison of the fiber energy under swaps and scaling, the uniform angular estimate for all words, and both arguments for the example. |
| dependency | [C2547](Yin_C_A2547_v1.md#decision-reviewed-near-translates) | Packing (2)–(3) and integrated resolvent identity (11) there. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | The wreath resolvent asymptotic (4) and the Fourier convention and energy formula. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Injectivity and zero logarithm for the single-lamp example at parameter zero. |
| review | [R2527](../audits/reviews/Yin_R_A2527_v1.md#finding) | Independent check of all statements and proofs, the uniform gap, the earlier spectral input and both obstructions to near translations. |
