---
author: Yin
---

# An almost sure limit from one fluctuating rectangle per nonconstant orbit

<a id="statement"></a>
## A test using a rectangle in one letter for each nonconstant orbit

A development agent for Yin obtained this comparison for [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) on 2026-12-27.
It gives an almost sure result for mixed families of signed letters, including upper-entry laws supported on two points and laws with arbitrarily slowly growing expected degree before centering.
It uses the actual Moore–Penrose inverse on every singular size.
The additional hypothesis concerns a fluctuation on one rectangle for each nonconstant orbit, with a condition on the other columns explained below.

Use fixed affine pencils in selfadjoint letters with
\[
  M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
  R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
  R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(D,Q\) have orders \(m,q\).
The tuple \(s\) is a free family of standard semicirculars in a finite von Neumann algebra with a faithful normal tracial state.
Assume that \(Q(s)\) is injective and use its affiliated inverse.
Take the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off), (D-trunc) and arbitrary coupling over the sizes.
After one common deterministic diagonal unitary change at each size suppose the strict upper entries of letter \(j\) lie on \(\theta_j\mathbb R\) for \(\theta_j=1\) or \(\mathrm i\).
Use the signed transposition of [the combined flag](Yin_C_F0653_v1.md#signed) with \(\sigma_j=\theta_j^2\).
Use the three groups with diagonal \(Q^*,M_z,Q^*\) of total order \(d=m+3q\).
Allow arbitrary strict flags over the level extension, including multiplicities and silent layers.
Discard unused letters and write \(g\) for the number of remaining letters.

For each orbit of nonconstant strict types of the numerator under signed transpose, select a letter \(*\) active on that orbit.
It may also occur in \(Q\).
Make the following assumptions separately for each such selection.
The signs and choices may vary with size, by taking the finitely many corresponding subsequences.
Use fixed \(0<\nu<\delta<1\), constants \(c,C>0\) and deterministic \(4\log n\le v_n\le n^\nu\) eventually.

1. Choose deterministic disjoint sets \(I_*,J_*\) of at least \(c n\) sites each.
   In the rectangle \(I_*\times J_*\) the entries of the selected letter, in that order, admit independent representations
   \[
        W_{*,il}=\frac{\theta_*}{\sqrt n}(b_{il}+\eta_n Z_{il}),\qquad
        \mathbb E[Z_{il}\mid\mathcal D_{il}]=0,\qquad
        c\le\mathbb E Z_{il}^2\le C,\qquad
        |Z_{il}|\le C n^{(1-\delta)/2},\qquad
        \eta_n\ge e^{-v_n}.                                         \tag{1}
   \]
   The variables in parentheses are real, the record \(\mathcal D_{il}\) includes \(b_{il}\), and \(\eta_n\) is deterministic and common to the rectangle.
   No conditional lower variance is required.
2. Write
   \[
        p_{ilj}=1-\sup_{w\in\mathbb C}
                   \Pr\{|W_{j,il}-w|\le e^{-v_n}\}\qquad(i\ne l).
   \]
   For each letter \(j\) choose a deterministic set \(D_j\) of columns such that
   \[
           \sum_{i\in J_*\setminus\{l\}}p_{ilj}\ge c n
                                         \qquad(l\in D_j).           \tag{2}
   \]
   The empty set is permitted.
   On the other columns, with the physical diagonal removed, assume an almost sure eventual decomposition
   \[
        W_j^\circ\pi_{D_j^c}=S_j+T_j,\qquad
                            \sum_j\operatorname{rank}T_j\le K_0       \tag{3}
   \]
   with \(K_0\) fixed.
   Here \(\pi_D\) is coordinate projection, and \(W_j^\circ\) has zero diagonal.
   The matrices in (3) may depend on the whole sample and need no norm bound.
   Join \(i\ne l\) in an undirected graph if some \(S_j\) has a nonzero entry in either order there.
3. For deterministic \(\lambda_n\to\infty\), \(1\le\lambda_n\le\log n\), \(t_n\to\infty\), \(t_n=o(\lambda_n)\), put \(a_n=\lceil n e^{-t_n}\rceil\).
   Off a deterministic set of at most \(a_n\) columns, assume for every letter
   \[
                  \sum_{i\ne l}\min\{p_{ilj},\lambda_n/n\}
                                  \ge c\lambda_n .                   \tag{4}
   \]
   Let \(J_{\rm bad}\) consist of all sites with some diagonal larger in modulus than \(e^{v_n}\), or a nonzero diagonal in a negative-sign letter.
   With \(N_d(E)\) denoting the sites at distance at most \(d\) from \(E\), including \(E\), require for the same parameters that almost surely
   \[
                  \max_{|E|\le a_n}|N_d(E\cup J_{\rm bad})|=o(n).     \tag{5}
   \]
   The same bound then holds for each fixed multiple of \(a_n\), by partitioning \(E\).

The probability condition (4) alone follows from (L-off) at some such parameters.
Indeed for independent copies \(W,W'\) on one pair, [the difference estimate](Yin_C_F0441_v1.md#sampling) gives a deterministic \(u_n\downarrow0\) with
\[
  \mathbb E|W-W'|^2\mathbf1_{\{1/n\le |W-W'|\le 2u_n\}}\ge 1/n
\]
off \(o(n^2)\) pairs in each letter.
For any center the expectation is at most \(8u_n^2\) times the probability outside its disk of radius \(e^{-v_n}\), since both copies inside the disk cannot contribute.
Remove columns having more than \(n/4\) bad entries in any one letter, then choose \(\lambda_n\) slowly enough to be at most \(1/(8u_n^2)\) and to fit the removed columns in \(a_n\) with \(t_n=\sqrt{\lambda_n}\).
This argument does not guarantee (5).

Under (1)–(5) the eigenvalue probabilities of \(R_n\) converge weakly almost surely through all sizes to the Brown probability of \(R_\infty\), with algebraic multiplicity, masses \(1/(mn)\), normalized free channel trace and a single event for all bounded continuous tests.
The mean probabilities converge weakly.
Logarithmic potentials after subtracting their respective unit disk averages converge almost surely in all local \(L^p\), \(1\le p<\infty\), and every positive finite moment of the norm error on each fixed disk tends to zero.

