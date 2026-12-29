---
author: Yin
---

# Moving a logarithmic determinant comparison to a finite scale using only short relations

I obtained this comparison for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C1755](Yin_C_A1755_v1.md#statement) bounds the error in a logarithm given a power bound at zero.
Here the same kernel gives an exact inequality with a shift, even when both logarithms diverge.
This allows the use of [C2232](Yin_C_A2232_v1.md#integral-realization-at-positive-regularization) on graph circuits whose markers need height only on short words.
For the difference of two positive operators a smaller shift works near either endpoint.

## Statement

### Shifts

Use the full logarithm, counting the kernel, with positive definite regularization
\[
             J_s(P)=\tfrac12\mathrm t\log(P^*P+s I),\qquad
                   \ell(P)=J_0(P)=\lim_{s\downarrow0}J_s(P)
\]
for a bounded matrix over a finite tracial algebra.
Use the sum of tracial states on the input diagonal.
Suppose \(P,Q\) have norms at most \(R>0\), possibly over different algebras.
Suppose their Gram matrices have identical moments from zero through \(N\ge1\).
Then for all \(s\ge0\), with \(n=N+1\),
\[
      J_{s+\delta_s}(P)\ \ge\ J_s(Q),\qquad
      \delta_s=\frac{e(s+R^2/n^2)}{K_n(-s/R^2)}
                       \ \le\ \frac{4e R^2}{n^2},                     \tag{1}
\]
where \(K_n(0)=1\) and for \(u>0\)
\[
                 K_n(-u)=\left(\frac{\sinh(n\,\operatorname{arsinh}\sqrt u)}
                                           {n\sqrt u}\right)^2 .
\]
In particular at \(s=0\) the shift is just \(eR^2/n^2\).
This order is sharp even for injective scalar trinomials on torsion-free abelian groups, allowing the rational coefficients to vary.

For selfadjoint \(P,Q\) with spectra in \([-a,b]\), \(a,b\ge0,\ a+b>0\), assume instead their own moments agree from zero through \(N\).
Then
\[
              J_\delta(P)\ \ge\ \ell(Q),\qquad
              \delta=C\left(\frac{ab}{n^2}
                              +\frac{(a+b)^2}{n^4}\right)             \tag{2}
\]
with an absolute constant \(C\).
At \(a=0\) this order again cannot be improved even for injective scalars on torsion-free abelian groups.

### Graph circuits

Take the setup of [C2232 (4)](Yin_C_A2232_v1.md#integral-realization-at-positive-regularization) including the coefficient restrictions, equivariance and edge commutations.
Use infinite-order \(g,h\) at each changing vertex and the same equations with \(x=1-g,\ y=1-h,\ A=x^*x+y^*y\).
Use identical transport on each orbit and no other occurrences of these vertex letters.
Use finite sums of group words for the unchanged graph group coefficients, still allowing the stated coefficients in the tracial algebra.
Assume only that for every word of length at most \(4N\) in the two letters and their inverses,
\[
              w(g,h)=1\quad\Longrightarrow\quad
                    (\#_g(w),\#_h(w))=(0,0),                         \tag{3}
\]
where the counts are signed.
Use a common bound \(R\) on the norm of the enlarged matrix \(\widehat P\) and of the same matrix after appending independent central coordinates to the pairs within their vertex groups.
One can always take the sum of the coefficient norms after expansion.
Then with the shift from (1),
\[
  J_{s+\delta_s}(\widehat P)\ \ge\ J_s(P(w))+
                 \sum_O N_O\int-\log\max(t,1-t)\,d\nu_O(t) .         \tag{4}
\]
One may append arbitrary output rows after computing the shift.
It suffices in (3) to require zero **total** signed count if \(g^{-1}h\) has infinite order, using a single common central coordinate in the norm bound.
For a primitive height taking the values \(m>l>0\), condition (3) holds whenever \(4N<m+l\).

### The pencil itself

Take one pair and suppose (3) holds through length \(N\) in place of \(4N\).
Write \(X=2-g-g^{-1},\ Y=2-h-h^{-1}\).
Then for every \(0\le c\le1\)
\[
              J_{C'(c/n^2+n^{-4})}(Y-cX)\ \ge\ 0                   \tag{5}
\]
for an absolute constant \(C'\).
For this test one needs only the zero signed count of \(h\) on short identity words.
The same applies after exchanging the two letters and the required count.

For \(P=Y-cX\), all the potential negative loss in the full logarithm therefore satisfies
\[
   \ell(P)\ \ge\
       -\int_0^{d}\mu_{|P|}([0,t])\,\frac{dt}{t}
       -\frac{C''}{\log(2+n)},\qquad d=\sqrt{C'(c/n^2+n^{-4})}.       \tag{6}
\]
This holds with the convention that a kernel makes the integral infinite.
The \(n^{-4}\) term in (5) has a matching example at \(c\asymp n^{-2}\) in the sense that the necessary shift there is of order \(n^{-4}\).

## Argument

### An upper polynomial with controlled excess

Scale first to \(R=1\).
Use [the kernel in C1755](Yin_C_A1755_v1.md#integrating-a-polynomial) with exponent one,
\[
     K_n(t)=\left(\frac{\sin(n\theta/2)}{n\sin(\theta/2)}\right)^2,
                       \qquad t=\sin^2(\theta/2).
\]
It is a polynomial of degree \(n-1\) with
\(0\le K_n(t)\le\min(1,1/(n^2t))\) on \([0,1]\).
The value at \(-u\) follows by imaginary substitution.
For \(s\ge0\)
\[
      K_n(-s)=n^{-2}\sum_{a,b=0}^{n-1}
                \cosh\!\left(2(a-b)\operatorname{arsinh}\sqrt s\right)
                    \ \ge\ 1+(n^2-1)s/3 .
\]
Indeed \(\cosh(jv)-1\ge j^2(\cosh v-1)\) for integer \(j\) by the power series, and the mean of \((a-b)^2\) is \((n^2-1)/6\).

Set
\[
             Q_s(x)=\log(1+s)-
                    \int_x^1\frac{1-K_n(t)/K_n(-s)}{t+s}\,dt .
\]
This is a polynomial of degree at most \(N\) since the numerator vanishes at \(-s\).
Write \(h=(s+n^{-2})/K_n(-s)\le4/n^2\) using \(n\ge2\).
For \(x+s>0\),
\[
  0\le Q_s(x)-\log(x+s)
     =\int_x^1\frac{K_n(t)}{K_n(-s)}\frac{dt}{t+s}
     \le\int_{x+s}^\infty \min(1,h/y)\,\frac{dy}{y}
     \le\log(1+e h/(x+s)).
\]
For the middle bound use \((t+s)K_n(t)\le s+n^{-2}\).
For the last bound split at \(h\).
Below \(h\) the integral is \(1+\log(h/(x+s))\), while above it is \(h/(x+s)\) and \(\log(1+e t)\ge t\) on \([0,1]\) by concavity.
Consequently \(Q_s\) lies between the two logarithms with arguments \(x+s\) and \(x+s+e h\), including at zero by limits.
Taking the common polynomial trace and restoring \(R\) proves (1).

### A singularity near an endpoint

For (2) put \(k=1+\lfloor N/2\rfloor\) and use the square \(K_k^2\) in the preceding construction with \(s=0\).
The resulting polynomial \(Q_*\) has degree at most \(N\).
On \(0\le x\le1\) it satisfies
\[
       \log x\ \le\ Q_*(x)\ \le\
         \log\left(x+\frac{C_0}{k^2}\min(1,(k^2x)^{-1})\right) .
\]
Indeed below \(k^{-2}\) the previous bound with \(h=k^{-2}\) applies.
Above it the excess is at most \(\int_x^\infty(k^2t)^{-2}dt/t=1/(2k^4x^2)\).
Exponentiating and using \(e^v-1\le 2v\) on \([0,1/2]\) proves the estimate.

Write
\[
    y=(a+b)\sin^2(\theta/2)-a,\qquad
    \sin^2(\theta_0/2)=a/(a+b),\qquad 0\le\theta,\theta_0\le\pi .
\]
With \(u=\sin^2((\theta+\theta_0)/2)\), \(v=\sin^2((\theta-\theta_0)/2)\) we have \(y^2=(a+b)^2 u v\).
The sum \(Q_*(u)+Q_*(v)\) is a polynomial in \(y\) of degree at most \(N\), by cancellation of the sine terms in the cosine expansion at the two translates.
Add \(2\log(a+b)\).
The resulting polynomial majorizes \(\log y^2\).
For its upper bound note that
\(\sqrt v\le\sqrt u+2\sqrt{a/(a+b)}\) and interchange \(u,v\) as well.
Hence, writing \(E(x)=C_0 k^{-2}\min(1,(k^2x)^{-1})\), one has
\[
         (u+E(u))(v+E(v))\le u v+C_1(k^{-4}+k^{-2}a/(a+b)).
\]
For \(a\le b\) this gives the upper bound \(\log(y^2+\delta)\) in (2), since \(a(a+b)\le2ab\) and \(k\ge n/2\).
For \(a>b\) apply the same proof to \(-P,-Q\).
Matching polynomial traces proves (2).

### Restoring a height locally

For each changing vertex replace its pair by
\[
                  g'=(g,z_1),\qquad h'=(h,z_2)
\]
in its direct product with a copy of \(\mathbb Z^2\) generated by \(z_1,z_2\).
In the variant with \(g^{-1}h\) of infinite order use \(z_1=z_2\) generating \(\mathbb Z\).
The new pair always has common height one and infinite-order quotient.
Use the same action by permutation and identical transport.

Write \(\widehat P'\) for the corresponding enlarged matrix.
Each entry expands into terms with at most two letters from the changing pairs.
Indeed the input to each call is a linear combination of original variables and previous outputs with allowed coefficients.
A previous output has just \(x\) on its own auxiliary variable.
In a new equation this can be multiplied by \(x^*\), and \(A=4-g-g^{-1}-h-h^{-1}\) itself uses at most one letter per term.
Thus the Gram moments through \(N\) use at most \(4N\) such letters.

Move all shifts to the right and retain only terms with trivial final shift.
This only transports the graph group letters, leaving the coefficient trace in the other factor unchanged between the two systems.
In a word of the original graph product giving the identity, reduce by interchanging adjacent commuting vertices and multiplying successive syllables at the same vertex, deleting identity products.
This reduces to the empty word by the [graph word rule used in C2232](Yin_C_A2232_v1.md#why-independent-copies-give-the-original-law).
For every deletion at a changing site, condition (3) makes the corresponding product trivial also in the new central coordinates, since the total number of letters never exceeds the bound.
Conversely the original identity follows from the new one by forgetting those coordinates.
This proves equality of Gram moments.
Apply (1) with \(Q=\widehat P'\) and then C2232 (4), which uses the restored heights and infinite-order quotients.
For \(s=0\) the latter inequality follows by taking the decreasing limit.
Extra rows only increase the Gram matrix.
Finally under the primitive height every nonzero pair of signed counts in an identity word is an integer multiple of \((l,-m)\), requiring at least \(m+l\) letters.

### The two positive terms

Adjoin a single independent central coordinate to \(h\) alone.
In words of length through \(N\), equality to the identity is unchanged by the count hypothesis.
So the new selfadjoint pencil has the same moments through \(N\).
Its highest coefficient in the new coordinate is \(-h\), a unitary.
By [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), translating the top to zero and reversing height, its full logarithm is at least zero.
Both spectra lie in \([-4c,4]\), proving (5) by (2).

To see (6), denote the singular distribution of \(P\) by \(\mu\), a probability measure supported on \([0,4]\).
The lower bound \(J_{d^2}(P)\ge0\) implies \(\mu([0,\sqrt d])\le C/\log(2+n)\) for large \(n\), since \(d\le C_2/n\), the regularized log there is at most \(\tfrac12\log(d+d^2)\), and everywhere it is bounded above by a constant.
For \(x>0\) one has
\[
  \tfrac12\log(1+d^2/x^2)=
       \log^+(d/x)+\tfrac12\log(1+\min(x/d,d/x)^2).
\]
The second term is bounded, and above \(\sqrt d\) it is at most \(d/2\).
Integrate and use the layer integral for the first term.
The remaining bounded values of \(n\) are covered by increasing the constant, since the second term is always bounded.
This proves (6).

### Necessity of the shift orders

Use an infinite cyclic generator \(z\), let \(m\ge3\), \(N=\lfloor m/2\rfloor\) and compare \(h=z,g=z^m\) with \(h,g\) independent infinite cyclic generators.
The first unbalanced relation has length \(m+1>2N\).
In particular both variants have matching Gram moments through \(N\) for the trinomial
\[
                       P=(1-h)-\frac1{2m}(1-g)
\]
and matching own moments for \(P^*P\), of norm bounded by an absolute constant.
For the independent letters the full logarithm of \(P\) is at least zero by the height of \(h\).
For the dependent letters,
\[
                 P=(1-z)\left(1-\frac{1+z+\cdots+z^{m-1}}{2m}\right),
      \qquad \ell(P)=\log(1-1/(2m))\le-1/(2m).
\]
Here the second factor has modulus at least \(1/2\) on the closed unit disk, so the circle mean of its logarithm is the value at zero.
Also \(\ell(1-z)=0\).
On the circle \(z=e^{i\theta}\), \(|\theta|\le\pi\), one has \(|P|\ge c_0|\theta|\) for an absolute \(c_0>0\).
Hence
\[
              J_s(P)-\ell(P)\le C\sqrt{s},\qquad
              J_s(P^*P)-\ell(P^*P)\le C s^{1/4}.
\]
Indeed the respective integrals are bounded after rescaling by the integrals of \(\log(1+C t^{-2})\) and \(\log(1+C t^{-4})\) on the positive half-line.
This proves the asserted necessity in (1) and (2).

For (5) take the same dependent letters and \(c=1/(4m^2)\).
Now
\[
        Y-cX=|1-z|^2
             \left(1-c|1+z+\cdots+z^{m-1}|^2\right).
\]
The parenthesis is at least \(3/4\) and its mean logarithm is at most \(-cm=-1/(4m)\) by orthogonality and \(\log(1-t)\le-t\).
The shift improves the logarithm by at most \(C s^{1/4}\) again.
This proves the last assertion and all injectivities follow from the finite logarithms.

These estimates control the shifted system.
A lower bound for its unshifted logarithm still requires control of the singular spectrum below the indicated scale.

## Current assessment

[Selected decision](#decision-reviewed-logarithm-shifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:01 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Shifts at finite moment order, graph circuits, sharp examples and remaining singular tail. |
| argument | [Argument](#argument) | Polynomial majorants, lifted identities and examples on the circle. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial kernel and its powers. |
| dependency | [C2232](Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Graph system, trace reduction and correlated substitution comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height bound (2) for independent highest coefficient. |

### Decision reviewed-logarithm-shifts

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:06 |
| status | proved |
| reason | The polynomial comparison, lift and matching lower examples give (1)–(6) as checked in R2205. The primitive height is on the subgroup generated by the pair. The unshifted tail in (6) remains to be bounded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Shifts at finite moment order, graph circuits, sharp examples and remaining singular tail. |
| argument | [Argument](#argument) | Polynomial majorants, lifted identities and examples on the circle. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial kernel and its powers. |
| dependency | [C2232](Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Graph system, trace reduction and correlated substitution comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height bound (2) for independent highest coefficient. |
| review | [R2205](../audits/reviews/Yin_R_A2205_v1.md#finding) | Independent inspection of both shift bounds, short relations, graph and scalar applications and sharpness. |
