---
author: Yin
---

# Almost-sure planar comparison whenever an active coefficient has rank one

<a id="statement"></a>
## A strict block with arbitrary other coefficients

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
For a [strictly expanding block](Yin_C_F0424_v1.md#statement) of channel order \(q\) over the fixed finite extension of \(\mathbb C(z)\), write
\[
           M=I_n\otimes A_0+\sum_{j=1}^g W_j\otimes A_j .
\]
Keep only active colors.
If **some \(A_d\), \(d\ge1\), has rank one**, then almost surely along all sizes where \(M\) is invertible over the field, there are real \(c_n\) common to all disks and sheets for which
\[
              \frac1n\log|\det M|-c_n\longrightarrow q\,l(M(s)).       \tag{1}
\]
Here \(s\) is a free standard semicircular family, \(l\) is the free log determinant with normalized channel trace and convergence is in every finite local \(L^v,\ v\ge1\), in planar area taking maximum absolute error over the sheets.
The constants can depend on the sample.
The assertion needs no assumption on the auxiliary determinant after deleting that channel, or on signs, directions or supports in the entry laws.
It gives no prescribed-point assertion and does not guarantee eventual invertibility.

<a id="assembly"></a>
## Consequences for realizations

In the [affine realization theorem](Yin_C_F0526_v1.md#statement) replace the positive phase energy alternative by the presence of a noise coefficient of rank one in the indicated block.
Retain all other hypotheses, alternatives and event conventions.
All conclusions there hold, including almost-sure planar weak convergence on exact sizes, projective weak convergence on nonzero numerator sizes, every deterministic positive sequence of normalized Gaussian input perturbations, the first nonzero homogeneous Taylor prescription and its conditional mean.
This includes the centered potential conclusions in all finite local \(L^v,\ v\ge1\), almost surely and in all finite positive moments, and the scalar criterion there for ordinary potentials.
For exact polynomial realizations these weak limits hold through all sizes, also for the means.

In particular the [top coefficient criterion](Yin_C_F0551_v1.md#criterion) and the [square expressions](Yin_C_F0551_v1.md#statement)
\[
                 A(y)+B(y)\operatorname{diag}(x_1,\ldots,x_m)C(y)      \tag{2}
\]
with distinct marked inputs, the stated common substitution hypothesis and the specified realizations hold **without any additional entry condition on any marked letter**.
The algebraic hypotheses in these two sufficient criteria are unchanged.
A separate sufficient test on a generic numerator is given at the end.
The general [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) allow blocks in which every noise coefficient has rank greater than one.

<a id="argument"></a>
## Fixing the signed coordinates

Use the finite set of [compatible signs and the simultaneous comparison](Yin_C_F0536_v1.md#statement).
On any deterministic subsequence on which the minimum in (2) there is bounded below positively, (1) follows immediately.
It remains to work on deterministic subsequences with fixed compatible signs and the corresponding minimum over site phases tending to zero.
Indeed use centering by a unit disk mean and the [deterministic interval argument](Yin_C_F0557_v1.md#argument) on the minimum over signs.
On a subsequence tending to zero split the sizes further by one minimizing sign pattern per size.
There are only finitely many of them.
The empty set of patterns requires only the positive lower bound case.

Multiply the block on the left by the fixed compatible channel matrix.
The marked coefficient is symmetric of rank one, since a nonzero skew matrix cannot have rank one.
Use a fixed congruence and a common nonzero scalar to make it \(e_1 e_1^{\mathsf T}\), by writing it as a nonzero scalar times \(v v^{\mathsf T}\).
The resulting coefficients \(K_0,\ldots,K_g\) satisfy
\[
       K_d=e_1e_1^{\mathsf T},\qquad K_0^{\mathsf T}=-K_0,\qquad
                  K_j^{\mathsf T}=-\sigma_j K_j,\qquad \sigma_d=-1 .
\]
Fixed changes on either side preserve (1) by multiplicativity in both determinants, with \(n\) copies in the finite calculation, as in the [strict comparison](Yin_C_F0526_v1.md#strict).

Conjugate every input by a deterministic diagonal unitary whose square is a minimizing site phase matrix.
With the zero diagonal denoted by a circle, the resulting inputs satisfy
\[
                    \sum_j\mathbb E
         \|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2=o(n). \tag{3}
\]
Indeed each normalized squared difference has expectation \(2(1-\sigma_j\operatorname{Re}(p_i\bar p_l\rho_{il,j}))/n\) at \(i\ne l\) in the notation of the simultaneous comparison.
Use also the [deterministic diagonal](Yin_C_F0554_v1.md#argument) \(Z_n\) of the marked law in these coordinates and conjugate all inputs again by a diagonal unitary with square \(Z_n\).
This preserves (3).
In fact the direction medians \(a_{il}\) in that construction are within \(o(1)\) of one outside \(o(n^2)\) pairs.
Thus the minimizing 0.99 quantile is \(o(1)\), by testing constant phases.
By averaging there is a row for which at least \(0.97n\) minimizing phases are within \(o(1)\) of the phase of that row.
Outside \(o(n)\) rows, at least \(0.9n\) values used in the two coordinate medians are then within \(o(1)\) of that same unit number.
Consequently \(Z_n\) is within \(o(1)\) of a scalar unitary off \(o(n)\) sites, which gives (3) by the same second moment formula.
Use the [conjugated many-column implication](Yin_C_F0556_v2.md#statement) with the gauge computed before this last conjugation.
Both operations preserve the full determinant and the array hypotheses.

Write \(P\) for the resulting pencil as in the [field preparation](Yin_C_F0559_v1.md#statement), \(X=W_d^\circ\) in the final coordinates, and \(F=P+P^{\mathsf T}\).
All tests below are on these arrays.
Use compact regular regions with finitely many fixed base points excluded at each fixed stage, taking all sheets there.

<a id="scalar"></a>
## Where the auxiliary inverse is used

Use the [ordinary sites](Yin_C_F0502_v1.md#statement) and [principal change](Yin_C_F0509_v1.md#ordinary) for \(P\), with interval \(A_0\), omitted sites \(T_0\), ordinary sites \(O=T_0^c\), changed omitted matrix \(H_0\) and ordinary Schur complement \(L\).
The deterministic small principal change will be chosen for the inverse approximation below.
Use the original force, recovery and pivot site set \(V_0\) of the [two orientations](Yin_C_F0523_v1.md#statement).

At one fixed regular evaluation split the **unchanged full** \(P\) into first and remaining channels.
Put
\[
            P=\begin{pmatrix}A&b_1\\ c_1&H\end{pmatrix},\qquad
              J=H^\dagger,\quad U=A-b_1 J c_1=X+C .
\]
Allow the empty auxiliary matrix.
At a fixed point, \(C\) is specified independently of \(X\) and almost surely has tight singular laws, and \(\dim\ker H=o(n)\).
Indeed the [single deletion](Yin_C_F0548_v1.md#argument) leaves no shrunk subspace, so [free finiteness](Yin_C_F0385_v17.md#statement) and the [weak singular limit](Yin_C_F0397_v1.md#weak) give these facts for \(J\) and the kernel.
For \(C\) use the tightness of the remaining blocks and the bounded plus small rank decomposition of each factor at any fixed tolerance.

For a prescribed \(T_0\) use the [two substitutions (4)–(7)](Yin_C_F0550_v1.md#argument) with these actual matrices at this level.
In (6) there use each matrix itself in place of its list of coefficients, and include both \(X\mathbb C^{T_0}\) and \(\bar X\mathbb C^{T_0}\).
This gives a common space \(\mathcal S_{T_0}\) of dimension at most \(c(|T_0|+\dim\ker H)\), using only independent data and entries of \(X\) meeting \(T_0\).
For full ordinary solutions with first-channel forces \(a,\tilde a\) in the original and transposed orientations, their first coordinates \(f,\tilde f\) satisfy on zero extension
\[
            Uf-a,\quad U^{\mathsf T}\tilde f-\tilde a
                                                \ \in\mathcal S_{T_0}. \tag{4}
\]
Indeed the auxiliary part of a vector with image \((r_1,r_2)\) is \(J(r_2-c_1 f)\) plus a kernel vector.
In the transpose use \(J^{\mathsf T}\) and \(X^{\mathsf T}=\bar X\).
This is an exact substitution even for singular \(H\).
Only the first conditional experiment at its specified point will use \(U\).
In particular no area oscillation estimate is used on \(J\) or any functions involving this numerical inverse.

<a id="schedule"></a>
## Passing from the scalar loss to one scale on the field

Here and below \(b=\log n\).
Fix a countable exhaustion by rational \(\alpha>0\) tending to zero and by compact regular patches.
We claim that a deterministic choice \(r_n=o(n)\) in the field preparation, with \(A\supseteq A_0,\ T\supseteq T_0,\ I=T^c\), supplies \(\epsilon,G_*,\mathcal D\) as there and the following implication at the points needed for each fixed \(\alpha\).
Use \(M_n=e^{20b^4}\) in the scalar test, a bound unrelated to the pencil notation.
At successive stages use decreasing fractions \(\delta>0\), the width \(h\) and exception allowance \(\rho\) of the conjugated many-column implication with exponent \(2\alpha\).
The tested output in that implication is (4) enlarged by the axes of a bounded set of source sites.
The source bound may be fixed after choosing \(h,\rho\) at each stage as in the [central experiment](Yin_C_F0557_v1.md#first).
Suppose (1) and (2) of the many-column implication hold with scalar ratios \(p_i\) and threshold
\(0<\tau\le e^{-3\alpha n}\).
Then
\[
             \epsilon\le e^{o(n)}\tau,\qquad
                  |p_i-c|\le e^{o(n)}\tau
                        \ \text{off at most }\delta n\text{ sites},
             \qquad (2M_n)^{-1}\le |c|\le 2M_n .                      \tag{5}
\]
For the first experiment we impose (5) as a simultaneous test of a member, with deterministic losses \(o(n)\) in the exponents.
The test holds almost surely off area tending to zero on each patch, in the chosen stages.
One can also impose the regularity and size tests in the field preparation and its inequality (1).

We give the order of choices to justify the claim.

1. For a fixed \(\alpha\), use the [pointwise Schur comparison](Yin_C_F0558_v1.md#statement) with exponent \(\alpha\) on the final tuple at each point, using (3).
   Fix output fraction \(\eta>0\) and multiplier \(e^{\eta n}\) for its conclusion (3), taking \(\eta<\alpha/10\).
   Require output pairs satisfying (2) of the [field comparison](Yin_C_F0559_v1.md#comparison) with \(s_n=\lfloor\eta n\rfloor,\ L_n=e^{\eta n}\), whenever \(\nu_\theta(U+U^{\mathsf T})\le\delta n,\ 0<\theta\le e^{-\alpha n}\).
   Here \(\nu_\theta\) counts singular values strictly above \(\theta\).
   Use as a bad point one where **some** such input threshold admits no such output pair.
   As \(\delta\downarrow0\) the limsup over sizes of these bad areas tends to zero almost surely.
   Indeed at a fixed point infinitely many failures with input fractions tending to zero contradict the pointwise theorem.
   All the finite tests are jointly Borel by the [real formula test](../audits/literature/Cos00/readme.md#ordered-real-field), using the Moore–Penrose inverse on its rank strata and measurable sheets.
   Fubini and the positive-area limsup argument in the [simultaneous comparison](Yin_C_F0536_v1.md#plane) give the assertion.
2. At stage \(j\) use the first \(j\) exponents and patches.
   Choose \(\eta_j\downarrow0\) subject to the preceding upper bounds and then deterministic \(\delta_j\downarrow0\) so small that, except with probability below \(2^{-j}\), all those limsup bad areas are less than \(1/(2j)\).
   Use \(h,\rho\) at \(\delta_j\), with the smaller output dimension allowance of the conjugated convention.
   With all these constants fixed, list all \(T_0\) and source sets at the indicated size and dimension bounds, using \(Q=T_0\).
   For a prescribed \(Q\), formula (4) and the additional axes use only data allowed for its output, and there are at most \(4^n\) list entries.
   The actual \(T_0\) may then be selected from this list.
   For fixed stage the dimension bound holds eventually almost surely at each fixed point by the kernel estimate and \(|T_0|=o(n)\).
   At each fixed point some integer cutoff \(K\) eventually satisfies \(\nu_K(C)\le\rho n\) almost surely.
   Use the countable simultaneous many-column tests at fixed \(K\), allowing the multiplier \(e^{\eta_j n}\) eventually for each fixed \(K\).
   All data are jointly measurable in the array and level.
   Thus the implication for the actual output, with this multiplier, holds off area tending to zero by Fubini and bounded convergence.
   It gives the scalar inequality in (5) with this multiplier and \(\nu_\theta(U+U^{\mathsf T})\le\delta_j n\) for \(\theta=e^{\eta_j n}\tau\), by the conjugated convention.
3. Choose deterministic stage starts sufficiently late for the given coupling.
   At stage \(j\), with additional probability cost at most \(2^{-j}\), require bad areas from the first two steps at most \(1/j\) each on the subsequent tail.
   This follows by the limsup bounds and continuity of probability.
   Include the original tests and deterministic inequalities in the [first experiment schedule](Yin_C_F0557_v1.md#schedule), steps 1–3 there, with the fixed \(h,\rho\) and resulting constants for that stage.
   These include the size of \(V_0\), visibility, forces, eligible and marked cuts and recovery in both orientations, with finitely many source and fraction choices.
   Take starts large enough also for the specified-point contradiction at each of those fixed choices, with only constant size restrictions on the second erasure.
   The first experiment uses the full original graph.
   None of these choices needs a prescribed rate for \(T\), or estimates on the variation of \(J\).
4. With the resulting deterministic stage \(j=j(n)\) take
\[
            s_n=\lfloor\eta_{j(n)}n\rfloor,\qquad
            r_n=p s_n,\qquad L_n=e^{\eta_{j(n)} n},
\]
   with \(p\) from the field comparison.
   Now make its independent choices of the second preparation.
   Almost surely off area tending to zero the two previous implications supply the pair required by (2) there at the threshold \(\theta\).
   In particular the pair may vary with the point.
   Apply (3) there with these deterministic sequences and exponent \(\alpha\).
   Its area conclusion at every fixed positive loss in the exponent yields the first inequality of (5).
   To use deterministic losses tending to zero in (5), increase the precision in this **last** area assertion by a separate sufficiently slow deterministic schedule, using summable tail probabilities on the countable exhaustion.
   This leaves \(r_n\), the widths, all original tests and the second preparation unchanged.
   One could instead keep a fixed loss smaller than \(\alpha n\) at each fixed exponent in the argument below.

The new space \(\mathcal D\) on \(I\) contains the spans of the columns of \(W_{j,I,T}\) and their conjugates.
Write \(\mathcal E=\mathcal D\otimes\mathbb C^q\) and abbreviate \(G_*\) and its restrictions repeated over sites by \(G\).
It fixes the first channel vector at each site.
On our compacts \(G,G^{-1}\) are uniformly bounded for all large sizes.
For
\[
                           N=(G^{-1}P)_{I,I}
\]
the field preparation gives
\[
             \|\pi_{\mathcal E^\perp}(N+N^{\mathsf T})\|
                                                  \le C n^4\epsilon .   \tag{6}
\]
We use the enlarged visibility for \(P_{I,I}\) modulo \(\mathcal E\) with one source site outside \(A\).
It applies also to \(N\) with the residual multiplied by \(\|G\|\), because \(\mathcal E\) is invariant under channel matrices.
The required fractions for these tests are fixed independently of \(h,\rho\).

<a id="pivots"></a>
## Full channel pivots after restriction

Use the [original grid and initial projections](Yin_C_F0546_v1.md#argument) for \(L\) on \(O\), with \(g_0=n/b^6,\ w=n^{1-1/1000}\), disk \(D\) and enlargements \(D_1,D^+\) there.
For the heights \(v_i\) of minors of order \(q|O|-i\) of \(L\) scaled by \(\det H_0\) put \(t=v_1-v_0,\ u=(v_2-v_1)^+\).
Write \([B]_I\) for the restriction in rows and columns to **all** channels on \(I\).
Use
\[
 \begin{split}
     B_s&=[L^{-1}]_I G,\qquad
     Z_s=[e^{-v_1}\det H_0\operatorname{adj} L]_I G,\\
     d_*&=\max(0,t+\log\|Z_s-Z_s^{\mathsf T}\|_{D^+}),\qquad
         a_*=\log^+(\epsilon e^t),\qquad h_*=\max(d_*,a_*) .
 \end{split}
\]
Take \(\log 0=-\infty\) before taking positive parts.
Use the level-independent complementary projection \(P_0\) on \(I\) obtained by removing the restrictions of both original initial spaces and their images by every matrix unit on channels.
This multiplies the removed dimension by at most a fixed factor.
In particular the removed space is invariant under \(G,G^{\mathsf T}\).
The same enlargement is available for any further spaces.
For the disks with
\[
                              t\ge 2u+100\alpha n                       \tag{7}
\]
use regular pivots in \(V_0\cap I\setminus A\), tested on the original leading vectors at the specified point \(z_*\in D\).
Write \(e_j\) for a first coordinate at such a site and put
\[
    \lambda=(B_s)_{jj},\quad \beta_j=(Z_s)_{jj},\quad
      x=B_s e_j/\lambda,\qquad y'=B_s^{\mathsf T}e_j/\lambda,\qquad
                        R=B_s-\lambda x(y')^{\mathsf T}.
\]
Thus \(\lambda,\beta_j\) are the original pivot scalars, \(x,y'\) the restrictions of the original normalized columns with the latter multiplied by \(G^{\mathsf T}\), and \(R\) the restricted padded deleted inverse times \(G\).
Both first-coordinate lists are unchanged by this multiplication.
Define
\[
              \Gamma_j=\|\beta_j(R+R^{\mathsf T})P_0^{\mathsf T}\|_{D^+},
                     \qquad s_*=\min(t,t+\log\Gamma_j).
\]

The [pivot estimates (7)–(9)](Yin_C_F0546_v1.md#pivots) apply to this restricted decomposition.
Here are the details concerning the change.
The bounds on the columns, \(R\), \(P_0R\) and \(P_0R^{\mathsf T}\) follow from their original bounds by restriction and the enlargement by channel units.
The original bounds for \(R\) and the two projections use only the singular gap, regularity and the initial projections.
The difference \(x-y'\) is the corresponding column of \((Z_s-Z_s^{\mathsf T})/\beta_j\).
Use the same extra supremum tests for the skew difference and the three projected norms there, allowing \(2w\) in place of \(w\).
Indeed the scaled columns and scaled remainder are bordered cofactors multiplied by the indicated bounded channel matrices.
Clear a common denominator of \(G\) in the [integrated oscillation estimate](Yin_C_F0500_v1.md#oscillation), the [annulus argument](Yin_C_F0492_v1.md#statement) and the submean estimates.
The denominator has bounded degree in the fixed generators and modulus uniformly above zero and bounded on the larger compact chart, so the resulting degrees are \(O(n)\) and the extra log cost is \(O(1)\).
The pivot cofactor itself requires no denominator.
For the integrated estimate the common height scalars cancel, and all restrictions and spaces used in these suprema are level-independent.
Thus the same area and pivot counts hold, with \(o(n)\) extra sites unavailable.
For the second test below only a fixed positive proportion of passing pivots is needed.
The statement about the original full ordinary leading lines holds for the restricted lines with the indicated multiplication, since their column approximation error is still at most \(e^{-t+u+o(n)}\).
Without (7) the original projected inverse norm bound transfers by restriction and invariance, at a constant factor.

For any further compression with complementary projection \(Q\) and
\(\|Qx\|+\|Qy'\|\le e^{-m+o(n)}\), the same determinant expansion in (9) there gives
\[
          K_*(Q B_s Q^{\mathsf T})
                        \le e^{o(n)}(1+e^{d_*-m}+e^{s_*-2m}) .         \tag{8}
\]
Here \(K_*\) is the [rank-two test](Yin_C_F0544_v1.md#statement).
At \(m=t/2\) use the norm bound alone.
The expansion uses only the zero pivot row and column of \(R\), the projected bounds and the difference estimate.
An extra \(2\alpha n\) in the log errors on the columns costs at most \(4\alpha n\) here.

Use precisely the [two disk requirements](Yin_C_F0557_v1.md#thresholds)
\[
 \begin{split}
     m_1&=\begin{cases}
           \min(t/2,h_*-10\alpha n),&h_*>u+20\alpha n,\\
           u,&h_*\le u+20\alpha n,
           \end{cases}\\
           &\hspace{12mm}s_*>2m_1+80\alpha n,\qquad m_2=s_*/2.         \tag{9}
 \end{split}
\]
Seek accuracy \(e^{-m_i+2\alpha n}\) for the two leading columns.
For the first test use the full ordinary vectors, relying on the initial projections at the final comparison points in the second case of \(m_1\).
For the second use the restricted vectors including the indicated multiplication on the second one.
Only require this improvement if the displayed strict inequality for \(s_*\) holds at every passing pivot, and then at one such pivot.
Use the [Borel disk tests](Yin_C_F0546_v1.md#plan) on original good points, with the extra fixed area allowance for the second test, the original common axes and at most \(n^{1/5}\) additional dimensions per improvement per disk.

<a id="first"></a>
## First improvement on the original product

For the first case of \(m_1\) in (9) use the [central experiment before the second erasure](Yin_C_F0557_v1.md#first) and its [simultaneous axes](Yin_C_F0557_v1.md#columns) through (11) there with (4) in place of its scalar output.
Replace the coefficient lower bound in that experiment by the simultaneous test (5).
We detail the interface and the needed conclusion.
At a specified \(z_*\) suppose failure with the event tests has probability greater than \(n^{-6}\).
Use all original eligible marked edges within \(V_0\).
The original graph estimates and conditioning leave product probability at least \(n^{-10}\) at some exposed data, with \(T_0,V_0\) and the correction in \(L\) frozen.
The later erasure, (5), (6), the extra heights and enlarged visibility are tests of a member.
We require \(|T|+|A|<n/20\).
Only the center of each designated ordered mark must survive in \(I\setminus A\) at its member.
Use a fixed number \(m>100\) of positive axes with \(12h/m<\rho/100\), the same packet size \(k>4\cdot 2^m(10+4)\), and \(1+2mk\) as source bound.
The regularity and site losses for the original centers are below \(\rho/100\) each.
The cube gives a common base minimizing \(t\), central pivot \(j\) and the full ordinary column increments.

The relative matching at exterior centers uses only the full cofactors, order by \(t\), \(m_1\le t/2\), (7) and the lower bound \(e^{-t+m_1}\) on a first-coordinate wedge at a usable axis of the given member.
In particular its loss from varying the member does not depend on either the formula for \(h_*\) or the later restricted space.
If all exterior members had \(\rho n/100\) usable centers with at least thirteen such axes, the ordered alternatives, at most twelve exceptions per comparison, and the original recovery of the two full columns would contradict the first disk failure, exactly as in the central experiment.
Hence some exterior member has fewer.
Choose \(h-1\) axes as in the simultaneous axes argument, paying at most \(12hn/m\) further exceptional sites on average.
Use the base column and those increments in the two orientations.
Their first coordinates padded by zero on \(T_0\) satisfy (4) with only the listed sources.
The original force and visibility give the required minimum stretch on deleting \(n/4\) sites, since a unit combination has either a central coordinate of modulus at least \(1/\sqrt2\) or disjoint forces in the remaining equations of combined norm at least \(1/(3\sqrt2 n)\).
In particular the hypotheses for (5) hold with
\[
           p_i=(y_0')_{i1}/(x_0)_{i1},\qquad
           \tau=\sqrt{nh}\,e^{4b^4}e^{-t+m_1}\le e^{-3\alpha n},
\]
where \(x_0,y'_0\) are the full base columns normalized at \(j\).
Use one for the ratio on the at most \(\rho n\) exceptions.
The estimates \(|p_i|^{\pm1}\le e^{10b^4},\ |(x_0)_{i1}|\ge e^{-4b^4}\) off them follow from the regular leading coordinates and (7).
This use of the axes charges none of \(T\setminus T_0\) against \(\rho n\).

It follows that \(a_*\le m_1+o(n)\).
Thus \(d_*=h_*\ge m_1+10\alpha n\).
At this base use \(x,y'\) on \(I\).
The skew norm of \(B_s\) at \(z_*\) is at least \(e^{d_*-O(w)}\) by the additional norm test, whereas \(\|R\|\le e^{u+o(n)}\).
Expanding the rank-one term gives
\[
   \|x-y'\|\ge e^{-t+d_*-o(n)},\qquad
    v=y'-c x,\qquad
             \|v\|\ge\frac{\|x-y'\|}{1+\|x\|}\ge e^{-t+d_*-o(n)},       \tag{10}
\]
since \(x_j=y'_j=1\).
The first coordinates of \(v\) have modulus at most \(e^{-t+m_1+o(n)}\) off \((\delta+\rho)n\) sites by (5), since \(G e_1=e_1\) on channels.

Write \(\equiv\) for equality modulo
\[
                    \mathcal E+(\mathbb C^q)^{\{j\}}
\]
in the retained coordinates.
The original equations give
\[
                              N x\equiv0,\qquad N^{\mathsf T}y'\equiv0. \tag{11}
\]
Indeed \(L\) differs from \(P_{O,O}\) by a map with range in the columns from \(T_0\), and further restriction costs columns from \(T\setminus T_0\).
The transpose uses the conjugate column ranges, also in \(\mathcal E\).
The remaining sources are at \(j\), and \(G^{-1}\) preserves the output space.
For the transpose use \(G^{-\mathsf T}y'=(y'_0)|_I\).
Consequently \(Nv\) has norm in the quotient at most \(Cn^4\epsilon\|y'\|\) by (6).
By (5) and (10), after normalizing \(v\) and multiplying the equation by \(G\), the residual is at most \(e^{-10\alpha n+o(n)}\).
Enlarged visibility at \(z_*\) for the original tuple gives modulus above \(e^{-b^3}\|v\|\) in the first coordinates off at most \(n/10\) sites.
This contradicts the preceding upper bound on the overlapping sites.
It proves the required probability estimate without any control of the auxiliary inverse over a disk.

<a id="second"></a>
## Second improvement on the retained product

Use the [second experiment with complex entries](Yin_C_F0557_v1.md#second), now with the graph and exposures from the field preparation.
Take \(V_0\cap I\setminus A\) for marks and available centers, and include the threshold \(u_n\le\epsilon\) there as a test on the event.
Expose the diagonals, including \(G\), and the entries meeting \(A\cup T\) in the given order, the other colors, then the candidate data and the marks outside the retained product.
The correction in \(L\), the retained set and the channel matrix are fixed on this product.
Use the fixed center fraction \(1/2\) and exponent 20, independently of the first experiment's constants.
As in the [original experiment](Yin_C_F0546_v1.md#selection), a failure with all the stated tests of probability greater than \(n^{-6}\) leaves the product event needed for ordered alternatives, after the fixed-cut graph estimates.
The realized \(\epsilon\), the space for the projected suprema and the visibility conclusions are imposed only as member tests.
Use the order \(t-d_*\) at regular centers and a passing pivot \(j\) of the selected base.
Choose \(a=P_0^{\mathsf T}e\) for a coordinate \(e\) with
\[
                  \|\beta_j(R+R^{\mathsf T})a\|(z_*)
                                     \ge e^{-2w}\Gamma_j/\sqrt{q|O|}.
\]

Here is the verification of [pivot transport (19)–(22)](Yin_C_F0546_v1.md#second) in these coordinates.
For the two packet alternatives at \(i\) let \(w_i^{\mathsf T},v_i\) denote the row and column changes, supported on first channels of retained sites.
They have polynomial norm and \(\|w_i+v_i\|\le C u_n\le C\epsilon\).
The full padded inverse with that coordinate deleted is common to the base and alternatives.
Its restriction times \(G\) equals
\[
                   R_i=B_s-B_s e_i e_i^{\mathsf T}B_s/(B_s)_{ii}.
\]
Indeed \(G e_i=e_i\) and the \(i\)-th row of the restricted product is the original restricted row times \(G\).
Solving the full deleted equations and restricting gives the differences \(-R_i v_i,-R_i^{\mathsf T}w_i\) in the normalized columns, since \(G v_i=v_i\) and the transpose column is multiplied by \(G^{\mathsf T}\).
The second test in (9) entails
\[
           s_*-h_*>m_2+20\alpha n,\qquad
           t-h_*>m_2+20\alpha n,\qquad t>u+h_*+60\alpha n .            \tag{12}
\]
At the annulus points used in that transport, the base and alternative pivot cofactor lower bounds are unchanged, as are both base first-coordinate entries used for pivot switching.
The normalized column estimates at the alternatives follow from the scaled cofactors, the skew supremum and the order.
Thus the two responses have norms \(e^{o(n)}\) as upper bounds and their difference has norm at most \(e^{-t+d_*+o(n)}\).
Also \(\|R_i w_i\|\le e^{o(n)}\) by \(\|R_i\|\le e^{u+o(n)}\), the increment bound and (12).

The transport identities (21) there are algebraic in the two decompositions of \(B_s\), including the zero row and column of the remainders.
The extra suprema and the sampled pivot bound give
\(\|R a\|+\|R^{\mathsf T}a\|\le e^{o(n)}\).
Consequently the contraction with \(a-e_j x^{\mathsf T}a\) in (21) gives the same bound on both deleted images of that vector.
The error from the sum of the increments after this contraction is at most \(e^{-t+a_*+o(n)}\).
The product corrections in the two pivot identities cost \(e^{-t+o(n)}\) by the bounded scalar pairings with the \(j\)-th axis and the cofactor ratios, as there.
Hence (22) gives
\[
          |w_i^{\mathsf T}(I-x e_i^{\mathsf T}/x_i)
                             (R+R^{\mathsf T})a|\le e^{-t+h_*+o(n)} .
\]
For the columns
\[
                   Y=\left(\beta_j x,\,
                            \beta_j(R+R^{\mathsf T})a/\Gamma_j\right)
\]
the [wedge transfer](Yin_C_F0546_v1.md#second-recovery) therefore gives the bound \(e^{-s_*+h_*+o(n)}\) on \(D_1\) for the wedge of the observed first-channel row with its packet, after multiplication by \(\beta_j^2 x_i/\Gamma_j\) in the last display.
All annulus transfers use the bounded denominator clearing explained above.
We can also multiply both columns by this denominator for any polynomial tests and divide the recovered first column by the same scalar at each point.
The distinguished weight costs at most \(3n\) on division.
The columns have norm at most \(e^{O(w)}\) on \(D^+\) and minimum stretch at least \(e^{-g_0/4}\) on \(D\) off relative area \(O((w+\log n)/g_0)\), by submean using the column choice at \(z_*\), the pivot bound and the zero second entry at the pivot.

For the residual test, in the quotient in (11) we have
\[
                        N R a\equiv a,\qquad
                      N^{\mathsf T}R^{\mathsf T}a\equiv a .
\]
For the first identity solve the full deleted system with \(G a\) extended by zero as right side, and multiply the restricted output by \(G^{-1}\).
For the second solve the full transposed deleted system with \(a\) extended by zero and multiply the restricted solution by \(G^{\mathsf T}\).
The omitted column terms lie in \(\mathcal E\) as in (11).
Thus in this quotient the second column of \(Y\) has residual under \(N\) of norm at most
\[
                 Cn^4\epsilon\,\|\beta_j R^{\mathsf T}a\|/\Gamma_j
                                                   \le e^{-s_*+a_*+o(n)}
\]
by (6) and the extra norm bound.
The first has zero residual in the quotient.
By (12) the loss after orthonormalization and multiplication by \(G\) still gives residual below \(e^{-b^4}\) in the original enlarged test.
Require that test at the variable points on relative area \(1-\delta'\) in the disk for any fixed sufficiently small \(\delta'>0\), at the fixed observation fractions in the [two-column recovery](Yin_C_F0523_v1.md#wedge).
The source \(j\) is outside \(A\).

We can now use exactly the [restricted wedge recovery](Yin_C_F0550_v1.md#second), extending the observed first-coordinate rows by zero outside \(I\).
The lower stretch and visibility apply to every linear combination, and all the compared leaves are in \(I\).
With threshold \(m_2-\alpha n\), the first column on a fixed positive fraction of sites lies within \(e^{-m_2+\alpha n+10g_0}\) of the indicated fixed small space there.
For the recovery under the original \(L\) use the **full** first column before restriction, with residual of norm at most \(e^{-t}\), unchanged by \(G\).
The [original recovery inequality](Yin_C_F0523_v1.md#statement) gives the full column within \(e^{-m_2+\alpha n+12g_0}\) with at most \(n^{3/20}\) extra dimensions and the common axes.
Restrict to \(I\), divide by the pivot cofactor and use \(\|x-y'\|\le e^{-t+d_*+o(n)}\) at the passing points.
The gap gives the corresponding two leading columns with slack by (12).
The relative area loss is at most \(\delta'+O(n^{-c}+(w+\log n)/g_0)\) for some fixed \(c>0\), sufficient for the second disk requirement.
This contradicts the second failure and proves its specified-point probability estimate.

<a id="area"></a>
## Returning to the original inverse

Apply the [disk summation](Yin_C_F0546_v1.md#finish) to the two specified-point bounds with the stages above.
The first experiment used the original exposures, including the original site sets even when some later centers are omitted.
The second used the new preparation only at fixed cut sizes.
In particular its graph constants and its visibility fractions do not have to track a decreasing \(\rho\).
The event \(\epsilon<u_n\) has summable probability and is excluded in the tests.
The original disk height fraction and the additional tests are taken as in the [area schedule](Yin_C_F0557_v1.md#schedule), allowing small neighborhoods of the finite exclusions and counting each common set of axes only once per compact region.
All new tests are jointly Borel, including the tests for simultaneous thresholds and the choices of spaces by rational approximation with slack.
Integrating the two probabilities with their hypotheses, Markov and summation over \(O(n^{1/100})\) disks show that eventually the two failures together occupy at most half of each disk.
The other tests hold on more than three quarters of each retained disk off disks of vanishing total area.
Thus \(z_*\) and a passing pivot in the second test can be chosen on each retained disk.
The chosen \(s_*\) is then used on that disk.

The sum of the extra subspaces costs \(O(n^{1/100+1/5})\) dimensions per compact chart, also after taking restrictions and the images under channel units.
When \(m_1<t/2\), we have \(d_*-m_1\le20\alpha n\), and either \(s_*-2m_1\le80\alpha n\) or \(s_*-2m_2=0\).
Use (8) and the norm bounds on the other disks to obtain a normalized log cost at most \(200\alpha+o(1)\) outside the stated area losses.
Sending tolerances, coordinate and dimension budgets to zero on a countable exhaustion gives level-independent removed spaces of dimension \(o(n)\) on \(I\) with complementary projections \(Q\) such that
\[
                        n^{-1}\log K_*(Q B_s Q^{\mathsf T})\to0         \tag{13}
\]
in area on compact regular regions on all sheets.
Enlargement of the removed spaces preserves this estimate since the two tests are suprema over contractions after projection.

Choose the [strengthened principal approximation](Yin_C_F0546_v1.md#finish) on \(T_0\).
At each fixed size both the true inverse on \(O\) and its second exterior power are approximated to error one off the stated small areas almost surely eventually along invertible sizes.
This is by a deterministic principal change tending to zero, chosen for these two tests together as there.
All previous estimates were for such a change, and (4) has no dependence on its magnitude.
Restriction and multiplication by \(G\) multiply the errors by at most a fixed constant on each compact regular patch, also in the exterior square.
Thus (13) holds for the restriction of \(P^{-1}G\), since the skew norm and the directional determinants then change by at most fixed constants.

<a id="minors"></a>
## Removing the last logarithm

We give the signed minor comparison explicitly because the denominator in the channel change can vary with the diagonals.
Pad the removed spaces with every omitted axis in \(T\), include the initial spaces needed for the [one-logarithm comparison](Yin_C_F0540_v1.md#statement) for \(P\) and their conjugates, and take all channel matrix-unit images of these spaces and the previous ones.
Write \(E\) for the resulting space of dimension \(k=o(n)\).
If the one-logarithm comparison used a different initial erasure, include all its omitted axes in \(E\) as well.
In particular \(E,\bar E\) and their orthogonal complements are invariant under all sitewise channel matrices.
For
\[
                C_0=\pi_{E^\perp}P^{-1}|_{\bar E^\perp}
\]
the comparisons at cutoffs one and two, with the same prescribed minor term, give
\[
     \frac{\log|\det P|+\log^+s_1^\downarrow(C_0)}n-b_n'
                      \longrightarrow q\,l(P(s)),\qquad
                   \log^+s_2^\downarrow(C_0)=o(n)                      \tag{14}
\]
in area, with a real scalar \(b_n'\) common to the disks and sheets.
Both spaces have exterior degree zero.

Take a unitary \(U_0\) with first \(k\) columns spanning \(E\), independent of the level, and use the [numerical determinant ratio](Yin_C_F0544_v1.md#statement) at \(p=1\) for
\[
                      M'=U_0^{\mathsf T}G^{-1}P U_0 .
\]
Its ordinary inverse corner \(B'\) represents the compression in (13) for the enlarged space, in orthonormal coordinates on the two sides.
Indeed the ordinary columns of \(U_0\) and their conjugates identify the two complements.
The zero-padded and coordinate versions of the directional tests agree by the isometry and its transpose.
Consequently \(\log K_*(B')=o(n)\) in area.
The singular values of \(B'\) agree up to fixed factors on compacts with those of \(C_0\) since \(G\) maps \(\bar E^\perp\) bijectively to itself with bounded condition and bounded norm and inverse norm.
The norm of the ordinary corner of \(M'\) is polynomially bounded there by the ordinary diagonal bound, the almost-sure polynomial bound on all normalized strict upper entries from second moments, and the bounded field matrices.
By (14), (1)–(2) of the numerical comparison give for its signed ratio \(\rho'\)
\[
                     \log^+s_1^\downarrow(C_0)+\log\rho'=o(n)
\]
in area on each compact regular region.

For the two nonzero families defining \(\rho'\), every minor has order at most \(2k+1\).
Clear a common denominator of \(G^{-1}\) to power \(2k+1\) in **both** families, including any fixed denominators of the other generators if needed.
This changes neither the ratio nor the signed pairing in each minor order.
The new families have degree \(O(k+1)=o(n)\) in fixed generators, even though their numerical coefficients may depend on the entire sample.
The [algebraic norm bound](Yin_C_F0506_v1.md#statement) applied to their maximum norms gives \(\log\rho'=a_n+o(n)\) with real \(a_n\) common to all disks and sheets.
Thus (14) gives (1) for \(P\) in area with \(c_n=b_n'+a_n/n\).
Exhaustion outside the finite base exclusions gives convergence in area on every disk.
The determinant of \(P\) has degree \(O(n)\) in the generators, so the [fixed exponent criterion](Yin_C_F0506_v1.md#limit) upgrades this to every stated norm.
The fixed channel changes and the initial deterministic subsequence argument give (1).

<a id="generic"></a>
## A test on the common divisors of coefficients

The [assembly and noise argument](Yin_C_F0526_v1.md#assembly) now gives the realization assertions.
It uses (1) on the field-invertible sizes of each relevant block, also for every deterministic positive sequence of normalized Gaussian input perturbations.
The latter retain the array hypotheses and the same algebraic block ranks.
The optional pathwise skew alternative for original sizes is unchanged.

More generally, in a numerator \(L_z\) as in that theorem, choose any set of marked letters whose individual coefficients have rank at most one.
Substitute generic \(n\)-square matrices for all inputs with independent commuting variables.
Write the generic determinant as a polynomial in the **entries of the marked matrices** with coefficients in the polynomial ring in the other entries over the field.
Suppose at every sufficiently large size the determinant is nonzero and the greatest common divisor of those coefficients is a polynomial over \(\mathbb C\) up to a nonzero field scalar.
Then the same realization conclusions hold.

Indeed each diagonal block of the strict flag meeting a marked letter has a rank-one noise coefficient, because restriction of the transformed coefficient cannot increase its rank.
Every other diagonal determinant divides all the coefficients just described, since the determinant factors into the strict diagonal determinants up to a nonzero field factor.
It is thus proportional to a complex polynomial by the [factor argument and constant tuple theorem](Yin_C_F0551_v1.md#argument).
This applies at every sufficiently large size, so every unmarked strict tuple is equivalent to a constant tuple.
These are exactly sufficient alternatives for the new assembly.
The common divisor condition holds, in particular, if **any** coefficient of the scalar scaling parameter in the determinant with all marked matrices multiplied by that parameter is nonzero and proportional to a complex polynomial, since the divisor divides that coefficient as well.
This gives the stated top coefficient criterion.
The [specified realization of (2)](Yin_C_F0551_v1.md#noise) has the prescribed nonzero leading term by the common substitution assumption.
No energy lower bound on the other marked letters enters this argument.

## Current assessment

[Selected decision](#decision-rank-reviewed)

## Assessment history

### Decision rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:57 |
| status | open |
| reason | The combination of pointwise scalar fitting with two full channel pivot tests and the generic coefficient criterion awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict comparison](#statement) | All invertible sizes at minimum active rank one. This includes the realization consequences and generic coefficient criterion below. |
| support | [Realizations](#assembly) | Affine consequences and marked matrix expressions. |
| support | [Common divisors](#generic) | Generic coefficient criterion. |
| argument | [Coordinates](#argument) | Whole proof from the sign reduction through the common divisor argument. |
| support | [Elimination](#scalar) | Single-point Moore–Penrose equations. |
| support | [Scales](#schedule) | Simultaneous thresholds and order of all schedules. |
| support | [Pivots](#pivots) | Full channel restriction, coefficient changes and heights. |
| support | [First experiment](#first) | Original ordinary product and the fitted residual. |
| support | [Second experiment](#second) | Retained product, transported wedge, visibility and recovery. |
| support | [Area](#area) | Simultaneous projections, comparison disks and approximation. |
| support | [Minor ratio](#minors) | Removing the projected logarithm in the presence of a moving denominator. |
| support | [Assembly](#generic) | Affine application and generic determinant divisibility. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry assumptions. |
| dependency | [strictly expanding block](Yin_C_F0424_v1.md#statement) | Strict expansion and specialization. |
| dependency | [affine realization theorem](Yin_C_F0526_v1.md#statement) | All affine conditions and event conventions. |
| dependency | [top coefficient criterion](Yin_C_F0551_v1.md#criterion) | Earlier degree requirement. |
| dependency | [square expressions](Yin_C_F0551_v1.md#statement) | Specified square realizations. |
| support | [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question. |
| dependency | [compatible signs and the simultaneous comparison](Yin_C_F0536_v1.md#statement) | Compatible sign patterns and the positive lower bound case. |
| dependency | [deterministic interval argument](Yin_C_F0557_v1.md#argument) | Deterministic subsequences without coupling assumptions. |
| dependency | [strict comparison](Yin_C_F0526_v1.md#strict) | Fixed channel changes. |
| dependency | [deterministic diagonal](Yin_C_F0554_v1.md#argument) | Common conjugation by the fitted diagonal. |
| dependency | [conjugated many-column implication](Yin_C_F0556_v2.md#statement) | Many-column implication, including joint measurability and the conjugated convention. |
| dependency | [field preparation](Yin_C_F0559_v1.md#statement) | Common scale, fitted channel and enlarged sites with (1). |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#statement) | Original sites, ordinary estimates and exposure. |
| dependency | [principal change](Yin_C_F0509_v1.md#ordinary) | Changed ordinary complement. |
| dependency | [original recovery inequality](Yin_C_F0523_v1.md#statement) | Force and recovery on the original sites. |
| dependency | [single deletion](Yin_C_F0548_v1.md#argument) | No shrunk subspace after one deletion. |
| dependency | [free finiteness](Yin_C_F0385_v17.md#statement) | Zero-atom exclusion. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Singular laws at an evaluation. |
| dependency | [two substitutions (4)–(7)](Yin_C_F0550_v1.md#argument) | Equations (4)–(7) with the actual numerical inverse. |
| dependency | [central experiment before the second erasure](Yin_C_F0557_v1.md#first) | Central cube, matching, packets, conditioning and losses. |
| dependency | [pointwise Schur comparison](Yin_C_F0558_v1.md#statement) | Fitted pair with corrected drift at the specified threshold. |
| dependency | [field comparison](Yin_C_F0559_v1.md#comparison) | Comparison on all sheets at a common deterministic rank cutoff. |
| dependency | [real formula test](../audits/literature/Cos00/readme.md#ordered-real-field) | Joint Borel tests and choices. |
| dependency | [simultaneous comparison](Yin_C_F0536_v1.md#plane) | Fubini and exceptional area with decreasing fractions. |
| dependency | [area schedule](Yin_C_F0557_v1.md#schedule) | First-stage choices and grid tests. |
| dependency | [original grid and initial projections](Yin_C_F0546_v1.md#argument) | Heights, initial projections and disks without an isolated loss. |
| dependency | [pivot estimates (7)–(9)](Yin_C_F0546_v1.md#pivots) | Cofactor estimates and the determinant expansion. |
| dependency | [integrated oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Integrated norm estimates. |
| dependency | [annulus argument](Yin_C_F0492_v1.md#statement) | Sampling, transfer and degree convention. |
| dependency | [numerical determinant ratio](Yin_C_F0544_v1.md#statement) | Signed ratio and rank-two test on a numerical matrix. |
| dependency | [two disk requirements](Yin_C_F0557_v1.md#thresholds) | Two accuracy targets. |
| dependency | [Borel disk tests](Yin_C_F0546_v1.md#plan) | Disk formulation and area tolerances. |
| dependency | [simultaneous axes](Yin_C_F0557_v1.md#columns) | Many axes and the full-column estimates through (11). |
| dependency | [second experiment with complex entries](Yin_C_F0557_v1.md#second) | Complex packet errors and conditioning. |
| dependency | [original experiment](Yin_C_F0546_v1.md#selection) | Probability estimates together with event tests. |
| dependency | [pivot transport (19)–(22)](Yin_C_F0546_v1.md#second) | Identities and inequalities (19)–(22). |
| dependency | [wedge transfer](Yin_C_F0546_v1.md#second-recovery) | Wedge, submean and residual tests. |
| dependency | [two-column recovery](Yin_C_F0523_v1.md#wedge) | Linear observations in a two-column test. |
| dependency | [restricted wedge recovery](Yin_C_F0550_v1.md#second) | Restricted response and original first-column recovery. |
| dependency | [strengthened principal approximation](Yin_C_F0546_v1.md#finish) | Area summation and simultaneous exterior-square approximation. |
| dependency | [one-logarithm comparison](Yin_C_F0540_v1.md#statement) | Both cutoffs with the same minor normalization. |
| dependency | [algebraic norm bound](Yin_C_F0506_v1.md#statement) | Degree bounds on the two small-minor families and the full determinant. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | From convergence in area to every stated local norm. |
| dependency | [assembly and noise argument](Yin_C_F0526_v1.md#assembly) | Exact, projective, Gaussian, Taylor and potential consequences. |
| dependency | [factor argument and constant tuple theorem](Yin_C_F0551_v1.md#argument) | Projectively constant determinants and constant diagonal tuples. |
| dependency | [specified realization of (2)](Yin_C_F0551_v1.md#noise) | Realization and leading coefficient for square expressions. |

### Decision rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:04 |
| status | proved |
| reason | The independent review verifies the pointwise-to-field choices and the two exposures. Full channel pivots allow a moving auxiliary determinant, and a common power of the channel denominator suffices for the signed ratio. This proves the centered strict comparison and both realization consequences, including the common divisor test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Strict comparison](#statement) | All invertible sizes at minimum active rank one. This includes the realization consequences and generic coefficient criterion below. |
| support | [Realizations](#assembly) | Affine consequences and marked matrix expressions. |
| support | [Common divisors](#generic) | Generic coefficient criterion. |
| argument | [Coordinates](#argument) | Whole proof from the sign reduction through the common divisor argument. |
| support | [Elimination](#scalar) | Single-point Moore–Penrose equations. |
| support | [Scales](#schedule) | Simultaneous thresholds and order of all schedules. |
| support | [Pivots](#pivots) | Full channel restriction, coefficient changes and heights. |
| support | [First experiment](#first) | Original ordinary product and the fitted residual. |
| support | [Second experiment](#second) | Retained product, transported wedge, visibility and recovery. |
| support | [Area](#area) | Simultaneous projections, comparison disks and approximation. |
| support | [Minor ratio](#minors) | Removing the projected logarithm in the presence of a moving denominator. |
| support | [Assembly](#generic) | Affine application and generic determinant divisibility. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry assumptions. |
| dependency | [strictly expanding block](Yin_C_F0424_v1.md#statement) | Strict expansion and specialization. |
| dependency | [affine realization theorem](Yin_C_F0526_v1.md#statement) | All affine conditions and event conventions. |
| dependency | [top coefficient criterion](Yin_C_F0551_v1.md#criterion) | Earlier degree requirement. |
| dependency | [square expressions](Yin_C_F0551_v1.md#statement) | Specified square realizations. |
| support | [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the planar question. |
| dependency | [compatible signs and the simultaneous comparison](Yin_C_F0536_v1.md#statement) | Compatible sign patterns and the positive lower bound case. |
| dependency | [deterministic interval argument](Yin_C_F0557_v1.md#argument) | Deterministic subsequences without coupling assumptions. |
| dependency | [strict comparison](Yin_C_F0526_v1.md#strict) | Fixed channel changes. |
| dependency | [deterministic diagonal](Yin_C_F0554_v1.md#argument) | Common conjugation by the fitted diagonal. |
| dependency | [conjugated many-column implication](Yin_C_F0556_v2.md#statement) | Many-column implication, including joint measurability and the conjugated convention. |
| dependency | [field preparation](Yin_C_F0559_v1.md#statement) | Common scale, fitted channel and enlarged sites with (1). |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#statement) | Original sites, ordinary estimates and exposure. |
| dependency | [principal change](Yin_C_F0509_v1.md#ordinary) | Changed ordinary complement. |
| dependency | [original recovery inequality](Yin_C_F0523_v1.md#statement) | Force and recovery on the original sites. |
| dependency | [single deletion](Yin_C_F0548_v1.md#argument) | No shrunk subspace after one deletion. |
| dependency | [free finiteness](Yin_C_F0385_v17.md#statement) | Zero-atom exclusion. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Singular laws at an evaluation. |
| dependency | [two substitutions (4)–(7)](Yin_C_F0550_v1.md#argument) | Equations (4)–(7) with the actual numerical inverse. |
| dependency | [central experiment before the second erasure](Yin_C_F0557_v1.md#first) | Central cube, matching, packets, conditioning and losses. |
| dependency | [pointwise Schur comparison](Yin_C_F0558_v1.md#statement) | Fitted pair with corrected drift at the specified threshold. |
| dependency | [field comparison](Yin_C_F0559_v1.md#comparison) | Comparison on all sheets at a common deterministic rank cutoff. |
| dependency | [real formula test](../audits/literature/Cos00/readme.md#ordered-real-field) | Joint Borel tests and choices. |
| dependency | [simultaneous comparison](Yin_C_F0536_v1.md#plane) | Fubini and exceptional area with decreasing fractions. |
| dependency | [area schedule](Yin_C_F0557_v1.md#schedule) | First-stage choices and grid tests. |
| dependency | [original grid and initial projections](Yin_C_F0546_v1.md#argument) | Heights, initial projections and disks without an isolated loss. |
| dependency | [pivot estimates (7)–(9)](Yin_C_F0546_v1.md#pivots) | Cofactor estimates and the determinant expansion. |
| dependency | [integrated oscillation estimate](Yin_C_F0500_v1.md#oscillation) | Integrated norm estimates. |
| dependency | [annulus argument](Yin_C_F0492_v1.md#statement) | Sampling, transfer and degree convention. |
| dependency | [numerical determinant ratio](Yin_C_F0544_v1.md#statement) | Signed ratio and rank-two test on a numerical matrix. |
| dependency | [two disk requirements](Yin_C_F0557_v1.md#thresholds) | Two accuracy targets. |
| dependency | [Borel disk tests](Yin_C_F0546_v1.md#plan) | Disk formulation and area tolerances. |
| dependency | [simultaneous axes](Yin_C_F0557_v1.md#columns) | Many axes and the full-column estimates through (11). |
| dependency | [second experiment with complex entries](Yin_C_F0557_v1.md#second) | Complex packet errors and conditioning. |
| dependency | [original experiment](Yin_C_F0546_v1.md#selection) | Probability estimates together with event tests. |
| dependency | [pivot transport (19)–(22)](Yin_C_F0546_v1.md#second) | Identities and inequalities (19)–(22). |
| dependency | [wedge transfer](Yin_C_F0546_v1.md#second-recovery) | Wedge, submean and residual tests. |
| dependency | [two-column recovery](Yin_C_F0523_v1.md#wedge) | Linear observations in a two-column test. |
| dependency | [restricted wedge recovery](Yin_C_F0550_v1.md#second) | Restricted response and original first-column recovery. |
| dependency | [strengthened principal approximation](Yin_C_F0546_v1.md#finish) | Area summation and simultaneous exterior-square approximation. |
| dependency | [one-logarithm comparison](Yin_C_F0540_v1.md#statement) | Both cutoffs with the same minor normalization. |
| dependency | [algebraic norm bound](Yin_C_F0506_v1.md#statement) | Degree bounds on the two small-minor families and the full determinant. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | From convergence in area to every stated local norm. |
| dependency | [assembly and noise argument](Yin_C_F0526_v1.md#assembly) | Exact, projective, Gaussian, Taylor and potential consequences. |
| dependency | [factor argument and constant tuple theorem](Yin_C_F0551_v1.md#argument) | Projectively constant determinants and constant diagonal tuples. |
| dependency | [specified realization of (2)](Yin_C_F0551_v1.md#noise) | Realization and leading coefficient for square expressions. |
| review | [Independent review](../audits/reviews/Yin_R_F0563_v1.md#finding) | Independent review of the general rank-one comparison, realization consequences and generic common divisor test. |
