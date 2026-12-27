---
author: Yin
---

# Identity drives with noiseless auxiliary factors

<a id="statement"></a>
<a id="scope"></a>
## Common and separately weighted targets

In the [singular evaluation problem in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [three groups, signs, drives and axes of the common prescription](Yin_C_F0683_v1.md#statement).
Drop the requirement that every strict diagonal factor of \(Q\) have a nonzero noise.
All of the following conclusions hold under this change.

More explicitly, keep \(m,q\) fixed, \(p=m+q,\ d=m+3q\), and use
\[
           M_z=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
      \qquad  Q^*,\ M_z,\ Q^*
\]
in the [unbordered physical pencil](Yin_C_F0621_v1.md#border).
Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off), (D-trunc) and arbitrary coupling across sizes, allowing deterministic subsequences.
Require free injectivity of \(Q\), generic strict expansion of \(M_z\) with active noise and inequivalence of \(M_z\) to a constant tuple over \(\mathbb C(z)\).
Keep the [compatible signs and two deterministic gauges](Yin_C_F0671_v1.md#statement) with phase distance tending to zero.
Thus \(K_j=S(z)M_j\) satisfy \(K_j^{\mathsf T}=\tau\sigma_j K_j\), with \(\tau,\sigma_j\in\{1,-1\},\ \sigma_0=1\).
The actual letters in the two systems are \(W_j,\ Z_j=\sigma_j W_j^{\mathsf T}\), respectively.
In the final gauge the sum of expected squared Hilbert–Schmidt norms of \(W_j-Z_j\) with diagonals removed is \(o(n)\).
Any active letter of \(M_z\) can be marked, including one acting in a strictly triangular part of \(Q\).
No extra conditions on the kernel of \(Q\) or on its motion are needed.

Use the same [fit](Yin_C_F0586_v1.md#field) with \(\varepsilon=e_*+h_*\), \(\zeta=\min(1,\varepsilon)\), [changes of channel coordinates](Yin_C_F0683_v1.md#units), first ordinary set \(O_0=T_0^c\), [Gaussian prefixes](Yin_C_F0631_v1.md#gaussian) and spaces \(\mathcal J_\pm\) as in the common prescription.
In particular the omitted columns on \(O_0\) come from \(W_{j,O_0,T_0},\bar W_{j,O_0,T_0}\) on the respective sides, with the two independent Gaussian spans of the transverse border added in the corresponding orientations.
Use independent full circular Gaussian pools of second absolute moment \(1/n\) with the [deterministic upper widths and initial omission](Yin_C_F0623_v1.md#certificates).
There is an available set missing \(o(n)\) sites, chosen with the fitted channel changes before the retained marks of the exterior trial.
The numerical value of \(\varepsilon\) may use the entire sample.
On \(O_0\) take the two actual lists of \(d\)-square matrices \(x_i^{\pm,r}\), \(1\le r\le b\), solving the two equations with forces
\[
                a_r^\pm\otimes I_d
                    \pmod{(\mathcal J_\pm+\mathbb C^{S_{\rm exc}})^{d\times d}} .
\]
The bounded sparse supports and the disjoint bounded extra set \(S_{\rm exc}\) are in the available sites.
The two matrices of scalar drives have least stretch at least \(n^{-C}\) and \(\|a_r^+-a_r^-\|\le n^C\varepsilon\) for fixed \(C\).
All other force coefficients and solution sizes are unrestricted.

Write \(X_i^\pm y=\sum_r y_r x_i^{\pm,r}\) and \(K(L)\) for \(L\in M_p(\mathbb C)\) in the changed middle block extended by zero.
On the original complex axes with \(s_0\) common homogeneous conditions, at most \(m_0\) deletions and \(s_1\) [additional rows with their prescribed supports and menus](Yin_C_F0631_v1.md#changes), take \(b\ge 2d^2+s_0+m_0+s_1\).
The additional rows are fixed channel combinations on bounded supports away from \(i\), subject to the given old-data and bounded-degree requirements and to a prescribed menu of at most \(e^{C' n}\) assignments for fixed \(C'\).
Then
\[
 (X_i^+ y,X_i^- y)
       =(K(L),\tau K(L)),\quad \zeta(K(L),0),\quad \zeta(0,K(L))
                  \quad\text{in three separate tests},                \tag{1}
\]
with \(\|y\|\le e^{o(n)}\|L\|\).
These are exact equalities, including arbitrarily small positive weights and zero.
For every fixed \(\eta>0\) they hold almost surely off area tending to zero on the regular compact regions, with fewer than \(\eta n\) exceptional sites.
The subexponential cost is deterministic.
The simultaneous quantifiers over data, levels, assignments with the allowed old information, solutions and targets are those of the common prescription.
For a fixed assignment one retains its conditional interpolation estimate at any prescribed fixed exponential rate on the relaxed tests.
For the [actual second directions with two leaf equations](Yin_C_F0664_v1.md#axes) one retains the [reverse average](Yin_C_F0664_v1.md#exchange), namely the sum of the failure fractions over eligible centers divided by \(n\) tends to zero with the same uniformity, almost surely off vanishing area.
Here the drives use the same groups and signs, with contributions \(\bar d_{hl}\) and \(\sigma_*d_{hl}\) from a directed edge.
This assertion is about the member at which those responses are prescribed.

<a id="argument"></a>
## How the first two powers of the noise ideal enter

A single observation can be small on a positive fraction without controlling all channel actions on a solution.
The [restriction in the earlier argument](Yin_C_F0683_v1.md#limits) occurs when the identity and arbitrary multipliers are used to reconstruct the whole second equation.
We shall use the first noise power at almost every site, and the ideal of the nonconstant type at every ordinary site.

The new step is a [joint variation with one fixed column](#pair).
For almost every column \(l\) the two responses to the row contribution of a change on the edge from \(i\) to \(l\), as \(i\) varies, satisfy a matrix relation up to small rank and norm error.
Its proof uses both equations in the interpolation.
A [one-sided variation](#second) observes the second power of the noise ideal, with a different change of source.
Together these variations supply a site map on the first power with its values on each single noise prescribed by the second physical list.
We use this map only to read [products through the middle type](#read).
The last passage to all sites uses [exterior estimates on those products](#exterior).

<a id="test"></a>
### A silent triangular block and a singular factor

For example take \(m=1,\ q=4\), coordinates \(0,\ldots,4\), and
\[
 Q=\begin{pmatrix}0&1\\1&W\end{pmatrix}
       \oplus\begin{pmatrix}0&\Omega\\-\Omega&0\end{pmatrix},
 \qquad
 M_z=\begin{pmatrix}X-z&Y^{\mathsf T}\\ Y&Q\end{pmatrix},
 \qquad Y=(Y_1,\ldots,Y_4)^{\mathsf T}.
\]
Here the transpose on \(Y\) lists the channel entries in a row.
Use independent zero-diagonal sign arrays divided by \(\sqrt n\) for \(X,W,Y_a\), with a further such upper array multiplied by \(\mathrm i\) and reflected by Hermitian symmetry for \(\Omega\).
Take the negative sign on \(\Omega\) only and \(\tau=1\).
The assumptions on the arrays hold by boundedness after scaling.
The first denominator block is invertible identically and the other is freely injective by the semicircle law, as in the [alternating example](Yin_C_F0662_v1.md#singular).
It is singular at every odd size.
On any channel vector with nonzero coordinate \(0\) the \(X,Y_a\) coefficients span the entire space.
On a subspace of the last four coordinates the drift and the \(\Omega\) coefficient give the two projections up to invertible changes on their respective blocks.
Their image dimensions add to at least the input dimension and the \(Y_a\) supply coordinate \(0\) for a nonzero subspace.
This proves strict expansion.
At scalar substitutions with \(Y=0,\ \Omega=1,\ W=0\) the ratio of determinants at \(X=1,0\) is \((1-z)/(-z)\), excluding equivalence to a constant tuple.

In the first block of \(Q^*\), exchanging the output coordinates gives an identity drift with a square-zero off-diagonal noise coefficient.
For a single force column \((0,a)\) in these exchanged coordinates the solution of this block alone is \((-Wa,a)\).
A row reading the second coordinate vanishes off the support of a sparse \(a\), even if \(W\) itself is the mark.
The [quadratic invariant for a triangular target](Yin_C_F0662_v1.md#limit) also lies outside the middle ideal.
In the proof below the silent factors are retained and no vanishing of the mark in them is used.

<a id="algebra"></a>
## Fixed systems and one scalar observation

Work first in the [fixed coordinates, with the pullbacks of the two targets](Yin_C_F0683_v1.md#regular).
Write \(A_j,\ B_j=\sigma_j A_j^{\mathsf T}\) for the two coefficient systems, \(0\le j\le g\).
The channel stack \(x_i^+\) consists of all the columns on all the axes at \(i\), and similarly for \(x_i^-\).
Channel maps on a stack are repeated on its columns.
Write \(A(W),B(Z)\) for the full pencils, with submatrices indicated when needed.
The pullbacks preserve the identity forces and change only channel coordinates, with no change in the axis parameter.
All the supplementary ranges are taken entrywise as in (1).

Use the [normalized algebras and substitution conventions](Yin_C_F0653_v1.md#flip).
For \(A\) write \(\mathscr R\) for the input algebra and \(\mathscr T,\mathscr Q\) for the spaces from output to input and input to output, respectively.
At the common amplification they are \(\mathscr R_l U^{-1},U\mathscr R_l\), respectively, with \(U=\sum A_j\otimes U_j,\ U_0=I\).
The subscript on an algebra here denotes amplification to the auxiliary order \(l\).
Below use the channel spaces of these matrices.
Use primes on these symbols for \(B\).
Let \(\mathscr J_k\) be the channel space of the \(k\)-th power of the two-sided ideal generated by the normalized noises, \(\mathscr J_0=\mathscr R\), and put
\[
 \mathscr Q_k=U\mathscr J_k,\quad \mathscr T_k=\mathscr J_k U^{-1},
 \qquad
 P_{k,j}:\mathscr J_k\longrightarrow\mathscr Q_k,\quad C\longmapsto A_j C .
\]
Expressions with \(U\) in these definitions specify the amplified spaces before taking channel blocks.
We use \(P_k\) at \(k=1,2\), and \(P'_k\) for the primed system.
Each has an invertible substitution by invariance of the respective ideal under left multiplication, as in the [column representation](Yin_C_F0670_v1.md#module).

The identities we need are
\[
 \begin{aligned}
 \mathscr R&=\mathbb C I+\mathscr J_1,\qquad
      \mathscr Q_1=\operatorname{span}\{A_j:j>0\}+\mathscr Q_2,\\
 \mathscr Q_{k+1}&=\sum_{j>0} A_j\mathscr J_k,\qquad
 \mathscr J_{k+1}=\sum_{j>0}\mathscr T_k A_j.
 \end{aligned}                                                      \tag{2}
\]
Use the appropriate coefficient field before evaluation.
To check these assertions, replace each normalized drift by the auxiliary unit minus the sum of normalized noise terms obtained from \(U^{-1}U\).
A word in the \((k+1)\)-st power can be written with at least \(k+1\) noises.
For the last equality split off the last noise, absorbing any trailing auxiliary units there, as in the [stable power calculation](Yin_C_F0657_v1.md#forcing).
For the preceding equality multiply by \(U\) on the left.
If an auxiliary unit precedes the first noise, commute it past \(U\) using
\[
       U(I\otimes E)=(I\otimes E)U+
                     \sum_{j>0} A_j\otimes(U_j E-EU_j).
\]
The remaining terms after the first noise have at least \(k\) noises.
Taking blocks gives the inclusion in the indicated span, and the reverse inclusion follows by multiplying by the inverse substitution.
The first line follows from the drift replacement and the second line.

Use also the two-sided ideal \(\mathscr I\) generated by the selector of the unique middle type and the corresponding \(\mathscr Q_{\mathscr I},\mathscr T_{\mathscr I}\).
It is idempotent and contained in every \(\mathscr J_k\) by [the middle selector construction](Yin_C_F0626_v1.md#algebra).
It satisfies
\[
   \mathscr Q_{\mathscr I}=\sum_{j>0}A_j\mathscr I,\qquad
   \mathscr I=\sum_{j>0}\mathscr T_{\mathscr I} A_j                     \tag{3}
\]
by the same calculation using \(\mathscr J_1\mathscr I=\mathscr I\mathscr J_1=\mathscr I\).
The analogous identities hold on the primed side.
Use fixed field bases, with the finite rank exclusions and compact regular charts of the [two-transfer argument](Yin_C_F0670_v1.md#transport).

For scalar rows \(\rho,\upsilon\) on the stacks, set
\[
 s_i(C)=\rho C x_i^+,\qquad y_i(E)=\upsilon E x_i^-,
                          \qquad C\in\mathscr R,\quad E\in\mathscr R'.
\]
Here \(y_i\) is a functional, distinct from the axis parameter \(y\).
Use the fixed minimal observation system
\[
      V_j:(\mathscr R')^*\to(\mathscr T')^*,\qquad
          (V_j y)(T)=y(TB_j),\qquad t y=y(I) .
\]
Stars on vector spaces denote complex linear duals.
As in the [trace orbit calculation](Yin_C_F0683_v1.md#regular), the trace row on copies multiplied by the normalized algebra reads the entries of its elements.
This proves minimality with the indicated observation and identifies the equation rows by multiplying by the inverse substitution.
In particular the \(V_j,\ j>0\) **together with** \(t\) are jointly injective by (2).
Restriction to \(\mathscr I',\mathscr T'_{\mathscr I'}\) gives the quotient \(V_{\mathscr I'}\) with jointly injective noise maps by (3).
Its only simple subobjects are of the middle type by the right module argument there.
The quotient of \(P_1\) by its subsystem on \(\mathscr I\) has only constant factors, since the nonconstant selector acts by zero there.
These facts hold on regular limits.

Fix \(a>0,\ \theta=e^{-a n}\), and suppose
\[
            |s_i(I)+p_i y_i(I)|\le\theta
                              \quad\text{off }o(n)\text{ sites}.       \tag{4}
\]
We use the [allowed phases](Yin_C_F0631_v1.md#row), including phases from records incident to one prescribed site.
The argument will apply where \(|p_i-1|\le n^C\varepsilon\) off \(o(n)\) sites.
Write \(h=(\log n)^3\) and \(L\doteq L'\) for equality up to rank \(o(n)\) and operator norm error \(\theta e^{C h}\) for some fixed \(C\).
All uses are simultaneous along sequences satisfying the eventual estimates at decreasing fixed tolerances, as specified [below](#order).
Matrices of tight singular laws can multiply such estimates at polynomial cost in the error, by cutting at \(n\) and losing rank \(o(n)\).
Arbitrary matrices can multiply exact identities modulo rank \(o(n)\).
In particular, for any intertwining pair between the fixed systems, its intertwining relation holds in the reverse direction for their repaired inverses modulo rank \(o(n)\), by multiplying on the two sides.
There is no norm error in this last assertion.

Write \(G_1,G_2,G'_1,G_V\) for inverses repaired at \(1/n\) of the corresponding full pencils \(P_1(W),P_2(W),P'_1(Z),V(Z)\).
Use the [singular law and localized inverse estimates](Yin_C_F0631_v1.md#observability).
The singular law hypotheses follow from the fixed invertible substitutions, with the complementary principal arrays as in that proof.
In particular the repairs cost rank \(o(n)\), and \(tG_V\) on columns supported on any sufficiently small fraction of sites has tight left inverses modulo rank \(o(n)\).
This localized assertion uses the observation and the noises together and allows a nonzero common kernel of the noises.

<a id="weight"></a>
## The separate estimates and the size of the defect

Set
\[
     H=\max_{i\in O_0}\max(\|s_i|_{\mathscr I}\|,
                                      \|y_i|_{\mathscr I'}\|).
\]
We first record which parts of [the estimates (17)–(19)](Yin_C_F0683_v1.md#weights) apply here.
On the prescribed stages, off vanishing area, they give
\[
 \begin{aligned}
          \zeta H &\le \theta e^{o(n)},\\
 \|\rho|_{(\mathscr T_{\mathscr I})^b}\|
         +\|\upsilon|_{(\mathscr T'_{\mathscr I'})^b}\|&\le n^C H .
 \end{aligned}                                                      \tag{5}
\]
In the second line the rows act on the matrices in the indicated axis.
For the first line the only multipliers required in the [individual scalar estimate](Yin_C_F0668_v1.md#scalar) belong to the stable ideal.
In fact take the [evaluation on an actual column](Yin_C_F0670_v1.md#module) on \(\mathscr I\) or \(\mathscr I'\) at a site attaining \(H\).
Use (3) for the output counts and use \(V,t\) in the opposite orientation, interchanging sides and inverting the phases if necessary.
The proof of the [actual column transport](Yin_C_F0683_v1.md#transport) through (7) for this restriction uses those counts, the localized inverse and the joint lower margin of \(t\) and the noises.
The [Gaussian extension of the two site tests](Yin_C_F0623_v1.md#spread) is the same on the restricted multipliers.
The strict middle block occurs once.
Thus the [elimination of the constant layers](Yin_C_F0671_v1.md#layers), explicitly including the noiseless cases there, and [the comparison on the remaining pair](Yin_C_F0671_v1.md#channel) give \(d_{n,\alpha}(z) H\le e^{4097 h}\theta\) at every fixed rank fraction \(\alpha>0\) with the required count tolerance.
This includes the normalization by \(H\) when the small error test is needed.
Use the [same comparison to the numerical weight](Yin_C_F0671_v1.md#scale).
For the second line of (5), \(T A_j\in\mathscr I\) whenever \(T\in\mathscr T_{\mathscr I}\).
The ordinary equations therefore bound the measured forces there by \(n^C H\).
The original projection test for the bounded sparse supports separates their contributions from the omitted and Gaussian terms.
The disjointness of the extra sites and the least stretch of each drive list give (5) in both orientations.

We shall prove smallness of \(\rho_r T^++\upsilon_r T^-\) on bounded pairs \(T\) given by fixed-length simultaneous words through the shifted middle selector, including the [drift list and maps (24)](Yin_C_F0683_v1.md#units).
Here \(\rho_r,\upsilon_r\) denote the restrictions to one axis and the notation denotes scalar evaluation.
Each component belongs to its individual middle ideal space.
The test for the common target is normalized to have modulus one on one such pair or on the exact signed pair.
Consequently \(H\ge n^{-C}\) after changing \(C\).
We may assume \(\varepsilon=\zeta<1\) by (5), allowing \(\varepsilon=0\).
The separately weighted evaluations are already bounded by \(\theta e^{o(n)}\) by (5).

<a id="second"></a>
## Transport on the second power from one orientation

Here we need estimates on \(\mathscr J_1\) only away from a small fraction of columns.
For a row \(\ell\) on the first stack and fixed \(0<\gamma<1\), let \(L_\gamma(\ell)\) be the \(\lceil\gamma n\rceil\)-th smallest of \(|\ell x_i^+|\), \(i\in O_0\).
For a basis \(\mathcal B_1\) of \(\mathscr J_1\), almost surely eventually
\[
             \max_{D\in\mathcal B_1}|\ell D x_l^+|
                            \le e^h L_\gamma(\ell)                    \tag{6}
\]
off \(o(n)\) choices of \(l\), simultaneously for all \(\ell\) with the **same** exceptional columns for a given list.

To see this first fix the row in the simultaneous vector estimate of [the minimal observation proof](Yin_C_F0622_v1.md#reconstruct).
Use the trace on copies, with \(x^+\) combined using \(\ell\) as in the [stable estimate (3)](Yin_C_F0668_v1.md#scalar).
At the step **before** removing successive common kernels, the equations recover the evaluations of the noise row space \(N_\infty\) of the minimal system off any prescribed small fixed fraction \(\xi\) of sites.
This space in orbit coordinates is \(\sum_{j>0}\mathscr T A_j=\mathscr J_1\), by (2).
For clarity, omit the sparse supports and keep half the observed fraction in the [finite vector test](Yin_C_F0494_v1.md#statement).
The weighted inequality was verified in the [finite kernel calculation](Yin_C_F0622_v1.md#noise).
The omitted and Gaussian columns are allowed as in the [vector estimate (18)](Yin_C_F0623_v1.md#spread).
The equation error is zero modulo those columns, and the observation norm is at most \(C\sqrt n L_\gamma(\ell)\).
The test and the bounded conversion from the finite noise row space yield the bound in (6) with a constant depending on \(\xi,\gamma\) on the right, in place of \(e^h\).
One can also use the polynomial loss of the linear inverse there.
The observation levels zero are obtained by taking arbitrarily small positive upper bounds.

For a fixed realized list truncate \(\{\ell:L_\gamma(\ell)\le1\}\) to a bounded ball.
Choose a maximum-volume basis of its span from its elements, of size at most the fixed stack dimension.
All rows in this truncation are combinations with coefficients of modulus at most one.
The union of the exceptions for these basis elements gives the asserted bound on the truncation with the fixed dimensional loss.
Let the balls increase, passing to an identical exceptional set on a subsequence at this size.
Scaling, including arbitrary multiples when \(L_\gamma=0\), proves (6) for the entire row family.
Now decrease \(\xi\) countably.
The compact exclusions for the finite maps can be fixed first at the given \(\gamma\), as in that proof.

For almost every \(l\), meaning here and below all but \(o(n)\) ordinary indices, we obtain a site-diagonal matrix \(D_{2,i}:\mathscr Q_2\to(\mathscr T')^*\) with
\[
                   s_l G_2 \doteq \mathsf p\,tG_V D_2 ,
                   \qquad \mathsf p=\operatorname{diag}(p_i).         \tag{7}
\]
Rows such as \(s_l\) on a smaller input space mean their restriction there, applied at every site.
The maps in (7) can depend on \(l\).
We detail the use of [the first transfer](Yin_C_F0631_v1.md#transport).
Take its fixed small source fraction \(\lambda\) for \(V,t\) and use (6) at \(\gamma<\lambda/4\).
Take the abstract evaluation maps
\[
                      C\mapsto C x_l^+,\qquad L\mapsto L x_l^+
                 \qquad(C\in\mathscr J_2,\ L\in\mathscr Q_2).
\]
They intertwine \(P_2\) with the first stacked system.
For every row \(\ell'\) on its output, apply (6) to \(\ell' A_j\).
By \(\mathscr Q_2=\sum_{j>0} A_j\mathscr J_1\), on at least \(\lambda n/2\) columns \(k\) in **any** of the source sets of size at least \(\lambda n\),
\[
             \max_j|\ell' A_j x_k^+|
                   \ge e^{-2h}\max_{L\in\mathcal B_{\mathscr Q_2}}
                                                      |\ell' L x_l^+| .
\]
Indeed use the maximizing noise and first-power basis element and a fixed basis expansion.
The estimate uses the actual noise vectors from the columns in the set.
In particular it allows the drift of \(P_2\) even if \(\sum_{j>0} A_j\mathscr J_2\ne\mathscr Q_2\).

Use [the abstract source correction](Yin_C_F0670_v1.md#transport) and [its rank count](Yin_C_F0670_v1.md#interpolation) with this lower count.
The projected second observation may include all solutions of \(V(Z)\) with the permitted forces and the dropped equations on the test set, keeping the observations there.
For \(M=\|s_l|_{\mathscr J_2}\|>\theta e^{4096h}\), divide (4) and the abstract observation by \(M\).
The [linear precision in the transfer](Yin_C_F0671_v1.md#transport) uses threshold \(u_0=(\theta/M)e^{1024h}\).
It gives (7) after restoring \(M\), since the cost of the correction in abstract source coordinates is \(n^{O(1)}e^{-1024h}\).
The source correction retains zero input on the fresh and omitted sites before embedding, as in [the quantitative calculation](Yin_C_F0675_v1.md#transfer).
No bound on \(x_l^+\) is required.
For smaller \(M\) use \(D_2=0\).
This use of the transfer ends at the site-diagonal source matrix, before the transfer on inputs.

<a id="pair"></a>
## A joint variation with one fixed column

In this section use an auxiliary instance of the [two-candidate construction](Yin_C_F0631_v1.md#fresh) in every active color, with the finite choices of intensities described below.
These are internal selectors for the proof.
For its increments \(d_{ik,j}\) write
\[
      q_{ik,j}=\sigma_j\bar d_{ik,j}/d_{ik,j}
\]
when \(i\ne k\) and \(|d_{ik,j}|\ge1/(2n)\), and put \(q_{ik,j}=1\) otherwise.
For a fixed color \(j\) and column \(l\), let \(\mathsf q_{l,j}=\operatorname{diag}_i(q_{il,j})\).
The following relation is the extra information needed on the single noises \(A_j\).
In the notation of (7), for almost every \(l\) and every \(j>0\),
\[
        s_l G_1 A_j+
              \mathsf p\, y_l G'_1 B_j\,\mathsf q_{l,j}
                                                    \doteq 0 .        \tag{8}
\]
Here \(A_j,B_j\) on the right of the inverses denote injection of one scalar source at each site along that matrix in \(\mathscr Q_1,\mathscr Q'_1\).
We give the precise fixed-tolerance meaning of the auxiliary experiments in the proof.
They can be chosen once for each finite list of tests.
The matrices \(D_2\) in (7) do not use (8).

<a id="count"></a>
### Enough columns in the direction of the prescribed variation

Put \(D_*=2b d^2\), the dimension of the pair of stacks.
For an oriented pair \(i,k\) and a color \(j\) the actual candidate vector on row \(i\) is
\[
      b_{ik,j}=(d_{ik,j} A_j x_k^+,\ \sigma_j\bar d_{ik,j} B_j x_k^-).
\]
On pairs passing the magnitude cutoff write \(c_{ik,j}=b_{ik,j}/d_{ik,j}\).
For the fixed column \(l\) the direction on row \(i\) will be
\[
                    c_i=(A_j x_l^+,q_{il,j} B_j x_l^-).              \tag{9}
\]
It depends on \(i\) through one column of old phase data.
Its entries have no size bound.

Fix a desired small rank fraction \(\nu>0\) in (8) and a small allowed fraction \(\omega>0\) of columns \(l\) for which that bound might fail.
We can take all the following fractions fixed.
For \(\beta>0\) small, at each row \(i\) choose a maximum-volume basis among the \(c_{ik,j}\) for the given color on the remaining columns passing the magnitude test.
Remove the columns of that basis and repeat \(\lceil\beta n\rceil\) times, using the zero-dimensional basis when the span is zero.
Take columns from \(O_0\), excluding the bounded supports and any incident phase site of (4).
At most \(D_*\lceil\beta n\rceil\) columns per row have been removed.
For any remaining passing column \(l\) with \(c_i\ne0\), every one of the bases represents \(c_i\) with coefficients of modulus at most one.
Hence for every row functional \(\lambda\)
\[
 \#\left\{k\ne l:
       \max_r|\lambda b_{ik,r}|\ge \frac{1}{2D_* n}|\lambda c_i|
                                      \right\}\ge\beta n .            \tag{10}
\]
Use only the original eligible columns in the count.
Here \(r\) ranges over colors.
The inequality follows by taking one column from each basis for that functional.
The construction is deterministic given the lists, including when those lists depend on all selectors.

The magnitude cutoff misses \(o(n^2)\) ordered pairs at any of the fixed choices of intensities.
Choose \(\beta\) so small that off fewer than \(\omega n\) columns the row loss in (10), counting also the missing pairs, is less than \(\nu n/(1000D_*)\) for large sizes.
This follows by summing the losses over the rows.
For a fixed \(l,j\) the vectors (9) are either all nonzero or all zero.
In the latter case the left side of (8) has rank \(o(n)\) without a size bound.
Indeed the two evaluation maps on \(\mathscr J_1,\mathscr Q_1\) intertwine the actual tuples and the restricted ones, and the source maps send \(A_j,B_j\) to zero.
Use the inverse identity modulo rank following (4).

<a id="variation"></a>
### Exact correction in the two physical systems

Suppose now that (8) has at least \(\nu n\) singular values greater than \(\theta e^{1024h}\) on a column with the preceding count.
Take \(\delta>0\) much smaller than \(\nu/D_*\).
Sample a fixed small fraction \(\lambda_1\) of columns \(J_1\) outside \(l\), the bounded supports and the incident phase site.
By the [column selection and common sample argument](Yin_C_F0631_v1.md#pilot), (10) holds on this sample on each tested row with a new positive fraction and half the threshold.
In detail, for fixed witness data each row has only \(n^{O(1)}\) qualifying sets as \(\lambda\) varies by the [polynomial sign count](Yin_C_F0409_v2.md#signs).
The exponential lower tail for sampling gives the required set simultaneously.
This is selection by existence.
The probability proof takes a union over the sets.

Write \(I=O_0\setminus J_1\).
Exclude from the tested rows of \(I\) the row \(l\), the incident phase site and the exceptions in (10).
Use the decreasing support fractions from the common sample argument.
Explicitly, on each tested row take the minimum dimension of the span of the \(b_{ik,r}\) on \(J_1\) after deleting at most \(\lfloor\alpha n\rfloor\) columns.
Start below a quarter of the surviving count in (10).
Across more than \(D_*/\delta\) consecutive intervals one can choose two adjacent fractions \(\alpha>\alpha'\) giving the same minimum on all but \(\delta n\) rows by telescoping.
Take a minimizing deletion at \(\alpha'\) and denote the remaining span by \(\mathcal B_i\).
Every functional nonzero there is nonzero on more than \(\lfloor\alpha n\rfloor-\lfloor\alpha'n\rfloor\) columns after deletion.
Also \(c_i\in\mathcal B_i\), by (10) and annihilators.
The [bounded common sample](Yin_C_F0631_v1.md#pilot) of \(K_0\) columns spans exactly \(\mathcal B_i\) except on a further \(\delta n\) rows, by choosing \(K_0\) after \(\alpha\) and \(\alpha'\) sufficiently small afterward.
On the retained set \(I_1\subset I\) use the coordinate projections \(\pi_i\) isomorphic on \(\mathcal B_i\) and their graph annihilators \(N_i\) of rank \(D_*-r_i\), \(r_i=\dim\mathcal B_i>0\).
The graphs involve only the indicated common sample, the channel coefficients and known candidates.
Take the finite intensities and the splitting of forced marks as in the [table proof](Yin_C_F0631_v1.md#tables).
Deleting \(o(n)\) forced positions per row preserves the positive counts.

For a scalar vector \(u\) supported on \(I_1\), take the abstract input variations
\[
             G_1 A_j u,\qquad
                   G'_1 B_j\mathsf q_{l,j}u .
\]
Require that the two sources be killed by the respective repair errors in the output equations, and that both abstract input variations vanish on \(T_0\cup J_1\cup\{l\}\).
These restrictions, including the support condition, have total codimension at most
\[
 |[n]\setminus I_1|
       +(\dim\mathscr J_1+\dim\mathscr J'_1)(|T_0|+|J_1|+1)+o(n).
\]
Embed by \(C\mapsto C x_l^+\) and \(E\mapsto E x_l^-\).
The variations now vanish on the indicated sites and change the actual right sides exactly by \(c_i u_i\) on \(I_1\), zero elsewhere.
Indeed every \(A_r C\) or \(B_r E\) acts on the same column after the corresponding output embedding.
The change of the observation in (4) is exactly the left side of (8) applied to \(u\).

Restrict this observed variation to rows of \(I\) where (4) holds, dropping \(l\) and the phase site as well.
After taking \(\delta,\lambda_1\) sufficiently small in terms of \(\nu\) and the fixed dimensions, the codimension and row losses together are below \(\nu n/2\).
There remain at least \(\nu n/2\) singular values greater than \(\theta e^{1024h}\).
Fix \(m_1=\lfloor\nu n/3\rfloor\) coordinate rows of this observation with a right inverse costing \(n^{O(1)}/(\theta e^{1024h})\) in the allowed \(u\).
Use maximum volume on an isometry of that many left singular vectors, so every other row has coordinates of modulus at most one and the selected square has least stretch at least \(1/n\).
We may therefore correct the \(m_1\) scalar observations to exact zero with
\[
                            \|u\|\le e^{-512h}.                       \tag{11}
\]
The right inverse was taken before embedding.
The cost bound has no factor involving \(c_i\), \(x_l^\pm\) or either observing row.

<a id="interpolation"></a>
### The probability bound for (8)

Here are details on the simultaneous interpolation test for this correction.
For fixed sets expose the old data off the rectangle \(I_1\times J_1\) and its reflection, and the candidates and forced marks on it.
The phase list in (4) and all the \(q_{il,j}\) in (9) are available before drawing the remaining independent selectors.
The excluded indices ensure this even when the first list uses incident data.
The rank and probability tests use a union over all possible index sets, including the omitted sets, without conditioning on their selection rules.
Use the full old equations on \(I\) with the cross entries set to the first candidates except for forced marks.
In the notation of [the exact complementary equations (17)](Yin_C_F0631_v1.md#rank) the old residual is
\[
          z_i^0=\big(F_*-\mathbb H_{I,I}x_I
                            -\mathbb H^0_{I,J_1}x_{J_1}\big)_i ,
                     \qquad i\in I_1 ,
\]
where \(\mathbb H\) stacks both orientations and \(F_*\) allows the original omitted columns, Gaussian columns and free bounded supports with \(o(n)\) parameters.
The true residual is the unforced sum of the \(b_{ik,r}\) with Bernoulli selectors.

For a fixed degree \(L\) take \(M_i=\binom{L+r_i}{r_i}\) copies of the fresh sums at each of these rows, in the coordinates \(\pi_i\).
Use just \(\pi_i c_i\) as derivative direction at row \(i\).
The [adaptive interpolation test (16)](Yin_C_F0631_v1.md#tables) applies with exponent \(32h\) in place of \(\kappa n\).
Indeed the nonzero count and directional count above give its two requirements, and \(e^{-16h}\) is smaller than the threshold from (10) after sampling by a factor tending to zero.
The powers in the separated polynomial products still give off-diagonal ratios at most \(e^{-cnh}\) at fixed positive Hamming distance fraction, as in the [fixed precision calculation](Yin_C_F0631_v1.md#precision).
The variables in (9) beyond the fixed channel data are just the two columns at \(l\), of fixed total dimension.
Thus the uniform comparison on the extra tables uses the same fixed-count parameters and \(O(D_*\lambda_1 n)\) other variables and conjugates as in that test.
The coefficients \(q_{il,j}\) are old data and no free parameter per row is introduced.
The last test in (16) there ensures that every selected summand in every copy at a good row lies in \(\mathcal B_i\).
The intensity for an interval is taken sufficiently large after \(\alpha\), and \(\alpha'\) sufficiently small after the intensity to ensure this last requirement.

On every good interpolation row \(i\) the exact equations \(N_i z_i^0=0\) persist under (11) since \(N_i c_i=0\).
The projected node \(\pi_i z_i^0\) changes by \(-\pi_i c_i u_i\), within the allowance of the [weighted cardinal polynomials (11)–(12)](Yin_C_F0626_v1.md#weights).
For any subset \(I_0\subseteq I_1\) of such rows, the rank of the complementary equations on \(x_I\) is at least
\[
                    \sum_{i\in I_0}(D_*-r_i)
                       -D_*(|T_0|+|J_1|)-o(n).
\]
This follows by [the full rank estimate](Yin_C_F0626_v1.md#variables), deleting the indicated input columns and projecting the rows by surjections.
The \(m_1\) chosen scalar equations increase this rank by \(m_1\).
Indeed the uncorrected space of input variations constructed above lies in the kernel of **all** the complementary row maps, with \(x_{J_1}\) and \(F_*\) fixed.
Its image in the \(m_1\) scalar rows is onto by construction.
This reasoning applies even if some discarded rows would have nonzero complementary residuals.
Freeze the directions (9) at the witness, counting \(x_l^\pm\) separately in them.
The rank assertion is on the variables \(x_I\), without imposing any relation to these extra parameters.

For the conditional bound relax the event to the old-data ranks with small fixed rank allowances on the required subsets, the list and span tests, the true fresh sum equations on \(I_1\), and existence of a correction with the exact scalar equations and old residual changes \(-c_i u_i\) as in (11).
The ranks just verified can be imposed for every \(I_0\) missing at most \(\delta n\) rows of \(I_1\).
There is no test of the repaired inverses on a resampled table.
The graph coefficients, observing rows and selected scalar equations are old data or functions of a fixed number of parameters once all discrete choices have been fixed.

If the relaxed event has conditional probability at least \(e^{-A n}\), the [uniform table and word count](Yin_C_F0631_v1.md#rank) supplies a table with at least \(e^{-(A+1)n}\prod_{i\in I_1}M_i\) successful words and at most \(\delta n\) additional bad rows per witness.
Use \(A+2\) for the failure exponent in the uniform test.
Keep common good rows \(I_0\), scalar rows and pivot sets and separate words by \(\delta n\) positions in \(I_0\).
The resulting logarithmic evaluation rank is at least
\[
             \bigg(\sum_{i\in I_0}r_i-2D_*\delta n\bigg)\log L-C_1 n .
\]
Indeed use the cardinal products with the corrected projected residuals, clearing denominators as in that proof.
The corrected variables satisfy the combined old linear equations exactly.
The count of remaining old complex variables is at most
\[
       \sum_{i\in I_0}r_i
           +D_*|I\setminus I_0|+D_*(|T_0|+|J_1|)+o(n)-m_1 .
\]
Here \(|I\setminus I_0|\le \nu n/(1000D_*)+3\delta n+O(1)\), accounting for the row loss in (10), the common sample and the tables.
Take the rank allowances, \(\delta,\lambda_1\) small enough that the last count is at most \(\sum_{i\in I_0}r_i-\nu n/5\).
All the equation coefficients in this elimination use the fixed list of parameters and old records.
Cramer's rule has polynomial degree in those parameters and the solution is linear in the other variables, with no conjugated old variables.
The fresh columns and their conjugates can be counted separately, duplicating the common sample in the fixed list.
Thus the [three monomial counts](Yin_C_F0626_v1.md#rank) give the logarithmic upper bound
\[
            \bigg(\sum_{i\in I_0}r_i-\nu n/5\bigg)\log L
                             + C_2 n+O_{K_0,L}(\log n).
\]
The constants \(C_1,C_2\) are independent of \(L\).
In particular the degree \(O(L n)\) in the remaining old variables is independent of \(K_0\), and the degree \(C_L n\) in the fresh columns and their conjugates has \(C_L\) independent of \(K_0\).
Take \(2D_*\delta<\nu/10\), the probability exponent \(A\) large enough for all the exponential set choices, then \(L\) large, then \(\lambda_1\) small including for the monomial counts.
Take the remaining supports, common samples and intensities in the order of the table proof.
The estimates contradict one another.
The set and pivot costs are \(e^{O(n)}\) with rate independent of the interpolation degree, and \(n^{O(K_0)}\) for the common sample.
This proves (8) at the fixed tolerances with summable failure on the required tests.
We can use a common experiment for the finite choices at any one pair of tolerances by the splitting at the largest intensity in the [candidate construction](Yin_C_F0631_v1.md#fresh).
Taking decreasing tolerances gives the stated interpretation of (8).

<a id="first"></a>
## Assembling the source comparison on the first power

Fix a column \(l\) for which (7) and (8) hold.
For this column write \(s=s_l,\ y'=y_l\).
There are maps
\[
  \mathscr J'_1\to(\mathscr R')^*,\quad C\mapsto[E\mapsto y'(E C)],
       \qquad
  \mathscr Q'_1\to(\mathscr T')^*,\quad Q\mapsto[T\mapsto y'(T Q)] .
\]
They intertwine \(P'_1\) and \(V\) by associativity and the first map followed by \(t\) is \(y'|_{\mathscr J'_1}\).
The second map takes \(B_j\) to \(V_j y'\).
Thus the second term of (8) equals \(\mathsf p\,tG_V (V_j y')\mathsf q_{l,j}\) modulo rank \(o(n)\).
Likewise the inclusion from \(P_2\) into \(P_1\) identifies the restriction of \(s G_1\) to \(\mathscr Q_2\) with \(s G_2\) modulo rank \(o(n)\).
Neither replacement uses a bound on the intertwining maps.

By (2) we may complete a basis of \(\mathscr Q_2\) to one of \(\mathscr Q_1\) with some \(A_j,\ j>0\).
Use \(D_2\) on the first part of the basis and \(-q_{il,j} V_j y'\) at site \(i\) on each added element.
This defines a site-diagonal matrix \(D\) with blocks \(\mathscr Q_1\to(\mathscr T')^*\).
Then
\[
        s G_1\doteq\mathsf p\,tG_V D,\qquad
                D_i(A_j)=-q_{il,j}V_j y'+O(\theta e^{C h})
                      \quad(j>0)                                     \tag{12}
\]
off \(o(n)\) sites for the second assertion.
Indeed the first assertion follows on the chosen basis.
For any other \(A_j\), subtract (8) in its new form.
This gives \(tG_V\) times the diagonal difference in (12) equal to zero up to the stated precision.
Restrict columns to each of finitely many disjoint cells of size below the localized bound for \(tG_V\).
The input to this observed inverse is still supported in the same cell.
Invert there above \(1/n\), losing rank \(o(n)\) independently of the size of the difference.
A block-diagonal matrix of rank \(o(n)\) up to a norm error has block norms at most that error off \(o(n)\) indices.
This proves the assertion.

If \(M=\|s|_{\mathscr J_1}\|\le\theta e^{8192h}\), the same localized argument on the first equation gives \(D\doteq0\).
In this case use zero maps below, with the errors in (12) enlarged within the same convention.
Otherwise \(D/M\) is tight in singular values.
Indeed \((s/M)G_1\) is tight and the localized left inverses above \(1/n\) are tight with rank losses \(o(n)\).
Apply them cell by cell to the first equation with its row normalized by \(M\).
The normalized norm error tends to zero, since (7) used threshold \(e^{1024h}\theta\) up to polynomial factors when its row was large, and at most \(n e^{4096h}\theta\) in the small case.
Equation (8) costs only \(e^{1024h}\theta\) up to sublinear rank.

The [transfer on inputs](Yin_C_F0631_v1.md#inputs) now gives a site-diagonal \(R\) with blocks \(\mathscr J_1\to(\mathscr R')^*\) satisfying
\[
                  V(Z)R\doteq D P_1(W),\qquad
                        \mathsf p\,tR\doteq s .                       \tag{13}
\]
For explicit precision, when \(M>\theta e^{8192h}\) use the normalized comparison with threshold \(u_0=e^{5000h}\theta/M\).
This dominates the normalized source errors with polynomial room.
The [filter and disjoint cuts](Yin_C_F0671_v1.md#transport) give precision \(u_0e^{8h}n^{O(1)}\) before restoring \(M\).
The filter family uses only the fixed tuples, the normalized row, the threshold parameter and the original phases \(\mathsf p\).
In the disjoint cuts the right multiplier kills the unwanted block of the first Schur complement, removing \(D\) from the test, so the extra phases in (12) need no further independence.
The lower bound used in those cuts is for the stack of \(t,V_j,\ j>0\).
This proves (13) retaining the same source comparison, in particular the second assertion of (12).
For the small-\(M\) case use the zero replacement already described.

<a id="restrictions"></a>
## The bounded parts of the site maps

For all but \(o(n^2)\) ordered pairs of sites, the [site validation estimate](Yin_C_F0671_v1.md#validation) in the final gauge gives
\[
                  D_i P_{1,j}=a_{ik,j} V_j R_k+O(\theta e^{C h})
                                  \qquad(j>0),                        \tag{14}
\]
where the direction medians \(a_{ik,j}\) use \(\sigma_j\bar\Delta/\Delta\).
We will use
\[
       |a_{ik,j}-1|\le n^C\varepsilon,\qquad
                   |q_{ik,j}-1|\le n^C\varepsilon                     \tag{15}
\]
off \(o(n^2)\) pairs.
For the first bound use the [one-color proof of (21)](Yin_C_F0683_v1.md#weights), at the step bounding the tilted medians on the typical pairs.
For the second use the [candidate domination in (29)](Yin_C_F0683_v1.md#fresh).
The deterministic centers used for these tests depend only on the middle coefficients, laws and rank schedule.
The estimates apply to the actual auxiliary experiments as specified [below](#order).
In particular, after excluding a further \(o(n)\) columns \(l\), the second inequality holds at \(k=l\) off \(o(n)\) rows \(i\).
For (14) remove \(o(n)\) sites leaving all but \(o(n)\) neighbors for every remaining site, in both orders.
Also require (12), the second equality of (13) at the sitewise precision and the assumed bound on \(p_i-1\).
In this section all retained sites can depend on \(l\).

The following are the only restrictions of \(R_i,D_i\) needed.
\[
 \begin{array}{ll}
  R_i|_{\mathscr I},\quad D_i|_{\mathscr Q_{\mathscr I}}
                &\text{with values in the full spaces},\\
  R_i\ \text{followed by restriction to }\mathscr I',\quad
  D_i\ \text{followed by restriction to }\mathscr T'_{\mathscr I'}
                &\text{on their entire domains}.
 \end{array}
\]
They have norm at most \(C(H+\theta e^{C h})\) on the retained sites.
Here is the change to the [two compactness arguments](Yin_C_F0683_v1.md#weights).

* For the first line divide by the largest norm on that line along a sequence where its ratio to the asserted bound tends to infinity.
  In (14) the horizontal noise span on the restricted domain is full by (3).
  On the receiving side \(tR_i|_{\mathscr I}\) tends to zero after division by this maximum, by (13) and the definition of \(H\).
  The stack of \(t,V_j\) is bounded below.
  Comparison at common good neighbors using (15) therefore gives a constant limiting pair, after a subsequence, with maximum norm one.
  The limiting noise equations follow from (14).
  For the drift remove the discarded sites at sublinear rank cost in (13) and replace the normalized maps by their constant limits.
  The letters are tight and \(Z_j-W_j\) tends to zero in singular measure by [the signed distance estimate](Yin_C_F0671_v1.md#layers).
  The remaining drift discrepancy is repeated \(n\) times, hence vanishes in the limit.
  The resulting morphism has equal input and output image dimensions by the two invertible substitutions.
  Its input image is killed by \(t\), contradicting minimality.
* For the second line project to \(V_{\mathscr I'}\) and divide by its own violating maximum.
  Its noise stack is bounded below.
  On the source side the noise images span \(\mathscr Q_2\), which can be smaller than \(\mathscr Q_1\).
  On every missing basis element \(A_j\) the projected \(D_i(A_j)\) has norm at most \(C H+\theta e^{C h}\) by (12), since \(T B_j\in\mathscr I'\) for \(T\in\mathscr T'_{\mathscr I'}\).
  Thus the normalized maps agree up to \(o(1)\) on these elements too.
  The same limiting argument gives a nonzero morphism into \(V_{\mathscr I'}\), vanishing on \(\mathscr I,\mathscr Q_{\mathscr I}\) by the first line.
  Its image would be a nonzero quotient of a system with only constant factors, yet every simple subobject of the receiving system is nonconstant.
  This is impossible.

Now use these bounds in (14) and (15).
The phases cost at most \(\theta e^{o(n)}\) on either line by (5).
For the first line, \(tR_i\) on \(\mathscr I\) is constant up to the same error by (13).
For the second, the missing \(D_i(A_j)\) in the quotient are constant to this accuracy by (12) and (15).
The same common-neighbor comparisons and bounded linear inverses therefore make both lines constant up to \(\theta e^{o(n)}\).
Use the restrictions at a single retained site to define the constant forms \(u(C,E)=(R_i C)(E)\), \(v(Q,T)=(D_i Q)(T)\).
Their two definitions on intersections then agree.
In particular
\[
 \begin{aligned}
 u(C,I)&=s(C)+O(\theta e^{o(n)}) &&(C\in\mathscr I),\\
 v(A_j,T)&=-y'(T B_j)+O(\theta e^{o(n)})
                    &&(T\in\mathscr T'_{\mathscr I'},\ j>0),\\
 u(C,T B_j)&=v(A_j C,T)+O(\theta e^{o(n)}) &&(j>0) .
 \end{aligned}                                                      \tag{16}
\]
All estimates here are on unit arguments on the indicated spaces.
The last line requires \(C\in\mathscr J_1,\ T\in\mathscr T'\), with \(C\in\mathscr I\) or \(T\in\mathscr T'_{\mathscr I'}\).
The minus sign in the second line comes from canceling the two physical responses in (8).

<a id="read"></a>
## Reading the measured products

Write
\[
  A'_0=A_0+\sum_{j>0}d_j A_j,\qquad
  B'_0=B_0+\sum_{j>0}\sigma_j d_j B_j,\qquad
  E_j=W_j-Z_j-(1-\sigma_j)d_j I_n .
\]
Thus \(B'_0=(A'_0)^{\mathsf T}\), and \(d_j\) are the real shifts of the numerical fit.
The last line of (16) holds also for \(A'_0,B'_0\).
Here are the details regarding the unmeasured layers.
On either restriction all the forms occurring in (13) may be replaced by the corresponding constant forms with rank \(o(n)\) and norm error \(\theta e^{o(n)}\), since the individual ideals are invariant.
In the first restriction \(A_j C\in\mathscr Q_{\mathscr I}\), and in the second \(T B_j\in\mathscr I'\).
The remaining noise difference after (16) uses the coefficients \(v(A_j C,T)\) on \(Z_j-W_j\).
By the [full-array defect calculation after (23)](Yin_C_F0683_v1.md#weights), \(\sum E_j\otimes A_j\) has rank \(o(n)\) up to norm \(n^C e_*\).
It uses that every physical noise coefficient is a bounded linear combination of the entries of \(K_j\) and their conjugates, uniformly in the color with the same linear map, and that \(E_j\) is Hermitian.
Also \(E_j^{\mathsf T}=-\sigma_j E_j\), giving the negative transpose for \(\sum E_j\otimes B_j\).
On \(C\in\mathscr I\) extend \(v(\cdot,T)\) from \(\mathscr Q_{\mathscr I}\) with the bound just proved, and on \(T\in\mathscr T'_{\mathscr I'}\) extend it from \(\mathscr Q_1\).
Thus the part using \(-E_j\) still costs only rank \(o(n)\) and norm \(\theta e^{o(n)}\), by (5).
Substituting \(Z_j-W_j=-E_j+(\sigma_j-1)d_j I_n\) leaves exactly the repeated shifted drift difference, up to the errors of (16).
Its multiplicity \(n\) gives the assertion.

Put \(N_j=\operatorname{diag}(A_j,B_j)\) on the noises and \(N_0=\operatorname{diag}(A'_0,B'_0)\).
Use the [simultaneous substitution, selector \(e\) and paired units](Yin_C_F0683_v1.md#units) for \(N\).
The construction uses the isolated nonconstant type, its middle noise, and the triangular constant groups, allowing arbitrary silent factors in those groups.
Indeed the initial selector can be taken in every noise power by the [pure pair construction](Yin_C_F0653_v1.md#signed).
The spectral idempotent on shifting can still be expressed by bounded words each containing a noise, by using the extra factor at zero in the complementary modulus.
The initial congruence, multiplication by \(G^{-1}\), and final triangular channel changes with their flipped versions are those of the cited construction.
In the fixed coordinates every paired output-to-input map \(T=(T^+,T^-)\) obtained from bounded words through \(e\) has components in the individual ideal spaces.
The construction gives the exact plus middle unit with its minus partner within \(O(h_*)\) of the signed unit, with both supported only in the middle after the changes.
It gives the required list for the drift image as well.
None of these facts requires (3) on the full algebra.

For every fixed finite list of such words or bounded combinations, the [movement of the selector in (25)](Yin_C_F0683_v1.md#move) gives
\[
                     v(Q,T^-)=u(T^+ Q,I)+O(\theta e^{o(n)})
                                    \quad(Q\in\mathscr Q_1,\ \|Q\|\le1).
\]
To verify the domain change, whenever the left argument begins in \(\mathscr Q_1\), moving a block of inverse substitution places it in \(\mathscr J_1\).
Moving a coefficient then places it in \(\mathscr Q_1\).
Indeed the normalized noise ideal and these individual spaces are unchanged under the shifts, since the drift changes by noise terms and the [substitution change](Yin_C_F0653_v1.md#flip) preserves the normalized algebra and its noise ideal.
Equivalently the shifted substitution is \(U\) times an invertible element of the individual normalized algebra, with inverse in that algebra.
The same reasoning applies to the flipped substitution.
For the inverse step use (16) with auxiliary indices summed and insert the inverse on each argument as in the cited proof.
Keeping \(e^2=e\) in the word makes the right argument belong to the minus ideal until one copy has moved.
After summing that copy the left argument belongs to the plus ideal for the rest of the calculation.
Thus only the two controlled restrictions are used.
Since \(A_j\in\mathscr Q_1\), (16) gives, restoring the column index,
\[
                 |s_l(T^+ A_j)+y_l(T^- B_j)|
                               \le \theta e^{o(n)}\qquad(j>0)         \tag{17}
\]
off \(o(n)\) ordinary indices \(l\).
In particular no comparison has been made at \(C=I\) outside \(\mathscr J_1\).

<a id="words"></a>
### A finite list for all the right multiplications

Choose one finite list \(\mathcal F\) of paired maps \(T\) as above, including the desired maps and those for their drift images, so that
\[
              T N_0=\sum_{T'\in\mathcal F,\ j>0}
                               c_{T,T',j}\,T' N_j,\qquad T\in\mathcal F,       \tag{18}
\]
with uniformly bounded coefficients.
The following detail avoids a possible small denominator on the two constant extensions.

Let \(\mathcal U\) be the simultaneous substitution and use as letters the channel blocks of the normalized noise generators.
Consider pairs
\[
                             L e R F
\]
where \(L,R\) are words in these letters, including the empty word, and \(F\) is a block of \(\mathcal U^{-1}\).
Auxiliary units allow arbitrary block products and the normalized drifts are bounded sums of the identity and the letters.
The desired maps have bounded expressions in this list by the preceding construction.
For example an additional substitution arising in the flip differs by an invertible normalized matrix, whose inverse is a bounded polynomial in that matrix by the characteristic polynomial and the uniform inverse bound.
This puts the inverse blocks in the same form.

Treat the entries of the finitely many letters, \(e\) and the blocks \(F\) as independent scalar indeterminates, using the two components of a pair.
The polynomial module spanned by the displayed products in the free module of pairs of matrices is finitely generated.
Indeed the polynomial ring in these indeterminates over \(\mathbb C\) is Noetherian by [The Stacks Project, Lemma 10.31.3](../literature/pdf/The26b/00FM--20261101.html#00FO) for a finite type algebra over a field.
For the module assertion project to one coordinate, lift generators of the image ideal and apply induction to the submodule with that coordinate zero.
Every generator is a finite polynomial combination of products, so a finite subset of the products suffices.
Use them in \(\mathcal F\), adjoining the originally desired maps.
For every further fixed product its coefficients in this generating list can be taken polynomial in bounded entries.
The argument uses no basis selection at a varying parameter.

For a product \(L e R F\) write \(e=e^2\) and expand only the second copy by its bounded expression with at least one normalized noise in each term.
In \(F N_0\) use the normalized drift identity.
The result is a bounded sum of words \(L e R'\) ending in a normalized noise block strictly after the retained \(e\).
That block has the form \(F' N_j\) or a bounded sum of such terms for \(j>0\).
This gives a finite list of further products before the last \(N_j\), hence reduces to \(\mathcal F\) with bounded coefficients.
For the desired maps use their fixed-length expressions first.
This proves (18) uniformly, also when the dimension of the span of the evaluated products changes.

<a id="exterior"></a>
## Passing to every ordinary column on the selected products

Use the second ordinary preparation of [the enlarged exterior tests](Yin_C_F0683_v1.md#sites), with \(O=T^c\subset O_0\), reserved interval \(A_{\rm res}\) and site space \(\mathcal E\).
For this proof include the [finite-dimensional preparation](Yin_C_F0683_v1.md#thin) on the family spanned by the letters, their transposes and identity, which contains all the \(E_j\).
The coefficients in the family are free.
Use rank allowances at least the fixed multiples of the fitted ranks required for the scalar entries of \(\sum E_j\otimes B_j\) in the calculation preceding (17).
They are \(o(n)\).
Consequently on \(O\times O\), after projecting the output off \(\mathcal E\) in each channel, this matrix has norm at most \(n^C e_*\).
For \(e_*=0\) take the norm threshold in the preparation to zero.
Use the union of the initial deletions and failed-edge endpoints and the sum of the independent spaces and their conjugates as in the enlarged tests.
Keep both orientations of the original omitted columns and the independent Gaussian spans.
We need the bound only on \(O\times O\), since columns lost from the actual equations on restricting to \(O\) give the permitted omitted ranges with arbitrary coefficients.
The common preparation may also contain the other spaces of that construction.
In particular it gives the same projection bound on the available bounded supports before the trial.

For \(T'\in\mathcal F,\ j>0\) put
\[
       w_{i,T',j}=s_i((T')^+ A_j)+y_i((T')^- B_j),
       \qquad
       w_{i,T',0}=s_i((T')^+ A'_0)+y_i((T')^- B'_0).
\]
Denote the Euclidean norm of the stack on \(j>0,T'\in\mathcal F\) by \(u_i\).
By (18) the drift stack has norm at most \(C u_i\), and (17) gives \(u_i\le\theta e^{o(n)}\) off \(o(n)\) sites.
On \(O\), for each \(T'\), the actual equations imply
\[
      w_{\cdot,T',0}
        +\sum_{j>0}(W_{j,O,O}-d_j I_O) w_{\cdot,T',j}
           = f_{{\rm sp},T'} + O(\theta e^{o(n)})
                                                \pmod{\mathcal E}.     \tag{19}
\]
Here \(f_{{\rm sp},T'}\) is the sum of the two measured sparse forces after \((T')^+,(T')^-\), including the extra sites, and the error is in Euclidean norm.
To justify (19), the second equation initially uses \(Z_j-\sigma_j d_j I_n\).
Changing it to the first centered array costs the sum over \(j>0\) of \(E_{j,O,O}\) on the vectors \(y_i((T')^- B_j)\).
For each input site \(i\) the functional on matrices \(C\mapsto y_i((T')^- C)\) on the span of the \(B_j\) has norm at most \(C_1 H\), because the products lie in \(\mathscr I'\).
Extend it with this bound to all matrices.
Expanding in a fixed matrix basis therefore applies each scalar entry of \(\sum E_{j,O,O}\otimes B_j\) to a vector of norm at most \(C_2\sqrt n H\).
The projected bound above and (5) give (19).
This step only uses the defect of the pencil summed over colors.

Let \(S\) be the bounded support of the sparse terms.
Apply [the two exterior estimates (7)](Yin_C_F0419_v1.md#exterior) to the stacked inputs \(w_{\cdot,T',j}\), allowing the translations in (19).
Use their [summable ordinary schedule](Yin_C_F0545_v1.md#sites), with \(1+c_k^{-1}\le C\log n\).
More explicitly, order the \(u_i\) decreasingly as \(u_{(k)}\), let \(E_0\le\theta e^{o(n)}\) bound the total residual in (19), and put \(F(k)=\sum_{l>k}u_{(l)}^2+E_0^2\).
Use the \(k\) largest sites for the input set in the first range and include \(S\) in this set in the second range.
The first output rows are in \(A_{\rm res}\) and miss \(S\), and the second range starts beyond the fixed support count.
The remaining input mass is at most \(F(k)\), and on the tested rows the translated output has squared norm at most \(C F(k)\) by (18), the ordinary diagonal bound, bounded shifts and (19).
The \(k\)-th site norm on the input set is \(u_{(k)}\).
Thus
\[
        F(k-1)\le \big(1+C(1+c_k^{-1})/k\big)F(k)
                              \quad(1\le k\le\lfloor\xi n\rfloor)
\]
for a sufficiently small fixed \(\xi>0\).
At the upper endpoint (17) bounds \(F\) by \(\theta^2 e^{o(n)}\).
The product costs \(e^{O((\log n)^2)}\), so every \(u_i\), including those at the sparse sites, is at most \(\theta e^{o(n)}\).

Using the ordinary polynomial norm bound and projecting off \(\mathcal E\) in (19) now gives
\[
                       \|f_{{\rm sp},T'}\|\le\theta e^{o(n)}.
\]
Indeed the projection onto \(\mathcal E\) has norm at most \(1/2\) on the supported vectors.
On the primary supports, disjoint from the other exceptions, this bounds
\[
     \left|\sum_r a^+_{r,i}\rho_r (T')^+
                        +\sum_r a^-_{r,i}\upsilon_r (T')^-\right|
                              \le\theta e^{o(n)} .
\]
Replacing the second scalar list by the first costs at most \(n^C\varepsilon H\) by (5).
Apply the polynomially bounded left inverse of the first list, and only then use (5) to absorb the \(O(h_*)\) difference in the signed middle target, since \(h_*\le\varepsilon\) and the difference is in the individual ideal space.
This yields
\[
             |\rho_r(T')^+ +\upsilon_r(T')^-|
                          \le\theta e^{o(n)}                          \tag{20}
\]
for every desired pair through the selector and for the exact common pair in (1), in the pullback coordinates.
The order avoids multiplying the discrepancy in the paired unit by an uncontrolled scalar drive.
This contradicts the normalization following (5).

<a id="conclusion"></a>
## The site prescriptions and the reverse average

Use the [directional count (30)](Yin_C_F0683_v1.md#fresh) with the very same list of paired coefficient images, shifted drift images and separately weighted output ideal bases.
The algebraic facts used for that list remain valid.
In particular the output ideal is spanned by \(A_j\mathscr T_{\mathscr I},\ j>0\), by (3) and multiplication by the inverse substitution, with the corresponding assertion for \(B\).
For the paired drift images use the construction after (24) of the common prescription.
Failure of the count gives exactly (4) by choosing a maximizing noise image and normalizing the two corresponding rows.
For the separate tests (5) rules this out.
For the common tests it is ruled out by (20).
In obtaining (4) the threshold can be increased from \(e^{-2a n}\) to \(e^{-a n}\) to account for division by a candidate of modulus at least \(1/(2n)\) and fixed basis costs.
The phases \(p_i\) of this test come from the candidate records at one site.
Their required closeness off \(o(n)\) sites follows outside \(o(n)\) incident sites from the same argument as (15).

The [correction at the sites violating (1)](Yin_C_F0683_v1.md#rank) now applies unchanged.
In detail the unscaled target image is a combination of the indicated paired images and separately weighted images with polynomial coefficient cost up to a map of rank \(o(n)\).
The fit gives this decomposition on the old rectangle with arbitrary norm permitted on the small-rank term, using the full pencil defect and (3).
At zero weight the norm part of the defect correction vanishes.
The fixed positive fraction of changed sites is chosen by the incidence count there independently of the vanishing stage count in (30).
Cancel the small-rank term exactly with the maximum-volume columns, losing \(o(n)\) sites and using polynomial times the original correction size.
The rank loss on eliminating the changing variables is still \(o(n)\) by that proof.
The scalar saving per remaining site is \(b-2d^2+1-s_0-m_0-s_1\ge1\).
All later graph, table and degree estimates there use only the directional count, this correction, and the full physical nullity \(o(n)\).
For the separately scaled targets one can also apply [the independent prescription at the sample scale](Yin_C_F0671_v1.md#prescription) and the same numerical scale comparison.
That statement already allows noiseless factors.
A fixed basis gives the asserted simultaneous costs for all \(L\).

For prescribed additional rows, the conditional interpolation argument uses only the permitted supports and old data of the final rectangle.
In particular one imposes existence of the stated directional counts and corrections on the witness, without conditioning that rectangle on successful transfers.
For [reverse exchanges](Yin_C_F0664_v1.md#exchange) the final fresh columns avoid the leaves of the selected centers.
The records of their assigned exchanges are then old.
Each selected row costs at most \(n^2(C/(n b_n))(b_n/n)=C\) after summing the ordered pair choices and using the required present mark, as in the [averaging calculation](Yin_C_F0683_v1.md#rank).
The prescribed exponential rate absorbs this and the set choices.
The auxiliary experiment of (8) imposes no extra conditioning in that calculation.

<a id="order"></a>
## Tolerances, stages and exposure

We give details on the order since a count at one positive fraction is used in proving a count at another.
Use the [stage choices of the common prescription](Yin_C_F0683_v1.md#order) with the following specifications.

1. Choose the fixed counts, chart exhaustion and the first ordinary and Gaussian preparations as there.
   The initial rank fractions \(\delta_j=(j+1)^{-3}\) for the numerical fit only need the first line of (5), obtained using the stable ideal, at the rank fraction \(\alpha=\delta_j\).
   Take the corresponding input tolerances in (4) first, also tending to zero.
   They can be fixed before the laws of the incident phase records, as in [the sample estimate](Yin_C_F0671_v1.md#statement).
   For the new proof there is no need to use the rank errors of (7), (8), (12) or (13) in constructing an output space.
2. The tests for (6) and (7) require only \(O_0,T_0\) and their allowed forcing spaces.
   Use the compact exclusions for the fixed source fraction of the transfer, then countably decreasing exceptional fractions and rank tolerances.
   When (4) has \(o(n)\) exceptions these arguments work along any sequence passing growing finite lists of the tests.
   In particular the projections discarding the exceptions in (4) cost only \(o(n)\) dimensions.
   For (8) use \(\nu,\omega\) tending to zero through fixed positive tolerances, with the intensity and support choices in [the rank proof](#interpolation) at each such test.
   Its input loss from (4) is at most the number of observation exceptions.
   One can decrease the input tolerance in step 1 further for these fixed choices.
   The resulting interpretation of (7), (8) is simultaneous off \(o(n)\) choices of \(l\) for each witness.
   To see this explicitly, the bound (6) holds off a fraction tending to zero uniformly in the data.
   On columns passing (6) the fixed rank tests for (7) apply simultaneously by the abstract source proof.
   With \(\nu,\omega\) fixed, (8) fails its rank test on fewer than \(\omega n\) columns, by (10) and the uniform interpolation estimate.
   Take a sufficiently slow diagonal of these choices.
   In (12)–(17) the uniform conclusions on the surviving columns follow by testing any sequence of violations with the rank and site errors tending to zero.
   In particular the compactness arguments impose no rate on that convergence.
3. For the final count (30) of the common prescription take its stage fraction below half the input tolerance in step 1.
   At each fixed tolerance for the desired prescription take the fixed positive fraction of changed sites independently of this count, then the degree, final fresh fraction, sample sizes and intensities as in the [original order of choices](Yin_C_F0683_v1.md#order).
   Require the magnitude losses on the final candidate rows, outside a fraction tending to zero, below the other half of the input tolerance.
   All the first tests and the auxiliary experiments of (8) can use the resulting phase lists.
   Indeed at a fixed size draw the auxiliary experiments and the final candidates conditionally independently given the actual entries, independently between pairs and colors, using their respective conditional laws.
   Each experiment retains its marginal distribution.
   For (7), (8) the final phase records needed for a single list are disjoint from the tested fresh entries after excluding their incident site.
   For the final interpolation neither the auxiliary experiments nor any transfers are conditioned on in testing relaxed witnesses.
   These statements are per experiment and require no independence across sizes.
4. Choose deterministic starts sufficiently late for the preceding tests and fixed fraction bounds, including the summable union over the prescribed phase lists and the countably increasing finite tests.
   Use the tail probability convention in the original order of choices.
   The finite tests and witness selections can use the [real quantifier convention](Yin_C_F0583_v1.md#convention).
   Choose the fitted ranks and then the second ordinary preparation only after these starts.
   For the [numerical fit](Yin_C_F0586_v1.md#field) and for the additional scalar site matrices used in (19), fixed multiples of the corresponding rank bounds are sublinear.
   The enlarged translations, Gaussian prefixes, available supports and exterior candidate thinning can therefore be chosen as in the [second site preparation](Yin_C_F0683_v1.md#sites).
   In particular the fitted changes and available sites are fixed before the retained exterior marks, and the original law is used for the sample tests.
   The [exclusion of fits](Yin_C_F0586_v1.md#independent) gives the \(e^{o(n)}\) loss in (5) outside vanishing area.
5. The rate-free phase estimates in (15) are applied after the rank schedule is fixed.
   For both internal samplings the first candidate has density bounded by a fixed constant relative to the entry law and the second by \(C n u_{\rm cut}^2\), with \(u_{\rm cut}\to0\), by the [candidate law](Yin_C_F0631_v1.md#fresh).
   Keep the same bounds at growing intensities by starting each fixed stage sufficiently late.
   The deterministic centers in [the proof of (21)](Yin_C_F0683_v1.md#weights) have sum of failure probabilities \(o(n)\) off their deterministic erasure.
   The domination and independent bounded concentration hence lose \(o(n^2)\) pairs for each selected experiment.
   If a finite collection of tolerances is used, it suffices to take the single auxiliary experiment for a chosen decreasing diagonal of the tolerances in (8), with the finitely many intensity splittings using identical candidates there.
   The estimates (6)–(14) required no closeness to one of \(p_i\) or \(q_{ik,j}\), so their phase exceptions do not enter the input fractions in (4) or (10).
   The rate-free exceptions suffice for (17) and the final exterior estimates.
   Thus failure of the final count on a positive fraction of rows along a sequence would give (4) on a qualifying row, and then the contradiction in (20) or (5).

This proves (1) with a fixed positive exponent in place of \(o(n)/n\) for every fixed site and average tolerance, almost surely off area tending to zero.
Use the same countable diagonal for a deterministic subexponential cost and vanishing tolerances as in the common prescription.
This final diagonal changes no sampling or output preparation.
The result supplies the alternative responses of the positive return comparison.
The recovery of a projected inverse from the observations at a common base is a separate question.

## Current assessment

[Selected decision](#decision-noiseless-drives-reviewed)

## Assessment history

### Decision noiseless-drives-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:46 |
| status | open |
| reason | The proposed transport on the first two powers of the noise ideal uses variations of the same column in both equations. The full prescribed and reverse tests are pending independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Identity responses](#statement) | All three targets with the same simultaneous quantifiers, weight, costs, rank counts and reverse average, allowing noiseless denominator factors. |
| argument | [Two powers and joint variation](#argument) | Whole proof, including the test on a silent block, both transports, corrections, activation, uniformity and order of choices. |
| support | [Example](#test) | Singular denominator with a noiseless chain. |
| support | [Paired variation](#pair) | The extra site relation with a fixed column. |
| support | [Product list](#words) | Finite generation before evaluating the polynomial coefficients. |
| support | [Exterior estimate](#exterior) | Passage to every ordinary column on the required products. |
| support | [Responses](#conclusion) | The directions, lost sites, interpolation and reversed exchanges. |
| support | [Order](#order) | Common schedules, widths and exposure. |
| support | [singular evaluation problem in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the prescriptions on singular sizes. |
| dependency | [three groups, signs, drives and axes of the common prescription](Yin_C_F0683_v1.md#statement) | Original conventions and scope of the common and separate targets. |
| dependency | [unbordered physical pencil](Yin_C_F0621_v1.md#border) | Three groups and Gaussian border. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scale and qualitative conditions. |
| dependency | [the sample estimate](Yin_C_F0671_v1.md#statement) | Compatible signs and deterministic gauges. |
| dependency | [numerical fit](Yin_C_F0586_v1.md#field) | Real shifts, exact noise identities and numerical weight. |
| dependency | [simultaneous substitution, selector \(e\) and paired units](Yin_C_F0683_v1.md#units) | Bounded words and the shifted middle selector. |
| dependency | [Gaussian prefixes](Yin_C_F0631_v1.md#gaussian) | Gaussian spans and phase convention on both orientations. |
| dependency | [deterministic upper widths and initial omission](Yin_C_F0623_v1.md#certificates) | Omissions chosen for fixed Gaussian pools. |
| dependency | [additional rows with their prescribed supports and menus](Yin_C_F0631_v1.md#changes) | Support, assignments, extra equations and permitted deletions. |
| dependency | [actual second directions with two leaf equations](Yin_C_F0664_v1.md#axes) | Order of the two increments in each direction. |
| dependency | [reverse exchanges](Yin_C_F0664_v1.md#exchange) | Failure fraction in the reverse test. |
| support | [restriction in the earlier argument](Yin_C_F0683_v1.md#limits) | Earlier use of all actions, for comparison. |
| dependency | [alternating example](Yin_C_F0662_v1.md#singular) | Alternating example with a triangular auxiliary block. |
| support | [quadratic invariant for a triangular target](Yin_C_F0662_v1.md#limit) | Scope of the quadratic obstruction, for comparison. |
| dependency | [trace orbit calculation](Yin_C_F0683_v1.md#regular) | Coordinates on the measured action spaces. |
| dependency | [substitution change](Yin_C_F0653_v1.md#flip) | Change of substitution and the two normalized algebras. |
| dependency | [evaluation on an actual column](Yin_C_F0670_v1.md#module) | Image span of a noise action. |
| dependency | [stable power calculation](Yin_C_F0657_v1.md#forcing) | Recovery after removal of common kernels. |
| dependency | [the middle selector construction](Yin_C_F0626_v1.md#algebra) | Restriction through the nonconstant selector. |
| dependency | [the abstract source correction](Yin_C_F0670_v1.md#transport) | Correction on a restricted source. |
| dependency | [allowed phases](Yin_C_F0631_v1.md#row) | Admissible dependence on one prescribed site. |
| dependency | [singular law and localized inverse estimates](Yin_C_F0631_v1.md#observability) | Whole and localized singular counts. |
| dependency | [the proof of (21)](Yin_C_F0683_v1.md#weights) | Accuracy of candidate phases for the sign fit. |
| dependency | [stable estimate (3)](Yin_C_F0668_v1.md#scalar) | One-sided action on the stable ideal. |
| dependency | [actual column transport](Yin_C_F0683_v1.md#transport) | Transport of columns through the fixed representation. |
| dependency | [vector estimate (18)](Yin_C_F0623_v1.md#spread) | Vector test for measured right multiples. |
| dependency | [the signed distance estimate](Yin_C_F0671_v1.md#layers) | Eliminating the constant factors from the defect estimate. |
| dependency | [the comparison on the remaining pair](Yin_C_F0671_v1.md#channel) | Extracting the channel equivalence at the same precision. |
| dependency | [same comparison to the numerical weight](Yin_C_F0671_v1.md#scale) | Actual numerical scale versus the measured ideal. |
| dependency | [the minimal observation proof](Yin_C_F0622_v1.md#reconstruct) | Recovering the finite noise row span. |
| dependency | [finite vector test](Yin_C_F0494_v1.md#statement) | Test on the two site types. |
| dependency | [finite kernel calculation](Yin_C_F0622_v1.md#noise) | Injectivity on the finite kernel. |
| dependency | [the first transfer](Yin_C_F0631_v1.md#transport) | First transfer on a localized set. |
| dependency | [its rank count](Yin_C_F0670_v1.md#interpolation) | Dimension loss in the transport correction. |
| dependency | [filter and disjoint cuts](Yin_C_F0671_v1.md#transport) | Disjoint rectangles in the transport on inputs. |
| dependency | [the quantitative calculation](Yin_C_F0675_v1.md#transfer) | Singular thresholds and arbitrary precision. |
| dependency | [candidate law](Yin_C_F0631_v1.md#fresh) | Internal mark distribution and size of the changes. |
| dependency | [bounded common sample](Yin_C_F0631_v1.md#pilot) | Common selection of spans for fresh columns. |
| dependency | [polynomial sign count](Yin_C_F0409_v2.md#signs) | Number of patterns for the adaptive finite lists. |
| dependency | [adaptive interpolation test (16)](Yin_C_F0631_v1.md#tables) | Independent copies and derivatives in specified directions. |
| dependency | [uniform table and word count](Yin_C_F0631_v1.md#rank) | Passage to adaptive lists by the word comparison. |
| dependency | [fixed precision calculation](Yin_C_F0631_v1.md#precision) | Control with the fixed logarithmic precision. |
| dependency | [weighted cardinal polynomials (11)–(12)](Yin_C_F0626_v1.md#weights) | Interpolation through exact relations with unbounded coefficients. |
| dependency | [the full rank estimate](Yin_C_F0626_v1.md#variables) | Full pencil nullity and the projected remaining equations. |
| dependency | [three monomial counts](Yin_C_F0626_v1.md#rank) | Counts of powers in the fixed and varying parameters. |
| dependency | [transfer on inputs](Yin_C_F0631_v1.md#inputs) | Site maps after the second transfer. |
| dependency | [site validation estimate](Yin_C_F0671_v1.md#validation) | Validation for arbitrary channel weights. |
| dependency | [directional count (30)](Yin_C_F0683_v1.md#fresh) | Scalar tests on a prescribed direction. |
| dependency | [pure pair construction](Yin_C_F0653_v1.md#signed) | Pure selector in both orientations at zero shift. |
| dependency | [movement of the selector in (25)](Yin_C_F0683_v1.md#move) | Transport through the paired products. |
| dependency | [The Stacks Project, Lemma 10.31.3](../literature/pdf/The26b/00FM--20261101.html#00FO) | Accepted only for the polynomial ring in finitely many complex scalar entries in (18), in the retained 2026-11-01 section, tag 00FO. Checked the statement and its proof by reduction to Lemma 10.31.1 including the polynomial-ring argument there. |
| dependency | [second site preparation](Yin_C_F0683_v1.md#sites) | Omitted ranges containing the first ones. |
| dependency | [finite-dimensional preparation](Yin_C_F0683_v1.md#thin) | Common output space for level-dependent errors. |
| dependency | [the two exterior estimates (7)](Yin_C_F0419_v1.md#exterior) | Both exterior tests with translations. |
| dependency | [summable ordinary schedule](Yin_C_F0545_v1.md#sites) | Summability and order of the ordinary site choices. |
| dependency | [averaging calculation](Yin_C_F0683_v1.md#rank) | Low rank correction at zero or positive weight and its reverse average. |
| dependency | [the independent prescription at the sample scale](Yin_C_F0671_v1.md#prescription) | Separate target with the small weight outside the costs. |
| dependency | [original order of choices](Yin_C_F0683_v1.md#order) | Stages for the original rank counts and fit. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurability of finite choices. |
| dependency | [exclusion of fits](Yin_C_F0586_v1.md#independent) | Lower bound on the defect outside the discarded area. |

### Decision noiseless-drives-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:56 |
| status | proved |
| reason | The independent review verifies the distinct tests on the first and second powers, the variation at a fixed column in both equations, the finite products and the recovery of the sparse forces. It checks all three targets and the conditional estimates used in averaging over reversed exchanges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Identity responses](#statement) | All three targets with the same simultaneous quantifiers, weight, costs, rank counts and reverse average, allowing noiseless denominator factors. |
| argument | [Two powers and joint variation](#argument) | Whole proof, including the test on a silent block, both transports, corrections, activation, uniformity and order of choices. |
| support | [Example](#test) | Singular denominator with a noiseless chain. |
| support | [Paired variation](#pair) | The extra site relation with a fixed column. |
| support | [Product list](#words) | Finite generation before evaluating the polynomial coefficients. |
| support | [Exterior estimate](#exterior) | Passage to every ordinary column on the required products. |
| support | [Responses](#conclusion) | The directions, lost sites, interpolation and reversed exchanges. |
| support | [Order](#order) | Common schedules, widths and exposure. |
| support | [singular evaluation problem in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the prescriptions on singular sizes. |
| dependency | [three groups, signs, drives and axes of the common prescription](Yin_C_F0683_v1.md#statement) | Original conventions and scope of the common and separate targets. |
| dependency | [unbordered physical pencil](Yin_C_F0621_v1.md#border) | Three groups and Gaussian border. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scale and qualitative conditions. |
| dependency | [the sample estimate](Yin_C_F0671_v1.md#statement) | Compatible signs and deterministic gauges. |
| dependency | [numerical fit](Yin_C_F0586_v1.md#field) | Real shifts, exact noise identities and numerical weight. |
| dependency | [simultaneous substitution, selector \(e\) and paired units](Yin_C_F0683_v1.md#units) | Bounded words and the shifted middle selector. |
| dependency | [Gaussian prefixes](Yin_C_F0631_v1.md#gaussian) | Gaussian spans and phase convention on both orientations. |
| dependency | [deterministic upper widths and initial omission](Yin_C_F0623_v1.md#certificates) | Omissions chosen for fixed Gaussian pools. |
| dependency | [additional rows with their prescribed supports and menus](Yin_C_F0631_v1.md#changes) | Support, assignments, extra equations and permitted deletions. |
| dependency | [actual second directions with two leaf equations](Yin_C_F0664_v1.md#axes) | Order of the two increments in each direction. |
| dependency | [reverse exchanges](Yin_C_F0664_v1.md#exchange) | Failure fraction in the reverse test. |
| support | [restriction in the earlier argument](Yin_C_F0683_v1.md#limits) | Earlier use of all actions, for comparison. |
| dependency | [alternating example](Yin_C_F0662_v1.md#singular) | Alternating example with a triangular auxiliary block. |
| support | [quadratic invariant for a triangular target](Yin_C_F0662_v1.md#limit) | Scope of the quadratic obstruction, for comparison. |
| dependency | [trace orbit calculation](Yin_C_F0683_v1.md#regular) | Coordinates on the measured action spaces. |
| dependency | [substitution change](Yin_C_F0653_v1.md#flip) | Change of substitution and the two normalized algebras. |
| dependency | [evaluation on an actual column](Yin_C_F0670_v1.md#module) | Image span of a noise action. |
| dependency | [stable power calculation](Yin_C_F0657_v1.md#forcing) | Recovery after removal of common kernels. |
| dependency | [the middle selector construction](Yin_C_F0626_v1.md#algebra) | Restriction through the nonconstant selector. |
| dependency | [the abstract source correction](Yin_C_F0670_v1.md#transport) | Correction on a restricted source. |
| dependency | [allowed phases](Yin_C_F0631_v1.md#row) | Admissible dependence on one prescribed site. |
| dependency | [singular law and localized inverse estimates](Yin_C_F0631_v1.md#observability) | Whole and localized singular counts. |
| dependency | [the proof of (21)](Yin_C_F0683_v1.md#weights) | Accuracy of candidate phases for the sign fit. |
| dependency | [stable estimate (3)](Yin_C_F0668_v1.md#scalar) | One-sided action on the stable ideal. |
| dependency | [actual column transport](Yin_C_F0683_v1.md#transport) | Transport of columns through the fixed representation. |
| dependency | [vector estimate (18)](Yin_C_F0623_v1.md#spread) | Vector test for measured right multiples. |
| dependency | [the signed distance estimate](Yin_C_F0671_v1.md#layers) | Eliminating the constant factors from the defect estimate. |
| dependency | [the comparison on the remaining pair](Yin_C_F0671_v1.md#channel) | Extracting the channel equivalence at the same precision. |
| dependency | [same comparison to the numerical weight](Yin_C_F0671_v1.md#scale) | Actual numerical scale versus the measured ideal. |
| dependency | [the minimal observation proof](Yin_C_F0622_v1.md#reconstruct) | Recovering the finite noise row span. |
| dependency | [finite vector test](Yin_C_F0494_v1.md#statement) | Test on the two site types. |
| dependency | [finite kernel calculation](Yin_C_F0622_v1.md#noise) | Injectivity on the finite kernel. |
| dependency | [the first transfer](Yin_C_F0631_v1.md#transport) | First transfer on a localized set. |
| dependency | [its rank count](Yin_C_F0670_v1.md#interpolation) | Dimension loss in the transport correction. |
| dependency | [filter and disjoint cuts](Yin_C_F0671_v1.md#transport) | Disjoint rectangles in the transport on inputs. |
| dependency | [the quantitative calculation](Yin_C_F0675_v1.md#transfer) | Singular thresholds and arbitrary precision. |
| dependency | [candidate law](Yin_C_F0631_v1.md#fresh) | Internal mark distribution and size of the changes. |
| dependency | [bounded common sample](Yin_C_F0631_v1.md#pilot) | Common selection of spans for fresh columns. |
| dependency | [polynomial sign count](Yin_C_F0409_v2.md#signs) | Number of patterns for the adaptive finite lists. |
| dependency | [adaptive interpolation test (16)](Yin_C_F0631_v1.md#tables) | Independent copies and derivatives in specified directions. |
| dependency | [uniform table and word count](Yin_C_F0631_v1.md#rank) | Passage to adaptive lists by the word comparison. |
| dependency | [fixed precision calculation](Yin_C_F0631_v1.md#precision) | Control with the fixed logarithmic precision. |
| dependency | [weighted cardinal polynomials (11)–(12)](Yin_C_F0626_v1.md#weights) | Interpolation through exact relations with unbounded coefficients. |
| dependency | [the full rank estimate](Yin_C_F0626_v1.md#variables) | Full pencil nullity and the projected remaining equations. |
| dependency | [three monomial counts](Yin_C_F0626_v1.md#rank) | Counts of powers in the fixed and varying parameters. |
| dependency | [transfer on inputs](Yin_C_F0631_v1.md#inputs) | Site maps after the second transfer. |
| dependency | [site validation estimate](Yin_C_F0671_v1.md#validation) | Validation for arbitrary channel weights. |
| dependency | [directional count (30)](Yin_C_F0683_v1.md#fresh) | Scalar tests on a prescribed direction. |
| dependency | [pure pair construction](Yin_C_F0653_v1.md#signed) | Pure selector in both orientations at zero shift. |
| dependency | [movement of the selector in (25)](Yin_C_F0683_v1.md#move) | Transport through the paired products. |
| dependency | [The Stacks Project, Lemma 10.31.3](../literature/pdf/The26b/00FM--20261101.html#00FO) | Accepted only for the polynomial ring in finitely many complex scalar entries in (18), in the retained 2026-11-01 section, tag 00FO. Checked the statement and its proof by reduction to Lemma 10.31.1 including the polynomial-ring argument there. |
| dependency | [second site preparation](Yin_C_F0683_v1.md#sites) | Omitted ranges containing the first ones. |
| dependency | [finite-dimensional preparation](Yin_C_F0683_v1.md#thin) | Common output space for level-dependent errors. |
| dependency | [the two exterior estimates (7)](Yin_C_F0419_v1.md#exterior) | Both exterior tests with translations. |
| dependency | [summable ordinary schedule](Yin_C_F0545_v1.md#sites) | Summability and order of the ordinary site choices. |
| dependency | [averaging calculation](Yin_C_F0683_v1.md#rank) | Low rank correction at zero or positive weight and its reverse average. |
| dependency | [the independent prescription at the sample scale](Yin_C_F0671_v1.md#prescription) | Separate target with the small weight outside the costs. |
| dependency | [original order of choices](Yin_C_F0683_v1.md#order) | Stages for the original rank counts and fit. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurability of finite choices. |
| dependency | [exclusion of fits](Yin_C_F0586_v1.md#independent) | Lower bound on the defect outside the discarded area. |
| review | [Independent review](../audits/reviews/Yin_R_F0692_v1.md#finding) | Independent review of the three identity responses with arbitrary denominator factors. |
