---
author: Yin
---

# Sparse signed letters and interpolation after removing large coordinates

<a id="statement"></a>
<a id="scope"></a>
## Two sufficient conditions for almost sure convergence

A development agent prepared this argument for Yin on 2026-12-27.
The question in [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) concerns the actual Moore–Penrose convention, including every singular sample.
Use [the signed setting](Yin_C_F0715_v1.md#statement) except for the uniform bound on the raw entries.
In particular, for fixed affine pencils the finite and free operators are
\[
 R_n=D_{\rm out}(W)-C(W)Q(W)^\dagger B(W),\qquad
 R_\infty=D_{\rm out}(s)-C(s)Q(s)^{-1}B(s),
\]
where \(Q(s)\) is injective at the free standard semicirculars.
Keep independence within each size, real diagonals satisfying (D-trunc), centered strict upper entries with second absolute moment \(1/n\), and assume (L-off).
After the allowed common diagonal unitary change the off-diagonal entries on each active letter are real or purely imaginary with a fixed sign \(\sigma_j=+1\) or \(-1\), respectively.
Almost surely only \(o(n)\) sites have any nonzero negative-sign diagonal.
Use arbitrary coupling across sizes.
The signs and all the hypotheses can also be taken on deterministic subsequences, as in the bounded case.

Put \(\theta_j=1\) or \(\mathrm i\) according to the sign.
For each retained letter and unordered pair suppose the real raw variable \(Y=\sqrt n\,\bar\theta_j W_{j,il}\), \(i<l\), has a representation
\[
             Y=b_0+\eta_n\,q\chi\varepsilon/\sqrt p,\qquad
             \mathbb P(\chi=1)=p,\qquad \chi\in\{0,1\}.                 \tag{A}
\]
The fair sign \(\varepsilon\) is independent of the record \((b_0,q,\chi)\).
Use independent representations at different letters and unordered pairs.
The law of the record and the deterministic probability \(p\) can vary at each entry.
Require, for constants \(0<c<1<C\) and \(\nu,\rho\ge0\),
\[
         c\le q\le C\ \text{on }\{\chi=1\},\qquad
         p\ge c n^{-\rho},\qquad \eta_n\ge e^{-n^\nu}.
\]
The scale \(\eta_n\) is common to all these entries.
Take \(q=1\) when the switch is off.
The reversed orientation multiplies both the offset and the signed term by \(\sigma_j\), which can be absorbed in the fair sign for the latter.
Only the within-size product law matters for the proof, by extending any coupling with the conditional records on each realized entry.

Use either of the following additional conditions.

1. For some \(c_0>0\), every raw variable satisfies
\[
         \sup_{u\in\mathbb R}
             \mathbb P\{|Y-u|\le c_0 e^{-n^\nu}\}\le 1-c_0 .
                                                                    \tag{B}
\]
   Set \(\kappa=\nu\).
   This condition is automatic in (A) when \(\rho=0\), by conditioning on the record and taking \(c_0\) small.
2. In each column of each letter, all the oriented off-diagonal entries together take values in a deterministic set of at most \(C n^\ell\) numbers, for some \(\ell\ge0\).
   The set can differ across columns, letters and sizes.
   Set \(\kappa=\max(\nu,\rho+\ell)\).

In both cases require
\[
                              \kappa+\rho<1 .                          \tag{C}
\]
The conclusion is almost sure weak convergence of the eigenvalue probabilities of \(R_n\) to the Brown measure of \(R_\infty\), with algebraic multiplicity, weights \(1/(mn)\) at output order \(m\) and normalized free channel trace.
The mean probabilities and the potentials centered by their unit disk means have the [same limits](Yin_C_F0681_v1.md#statement) as in the bounded case.
No restriction is added to the triangular extensions or multiplicities of the fixed algebraic flag.

For instance let the real raw entries of each letter be centered standardized Bernoulli variables with success parameter \(r_n\in[c n^{-1/2+\delta},1/2]\), with fixed \(0<\delta<1/2\).
Use \(p=2r_n\) and a fair choice between the two atoms on the active component, with the other component concentrated at the more probable atom.
Then (A) holds with \(\eta_n=1\), \(q=1/\sqrt{2(1-r_n)}\).
The second condition permits \(\ell=0,\ \rho=1/2-\delta,\ \nu=0\), including the reflected entries.
The normalized entries are bounded in modulus by \(1/\sqrt{n r_n}\), giving (L-off).
The same reasoning allows a fixed number of different such success parameters per letter.

For a second example take arbitrary signed arrays satisfying the original variance and (L-off) hypotheses, with real raw variables \(Y_0\).
Use independent fair signs at the entries and put
\[
     Y=\sqrt{1-\eta_n^2}\,Y_0+\eta_n\varepsilon,\qquad
                     e^{-n^\nu}\le \eta_n\le 1,\qquad 0\le\nu<1 .
\]
This preserves centering, variance and (L-off), since an entry exceeding a fixed normalized threshold requires the original entry to exceed half that threshold eventually.
The first condition applies with \(p=1,\ q=1\).
In particular \(Y_0\) can be the centered standardized Bernoulli variable with parameter \(d_n/n\) for any \(d_n\to\infty\) with \(d_n\le n/2\).
The resulting laws have at most four atoms even for arbitrarily slow divergence and \(\eta_n=e^{-n^\nu}\).

<a id="argument"></a>
<a id="setup"></a>
## The site equations and the required replacement

Use [the stacked system and failures (1)–(3)](Yin_C_F0715_v1.md#levels), with the same ordinary set \(O=T^c\), source supports \(P\), \(O'=O\setminus P\), and the independent unmasked Gaussian lists \(G_0\) for the border.
In particular the number of columns of \(G_0\) is deterministically \(o(n)\).
At almost every fixed tuple of \(h\) levels, the stacked responses \(x_l\in\mathbb C^D\) solve the ordinary equations with drift \(\mathbb H_0\) and noises \(\mathbb H_j\).
Write \(g_0\) for the number of letters and
\[
    w_{lj}=\theta_j\mathbb H_j x_l,\qquad
    \mathscr U=\sum_{j>0}\mathbb H_j\mathscr T ,
\]
where \(\mathscr T\) is the space of target changes.
The drift sends \(\mathscr T\) into \(\mathscr U\).
For a nonzero target the scalar observation there gives
\[
 \#\{l\in O':\max_{j>0}|\lambda w_{lj}|
           \ge e^{-3(\log n)^3}\|\lambda|_{\mathscr U}\|\}\ge\beta n     \tag{D}
\]
for every row \(\lambda\), with a fixed \(\beta>0\) decreased to remove the source sites.
The proof of that observation uses (L-off) and the signed ideal on the [joint levels](Yin_C_F0681_v1.md#levels), before the bounded-entry estimate.
For \(S\) of \(\lfloor\tau n\rfloor\) failures with the assigned leaves outside \(S\), the exact correction on \(S\) has norm \(O(\sqrt n e^{-\gamma n/200})\) and takes values in \(\mathscr T\), for each fixed cost parameter \(\gamma>0\).
These estimates apply to the original samples, without conditioning on the existence of solutions.

We replace [the relative norm estimate and whitening](Yin_C_F0715_v1.md#cap).
In the sparse case the scalar components that are much larger than their quantiles can span a space of growing dimension.
We bound this dimension, include its generators in a Gram determinant and remove a sublinear number of sites before taking the independent rectangle.
The removal leaves a bound on the normalized columns that suffices for the polynomial count.

<a id="rectangle"></a>
## Controlling the largest coefficients of an exterior sum

Write \(W_j^\circ\) for the matrix with zero diagonal.
We can use \(\|W_j^\circ\|,\|G_0\|\le n^2\) eventually almost surely by the Frobenius second moment and summability.
Put \(H_n=n^{10}e^{n^\nu}\).
We need the following uniform test for some small fixed \(\delta>0\).
For every \(F\) of at most \(\delta n\) sites consider a scalar output on \(F^c\),
\[
           V_i=\sum_{j>0,l\in F}W_{j,il}a_{jl}+(G_0 z)_i .
\]
If \(|V_i|\le n^4\) on every such row, every coefficient of \(z\) has modulus at most \(H_n\).
In the first case every \(a_{jl}\) has modulus at most \(H_n\).
In the second case fewer than \(C_* n^\rho\) of the \(a_{jl}\) can exceed \(H_n\) in modulus.
These implications hold almost surely eventually, with coefficients allowed to depend on all data.

For fixed \(F\) and coefficients violating a conclusion, a single independent row has probability bounded below by a positive constant to have at least one real or imaginary component of modulus above \(2n^4\).
For a Gaussian coefficient condition on all other terms and use that its standard deviation after multiplication is at least \(H_n/\sqrt n\).
Under (B) condition on everything except a term with a large coefficient.
The preimage of the square of component bounds lies in a raw interval of radius at most \(3n^{4+1/2}/H_n<c_0e^{-n^\nu}\) eventually.
For the second case take any \(\lceil C_* n^\rho\rceil\) large terms.
The probability that at least one switch in (A) is on is at least \(1-e^{-c C_*}\).
Condition on their records and all signs except the first switched-on sign in the chosen list.
Its two possible contributions are separated by at least \(2c H_n e^{-n^\nu}/\sqrt n\), so at most one value passes the square test.
This gives a fixed positive lower probability in every case.

Here are the uniformity details, using [the copied-row argument](Yin_C_F0398_v1.md#spread).
For an actual violation approximate the coefficients by rational complex ones, keeping the strict violations and relaxing the output to the component bounds \(2n^4\).
Choose the first such witness from a fixed countable list.
In a second independent copy of the rows it fails the relaxed square test on at least \(c' n\) rows with conditional probability at least one half, for a fixed \(c'>0\), by independence and the preceding bounds.
Independently swap the two copies at each row.
For fixed samples the patterns of the square test over both copies number at most
\[
     \sum_{j=0}^{2g_0|F|+o(n)}\binom{8n}{j}.
\]
Indeed use the real hyperplanes for the component thresholds, with an arbitrarily small common contraction to move equalities inside while preserving failures.
The usual region bound follows by adding one hyperplane at a time and counting its cuts in the restricted arrangement.
For any pattern the probability after swapping that all first rows pass and at least \(c'n\) second rows fail is at most \(2^{-c'n}\).
For \(\delta\) sufficiently small this absorbs the pattern count and the choice of \(F\), whose combined logarithm is \(O(\delta\log(1/\delta)n)+o(n)\).
This proves the test.

<a id="quantile"></a>
## Exceptional contributions to a scalar response

For a scalar observation \(u_i=\lambda x_i\) on \(O'\), suppose that \(|u_i|\le1\) off at most \(\delta n/8\) sites.
Apply [the first noise quotient argument](Yin_C_F0715_v1.md#cap) only through the choice of the good observed sites, before its use of (5).
It requires no bounded raw entries.
More explicitly, on the fixed trace pair for \(D\) copies, let \(y_i\) denote the reduced input, \(b y_i=u_i\), and \(L_j\) the reduced coefficients, with \(j=0\) the drift.
The [two-type vector bound](Yin_C_F0494_v1.md#statement) on the [finite evaluation equations](Yin_C_F0622_v1.md#reconstruct) recovers the first noise quotient at bounded size off \(\delta n/8\) sites.
It uses \(\lfloor(1-\delta/3)n\rfloor\) observed sites and zero residual modulo the omitted columns on \(T'=T\cup P\) and the Gaussian lists, as in the cited proof.
On the remaining good observed sites \(b\) detects the common kernel of the \(L_j,\ j>0\), by minimality.
Thus \(\|y_i\|\le C\) on \(F^c\), for some \(F\supseteq T'\) of size at most \(\delta n\).

Write the reduced equations on \(O'\) as
\[
 L_0y_i+\sum_{j>0,l\in O'}W_{j,il}L_j y_l
              =\sum_{j>0,l\in T'}W_{j,il}d_{jl}+(G_0 Z)_i .           \tag{E}
\]
Use the preceding exterior test in each reduced output coordinate with \(a_{jl}=d_{jl}\) on \(T'\) and \(a_{jl}=-L_j y_l\) on \(F\setminus T'\).
Indeed on \(F^c\) the other terms of (E) have norm \(O(n^2\sqrt n)\), including the ordinary diagonals of modulus at most one.
The Gaussian coefficients are therefore at most \(H_n\) in modulus.
The same is true of the other coefficients except on a list of \(O(n^\rho)\) pairs \((j,l)\) in the second case.
There is no exceptional pair in the first case.

Because the reduced tuple admits an invertible substitution, its stacked drift and noises are injective.
Write \(b=\sum_{j\ge0}b_j L_j\) by finite-dimensional linear algebra.
Insert (E) for \(L_0 y_i\) in \(u_i=b y_i\) on all \(O'\).
The terms with bounded coefficients give a vector of norm at most \(n^{C'}e^{n^\nu}\), by the norm bounds above.
In the first case this is the whole observation.
In the second case the remaining terms are combinations with arbitrary scalar coefficients of at most \(O(n^\rho)\) columns of the \(W_j^\circ\), restricted to \(O'\), and at most \(O(n^\rho)\) coordinate vectors.
The latter account for exceptional contributions of \(L_j y_i\) without the matrix and with its diagonal, since those contributions occur only at the exceptional indices themselves.
Each restricted column is a linear combination of at most \(C n^\ell+1\) zero-one vectors by its list of possible values.
Hence the observation has the form
\[
                              u=tY+e,\qquad
    \|e\|\le n^{C'}e^{n^\nu},\qquad Y\in\{0,1\}^{k\times |O'|},
                \qquad k=O(n^{\rho+\ell}),                           \tag{F}
\]
where \(t\) is an unrestricted row.
In the first case use \(k=0\).
This decomposition will be used to select sites, with no union over \(Y\) in the conditional experiment.

<a id="gram"></a>
## Removing the large coordinates of one common normalization

Choose a small fixed \(\delta_0>0\) with
\[
             (D+1)\delta_0<\min(\delta/8,\beta/4).
\]
Begin with all sites of \(O'\).
Whenever a functional nonzero on the span of the remaining \(w_{lj}\) is nonzero on vectors from at most \(\delta_0 n\) remaining sites, delete those sites.
Each step drops dimension, so at most \(D\) steps occur.
Denote by \(B\) the final span and by \(r\) its dimension.
It contains \(\mathscr U\) by (D) and annihilators.
A zero target requires no prescription.
In the other cases \(r\ge1\) by the drift containment and the invertible substitution.

For a functional \(f\) on \(B\), let \(Q(f)\) be the \((\lfloor\delta_0 n\rfloor+1)\)-st largest value of \(\max_j |f w_{lj}|\) on the remaining sites.
This continuous homogeneous function is positive away from zero.
Choose \(r\) rows \(f_s\) with \(Q(f_s)\le1\) maximizing the absolute determinant in any basis of \(B\).
The constraint is compact and contains a neighborhood of zero.
Write \(A_0\) for the matrix of the chosen rows on \(B\).
By replacing a row with \(z A_0/Q(z A_0)\), for every nonzero row \(z\) we get
\[
                         Q(z A_0)\ge\|z\|_\infty .
\]
Extend the rows to the original space arbitrarily.
By (D) each restriction \(f_s|_{\mathscr U}\) has norm at most \(e^{3(\log n)^3}\).
Also each scalar observation \(f_s w_{lj}\), with \(s,j\) fixed, meets the hypothesis for (F), counting all the sites previously deleted as exceptions.

Take \(\tau\) so small that removing \(S\) and its assigned leaves costs at most \(\delta_0 n/8\) more sites.
Form \(V\) with columns \(A_0 w_{lj}\) over all remaining sites and letters.
On deleting up to \(\delta_0 n/4\) additional sites, the retained \(V\) satisfies \(VV^*\ge c_{\delta_0,r}n I_r\) by the lower bound on \(Q\).
By (F), stacking the finitely many indicator lists and padding by zero on the other letters gives
\[
           V=U Y+E,\qquad Y\in\{0,1\}^{k\times m},\qquad
           k=O(n^\kappa),\quad m\le g_0 n,\quad
                           \|E\|\le n^{C'}e^{n^\nu}.                  \tag{G}
\]
The matrix \(U\) may have arbitrarily large entries.
In the first case \(k=0\).

Fix \(\kappa<\kappa'<1-\rho\) and put \(t_n=n^{-1+\kappa'}\).
As long as some current column \(v\) has
\[
                         v^*(VV^*+I_r)^{-1}v>t_n,                     \tag{H}
\]
remove its site, deleting this column first and the other columns at the site next.
Restriction of a matrix always means keeping the corresponding columns in (G).
We show that this takes \(o(n)\) sites without using a bound on \(U\).
This is a variant of the [Gram determinant argument](Yin_C_F0404_v1.md#choice) with the exceptional terms retained during the comparison.

For the current columns put \(Z=\binom{Y}{V}\), \(L=\operatorname{ran}Y\) and
\[
       D_Z=\det\left(
            ZZ^*+\begin{pmatrix}0&0\\0&I_r\end{pmatrix}
                \ \bigg|\ L\oplus\mathbb C^r\right).
\]
This is positive on the indicated space.
The determinant-one shear \((y,v)\mapsto(y,v-U y)\) acts on that space and replaces \(V\) by \(E\) under congruence, preserving the added matrix.
Hadamard's inequality in orthonormal coordinates of \(L\) and the standard last coordinates thus bounds the initial logarithm by
\[
        O(k\log n)+O_r(\log n+n^\nu)=O(n^\kappa\log n).                \tag{I}
\]
For a deletion preserving \(L\), the determinant after deletion divided by its previous value is \(1-z^*M^{-1}z\), with \(z\) the deleted column of \(Z\) and \(M\) the displayed matrix restricted to that space before deletion.
By the quotient formula \(z^*M^{-1}z=\sup_{u\ne0}|u^*z|^2/(u^*Mu)\), this leverage dominates the expression in (H), using vectors supported on the last coordinates.
Such deletions never increase the determinant.
When (H) selected the column and the range is preserved, the ratio is at most \(e^{-t_n}\).

At a deletion dropping the dimension of \(L\), let \(d_0\) be the distance of its column of \(Y\) from the new range.
Then \(D_{\rm before}=d_0^2 D_{\rm after}\).
Indeed the matrix after deletion extended to the previous range has one zero row and column in an adapted orthonormal basis.
Adding the removed rank-one term gives this identity by expansion.
The product of \(D_{\rm final}\) and all these \(d_0^2\) is at least one.
To see this take a basis of the final \(L\) from the surviving columns of \(Y\).
Its squared volume is at most \(D_{\rm final}\) by Cauchy–Binet applied to \(Z\) with the \(r\) unit columns of the added matrix, using this basis and the unit columns.
Adjoin the range-dropping columns in reverse order.
Each step multiplies squared volume by \(d_0^2\), since the columns selected so far span exactly the range after that deletion.
The resulting integer columns are independent, so their squared volume is at least one by a nonzero integer minor.
This includes the empty basis with volume one.

Consequently even on any prefix of this process the number of selected sites is at most \(k+O(n^\kappa\log n)/t_n=o(n)\), by (I) and the ratios for range-preserving deletions.
The lower bound \(VV^*\ge c_{\delta_0,r} n I_r\) therefore persists.
At termination every column satisfies \(v^*(VV^*)^{-1}v\le2t_n\).
This also proves that the span \(B\) did not change in this step.

<a id="normalize"></a>
## Choosing the columns for the independent rectangle

Choose \(J_1\) of \(\lfloor\lambda_0 n\rfloor\) remaining sites, for any sufficiently small fixed \(\lambda_0>0\).
It can be chosen so that the subsum of \(VV^*\) there dominates a fixed positive multiple of \(VV^*\).
Indeed the columns after multiplication by \((VV^*)^{-1/2}\) have total Gram sum \(I_r\) and each squared norm at most \(2t_n\).
For a uniform sample of sites without replacement the matrix sum has expectation at least \((\lambda_0/2)I_r\).
For each unit vector the variance of the corresponding quadratic form is bounded by the sum of squares of the site contributions, at most \(2g_0 t_n\), since the inclusion indicators are negatively correlated.
A fixed fine net suffices in fixed dimension because the whole sum is \(I_r\).
In particular, writing \(V_{J_1}\) for the selected columns and
\[
               A=\sqrt n\,(V_{J_1}V_{J_1}^*)^{-1/2} A_0 ,
\]
we have for the new coordinates \(v_{lj}=A w_{lj}\) on \(J_1\)
\[
 \frac1n\sum_{l\in J_1,j>0}v_{lj}v_{lj}^*=I_r,\qquad
 \max_{l,j}\frac{\|v_{lj}\|}{\sqrt n}\le C_{\lambda_0} n^{-(1-\kappa')/2},
 \qquad
                  \|A|_{\mathscr U}\|\le e^{4(\log n)^3}.             \tag{J}
\]
The last estimate uses the uniform lower bound on the Gram sum before sampling and the restriction estimate for \(A_0\).
We need no conditioning bound on \(A\) away from \(\mathscr U\).
All discarded sites in the selection except \(T\) still belong to the old equations.
Only the choice of \(J_1\) enters the cost in those equations.

<a id="table"></a>
## Conditional scales and the real coordinates

Set
\[
        \zeta=(1-\kappa'-\rho)/2>0,\qquad a=\zeta/5 .
\]
Use the [level count and exact correction](Yin_C_F0715_v1.md#levels) with this \(a\), so that \(a h c_*>4(k_0+1)\) for support bound \(k_0\) and the positive width margin \(c_*\) there.
These constants can be fixed before the fractions \(\delta_0,\tau,\lambda_0\).
The same is true of the width and all packet counts in the [ordered comparison](Yin_C_F0715_v1.md#conclusion).

For fixed site sets with \(I=O\setminus J_1\), expose the entries outside the rectangle from \(I\) to \(J_1\) and its reflection, the Gaussian lists and the auxiliary edge records outside the rectangle.
Within the rectangle first expose the records of (A), leaving the fair signs independent.
The changes in the leaf equations use only exposed records, since \(S\) and all its leaves are in \(I\).
All conditional experiments are for prescribed sets before imposing any of the preceding tests.
As usual we take a union over choices afterwards.

Use [the real decomposition (8)](Yin_C_F0715_v1.md#table) with the **nominal** covariance from the vectors \(v_{lj}/\sqrt n\) in (J), before multiplication by the switches or amplitudes.
That is, diagonalize the sum of their real outer products on \(\mathbb R^{2r}\) and keep the \(R\) real unit eigenvectors with eigenvalues at least \(n^{-4a}\).
Writing \(L\) for the complex matrix of these vectors multiplied by the corresponding square roots, decompose
\[
             v_{lj}/\sqrt n=L a_{lj}+c_{lj},
       \quad a_{lj}\in\mathbb R^R,\qquad c_{lj}\in\mathbb C^r .
\]
Here \(a_{lj}\) is the list of kept real coordinates divided by the square roots of their eigenvalues.
As in that argument \(r\le R\le2r\) and \(LL^*\ge (1-2r n^{-4a})I_r\), since summing with all real eigenvectors would give \(I_r\) by (J).
In particular \(L\) has a complex right inverse of norm at most two.
We have
\[
 \begin{aligned}
 &\sum a_{lj} a_{lj}^{\mathsf T}=I_R,\qquad
      \sum\|c_{lj}\|^2\le2r n^{-4a},\\
 &\max\big(\|a_{lj}\|,\ n^{2a}\|c_{lj}\|\big)
                             \le C n^{-(1-\kappa')/2+2a}.             \tag{K}
 \end{aligned}
\]
The index of the maximum ranges over all \(l\in J_1,j>0\).

At row \(i\) put \(s_{il,j}=q_{il,j}\chi_{il,j}/\sqrt{p_{il,j}}\), using the notation of (A).
Given any fixed \(\delta_1>0\), with failure smaller than \(e^{-B_1 n\log n}\) for every fixed \(B_1>0\) eventually, the following holds simultaneously for all lists meeting (K).
Outside fewer than \(\delta_1 n/2\) rows depending on the lists,
\[
   c' I_R\le \sum_{l,j}s_{il,j}^2 a_{lj}a_{lj}^{\mathsf T}\le C' I_R,
   \qquad
         \sum_{l,j}s_{il,j}^2\|c_{lj}\|^2\le C'n^{-4a}.               \tag{L}
\]
Indeed first fix the lists and replace \(q\) by one, using its lower and upper bounds after the estimate.
Test the first sum on any fixed unit real vector, and sum the squares of the second list after multiplying each vector by \(n^{2a}\).
These scalar sums have expectations one and at most \(2r\), respectively.
Each nonnegative independent summand is bounded by \(C n^{-(1-\kappa')+4a+\rho}=C n^{-6a}\).
For independent terms in \([0,M]\) with total expectation bounded by a fixed constant, the exponential Markov bound on a fixed positive absolute deviation is \(2 e^{-c/M}\).
Indeed convexity bounds their exponential moments at \(t/M\) by the product of \(1+(\mathbb E X/M)(e^t-1)\) for the individual summands \(X\).
Take a sufficiently small fixed \(t\) of either sign and use \(e^t-1-t=O(t^2)\).
Use a fixed fine net of the unit sphere to get the first matrix estimate with bounds, for example, \(1/2\) and \(2\) before restoring \(q\).
Independence of the rows then gives failure on \(\delta_1 n/2\) rows at cost at most \(2^n e^{-c_{\delta_1} n^{1+6a}}\).
The admissible lists have bounded total Euclidean norm in \(O(n)\) real parameters.
A net within them of mesh \(n^{-4}\) costs \(\exp(O(n\log n))\).
Since \(\max s_{il,j}^2\le C n^\rho\), passing from the net to all lists preserves (L) with adjusted constants.

<a id="sums"></a>
## Sampling the remaining signs

Conditional on all the records in the rectangle, use the row sums
\[
  Z_i=\sum_{l,j}\varepsilon_{il,j}s_{il,j}v_{lj}/\sqrt n
       =L z_i+e_i,\qquad
   z_i=\sum_{l,j}\varepsilon_{il,j}s_{il,j}a_{lj},\qquad
   e_i=\sum_{l,j}\varepsilon_{il,j}s_{il,j}c_{lj}.
\]
Absorb a reflection sign into the fair sign when necessary.
For each fixed list and each row satisfying (L), the largest coefficient of \(z_i\) is \(O(n^{-3a})\) by (K).
Its real covariance is bounded above and below by (L).
For \(d_n\) the largest odd positive integer at most \(n^a\), this gives
\[
     \sup_{u\in\mathbb R^R}
      \mathbb P\{\|z_i-u\|_\infty\le4/d_n\mid\text{records}\}
                              \le C d_n^{-R}.                         \tag{M}
\]
Indeed on \(\|t\|\le c'' n^{3a}\) the product of the characteristic functions of the signs in modulus is at most \(e^{-c'''\|t\|^2}\), by the quadratic bound on cosine, the coefficient maximum and the covariance lower bound.
Use the [Gaussian majorant of (10)](Yin_C_F0715_v1.md#table) with frequency \(d_n G\) for standard real Gaussian \(G\).
Its integral is \(O(d_n^{-R})\) and its frequency tail beyond the indicated range is smaller.
The exponential moment bound \(\cosh t\le e^{t^2/2}\) and the upper bounds in (L) give
\[
           \|z_i\|_\infty\le C\log n,\qquad
             \|e_i\|\le C n^{-2a}\log n                              \tag{N}
\]
outside probability \(e^{-c(\log n)^2}\).

For \(M_1=d_n^R\) independent copies of each row of signs use the [occupancy and net estimate after (10)](Yin_C_F0715_v1.md#table).
Explicitly, (M) bounds the expected number of copies in each cube of side \(4/d_n\) by a constant.
The binomial bound at \(\lceil(\log n)^2\rceil\) pays for a polynomial grid of mesh \(1/d_n\) covering the range in (N).
The failures in (N) may be summed over the polynomial number of copies.
Thus outside \(e^{-c'(\log n)^2}\) probability for each fixed list and row satisfying (L), every cube of side \(1/d_n\) contains \(O((\log n)^2)\) centers \(z_i\) among its copies and every copy satisfies (N).
For the conditional net argument use the mesh \(n^{-4}\) again and test a net point only on the rows where it satisfies (L) with slightly relaxed constants.
Independence gives failure on \(\delta_1 n/2\) of those rows at cost at most \(2^n e^{-c_{\delta_1} n(\log n)^2}\), absorbing the net.
Every point in (K) close to this net point on a row satisfying (L) indeed gives the relaxed test at the net point.
The perturbation of the sums on each copy is at most \(C n^{(1+\rho)/2-4}\) by Cauchy–Schwarz.
This is negligible for (N) and for the slack in the side lengths of the grid.
Consequently the uniform table assertion, with the errors (N), holds off at most \(\delta_1 n\) rows for each list.
Its failure probability, including the switch test, beats \(e^{-B_1 n\log n}\) for any fixed \(B_1>0\), conditional on the old data outside the rectangle.
This order permits the response lists to depend on the actual entries.

<a id="count"></a>
## The complex equations and probability bound

Use the [corrected equations (11)–(14)](Yin_C_F0715_v1.md#equations) with the following changes.
The exposed offsets on the rectangle are now present.
Write \(b_{il,j}\) for the corresponding \(b_0\) in (A), using its oriented sign.
For each good row of the table replace (12) there by
\[
 F_i-(\mathbb H_{I,I}x'_I)_i
       -\frac1{\sqrt n}\sum_{l\in J_1,j>0}
                       b_{il,j}\theta_j\mathbb H_j x_l
                                   =P_0 u_i ,                         \tag{O}
\]
where \(F_i\) is the original source with corrections and \(x'_I\) the responses corrected on \(S\).
Include the \(D|J_1|\) extra complex variables \(x_l\) from this sum.
Before the correction the left side equals \(\eta_n A^{-1} Z_i\) for the designated copy.
Use the common matrix \(P_0=\eta_n A^{-1}L\) at the witness, leaving it free in the polynomial count.
After correction the change on the left belongs to \(\mathscr U\) and applying \(\eta_n^{-1} A\) to it costs at most
\[
         n^{C} \exp(n^\nu+4(\log n)^3-\gamma n/200),
\]
using the old matrix norm bound and (J).
Since \(\nu<1\), this is exponentially small.
The complex right inverse of \(L\) absorbs both this error and the discarded term in (N), giving
\[
                       \|u_i-z_i\|\le C n^{-2a}\log n .                \tag{P}
\]
The Jacobian rank lower bound (14) there is unchanged.
The old \(x'_I\) coefficient is unchanged, and the independent changes along each target vector on \(S\) still cancel in (O) by varying \(u_i\), since \(\operatorname{ran}P_0=B\).
The \(x_l\) on \(J_1\) can be held fixed in this differential.

Apply [the polynomial evaluation argument (15)–(18)](Yin_C_F0715_v1.md#rank).
In each polynomial (16) there, use the fixed copy coefficients \(\varepsilon_{il,j}s_{il,j}\) and the same \(R g_0 |J_1|\) free complex list variables \(a_{lj}\).
All coefficients involving \(q,\chi,p\) in these polynomials were exposed before taking the copies.
The centers in the witness rows are real.
After division by the logarithmic factor in that polynomial, (P) gives errors \(O(n^{-2a})\), whose product with \(d_n\) tends to zero as needed for the estimate on the sine polynomial.
The diagonal lower bound and squared row sum (17) thus hold with the same logarithmic losses.
Taking powers of the equations uses (O), of degree at most two with old coefficients common to all the words.
This gives the same monomial count with the additional \(D|J_1|\) variables.

Thus the logarithm of the successful fraction in [the word count (19)](Yin_C_F0715_v1.md#probability) is bounded by
\[
 \big[-h c_* |S|+D\delta_1 n+(2D+R g_0)|J_1|+o(n)\big]\log d_n
                                                   +O(n\log\log n).
\]
Choose \(\delta_1,\lambda_0\) sufficiently small after \(\tau\), as well as the fixed fractions for the sublinear costs.
The bracket is then at most \(-3h c_*|S|/4\).
The count is uniform over the finitely many \(r,R\).
Each word has the conditional law of the original signs.
Averaging the fraction and charging the failed tables including the switch tests gives probability at most \(\exp(-a h c_*|S|\log n/2)\) eventually for each fixed choice of sets and assignments.
Their total cost is \(n^{k_0|S|}\exp(O(n))\), since the leaf indices are paid once over the \(h\) levels.
The resulting bound is summable.
No choice made by the quantile or Gram construction is used in the polynomial count apart from the set \(J_1\), the dimension choices and already counted witness variables.

The [product area, ordered changes and transfer](Yin_C_F0715_v1.md#conclusion) now apply with this \(a,h\).
In particular, first choose the widths and packet length for \(A_n=\lfloor\sqrt n\rfloor\) and \(B_*=12\) there.
Then use twice that packet length for \(k_0\) and choose \(h\).
The common ideal action and the observation tests at almost every tuple require no increase in the single-level width.
The simultaneous prescription hence allows the two leaf equations at the actual alternative on the same direction in both orientations, with separate small area exceptions for each assignment.
The signed coefficients and omitted diagonal conventions are unchanged in both endpoint orders.
The ordered changes use the original (L-off) construction and do not require its marks to coincide with the switches of (A).
The [determinant comparison](Yin_C_F0681_v1.md#determinants) uses the original three groups and their Gaussian border, so the resulting measure statement concerns every size of the specified Moore–Penrose realization.

<a id="limit"></a>
## A limitation of uniform estimates on the full row sums

Here is a test of the exponent \(1/2\) for the second condition with two fixed values per column.
Take homogeneous Bernoulli success probabilities \(p_n\) satisfying
\[
            n p_n\to\infty,\qquad
                   n p_n^2\le n^{o(1)}
\]
without prescribing a lower bound on the rate of divergence.
Use one positive-sign letter \(W\) with centered standardized Bernoulli entries divided by \(\sqrt n\), and zero diagonal.
These arrays satisfy (L-off).
On the allowed ordinary solutions it is possible for **every** retained column set of fixed positive fractional size to have a linear functional of its normalized row sum with concentration \(n^{-o(1)}\) at exponentially small width.
This prevents a direct extension of the [uniform estimate (10)](Yin_C_F0715_v1.md#table) for independent copies of the full entry laws in this range.

Use \(D_{\rm out}(x)=x,\ B=C=0\) and
\[
                    Q(x)=\begin{pmatrix}1&x\\0&1\end{pmatrix}.
\]
In the [raw upper triangular order](Yin_C_F0681_v1.md#targets) the middle group has the scalar nonconstant block \(x-z\) and the displayed denominator.
At nonreal levels the ordinary unbordered systems are invertible, by the triangular structure, the invertible drift on the denominator diagonal and Hermitian symmetry of the ordinary letter.
Take the initial omissions to contain the first \(2k\) sites, where \(k=\lceil n/\sqrt{n p_n}\rceil=o(n)\), as allowed by enlarging the deterministic sublinear prefix.
For \(l>2k\) put \(M_{lt}\) for the actual Bernoulli indicator on the unordered pair and define
\[
       B_n=e^n,\qquad
       u_l=\sum_{t=1}^k B_n^t (M_{l,2t}-M_{l,2t-1}) .
\]
On \(O\) this vector belongs to the omitted column space, since the drift offsets of each pair cancel and the normalizing constants are common.

Use one of the primary sparse sources \(f\) with the identity drive.
For its column at the second denominator output in the middle group add the correction \(u\) at this output only.
All other corrections can be zero.
The last group then vanishes, and the second denominator input in the middle group equals \(f+u\).
The first denominator output of the noise coefficient acting on this solution therefore equals \(u_l\) on \(O'\).
In particular \(u_l\) is a complex linear functional of the full noise image \(w_{l1}\) in (D).
The same is true after the fixed input and output basis changes since arbitrary linear combinations of the identity-drive columns are allowed and the omitted corrections transform with them.
One can insert this choice in one summand of the joint system, using the other ordinary solutions unaltered.
Any bounded number of distinct available coordinate sources meets the support and least stretch conditions.

Put \(L_n=np_n+\log n\).
Almost surely all but \(o(n)\) sites \(l>2k\) have at least one unequal pair, and eventually each \(t\) has at most \(C L_n\) sites with an unequal pair.
Indeed each pair differs with probability \(2p_n(1-p_n)\ge p_n\) eventually, giving probability at most \(e^{-k p_n}=o(1)\) of no difference at a specified site.
The no-difference indicators on distinct sites are independent, so exceeding any fixed positive fraction costs exponentially small probability by exponential Markov.
For the upper counts the exponential moment at one is bounded by \(\exp(2(e-1)n p_n)\).
Taking a large constant in \(C L_n\) therefore gives summability even after the union over \(t\).
Both conclusions hold before the ordinary sets and the sources are chosen.

For any fixed \(\lambda_0>0\), take any \(J\subseteq O'\) with \(|J|\ge\lambda_0 n\) and let \(t_*\) be the highest differing pair index among sites in \(J\).
Writing \(b_l=M_{l,2t_*}-M_{l,2t_*-1}\), we have
\[
      B_n^{-t_*}u_l=b_l+O(e^{-n}),\qquad
      b_l\in\{0,\pm1\},\qquad
      1\le m_*=\sum_{l\in J}|b_l|\le C L_n .
\]
In particular the largest normalized scalar coefficient
\(\max_{l\in J}|u_l|/\|u_J\|_2\) is at least \(c/\sqrt{L_n}\).
Freeze the coefficients and use an independent row of full raw entries
\(\xi_l=(M'_l-p_n)/\sqrt{p_n(1-p_n)}\).
For \(Z_*=\sum_{l\in J}\xi_l u_l/\|u_J\|_2\), the quantity
\[
          \frac{B_n^{t_*}}{\|u_J\|_2\sqrt{p_n(1-p_n)}}
                       \sum_{l\in J} b_l(M'_l-p_n)
\]
approximates \(Z_*\) to within \(e^{-n/2}\) eventually, by the coefficient error and polynomial raw bound.
The integer variable \(\sum b_l M'_l\) has variance at most \(m_* p_n\).
By Chebyshev's inequality at least half the probability lies in an interval containing at most \(C(1+\sqrt{m_*p_n})\) integers.
Some interval of radius \(e^{-n/2}\) hence captures at least \(c/(1+\sqrt{L_n p_n})=n^{-o(1)}\) of \(Z_*\).

For completeness, in any complex whitening on the full span on \(J\) the normalized combination \(Z_*\) is a unit complex row applied to the whitened sum, by the covariance identity.
It is real.
If we decompose the sum into kept real coordinates \(z\in\mathbb R^R\) of identity covariance and a discarded term of mean squared norm \(O(n^{-4a})\) as above, the real part of this row on the retained matrix gives a functional of norm at least \(1/2\) for large \(n\).
This follows by the triangle inequality in second moment, since \(Z_*\) has variance one.
With probability \(1-O(n^{-2a})\) the discarded term has norm at most \(n^{-a}\).
A uniform \(O(d_n^{-R})\) bound on the mass of cubes of side \(1/d_n\) for \(z\), with \(d_n\) of order \(n^a\), would contradict the preceding concentration.
Indeed inside the ball of radius \(d_n^{1/(2R)}\) any such slab of width \(O(1/d_n)\) can be covered by \(O((d_n^{1+1/(2R)})^{R-1})\) cubes of that side, by solving for a coordinate with functional coefficient bounded away from zero.
The complement has probability \(O(d_n^{-1/R})\) by the second moment.
The total bound would decay at a fixed polynomial rate.

The same issue prevents using (L) and (M) together after the specific Bernoulli exposure \(p=2p_n,\ \eta_n=1\) from the first example.
In that representation almost surely eventually every column has at most \(C L_n\) switches on, by the same exponential moment estimate with Bernoulli probabilities \(2p_n\).
This statement also precedes the choice of \(J\).
For each \(J\), the total number of switches from all rows into the \(m_*\) indices with \(b_l\ne0\) is at most \(C L_n^2\).
Outside at most \(n/\log n\) rows there are thus at most \(C L_n^2\log n/n+1=n^{o(1)}\) such switches per row.
On fixing the list and the exposed switches, take fresh copies of the signs.
In these rows the leading scalar sum in the preceding approximation is now a common multiple of a sum of at most \(n^{o(1)}\) fair signs, since \(q\) and \(p\) are common and the nonzero \(b_l\) equal \(\pm1\).
Here one uses just the random sign term of (A), with the exposed offsets removed, on rows outside \(J\).
The error from the other coefficients remains at most \(e^{-n/2}\) since \(1/\sqrt p\) is polynomially bounded.
The sum has an atom of mass at least \(n^{-o(1)}\) before this error, by counting its possible values.

For the nominal whitening of that \(J\), the same scalar functional on the kept coordinates has norm at least \(1/2\) by the nominal variance calculation.
On any such row satisfying (L) its kept vector has bounded conditional second moment and the discarded term has conditional mean squared norm \(O(n^{-4a})\).
The slab argument would therefore contradict (M) on the row.
This applies to copies of the signs with the coefficient list frozen even if the original list depended on the data.
It rules out this particular pair of conditional estimates on a positive fraction of rows for the example.

This example uses arbitrary corrections permitted by the ordinary equations.
The chosen correction need not occur in the actual inverse of this pencil, which has an invertible denominator and selfadjoint output.
It obstructs the indicated tests uniformly over the allowed ordinary solutions, without refuting the simultaneous prescription, the spectral limit or a different exposure of the entries.
The pure two-point problem at and below the indicated power threshold is left open by this argument.

## Current assessment

[Selected decision](#decision-sparse-signed-reviewed)

## Assessment history

### Decision sparse-signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:42 |
| status | open |
| reason | A quantile normalization and an augmented determinant give a proposed extension to sparse signed inputs, with an explicit limitation of the row tests. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays with a fair conditional choice](#statement) | Give two sparse sufficient conditions, examples, and [the obstruction for the auxiliary row sums](#limit). |
| argument | [Ordinary equations](#argument) | Use the simultaneous correction on a tuple of levels. |
| argument | [Quantile estimate](#quantile) | Reduce exceptional scalar observations to a finite family of indicator rows. |
| argument | [Column removal](#gram) | Use the augmented Gram determinant even for unbounded coefficients. |
| argument | [Conditional row test](#table) | Expose the switches before using independent fair signs and a uniform table test. |
| argument | [Evaluation rank](#count) | Retain every offset and count the shared column variables once. |
| argument | [Two-point example](#limit) | Exhibit admissible corrections where uniform polynomial concentration bounds fail. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular evaluation problem and exact sample convention. |
| dependency | [the signed setting](Yin_C_F0715_v1.md#statement) | Retain its setup, apart from the raw entry bound. |
| dependency | [same limits](Yin_C_F0681_v1.md#statement) | Specify the mean weak and centered potential conclusions. |
| dependency | [level count and exact correction](Yin_C_F0715_v1.md#levels) | Keep the joint equations and allowed corrections. |
| dependency | [joint levels](Yin_C_F0681_v1.md#levels) | Control the target space of the joint normalized tuple. |
| dependency | [the first noise quotient argument](Yin_C_F0715_v1.md#cap) | Use the first quotient only, before its uniform norm estimate. |
| dependency | [the copied-row argument](Yin_C_F0398_v1.md#spread) | Count cell patterns for an independent copy of the rows. |
| dependency | [two-type vector bound](Yin_C_F0494_v1.md#statement) | Use the vector bound on the observed and unobserved parts. |
| dependency | [finite evaluation equations](Yin_C_F0622_v1.md#reconstruct) | Pass to the finite trace equations at regular levels. |
| dependency | [Gram determinant argument](Yin_C_F0404_v1.md#choice) | Track the deletion costs by a determinant ratio. |
| dependency | [product area, ordered changes and transfer](Yin_C_F0715_v1.md#conclusion) | Use the ordered comparisons and the product area argument. |
| dependency | [uniform estimate (10)](Yin_C_F0715_v1.md#table) | Take real retained coordinates and test simultaneous occupancy. |
| dependency | [corrected equations (11)–(14)](Yin_C_F0715_v1.md#equations) | Check the differential rank after adding the exposed offsets. |
| dependency | [the polynomial evaluation argument (15)–(18)](Yin_C_F0715_v1.md#rank) | Use the polynomial rank comparison with the same list variables. |
| dependency | [the word count (19)](Yin_C_F0715_v1.md#probability) | Use the word count with one leaf assignment for all levels. |
| dependency | [determinant comparison](Yin_C_F0681_v1.md#determinants) | Return to the actual bordered matrices on every size. |
| dependency | [raw upper triangular order](Yin_C_F0681_v1.md#targets) | Locate the denominator source with an admissible omitted correction. |

### Decision sparse-signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:50 |
| status | proved |
| reason | The independent review verifies the removal by an augmented Gram determinant, the two stages of conditioning and the polynomial count. It also checks both obstructions in the example on the allowed ordinary solutions, which does not establish a spectral obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays with a fair conditional choice](#statement) | Give two sparse sufficient conditions, examples, and [the obstruction for the auxiliary row sums](#limit). |
| argument | [Ordinary equations](#argument) | Use the simultaneous correction on a tuple of levels. |
| argument | [Quantile estimate](#quantile) | Reduce exceptional scalar observations to a finite family of indicator rows. |
| argument | [Column removal](#gram) | Use the augmented Gram determinant even for unbounded coefficients. |
| argument | [Conditional row test](#table) | Expose the switches before using independent fair signs and a uniform table test. |
| argument | [Evaluation rank](#count) | Retain every offset and count the shared column variables once. |
| argument | [Two-point example](#limit) | Exhibit admissible corrections where uniform polynomial concentration bounds fail. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular evaluation problem and exact sample convention. |
| dependency | [the signed setting](Yin_C_F0715_v1.md#statement) | Retain its setup, apart from the raw entry bound. |
| dependency | [same limits](Yin_C_F0681_v1.md#statement) | Specify the mean weak and centered potential conclusions. |
| dependency | [level count and exact correction](Yin_C_F0715_v1.md#levels) | Keep the joint equations and allowed corrections. |
| dependency | [joint levels](Yin_C_F0681_v1.md#levels) | Control the target space of the joint normalized tuple. |
| dependency | [the first noise quotient argument](Yin_C_F0715_v1.md#cap) | Use the first quotient only, before its uniform norm estimate. |
| dependency | [the copied-row argument](Yin_C_F0398_v1.md#spread) | Count cell patterns for an independent copy of the rows. |
| dependency | [two-type vector bound](Yin_C_F0494_v1.md#statement) | Use the vector bound on the observed and unobserved parts. |
| dependency | [finite evaluation equations](Yin_C_F0622_v1.md#reconstruct) | Pass to the finite trace equations at regular levels. |
| dependency | [Gram determinant argument](Yin_C_F0404_v1.md#choice) | Track the deletion costs by a determinant ratio. |
| dependency | [product area, ordered changes and transfer](Yin_C_F0715_v1.md#conclusion) | Use the ordered comparisons and the product area argument. |
| dependency | [uniform estimate (10)](Yin_C_F0715_v1.md#table) | Take real retained coordinates and test simultaneous occupancy. |
| dependency | [corrected equations (11)–(14)](Yin_C_F0715_v1.md#equations) | Check the differential rank after adding the exposed offsets. |
| dependency | [the polynomial evaluation argument (15)–(18)](Yin_C_F0715_v1.md#rank) | Use the polynomial rank comparison with the same list variables. |
| dependency | [the word count (19)](Yin_C_F0715_v1.md#probability) | Use the word count with one leaf assignment for all levels. |
| dependency | [determinant comparison](Yin_C_F0681_v1.md#determinants) | Return to the actual bordered matrices on every size. |
| dependency | [raw upper triangular order](Yin_C_F0681_v1.md#targets) | Locate the denominator source with an admissible omitted correction. |
| review | [Independent review](../audits/reviews/Yin_R_F0723_v1.md#finding) | Independent review of the sparse signed sufficient conditions and the limitations of uniform tests on two-point rows. |
