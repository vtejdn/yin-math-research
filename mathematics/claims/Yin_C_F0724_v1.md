---
author: Yin
---

# Sparse signed inputs using the equations at every site of the bordered inverse

<a id="statement"></a>
## Polynomially many effective choices on a row

In [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the signed setting](Yin_C_F0715_v1.md#statement) with zero diagonals, replacing the bound on raw entries by the assumptions below.
In particular use independent Hermitian arrays with centered strict upper entries of second absolute moment \(1/n\) satisfying (L-off), and arbitrary coupling across sizes.
After the common deterministic diagonal unitary change use for each active letter
\[
           W_{j,il}=\theta_j Y_{j,il}/\sqrt n,\qquad
                  \theta_j\in\{1,{\rm i}\},\qquad i<l ,
\]
where the raw entries \(Y\) are real with second moment one, and use Hermitian reflection with transpose signs \(\sigma_j=\theta_j^2\).
Use deterministic subsequences with fixed signs if needed.

Assume that for fixed \(0\le\nu<\delta<1\), constants \(c,C>0\) and a common deterministic scale \(\eta_n\ge e^{-n^\nu}\), each \(Y\) has a representation
\[
       Y=b+\eta_n Z,\qquad \mathbb E[Z\mid\mathcal D]=0,\qquad
            c\le\mathbb E Z^2\le C,\qquad
                       |Z|\le C n^{(1-\delta)/2}.                       \tag{A}
\]
Here \(\mathcal D\) is an exposed record including the real offset \(b\).
Use independent representations at distinct pairs and letters within each size.
The conditional variance may vanish and no conditional lower bound is imposed.
It suffices to have these representations in law, extending the given arrays by sampling the conditional records on each realized value.
Suppose in addition that **either** of the following holds.

* The raw entries at each size lie almost surely in a common deterministic set of at most \(n^{o(1)}\) real numbers.
  All fixed triangular extensions, multiplicities and noiseless factors are allowed.
* Every strict factor of the [three groups \(Q^*,M_z,Q^*\)](Yin_C_F0628_v1.md#actions) carries a nonzero noise coefficient, using the generic spectral parameter for \(M_z\).
  Here the raw entries may have arbitrary supports.

Then for the fixed affine realization with \(Q(s)\) injective at the free standard semicirculars, the eigenvalue probabilities of
\[
     D_{\rm out}(W)-C(W)Q(W)^\dagger B(W)
\]
converge almost surely weakly to the Brown probability of \(D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)\).
Use the actual Moore–Penrose convention through every size, the affiliated inverse at \(s\), normalized free channel trace and finite weights \(1/(mn)\) with algebraic multiplicity for output order \(m\).
The event is for each fixed realization and all bounded continuous tests together.
The mean probabilities and centered potentials have [the same conclusions](Yin_C_F0681_v1.md#statement) as in the signed comparison.

In particular take centered standardized Bernoulli variables with parameters \(p_{j,il}\) in \([n^{-1+\delta},1/2]\), with at most \(n^{o(1)}\) distinct parameters at a size, including the case of one \(p_n=d_n/n\).
Use \(Z=Y,\ \eta_n=1\) and \(b=0\).
The normalized entries have modulus at most \(n^{-\delta/2}\), giving (L-off).
This includes every fixed power \(d_n\ge n^\delta\) in the sparse range and allows different parameters on different sites.
For the second alternative even the count of parameters is unnecessary.
More generally, (A) at unit scale follows if the variance of the raw variables has a uniformly positive contribution on \(|Y|\le C_0 n^{(1-\delta)/2}\).
Expose the indicator of the complement and there the full value.
On the truncated event keep the centered conditional variable and on the complement use \(Z=0\).
The removed conditional mean costs \(o(1)\) in second moment because \(\mathbb E Y=0\), the complement has probability \(o(1)\) and \(\mathbb E Y^2=1\).

The [obstruction for ordinary solutions](Yin_C_F0719_v1.md#limit) uses many freely weighted omitted columns.
Here the omitted sites themselves satisfy equations.
The full-equation argument and the paired-row test for one Bernoulli parameter were developed for Yin on 2026-12-27.
We give the more general independent-row estimate and retain the paired-row test to locate its limitation.

<a id="argument"></a>
<a id="system"></a>
## Full equations and the first exceptional set

Use [the three groups, border and identity drives](Yin_C_F0681_v1.md#targets) and [the simultaneous test on translated levels](Yin_C_F0715_v1.md#levels).
Fix the number \(h\) of levels, the width \(b\), all support bounds and almost every tuple of levels as there.
All dimensions other than the site and border sizes are fixed.
Use \(g_0\) letters and the stacked channel dimension \(D=h b d_*\).
For the prescription we restrict the lists of ordinary solutions to restrictions of full solutions
\[
 \mathbb H_0 x_i+\sum_{j>0,l\in[n]} W_{j,il}\mathbb H_j x_l
                 = f_i+(G_0 Z)_i,\qquad i\in[n].                    \tag{1}
\]
The drive \(f\) has support \(P\) of bounded cardinality on available sites with the prescribed primary sources.
The full unmasked Gaussian matrix \(G_0\) consists of the scalar columns of the deterministic prefixes of \(U,\bar V\) in the two orientations of the border.
Its entries are independent circular Gaussians of second absolute moment \(1/n\), independent of the arrays, and its width is \(o(n)\).
All coefficients of the Gaussian corrections are unrestricted.
Indeed moving the border to the right in the original equation gives columns of \(U\), and transposing first gives columns of \(\bar V\).
Fixed channel maps change only their coefficients.
The negative signs on transposition apply on the full square since the diagonals vanish.
The same prefixes cover every level and every actual nullity passing the width test.

On restriction to \(O=T^c\), the columns indexed by the omissions \(T\) move to the right as allowed ordinary corrections.
Put \(O'=O\setminus P\), \(w_{lj}=\theta_j\mathbb H_j x_l\) and use the target image \(\mathscr U\) of the [stacked scalar test (D)](Yin_C_F0719_v1.md#setup).
Consequently for a nonzero target and a fixed \(\beta>0\), every row \(\lambda\) satisfies
\[
 \#\{l\in O':\max_j|\lambda w_{lj}|
           \ge e^{-3(\log n)^3}\|\lambda|_{\mathscr U}\|\}\ge\beta n. \tag{2}
\]
All simultaneous input tests here and below are eventual almost sure tests on the original samples.
No conditioning on those tests is needed.

<a id="exterior"></a>
## Two exterior estimates with different numbers of unknowns

Write \(d_n'=n^\delta,\ L_n=n^2 e^{n^\nu}\).
We need the following two uniform tests, for every sufficiently large size almost surely.

1. For a sufficiently small fixed \(\Delta>0\), if \(|F|\le\Delta n\) and
\[
  \left|\sum_{j>0,l\in F}W_{j,il}a_{jl}+(G_0 z)_i\right|\le n^4
                              \quad(i\notin F),
\]
   then all coefficients of \(z\) and all but \(O(n/d_n')\) of the \(a_{jl}\) have modulus at most \(n^4 L_n\).
2. For each fixed \(C_2>0\) take \(1\le s=|F|\le C_2 n/d_n'\) and any \(P\) of the given bounded size or smaller.
   If for some \(B>0\)
\[
      \left|\sum_{j>0,l\in F}W_{j,il}a_{jl}\right|\le B
                              \quad(i\notin F\cup P),
\]
   then fewer than \(s/\sqrt{d_n'}\) coefficients have modulus greater than \(B L_n\).

By homogeneity test both at output bound one.
For fixed sets and coefficients, on any row tested, if at least \(m\) input coefficients have modulus above \(L_n\), then the probability to fail the relaxed component bounds of two is at least
\[
                              c'\min(1,m d_n'/n).                      \tag{B}
\]
Indeed for a pair take two conditionally independent copies \(Z,Z'\) given its record.
Their difference has second moment at least \(2c\) under the joint law and squared bound \(4C^2 n^{1-\delta}\).
Thus \(\Pr\{|Z-Z'|\ge\sqrt c\}\ge c_1 d_n'/n\).
The coupled differences for the \(m\) coefficients are independent.
Freeze the other terms and, on finding such a difference, swap the first qualifying pair of values by a fair bit, keeping both other lists unchanged.
At most one of the two resulting first sums can pass both component bounds, since the separation from this term alone is at least \(\eta_n L_n\sqrt{c/n}\), larger than the diameter of the allowed square.
The swap preserves the first law by symmetry of the qualifying conditions.
This proves (B) with either orientation of each term and with arbitrary translations.
One Gaussian coefficient above \(L_n\) already gives a constant failure probability by its density.

Use [the copied-row argument](Yin_C_F0719_v1.md#rectangle) for these tests.
Keep the strict violations under rational approximation and require the relaxed component bounds on all first rows, choosing a countable witness.
For the first test use \(m=\lceil n/d_n'\rceil\) when no large Gaussian coefficient is present.
For the second use \(m=\lceil s/\sqrt{d_n'}\rceil\).
Given a witness, an independent set of rows has at least \(c_2 n\) failures in the first test or at least \(c_2 s\sqrt{d_n'}\) failures in the second with probability at least one half eventually, by (B) and independence.
The row sums use only unordered pairs across the cut, so these copies need not satisfy any conditions on another part of the square.
Swap the two copies independently in each row.
For each fixed pass pattern the cost is at most two to the negative of the corresponding failure count.
For the first test the real hyperplane count over the two copies and the choice of \(F\) have logarithm \(O(\Delta\log(1/\Delta)n)+o(n)\), since the width of \(G_0\) is \(o(n)\).
For the second there are **no Gaussian parameters** and the logarithmic cost including the choices of \(F,P\) is \(O(s\log n)\).
In detail the component bounds give at most \(8n\) hyperplanes on \(2g_0s\) real variables in the second count and on \(2g_0|F|+o(n)\) variables in the first.
As in the cited proof a small common contraction handles equality before the usual binomial region bound.
Choose \(\Delta\) small for the first union.
For the second sum over \(1\le s\le C_2 n/d_n'\) using \(\sqrt{d_n'}\gg\log n\).
Both bounds are summable.
Taking all integer \(C_2\) suffices.

<a id="shrink"></a>
## First bounding the Gaussian correction

Take any scalar observation \(u_i=\lambda x_i\) on the full sample and assume \(|u_i|\le1\) outside at most \(\Delta n/8\) sites of \(O'\).
Use the [minimal pair for the trace on copies](Yin_C_F0715_v1.md#cap), with the solution in copy \(t\) multiplied by \(\lambda_t\), so all channel maps are fixed independently of the row.
Write \(y_i\) for the reduced inputs and \(u_i=b_0 y_i\).
The full equations become
\[
 L_0 y_i+\sum_{j>0,l\in[n]}W_{j,il}L_j y_l
              = f'_i+(G_0 Z')_i,\qquad \operatorname{supp}f'\subseteq P .
                                                                    \tag{3}
\]
Apply [the first noise quotient estimate](Yin_C_F0719_v1.md#quantile) through the bound on \(y\) on the good observed sites.
It uses only the ordinary equations, the finite vector bound before inverse extraction and injectivity of \(b_0\) on the common noise kernel.
In particular the omitted deterministic prefix still accommodates the unmasked Gaussian lists in this application.
We obtain \(F\supseteq T\cup P\), \(|F|\le\Delta n\), with \(\|y_i\|\le C\) off \(F\).

On \(F^c\) the drift and noise from \(F^c\) in (3) have norm \(O(n^2\sqrt n)\), using \(\|W_j\|,\|G_0\|\le n^2\) eventually by the Frobenius second moment and summability.
Apply the exterior estimate in every reduced output coordinate with \(a_{jl}=-L_j y_l\) in that coordinate.
It follows that \(\|G_0 Z'\|\le L_n^{C_1}\) on the full square and \(\max_j\|L_j y_l\|\le L_n^{C_1}\) except at \(O(n/d_n')\) sites, for a fixed \(C_1\).
We used the actual \(y_l\) even on \(T\) here.

Perform [successive removal of the common noise kernel](Yin_C_F0622_v1.md#reconstruct) on the reduced tuple of (3).
At each step divide the input by that kernel and the output by its drift image.
The drift is injective on the kernel and the resulting substitution is invertible.
Write \(\bar y_i\) for the final quotient input and \(\bar L_j\) for its coefficients, using regular bases at the fixed levels.
If the quotient is nonempty its noises are jointly injective.
Since \(\bar L_j\bar y_i\) is an output quotient of \(L_j y_i\), the preceding bound gives \(\|\bar y_i\|\le H=L_n^{C_3}\) except on a set \(F\) of at most \(C_2 n/d_n'\) sites.
Increase \(C_3\) also to dominate the full quotient Gaussian right side.
In the following iteration \(F\) need no longer contain the omissions or the sources.

At any step with this bound off a nonempty \(F\) of size \(s\) and \(H\ge L_n^{C_3}\), the exterior sum
\[
                   \sum_{j>0,l\in F} W_{j,il}\bar L_j\bar y_l
\]
has norm at most \(n^4 H\) for all \(i\notin F\cup P\), by the quotient of (3) and the norm bounds.
Apply the second exterior test separately in each of the fixed output coordinates with \(B=n^4 H\).
All but at most \(C_4 s/\sqrt{d_n'}\) sites now have their noise images bounded by \(C_4 n^4 H L_n\).
Joint injectivity bounds \(\|\bar y_l\|\) by \(L_n^4 H\) there for large \(n\).
The number of exceptions shrinks at each step by at least the factor \(n^{\delta/3}\).
After \(1+\lceil3/\delta\rceil\) steps there are no exceptions.
In particular the entire final quotient input is bounded by \(L_n^{C_5}\), with the empty quotient allowed.

If all strict factors carry noise the first reduced system already has jointly injective noises.
To verify this on the reduced trace pair, use [the identity on the left of the noises](Yin_C_F0643_v1.md#actions) for the full repeated tuple.
All the strict factors of this tuple are copies at the indicated levels, including the transposed signed copies, so the same proof applies to their direct sum and the copies used for the trace.
For the equal pair of row spaces defining the reduction, write \(V\) for the input rows and \(H\) for the output rows.
One has \(H\mathbb H_j\subset V\) with the full coefficients understood on all the trace copies.
Multiplication by the amplified pencil maps the amplification of \(H\) onto that of \(V\), by the invertible substitution and equality of dimensions.
Consequently multiplication by every inverse block takes \(V\) into \(H\).
Alternating with the noises, every output-to-input expression \(T_j\) in the identity \(\sum_{j>0} T_j\mathbb H_j=I\) takes rows in \(V\) into \(H\).
Thus \(V=\sum_{j>0}H\mathbb H_j\) by this identity, proving the assertion in the reduced bases.
All these tests are at the same fixed regular tuple of levels as the observation.

<a id="integer"></a>
## Restoring the channels along the bounded source support

At each removal the equation on the removed input has identity coefficient after coordinate changes and is solved by subtracting an affine pencil on the remaining inputs from its right side.
Restore in reverse order.
The already bounded final quotient and Gaussian parts contribute at most \(L_n^{C_6}\) in norm, since only a fixed number of multiplications by the letters occur.
All other contributions lie in the scalar span of
\[
             W_{j_1}\cdots W_{j_t} e_l,\qquad
                   l\in P,\quad 0\le t\le t_0,                       \tag{4}
\]
where \(t_0\) can be taken to be the original reduced channel dimension.
The source weights need no bound.
These vectors use the full letters regardless of which sites were omitted in the observation test.

In the first alternative of the statement, express every letter as a sum of scalar coefficients times zero-one matrices for the possible values in the two orientations.
There are \(n^{o(1)}\) such terms since the alphabet is deterministic and subpolynomial, and the zero diagonal contributes nothing.
Expanding (4) gives an integer matrix \(Y^\circ\) whose rows are the transposes of all the resulting site vectors.
There are at most \(K_n=n^{o(1)}\) such rows and the entries have modulus at most \(n^{t_0}\).
This same list works for every scalar row \(\lambda\), since the paired spaces for the trace were fixed before choosing \(\lambda\).
With the second alternative, take \(K_n=0\) and an empty matrix because no restoration is needed.
In both cases we have proved
\[
  \#\{i\in O':|u_i|>1\}\le\Delta n/8
    \quad\Longrightarrow\quad u_i=tY_i^\circ+e_i\ (i\in[n]),\qquad
                                 \max_i|e_i|\le L_n^{C_7},           \tag{5}
\]
where \(Y_i^\circ\) is the column at site \(i\) and \(t\) is an unrestricted complex row.
This applies in particular to each \(u_i=\lambda w_{ij}\).
The essential change from [the earlier representation (F)](Yin_C_F0719_v1.md#quantile) is the number of unbounded contributions.

<a id="normalization"></a>
## Normalizing the cross columns

Fix \(\nu<\kappa'<\delta\), for instance \(\kappa'=(\nu+\delta)/2\).
Use [the selection by quantiles and the augmented determinant](Yin_C_F0719_v1.md#gram) with (5).
We verify why no power restriction from the earlier indicator count remains.
The bounded number of dimensions gives an initial deletion of at most \(D\) small fixed fractions on taking the span of the \(w_{lj}\), with the target images still in that span by (2).
For its maximal determinant basis \(A_0\) of rows under the quantile bound there, (2) gives the same restriction bound \(e^{3(\log n)^3}\) on \(\mathscr U\).
Each scalar evaluation on the rows of that basis, for each fixed letter, has modulus at most one except at the quantile exceptions and these prior deletions.
As there, choose all those fractions sufficiently small before taking the smaller fraction \(\tau\) of failures and removing the failed centers and their assigned leaves.
Thus (5) applies to all these evaluations.

The column matrix \(V\) of the \(A_0w_{lj}\) now has the decomposition
\[
           V=U Y'+E,\qquad
                   \#\operatorname{rows}(Y')\le g_0 K_n,\qquad
           \|E\|\le L_n^{C_8},                                       \tag{6}
\]
by padding \(Y^\circ\) with zeros on other letters and restricting to the retained columns.
The entries of \(Y'\) are integers bounded by \(n^{t_0}\).
The determinant-one shear of the augmented Gram matrix there still removes \(U\).
Thus the initial logarithmic determinant is \(O(K_n\log n+\log L_n)\) by Hadamard, since the rank multiplying the last logarithm is bounded and the row norms from the integer entries are polynomial.
The lower bound one from the reverse product of squared distances uses only integer minors.
The estimates for the leverage of every removed column are unchanged.
Consequently at threshold \(t_n=n^{-1+\kappa'}\) the number of removed sites is at most
\[
      g_0 K_n+O(K_n\log n+\log L_n)/t_n=o(n).
\]
The lower covariance bound from the quantile determinant persists.

For any sufficiently small fixed \(\lambda_0>0\), [the final choice of columns](Yin_C_F0719_v1.md#normalize) gives \(J_1\) of size \(\lfloor\lambda_0 n\rfloor\) and a change of coordinates \(A\) on their span, of dimension \(r\), with \(v_{lj}=A w_{lj}\) satisfying
\[
 \frac1n\sum_{l\in J_1,j>0}v_{lj}v_{lj}^*=I_r,\qquad
 \max_{l,j}\frac{\|v_{lj}\|}{\sqrt n}\le C_{\lambda_0} n^{-(1-\kappa')/2},
       \qquad \|A|_{\mathscr U}\|\le e^{4(\log n)^3}.                \tag{7}
\]
Only the sites in \(J_1\) are removed from the ordinary sites in forming the old equations.
The other deletions have served solely to find this set.

<a id="table"></a>
## Sampling the conditional fluctuations

Set \(a=(\delta-\kappa')/10>0\).
Use [the nominal real decomposition (K)](Yin_C_F0719_v1.md#table) of \(v_{lj}/\sqrt n=L a_{lj}+c_{lj}\), with the same \(n^{-4a}\) threshold.
Thus \(a_{lj}\in\mathbb R^R\) have total Gram sum \(I_R\), \(r\le R\le2r\), the complex matrix \(L\) has a right inverse of norm at most two, and
\[
  \sum\|c_{lj}\|^2\le2r n^{-4a},\qquad
  \max\big(\|a_{lj}\|,n^{2a}\|c_{lj}\|\big)
                              \le C n^{-(1-\kappa')/2+2a}.
\]
At fixed sets expose the old data outside the rectangle from \(I=O\setminus J_1\) to \(J_1\), and then all the records \(\mathcal D\) in (A) on that rectangle.
Other auxiliary records at these fresh pairs need not be exposed.
All leaf and primary data used as old coefficients are on old pairs.
Absorb the orientation sign in both \(b,Z\) if reflected, so the scalar in \(w_{lj}\) is always \(\theta_j\).

For each row of the rectangle write \(s_{il,j}^2=\mathbb E[Z_{il,j}^2\mid\mathcal D]\).
We have
\[
                  0\le s_{il,j}^2\le C^2 n^{1-\delta},\qquad
                      c\le\mathbb E s_{il,j}^2\le C .
\]
Instead of the switches these independent weights give exactly the conclusion (L) there.
For a fixed unit vector the expected weighted quadratic form on \(a_{lj}\) is between \(c\) and \(C\).
The expected weighted sum on \(n^{2a}c_{lj}\) is bounded.
Each tested summand is bounded by \(C' n^{1-\delta-(1-\kappa')+4a}=C'n^{-6a}\).
The exponential estimate and fixed net on the sphere from that argument therefore apply with adjusted constants.
Use the same \(n^{-4}\)-net on the lists and take a union over the exceptional rows, paying \(e^{O(n\log n)}\) against an exponent of order \(-n^{1+6a}\).

For a row with these conditional bounds use independent copies of the fluctuation vector under its conditional law.
In a single copy put
\[
                z_i=\sum_{l,j} Z_{il,j} a_{lj},\qquad
                   e_i=\sum_{l,j} Z_{il,j} c_{lj}.
\]
The real covariance of \(z_i\) is bounded above and below, the sum of variances for the real and imaginary parts of \(n^{2a}e_i\) is bounded above, and all independent summands in these coordinates have norm \(O(n^{-3a})\).
Two details replace the fair signs in [the sampling test (M)–(N)](Yin_C_F0719_v1.md#sums).

* For \(\|t\|\le c_1 n^{3a}\) the modulus squared of the characteristic function of each real term \(t^{\mathsf T}a_{lj} Z_{il,j}\), at frequency one, is the expectation of the cosine of its difference from a conditional independent copy.
  Take \(c_1\) small so those differences have modulus at most one.
  The quadratic bound for the cosine and the covariance lower bound give the product modulus at most \(\exp(-c_2\|t\|^2)\).
  The same Gaussian majorant therefore gives mass at most \(C (d_*')^{-R}\) on every box of radius \(4/d_*'\), with \(d_*'\) the largest odd integer at most \(n^a\).
* For a real summand \(X\) in either of the scaled lists and \(|t|=O(\log n)\), the bound on its modulus gives \(\mathbb E e^{tX}\le\exp(Ct^2\mathbb E X^2)\), conditionally, by Taylor's inequality at zero and conditional centering.
  Multiply and use the exponential Markov test for both signs of \(t\) to get the same \(O(\log n)\) bound on the coordinates outside probability \(\exp(-c_3(\log n)^2)\).

Consequently the occupancy and net argument there with \((d_*')^R\) copies gives the same simultaneous table bound, including \(\|e_i\|\le C n^{-2a}\log n\).
The perturbation of a sum at the indicated mesh is at most \(C n^{1-\delta/2-4}\) by (A).
The union over lists for the conditional test is taken only after passing to fixed net points and permitting a small fixed fraction of exceptional rows.
As there, the table failure probability including the record test is smaller than \(e^{-B_1 n\log n}\) for every fixed \(B_1>0\) eventually, given the old data before exposing the records.

<a id="comparison"></a>
## Counting and comparison at the actual alternative

First take the primary width for \(c_*=b-d_*+1-s_0-m_0-s_1>0\), including the two extra leaf equations with at most \(2d^2\) rows in the notation of the signed comparison.
Use \(A_n=\lfloor\sqrt n\rfloor\), \(B_*=12\) in the [ordered packet selection](Yin_C_F0681_v1.md#packets).
After its fixed packet length \(k_2\) take \(k_0=2k_2\), then \(h\) with \(a h c_*>4(k_0+1)\).
Only after fixing these counts choose the small fractions above and the fresh rectangle fraction \(\lambda_0\).
They can be taken arbitrarily small in that order.
In particular the power \(a\) does not depend on the dimension of the simultaneous test.

In the [complex equations (O) and rank count](Yin_C_F0719_v1.md#count) use (7) on the unmodified solutions.
The exposed offsets are \(b\) from (A).
The fixed coefficients in each copy for the center polynomials are now the values of the sampled fluctuations, with no restriction that a sign be the only fresh value.
The same matrix \(P_0=\eta_n A^{-1} L\) at the witness covers the span of the columns, and the same real coordinates of the kept list are used as complex variables in the rank bound.
The exact correction on \(S\) is in \(\mathscr T\) and has norm \(O(\sqrt n e^{-\gamma n/200})\) for each fixed \(\gamma>0\).
All its old equation errors lie in \(\mathscr U\), so the restriction bound in (7) suffices for (P), since \(e^{4(\log n)^3}\eta_n^{-1} e^{-\gamma n/200}\) is exponentially small.
The locations of the interpolation nodes are real and their perturbations still cost \(O(n^{-2a}\log n)\).
Indeed the right inverse of \(L\) applies also to the discarded complex coordinate term.
The Jacobian bound uses only the old coefficient, the indicated span and the corrected targets, and all old variables from the offsets are already counted in (O).
Keeping the sampled values fixed across the polynomials, with the selected word specifying which copies enter, gives exactly the same degrees and evaluation rank comparison.
For this count drop the full equations on \(T\) and allow arbitrary ordinary corrections there as in the original count.
There is no need to impose (5), the paired row test or the choice of order statistics on the altered witnesses.
All these tests supplied (7) on the original samples before taking a union over possible rectangles.
At fixed sets the exposed offsets and the old coefficients therefore have exactly the roles in (O).
The conditional probability bound is \(\exp(-a h c_* |S|\log n/2)\) for each choice of sets and assignments.
The total cost \(n^{k_0|S|}\exp(O(n))\) is absorbed with a summable remainder, since the leaves are counted only once over the \(h\) levels.

Use [the product area argument](Yin_C_F0681_v1.md#area) with the single-level existence test restricted to the full solutions (1).
The extra equations are finite linear constraints at each level, with the same measurability convention.
Consequently the simultaneous prescription holds with the allowed exceptional area for each change separately on these solutions.
In the [disk and packet proof](Yin_C_F0715_v1.md#conclusion) include this restricted test in goodness before forming the conditional sections.
It suffices for the positive label because each alternative uses its own actual bordered inverse and its ordinary transpose on the original primary list, both satisfying (1).
The [two resolvent identities](Yin_C_F0681_v1.md#prediction) thus still use the required common direction and both leaf equations with the same nullity label as the base.
Endpoint reversal interchanges the orientations and keeps the full equations.
The [probe transfer](Yin_C_F0681_v1.md#filters) and [signed determinant comparison](Yin_C_F0681_v1.md#determinants) use no stronger prescription.
This gives the stated weak limit, and hence the same mean and centered-potential conclusions as in [the signed comparison](Yin_C_F0681_v1.md#statement).

<a id="pairs"></a>
## Direct paired rows for a common Bernoulli parameter

For one \(p=d_n/n\) in the Bernoulli example, a direct argument gives the shrinking step.
For every fixed \(C_2>0\) the following test holds eventually almost surely.
Take any \(F\subseteq[n]\) of size \(1\le s\le C_2/p\), any set \(P\) of the fixed bounded size or smaller and any
\[
 \mathcal L\subseteq\{1,\ldots,g_0\}\times F,\qquad
                    |\mathcal L|\ge s/\sqrt{d_n}.
\]
There are two distinct rows \(i,i'\notin F\cup P\) lying in the same interval of \([n]\setminus F\) such that among all their entries to \(F\) in all letters there is just one Bernoulli success, in row \(i\) at some \((j,l)\in\mathcal L\).

Indeed form disjoint ordered pairs within these intervals after excluding \(P\), losing at most \(s+1\) unpaired rows.
There are at least \(n/3\) pairs eventually since \(s=o(n)\).
The indicated events for these pairs are independent, with probability per pair
\[
                 |\mathcal L|p(1-p)^{2g_0 s-1}\ge c|\mathcal L|p
\]
for fixed \(C_2,g_0\).
Thus the failure probability is at most \(\exp(-c' s\sqrt{d_n})\).
The cost of all three sets at size \(s\) is \(\exp(O(s\log n))\), absorbed with room for summation over \(s,n\) by the power lower bound on \(d_n\).

For the coefficients \(\bar L_j\bar y_l\) of the quotient system let \(H\) be the current bound off \(F\), also bounding the Gaussian right side.
If at least \(s/\sqrt{d_n}\) vectors have norm greater than \(n^6 H\), use them as \(\mathcal L\).
Subtract the two row sums furnished by the test.
For each fixed \(l\in F\) the two rows are on the same side of \(l\), so all centering terms cancel, including in imaginary letters.
The difference is exactly one large vector multiplied by a scalar of modulus \(1/\sqrt{np(1-p)}\ge n^{-1/2}\).
This contradicts the upper bound \(2n^4 H\).
Joint injectivity thus gives the improved exceptional count with a polynomial loss per step.
Here the initial exterior bound also uses \(n/d_n=1/p\) in place of \(n/d_n'\), by taking the amplitude bound \(1/\sqrt p\) in the proof of (B).

The argument leaves arbitrarily slowly diverging \(d_n\) open.
Below the power range the paired row test need not hold for singletons, and the fresh table exponent \(a\) used to pay for the assignments is no longer available as a fixed positive number.
For instance at \(d_n=\log\log n\) a vertex with no successes in any letter violates the singleton test.
The expected number of these vertices is \(n(1-p)^{g_0(n-1)}\rightarrow\infty\), and the ratio of the two-vertex probability to the square of the one-vertex probability is \((1-p)^{-g_0}=1+o(1)\).
The second moment therefore gives such a vertex with probability tending to one.
This failure of the auxiliary test supplies no spectral counterexample.

## Current assessment

[Selected decision](#decision-full-signed-reviewed)

## Assessment history

### Decision full-signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:19 |
| status | open |
| reason | The proposed extension uses the full equations before testing the ordinary rows and permits conditional fluctuations without a fair sign. The estimates, comparison and sparse Bernoulli application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional fluctuations](#statement) | Prove almost sure weak Brown convergence with the stated power bound and either a subpolynomial alphabet or noise on every strict factor. |
| argument | [Full equations](#system) | Retain equations at omitted sites before relaxing the interpolation count. |
| argument | [Exterior estimates](#exterior) | Bound Gaussian coefficients first and then take a union over much smaller sets without Gaussian parameters. |
| argument | [Exceptional inputs](#shrink) | Shrink the exceptional set in the final noise quotient. |
| argument | [Restoration](#integer) | Return to the full input with controlled integer generators for the sources. |
| argument | [Normalization](#normalization) | Use the small generator count in the augmented Gram determinant. |
| argument | [Conditional sampling](#table) | Count the kept coordinates for independent bounded fluctuations. |
| argument | [Comparison](#comparison) | Verify the actual solutions at the alternative and use the simultaneous interpolation tests. |
| support | [Common Bernoulli parameter](#pairs) | Check a direct row subtraction and the limitation for subpower growth. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [the signed setting](Yin_C_F0715_v1.md#statement) | Keep the signed setup except for the bound on raw entries. |
| dependency | [three groups \(Q^*,M_z,Q^*\)](Yin_C_F0628_v1.md#actions) | Specify the flag in the unrestricted alphabet alternative. |
| dependency | [the signed comparison](Yin_C_F0681_v1.md#statement) | Use its mean and centered conclusions. |
| dependency | [obstruction for ordinary solutions](Yin_C_F0719_v1.md#limit) | Identify the additional freedom of ordinary solutions. |
| dependency | [the three groups, border and identity drives](Yin_C_F0681_v1.md#targets) | Use the full border with its two Gaussian lists. |
| dependency | [the simultaneous test on translated levels](Yin_C_F0715_v1.md#levels) | Use the simultaneous level test and exact correction. |
| dependency | [stacked scalar test (D)](Yin_C_F0719_v1.md#setup) | Control all target images off the sources. |
| dependency | [the copied-row argument](Yin_C_F0719_v1.md#rectangle) | Use the real linear patterns on two copies of each row. |
| dependency | [minimal pair for the trace on copies](Yin_C_F0715_v1.md#cap) | Apply the first quotient bound to scalar evaluations. |
| dependency | [the earlier representation (F)](Yin_C_F0719_v1.md#quantile) | Compare the number of unbounded terms after restoring the coordinates. |
| dependency | [successive removal of the common noise kernel](Yin_C_F0622_v1.md#reconstruct) | Use the successive kernel quotients and triangular reconstruction. |
| dependency | [the identity on the left of the noises](Yin_C_F0643_v1.md#actions) | Retain injectivity on the reduced trace pair in the noisy case. |
| dependency | [the selection by quantiles and the augmented determinant](Yin_C_F0719_v1.md#gram) | Permit the new integer matrices with polynomial entry bound. |
| dependency | [the final choice of columns](Yin_C_F0719_v1.md#normalize) | Whiten after deleting a sublinear number of sites. |
| dependency | [the nominal real decomposition (K)](Yin_C_F0719_v1.md#table) | Use the same real covariance coordinates and mesh for conditional records. |
| dependency | [the sampling test (M)–(N)](Yin_C_F0719_v1.md#sums) | Check conditional small boxes, tails and simultaneous table occupancy. |
| dependency | [ordered packet selection](Yin_C_F0681_v1.md#packets) | Choose the support bound before the number of levels. |
| dependency | [complex equations (O) and rank count](Yin_C_F0719_v1.md#count) | Check the exposed offsets, differential and polynomial count. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Test the actual full solutions on the tuple of levels. |
| dependency | [disk and packet proof](Yin_C_F0715_v1.md#conclusion) | Use their simultaneous prescription throughout the ordered sections. |
| dependency | [two resolvent identities](Yin_C_F0681_v1.md#prediction) | Preserve the two required zero equations and apply both orientations. |
| dependency | [probe transfer](Yin_C_F0681_v1.md#filters) | Recover the ordered derivative on the final support. |
| dependency | [signed determinant comparison](Yin_C_F0681_v1.md#determinants) | Apply the determinant criterion through every size. |

### Decision full-signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:28 |
| status | proved |
| reason | The independent review verifies the full equations on the original samples, the two ranges of exterior tests, restoration and the conditional table comparison. The Bernoulli example covers every fixed positive power of the average degree, with the stated alphabet or flag conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Conditional fluctuations](#statement) | Prove almost sure weak Brown convergence with the stated power bound and either a subpolynomial alphabet or noise on every strict factor. |
| argument | [Full equations](#system) | Retain equations at omitted sites before relaxing the interpolation count. |
| argument | [Exterior estimates](#exterior) | Bound Gaussian coefficients first and then take a union over much smaller sets without Gaussian parameters. |
| argument | [Exceptional inputs](#shrink) | Shrink the exceptional set in the final noise quotient. |
| argument | [Restoration](#integer) | Return to the full input with controlled integer generators for the sources. |
| argument | [Normalization](#normalization) | Use the small generator count in the augmented Gram determinant. |
| argument | [Conditional sampling](#table) | Count the kept coordinates for independent bounded fluctuations. |
| argument | [Comparison](#comparison) | Verify the actual solutions at the alternative and use the simultaneous interpolation tests. |
| support | [Common Bernoulli parameter](#pairs) | Check a direct row subtraction and the limitation for subpower growth. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular convention. |
| dependency | [the signed setting](Yin_C_F0715_v1.md#statement) | Keep the signed setup except for the bound on raw entries. |
| dependency | [three groups \(Q^*,M_z,Q^*\)](Yin_C_F0628_v1.md#actions) | Specify the flag in the unrestricted alphabet alternative. |
| dependency | [the signed comparison](Yin_C_F0681_v1.md#statement) | Use its mean and centered conclusions. |
| dependency | [obstruction for ordinary solutions](Yin_C_F0719_v1.md#limit) | Identify the additional freedom of ordinary solutions. |
| dependency | [the three groups, border and identity drives](Yin_C_F0681_v1.md#targets) | Use the full border with its two Gaussian lists. |
| dependency | [the simultaneous test on translated levels](Yin_C_F0715_v1.md#levels) | Use the simultaneous level test and exact correction. |
| dependency | [stacked scalar test (D)](Yin_C_F0719_v1.md#setup) | Control all target images off the sources. |
| dependency | [the copied-row argument](Yin_C_F0719_v1.md#rectangle) | Use the real linear patterns on two copies of each row. |
| dependency | [minimal pair for the trace on copies](Yin_C_F0715_v1.md#cap) | Apply the first quotient bound to scalar evaluations. |
| dependency | [the earlier representation (F)](Yin_C_F0719_v1.md#quantile) | Compare the number of unbounded terms after restoring the coordinates. |
| dependency | [successive removal of the common noise kernel](Yin_C_F0622_v1.md#reconstruct) | Use the successive kernel quotients and triangular reconstruction. |
| dependency | [the identity on the left of the noises](Yin_C_F0643_v1.md#actions) | Retain injectivity on the reduced trace pair in the noisy case. |
| dependency | [the selection by quantiles and the augmented determinant](Yin_C_F0719_v1.md#gram) | Permit the new integer matrices with polynomial entry bound. |
| dependency | [the final choice of columns](Yin_C_F0719_v1.md#normalize) | Whiten after deleting a sublinear number of sites. |
| dependency | [the nominal real decomposition (K)](Yin_C_F0719_v1.md#table) | Use the same real covariance coordinates and mesh for conditional records. |
| dependency | [the sampling test (M)–(N)](Yin_C_F0719_v1.md#sums) | Check conditional small boxes, tails and simultaneous table occupancy. |
| dependency | [ordered packet selection](Yin_C_F0681_v1.md#packets) | Choose the support bound before the number of levels. |
| dependency | [complex equations (O) and rank count](Yin_C_F0719_v1.md#count) | Check the exposed offsets, differential and polynomial count. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Test the actual full solutions on the tuple of levels. |
| dependency | [disk and packet proof](Yin_C_F0715_v1.md#conclusion) | Use their simultaneous prescription throughout the ordered sections. |
| dependency | [two resolvent identities](Yin_C_F0681_v1.md#prediction) | Preserve the two required zero equations and apply both orientations. |
| dependency | [probe transfer](Yin_C_F0681_v1.md#filters) | Recover the ordered derivative on the final support. |
| dependency | [signed determinant comparison](Yin_C_F0681_v1.md#determinants) | Apply the determinant criterion through every size. |
| review | [Independent review](../audits/reviews/Yin_R_F0728_v1.md#finding) | Independent review of the full equations for sparse signed arrays and the conditional fluctuation test. |
