---
author: Yin
---

# Almost-sure comparison at noise rank two away from signed transpose symmetry

<a id="statement"></a>
## The last projected logarithm in a separated rank-two block

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
Let
\[
                        M=I_n\otimes A_0+\sum_{j=1}^g W_j\otimes A_j
\]
be strictly expanding in channel order \(q\) over the fixed algebraic extension of \(\mathbb C(z)\).
Keep only active colors and assume their least coefficient rank is two.
Use the [joint observation separation](Yin_C_F0561_v1.md#statement).
Explicitly, take \(\rho_{il,j}=n\mathbb E[(W_j)_{il}^2]\) for \(i\ne l\) and let \(\Sigma\) consist of all \(\sigma\in\{1,-1\}^g\) admitting an invertible field matrix \(S\) and one sign \(\tau=\pm1\) such that
\[
             (SA_0)^{\mathsf T}=\tau SA_0,\qquad
             (SA_j)^{\mathsf T}=\tau\sigma_j SA_j .
\]
Require
\[
              \liminf_n\min_{\sigma\in\Sigma,\ |\lambda_i|=1}
                \frac1{n^2}\sum_{i\ne l,j}
                   (1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l
                                                   \rho_{il,j}))>0,     \tag{1}
\]
including \(\Sigma=\varnothing\).
A deterministic subsequence with (1) is allowed.
Then almost surely on the sizes under consideration for which \(M\) is invertible over the field there are real \(c_n\) common to all disks and sheets such that
\[
              \frac1n\log|\det M|-c_n\longrightarrow q\,l(M(s)) .       \tag{2}
\]
Use the free standard semicircular tuple \(s\) and the free log determinant with normalized channel trace.
Convergence is in every finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
The constants can depend on the sample.
No invertibility assertion at one prescribed level is made.