Only (1) is used for sampling the independent rows of the interpolation table.
The full equations bound the contributions of the columns in (2) before each restoration of a silent layer.
This leaves just the graph of (3) in the propagation of exceptional sites.
One must still pass from the image of the single selected letter to prescribed values throughout the target.
We use [the localized inverse for that image](Yin_C_F0681_v1.md#local) to make the corrections with the values on the entire fresh set of columns held fixed.
In particular the proof uses neither the first matching on the full physical solutions nor a lower bound for the reverse return probability to a rare event.
The [extension with integer vectors](#integer) also allows every letter to have a vanishing probability of leaving its main atom.

<a id="argument"></a>
<a id="target"></a>
## Which responses must hold before selection

Use the [signed three-group system, ordinary sites and identity drives](Yin_C_F0681_v1.md#targets), with no separate projection blocks.
Work at one selected orbit and its letter \(*\).
On \(b\) primary axes take the two identity drives with the same scalar sources in the signed coordinates, of bounded total support \(P\) on the available sites and least stretch at least \(n^{-C_1}\) for fixed \(C_1\).
Here and below all choices of that bound, the support bound and the width are fixed before the level count.
Use [the full equations](Yin_C_F0724_v1.md#system), retaining the two independent unmasked Gaussian lists for the border and their required orientations at deterministic sublinear prefix widths.
Such widths cover the actual nullity eventually almost surely by free injectivity, the singular laws and the prefix choice in the three-group argument.
All ordinary omissions, sign exceptions, probes and availability tests are as there.
In particular the available sites exclude \(J_{\rm bad}\).
The primary changes give the two prescribed drives by using the sign of the selected letter on the transposed solution.

Write \(X_i\) for the \(d_*\)-by-\(b\) matrix of the two vectorized identity responses at site \(i\) at one level, with \(d_*=2d^2\).
Use the [single-axis target space](Yin_C_F0681_v1.md#targets) for just the selected nonconstant orbit.
For any fixed bounds \(s_0,m_0,s_1,k_0\) as in [the simultaneous prescription](Yin_C_F0681_v1.md#width), take
\[
            c_*=b-d_*+1-s_0-m_0-s_1>0 .
\]
Require at most \(s_0\) common homogeneous equations on the parameters, \(m_0\) coordinate deletions and \(s_1\) additional rows on the response at up to \(k_0\) other sites.
Allow **all** assignments of these leaves, with the old coefficient convention there, including the actual signed changes in both matrix equations.
The leaf sets are fixed over a disk, and the common equations, deletions and the finite menu choices on the fixed edges may vary with the level.
For every fixed disk in a regular chart, positive site and area tolerances \(\eta_0,\epsilon_0<1\), and \(\gamma>0\), we claim the following almost sure eventual statement.
Fewer than \(\eta_0 n\) sites have even one assignment on which some unit target fails to have the prescribed preimage of norm at most \(\exp(\gamma n/200)\) on relative area greater than \(\epsilon_0\).
Use a common primary list on the disk and measurable choices of full solutions and common equations, simultaneously over these choices.
The exceptional area need not be common across assignments.

For \(h\) fixed levels use the [direct sum of the signed systems](Yin_C_F0681_v1.md#levels).
We always use almost every ordered \(h\)-tuple, with eventual tests at that tuple on an event of probability one.
On the stacked columns \(x_l\) of dimension \(D'=h b d_*\) denote the physical coefficients by \(\mathbb H_j\), \(0\le j\le g\), including the transpose signs in the second orientation.
The target space \(\mathscr T\) is the direct sum of the targets over axes and levels.
This independence across levels uses the nonconstant selectors after excluding coincidences of the translated types, including transpose coincidences.
The selected image and the full output space are
\[
               \mathscr C=\mathbb H_*\mathscr T,\qquad
               \mathscr U=\sum_{j>0}\mathbb H_j\mathscr T.
\]
Every coefficient including the drift sends \(\mathscr T\) into \(\mathscr U\).
Since the letter is active on each selected class, the pure linked maps give \(\dim\mathscr C\ge hb\).
Even when \(\mathscr C\) is proper in \(\mathscr U\), the restriction \(P_j'=\mathbb H_j|_{\mathscr T}:\mathscr T\rightarrow\mathscr U\) has an invertible substitution and every simple quotient sees the selected letter.
These facts are the [ideal and quotient assertions at (3)](Yin_C_F0681_v1.md#targets).

Put \(w_l=\theta_*\mathbb H_* x_l\).
For a fixed \(\beta>0\) small enough, eventually for every complex row \(f\) and all the solutions above,
\[
   \#\{l\in J_*\cap O\setminus P:
        |f w_l|\ge e^{-4(\log n)^3}\|f|_{\mathscr C}\|\}\ge\beta n .  \tag{6}
\]
Here \(O\) denotes the ordinary sites.
Indeed use the [signed scalar observation at (6)](Yin_C_F0681_v1.md#population) on \(f\theta_*\mathbb H_*\), with the exceptional fraction smaller than \(c/4\).
The right inverse on the fixed image space at the tuple gives the indicated norm up to a constant absorbed in the exponent.
The omitted sites and primary support cost \(o(n)\).
This is a statement on actual solutions using (L-off), independent of the sampling in (1).

In the full equations use \(\widetilde W_j=W_j^\circ+\widetilde D_j\), setting the diagonal to zero on \(J_{\rm bad}\) and keeping it elsewhere.
The two orientations now use exact signs.
Move all discrepancies into unrestricted forces on \(J_{\rm bad}\), for these estimates only.
Thus the system being tested satisfies
\[
    \mathbb H_0x_i+\sum_{j>0,l}\widetilde W_{j,il}\mathbb H_j x_l
           = f_i'+(G_0 Z')_i,\qquad
                \operatorname{supp}f'\subseteq P\cup J_{\rm bad}.    \tag{7}
\]
We write \(G_0\) for the independent Gaussian lists, and \(Z'\) for arbitrary common coefficients, using rows for their product and transposing at the site.
On restriction to \(O\) the omitted columns are among the allowed translations, with the specified sparse drives on \(P\) unchanged.
The full inverse throughout the spectral argument uses the original diagonal.

<a id="exterior"></a>
## Two exterior estimates on the original samples

Write \(H_n=n^{10}e^{v_n}\).
The norms of the zero-diagonal letters and \(G_0\) are at most \(n^3\) eventually almost surely by the second moments and summability.
We use two further estimates, both simultaneous over complex scalar coefficients.
The first adapts [the comparison with copied rows](Yin_C_F0719_v1.md#rectangle).
The second uses the two order statistics of [the sparse graph argument](Yin_C_F0800_v1.md#quantile) with the Gaussian term already bounded.

For sufficiently small fixed \(\zeta>0\), almost surely eventually, if \(|F|\le\zeta n\) and
\[
       \left|\sum_{j>0,l\in F}W_{j,il} a_{jl}+(G_0 z')_i\right|
                                  \le1\qquad (i\in J_*\setminus F),
\]
then every coefficient of \(z'\) and every \(a_{jl}\) with \(l\in D_j\) has modulus at most \(H_n\).
Indeed if one such \(a_{jl}\) is larger, for any fixed coefficients and sets the total failure probability over the tested rows of even the relaxed bounds of two on both components is at least \(cn-|F|\).
Condition on every summand but that one and use (2), since the preimage of the square fits in a disk of radius \(e^{-v_n}\).
For one large Gaussian coefficient the total has a positive linear lower bound by the Gaussian density.
On independently copied rows, a fixed witness therefore fails at a positive fraction of sites with probability at least one half for all large sizes.
Choose a rational witness from the original rows by relaxing the component bounds to strict inequalities at two, keeping the strict violation on a coefficient.
The copied rows use only independent pairs crossing from \(F\) and independent Gaussian rows.
Swap the two copies independently at each row.
Given both lists the pass patterns number at most \(\exp(O(\zeta\log(1/\zeta)n)+o(n))\), by the real hyperplane count for at most \(8n\) thresholds in \(2g|F|+o(n)\) variables as in the copied-row proof.
For a fixed pattern, receiving all passes in the original list and a positive fraction of failures in the second costs \(2^{-c' n}\) for some \(c'>0\).
The union over \(F\) fits this bound by decreasing \(\zeta\).
This proves the assertion, including when coefficients on the other columns are arbitrary.
It applies at any positive output bound by scaling.

Here is the second estimate, for each fixed \(\alpha>0\) sufficiently small.
For \(2a_n\le l\le\zeta n\), \(|F|=2l\), fix \(P\) of the indicated bounded size.
Whenever
\[
          \left|\sum_{j>0,r\in F} W_{j,ir}a_{jr}\right|\le 1
                      \qquad(i\notin F\cup P\cup J_{\rm bad}),
\]
fewer than \(\alpha l\) sites \(r\in F\) outside the deterministic exceptions of (4) have \(\max_j |a_{jr}|>H_n\), almost surely eventually.
Here \(\zeta\) can be decreased for this \(\alpha\).
Condition on the diagonal data with \(|J_{\rm bad}|=o(n)\), using any fixed sufficiently small fraction as an upper bound at the given size.
For fixed sets and an offending coefficient list choose one offending letter at each of at least \(\alpha l\) sites.
On an exterior row put \(s_i\) equal to the sum of the capped probabilities in (4) at these chosen positions.
Two independent copies of any chosen entry differ by more than \(e^{-v_n}\) with probability at least \(p_{irj}\), by conditioning on the first.
If any such separation holds, interchange the first separated pair with a fair coin.
The rule preserves the marginal law, and at most one choice passes both relaxed component bounds at two.
Thus the failure probability is at least \((1-e^{-s_i})/2\).
We have
\[
       \sum_i s_i\ge c\alpha\lambda_n l/2,\qquad
       \max_i s_i\le 2\lambda_n l/n
\]
on the tested rows, by (4) and the cap after choosing \(\zeta\) small.
The total failure probability is at least \(c_\alpha\min(\lambda_n l,n)\).
Repeat the copied-row count without Gaussian variables.
The pattern cost together with \(F,P\) has logarithm \(O(l\log(e n/l)+\log n)\).
For \(\lambda_n l\le n\) this is absorbed since \(\log(e n/l)\le1+t_n=o(\lambda_n)\).
In the other range decrease \(\zeta\) again.
The remaining bound \(\exp(-c'_\alpha\min(\lambda_n l,n))\) is summable over \(l,n\), since \(a_n=n^{1-o(1)}\).
This use of the diagonal data requires only within-size independence, by bounding the joint probability of failure and the stated diagonal count before summation.
The count holds eventually by (5).

<a id="restoration"></a>
## Restoring the silent coordinates without enlarging the graph

For any row \(\lambda\) on the stack, assume \(|\lambda x_l|\le1\) on all but a sufficiently small fixed fraction of \(J_*\), counting the sites outside \(O\setminus P\) as misses.
Then outside \(o(n)\) sites we have
\[
           \lambda x_l=t Y_l+e_l,\qquad
                  |e_l|\le \exp\big(C_h(v_n+\log n)\log n\big),       \tag{8}
\]
under this observation hypothesis.
The row \(t\) is unrestricted.
The columns \(Y_l\) are common for all \(\lambda\) and have length at most
\[
                           K=K_0\sum_{j=0}^d (g+1)^j .
\]
The exceptions can vary with \(\lambda\).
The independence of \(K\) from \(h\) will allow us to count the leaf choices.

To see this use [the minimal pair of rows for the trace on copies](Yin_C_F0715_v1.md#cap), multiplying the solution on each copy by the corresponding coordinate of \(\lambda\).
Write \(y_i\) for the reduced inputs, \(b' y_i=\lambda x_i\) for the observation and \(L_j\) for the fixed reduced coefficients.
The common noise kernel is \(K_1=\bigcap_{j>0}\ker L_j\).
The drift and \(b'\) are each injective on \(K_1\) by the substitution and minimality.
On the whole square the reduction of (7) gives
\[
        L_0y_i+\sum_{j>0,l}\widetilde W_{j,il}L_j y_l
              = f_i''+(G_0 Z'')_i,\qquad
                 \operatorname{supp}f''\subseteq P\cup J_{\rm bad}.  \tag{9}
\]
In particular the new Gaussian coefficients are still common over all sites.

By [recovery of the first quotient](Yin_C_F0715_v1.md#cap), for an arbitrarily small fixed fraction of exceptions the projection of \(y_l\) off \(K_1\) has bounded norm off that fraction.
Here is the change for the smaller observation set.
Choose \(\lfloor cn/3\rfloor\) good observed sites, decreasing \(c\) if necessary.
In [the finite dual equations](Yin_C_F0622_v1.md#reconstruct) take the fraction parameter below \(c/8\), take the finite space large enough to recover the full noise row space, and use the entire evaluation on the observed set and the restriction to the noise rows elsewhere.
The [two-type vector bound](Yin_C_F0494_v1.md#statement) with [omitted inputs](Yin_C_F0495_v1.md#omissions) applies before the inverse bound, since this observation fraction and its complement stay bounded below.
The actual omitted inputs include the bounded supports and all ordinary omissions, and the [Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) uses the prescribed sublinear prefixes.
The equation residual is zero modulo these translations and the observed norm is \(O_h(\sqrt n)\).
Scaling the vector bound gives the asserted bounded projection, with constants allowed to depend on this fixed tuple.
The conclusion holds on the unobserved sites too, since every \(L_j\), \(j>0\), kills \(K_1\).
Thus all \(L_j y_l\), \(j>0\), are bounded off a set \(F\) of at most \(\zeta n\) sites.
On \(J_*\setminus F\) the whole \(y_l\) is bounded by the observation and injectivity on \(K_1\).
Here include in \(F\) the ordinary omissions, \(P\) and every missed observation in \(J_*\), taking the allowance for those misses and the projection loss small in terms of \(\zeta\).

On \(J_*\setminus F\) the drift and noise from \(F^c\) in (9) have norm bounded by \(C_h n^4\).
The diagonal there is ordinary.
The first exterior estimate applied to every output coordinate of (9) therefore bounds \(Z''\) and **all** \(L_j y_l\) with \(l\in D_j\), even inside \(F\), by \(C_h n^4 H_n\) in coordinate maximum.
Use no estimate yet on \(L_j y_l\) for \(l\in F\setminus D_j\).

Remove the successive common kernels of the noise maps, each time passing on the output to the quotient by the drift of that kernel.
By [the bound on the number of quotients](Yin_C_F0725_v1.md#length) this takes at most \(d\) steps independently of all copies, axes and levels.
At each step the new noise output on the new input is the image of the original \(L_j y_l\) in the corresponding output quotient.
In particular the bound on columns in \(D_j\) persists there.
In the last quotient the noise maps are jointly injective.
Its input \(\bar y_l\) is bounded off \(F\), with a bound also covering its Gaussian right side upon enlargement.

For the nonempty last quotient let \(r_l\) be the decreasing order statistics of \(\|\bar y_i\|\), and take the \(2l\) largest sites for the set in the second exterior test.
Use \(2a_n\le l\le\zeta n\).
At least \(l/2\) of the \(l\) largest sites avoid the deterministic exceptions.
By joint injectivity, one output coordinate has a noise coefficient of modulus at least \(c_h r_l\) at each of at least \(\alpha l\) of these sites, with the letter allowed to vary and \(\alpha>0\) fixed for the tuple.
On the tested exterior rows the equation bounds the contributions of these \(2l\) sites by
\[
      C_h n^4 e^{v_n}\big(r_{2l+1}+n^5 H_n\big)
\]
in modulus, using (9) after quotienting, the already bounded Gaussian term and the reassigned diagonal.
The second exterior test gives the same bound times \(H_n/c_h\) for \(r_l\).
Choose \(\zeta\) for this \(\alpha\) before the projection losses, taking \(|F|\le\zeta n\).
Iterating at \(l=2a_n,4a_n,\ldots\) until \(2l>|F|\) gives
\[
                    r_{2a_n}\le \exp\big(C_h(v_n+\log n)\log n\big).
\]
If \(|F|<2a_n\) this holds directly.
The empty quotient has no exceptional inputs.

Restore the quotient coordinates in reverse order as in [the full equations](Yin_C_F0725_v1.md#restoration).
At one step, after a fixed lift of the recovered quotient input, applying a left inverse of the drift on the deleted kernel recovers the missing part from the drift on the lift, the noise terms and the right side.
The lift has the exact noise images since the deleted kernel was killed by the noises.
Keep the terms \(W_j^\circ\pi_{D_j}\) acting on the **actual** noise images.
These terms are bounded in norm by the first exterior estimate and the polynomial norm bound on \(W_j^\circ\).
For the rest the site matrices are \(S_j+T_j+\widetilde D_j\).
On any bounded part of the inputs use their sum, of norm at most \(n^3+e^{v_n}\).
On the remaining parts apply the three terms separately.

More precisely start with the exceptional inputs of the final quotient supported on a set \(E\) of at most \(2a_n\) sites.
At each step there are new arbitrary forces on \(P\cup J_{\rm bad}\).
After \(r\) restorations every still unbounded part is a sum of vectors supported on \(N_r(E\cup P\cup J_{\rm bad})\) and vectors with each site column in the span generated by
\[
           M_1\cdots M_t z,\qquad 0\le t\le r,\qquad
        M_k\in\{S_j+\widetilde D_j:1\le j\le g\},\qquad
        z\in\bigcup_j\operatorname{ran}T_j .                          \tag{10}
\]
Indeed each \(T_j\) puts an arbitrary input directly in its range.
Each \(S_j+\widetilde D_j\) sends a supported vector into its one-step neighborhood and prepends just one symbol to a word in (10).
The fixed channel maps act on the coefficients in these descriptions.
The other contributions remain bounded as in (8) after increasing \(C_h\), since the number of restorations is fixed.
This proves (8) by taking values of a common list of site vectors from (10) using bases for the ranges and applying (5).
In particular no product of the dense columns with an arbitrary vector in (10) is needed.
The bound at each step on their true contribution was obtained **before** splitting that input into parts.

<a id="columns"></a>
## Normalization on the specified columns

Take \(\nu<\kappa'<\delta\) and \(a=(\delta-\kappa')/10>0\), independently of \(h\).
Use [the selection by quantiles](Yin_C_F0719_v1.md#gram) on the single list \(w_l\), \(l\in J_*\cap O\setminus P\).
Delete up to \(\delta_0 n\) sites each time this decreases its span, until that is no longer possible, with \(\delta_0>0\) so small that the total loss including one last quantile is admitted in (6) and (8).
There are at most \(D'\) deletions of sets.
The final span \(B_0\) contains \(\mathscr C\) by (6) and the annihilator test.
On that span take a maximizing basis of rows for absolute determinant under the bound one on the \((\lfloor\delta_0 n\rfloor+1)\)-st largest modulus on the retained list.
Write \(A_0\) for the isomorphism with these rows.
The rows extended off \(B_0\) have restriction to \(\mathscr C\) of norm at most \(e^{4(\log n)^3}\).
By replacement in the maximizing basis, for every unit row \(u\) at least \(\delta_0 n\) columns satisfy \(|u A_0 w_l|\ge 1/\sqrt{D'}\).
The lower bound \(c_h n\) on their total Gram matrix therefore survives deletion of \(o(n)\) columns.

Apply (8) to these rows times \(\theta_*\mathbb H_*\).
On deletion of the union of their \(o(n)\) exceptions this writes
\[
              A_0 w_l=T_0Y_l+e_l',\qquad
       \|e_l'\|\le\exp\big(C_h(v_n+\log n)\log n\big)
\]
with a matrix \(T_0\) having at most \(K\) columns.
Project orthogonally off its range in orthonormal coordinates there, by a map \(\Pi\).
Let \(k\le K\) be the removed dimension and \(r=\dim B_0-k\).
We will take \(hb>K\), so \(r\ge1\).
Use [the leverage deletion after projection](Yin_C_F0725_v1.md#columns).
Indeed the logarithmic determinant of identity plus the Gram matrix of \(\Pi A_0 w_l\) is \(O_h((v_n+\log n)\log n)\).
Deleting any column with squared leverage above \(n^{-1+\kappa'}\) in this augmented Gram matrix decreases that logarithm by at least \(n^{-1+\kappa'}\), by the rank-one determinant formula.
Thus the number of deletions is \(o(n)\), since \(\nu<\kappa'\).
The remaining Gram matrix still dominates \(c_h n\) times identity, so its leverage bound without the augmentation holds with a factor two.

For any sufficiently small fixed \(\lambda_0>0\), select \(J_1\) of size \(\lfloor\lambda_0 n\rfloor\) from these remaining sites.
A uniform sample without replacement retains at least a fixed positive multiple of the remaining Gram matrix with probability tending to one.
Indeed after whitening that Gram sum, the variance in a fixed unit direction is \(O(n^{-1+\kappa'})\) by the leverage bound and nonpositive correlations of distinct inclusion indicators.
The dimension is fixed, so use a fixed net.
If \(G_1\) is the Gram matrix on \(J_1\), put \(A=\sqrt n\,G_1^{-1/2}\Pi A_0\) on \(B_0\).
Then \(A\) is onto with kernel dimension \(k\), and
\[
 \begin{split}
   v_l&=A w_l,\qquad n^{-1}\sum_{l\in J_1}v_l v_l^*=I_r,\qquad
   \max_{l\in J_1}\|v_l\|/\sqrt n\le C_{h,\lambda_0} n^{-(1-\kappa')/2},\\
   \|A|_{\mathscr C}\|&\le e^{5(\log n)^3}.                           \tag{11}
 \end{split}
\]
Only the sites in \(J_1\) will be removed from the old variables in the row equations.

<a id="corrections"></a>
## Corrections with the fresh columns held fixed

We detail the order in which the number of levels and the set of sites for correction can be chosen.
This matters because \(K n\) variables may be needed for the unbounded part, even in a test of a small number of sites.

Fix the disk and tolerances in the prescription.
At a single regular level consider \(P'(\widetilde W)\), the restriction with coefficients \(P_j'\) for the \(b\) axes at that level.
Use the inverse \(G_P\) after replacing singular values below \(1/n\) by \(1/n\) with any measurable choice at zero.
By [the localized inverse estimate](Yin_C_F0681_v1.md#local), at almost every level, for some \(\lambda_*>0\) the map
\[
           \pi_H G_P \iota_{I_*}:\mathscr C^{I_*}
                              \longrightarrow\mathscr T^H           \tag{12}
\]
has at most \(o(n)\) row singular values below \(1/n\), uniformly for \(|H|\le\lambda_* n\), almost surely.
Here \(\iota_{I_*}\) inserts the indicated channel space and \(\pi_H\) restricts to the sites in \(H\).
This use needs only that \(I_*\) have at least \(c n\) sites, that the selected letter act on every simple quotient, and the original array hypotheses.
The diagonal reassignment still gives independent arrays satisfying the hypotheses if each letter is clipped separately at \(e^{v_n}\) and all negative diagonals are set to zero.
Passing from that clipping to (7) costs \(o(n)\) ranks on \(J_{\rm bad}\).
The two repaired inverses differ by rank \(o(n)\) too, since the total repairs have rank \(o(n)\) by the weak singular laws and free injectivity of the restriction.
For the clipped arrays the upper letters and their diagonal independence are unchanged in the required sense.

Take a deterministic measurable subset of the disk of relative area at least \(1-\epsilon_0/2\) on which one \(\lambda_*>0\) suffices.
Indeed use the increasing sets of levels where the probability of the assertion with \(\lambda_*=1/j\) is one, \(j=1,2,\ldots\).
The events for the singular counts are measurable by finite-dimensional rank tests and countable limits.
Their union has full area.
For almost every fixed tuple from this subset use (12) in direct sum on the \(h\) levels.
The same small fraction \(\lambda_*\) works for every fixed \(h\), since the individual spaces, their images and the equations are direct sums.
The exceptional rank is still \(o(n)\) for fixed \(h\).

Suppose the single-level prescription fails in the sense asserted on the disk, with one fixed assignment per offending site.
For \(h\) independent uniform points of this subset, at least \(2\theta hn\) site and level pairs fail in expectation, with \(\theta=\eta_0\epsilon_0/4\).
With probability at least \(\theta\) at least \(\theta hn\) pairs fail.
Consequently at least \(\theta n/2\) sites each fail on at least \(\theta h/2\) of the levels.
Use [the incidence argument](Yin_C_F0725_v1.md#incidences), which permits different choices of failing levels at the different sites.
Take fixed
\[
         0<\tau<\min\{\theta/[16(2k_0+1)],\,\lambda_* /[4(k_0+1)]\}.
\]
Take \(h\) so large that \(hb>K\) and, writing \(\mu=c_*\theta h\tau/8\),
\[
                \mu>4K+8(k_0+1)/a .                                \tag{13}
\]
Both \(\tau\) and \(a\) were chosen independently of \(h\).
Use the preceding estimates for this \(h\).
The constants in the normalized equations can depend on the fixed tuple.

In selecting \(J_1\) take \(\lambda_0\) small after these choices.
Any bounded list of primary centers can also be excluded from its sampling pool.
The expected number of the failing sites meeting \(J_1\) in the center or their assigned leaves is at most \(C_c (k_0+1)\lambda_0 n\), since the sampling pool has at least \(cn/2\) sites.
By Markov's inequality we can impose (11) and retain at least \(\theta n/4\) failing sites with all those indices outside \(J_1\).
Exclude also the bounded primary supports and the sublinear diagonal exceptions as centers.
Select \(S\) of \(\lfloor\tau n\rfloor\) such sites with every assigned leaf outside \(S\).
This is possible since the graph of leaf assignments among these sites has average degree at most \(2k_0\) in each induced subgraph.
Repeatedly take a vertex of degree at most \(2k_0\) and discard it and its neighbors.
Set \(H=J_1\cup S\cup\bigcup_{i\in S}L_i\), with \(L_i\) the assigned leaves.
Then \(|H|\le\lambda_* n\) for the indicated small \(\lambda_0\).

For each failing pair at \(i\in S\) use the [normalized dual equation](Yin_C_F0715_v1.md#levels) at its own level,
\[
   \rho_i v_i'=1,\qquad
   \Psi_i=\rho_i X_i-a_i
              \binom{C_i}{\sum_{l\in L_i}D_{il}X_l},\qquad
            \|\Psi_i\|\le C_h e^{-\gamma n/200}.                     \tag{14}
\]
Here \(v_i'\) is one member of a fixed basis of the single-axis target at this level, \(C_i\) collects the common and deleted rows, and \(D_{il}\) are the prescribed coefficients.
Indeed a failure gives a separating row for the image of the constrained ball.
Normalize it first on the target space and then on a basis element of largest evaluation.
Subtract its projection onto the constraint rows to obtain (14).
Only a fixed level-dependent constant is lost.
Neither the rows nor the multipliers need individual norm bounds.

The following use of (12) replaces direct corrections by arbitrary vectors of \(\mathscr T\) supported on \(S\).
On \(H\) prescribe a change \(w\) equal to zero on \(J_1\), all the leaves and all untested slots.
In a failed pair prescribe the change \(v_i' r_i\) of its response matrix, where \(r_i\) is a free row of length \(b\).
For these data solve
\[
      P'(\widetilde W)E=\iota_{I_*}u,\qquad
                 \pi_H E=w,\qquad u\in\mathscr C^{I_*}.              \tag{15}
\]
A linear solution of polynomial norm cost exists on a subspace of codimension \(o(n)\) in the parameters \(r_i\) over all failing pairs.
Indeed by (12) first solve \(\pi_H G_P\iota_{I_*}u=w\) on the retained left singular space with cost at most \(n\), then take \(E=G_P\iota_{I_*}u\).
Membership in that space and killing the repair in \(P'(\widetilde W)E\) each cost \(o(n)\) homogeneous equations on the original parameters.
In particular the zero restrictions on all of \(J_1\) and the leaves were imposed **before** this codimension calculation.

For an isometry onto this parameter subspace take a square row minor of maximal modulus of full column order.
Its inverse has norm \(O_h(n)\) since every other row is a combination with coefficient moduli at most one.
Drop the sites where any one parameter coordinate was missed in the minor.
On the remaining sites \(S'\) one can prescribe all the \(r_i\) in (15) freely by setting the other selected coordinates to zero.
Write \(\mathcal F\) for the retained failing pairs.
By construction \(|S'|\ge |S|-o(n)\) and \(c_*|\mathcal F|\ge \mu n\) eventually.
Use \(r_i=-\Psi_i\) on these pairs.
The total norm of \(E,u\) is at most \(e^{-\gamma n/300}\) for all large sizes.
The new \(x'=x+E\) satisfies (14) with zero residual on all these pairs since the changes vanish on their leaves.
The same construction with arbitrary \(r_i\) supplies independent differential variations.
No unknown matrix of the linear solution of (15) will be included among the variables for counting.

<a id="tables"></a>
## The independent row experiment and the rank count

Fix \(J_1,S,S'\), the assignments, the failing levels and the other discrete choices.
Use \(I=[n]\setminus J_1\).
Only the selected letter on \(I_*\times J_1\) and its reflections are fresh.
Expose the other entries, the Gaussian lists for (7), the diagonals and all required records on old edges, then the offset records on this rectangle.
Leaf and center indices of (14) are in \(I\), so their edges are old.
The actual law at each size can be extended by conditional draws of the representation in (1) and the independent candidate constructions for the later packet selection, independently on each unordered pair before any sections.
The conditional experiment never requires the auxiliary data of a fresh letter on a fresh pair.
All conditions used to find the sets and normalized columns above are witness conditions on the actual member.
We do not condition the rectangle on them.

Apply [the row sampling estimate](Yin_C_F0724_v1.md#table) to the single list \(v_l/\sqrt n\) of (11) on \(J_1\), just on the rows \(I_*\).
For clarity let \(L\) denote the complex matrix in its nominal real decomposition, and write \(v_l/\sqrt n=L a_l+c_l\).
The real vectors \(a_l\in\mathbb R^R\) have total Gram sum \(I_R\), \(r\le R\le 2r\), and \(L:\mathbb C^R\rightarrow\mathbb C^r\) has a right inverse costing at most two.
The real singular threshold in the covariance is \(n^{-4a}\).
The sum of squared norms of \(n^{2a}c_l\) is bounded by \(2r\) and
\[
             \max_l(\|a_l\|+n^{2a}\|c_l\|)
                           \le C_{h,\lambda_0} n^{-(1-\kappa')/2+2a}.
\]
Let \(L_n'\) be the largest odd integer at most \(n^a\).
Sample \(M=(L_n')^R\) independent conditional copies of the fluctuations in each of these rows, independently between rows.
Except at probability below \(\exp(-B_1 n\log n)\) eventually for any fixed \(B_1\), including the probability of bad records before conditioning on them, the following holds simultaneously for the admissible lists.
Off at most \(\delta_1 n\) rows of \(I_*\), for every copy \(p\),
\[
      z_{ip}=\sum_{l\in J_1}Z_{il}^{(p)}a_l,\qquad
      \|z_{ip}\|_\infty\le C'\log n,\qquad
      \left\|\sum_l Z_{il}^{(p)}c_l\right\|\le C'n^{-2a}\log n .
\]
Every cube of side \(1/L_n'\) contains at most \(C'(\log n)^2\) centers \(z_{ip}\) in that row.
Here \(\delta_1>0\) is fixed sufficiently small.
Indeed the record test in the cited proof uses independent bounded conditional variances with expectations bounded above and below by (1).
The product of a coefficient norm bound and the bound on \(|Z_{il}|\) is \(O(n^{-3a})\).
The characteristic function, occupancy and net arguments therefore have the same exponents on this smaller set of rows.
They count at most \(n\) rows before testing a fixed \(\delta_1 n\) failures.
They use no fluctuation on any other letter or on any row outside \(I_*\).

For each word \(\omega\) of one copy per row suppose a solution witness exists with the preceding properties.
Let \(I_0\subseteq I_*\) be its good rows.
Write \(H^0\) for the old stacked square in (7), with the reassigned diagonal there and with the fresh entries replaced by \(\theta_* b_{il}/\sqrt n\) and their Hermitian reflections.
Let \(F\) denote the right side of (7).
Impose the exact equations
\[
 \begin{aligned}
    F_i-(H^0 x')_i&=P_0 u_i'+P_1 t_i' &&(i\in I_0),\\
    F_i-(H^0 x')_i&=0                &&(i\in I\setminus I_*).
 \end{aligned}                                                        \tag{16}
\]
The two matrices on the right are common free parameters with witness values \(P_0=\eta_n A^\dagger L\), \(P_1\) a basis matrix of the kernel of \(A\) in \(B_0\).
Here \(A^\dagger\) can be any right inverse into \(B_0\).
The complex variables \(t_i'\) have length \(k\), and the complex variables \(u_i'\) of length \(R\) can satisfy
\[
                         \|u_i'-z_{i,\omega_i}\|
                                      \le C'' n^{-2a}\log n .          \tag{17}
\]
Indeed before correction the left side in the first equation belongs to \(B_0\) and its image under \(A/\eta_n\) is \(L z_{i,\omega_i}+\sum_l Z_{il}^{(\omega_i)}c_l\).
By (15) and \(E|_{J_1}=0\) the correction subtracts precisely \(u_i\in\mathscr C\) there.
Its image has norm at most \(\exp(5(\log n)^3+v_n-\gamma n/300)\) by (11).
The right inverse of \(L\) gives (17), and the remaining difference is in the kernel of \(A\).
On the other old rows the correction has no effect.
No equations are needed on the fresh sites \(J_1\).

Write \(I'=I_0\cup(I\setminus I_*)\).
The rank of (16) in the old variables \(x'_I\) alone is at least
\[
                      D' |I'|-D'|J_1|-o(n),
\]
since the full stacked square has nullity \(o(n)\) by weak singular convergence on the fixed regular levels and the flag, and the retained old submatrix has no fresh coefficients.
On the kernel of its full differential we can prescribe independently the \(b|\mathcal F|\) differentials of the residuals in (14).
For this use (15) with arbitrary retained rows, fixing the multiplier variables.
At each row of \(I_0\) the effect on (16) is canceled by varying \(u_i',t_i'\), since the two matrix ranges together span \(B_0\supseteq\mathscr C\).
The corrections vanish on the leaves and on \(J_1\).
Thus the joint rank is at least
\[
                   q'=D'|I'|-D'|J_1|-o(n)+b|\mathcal F| .            \tag{18}
\]
These are linear differential assertions at the corrected points with the matrices held fixed.
They need no inequality on the unbounded multipliers.

Count all \(D'n\) complex variables of \(x'\), including the values used in the offset term.
The remaining old parameters of \(F\), including the arbitrary columns on \(J_{\rm bad}\), cost \(o(n)\) variables for fixed \(h\).
Use the single fixed common list of the \(a_l\) as free complex variables and the \(R+k\) variables in (16) per good sampled row.
In (14) the per-pair count is \(d_*-1+s_0+m_0+s_1=b-c_*\) by affine coordinates on the normalization.
The common equations there cost only boundedly many variables for the fixed levels.
Hence the total number \(m'\) of variables is at most
\[
       D'n+(R+k)|I_0|+(b-c_*)|\mathcal F|+R|J_1|+o(n).
\]
All equations in (14) and (16) have bounded degree, at most two.
Their coefficients are old, including the values of the basis vectors \(v_i'\) at the tested levels.
Sublinear allowances in the count and rank may equivalently use fixed sufficiently small multiples of \(n\) on the witnesses.

Use [the polynomial evaluation bound (15)–(18)](Yin_C_F0715_v1.md#rank) with \(L_n'\) and centers \(\sum_l Z_{il}^{(\omega_i)}a_l\).
For each set of \(q'\) independent equations and good rows keep one witness for every distinct restriction of a successful word to \(I_0\).
The polynomial kernels of that bound use just the variables \(u_i',a_l\), with the table values in their coefficients.
Their estimates apply by (17), since \(n^a n^{-2a}\log n=o(1)\).
The squared row sums after dividing by the diagonal are \(\exp(O_h(n\log\log n))\) by the occupancy bound.
The independent differentials then give log count at most \((m'-q')\log L_n'+O_h(n\log\log n)\).
Choosing the independent equations, good row set, dimensions and finite menus costs \(\exp(O_h(n))\).
The remaining labels on \(I_*\setminus I_0\) are free.
Subtracting the log count on **just the rows of \(I_0\)** gives the following upper bound on the logarithm of the successful fraction,
\[
     \left[-c_*|\mathcal F|+K n+D'\delta_1 n+
                        (2D'+R)|J_1|+o(n)\right]\log L_n'
                          +O_h(n\log\log n).                         \tag{19}
\]
In particular there is no dimension loss proportional to \(D'|I\setminus I_*|\).
All those old equations were retained.

Choose \(\delta_1,\lambda_0\) sufficiently small after (13) that the bracket is at most \(-\mu n/2\) eventually.
Averaging over the tables, each word realizes the original law before imposing any width, rank or restoration tests.
The probability for the fixed sets and assignments is at most \(\exp(-a\mu n\log n/3)\) eventually, taking \(B_1\) sufficiently large.
The choices of assignments, counted once across the levels, cost at most \(n^{k_0|S|}\exp(O_h(n))\), including the set choices.
By (13) the union is summable.
No rate on the other almost sure eventual input tests is needed.

For almost every fixed tuple in the chosen subset of the disk the required number of failed pairs is therefore impossible eventually almost surely.
Use [the product area argument](Yin_C_F0681_v1.md#area) with the existence event for separate full solutions at the sampled levels and the measurable finite-dimensional rank tests.
Fubini and dominated convergence make the product area of the offending tuples tend to zero almost surely.
The lower probability \(\theta\) in the preceding incidence calculation proves the claimed simultaneous prescription.
The selected subset of the disk was used only for this contradiction.
The resulting prescription is on the original disk with the given area tolerance.

<a id="limit"></a>
## From the simultaneous prescription to the actual singular samples

Use [the signed comparison with full solutions](Yin_C_F0724_v1.md#comparison) with the parameters of [the application to the alternative](Yin_C_F0715_v1.md#conclusion).
Here are the substitutions in that argument.

* Work with the initial unprojected inverse on the ordinary nonreserved sites in [the paired comparison](Yin_C_F0681_v1.md#ordered).
  Use the actual transverse Gaussian border of width \(\dim\ker Q(W)\), the actual coefficients and their ordinary transposes, and the original powers of the determinant in the heights.
  The nullity is sublinear almost surely, and the common border lists cover its admissible values without selecting the widths before sampling.
  The original matrices on all the corners occur at this step.
  Their restrictions to the ordinary sites satisfy the sparse equations above with the specified identity drives.
  Moving the border to the right in the full equations uses precisely the Gaussian lists in (7).
* Take the primary width for \(c_*>0\) after counting all common rows and deletions and the \(2d^2\) rows for the extra conditions.
  Use alphabet size \(A_n=\lfloor\sqrt n\rfloor\) and exponent \(B_*=12\) in [the two cuts](Yin_C_F0681_v1.md#cuts).
  Only (L-off) is needed there for the one-letter candidates and arbitrarily slow mark parameter, with the original ordinary and diagonal conventions.
  These marks use the entire eligible graph, independent of any restriction to \(I_*\times J_*\) in the separate proof of (19).
  For each fixed disk and each fixed positive choice of tolerances impose the simultaneous prescription on the original members as a goodness test.
  One can test that the relative product area of tuples admitting the failed incidences is below \(\theta\), as in the measurable tuple argument following (19).
  This uses only the actual member and imposes no conditional estimate on the solutions after a cut is exposed.
  The fixed packet length \(k_2\) of [the ordered selection](Yin_C_F0681_v1.md#packets) gives \(k_0=2k_2\) before \(h\) is chosen.
  The primary width and all grouping degrees are independent of \(h\).
* The [primary box and its maximum selection](Yin_C_F0681_v1.md#disk) permit polynomially small exterior mass.
  In the secondary product the positive label at a center permits **every** bounded change in its alphabet up to the stated size, off the individual small exceptional area.
  Take the union of the exceptions over the bounded number of primary lists using smaller tolerances first.
  At either alternative the label gives both prescribed responses and both zero leaf sums on the same direction.
  In particular one uses the estimate at the actual alternative, with the common nullity ensured by the residue test.
  The [two resolvent identities and the subtraction on a packet](Yin_C_F0681_v1.md#prediction) now give the same base observation on a positive fraction of the leaves, with the same prediction spaces of dimension at most \(n A_n^{-1/3}\).
  There is no comparison of a vanishing reverse error with the mass of the conditioned event.
* For every fixed \(\gamma>0\) the cost \(\exp(\gamma n/200)\) meets the prescription used at logarithmic tolerance \(\gamma n\).
  The disk covers for each fixed stage use only finitely many fixed disks.
  With \(k_n=\lceil(\log A_n)^4\rceil\), \(\ell_n=\lceil(\log A_n)^2\rceil\), the integrated failures use \(\sum_n k_n A_n^{-12}<\infty\), and the [Gaussian transfer](Yin_C_F0681_v1.md#filters) uses \(k_n A_n^{-1/6}\to0\), \(k_n/\ell_n\to\infty\) and \(\gamma\ell_n/\log A_n\to\infty\).
  Apply the same proof to the opposite endpoint order.
  The required paired derivatives and the [determinant limit](Yin_C_F0681_v1.md#determinants) use only these estimates, the signed hypotheses and the ordinary and free comparisons.

Taking countably many tolerances, fixed covers and a compact exhaustion gives the claimed almost sure limit.
With no nonconstant type the empty comparison in the same argument suffices directly.
The centered local norms and mean assertions follow from [the centered kernel bound](Yin_C_F0510_v1.md#centering) and bounded convergence.
The argument on the auxiliary extension implies the assertion for the original coupling since the measured probabilities of \(R_n\) use the original samples only.

<a id="integer"></a>
## Columns having a smaller probability of changing

The following variant uses the same full equations and the same letter on the rectangle.
It permits further columns with a smaller probability of leaving their main atom.
In (2) take disjoint deterministic sets \(D_j^0,D_j^1\) and set \(D_j=D_j^0\cup D_j^1\) for (3).
Use (2) on \(D_j^0\) only.
For \(0<\alpha<1\) assume
\[
        \sum_{i\in J_*\setminus\{l\}}\min\{p_{ilj},n^{-1+\alpha}\}
                                  \ge c n^\alpha
                               \qquad(l\in D_j^1).                   \tag{20}
\]
One can now also replace \(T_j\) in (3) by \(T_j+T_j'\), with the original fixed rank budget on \(T_j\).
Retain (1), (4), (5) with the same graph of \(S_j\).
Use \(M_j'=S_j+\widetilde D_j\).
Assume the following on the actual samples almost surely eventually, for constants \(\kappa_0<\delta\) and \(C_2>0\).
For every list of at most \(C_3 n^{1-\alpha}\) pairs \((j,l)\) with \(l\in D_j^1\), and every fixed \(C_3\), take the vectors
\[
    M_{j_1}'\cdots M_{j_t}' z,\qquad
    0\le t\le d-1,\qquad
    z\in\bigcup_j\operatorname{ran}T_j'
                   \ \cup\ \{W_j^\circ e_l:(j,l)\text{ in the list}\}.
                                                                    \tag{21}
\]
Their restrictions to \(J_*\) must lie in the complex span of \(O_{C_3}(n^{\kappa_0})\) integer vectors with entries of modulus at most \(n^{C_2}\).
Equivalently it suffices to check a basis of each indicated range along with the listed columns.
No bound on the scalar coefficients of the representation is required.
Under these replacements the same spectral and potential conclusions hold.

Indeed in the first exterior estimate there may now be up to \(C_4 n^{1-\alpha}\) coefficients above \(H_n\) on columns in \(D_j^1\).
To verify this version suppose that at least \(\lceil n^{1-\alpha}\rceil\) of those coefficients exceed the bound, and select exactly that many pairs.
On a tested row let \(s_i'\) be their sum of the capped probabilities in (20).
Then \(s_i'\le2\) and \(\sum_{i\in J_*\setminus F}s_i'\ge c n/2\) for sufficiently small \(\zeta\).
The same interchange of two independent copies as in the second exterior test gives failure probability at least \((1-e^{-s_i'})/2\), even after freezing all other terms.
This yields the positive linear lower bound needed in the first copied-row count.
The other two tests for a large Gaussian coefficient and a large coefficient on \(D_j^0\) are unchanged.

Apply this to (9), in each output coordinate, and take the union of the exceptional column lists over the finitely many coordinates.
All the remaining noise terms on the two classes still have the same size bound before restoration.
At each restoration there is an extra unbounded term in the span of the indicated \(W_j^\circ e_l\), together with any contribution in \(\operatorname{ran}T_j'\).
The latter can be kept as a new such term even when acting on an earlier one.
At most \(d-1\) multiplications by the \(M_j'\) follow its insertion.
Thus (8) on \(J_*\) holds with the extra unbounded linear combination of the integer columns in (21).
Take the union of the exceptional lists across the rows of \(A_0\) in the normalization.
Its bound is \(O_h(n^{1-\alpha})\), since for each test the number \(h\) is fixed.

Project off the original at most \(K\) directions from (10) as before.
For the remaining normalized column matrix \(V\) the new decomposition is \(V=U Y+E\), with \(Y\) the matrix of the integer rows, \(U\) unrestricted and \(\|E\|\le\exp(C_h(v_n+\log n)\log n)\).
The [augmented Gram determinant argument](Yin_C_F0719_v1.md#gram) gives the same leverage deletion at any \(\max(\kappa_0,\nu)<\kappa'<\delta\).
Indeed append the rows of \(Y\) and add identity only on the \(V\) coordinates.
On the current range of \(Y\) and the last coordinates the determinant is unchanged by the shear replacing \(V\) by \(E\).
Its initial logarithm is \(O_h(n^{\kappa_0}\log n+(v_n+\log n)\log n)\) by the entry bound and the fixed number of rows of \(E\).
Every deletion preserving the range at leverage above \(n^{-1+\kappa'}\) decreases this logarithm by at least that amount.
There are at most \(O_h(n^{\kappa_0})\) range drops.
The product of the remaining determinant and the squared distances at all range drops is at least one, by rebuilding a basis in reverse order and using its nonzero integer minor.
Consequently only \(o(n)\) sites are deleted.
This proves (11) with the same kernel cost \(K\).
It is the sole use of the integer list, whose entries and coefficients never enter (16) or the word count.
The argument from (12) onward now applies.

For example, with \(T_j'=0\), suppose each column \(W_j^\circ e_l\) in (20) lies in the span of at most \(C n^\ell\) integer vectors of polynomial height, and each \(M_j'\) is a combination of at most \(C n^\ell\) integer matrices of polynomial height.
Here polynomial height means an upper bound \(n^{C_5}\) on the absolute entries with a fixed \(C_5\).
Expanding (21) gives polynomial height at every step and allows \(\kappa_0=1-\alpha+d\ell\) when this is below \(\delta\).
In particular the test works for a fixed alphabet when \(\alpha+\delta>1\).

## Current assessment

[Selected decision](#decision-single-rectangle-reviewed)

## Assessment history

### Decision single-rectangle-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:06 |
| status | open |
| reason | The proposed signed comparison samples one rectangle per active orbit, restores other contributions using the full equations and corrects failures on the retained old rows. These estimates, the rank count, the spectral transfer and the integer-column variant require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A fluctuation on one rectangle](#statement) | Signed qualitative Wigner arrays with one designated letter per nonconstant orbit, two further column tests and the indicated diagonal conditions. |
| argument | [Simultaneous prescription](#argument) | Target, auxiliary slots and order of choices on the full physical solutions. |
| argument | [Exterior estimates](#exterior) | Enough rows on a fixed positive fraction and a separate comparison between two quantiles. |
| argument | [Restoring the variables](#restoration) | Known dense columns, propagation in a sparse graph and an uncontrolled space whose dimension is independent of the number of levels. |
| argument | [Normalizing the columns](#columns) | Leverage after projection, sampling of the held columns and cost on the target. |
| argument | [Localized corrections](#corrections) | Zero change at the sampled columns and leaves, and independent changes of residuals at the selected sites. |
| argument | [Old equations and rank](#tables) | Retention of equations off the designated rows and the polynomial count at different levels. |
| argument | [Spectral transfer](#limit) | Covers, two cuts, rare sections and passage to the all-size comparison. |
| support | [Integer columns](#integer) | Smaller masses on selected columns and a span of integer vectors used for the leverage deletion. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full-sequence almost sure question. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper, diagonal and independence assumptions. |
| dependency | [the combined flag](Yin_C_F0653_v1.md#signed) | Signed transposition, physical group order and nonconstant orbits. |
| dependency | [the difference estimate](Yin_C_F0441_v1.md#sampling) | Separated independent copies outside a subquadratic set of pairs. |
| dependency | [the localized inverse estimate](Yin_C_F0681_v1.md#local) | Prescription from the image of the selected letter and local inverse on a subspace of small codimension. |
| dependency | [ideal and quotient assertions at (3)](Yin_C_F0681_v1.md#targets) | Target action, drift inclusion and detection of each simple quotient. |
| dependency | [the full equations](Yin_C_F0724_v1.md#system) | Full signed equations with the same forces. |
| dependency | [the simultaneous prescription](Yin_C_F0681_v1.md#width) | Support widths, arbitrary common rows and simultaneous leaf requirements. |
| dependency | [direct sum of the signed systems](Yin_C_F0681_v1.md#levels) | Separate nonconstant selectors on translated levels. |
| dependency | [signed scalar observation at (6)](Yin_C_F0681_v1.md#population) | Spread on any positive fraction of sites. |
| dependency | [the comparison with copied rows](Yin_C_F0719_v1.md#rectangle) | Counting with copied rows and bounded-dimensional parameters. |
| dependency | [the sparse graph argument](Yin_C_F0800_v1.md#quantile) | Two order statistics allowing sparse exceptions. |
| dependency | [recovery of the first quotient](Yin_C_F0715_v1.md#cap) | First quotient with a bounded observation and projection to noisy coordinates. |
| dependency | [the finite dual equations](Yin_C_F0622_v1.md#reconstruct) | Recovery of the full noise row space. |
| dependency | [two-type vector bound](Yin_C_F0494_v1.md#statement) | Deterministic fraction test in the two input types. |
| dependency | [omitted inputs](Yin_C_F0495_v1.md#omissions) | Arbitrary omitted columns and their allowable widths. |
| dependency | [Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) | Gaussian correction spaces and masks. |
| dependency | [the bound on the number of quotients](Yin_C_F0725_v1.md#length) | Uniform number of common kernel removals. |
| dependency | [the full equations](Yin_C_F0725_v1.md#restoration) | Reverse substitution in the full equations. |
| dependency | [augmented Gram determinant argument](Yin_C_F0719_v1.md#gram) | Quantile normalization and determinant calculation after adjoining integer vectors. |
| dependency | [the leverage deletion after projection](Yin_C_F0725_v1.md#columns) | Removal of large leverage and retention of Gram bounds. |
| dependency | [the incidence argument](Yin_C_F0725_v1.md#incidences) | A positive fraction of failed site and level pairs. |
| dependency | [normalized dual equation](Yin_C_F0715_v1.md#levels) | Separation, normalization and dual variables in the rank test. |
| dependency | [the row sampling estimate](Yin_C_F0724_v1.md#table) | Conditional row sampling, discretization and word occupancies. |
| dependency | [the polynomial evaluation bound (15)–(18)](Yin_C_F0715_v1.md#rank) | Polynomial interpolation at the corrected points with the stated rank. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Integration of the simultaneous prescription over tuples of levels. |
| dependency | [the signed comparison with full solutions](Yin_C_F0724_v1.md#comparison) | Using full physical solutions in the signed comparison. |
| dependency | [the application to the alternative](Yin_C_F0715_v1.md#conclusion) | Conditions at the alternative and use of the simultaneous conclusion. |
| dependency | [the paired comparison](Yin_C_F0681_v1.md#ordered) | Signed application on rare sections. |
| dependency | [the two cuts](Yin_C_F0681_v1.md#cuts) | Marking and conditional alphabets for the two cuts. |
| dependency | [the ordered selection](Yin_C_F0681_v1.md#packets) | Packet size fixed before the number of levels and the two replacements. |
| dependency | [primary box and its maximum selection](Yin_C_F0681_v1.md#disk) | Primary comparisons with a common grouping at polynomially small mass. |
| dependency | [two resolvent identities and the subtraction on a packet](Yin_C_F0681_v1.md#prediction) | Two ordered resolvent identities and prediction on many leaves. |
| dependency | [Gaussian transfer](Yin_C_F0681_v1.md#filters) | Transfer to arbitrary Gaussian probes and the stated widths. |
| dependency | [determinant limit](Yin_C_F0681_v1.md#determinants) | Prescribed derivatives and passage from the determinant to the weak limit. |
| dependency | [the centered kernel bound](Yin_C_F0510_v1.md#centering) | Mean and moment conclusions for centered potentials. |

### Decision single-rectangle-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:14 |
| status | proved |
| reason | The independent review verifies the full equations and restoration on the designated columns, the localized corrections with fixed fresh inputs, and the rank count retaining the old equations outside the sampled rows. The integer-vector extension has the stated leverage and width bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A fluctuation on one rectangle](#statement) | Signed qualitative Wigner arrays with one designated letter per nonconstant orbit, two further column tests and the indicated diagonal conditions. |
| argument | [Simultaneous prescription](#argument) | Target, auxiliary slots and order of choices on the full physical solutions. |
| argument | [Exterior estimates](#exterior) | Enough rows on a fixed positive fraction and a separate comparison between two quantiles. |
| argument | [Restoring the variables](#restoration) | Known dense columns, propagation in a sparse graph and an uncontrolled space whose dimension is independent of the number of levels. |
| argument | [Normalizing the columns](#columns) | Leverage after projection, sampling of the held columns and cost on the target. |
| argument | [Localized corrections](#corrections) | Zero change at the sampled columns and leaves, and independent changes of residuals at the selected sites. |
| argument | [Old equations and rank](#tables) | Retention of equations off the designated rows and the polynomial count at different levels. |
| argument | [Spectral transfer](#limit) | Covers, two cuts, rare sections and passage to the all-size comparison. |
| support | [Integer columns](#integer) | Smaller masses on selected columns and a span of integer vectors used for the leverage deletion. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the full-sequence almost sure question. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Strict upper, diagonal and independence assumptions. |
| dependency | [the combined flag](Yin_C_F0653_v1.md#signed) | Signed transposition, physical group order and nonconstant orbits. |
| dependency | [the difference estimate](Yin_C_F0441_v1.md#sampling) | Separated independent copies outside a subquadratic set of pairs. |
| dependency | [the localized inverse estimate](Yin_C_F0681_v1.md#local) | Prescription from the image of the selected letter and local inverse on a subspace of small codimension. |
| dependency | [ideal and quotient assertions at (3)](Yin_C_F0681_v1.md#targets) | Target action, drift inclusion and detection of each simple quotient. |
| dependency | [the full equations](Yin_C_F0724_v1.md#system) | Full signed equations with the same forces. |
| dependency | [the simultaneous prescription](Yin_C_F0681_v1.md#width) | Support widths, arbitrary common rows and simultaneous leaf requirements. |
| dependency | [direct sum of the signed systems](Yin_C_F0681_v1.md#levels) | Separate nonconstant selectors on translated levels. |
| dependency | [signed scalar observation at (6)](Yin_C_F0681_v1.md#population) | Spread on any positive fraction of sites. |
| dependency | [the comparison with copied rows](Yin_C_F0719_v1.md#rectangle) | Counting with copied rows and bounded-dimensional parameters. |
| dependency | [the sparse graph argument](Yin_C_F0800_v1.md#quantile) | Two order statistics allowing sparse exceptions. |
| dependency | [recovery of the first quotient](Yin_C_F0715_v1.md#cap) | First quotient with a bounded observation and projection to noisy coordinates. |
| dependency | [the finite dual equations](Yin_C_F0622_v1.md#reconstruct) | Recovery of the full noise row space. |
| dependency | [two-type vector bound](Yin_C_F0494_v1.md#statement) | Deterministic fraction test in the two input types. |
| dependency | [omitted inputs](Yin_C_F0495_v1.md#omissions) | Arbitrary omitted columns and their allowable widths. |
| dependency | [Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) | Gaussian correction spaces and masks. |
| dependency | [the bound on the number of quotients](Yin_C_F0725_v1.md#length) | Uniform number of common kernel removals. |
| dependency | [the full equations](Yin_C_F0725_v1.md#restoration) | Reverse substitution in the full equations. |
| dependency | [augmented Gram determinant argument](Yin_C_F0719_v1.md#gram) | Quantile normalization and determinant calculation after adjoining integer vectors. |
| dependency | [the leverage deletion after projection](Yin_C_F0725_v1.md#columns) | Removal of large leverage and retention of Gram bounds. |
| dependency | [the incidence argument](Yin_C_F0725_v1.md#incidences) | A positive fraction of failed site and level pairs. |
| dependency | [normalized dual equation](Yin_C_F0715_v1.md#levels) | Separation, normalization and dual variables in the rank test. |
| dependency | [the row sampling estimate](Yin_C_F0724_v1.md#table) | Conditional row sampling, discretization and word occupancies. |
| dependency | [the polynomial evaluation bound (15)–(18)](Yin_C_F0715_v1.md#rank) | Polynomial interpolation at the corrected points with the stated rank. |
| dependency | [the product area argument](Yin_C_F0681_v1.md#area) | Integration of the simultaneous prescription over tuples of levels. |
| dependency | [the signed comparison with full solutions](Yin_C_F0724_v1.md#comparison) | Using full physical solutions in the signed comparison. |
| dependency | [the application to the alternative](Yin_C_F0715_v1.md#conclusion) | Conditions at the alternative and use of the simultaneous conclusion. |
| dependency | [the paired comparison](Yin_C_F0681_v1.md#ordered) | Signed application on rare sections. |
| dependency | [the two cuts](Yin_C_F0681_v1.md#cuts) | Marking and conditional alphabets for the two cuts. |
| dependency | [the ordered selection](Yin_C_F0681_v1.md#packets) | Packet size fixed before the number of levels and the two replacements. |
| dependency | [primary box and its maximum selection](Yin_C_F0681_v1.md#disk) | Primary comparisons with a common grouping at polynomially small mass. |
| dependency | [two resolvent identities and the subtraction on a packet](Yin_C_F0681_v1.md#prediction) | Two ordered resolvent identities and prediction on many leaves. |
| dependency | [Gaussian transfer](Yin_C_F0681_v1.md#filters) | Transfer to arbitrary Gaussian probes and the stated widths. |
| dependency | [determinant limit](Yin_C_F0681_v1.md#determinants) | Prescribed derivatives and passage from the determinant to the weak limit. |
| dependency | [the centered kernel bound](Yin_C_F0510_v1.md#centering) | Mean and moment conclusions for centered potentials. |
| review | [Independent review](../audits/reviews/Yin_R_F0821_v1.md#finding) | Independent review of the signed comparison with one fluctuating rectangle per nonconstant orbit. |
