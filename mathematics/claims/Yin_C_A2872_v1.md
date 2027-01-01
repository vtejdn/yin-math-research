---
author: Yin
---

# How much a bounded carry field reveals about independent residues

I obtained this finite-alphabet test for Yin on 1 January 2027 UTC on [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
[C2865](Yin_C_A2865_v1.md#statement) permits independent uniform outputs at every modulus without removing any of the small spectrum of the input.
Here the information about the next residue comes from the earlier **integer parts**.
For injective matrices these earlier symbols can be fixed once for all precisions.
For singular matrices a bounded noise independent of the digit input permits the exact correction for the kernel.

## Statement

### Digits, noise and carries

Let \(B\in M_n(\mathbb ZG)\) for a countable group \(G\), \(n\ge1\).
Assume that any finite set of distinct rows of the full site matrix of left convolution is independent over \(\mathbb R\).
This holds for injective squares, since their adjoints are injective by polar decomposition and finiteness of the trace.
It also holds for the possibly singular tests of C2865.
Use the summed trace \(\mathrm t\), the kernel trace \(\nu\), the positive singular logarithm \(\mathcal P(B)\) omitting zero, and an integer bound \(L\ge\|B\|_1\) on the total absolute coefficient sum.

Take the sites \(I=G\times\{1,\ldots,n\}\) in the order of independent continuous uniform priorities with roots \(o_i=(1,i)\).
Use independent fields \(X,E\), independent also of the order, with independent entries each distributed as the sum of \(6m\) independent uniforms on \([-1/2,1/2]\), \(m\ge1\) an integer.
For \(q=2^j\), \(j\ge1\), put
\[
       W=\lfloor q B X+E\rfloor,\qquad
       C=\lfloor W/q\rfloor,\qquad R=W-q C .                            \tag{1}
\]
The operations are coordinatewise, including at negative values.
We also use the version with \(E=0\) indicated below.
Always \(R\) has independent uniform entries in \(\{0,\ldots,q-1\}\) and
\[
                          |C_x|\le 3m(L+1).
\]
In law the observation is exactly
\[
               W=B D_q+N,\qquad N=\lfloor B V+E\rfloor,                 \tag{2}
\]
where the three fields \(D_q,V,E\) are independent.
Here \(V\) has the law of \(X\) and each of the independent \(D_q\) entries is the sum of \(6m\) independent uniform digits in \(\{0,\ldots,q-1\}\) minus \(3m(q-1)\).
The bounded noise \(N\) has one law independent of \(q\), possibly with correlations between sites.
If every finite set of output rows maps onto all its residues modulo \(q\), then \(R\) in (2) is independent even of the whole noise field.
All finite joint probabilities for the observations can be computed as rational numbers using finitely many group equalities.

### Two entropy quantities

For a finite \(F\subset I\) and root \(x\) use \(P=F\cap\{y:y\prec x\}\).
At a fixed order use Shannon entropy \(H\) and mutual information in nats.
Let \(\Sigma\) mean the sum at the \(n\) roots of the expectation over the order, with \(P\) chosen for that root.
Define
\[
 \begin{split}
       I_{m,q,F}&=\Sigma\, I(R_x;C_P\mid R_P),\\
       U_{m,q,F}&=\Sigma\, H(C_x\mid R_x,W_P),\\
       A_{m,q,F}&= I_{m,q,F}-U_{m,q,F}+n c_m,\qquad
       c_m=\tfrac12\log(2\pi e\,m/2).
 \end{split}                                                           \tag{3}
\]
For \(I,U,A\) omission of the last subscript means the limit over all finite \(F\).
The first and third quantities are nondecreasing in \(F\), and the second is nonincreasing.
Write
\[
 \begin{split}
     J_s&=\tfrac12\mathrm t\log(B^*B+sI),\qquad s>0,\\
     b_m&=\tfrac12\log(1+1/(3m)),\qquad
     a_m=\tfrac12\log(1+7/(90(2m-1))).
 \end{split}
\]
With the noise in (1),
\[
 \boxed{
        -J_{q^{-2}}-n b_m\le A_{m,q}
                             \le -J_{q^{-2}}+n a_m .}                   \tag{4}
\]
In particular
\[
 \begin{split}
       \nu &=\lim_{j\to\infty} I_{m,2^j}/(j\log2),\\
       -\mathcal P(B)-n b_m
          &\le \sup_{j,F}\big(A_{m,2^j,F}-\nu j\log2\big)
                       \le -\mathcal P(B)+n a_m .                      \tag{5}
 \end{split}
\]
This includes infinity, and taking \(m\to\infty\) recovers the exact loss.

### A fixed carry process for injective inputs

For injective \(B\) take \(E=0\) in the same definitions, denoting the quantities by a superscript \(0\).
Now \(C=\lfloor BX\rfloor\) is fixed at all precisions on the same input.
Both \(I^0_{m,q,F}\) and \(A^0_{m,q,F}\) are nondecreasing in \(j\) and in \(F\), and
\[
            -\mathcal P(B)\le\sup_{j,F} A^0_{m,2^j,F}
                          \le-\mathcal P(B)+n a_m.                     \tag{6}
\]
With just \(m=1\), both lower-bound questions on the torsion-free class are equivalent to the corresponding **upper** bounds for the information from the preceding carries alone.
Use \(I_{1,2^j,F}-\nu j\log 2\) in (5) or \(I^0_{1,2^j,F}\) in (6).
In the latter version it suffices to test injective matrices across the class.
For both versions one can require the simultaneous surjectivity on finite sets of output residues at every modulus.
For an individual input the bounds must hold over all precisions and finite sets at that same input.
A uniform bound may depend on \(n,L\).
The transfers preserve availability of explicit bounds, allowing a change of group and input parameters in passing to the restricted tests.

## Argument

### Independence and the finite model

Write \(Y=qBX+E\).
When \(E=0\), use the same formulas with that field identically zero.
For a finite set of rows of \(B\), any nonzero integer character of their torus sends \(BX\) to a character on finitely many independent inputs with at least one nonzero integer coefficient.
Its expectation vanishes by a single uniform summand.
Thus the fractional parts of \(BX\) have product Haar law, also after a translation by \(E/q\) conditional on that independent field.
Taking the first \(j\) binary digits proves the claim on \(R\).
The carry bound follows from the supports, since \(C=\lfloor BX+E/q\rfloor\).

Splitting each uniform into its first \(j\) digits and its independent fractional remainder after multiplication by \(q\) gives \(qX=D_q+V\) in law.
Integrality gives (2).
Given \(N\), finite surjectivity makes \(BD_q\) uniform on each required finite output product modulo \(q\) by equal fiber sizes, giving the stronger independence.
Finite noise cylinders in (2) are volumes of finite unions of polytopes with rational vertices cut out in a unit cube by the indicated integer linear forms.
One may triangulate each cell and compute simplex volumes by rational determinants.
The digit probabilities are rational as well.
Only the equalities identifying the finitely many contributing sites are needed, and averaging over the finite orders is another rational mixture.

At fixed order independence of residues gives
\[
        I(R_x;C_P\mid R_P)=I(R_x;W_P),\qquad
        A_{m,q,F}=n(\log q+c_m)-\Sigma\, H(W_x\mid W_P).              \tag{7}
\]
The second identity follows by the chain rule on the pair \((R_x,C_x)\).
This proves all the monotonicities in \(F\).
In the noiseless version, the residue digits and the full observations at a coarser scale are functions of those at a finer scale.
Data processing proves monotonicity of \(I^0\).
In a doubling step the conditional entropy of the root given the finer past increases by at most \(\log 2\), the cost of the new binary digit.
This proves the assertion for \(A^0\).

For (4) we need bounds uniform in the number of earlier sites.
I give the one-dimensional estimates explicitly.

### A bound for the score of the input sum

For general expansions and the relative entropy comparison see [Bobkov, Chistyakov and Götze, pp. 2–4](../literature/pdf/BCG14--published.pdf#page=2).
We use a direct finite estimate for the specified uniforms.
For a density \(p\) write \(\rho=p'/p\) on its positive set for the score and \(\mathcal I=\int \rho^2p\) for the Fisher information.
Let \(Z=2(U_1+U_2+U_3)\) with independent centered unit-interval uniforms, so that \(Z\) has variance one.
Before multiplying by two the density is
\[
       \tfrac34-x^2 \quad(|x|\le1/2),\qquad
       \tfrac12(3/2-|x|)^2\quad(1/2\le |x|\le3/2),
\]
and zero outside, by successive convolution.
The two outer intervals contribute four to the information and the central interval contributes at most \(\int_{-1/2}^{1/2}8x^2\,dx=2/3\).
Scaling by two gives \(\mathcal I(Z)\le7/6\).

For smooth test functions \(f\), direct integration by parts on one uniform interval gives
\[
      \mathbb E[Z f(Z)]=\mathbb E[\tau f'(Z)],
      \qquad
      \tau=4\sum_{j=1}^3(1/8-U_j^2/2).
\]
Indeed the weight \(1/8-x^2/2\) vanishes at both endpoints and has derivative \(-x\).
Here \(\mathbb E\tau=1\) and \(\operatorname{Var}\tau=1/15\), using the fourth moment \(1/80\).
The score \(\rho(Z)\) is centered and \(\mathbb E[(\tau-1)\rho(Z)]=0\) by symmetry.

For \(l=2m\) independent copies put \(S=l^{-1/2}\sum_i Z_i\).
This is a standardized input entry, with original standard deviation \(\sigma=\sqrt{m/2}\).
If \(\rho_S\) denotes its score, integration by parts gives
\[
 \begin{split}
 \mathbb E[(\rho_S(S)+S) f(S)]
   &=\frac1l\sum_i\mathbb E[(\tau_i-1)f'(S)]\\
   &=-\frac{1}{\sqrt l(l-1)}
          \sum_{i\ne j}\mathbb E[(\tau_i-1)\rho(Z_j) f(S)] .
 \end{split}
\]
The second step integrates at a different index \(j\), then averages over those choices.
This identifies \(\rho_S(S)+S\) with the conditional expectation of the corresponding sum given \(S\), since smooth compactly supported tests determine finite measures.
The ordered-pair terms are pairwise orthogonal in \(L^2\).
A lone index gives a centered factor, and for reversed indices use the vanishing mixed expectation above.
Conditional expectation is contractive, so
\[
    \mathcal I(S)-1=\mathbb E(\rho_S(S)+S)^2
                 \le \frac{7}{90(l-1)} .
\]
Here \(\mathbb E S\rho_S(S)=-1\) by integration by parts.
This also proves finiteness of the information.

### Conditioning on a line

Let \(p\) be a continuously differentiable compactly supported probability density positive on one open interval with finite information.
For differential entropy \(h\) we use
\[
                  h(p)\ge \tfrac12\log(2\pi e)
                                   -\tfrac12\log\mathcal I(p).        \tag{8}
\]
For a proof take the increasing quantile map \(T=\Phi^{-1}\circ F_p\) to the standard normal law with distribution function \(\Phi\) and density \(\phi\).
On the interval \(p=\phi(T)T'\), so
\[
        \mathbb E_p\log T'=\tfrac12\log(2\pi e)-h(p).
\]
At either endpoint \(p|T|\to0\).
Indeed the integral of \(|p'|\) from the endpoint up to the point is at most \(\sqrt{\mathcal I(p)}\) times the square root of the corresponding tail probability by Cauchy–Schwarz.
That probability is a Gaussian tail at \(T\), whose product with \(T^2\) tends to zero.
Thus integration by parts, first on interior intervals, gives
\(\int T'p=-\int T p'\le\sqrt{\mathcal I(p)}\).
Jensen proves (8).

Take a vector \(Z_*\) of any finite number of independent copies of \(S\) and a real unit direction \(w\).
Write \(t=\langle w,Z_*\rangle\) and \(y=Z_*-tw\).
The conditional density in \(t\) given \(y\) on almost every line is a normalized product of the original densities, positive on an interval and continuously differentiable with compact support.
Its score is \(\sum_i w_i\rho_S((Z_*)_i)\).
The mean of the conditional Fisher informations is \(\mathcal I(S)\), by independence, centering and \(\sum_i w_i^2=1\).
Thus the information is finite almost surely.
Averaging (8) and using Jensen once more gives
\[
             h(t\mid y)\ge\tfrac12\log(2\pi e)-a_m .                 \tag{9}
\]
The entropies here are well defined.
The joint and projected densities are bounded and compactly supported in their respective finite-dimensional spaces, by integrating bounded densities over sections of a fixed compact set.
The conditional entropy is the difference of the corresponding finite entropies.

### Rounding and the distance of a row

For the moment fix a finite \(P\) and \(x\notin P\).
In the noisy version use the real rows
\[
            v_y=(qB^*\delta_y,\delta_y)
\]
on the union of the contributing input coordinates.
In the noiseless version use just the first components.
Let \(v_x-\sum_{y\in P} b_y v_y\) be the Euclidean orthogonal residual, with length \(D>0\) and direction \(w\).
Use the independent standardized input entries for \(Z_*\).
Then \(Y_x=\sigma\langle v_x,Z_*\rangle\) and every \(Y_y\) for \(y\in P\) is determined by the complementary vector in (9).
Conditioning on it can only decrease the entropy of \(W_x\).
For a real density, the entropy of its unit-bin index dominates the differential entropy, since the conditional density inside a unit interval has entropy at most zero.
On each conditional line \(Y_x\) is a translate of \(\sigma D t\).
It follows that
\[
             H(W_x\mid W_P)\ \ge\ \log D+c_m-a_m .                   \tag{10}
\]

For the upper bound put \(e_y=1/2-\{Y_y\}\), where braces mean fractional part.
These errors are independent between sites, centered and of variance \(1/12\), by the character argument for \(q B X\) and independent translation.
Each \(e_y\) is uncorrelated with each individual input summand.
Indeed, after fixing any one uniform summand, at least one other summand with nonzero integer multiplier remains in that row.
The fractional part is still uniform.
Thus the rounding error vector is uncorrelated with the real input vector, without any assumption of independence between those vectors.

Adjoin an independent centered unit uniform to \(W_x\).
The conditional differential entropy of the resulting variable is \(H(W_x\mid W_P)\) by integration on the disjoint bins.
Subtract the predictor with coefficients \(b_y\) applied to \(W_P\), drop the conditioning and use the Gaussian upper bound at fixed variance.
The variance after subtracting the predictor is
\[
               \sigma^2 D^2+\frac{1+\sum b_y^2}{12}+\frac1{12}.
\]
This follows from \(W_y=Y_y+e_y-1/2\) and the covariance calculation.
The Gaussian bound follows directly from nonnegativity of relative entropy against the Gaussian of the same mean and variance.
With noise, \(D^2\ge 1+\sum b_y^2\) from the second coordinate block.
Hence
\[
               H(W_x\mid W_P)\le\log D+c_m+b_m .                     \tag{11}
\]
Without noise, for fixed \(P\), the coefficients \(b_y\) are independent of \(q\) and \(D\) is \(q\) times a positive constant.
The same upper bound holds with \(b_m\) replaced by a quantity tending to zero as \(q\to\infty\) for that finite test.

### Taking the limits

With noise, the residual norm \(D/q\) is the distance for the column stack of \(B^*,q^{-1} I\).
As \(F\) increases it decreases to the distance from the closed past, bounded below by \(1/q\).
By [C1414 (1)](Yin_C_A1414_v1.md#distances) or the rescaled formula [C2858 (5)](Yin_C_A2858_v1.md#conditional-entropies-and-linear-prediction),
\[
                \lim_F\Sigma\log(D/q)=J_{q^{-2}} .
\]
Indeed the stack is injective and its Gram matrix \(BB^*+q^{-2}I\) has the traced law of \(B^*B+q^{-2}I\).
Use (7), (10) and (11) to obtain (4).
Now \(J_{q^{-2}}+\nu\log q\) is the half log integral of \(t^2+q^{-2}\) on positive singular values \(t\), and decreases to \(\mathcal P(B)\).
Also \(J_{q^{-2}}/\log q\to-\nu\) by bounded convergence after dividing the integrand by \(\log q\), since the spectrum is bounded and the quotient tends to zero at every \(t>0\).
The bound \(0\le U_{m,q}\le n\log(6m(L+1)+1)\) proves (5) with (3) and (4).

For injective input without noise the distance \(D/q\) depends on the earlier set and the order alone.
First take the supremum in \(j\) for each finite \(F\).
The error in (11) now tends to zero for the finitely many possible earlier sets.
Together with (10) this puts the supremum of \(A^0_{m,2^j,F}\) between \(-\Sigma\log(D/q)\) and that value plus \(n a_m\).
Use C1414 (1) on the adjoint, rescaled to a contraction, and monotone convergence of the negative log distances after adding a fixed constant.
The supremum over \(F\) of the former bound is \(-\mathcal P(B)\), including infinity.
This proves (6).

### What the residues alone can certify

In both versions at fixed \(m\), deleting \(-U+n c_m\) from \(A\) costs at most
\(n(|c_m|+\log(6m(L+1)+1))\).
Thus the information transfer with \(m=1\) is quantitative.
For the noisy version [C2865](Yin_C_A2865_v1.md#residues-and-transfer-of-lower-bounds) applied to \(X^*X\) for the original square \(X\) permits the stronger finite surjectivity condition.
Its resulting selfadjoint matrix retains \(\mathcal P(X)\) with factor two and an effectively bounded correction.
For injective tests, [C2870 v2 (6)–(7)](Yin_C_A2870_v2.md#transfer-to-the-torsion-free-questions) gives the transfer using injective selfadjoint matrices constructed in this same way.
In particular the estimates needed in that argument are obtained on the injective lifts of injective Gram inputs.
Restriction to the countable subgroup generated by the support preserves the regular law, so there is no countability restriction in the two questions.

These identities leave open whether the earlier bounded carries reveal a uniformly bounded amount in excess of the kernel term.
The independence across sites concerns the residue field and does not assert independence from the earlier carries.

## Current assessment

[Selected decision](#decision-reviewed-carry-information)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded carry alphabets, exact digit laws, uniform conditional entropy comparisons and both lower-bound tests including the kernel correction. |
| argument | [Argument](#argument) | Integer characters and digit splitting, an input score estimate, conditional line entropy, rounding covariance and the limit in the random order. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Identity (1) on an injective stack or adjoint after rescaling. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Full row independence, residue surjectivity and effective transfer with the small spectrum retained. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Explicit transfer (6)–(7) for injective lifts using the rank lattice implications. |
| support | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Gaussian comparison and rescaling of the same regular distances. |
| support | [BCG14](../literature/pdf/BCG14--published.pdf#page=2) | General Fisher information and entropy comparisons on pp. 2–4. The estimates here are proved for the specified input sums. |

### Decision reviewed-carry-information

| Field | Value |
| --- | --- |
| date | 2027-01-01T04:43 |
| status | proved |
| reason | The estimates are uniform in the earlier set and use a bounded carry alphabet at each fixed input law. The exact attribution for (8) was checked separately in DCT91 after the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounded carry alphabets, exact digit laws, uniform conditional entropy comparisons and both lower-bound tests including the kernel correction. |
| argument | [Argument](#argument) | Integer characters and digit splitting, an input score estimate, conditional line entropy, rounding covariance and the limit in the random order. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Identity (1) on an injective stack or adjoint after rescaling. |
| dependency | [C2865](Yin_C_A2865_v1.md#decision-reviewed-signed-lifts) | Full row independence, residue surjectivity and effective transfer with the small spectrum retained. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Explicit transfer (6)–(7) for injective lifts using the rank lattice implications. |
| support | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Gaussian comparison and rescaling of the same regular distances. |
| support | [BCG14](../literature/pdf/BCG14--published.pdf#page=2) | General Fisher information and entropy comparisons on pp. 2–4. The estimates here are proved for the specified input sums. |
| support | [DCT91, Theorem 16 (34)](../literature/pdf/DCT91--published.pdf#page=10) | At dimension one this is exactly (8), as checked with the normalizations on pp. 1505 and 1508. The argument here proves it by a quantile map. |
| review | [R2861](../audits/reviews/Yin_R_A2861_v1.md#finding) | The full local proof and transfer with the stated order of limits. The review identified the need for the separate source check of (8). |