This is another alternative in the [affine realization comparison](Yin_C_F0560_v1.md#assembly) in each relevant strict block.
Its conclusions and event conventions hold, including almost-sure weak convergence along exact sizes, projective weak convergence on nonzero numerator sizes, every deterministic positive sequence of normalized Gaussian input perturbations, the first nonzero homogeneous Taylor prescription and its conditional mean.
It includes the centered potential limits in every finite local \(L^v,\ v\ge1\), almost surely and in all finite positive moments with the specified event convention, and the criterion for ordinary potentials.
For example for arbitrary **real symmetric** arrays with the original truncations the eigenvalue probabilities of
\[
           \begin{pmatrix}W_1&W_2+W_3\\ W_2-W_3&-W_1\end{pmatrix}
\]
converge weakly almost surely through all sizes to the Brown probability of the same expression on the free tuple.
This also gives the limit for their mean probabilities.
The unrestricted [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) allow signed alignment and arbitrary higher ranks.

<a id="argument"></a>
## A test of the product of the projected directions

By the [ordinary comparison conventions](Yin_C_F0540_v1.md#ordinary) use fixed separate channel changes normalizing a chosen rank-two coefficient to \(\operatorname{diag}(I_2,0)\), and continue to write \(M\) for the normalized pencil.
The simultaneous sign test is invariant by congruence of the transformed form as in the [one-sided proof](Yin_C_F0562_v1.md#disk).
Fixed channel factors cancel in (2) by multiplicativity in both determinants.
Use its ordinary sites \(O\), omitted set \(T_0\), changed omitted matrix \(H\), Schur complement \(L\) of ordinary order \(N=q|O|\) and the same two orientations.
The deterministic scalar principal change is chosen as in the [approximation by ordinary inverses](Yin_C_F0509_v1.md#ordinary).
For now use any such change on sizes where the necessary inverses exist over the field.
Take paired right singular bases \(y_j,\tilde y_j\) of \(L,L^{\mathsf T}\), increasing singular values \(s_j\), and \(\ell_j=\log^-s_j\).

Fix a compact regular chart with room for its enlargements, one sheet and small \(\alpha>0,\ 0<\omega<1/10\).
Use the [one-sided bounds at two](Yin_C_F0562_v1.md#statement) and [from three on](Yin_C_F0540_v1.md#ordinary) at fixed arbitrarily small dimension allowances, together with the [ordinary tail](Yin_C_F0502_v1.md#statement).
Call the points passing these tests qualified.
Specifically in each orientation require complementary projections with
\[
          \|P|_{\operatorname{span}(y_1,y_2)}\|\le e^{-\ell_2+\alpha n},
    \qquad e^{\ell_j}\|P y_j\|\le e^{2n/b^2}
                   \quad(3\le j\le h),\qquad \ell_{h+1}=O(b^2)
\]
where \(b=\log n,\ h=\lceil400 q^2 b\rceil\).
Use \(\widetilde P,\tilde y_j\) in the other orientation.
Initial spaces may be selected by the [Borel disk convention](Yin_C_F0562_v1.md#disk), starting with half the allowance in the exponent at index two.
These tests lose vanishing area.
On qualified points in each orientation the sum in the inverse expansion from index two on has projected norm on its output side alone at most \(e^{\alpha n+o(n)}\).

Use the [exterior grid](Yin_C_F0542_v1.md#disk) with \(w=n^{1-1/1000},\ g_0=n/b^6,\ D\) of radius \(n^{-1/200}\), \(D_1=n^{1/2500}D,\ D^+=n^{1/2500}D_1\).
Write \(v_j\) for the log supremum over \(D^+\) of the largest absolute minor of order \(N-j\) times \(|\det H|\).
Require the good points of the disk, where these heights at indices zero through two hold within \(w\) and the inverses exist, to have relative area at least \(1-b^{-60}\).
There the positive parts of
\[
                     t=v_1-v_0,\qquad u=v_2-v_1
\]
approximate \(\ell_1,\ell_2\) within \(3w\), by the exterior powers and the polynomial number of complementary minors.
Use the signed value \(u\) when scaling formulas.
Study disks with
\[
                              t\ge 2u^++100\alpha n .                  \tag{3}
\]
On all other disks the projected leading inverse term has log norm at most \(102\alpha n+O(w)\) at qualified good points, by the two projections at index two.

On (3) require additional level-independent spaces of dimension at most \(n^{1/4}\) per orientation per disk beyond the initial spaces and common recovery axes, such that after their removal
\[
                        \|P y_1\|\,\|\widetilde P\tilde y_1\|
                                                 \le e^{-t+20\alpha n} \tag{4}
\]
on the qualified good points apart from relative area at most \(\omega\) of \(D\).
The projections in (4) include all indicated removals.
The common recovery axes are those of the [two ordinary estimates](Yin_C_F0523_v1.md#statement) for the fractions below, at arbitrarily small fixed dimension allowance, once per chart in each orientation.
Use rational complex spans for additional spaces in this requirement.
We prove the bound with slack, so these spans suffice by approximation and bounded convergence.
Use Borel singular bases, the original Borel tests and area integrals as in the disk convention.
In particular the disk failure is an event on one member of the array experiment.
It uses only the qualified points at the final comparison.

<a id="directions"></a>
## One direction per center detecting an entire cubic quotient

Here are choices independent of \(n\).
Fix \(p=27\), write \(V_d\) for the Boolean function spaces of the [quadratic response estimate](Yin_C_F0565_v1.md#statement) on \(p\) axes, and \(d_0=\dim V_3\) in the square-free coefficient basis.
For a matrix \(F\) of four affine forms on this cube there is one column \(A(F)\in\mathbb C^{d_0}\) homogeneous polynomial of fixed positive degree \(d_1\) in all their coefficients, including the constants, such that
\[
        A(F)^{\mathsf T}\mathcal W(F)=0,\qquad
                  P\ne0 \ \Longrightarrow\
              A(\cdot)^{\mathsf T}P\text{ is a nonzero polynomial}
                                              \quad(P\in V_3).          \tag{5}
\]
Use the product-space matrix \(M(F)\) with columns \(F_{ij}x_I\) for \(|I|\le2\).
By the [Boolean multiplication proof](Yin_C_F0564_v1.md#argument) with four forms, degree three and a one-dimensional plane, its maximum rank \(b_0\) can be attained with any chosen nonzero \(P\) outside its image.
Indeed the proof there for a specified number of linear forms works for any such number, using \(2\cdot3\) coordinates for each and at most three further coordinates.
All \((b_0+1)\)-minors with the appended column \(P\) give rows \(w_j(F)\) acting on \(P\).
They are homogeneous of degree \(b_0\), annihilate the product space at every \(F\), and for each nonzero \(P\) one of them gives a nonzero polynomial.
Index them by \(0\le j\le J\).
Take two different coefficient variables \(f_1,f_2\) in the four forms and use
\[
                 A(F)^{\mathsf T}
                    =\sum_{j=0}^J f_1^{(b_0+1)j}
                               f_2^{(b_0+1)(J-j)}w_j(F).
\]
The ranges of powers of \(f_1\) in distinct summands are disjoint.
This proves (5), and by compactness each unit functional on \(A\) has polynomial coefficient norm bounded below by a fixed positive number.
Thus the [separate site estimate](Yin_C_F0539_v1.md#statement) can be used to observe every coordinate through a single direction at each center.

<a id="choices"></a>
## Common restrictions for two alternatives

Use \(M_*,L_*\) for the absolute deletion and linear rank bounds in the quadratic response estimate.
Choose a large fixed integer \(k\ge\max(40,L_*+8,17)\), with \(k\ge p l_*\) for an integer \(l_*\) satisfying \(0.9^{l_*}<1/4\).
Take a fixed \(m\ge68\) sufficiently large compared with all of these constants that \(2k M_*/m<1/20\).
We will work with \(m\) axes and \(k\)-subsets of them.
Any family of \(k\)-subsets of density at least \(1/4\) covers strictly more than three quarters of the \(p\)-subsets, in the sense of containment.
Indeed if at most three quarters are covered then for \(l_*\) uniformly chosen successive disjoint \(p\)-subsets the probability all are covered is at most \(0.9^{l_*}\) for large \(m\).
After finitely many earlier choices the fraction of all \(p\)-subsets still available exceeds \(5/6\).
The disjoint choices can be made inside a uniform \(k\)-subset by first choosing a uniform permutation.
This would contradict the density.
In particular the two families associated to two alternatives will cover some common \(p\)-subset.
Increasing \(m\) for these requirements does not affect the absolute bounds.

We use also a larger initial cube of \(m'=m L_1\) axes, where \(L_1\) is specified below.
All member tests on ordinary frames involve boundedly many source sites and fixed degrees and widths.
For clarity we describe the graph parameters before the probabilistic argument.

* For the primary changes use the [central exposure and cube](Yin_C_F0542_v1.md#central) for rank two with \(m'\) axes, \(B=8\) and fixed packet length \(k_1>4\cdot 2^{m'}(B+4)\).
  Take the ordinary force test through \(1+2m' k_1\) sites.
* For the exterior changes use the [ordered packet rule](Yin_C_F0562_v1.md#argument) extended below, with the original center fraction \(1/2\), and an exponent \(B_2>12\cdot 2^{m'}+10\).
  The available sites are the original \(V_0\) of the ordinary tests minus the primary center.
  Use the [ordered cuts and packet conclusion](Yin_C_F0523_v1.md#selection) with their fixed eligible cut fractions.
* Use the [marked observation theorem](Yin_C_F0522_v1.md#statement) in both orientations for dimension \(d_0\), \(A=6,\ \xi=\lambda=1/100,\ \gamma=1/2500\) in its notation.
  Take as mark fraction any sufficiently small fixed fraction allowing the loss of a factor \(\binom mp\) in the ordered packet count.
  Use the ensuing fractions \(\kappa,\eta\) in the direction and original recovery tests below, reducing site losses as necessary.
  The menus contain all possible signed pool differences of the fixed packet length, divided by the distinguished weight, for either orientation as in the [exterior selection](Yin_C_F0542_v1.md#labels).
  Their sizes are polynomial in \(n\) and they are prescribed before the exterior marks.

<a id="primary"></a>
## Passing to comparable first cofactors

Fix a specified point \(z_*\in D\).
We claim the probability of failure of (4) together with its hypotheses, \(z_*\) good and the following member tests is at most \(n^{-6}\) for all large sizes, uniformly on the fixed chart.
Impose the ordinary size, force and recovery tests, including \(n-|V_0|<n/100\).
At \(z_*\) require the [full principal deletion bound](Yin_C_F0563_v2.md#statement) for rank two and the ordinary leading-vector tests in each orientation with fewer than \(n/100\) exceptional sites in each test.
Include the separate polynomial tests for (5) at variable points off relative area at most \(\omega/10\) in \(D\).
Use the [joint site tests](Yin_C_F0561_v1.md#statement) in the two orientations at the parameters below, on a set of probability at least \(0.99\) under the [annulus measure](Yin_C_F0492_v1.md#statement) for \(D_1,D^+\).
All the finite choices in these tests are as specified here or below.
All member tests refer to the realized arrays.
We will use exceptional-area bounds on them only after the conditional argument.

Suppose the probability exceeds \(n^{-6}\) on a subsequence.
Use the [single-color eligible and marked cuts](Yin_C_F0441_v1.md#statement) at the finitely many fixed fractions, intersecting at exponentially small cost.
As in the central exposure, freeze other colors, diagonals and the candidates, then the marks meeting the initial interval and the omitted set in the required order, then those outside the product within \(V_0\).
The correction in \(L\) and its ordinary set stay fixed.
Some exposure leaves probability at least \(n^{-8}\).
Designate all ordered marks within \(V_0\) starting at a site \(j\) passing the principal deletion test and with first entries of both leading vectors at least \(e^{-b^4}\) in modulus at \(z_*\).
These entries pass at all but the stated exceptional fractions by (3), the residual and the ordinary tests.
Thus the cuts give at least a fixed positive multiple of \(n b_n\) designated marks, where \(b_n/n\) is the mark probability.
The [successful cube lemma](Yin_C_F0442_v1.md#statement) gives a common center \(j\) and \(2^{m'}\) fixed choices of its entire marked star, with every corner in the event and passing the indicated tests at \(j\) on an exterior event of probability at least \(n^{-12\cdot 2^{m'}}\) in the product off \(j\).

Write the resulting pencils as
\[
 L(x)=\begin{pmatrix}A_*&b_1(x)\\c_1(x)&D_*\end{pmatrix},\qquad
       f=-D_*^{-1}c_1,\quad g=-b_1 D_*^{-1},\quad S=A_*+b_1 f .        \tag{6}
\]
The two first coordinates of site \(j\) are the central coordinates.
The remaining channels stay in \(D_*\).
The affine functions \(b_1,c_1\) and \(A_*\) are fixed over all exterior members.
The positive-axis changes are on disjoint nonempty sets of available leaves with blocks of scalar weights times \(I_2\), with the original upper and reciprocal bounds.
The matrix \(D_*\) varies over exterior members and is common across corners of a single member.
At \(z_*\) it is invertible.
For each corner put a superscript \(x\) on the heights of its pencil.
Then at \(z_*\)
\[
 \begin{split}
        \log|\det H\det D_*| &=v_2^x+O(w),\\
   \log\big(|\det H\det D_*|\,\|S(x)\|\big)&=v_1^x+O(w),\\
   \log\big(|\det H\det D_*|\,|\det S(x)|\big)&=v_0^x+O(w).             \tag{7}
 \end{split}
\]
The first follows from the principal deletion bound, since the largest complementary minor of order \(N-2\) is at most the full exterior product there, and the loss \(4b^4\) is \(o(w)\).
In particular \(v_2^x-v_1^x\ge-O(w)\) by the same estimate, comparing with the largest minor at index one.
The third follows by the Schur identity.
For the second, the central order-one cofactors are the entries of \(\det D_*\,\operatorname{adj} S\).
The cofactor at the first central coordinate has modulus at least \(|\det L|s_1^{-1} e^{-2b^4}/2\) by the two leading entries and the gap in (3).
The corresponding upper bound for any such cofactor is \(|\det L|s_1^{-1}\).
This proves (7) by norm equivalence for the linear adjugate on order two.

We need a base where \(S\) has norm comparable to the maximum over its cube and determinant at least as large as at every retained corner.
This can be achieved after grouping axes.
At \(z_*\) an entry of \(S\) is a Boolean polynomial of degree at most two with absolute maximum at least half the largest operator norm.
A fixed positive fraction of the corners have modulus at least a fixed positive multiple of this latter maximum, with both constants allowed to depend on \(m'\).
More precisely for that entry the evaluation norm at any corner is at most \(\sqrt{d_2}\) times its root mean square on all corners, with \(d_2=1+m'+\binom{m'}2\), by the orthonormal sign monomials through degree two.
Thus the fraction with operator norm at least \(1/\sqrt{8d_2}\) of the maximum is at least \(1/(8d_2)\) by comparing squared norms.

Group the \(m'=m L_1\) axes into \(m\) groups of size \(L_1\).
Independently draw two uniform binary strings for each group.
By the [box argument](Yin_C_F0442_v1.md#box), all resulting corners pass that fraction test with probability at least \((1/(8d_2))^{2^m}\).
Coincidence in any group costs at most \(m2^{-L_1}\), smaller for \(L_1\) sufficiently large since \(m\) is already fixed and \(d_2\) grows only quadratically with \(L_1\).
Keep one such smaller cube with distinct strings.
Choose its base maximizing the modulus of \(\det S\) at \(z_*\), reversing axes as needed.
Restrict to a common choice across exterior members by finite pigeonholing, retaining probability at least \(n^{-12\cdot2^{m'}-1}\).
No star touching \(j\) now changes in exterior comparisons.
The \(m\) positive differences are still on disjoint nonempty sets of the original leaves.
These choices impose no change to the original exterior product law used for probability estimates.

Use \(v_0,v_1,v_2,t,u\) of this base separately for each member.
By (7) all corners of that member satisfy \(v_2^x=v_2+O(w),\ v_1^x=v_1+O(w),\ v_0^x\le v_0+O(w)\).
Write \(d_*=e^{-v_2}\det H\det D_*\).
On the larger disk \(D^+\) we have
\[
 \begin{split}
   |d_*|,\quad \|d_* f\|_c,\quad \|d_*g\|_c,\quad
      e^u\|d_*S\|_\square,\quad e^{t+u}\|d_* \det S\|_\square
                                                      &\le e^{O(w)},\\
              |d_*(z_*)|,\quad e^u\|(d_*S)(e_0,z_*)\|
                                                      &\ge e^{-O(w)}.  \tag{8}
 \end{split}
\]
The subscript \(c\) here takes the coefficient norm of the affine forms in the axes.
Indeed the scaled columns and rows at corners are complementary minors at index two by Cramer's rule, so their differences have the indicated bound.
The scaled Schur entries and determinant are the bordered minors at indices one and zero.
All these scaled expressions are polynomials of degree \(O(n)\) in fixed generators on the chart by the [bordered determinant formula](Yin_C_F0504_v1.md#heights).
No norm of the uncompressed deleted inverse occurs.

<a id="packets"></a>
## Keeping a positive measure of parameters in every ordered change

We describe a version of the [bounded rank packet rule](Yin_C_F0562_v1.md#argument).
Suppose each qualifying member on a star fiber has an available set of probability at least \(\beta>0\) in a common probability space of parameters.
At each parameter on the subset of available members use a matrix \(H(s,t')\) of rank at most \(d\), entries bounded by \(e^{o(n)}\) and diagonal moduli at least \(e^{-o(n)}\), with uniform bounds.
The matrix and the sets must be measurable in the parameter.
Use arbitrary scores independent of this parameter.
Require from a member \(s\) to an alternative \(t'\) a weakly higher score and both availability and
\[
                            |H(s,t')|\ge e^{-\xi n}                    \tag{9}
\]
on parameter mass at least \(c>0\), for any fixed \(\xi>0\).
One can choose \(c\) from \(\beta,d\) alone.

In fact order \(J>4(d+1)/\beta\) draws, with repetitions allowed, by their scores.
The average count of available draws is at least \(\beta J\), so on mass at least \(\beta/2\) more than \(\beta J/2\) draws are available.
At each such parameter some strictly forward ordered pair passes by the determinant proof in the packet rule.
A fixed pair therefore passes on mass at least \(c=\beta/(4J^2)\).
Under every law on a subset of this fiber the mass of points with permitted weakly higher mass less than \(\zeta\) is at most \(J(J-1)\zeta\), by drawing independently conditional on these points and applying the union bound.
This replaces the sole diffuse-tail estimate of that proof.
Require equal labels for qualifying and other members and allow all ordered pairs in the other class.
The one-packet proof therefore gives exactly the same common-pool and original probability conclusion.
The actual comparisons from a qualifying center use (9) on a set that may vary from pair to pair.

<a id="parameters"></a>
## Assigning one precision to each orientation

Use as parameter the point \(z\) in the annulus law between \(D_1\) and \(D^+\).
All \(o(n)\) costs in the conditional experiment may be taken deterministic and uniform over the tested configurations for the fixed constants.
For each exterior member the joint tests at its base are imposed on at least 0.99 of this mass.
By (8) and the [annulus lower bound](Yin_C_F0492_v1.md#statement), except on probability \(o(1)\) both \(|d_*|\) and \(e^u\|(d_* S)(e_0)\|\) are at least \(e^{-g_0}\) at the sampled parameter.
Indeed use their lower bounds at \(z_*\in D\) in (8) and a loss less than \(g_0/2\).
Use parameters passing all these tests as the good set of that member, omitting poles and singular evaluations of the meromorphic expressions, which cost zero mass.
Its mass is at least 0.98 for large \(n\).

Fix a small number \(\xi>0\) in (9), to be chosen after all dimensions.
At a good parameter the base \(S\) has
\[
           a=\|S(e_0)\|=e^{-u+o(n)},\quad
      \|S\|_\square\le a e^{o(n)},\qquad
                   \|\det S\|_\square\le e^{-t-u+o(n)} .
\]
Use \(\epsilon=e^{-t+5g_0}\).
This is smaller than \(a\) by (3), and large enough for (1) of the [two-error estimate](Yin_C_F0565_v1.md#statement), including its bound at \(e_0\), by (8) and the two sampled lower bounds.
Apply its base construction and use the explicit [choices (12)](Yin_C_F0565_v1.md#scales).
Its interpolation, unitary changes, deletions and formulas for \(B_R(T),B_L(T)\) depend only on this \(S,a,\epsilon\), independently of the comparison cost \(K\).
In particular these formulas and the base norm bounds give
\[
      B_R(T),B_L(T)\le e^{-u+o(n)},\qquad
                       B_R(T)B_L(T)\le e^{-t-u+o(n)} .                 \tag{10}
\]
Choose deterministic uniform upper bounds \(A_n=e^{o(n)}\ge1\) and \(H_n=e^{-t+o(n)}\) on the individual values and their product respectively, using \(u\ge-O(w)\).
Here \(H_n\) can be taken as \(e^{-t}\) times a fixed subexponential sequence common to the members, with the indicated \(t\) of each member.
These are upper bounds for the base choices even when comparison costs are later allowed to be exponential with small exponent.

At each good \(z\) take the median \(M(z)\) of the positive numbers \(B_R(T)\) under the uniform \(k\)-subset law, conditioned on avoiding the first deletion.
Discarding at most \(M_*\) axes loses less than \(1/20\) of all \(k\)-subsets.
For at least half the conditional subsets \(B_R(T)\le M(z)\), and for at least half \(B_L(T)\le H_n/M(z)\).
Take a median \(M_0\) of \(M(z)\) on the good parameter set with its normalized law.
Use the thresholds
\[
    e^{-m_R}=\max(e^{-t},\min(A_n,M_0)),\qquad
    e^{-m_L}=\max(e^{-t},\min(A_n,H_n/M_0)).
\]
The two medians can be taken finite and positive by the measurable choices and positivity.
Capping below by \(e^{-t}\) can only increase the product to at most the maximum of \(H_n,A_n e^{-t},e^{-2t}\).
Consequently
\[
                   -o(n)\le m_R,m_L\le t,\qquad
                          m_R+m_L\ge t-o(n) .                          \tag{11}
\]
For the right conclusion use the good parameters with \(M(z)\le M_0\) and for the left use those with \(M(z)\ge M_0\).
Each set has mass at least 0.49.
In its respective set at least \(0.45\) of all \(k\)-subsets avoid the first deletion and have their corresponding \(B\) at most the fixed member threshold.
No count of bins for the possibly arbitrarily large height \(t\) is used.

<a id="mixed"></a>
## Which tests must pass between two members

At a good parameter write \(F_{s,i}=\pi_i f_s,\ G_{s,i}=g_s\iota_i\), using subscript \(s\) for the exterior member, and write \(s'\) for a second member.
Use \(\pi_i,\iota_i\) to extract and insert the first two channels at \(i\ne j\).
We prescribe the following bounded-rank pair test at each exterior center, at this parameter.

First require the tests of the [corner quotient comparison](Yin_C_F0564_v1.md#test) and its [two-member determinant construction](Yin_C_F0564_v1.md#ordered) for the four entries of \(S\) and separately for \(\det S\).
Use the entries on the full \(m\)-cube and on every restriction to a \(k\)-subset, and the determinant on the full cube.
These are the fixed lists of degrees two and four and lengths four and one, respectively.
The axis counts suffice since \(k\ge40\) for the entry list and \(m\ge68\) for the determinant.
For each restriction use its own product-space matrix and actual span of the functions on that restriction.
The identity needed for the comparison remains valid on every restriction since the other variables are just set to zero.
Use the minors with either member's basis and both orders of the mixed lists as in that proof.

Also include the determinants of the vectorized pairs of \(F_{s,i}\) and \(G_{s',i}\) on every eight positive coordinates, as in the [mixed determinant argument](Yin_C_F0562_v1.md#mixed), and with the order interchanged.
For each good member \(s\) and each \(k\)-subset \(T\) avoiding its first deletion, use a prescribed orthonormal list of eight positive directions in \(T\) annihilating the map \(\Lambda_s\) chosen above.
These exist since \(k\ge L_*+8\).
Include the same mixed determinants on these lists for both orders of the mixed pair and for the directions of either member, with unused tests replaced by one.
Make these choices before testing sites.
They depend on the member and parameter but are common to its exterior centers.

All diagonal tests have modulus at least \(e^{-o(n)}\) except at an arbitrarily small fixed fraction of centers of each good member.
For the quotient minors use the uniform polynomial coefficient lower bounds in the cited proof.
For the eight prescribed directions the determinant is a nonzero homogeneous polynomial with coefficient norm uniformly bounded below since the orthonormal list can be completed to a unitary in the positive axes.
Equivalently one can prescribe arbitrary values on the eight directions at unit cost in the formal coordinates.
Use the [joint observation](Yin_C_F0561_v1.md#statement) on the two padded response lists at the base, of width \(2(m+1)\) each.
Their minimum stretches are at least \(n^{-6}\) by the [disjoint force argument](Yin_C_F0564_v1.md#test).
In particular the unforced response can have a central residual.
Its central identity controls its coefficient in a combination, and all other forces on the leaves are disjoint.
The coefficient substitutions therefore cost only powers of \(n\) in the lower bounds, while the pointwise upper bounds are \(e^{o(n)}\) by (8).
There are fixed finitely many tests at fixed degrees.
Choose their exceptional fractions small enough for a total of fewer than \(n/100\) centers per parameter.

For each orientation separately require these diagonal tests for the member in its corresponding set of parameters from the median choice.
At all but fewer than \(n/10\) centers the available mass is at least \(1/4\), by averaging the diagonal losses.
These are the qualifying centers of this member in the respective selection.
The product of the mixed tests at a parameter is of bounded rank on the available members of a fiber.
Indeed it is polynomial of bounded degree in the two finite lists of numerical data, including the bases and the eight directions, after splitting by the finitely many possible discrete choices.
Use also the tests with interchanged arguments.
Taking products and summing over the discrete choices still gives a fixed rank bound.
All upper bounds are \(e^{o(n)}\) there, and the diagonal product is at least \(e^{-o(n)}\).
All tests are measurable by finite choices and the Borel site formulations, using rank strata for bases, including a fixed rule for orthonormal lifts.

Use (9) in each orientation with score zero.
Require both ordered selections for the same base member, taking the union bound on their exceptions.
They are applied on the original exterior product to the entire remaining event.
Thus there is one member with \(2\theta n b_n\) ordered marks with two alternatives each in each orientation, for a fixed sufficiently small \(\theta>0\).
The sets and pools may differ across orientations.
Indeed the event has probability at least \(n^{-12\cdot2^{m'}-1}\), exceeding both packet losses together, and the marked observation tests of the prescribed menus may be imposed as well at exponentially small cost, including a union over all bipartitions.
Here and in the primary argument the force, polynomial and disk tests were included on the original event, with no polynomial failure subtraction after that event became rare.

For each permitted pair there is parameter mass at least \(c>0\) on which every mixed determinant is bounded below by \(e^{-\xi n-o(n)}\).
Thus the two right inverse conditions in the two-error estimate hold with cost at most \(e^{C\xi n+o(n)}\) for all the required \(T\), by cofactors and \(k\ge17\).
This includes the transposed pair using \(G_{s,i}^{\mathsf T}\) and \(F_{s',i}^{\mathsf T}\).
The quotient comparison gives (4) of that estimate on every prescribed restriction and the full cube, and
\[
                         \|\det S_{s'}\|_\square
                            \le e^{C\xi n+o(n)}\|\det S_s\|_\square .
\]
In fact the two lists of values have the same quotient modulo the mixed forms times the lower-degree functions by the [polynomial difference identity](Yin_C_F0564_v1.md#ordered).
The lower bounds on the selected augmented minors bound the inverse of that quotient on both entry spans, and on the determinant spans, even if a span is zero.
All constants \(C\) in the fixed-dimensional argument are independent of \(\xi,n,t\).
Condition (3) of the two-error estimate thus holds with the base \(a,\epsilon\) above and the same type of cost.

<a id="transfer"></a>
## From the two errors to observations on a common subcube

Fix one of the selected right marks at center \(i\).
For either alternative write \(D_*'-D_*=\iota_i u_0+v_0\pi_i\), with the actual constant changes in the row and column of the selected color.
Use
\[
                F=F_{s,i},\quad Y=G_{s',i},\quad
                       U=u_0 f_s,\quad V=g_{s'}v_0
\]
in the [two-star identity](Yin_C_F0542_v1.md#division).
At each passing parameter the second deletion in the two-error estimate costs at most another \(1/20\) of the \(k\)-subsets.
Thus at least \(0.4\) of all the \(k\)-subsets are usable for (5) there and satisfy \(B_R(T)\le e^{-m_R}\).
Choose \(\xi\) sufficiently small compared with \(\alpha\) after all fixed dimensions, so that the loss \(C_m K^{C_m}\) there with the mixed test costs, together with the subexponential multipliers below, costs at most \(e^{\alpha n}\) for all large sizes.
The ordered-selection constants do not require \(\xi\) in the dimension choices.
This gives on each usable restriction
\[
            \operatorname{dist}_\square
                   \left(u_0 f_s\operatorname{adj} S_s,\mathcal W(F_{s,i})\right)
                                    \le e^{-u-m_R+\alpha n}.           \tag{12}
\]
In the other orientation use the [transposed conclusion](Yin_C_F0565_v1.md#quotient) applied with the members in the opposite order in the inverse identity.
The bound then uses \(v_0^{\mathsf T}g_s^{\mathsf T}\operatorname{adj}(S_s^{\mathsf T})\), \(\mathcal W(G_{s,i}^{\mathsf T})\) and \(m_L\).

For each alternative at least \(1/4\) of all \(k\)-subsets satisfy (12) on parameter mass at least \(c/10\).
Indeed condition on that pair's passing set of mass at least \(c\) and average the fraction 0.4 there, bounding the fraction with conditional mass less than \(1/10\) by the elementary mean estimate.
We can use just the measurable conclusion (12) in this averaging.
By the covering calculation for \(p\)-subsets, the two alternatives at each mark have a common \(p\)-subset \(J\) on which the estimates hold separately on such parameter masses.
The restrictions of the product-space errors still satisfy (12).
No common choice of the auxiliary completion, or even a common parameter for the two alternatives, is needed.
For each orientation retain one \(J\) by pigeonholing the marks, losing at most the factor \(\binom mp\) allowed above.

<a id="recovery"></a>
## Recovering the unforced column

Suppress the member subscript for the selected base and work first on the right, with its fixed list \(J\).
Take the first of the two channels at each ordinary site for the scalar observation.
For \(l\ne j\) let \(Y_l(z)\) be the column of the Boolean coefficients through degree three on \(J\) of
\[
             \left[e^u(d_* F_l)(x)\operatorname{adj}(d_* S(x))e_b'\right]_1 ,
                         \qquad F_l=\pi_l f,                           \tag{13}
\]
where \(e_b'\) is one of the two coordinate vectors, fixed below.
Use zeros on unused sites.
For every exterior center \(i\) use the direction \(a_i(z)=A(d_* F_i)\) from (5), restricted to the same list \(J\).
All these functions are polynomial expressions of degree \(O(n)\) in the generators, and their suprema over \(D^+\) are at most \(e^{O(w)}\) by (8).
Boolean coefficients are fixed linear combinations of corner evaluations.
The direction annihilates \(\mathcal W(F_i)\) also after the common scalar multiplication of the four forms.
At the passing points of each individual alternative, (12) gives
\[
           \left|a_i^{\mathsf T}\sum_l (u_0)_l Y_l\right|
                                          \le e^{-m_R+\alpha n+O(w)} , \tag{14}
\]
where \((u_0)_l\) is the scalar row weight at leaf \(l\) in the changing block.
Indeed the order-two adjugate is linear, so (13) scales that quotient by \(e^u d_*^2\), and the weighted sum is its first row on the chosen column.
The [annulus transfer](Yin_C_F0492_v1.md#statement) for each alternative gives (14) with an additional \(o(n)\) in the exponent in supremum on \(D_1\).
Subtract the estimates for the two alternatives and divide by the distinguished weight, of reciprocal modulus at most \(3n\).
The remaining coefficients are precisely one of the exterior menus, supported on the common pool away from the distinguished leaf.
Thus the [marked observation test](Yin_C_F0522_v1.md#statement) applies at exponent \(m_R-2\alpha n\), subject to its direction condition.
If \(m_R\le 4\alpha n\), simply use the trivial projection bound one for this orientation.

To check the direction condition use the padded full column list for \(d_* f^0\) with central coordinates \(d_* I_2\), and \(d_* f^a\) with zero central coordinates on the positive axes \(a\in J\).
At regular evaluations its minimum stretch is at least \(|d_*|n^{-6}\) by the same force test as above, and all its residuals vanish off the specified sources.
Each unit functional on \(a_i\) is a homogeneous polynomial of degree \(d_1\) on this list with coefficient norm bounded below by (5).
After orthonormalization it still has coefficient norm at least \(c'(|d_*| n^{-6})^{d_1}\) by the inverse substitution, as in the [sparse force test](Yin_C_F0541_v2.md#use).
Off relative area \(O_{d_1}(w/g_0)\) on \(D\) we have
\[
                         |d_*|\ge e^{-g_0/(100(d_1+2))}
\]
by submean at \(z_*\), using (8) on the disk of radius three times the radius of \(D\) about \(z_*\).
For the imposed separate polynomial test on the varying points the values are consequently larger than \(e^{-g_0/2}\) off fewer than \(\kappa n\) centers for each functional.
Here the site losses can be fixed below \(\kappa/2\), allowing for the primary center.
The menus, locations and observation data in this argument meet exactly the requirements of the marked test, with \(\|Y_l\|_D\le e^{g_0}\).

The zero coefficient of (13) observes the first channel at \(l\) of the actual column
\[
                     Z=e^u d_* \binom{I_2}{f^0}
                                 \operatorname{adj}(d_*S(e_0)) e_b' .   \tag{15}
\]
Choose \(e_b'\) making the norm of the central two entries at \(z_*\) at least \(e^{-O(w)}\), possible by (8) and the linear adjugate.
No leaf is at the primary center.
The central two entries are bounded by \(e^{O(w)}\) on \(D^+\), so another submean estimate gives norm at least \(e^{-g_0}\) on \(D\) off relative area \(O(w/g_0)\).
The full residual of (15) under \(L=L(e_0)\) equals \(e^u d_*^2\det S(e_0)e_b'\) at the central coordinates and zero elsewhere.
Its norm on the disk is at most \(e^{-t+O(w)}\) by (8).
In particular no completion made in the two-error estimate has been used as a function of \(z\).

The marked test gives, up to further relative area \(O(n^{-\rho})\) for some \(\rho>0\), at most \(O(n^{2/100})\) families of points, each with a fixed set of at least \(\eta n\) leaves and a fixed space of dimension at most \(n^{2/100}\).
On those leaves the scalar observation of \(Z\) is within \(e^{-m_R+2\alpha n+10g_0}\) of the space in Euclidean norm.
Use the [original recovery inequality](Yin_C_F0523_v1.md#statement) with the full residual just computed.
Since \(t\ge m_R\), summing over the families gives distance of \(Z\) to the common axes plus a space of dimension at most \(n^{3/20}\) bounded by \(e^{-m_R+2\alpha n+12g_0}\).
This is the same dimension calculation as in the [unforced recovery](Yin_C_F0542_v1.md#recovery).

At good points the component \(Z_2\) of \(Z\) perpendicular to \(y_1\) has norm at most \(e^{-t+u^++O(w)}\) by the residual and the second singular value.
Thus the projection onto the leading line still has norm at least \(e^{-g_0}/2\) by (3) and the central lower bound.
More precisely, at qualified good points,
\[
                     \|P Z_2\|\le e^{-t+\alpha n+o(n)}
\]
by applying the already projected tail from index two to \(LZ\) as in the [full exponent recovery](Yin_C_F0562_v1.md#recovery).
In this display \(P\) includes all the additional spaces.
The estimate for \(PZ\) therefore gives
\[
                          \|P y_1\|\le e^{-m_R+5\alpha n} .
\]
This covers the trivial range as well.
Repeat in the other orientation, with \(G_i^{\mathsf T}\), the actual column differences transposed, the transposed system in (15) and the corresponding first-coordinate observation on its own list.
It gives \(\|\widetilde P\tilde y_1\|\le e^{-m_L+5\alpha n}\).
Together these bounds meet (4) with slack by (11).
The relative area losses within the qualified good points total at most \(2\omega/10+O(n^{-\rho}+w/g_0)\), and the two dimensions are within the allowances.
Thus the base corner cannot have failed the disk requirement, a contradiction.
This proves the specified-point probability estimate.

<a id="area"></a>
## Integrating the member tests

Integrate the probability bound over \(z_*\) in each disk.
By Markov at relative area \(1/2\), summation over \(O(n^{1/100})\) disks and all sizes gives that almost surely eventually the tested failures occupy at most half of every disk.
The original [height and area estimates](Yin_C_F0542_v1.md#area) impose the prescribed disk fractions except on disks of vanishing total area.
The new specified-point tests for the principal deletion and the leading vectors cost vanishing area by their own results and bounded overlap, imposing the latter only on (3) at good points.
The separate polynomial tests at the variable points similarly give the required fraction for each fixed \(\omega\).
The ordinary size, force and recovery hypotheses apply on the compact charts eventually.

For the annulus requirement let \(E_n\) denote any exceptional set of vanishing area on the larger fixed chart for the joint test, using all the finitely many prescribed choices.
Then
\[
                    \sum_D |D|\,\mathbb P_{\rm annulus,D}(E_n)
                                                     \le C |E_n| .
\]
In fact at a fixed annulus radius \(R\), every point belongs to at most \(C(R/r_D)^2\) such annuli, where \(r_D\) is the original grid radius.
Each contributes density at most \(C r_D^2/R^2\) after weighting.
Average over the same list of radii on the fixed grid.
Thus only disks of vanishing total area fail the required 0.99 fraction.
No joint test on a continuum of parameters at one fixed prescribed center was assumed.
The tests involve Borel rank choices, area or annulus integrals and the [site measurability conventions](Yin_C_F0539_v1.md#area) applied in both orientations.
All uses of a joint polynomial test were on one actual member at a time.
The tests at the specified point now hold on more than half of each retained disk on (3), so disk failure is excluded.

Sum the additional spaces over disks at cost \(O(n^{1/100+1/4})=o(n)\) per orientation per chart.
Count the initial spaces and common axes only once per chart.
On (3) the leading summand of \(P L^{-1}\widetilde P^{\mathsf T}\) has norm at most \(e^{20\alpha n+O(w)}\) by (4).
The remaining terms cost at most \(e^{\alpha n+o(n)}\).
Together with the complementary disks the normalized positive log of this inverse compression is therefore at most \(103\alpha+o(1)\) outside area \(O(\omega)+o(1)\) on the chart.
Use countable stages with decreasing \(\alpha,\omega\), coordinate and dimension allowances, and finite chart exhaustions outside arbitrarily small neighborhoods of all fixed exclusions at each stage.
Advancing sufficiently slowly on each path gives level-independent removed spaces of dimension \(o(n)\) with vanishing normalized positive log in area on every bounded disk on all sheets.

Use the [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) with the deterministic principal change approximating the true ordinary inverse within one off vanishing area.
Include the omitted sites, conjugating the second removed space for the input restriction.
Enlarge by the required inclusions of the [one-logarithm comparison](Yin_C_F0542_v1.md#statement).
These enlargements only decrease the norm.
Thus that single positive logarithm is \(o(n)\) in area.
The prescribed minor term there can be replaced by a scalar, so (2) holds in area.
The [centered algebraic norm estimate](Yin_C_F0506_v1.md#statement) and its [fixed exponent criterion](Yin_C_F0506_v1.md#limit) upgrade this to all the stated norms.
This completes the proof for the strict block.

<a id="assembly"></a>
## Affine realizations and a rank-two example

Apply the [block assembly and input perturbation argument](Yin_C_F0526_v1.md#assembly) with the new option in addition to the earlier options.
The algebraic ranks and compatible patterns are unchanged by input noise.
With independent normalized GUE inputs at positive deterministic amplitude \(t_n\), each \(\rho_{il,j}\) in (1) becomes \(\rho_{il,j}/(1+t_n^2)\).
The expression being minimized becomes a convex combination of itself and \(g(n-1)/n\) with weights \(1/(1+t_n^2)\) and \(t_n^2/(1+t_n^2)\).
Thus (1) persists.
The other blocks retain the [rank-one and earlier alternatives](Yin_C_F0560_v1.md#assembly) under the stated conventions.
This gives the exact and projective limits, also after every such deterministic perturbation, and hence the Taylor and potential consequences with the same event conventions.
The optional pathwise skew alternative for original sizes is unchanged.

For the example the three noise matrices are the diagonal matrix with entries \(1,-1\), the interchange matrix and the real skew matrix with upper right entry one.
All have rank two.
Away from zero the drift \(-z I_2\) and the first two noises give strict expansion since the two noises have no common invariant line.
If all \(\sigma_j=1\), the drift first gives \(S^{\mathsf T}=\tau S\).
The first two noises then force \(S\) to commute with both, hence to be scalar, whereas the third forces that scalar to vanish.
Every compatible pattern therefore has a negative entry.
For real symmetric inputs \(\rho_{il,j}=1\), and a negative entry contributes at least \(1-2/n\) to (1) by expanding \(|\sum_i\lambda_i|^2\).
This verifies the hypotheses and proves the example through all sizes since the linear matrix polynomial is everywhere exact.

## Current assessment

[Selected decision](#decision-separated-reviewed)

## Assessment history

### Decision separated-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:36 |
| status | open |
| reason | The argument using the product estimate on a positive proportion of restrictions and parameters, including the affine application, awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank-two theorem](#statement) | Strict comparison, affine assembly, all event and norm conventions and the real symmetric example. |
| argument | [Projected product](#argument) | Whole proof through the assembly, beginning with the disk test and the estimates from the second index. |
| support | [Cubic direction](#directions) | Single homogeneous functional detecting the full Boolean quotient. |
| support | [Choices](#choices) | Axis counts, covering argument and tests. |
| support | [First cube](#primary) | Member hypotheses, exposure, common subcube, corner heights and scaled estimates. |
| support | [Parameter measure](#packets) | Ordered comparisons on a fixed positive parameter mass. |
| support | [Two medians](#parameters) | Separate available sets and the product of errors. |
| support | [Mixed determinants](#mixed) | Every restricted comparison and both section tests on the same pair. |
| support | [Transfer](#transfer) | Variable deletions and common smaller lists. |
| support | [Recovery](#recovery) | Two actual cubic observations and projection of the two singular lines. |
| support | [Area](#area) | Summability, all sheets and the inverse comparison. |
| support | [Realizations](#assembly) | Input perturbations, original and regularized limits and the example. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| dependency | [joint observation](Yin_C_F0561_v1.md#statement) | Separation and joint tests, subsequences and area. |
| dependency | [rank-one and earlier alternatives](Yin_C_F0560_v1.md#assembly) | Existing affine scope and rank-one criterion. |
| support | [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar question. |
| dependency | [from three on](Yin_C_F0540_v1.md#ordinary) | Ordinary conventions, normalization and one-sided estimates from three. |
| dependency | [Borel disk convention](Yin_C_F0562_v1.md#disk) | Channel changes, qualified disks and Borel choices. |
| dependency | [approximation by ordinary inverses](Yin_C_F0509_v1.md#ordinary) | Principal change and approximation on field-invertible sizes. |
| dependency | [one-sided bounds at two](Yin_C_F0562_v1.md#statement) | One-sided estimates at index two. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Corrections, singular tail and area. |
| dependency | [exterior grid](Yin_C_F0542_v1.md#disk) | Heights, disks, dimensions and fractions. |
| dependency | [original recovery inequality](Yin_C_F0523_v1.md#statement) | Forces, source counts, sites and recovery in both orientations. |
| dependency | [two-error estimate](Yin_C_F0565_v1.md#statement) | Base choices and conclusion (5), including further restriction. |
| dependency | [Boolean multiplication proof](Yin_C_F0564_v1.md#argument) | Maximum rank avoiding one prescribed cubic, using four forms. |
| dependency | [separate site estimate](Yin_C_F0539_v1.md#statement) | Separate observations on the leading columns and recovery lists. |
| dependency | [central exposure and cube](Yin_C_F0542_v1.md#central) | Frozen data, central cube and response conventions. |
| dependency | [bounded rank packet rule](Yin_C_F0562_v1.md#argument) | Bounded rank and the one-packet extension. |
| dependency | [ordered cuts and packet conclusion](Yin_C_F0523_v1.md#selection) | Product law, both alternatives and the common pool. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | All coordinates, fixed menus and dimension costs. |
| dependency | [exterior selection](Yin_C_F0542_v1.md#labels) | Exterior members, cuts and menus. |
| dependency | [full principal deletion bound](Yin_C_F0563_v2.md#statement) | Full exterior lower bound on almost all sites. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Annulus lower bounds and transfer of the tested polynomials. |
| dependency | [single-color eligible and marked cuts](Yin_C_F0441_v1.md#statement) | One active color, two candidates and the fixed cuts. |
| dependency | [successful cube lemma](Yin_C_F0442_v1.md#statement) | Disjoint positive axes and a polynomial exterior probability. |
| dependency | [box argument](Yin_C_F0442_v1.md#box) | Subcube of comparable cofactors. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Algebraic degrees of scaled expressions. |
| dependency | [choices (12)](Yin_C_F0565_v1.md#scales) | Base bounds and order of choices independent of mixed costs. |
| dependency | [disjoint force argument](Yin_C_F0564_v1.md#test) | Augmented minors, disjoint forces and uniform polynomial bounds. |
| dependency | [polynomial difference identity](Yin_C_F0564_v1.md#ordered) | Fixed list comparison on whole and restricted cubes. |
| dependency | [mixed determinant argument](Yin_C_F0562_v1.md#mixed) | Mixed determinants and swapped pairs. |
| dependency | [two-star identity](Yin_C_F0542_v1.md#division) | Inverse identity for both orientations. |
| dependency | [transposed conclusion](Yin_C_F0565_v1.md#quotient) | Actual corner errors with the same base scales. |
| dependency | [sparse force test](Yin_C_F0541_v2.md#use) | Lower norms after orthonormalization. |
| dependency | [unforced recovery](Yin_C_F0542_v1.md#recovery) | Marked recovery and dimensions. |
| dependency | [full exponent recovery](Yin_C_F0562_v1.md#recovery) | Projected rather than unprojected trailing terms. |
| dependency | [height and area estimates](Yin_C_F0542_v1.md#area) | Grid integration and subspace aggregation. |
| dependency | [site measurability conventions](Yin_C_F0539_v1.md#area) | Borel tests and integration. |
| dependency | [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) | Ordinary inverse approximation and projections. |
| dependency | [one-logarithm comparison](Yin_C_F0542_v1.md#statement) | Cutoff at one with both inclusions and minor normalization. |
| dependency | [centered algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Uniform exponential control after centering. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrading convergence in area. |
| dependency | [block assembly and input perturbation argument](Yin_C_F0526_v1.md#assembly) | Exact, projective, Gaussian, Taylor and potential consequences. |

### Decision separated-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T07:45 |
| status | proved |
| reason | The independent review verifies the common primary cube, the two median choices, the restricted mixed comparisons on positive annulus mass and the two recoveries on one member. The product estimate cancels the last inverse singular value under separation from both types of signed transpose. The affine consequences retain their event conventions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank-two theorem](#statement) | Strict comparison, affine assembly, all event and norm conventions and the real symmetric example. |
| argument | [Projected product](#argument) | Whole proof through the assembly, beginning with the disk test and the estimates from the second index. |
| support | [Cubic direction](#directions) | Single homogeneous functional detecting the full Boolean quotient. |
| support | [Choices](#choices) | Axis counts, covering argument and tests. |
| support | [First cube](#primary) | Member hypotheses, exposure, common subcube, corner heights and scaled estimates. |
| support | [Parameter measure](#packets) | Ordered comparisons on a fixed positive parameter mass. |
| support | [Two medians](#parameters) | Separate available sets and the product of errors. |
| support | [Mixed determinants](#mixed) | Every restricted comparison and both section tests on the same pair. |
| support | [Transfer](#transfer) | Variable deletions and common smaller lists. |
| support | [Recovery](#recovery) | Two actual cubic observations and projection of the two singular lines. |
| support | [Area](#area) | Summability, all sheets and the inverse comparison. |
| support | [Realizations](#assembly) | Input perturbations, original and regularized limits and the example. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array hypotheses. |
| dependency | [joint observation](Yin_C_F0561_v1.md#statement) | Separation and joint tests, subsequences and area. |
| dependency | [rank-one and earlier alternatives](Yin_C_F0560_v1.md#assembly) | Existing affine scope and rank-one criterion. |
| support | [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original planar question. |
| dependency | [from three on](Yin_C_F0540_v1.md#ordinary) | Ordinary conventions, normalization and one-sided estimates from three. |
| dependency | [Borel disk convention](Yin_C_F0562_v1.md#disk) | Channel changes, qualified disks and Borel choices. |
| dependency | [approximation by ordinary inverses](Yin_C_F0509_v1.md#ordinary) | Principal change and approximation on field-invertible sizes. |
| dependency | [one-sided bounds at two](Yin_C_F0562_v1.md#statement) | One-sided estimates at index two. |
| dependency | [ordinary tail](Yin_C_F0502_v1.md#statement) | Corrections, singular tail and area. |
| dependency | [exterior grid](Yin_C_F0542_v1.md#disk) | Heights, disks, dimensions and fractions. |
| dependency | [original recovery inequality](Yin_C_F0523_v1.md#statement) | Forces, source counts, sites and recovery in both orientations. |
| dependency | [two-error estimate](Yin_C_F0565_v1.md#statement) | Base choices and conclusion (5), including further restriction. |
| dependency | [Boolean multiplication proof](Yin_C_F0564_v1.md#argument) | Maximum rank avoiding one prescribed cubic, using four forms. |
| dependency | [separate site estimate](Yin_C_F0539_v1.md#statement) | Separate observations on the leading columns and recovery lists. |
| dependency | [central exposure and cube](Yin_C_F0542_v1.md#central) | Frozen data, central cube and response conventions. |
| dependency | [bounded rank packet rule](Yin_C_F0562_v1.md#argument) | Bounded rank and the one-packet extension. |
| dependency | [ordered cuts and packet conclusion](Yin_C_F0523_v1.md#selection) | Product law, both alternatives and the common pool. |
| dependency | [marked observation test](Yin_C_F0522_v1.md#statement) | All coordinates, fixed menus and dimension costs. |
| dependency | [exterior selection](Yin_C_F0542_v1.md#labels) | Exterior members, cuts and menus. |
| dependency | [full principal deletion bound](Yin_C_F0563_v2.md#statement) | Full exterior lower bound on almost all sites. |
| dependency | [annulus transfer](Yin_C_F0492_v1.md#statement) | Annulus lower bounds and transfer of the tested polynomials. |
| dependency | [single-color eligible and marked cuts](Yin_C_F0441_v1.md#statement) | One active color, two candidates and the fixed cuts. |
| dependency | [successful cube lemma](Yin_C_F0442_v1.md#statement) | Disjoint positive axes and a polynomial exterior probability. |
| dependency | [box argument](Yin_C_F0442_v1.md#box) | Subcube of comparable cofactors. |
| dependency | [bordered determinant formula](Yin_C_F0504_v1.md#heights) | Algebraic degrees of scaled expressions. |
| dependency | [choices (12)](Yin_C_F0565_v1.md#scales) | Base bounds and order of choices independent of mixed costs. |
| dependency | [disjoint force argument](Yin_C_F0564_v1.md#test) | Augmented minors, disjoint forces and uniform polynomial bounds. |
| dependency | [polynomial difference identity](Yin_C_F0564_v1.md#ordered) | Fixed list comparison on whole and restricted cubes. |
| dependency | [mixed determinant argument](Yin_C_F0562_v1.md#mixed) | Mixed determinants and swapped pairs. |
| dependency | [two-star identity](Yin_C_F0542_v1.md#division) | Inverse identity for both orientations. |
| dependency | [transposed conclusion](Yin_C_F0565_v1.md#quotient) | Actual corner errors with the same base scales. |
| dependency | [sparse force test](Yin_C_F0541_v2.md#use) | Lower norms after orthonormalization. |
| dependency | [unforced recovery](Yin_C_F0542_v1.md#recovery) | Marked recovery and dimensions. |
| dependency | [full exponent recovery](Yin_C_F0562_v1.md#recovery) | Projected rather than unprojected trailing terms. |
| dependency | [height and area estimates](Yin_C_F0542_v1.md#area) | Grid integration and subspace aggregation. |
| dependency | [site measurability conventions](Yin_C_F0539_v1.md#area) | Borel tests and integration. |
| dependency | [true inverse and channel transfer](Yin_C_F0540_v1.md#projection) | Ordinary inverse approximation and projections. |
| dependency | [one-logarithm comparison](Yin_C_F0542_v1.md#statement) | Cutoff at one with both inclusions and minor normalization. |
| dependency | [centered algebraic norm estimate](Yin_C_F0506_v1.md#statement) | Uniform exponential control after centering. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Upgrading convergence in area. |
| dependency | [block assembly and input perturbation argument](Yin_C_F0526_v1.md#assembly) | Exact, projective, Gaussian, Taylor and potential consequences. |
| review | [Independent review](../audits/reviews/Yin_R_F0569_v1.md#finding) | Independent review of almost-sure planar comparison for separated rank-two blocks, with realization applications. |
