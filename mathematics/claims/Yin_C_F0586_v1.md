---
author: Yin
---

# Exact common observations for both signs and every active rank

<a id="statement"></a>
## One numerical scale for all the positive differences

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and arbitrary coupling across sizes.
Use a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) \(K_0,\ldots,K_g\) of order \(q\) over a fixed finite extension of \(\mathbb C(z)\).
Keep only active noises, with \(g\ge1\).
Assume in the chosen coordinates that for fixed signs \(\tau,\sigma_j\in\{1,-1\}\)
\[
 \begin{split}
 K_0^{\mathsf T}=\tau K_0,\qquad K_j^{\mathsf T}&=\tau\sigma_j K_j\quad(1\le j\le g),\\
         \sum_{j=1}^g\mathbb E\|W_j^\circ-\sigma_j(W_j^\circ)^{\mathsf T}\|_{\rm HS}^2
                         &=o(n).
 \end{split}                                                            \tag{1}
\]
The circle suppresses the diagonal.
Mark a color \(d\) with \(K_d=\operatorname{diag}(B_0,0)\), \(B_0\) invertible of order \(r\).
Apply the deterministic [site gauge](Yin_C_F0584_v1.md#phase) made from this color in (1), and write \(W_j\) from now on for the transformed arrays.
They again satisfy (1).
Write
\[
                        M=I_n\otimes K_0+\sum_j W_j\otimes K_j .
\]
Use the [original ordinary preparation](Yin_C_F0502_v1.md#ordinary), with initial interval \(A_0\), omitted set \(T_0\), ordinary sites \(O=T_0^c\) and
\[
              \mathcal J_0=\sum_j\operatorname{ran}W_{j,O,T_0}.
\]
We take it in the initial coordinates and transport it by the gauge.
All conclusions are on compact regular regions on each sheet with the usual finite exclusions.

There exist a level-independent \(\varepsilon\ge0\), a channel matrix \(G\) over the field, and a second ordinary preparation with initial interval \(A\supseteq A_0,\ T\supseteq T_0,\ O'=T^c\).
The channel matrix is determined by the diagonals and deterministic data.
It and its inverse are given by expressions of bounded degree with common denominators of bounded degree in the fixed field generators, bounded above and away from zero on each patch for large sizes.
The matrices tend uniformly to identity there and
\[
 K_jG^{\mathsf T}=G K_j\quad(1\le j\le g),\qquad
                   G^{-1}K_d=\operatorname{diag}(B,0)
\]
with \(B,B^{-1}\) uniformly bounded and \(B^{\mathsf T}=\tau\sigma_d B\).
Channel matrices in products on site spaces are repeated on all sites.

With \(N=G^{-1}M\), the second preparation gives a level-independent output space
\(\mathcal E=\mathcal D\otimes\mathbb C^q\) on \(O'\), with \(\mathcal D\) closed under conjugation and containing the columns of \(W_{j,O',T}\) for all colors, such that
\[
       \|\pi_{\mathcal E^\perp}(N-\tau N^{\mathsf T})_{O',O'}\|
                                                    \le C n^4\varepsilon .       \tag{2}
\]
It gives the [enlarged polynomial test](Yin_C_F0545_v1.md#visibility) for the original tuple with this space, allowing up to \(\log n\) source sites in \(O'\setminus A\).
Here and below the size and norm assertions hold almost surely eventually with \(|A|+|T|+\dim\mathcal D=o(n)\).
The polynomial tests hold for fixed widths, degrees and site fractions, almost surely off vanishing base area.

Use the [candidate marks](Yin_C_F0441_v1.md#statement) for color \(d\).
The second preparation allows a retained graph with the same cut and upper count properties and a deterministic threshold \(u_n\) such that
\[
             \mathbb P(\varepsilon<u_n)\le n^{-4},\qquad
                   |d_{il}-\sigma_d d_{li}|\le C u_n                  \tag{3}
\]
on all retained directed increments.
The new sets, \(G,\mathcal E\) and a set of \(n-o(n)\) available sites in \(O'\setminus A\) can be fixed before exposing the retained marks inside the available set.
We use the original probability law there.
The value of \(\varepsilon\) is a test of a realized member.
It may use the whole sample.

<a id="test"></a>
### Prescribed values on groups of columns

Here is the observation conclusion and its order of choices.
Use \(g_0=n/(\log n)^6\).
Choose a fixed site loss \(0<\eta<1\) before a sufficiently large number \(h\) of directions.
After \(h\) one may prescribe any fixed upper bounds on the number \(p\ge h\) of axes and on the number \(k\) of source sites.
The assertion uses deterministic stages tending to infinity, as specified below.
At each stage allow **all** the following pairs of lists on the original ordinary sites \(O\).
Take \(X,Y\) with \(r\) columns for each of \(p\) axes, norm at most \(e^{10g_0}\) and minimum stretch at least \(e^{-10g_0}\) separately.
Use source sets in \(O\setminus A_0\) of union \(J\) with at most \(k\) sites in the union.
Assume
\[
   N_{O,O} X,\quad (N_{O,O})^{\mathsf T}Y
       \quad\text{have columns respectively in}\quad
        \mathcal J_0\otimes\mathbb C^q,\quad
          \overline{\mathcal J_0}\otimes\mathbb C^q
\]
modulo the coordinates of \(J\).
Take the first \(r\) rows at site \(i\) of each group of \(r\) columns and extend linearly in the \(p\) axes with argument \(y\in\mathbb C^p\).
Call the results \(F_i(y),G_i(y)\), two \(r\)-square matrices, with \(G_i\) denoting observations and \(G\) denoting the channel change.

First, if \(\zeta=\min(1,\varepsilon)>0\), on **every** common subspace of the axes of dimension at least \(h\), off fewer than \(\eta n\) available sites we may prescribe the two outputs independently at cost
\[
              F_i(y)=H_1,\qquad G_i(y)=H_2,\qquad
            \|y\|\le e^{o(n)}(\|H_1\|+\|H_2\|)/\zeta .                \tag{4}
\]
Here and below the exceptions may depend on the pair of lists and the subspace.
They are common to all targets on this subspace.

The same (4) holds in the one-column version with just one column per axis and \(r\)-by-one targets.
Equivalently the two observations stacked vertically on an orthonormal basis of the subspace have minimum row stretch at least \(\zeta e^{-o(n)}\).
For (4) alone one can use all of \(O\) in the site count.

For the stronger conclusion return to \(r\) columns per axis, require \(J\) to consist of available sites and assume also the following common force hypotheses.
The coordinate space on \(J\) has projection norm at most \(1/2\) onto \(\mathcal E\).
On \(O'\) take the outputs of the restricted lists by \(N_{O',O'}\) and \(\tau (N_{O',O'})^{\mathsf T}\), respectively, modulo \(\mathcal E\).
Up to errors of norm at most \(\varepsilon e^{20g_0}\) the two outputs are supported on \(J\), with arbitrary central components on a subset \(J_c\subseteq J\), and the **same** force matrix on \(J\setminus J_c\) of minimum stretch at least \(e^{-20g_0}\) on the \(rp\) coefficient columns.

Then at every scale including \(\varepsilon=0\) the cost in (4) can be replaced by
\[
       e^{o(n)}\left(\|H_1\|+\|H_2\|+\frac{\|H_1-H_2\|}{\zeta}\right).    \tag{5}
\]
At zero require \(H_1=H_2\) and omit the quotient.
In particular the [equal and scaled separate prescriptions](Yin_C_F0585_v1.md#statement) have cost \(e^{o(n)}\) without any lower bound on positive \(\varepsilon\).

For clarity fix \(\eta\) once, arbitrarily small, and a countable exhaustion by regular patches.
One can choose \(h\) at each stage, allow the indicated subsequent choices of bounds and then take deterministic stage starts sufficiently late.
At stage \(j\) use the chosen \(h=h_j,\ p\le p_j,\ k\le k_j\), with \(k_j\le\log n\).
The conclusions (4)–(5) are simultaneous almost surely outside base area tending to zero, with deterministic logarithmic losses \(o(n)\).
All finite constants and size requirements specified after the widths at the original sites may be included in the stage starts.
This includes the original force and polynomial tests at the resulting fixed choices and the probability bounds for trials at those fixed choices.
The second preparation is made **after** these stages are specified.
It needs fixed enlarged widths, degrees and site fractions, independent of \(j\).
There is a [choice of trial sites](#sites) satisfying the joint source projection bound without a rate on the dimension of \(\mathcal E\).
The result supplies prescriptions for a [planar comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It does not itself control the last logarithms of an inverse.

<a id="argument"></a>
## Comparing the two lists at one point

First work before the gauge of (1).
At a fixed regular evaluation use the [pointwise packet theorem](Yin_C_F0583_v1.md#statement) for both \(b=r\) and \(b=1\) in its notation.
Use a site loss \(\eta/4\) for the packet hypothesis, giving a fixed positive fraction \(\eta/(256qr^3)\) of large site blocks there.
Fix \(a_0>0\) and an arbitrarily small output tolerance \(\delta>0\).
Use the [site comparison](Yin_C_F0584_v1.md#statement) at exponent \(a_0\), this last fraction and tolerance \(\delta\), and take its required input tolerance as the output tolerance of the packet theorem.
Use the deterministic list bound \(B_n=e^{20g_0}\).
This fixes a sufficient width before the number of sources.
Almost surely eventually, if on at least \(\eta n/4\) sites a unit row on the two \(qb\)-by-\(h\) packet observations has output of norm at most \(\theta\le e^{-a_0n}\), then there are invertible channel matrices \(R_1,G_1\) of norms and inverse norms at most \(e^{\delta n}\) such that, **after** the fixed gauge,
\[
 \begin{split}
   \max_{j\ge1}\|K_jR_1-G_1K_j\| &\le e^{\delta n}\theta,\\
   \nu_{e^{\delta n}\theta}\big(F+I_n\otimes(G_1^{-1}K_0R_1-K_0)\big)
                                      &\le\delta n,\qquad
                  F=M-\tau M^{\mathsf T}.                              \tag{6}
 \end{split}
\]
Use decreasing singular count \(\nu_u\) above \(u\) as there.
The hypothesis at this step uses packet lists for the original equations, with no \(G\) yet.

Transport the original sites by keeping the same sets of indices and conjugating the matrices by the deterministic diagonal unitary \(D_n\) of the gauge.
The initial exterior tests use arbitrary stacked inputs, site restrictions and their norms, hence hold after this conjugation, also with the conjugated inputs.
The original site exposure is unchanged.
The ordinary column ranges transform by \(D_n\) and their conjugates by \(D_n^{-1}\).
In the two packet lists multiply the solutions sitewise by \(D_n,D_n^{-1}\), respectively.
The stacked observations at a site are multiplied on the left by a unitary, so existence of the small row is unchanged.
Thus the implication uses the transported coordinates and the same transformed \(M\) as in (6).
The original estimates requiring a fresh product can use the transformed entries directly with this exposure.

<a id="schedule"></a>
## Choosing all widths before the second preparation

At stage \(j\) use the first \(j\) compact patches, exponent \(a_0=1/j\), and tolerance \(\delta_j=(j+1)^{-3}\).
For each width form the set of points of infinitely many failures of the implication to (6), taking the union over **fixed** integer source bounds and the finite set of sheets.
The input lists can be arbitrary on the ordinary sites under the packet hypotheses.
Use [measurable finite tests](../audits/literature/Cos00/readme.md#ordered-real-field) with Borel sheets and site choices.
For both choices of copy count take the union of the two sets.
These unions decrease with width since one can restrict a list and a failing row test to fewer packets.
At each regular point their intersection has probability zero by the preceding pointwise result.
By Fubini, almost surely their areas on the indicated patches tend to zero.
Thus a fixed width \(h_j\ge2r^2\) can be taken so that, except with probability at most \(2^{-j}\), these areas are below \(1/(2j)\) on each patch.
One may increase the widths.
For each subsequent fixed bound \(k_j\), this bounds the limsup of the areas of failure at individual sizes with that bound, by the reverse Fatou inequality on sets of finite area.

Now choose all the fixed counts following \(h_j\).
Choose the deterministic stage start sufficiently late that, except for another probability at most \(2^{-j}\), all subsequent sizes have these failure areas below \(1/j\) on the indicated patches.
Use the same [stage convention](Yin_C_F0560_v1.md#schedule) for any specified finite list of original almost-sure eventual requirements and original vanishing-area tests at the fixed choices.
Impose \(k_j\le\log n\), and any prescribed finite deterministic lower size bounds at this stage, taking starts strictly increasing and tending to infinity.
In particular fixed powers and constants depending on the stage can be absorbed in any specified positive fraction of \(n\) in the logarithm by taking the starts late enough.
The first Borel–Cantelli lemma gives the area conclusions for the resulting sequence.
They use no erasure beyond \(T_0\).

Write \(j(n)\) for the stage and \(p_0\) for the dimension of the complex span of the noise coefficient entries.
Set
\[
        s_n=\lfloor\delta_{j(n)}n\rfloor,\qquad
        r_n=p_0 s_n,\qquad L_n=e^{\delta_{j(n)}n}.
\]
Thus (6) is now used at rank at most \(s_n\) and cost \(L_n\).
These deterministic sequences precede all choices for (2).

<a id="field"></a>
## Fitting the drift without an anchored column

Use the [coefficient and center construction](Yin_C_F0559_v1.md#argument) in these coordinates, with the following changes for (1) and the marked block.
Write \(K_j=\sum_{\nu=1}^{p_0}b_\nu k_{\nu j}\) in a complex basis of the noise coefficient span, and use
\[
  F=\sum_\nu b_\nu F_\nu,\quad
      F_\nu=\sum_j(W_j-\sigma_j W_j^{\mathsf T})\otimes k_{\nu j},
  \qquad e_*=\min_{H_\nu}\max_\nu s_{r_n+1}^\downarrow(F_\nu+I_n\otimes H_\nu).
\]
Here \(H_\nu\) are constant \(q\)-square matrices.
Let \(u_n\) be the lower \(n^{-4}\)-quantile of \(e_*\).
The proof comparing successful choices on a matching uses disjoint row and column endpoints, so the arbitrary constants still disappear.
Complete the reverse coefficient blocks by transpose with sign \(-\tau\).
On a marked edge a change in \(F\) is \((d_{il}-\sigma_d d_{li})K_d\) in its upper block.
Use any fixed regular evaluation at which \(K_d\ne0\) in the [thinning proof](Yin_C_F0545_v1.md#centers).
This gives (3) with \(e_*\) in place of \(\varepsilon\), and the same retained cut and count assertions.
On every retained pair both candidates pass the fixed-center test, so the failure endpoint set is fixed without reading the remaining marks.

Use the same [real shifts](Yin_C_F0559_v1.md#shifts) \(d_j\) on negative colors, taking \(d_j=0\) on positive colors.
The real compression argument uses only Hermitian symmetry of the inputs.
For
\[
   \Phi(d)_\nu=\sum_j(1-\sigma_j)d_j k_{\nu j},\qquad
   D_1=K_0+\sum_j d_j K_j,\qquad
   D_2=K_0+\sum_j\sigma_j d_j K_j,\qquad
   \phi=D_1-D_2=\sum_\nu b_\nu\Phi(d)_\nu
\]
we have \(D_1^{\mathsf T}=\tau D_2\).
The shifts use only independent diagonal data and deterministic specifications, tend to zero and satisfy
\[
       \|H_\nu+\Phi(d)_\nu\|\le C n e_*,\qquad
 \|\pi_{\mathcal E^\perp}(F_\nu-I_n\otimes\Phi(d)_\nu)_{O',O'}\|
                                    \le C n e_*                         \tag{7}
\]
at a minimizer and on the good tests.
Indeed the fixed centers with the indicated transpose sign have the identical norm and rank bounds in that proof.
The small singular measure of the original defect there follows from (1) and diagonal truncation.
The second ordinary preparation for (7) uses the enlarged space built there from independent left singular vectors, the coordinate translations on the failed endpoints and both column ranges from \(T\).
The deterministic interval may be enlarged sufficiently slowly to include \(A_0\), and \(T\) includes \(T_0\), since \(T_0\) uses only the diagonals and edges touching \(A_0\).

Use the [rational system](Yin_C_F0559_v1.md#system), now selecting a square subsystem of
\[
  K_jG^{\mathsf T}=G K_j\quad(1\le j\le g),\qquad
                  D_1 G^{\mathsf T}=G D_2,\qquad
                                         \operatorname{Tr}G=q .        \tag{8}
\]
At zero shifts the homogeneous differences have only the zero solution by the [intertwining lemma](Yin_C_F0424_v1.md#pairs).
First keep a basis of all noise equations over the field, then the trace constraint, then complete by drift equations.
The trace is independent because identity solves the noise equations.
This order guarantees the exact noise equations for every small shift.
As there, solve by Cramer's rule with fallback to identity if singular over the field or if the result is noninvertible there.
The fallback is unnecessary for sufficiently large sizes.
Use \(h_*\) equal to the largest numerical coefficient modulus in a fixed complex basis for the remaining equation errors after multiplying by the subsystem determinant, and put
\[
                             \varepsilon=e_*+h_* .
\]
This choice is level-independent.
The asserted degree, convergence and bounded denominator properties follow from the fixed formulas and the nonzero determinant at zero shifts off finitely many base points.
Since \(G K_d=K_dG^{\mathsf T}\), the matrix \(G\) preserves the active subspace.
Also \(G^{-1}K_d\) has its last columns zero and satisfies the original coefficient transpose sign, so it has the same zero rows and rank.
This proves the assertion on \(B\).
On compact regular patches we have
\[
     (N-\tau N^{\mathsf T})G^{\mathsf T}
          = G^{-1} M G^{\mathsf T}-\tau M^{\mathsf T}
          = F-I_n\otimes\phi+I_n\otimes O(h_*).
\]
Here the noise terms use the exact equations and the drift uses the second group in (8) up to \(O(h_*)\).
Now (7) gives (2) and \(\varepsilon\ge e_*\) gives (3).

<a id="independent"></a>
## Independent prescriptions on the larger ordinary set

For any fixed \(\xi>0\), almost surely outside vanishing base area there is no fit (6) at tolerance \(L_n\) and rank \(s_n\) with
\[
             \varepsilon>0,\qquad 0<\theta\le \zeta e^{-\xi n}.
                                                                         \tag{9}
\]
Use the [two evaluation arguments](Yin_C_F0559_v1.md#area).
For clarity, if such fits existed along a subsequence on sets of area bounded below on one regular sheet, put \(\theta_0=\zeta e^{-\xi n}\).
At \(p_0\) evaluations of the set with uniformly bounded inverse basis matrix, fit the constant matrices by inversion and sum the rank approximations.
This gives \(e_*\le C L_n\theta_0\) since \(r_n=p_0 s_n\).
By (7) the difference \(F-I_n\otimes\phi\) has rank \(o(n)\) up to norm \(C n e_*\), now on the **full** sites by the definition of \(e_*\).
Subtract its approximation from the last equation of (6) on this same set.
Multiplicity \(n\) of each channel singular value gives
\[
       \|G_1^{-1}K_0 R_1-K_0+\phi\|\le\theta_0 e^{o(n)} .
\]
Consequently \(D_1 R_1-G_1D_2=O(\theta_0 e^{o(n)})\), using also the noise equations.

Divide both matrices by \(\operatorname{Tr}(G_1+R_1)/(2q)\), at cost at most \(e^{o(n)}\).
Indeed after first dividing by their maximum norm, the trace expression is bounded away from zero.
Otherwise take a converging subsequence of points in the compact patch and of the normalized matrices.
Their limit has maximum norm one and intertwines the limiting strict tuple with itself since the shifts vanish.
The two matrices are then the same nonzero scalar identity, a contradiction.
The inverse norm bounds give the stated total cost.
The swapped transposes of the normalized pair satisfy the same approximate systems by the two signs.
Averaging with this pair gives a trial matrix for (8) with exact trace and errors \(O(\theta_0 e^{o(n)})\).
The selected square subsystem has bounded inverse, so the exact solution \(G\) has all errors at most \(\theta_0 e^{o(n)}\).
Evaluation on the set a second time for the cleared equations gives \(h_*\le\theta_0 e^{o(n)}\).
Thus \(\varepsilon\le\theta_0 e^{o(n)}\), impossible by (9).
This proves the exclusion, allowing deterministic losses tending to zero by a separate slow schedule of positive \(\xi\)'s **after** the choice of \(r_n\).
In using (6), require also \(\xi\ge2/j(n)\), which preserves this convention.

On a common subspace of dimension at least \(h_j\), take \(h_j\) orthonormal directions.
Apply the implication to (6) to the positive differences on these directions, with the original list \(X\) and with \(G^{-\mathsf T}Y\) on the other side.
Indeed \(M_{O,O} X=G N_{O,O}X\), and \((M_{O,O})^{\mathsf T}G^{-\mathsf T}Y=(N_{O,O})^{\mathsf T}Y\).
Both correction ranges are stable under channel maps.
The orthonormal combinations act on the \(p\) axes, keeping the \(b\) copies, so the minimum stretches and upper bounds are within the specified \(B_n\) tests after the bounded change.
The site rows in (4) are restrictions to the active coordinates after applying identity and \(G^{\mathsf T}\), respectively, with uniformly bounded right inverses.
A unit row testing the two observations therefore gives a row of norm bounded below on the original packet lists.
After normalization the change of threshold costs a bounded factor.

If the minimum row stretch were at most \(\zeta e^{-2\xi n}\) at \(\eta n/4\) or more sites, with \(\varepsilon>0\), these tests would give (6) at a positive threshold allowed in (9).
Thus, by the right inverse on the selected subspace, (4) holds with cost \(e^{2\xi n}/\zeta\) and fewer than \(\eta n/4\) exceptions.
The simultaneous implication allows the chosen subspace to depend on the entire sample and the evaluation.
Taking the indicated stages in \(\xi\) proves (4).

<a id="common"></a>
## Correcting an approximate common prescription

Use just \(2r^2\) orthonormal directions in the prescribed subspace for the first approximation, keeping the entire subspace for the correction by (4).
Restrict the two lists on these directions to \(O'\).
In particular the enlarged polynomial tests will use widths at most \(4r^3\) and degrees at most \(2r^2\), independently of \(h_j,p_j,k_j\).
Use site loss below \(\eta/4\) for each required uniform polynomial test.
At one point a single width and degree and a single testing polynomial suffice for the common prescription.
The exception count on that test is simultaneous for the matrix units to be lifted.

Here is the force argument on the restricted lists.
The projection off \(\mathcal E\) has minimum stretch at least \(1/2\) on the joint source axes.
Apply it after \(N_{O',O'}\), invert this source inclusion on its range and extend the inverse by zero on the orthogonal complement.
Discard the central coordinates, and take a left inverse of the common force matrix restricted to the chosen directions.
Its minimum stretch bound is unchanged by the restriction since the change on the axes is isometric.
As \(\|N_{O',O'}\|\le C n^3\), this composition is bounded by \(e^{o(n)}\).
By (2) and the force hypotheses it sends both restricted lists to the identity on the coefficient columns up to an error \(\varepsilon e^{o(n)}\).
All constants use fixed powers of \(n\), \(e^{g_0}\) and bounds on the given patch.
The outputs off the sources under \(N_{O',O'}\) have distance at most \(\varepsilon e^{o(n)}\) to the restricted space \(\mathcal E\).

If \(\varepsilon=0\), an isometry of the joint span satisfies the enlarged polynomial test since all its residuals vanish modulo the indicated space off the sources.
Multiplying by \(G\) restores the original equation and preserves \(\mathcal E\).
The common left inverse just constructed gives the full formal prescriptions on the coefficient columns, by composing with any list of \(r\) row functionals.
The [exact common prescription](Yin_C_F0576_v1.md#argument) in these isometry coordinates then gives equal targets at cost \(e^{o(n)}\).
Only the positive columns are used.

Take any fixed \(\xi'>0\).
For \(0<\varepsilon<e^{-2\xi'n}\) use precision \(\beta=\varepsilon e^{\xi'n}\) and exponent \(\xi'/10\) in the [regularized difference estimate](Yin_C_F0580_v1.md#statement).
On the \(2r^2\) directions take the two positive lists as the entire affine lists with constants zero.
The preceding left inverse and force error give its prescription (2), and we retain the singular values of the combined coefficient matrix above \(e^{-2\xi'n/10}\beta\).
For the retained isometry the output error off the sources modulo \(\mathcal E\) is at most
\[
           \varepsilon e^{o(n)}/(e^{-2\xi'n/10}\beta)
                                                  \le e^{-\xi'n/2} .
\]
It meets the enlarged polynomial hypothesis also after restoring \(M\).
The discarded norm meets (1) of that estimate.
Thus unit targets \(H_1=H_2\) can be attained up to an error \(e^{o(n)}\beta\) at cost \(e^{o(n)}\).
Apply (4) on the **original common subspace** to correct both errors exactly, at cost at most \(e^{\xi'n+o(n)}\).
This is possible since the observations of each positive difference at a site of \(O'\) are unchanged by restricting the input lists to \(O'\).

For \(\varepsilon\ge e^{-2\xi'n}\) use (4) directly at cost \(e^{2\xi'n+o(n)}\).
The total site loss is below \(\eta\).
All uses of the enlarged test have fixed dimensions and the same fractions.
Let \(\xi'\downarrow0\) sufficiently slowly, or test each rational \(\xi'>0\) in turn, to obtain the subexponential cost for exact common values.
For arbitrary pairs first prescribe \((H_1,H_1)\), then add \((0,H_2-H_1)\) using (4) when \(\zeta>0\).
This proves (5) with uniform deterministic loss bounds.
All finite prescriptions can use minimum norm solutions and Borel choices of orthonormal directions.

<a id="sites"></a>
## The second erasure and the choice of a trial

The correction in (4) uses the original ordinary sites.
The smaller \(O'\) is used only for the enlarged tests and the common force construction.
Take all the original stage starts late enough that the prescribed upper bound \(k_n=k_{j(n)}\ge1\) on all sites used by a primary cube, including all its leaves and any extra sources, is at most \(\log n\).
The [enlarged recurrence and polynomial proof](Yin_C_F0545_v1.md#visibility) allow this many sources outside the enlarged initial interval.
Indeed in the [recurrence](Yin_C_F0502_v1.md#spread) the first range sees none of those source rows and the second range adds them to the erasure.
Take the switching index between the two ranges larger than \(k_n\), possible in the subsequent fixed-fraction choices.
The Gram minimization and the cross-row proof already permit arbitrary additional sources in an initial erasure of size \(o(n)\).
The erasures are enumerated there.
The enlarged tests can therefore be imposed at the stated fixed widths, degrees and fractions after selecting the original stages.

For (5) we need the projection bound on the actual primary sources.
The bound need not hold on every set of size \(k_n\).
Write \(\mathcal E=\mathcal D\otimes\mathbb C^q\) and \(P=\pi_{\mathcal D}\) on \(O'\).
Remove from the [original available set](Yin_C_F0523_v1.md#statement) all sites outside \(O'\), all sites in the new initial interval, and all sites with \(P_{ii}>1/64\).
This loses \(o(n)\) sites by trace.
All these choices are available before drawing the remaining marks because the endpoints failing the center test are known from nonretained data.
On the other sites join \(i\ne l\) if \(|P_{il}|>1/(64 k_n)\).
There are at most \((64 k_n)^2\) neighbors at each vertex by the squared row norm.
Color this graph greedily in site order with at most \(1+(64 k_n)^2\) colors.
Take the changed leaves in **one** color class, avoiding the neighbors of the at most three fixed primary and auxiliary sites.
Then the compression of \(P\) to their union with the primary sites has norm below \(1/4\) by the absolute row sums.
Indeed interactions within the three sites are at most \(1/64\) by the diagonal bound, and the sum of all other terms per row is at most \(1/64\).
This gives projection norm at most \(1/2\) on their axes, as required in (5).

Use the [nonprincipal trial](Yin_C_F0579_v1.md#trial) with this smaller available set.
In the [choice of centers](Yin_C_F0572_v1.md#cube) impose also the upper bound \((\log n)^2\) on the marked degree, losing only \(o(n)\) further centers by the total ordered count.
Its lower bound is still a fixed positive multiple of \(b_n\).
In the [one-row cube](Yin_C_F0442_v1.md#proof) after the other two stars are fixed, use this row.
At each stage \(k_n\) is bounded by the fixed total source count for that stage, before the large size limit.
After losing at most \(3(64 k_n)^2\) marked positions to the neighbor exclusions, some class has enough designated positions for **all** groups of the cube, since \(b_n\to\infty\).
Require the first ordered positions used by the cube to be designated and to belong to one and the same such class.
There is an acceptable tuple on the degree event, so the same lower bound by a fixed power of \((\log n)^{-1}\) applies.
Fix that class also, by finite selection, before the [box argument](Yin_C_F0442_v1.md#box).
One can still use the full alphabet of the uniform injection with the class restriction inside the success indicator.
Thus even two changed leaves that never occur together at a corner meet the projection bound.
The same polynomial probability argument applies with a spare fixed power of \(n\).
More precisely, with initial conditional mass \(n^{-B_1}\) and \(m_1\) axes one may use packet length \(k'>4\cdot 2^{m_1}(B_1+6)\).
After the tuple choice costing \(n^3\), fixing the two auxiliary stars by averaging and the class restriction just proved, the retained probability is at least \(n^{-B_1-4}\).
Taking the ordered tail and prescribed parts for the successive packets costs at most another power of \(n\), since the counts are fixed at this stage.
The box lower bound is then at least \(n^{-(B_1+5)2^{m_1}}\).
The collision bound \(m_1n^{-k'/2}\) is negligible, leaving the common exterior probability at least \(n^{-(B_1+6)2^{m_1}}\).
The preliminary nonprincipal deletion can use the original ordinary tests alone, as in its statement.
This construction uses neither \(k_n\dim\mathcal E=o(n)\) nor a rate for the size of the second erasure.

One may add further source sites in disjoint positions up to the total count \(k_n\) by excluding neighbors of all the already chosen sites and the chosen sites themselves.
This removes \(O(k_n^3)=o(n)\) positions and preserves the same absolute row-sum bound.
No further exposure is needed for these exclusions.
An additional finite choice from such positions after seeing a member, for example of \(k_2\) extra sites, must be charged against the exterior probability if those positions are to be fixed in the remaining experiment.

Finally, on disjoint groups of common axes suppose at most \(M_*\) further axes can be deleted in a comparison.
With \(2(M_*+1)\) groups each leaving at least \(h\) directions after the common restrictions, fewer than \(2\eta n\) sites fail the prescription on at least half the groups, by summing the separate counts.
At every remaining site a passing group survives any such deletion.
This allows the deletion count to be selected after \(h\), with no corresponding decrease in the initial \(\eta\).

## Current assessment

[Selected decision](#decision-prescriptions-reviewed)

## Assessment history

### Decision prescriptions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:21 |
| status | open |
| reason | The pointwise numerical comparisons have a proposed common field scale. Truncating only a bounded part of the list and then correcting at that scale gives exact common values at subexponential cost. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed preparation](#statement) | Both signs, all levels and stages, marks and the prescriptions (4) and (5) with their hypotheses, including the choice of trial sites. |
| argument | [Pointwise packet comparison](#argument) | Whole argument beginning with the site maps and the gauge transport. |
| support | [Prescriptions](#test) | Quantifiers and norms for the two types of lists and sources. |
| support | [Schedule](#schedule) | Width before sources, pointwise tests and area at the original sites. |
| support | [Field change](#field) | Arbitrary marked rank, exact noise equations and one numerical tolerance. |
| support | [Two independent targets](#independent) | Common algebraic scale and the lower singular test at all positive scales. |
| support | [Equal targets](#common) | Force test, truncation, correction and the zero case. |
| support | [Sites](#sites) | Logarithmically many sources, cube selection, projection bound and disjoint groups. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization and independence. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and the channel tuple. |
| dependency | [site gauge](Yin_C_F0584_v1.md#phase) | The deterministic phase choice and signed distance after conjugation. |
| dependency | [original ordinary preparation](Yin_C_F0502_v1.md#ordinary) | Initial exposure, column ranges and site sets. |
| dependency | [enlarged recurrence and polynomial proof](Yin_C_F0545_v1.md#visibility) | Enlarged recurrence and polynomial visibility. |
| dependency | [candidate marks](Yin_C_F0441_v1.md#statement) | Increments and count assertions. |
| dependency | [equal and scaled separate prescriptions](Yin_C_F0585_v1.md#statement) | The weighted linear prescriptions to be supplied. |
| support | [planar comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A only. |
| dependency | [pointwise packet theorem](Yin_C_F0583_v1.md#statement) | Pointwise packet relation with one or several copies. |
| dependency | [site comparison](Yin_C_F0584_v1.md#statement) | From arbitrary site multipliers to the channel comparison. |
| dependency | [measurable finite tests](../audits/literature/Cos00/readme.md#ordered-real-field) | Finite measurable tests. |
| dependency | [stage convention](Yin_C_F0560_v1.md#schedule) | Stage starts and limsup area estimates. |
| dependency | [coefficient and center construction](Yin_C_F0559_v1.md#argument) | Matching argument with constant shifts and the numerical minimization. |
| dependency | [thinning proof](Yin_C_F0545_v1.md#centers) | Candidate thinning on the retained pairs. |
| dependency | [real shifts](Yin_C_F0559_v1.md#shifts) | Real fitted shifts, second site choice and independent numerical bounds. |
| dependency | [rational system](Yin_C_F0559_v1.md#system) | Clearing a bounded-degree system and measuring its errors. |
| dependency | [intertwining lemma](Yin_C_F0424_v1.md#pairs) | Scalarity of channel pairs at zero shifts. |
| dependency | [two evaluation arguments](Yin_C_F0559_v1.md#area) | Two finite-basis interpolations over a positive-area set. |
| dependency | [exact common prescription](Yin_C_F0576_v1.md#argument) | Common formal prescriptions on the full joint span. |
| dependency | [regularized difference estimate](Yin_C_F0580_v1.md#statement) | Approximate targets via a bounded-width singular truncation. |
| dependency | [recurrence](Yin_C_F0502_v1.md#spread) | Original recurrence for the larger source count. |
| dependency | [original available set](Yin_C_F0523_v1.md#statement) | Original choice and exposure of sites. |
| dependency | [nonprincipal trial](Yin_C_F0579_v1.md#trial) | Trial with two auxiliary stars. |
| dependency | [choice of centers](Yin_C_F0572_v1.md#cube) | Designation and original degree requirements. |
| dependency | [one-row cube](Yin_C_F0442_v1.md#proof) | Ordering and restricting one row before the exterior marks. |
| dependency | [box argument](Yin_C_F0442_v1.md#box) | Product bound, injections and packet collisions. |

### Decision prescriptions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:30 |
| status | proved |
| reason | The trace-normalized channel change preserves every noise equation, and the larger list corrects the error in the bounded-width common prescription. Independent review confirms the order of the two preparations, the loss and rank choices and the source restrictions in the trial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed preparation](#statement) | Both signs, all levels and stages, marks and the prescriptions (4) and (5) with their hypotheses, including the choice of trial sites. |
| argument | [Pointwise packet comparison](#argument) | Whole argument beginning with the site maps and the gauge transport. |
| support | [Prescriptions](#test) | Quantifiers and norms for the two types of lists and sources. |
| support | [Schedule](#schedule) | Width before sources, pointwise tests and area at the original sites. |
| support | [Field change](#field) | Arbitrary marked rank, exact noise equations and one numerical tolerance. |
| support | [Two independent targets](#independent) | Common algebraic scale and the lower singular test at all positive scales. |
| support | [Equal targets](#common) | Force test, truncation, correction and the zero case. |
| support | [Sites](#sites) | Logarithmically many sources, cube selection, projection bound and disjoint groups. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization and independence. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion and the channel tuple. |
| dependency | [site gauge](Yin_C_F0584_v1.md#phase) | The deterministic phase choice and signed distance after conjugation. |
| dependency | [original ordinary preparation](Yin_C_F0502_v1.md#ordinary) | Initial exposure, column ranges and site sets. |
| dependency | [enlarged recurrence and polynomial proof](Yin_C_F0545_v1.md#visibility) | Enlarged recurrence and polynomial visibility. |
| dependency | [candidate marks](Yin_C_F0441_v1.md#statement) | Increments and count assertions. |
| dependency | [equal and scaled separate prescriptions](Yin_C_F0585_v1.md#statement) | The weighted linear prescriptions to be supplied. |
| support | [planar comparison](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Axis A only. |
| dependency | [pointwise packet theorem](Yin_C_F0583_v1.md#statement) | Pointwise packet relation with one or several copies. |
| dependency | [site comparison](Yin_C_F0584_v1.md#statement) | From arbitrary site multipliers to the channel comparison. |
| dependency | [measurable finite tests](../audits/literature/Cos00/readme.md#ordered-real-field) | Finite measurable tests. |
| dependency | [stage convention](Yin_C_F0560_v1.md#schedule) | Stage starts and limsup area estimates. |
| dependency | [coefficient and center construction](Yin_C_F0559_v1.md#argument) | Matching argument with constant shifts and the numerical minimization. |
| dependency | [thinning proof](Yin_C_F0545_v1.md#centers) | Candidate thinning on the retained pairs. |
| dependency | [real shifts](Yin_C_F0559_v1.md#shifts) | Real fitted shifts, second site choice and independent numerical bounds. |
| dependency | [rational system](Yin_C_F0559_v1.md#system) | Clearing a bounded-degree system and measuring its errors. |
| dependency | [intertwining lemma](Yin_C_F0424_v1.md#pairs) | Scalarity of channel pairs at zero shifts. |
| dependency | [two evaluation arguments](Yin_C_F0559_v1.md#area) | Two finite-basis interpolations over a positive-area set. |
| dependency | [exact common prescription](Yin_C_F0576_v1.md#argument) | Common formal prescriptions on the full joint span. |
| dependency | [regularized difference estimate](Yin_C_F0580_v1.md#statement) | Approximate targets via a bounded-width singular truncation. |
| dependency | [recurrence](Yin_C_F0502_v1.md#spread) | Original recurrence for the larger source count. |
| dependency | [original available set](Yin_C_F0523_v1.md#statement) | Original choice and exposure of sites. |
| dependency | [nonprincipal trial](Yin_C_F0579_v1.md#trial) | Trial with two auxiliary stars. |
| dependency | [choice of centers](Yin_C_F0572_v1.md#cube) | Designation and original degree requirements. |
| dependency | [one-row cube](Yin_C_F0442_v1.md#proof) | Ordering and restricting one row before the exterior marks. |
| dependency | [box argument](Yin_C_F0442_v1.md#box) | Product bound, injections and packet collisions. |
| review | [Independent review](../audits/reviews/Yin_R_F0589_v1.md#finding) | Independent review of the signed field preparation and the exact common values at every numerical scale. |
