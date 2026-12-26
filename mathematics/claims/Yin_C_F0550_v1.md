---
author: Yin
---

# Almost-sure comparison with one skew noise and a level-independent auxiliary block

<a id="statement"></a>
## A strict block with a scalar Schur equation

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
Let
\[
           M=I_n\otimes A_0+\sum_j W_j\otimes A_j
\]
be a [strictly expanding block](Yin_C_F0424_v1.md#statement) with \(q\) channels over a fixed finite extension of \(\mathbb C(z)\).
After fixed invertible algebraic left and right channel operations, suppose the following holds, writing \(M\) for the normalized block.

* One coefficient is \(A_d=e_1e_1^{\mathsf T}\), and the zero-diagonal part \(X\) of \(W_d\) has \(X^{\mathsf T}=-X\) almost surely.
  A prescribed deterministic diagonal unitary gauge on sites, common to all the inputs at each size, is allowed.
* In the split into first channels and remaining channels write
\[
                   M=\begin{pmatrix}X+G&B\\ C&H\end{pmatrix}.           \tag{1}
\]
  The lower right coefficient blocks are independent of \(z\), so \(H\) is level-independent.
  This includes the empty auxiliary block.
  There is no sign condition on any other input or on \(G,B,C,H\).

Then almost surely on the sizes where \(M\) is invertible over the field there are real \(c_n\) common to the disks and sheets such that
\[
                   n^{-1}\log|\det M|-c_n
                                     \longrightarrow q\,l(M(s))        \tag{2}
\]
in all finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
Use the normalized free log determinant and free standard semicirculars.
The same conclusion holds for the original block by [multiplicativity](Yin_C_F0394_v1.md#proof).
Thus such a block contributes no oscillation to the [affine Brown criterion](Yin_C_F0510_v1.md#statement).
This does not require invertibility of any auxiliary evaluation and gives no conclusion about eventual invertibility of the full block.
It addresses a class of the [unmodified array question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

The proof uses the [two pivot estimates](Yin_C_F0546_v1.md#plan) on **first coordinates only** and then compares the restricted inverse to a full projection.
This permits the two scalar equations to differ by an arbitrary matrix independent of the marked noise.
No passage from small numerical rank on the first coordinates to small numerical rank of the full transpose defect will be used.

<a id="argument"></a>
## Equations on the first coordinates

Work in the specified gauge.
Take the Moore–Penrose inverse \(J=H^\dagger\).
It is a constant matrix on the sheets at each size.
The auxiliary coefficient tuple has no shrunk subspace by the [one-coordinate deletion argument](Yin_C_F0548_v1.md#argument).
Therefore the nullity of \(H\) is \(o(n)\) almost surely, and \(J\) has tight singular laws in the sense of (1) of the [scalar observation theorem](Yin_C_F0549_v1.md#statement).
Indeed the [weak singular limit](Yin_C_F0397_v1.md#weak) has no atom at zero by [free affine finiteness](Yin_C_F0385_v17.md#statement).
The singular laws of the coefficient matrices of \(G,B,C\) in any fixed basis of their level functions are tight as well, using the individual input laws and diagonal truncation.
Here and below for each fixed tolerance one may split each matrix into a bounded part and a part of rank at most that tolerance times \(n\), eventually almost surely.
Finite sums and products preserve this property, by expanding a sum or telescoping a product against the bounded parts.
Consequently, in a fixed complex basis of the span of the level functions, write
\[
           D=G-BJC=\sum_{\nu=1}^a b_\nu D_\nu,\qquad
                  D+D^{\mathsf T}=\sum_\nu b_\nu E_\nu .              \tag{3}
\]
All coefficient matrices have tight singular laws.
One can include the constant function in taking the span.
All this data is independent of \(X\) within each size, since \(W_d\) appears elsewhere only through its diagonal.

Use the [ordinary sites and auxiliary change](Yin_C_F0524_v1.md#statement), calling the reserved interval \(A_0'\), the omitted sites \(T_0\), the ordinary sites \(O=T_0^c\) and the ordinary Schur complement \(L\).
Thus the change is a deterministic multiple of the identity on the omitted principal block only.
If \(Lv\) equals \(a_0\) in the first channels and zero elsewhere, extend the ordinary vector \(v\) and \(a_0\) by zero.
Then \(Mv\) equals this force modulo
\[
               (\mathbb C^q)^{T_0}+M(\mathbb C^q)^{T_0}.              \tag{4}
\]
This follows from the actual formula for the correction, even with the principal change.
The same statement holds for \(L^{\mathsf T},M^{\mathsf T}\).
For \(v=(f,h)\), \(Mv=(r_1,r_2)\), the identity
\[
            h=J(r_2-C f)+(I-JH)h
\]
gives
\[
               (X+D) f=r_1-BJr_2-B(I-JH)h .                           \tag{5}
\]
Use \(J^{\mathsf T}\) for the transpose.
In particular the first-channel force is unchanged.
The contribution to \(r_1-BJr_2\) of an omitted first input column is the corresponding column of \(X+D\), while that of an omitted auxiliary input column is a column of \(B(I-JH)\).

Here are explicit output spaces sufficient for (5).
For a site set \(U\supseteq T_0\) include
\[
    \mathcal S_U=\mathbb C^U+X\mathbb C^U+
           \sum_\nu (D_\nu\mathbb C^U+D_\nu^{\mathsf T}\mathbb C^U)
                   +\mathcal L_U+\mathcal N .                          \tag{6}
\]
In \(\mathcal L_U\) include the images of auxiliary axes at sites of \(U\) under every coefficient matrix of \(BJ\) and \(C^{\mathsf T}J^{\mathsf T}\).
These are the additional translation matrices of the scalar observation theorem, splitting each into its \(q-1\) site matrices.
Use in \(\mathcal N\) the images of \(\ker H,\ker H^{\mathsf T}\) under the coefficients of \(B,C^{\mathsf T}\), respectively.
Take exactly these spans.
Thus \(\dim\mathcal S_U\le c(|U|+\dim\ker H)\) for a fixed \(c\).
We have
\[
        (X+D) f-a_0\in\mathcal S_{T_0},\qquad
        (-X+D^{\mathsf T})\tilde f-\tilde a_0\in\mathcal S_{T_0}        \tag{7}
\]
for the corresponding two ordinary solutions.
The sign in the second identity uses \(X^{\mathsf T}=-X\).
The same formulas hold modulo \(\mathcal S_U\) on replacing \(f,\tilde f\) by their restrictions off \(U\) extended by zero.
They also hold with the forces restricted in that way.
No growing inverse norm has been used to compare residuals.

<a id="threshold"></a>
## The coefficient scale and two different erasures

Take a sufficiently slow deterministic sequence \(\eta_n\downarrow0\) as detailed below.
Use
\[
        l_n=\lfloor\eta_n n\rfloor,\quad k_n=4a(l_n+1),\qquad
              \epsilon=\max_\nu s_{k_n+1}^\downarrow(E_\nu) .           \tag{8}
\]
Singular values are in decreasing order with zero padding.
Let \(\mathcal E\) be the sum of \(\mathcal N\) and the top \(k_n\) left singular spaces of the \(E_\nu\), with measurable choices at ties.
It has dimension \(o(n)\) almost surely and is independent of \(X\).
On compact regular patches we have
\[
                      \|\pi_{\mathcal E^\perp}(D+D^{\mathsf T})\|
                                                  \le C\epsilon.        \tag{9}
\]
There is also a lower bound off vanishing area, on all sheets,
\[
                     s_{3(l_n+1)}^\downarrow(D+D^{\mathsf T})
                                             \ge e^{-b^2}\epsilon ,
                                      \qquad b=\log n .                 \tag{10}
\]
For \(\epsilon=0\) this is automatic.
If the exceptional area were bounded below by a fixed positive number along a subsequence, on some one branch of a fixed compact chart one could select \(a\) exceptional evaluations with uniformly bounded inverse evaluation matrix for the \(b_\nu\).
Indeed the measure where a unit linear combination is smaller than \(\delta\) in modulus tends uniformly to zero as \(\delta\downarrow0\), by compactness of the coefficients and nonvanishing as a germ on the branch by the [field realization](Yin_C_F0423_v1.md#curve).
Choose the rows successively by testing a unit vector annihilated by those already chosen.
This bounds the determinant away from zero and all entries are bounded.
Inverting, the \(a\) approximations to \(D+D^{\mathsf T}\), each of rank below \(3(l_n+1)\), would give approximations to all \(E_\nu\) of rank at most \(k_n\) with norm error \(O(e^{-b^2}\epsilon)\), contrary to (8).
This argument is uniform in the numerical coefficients and extends by a finite covering to every such patch.

First use the [joint observation and proportionality theorem](Yin_C_F0547_v1.md#wedge) for first-channel pairs from (7), with width four, degree two and fraction \(\eta_n\).
For this test use the **original** sites \(T_0\).
The second larger erasure below need not be small compared with \(\eta_n n\).
At a fixed fraction \(\eta\) use the theorem's allowance \(\delta>0\) with list exponent 4, before choosing a norm bound.
At each point take bounded parts of \(D,-D^{\mathsf T}\), discarding matrices of rank at most \(\min(\delta,\eta)n/10\) each.
On the size and coefficient tests this is possible with a sufficiently large fixed norm bound.
Include both discarded ranges, (6) at \(T_0\) and a bounded set of source axes in the output space of that theorem.
Its dimension is at most \(\delta n\) eventually.
Use the negative of the second equation of (7) for the common noise.
For each prescribed \(T_0\) and source set this is admissible, conditioning on the independent data and entries of \(X\) meeting \(T_0\), and we enumerate all such sets.
There is no selection of the bounded parts using interior entries of \(X\).
By (10) the singular value of the difference of the two bounded parts at index \(l_n+1\) is at least \(e^{-b^2}\epsilon\) when the stage fraction is \(\eta=\eta_n\), since the lost rank is below \(2(l_n+1)\).

In particular, at pointwise regular pivots of the [central cube](Yin_C_F0546_v1.md#first) on the original ordinary operator, let \(F,G'\) be the first channels of its two pairs of columns, at the base and on any one positive axis, extended by zero on \(T_0\).
Each pair has minimum stretch after any erasure of at most \(\eta_n n\) sites at least \(e^{-b^3}/(3\sqrt2 n^5)\).
This is exactly the [force and visibility calculation](Yin_C_F0548_v1.md#relative), using only the actual force on the changed leaves and the original ordinary tests.
Thus for all but \(2\eta_n n\) sites
\[
              |F_{i1}G'_{i2}-F_{i2}G'_{i1}|
                                        \ge e^{-4b^3}\epsilon           \tag{11}
\]
when \(\epsilon>0\), by (5) of the joint observation theorem.
Also, regardless of \(\epsilon\), if the wedge is at most \(\beta\) at \(2\eta_n n\) or more sites, then off some set of at most \(\eta_n n\) sites
\[
                            \|G'-c F\|\le e^{2b^3}\beta                 \tag{12}
\]
for some scalar \(c\), by (4) there.
For (12) one may use any \(0\le\beta\le1\).
Here and below the inequality on a count with noninteger right side specifies the usual integer comparison.

Choose the sequence of fractions so that these conclusions hold almost surely off area tending to zero on every compact regular region.
More explicitly, for each fixed fraction use the rank allowances above for the actual \(T_0\) and the kernel, with a countable increasing list of norm bounds for the bounded parts.
At almost every fixed point the first allowable bound is eventually within a fixed finite prefix almost surely, by tightness.
For each fixed bound the joint observation estimate applies on the dimensional and norm tests with exponentially small failure.
Its fixed constants are absorbed by the relaxed factors in (11) and (12) for all sufficiently large sizes.
Use Fubini, dominated convergence for the exceptional areas and then [deterministic stages](Yin_C_F0548_v1.md#sites), requiring the tail probabilities of exceeding the fixed stage tolerances to be summable, on an increasing finite exhaustion with increasing fixed bounds on the number of sources.
In this schedule the rank and room tests for \(T_0\) involve its original choice only.
The joint estimate is for all solution pairs of the indicated bounded systems.
It has no dependence on the later choice of the deterministic principal change.
Equation (10) is uniform and does not require the schedule.
All choices use the original single-size data with deterministic specifications, and success of the tests can be imposed as a Borel part of a failure event.

Now apply the [scalar observation theorem](Yin_C_F0549_v1.md#statement) with initial sites \(T_0\), reserved interval \(A_0'\), independent space \(\mathcal E\) and coefficient matrices \(D_\nu,D_\nu^{\mathsf T}\) and the additional translations in (6).
It gives \(T\supseteq T_0\) of size \(o(n)\), and a reserved interval \(A\supseteq A_0'\) of size \(o(n)\).
Write \(I=T^c\).
We use its linear visibility on \(I\) for the two operators in (7), with output space \(\mathcal S_T+\mathcal E\), also allowing the stated bounded sources off \(A\).
All scalar vectors on \(I\) can be extended by zero to the full site set.
This assertion is for arbitrary bounded coefficients in the fixed basis on the chosen chart.
We still use the original ordinary estimates on \(O\).
In particular neither \(L\) nor the principal block in its definition is changed by enlarging to \(T\).
The original \(T_0\) was chosen using diagonals and edges touching \(A_0'\), so given the independent data it satisfies the required exposure hypothesis.

<a id="pivots"></a>
## Pivot estimates using just the first channel

We prove there are level-independent spaces of dimension \(o(n)\) on \(I\) with complementary projections \(P\) such that, writing \(E:\mathbb C^I\to(\mathbb C^q)^O\) for the first-channel coordinate embedding,
\[
           n^{-1}\log K_*(P E^{\mathsf T} L^{-1} E P^{\mathsf T})
                                           \longrightarrow0             \tag{13}
\]
in area on regular compact regions on all sheets, on sizes where both inverses in the Schur construction exist over the field.
Here \(K_*\) uses a skew pairing and a directional principal determinant of order two, as in the [numerical comparison](Yin_C_F0544_v1.md#statement).
For now use any prescribed deterministic principal change as above.
The following are the detailed changes to the pivot argument, to keep the smaller observation space throughout.

Use the [grid, heights and initial full projections](Yin_C_F0546_v1.md#argument) of that argument with the original \(L\).
In particular \(t=v_1-v_0,\ u=(v_2-v_1)^+\), \(v_j\) is the log height of the bordered minors of order \(q|O|-j\) on the enlarged disk, and \(g_0=n/b^6,\ w=n^{1-1/1000}\).
Use \(P_0\) on \(I\) projecting off the first-channel restrictions of the two removed full spaces there.
The full one-sided estimates pass to these smaller outputs by restriction, since \(P_0 E^{\mathsf T}\) kills the removed spaces.
Outside the gap
\[
                               t\ge 2u+100\alpha n                     \tag{14}
\]
the same two-sided norm estimate gives the desired bound up to \(200\alpha n+o(n)\) for any fixed \(\alpha>0\).

On (14) keep the original regularity tests for a pivot \(j\) on the leading paired singular vectors of \(L\).
Use only pivots in \(V_0\cap I\setminus A\), with \(V_0\) as in the [ordinary tests](Yin_C_F0523_v1.md#statement).
Write
\[
   B_s=E^{\mathsf T} L^{-1} E,\quad
   Z_s=E^{\mathsf T}(e^{-v_1}\det H_0)\operatorname{adj}(L)E,\quad
   \beta_j=(Z_s)_{jj},\quad
   d_*=\max(0,t+\log\|Z_s-Z_s^{\mathsf T}\|_{D^+}),\quad
   a_*=\log^+(\epsilon e^t),
\]
with \(H_0\) the changed principal block on \(T_0\), distinct from the auxiliary \(H\).
Use \(\log0=-\infty\) before taking positive parts.
The \(D^+\) subscript denotes the supremum on the same larger disk as in the grid proof.
Use the restricted pivot variables
\[
   \lambda=(B_s)_{jj},\quad x=B_s e_j/\lambda,\quad
   y'=B_s^{\mathsf T} e_j/\lambda,\quad R=B_s-\lambda x(y')^{\mathsf T}.
\]
Thus these are the first channels on \(I\) of the [full pivot decomposition](Yin_C_F0546_v1.md#pivots), including the submatrix of the padded deleted inverse for \(R\).
The identity follows by taking the same single coordinate deletion in the full matrix.
No inverse of \(B_s\) is needed.

At the specified point \(z_*\) the pivot bounds there now give
\[
 \begin{split}
   &e^{-3w}\le|\beta_j|\le1,\qquad
    |\lambda|=e^{t+o(n)},\quad \|x\|+\|y'\|\le e^{o(n)},\qquad
                                  \|R\|\le e^{u+o(n)},\\
   &\|x-y'\|\le e^{-t+d_*+o(n)},\qquad
                  \|P_0 R\|+\|P_0 R^{\mathsf T}\|\le e^{o(n)} .        \tag{15}
 \end{split}
\]
All bounds except the difference bound follow from the full estimates by restriction.
For the difference use the \(j\)-th column of the restricted skew adjugate divided by \(\beta_j\).
Use the additional tests there for that skew adjugate and the three restricted norms involving \(P_0\), in particular
\[
       \Gamma_j=\|\beta_j(R+R^{\mathsf T})P_0^{\mathsf T}\|_{D^+},
                     \qquad s_*=\min(t,t+\log\Gamma_j).
\]
Their bordered expressions still have degree \(O(n)\) because the compression matrices are constant on the disk and on the level domain at this size.
The [integrated oscillation estimate](Yin_C_F0500_v1.md#oscillation), averaged over pivots as in the full proof, gives the same area bounds.
Use the same pivot cofactor lower bound off small relative area of the inner disk.
The rank-two estimate is purely numerical, so for projections off at least the initial spaces giving
\(\|Px\|+\|P y'\|\le e^{-m+o(n)}\) it gives
\[
       K_*(P B_s P^{\mathsf T})
                    \le e^{o(n)}(1+e^{d_*-m}+e^{s_*-2m}) .             \tag{16}
\]
When \(m=t/2\) use the projected norm bound instead.
The bounds on the restricted pivot columns pass to and from bounds on the restrictions of the two leading full singular vectors at cost \(e^{o(n)}\) and additive error \(e^{-t+u+o(n)}\) by the full gap estimate, without assuming these restrictions are unit vectors.

Use the [two improved thresholds](Yin_C_F0548_v1.md#thresholds), as follows.
Take \(m_1=\min(t/2,d_*)\) if \(d_*\ge\max(u,a_*)+10\alpha n\).
Otherwise take \(m_1=\min(t/2,a_*)\) if \(a_*\ge u+10\alpha n\), and \(m_1=u\) in the remaining case.
The last case uses the initial projections at the final comparison points.
If \(m_1<t/2\), then \(h_*=\max(d_*,a_*)\le m_1+20\alpha n\).
For a pivot meeting the extra tests require the second improvement only when
\[
                     s_*>2m_1+80\alpha n,\qquad m_2=s_*/2.              \tag{17}
\]
Then \(s_*-h_*>m_2+20\alpha n,\ t-h_*>m_2+20\alpha n\), and \(u+h_*<t-60\alpha n\).
Each required improvement targets accuracy \(e^{-m_i+2\alpha n}\) for the restricted leading vectors.

<a id="first"></a>
## The first restricted improvement

Use the [disk failure experiment](Yin_C_F0546_v1.md#selection) with these two targets, testing the projected restrictions of the original leading vectors.
Use the first-channel restrictions on \(I\) of the original common recovery axes, and rational additional spaces on \(I\) of dimension at most \(n^{1/5}\) per test and disk.
As there, require the original height fraction \(1-b^{-60}\), and test each improvement on original good points of relative area at least \(1-1/b\).
Only the specified point needs the tests (10)–(12) and the additional pivot regularities.
The linear visibility (3) of the scalar observation theorem holds simultaneously across the chart.
The second test asks for some passing pivot either not needing (17) or giving its improvement.

Impose the original ordinary and additional scalar tests as part of the event before conditioning.
Given the other colors, all diagonal data, the edges of \(X\) meeting \(A\cup T\), and the [candidate data](Yin_C_F0441_v1.md#statement) for \(X\) elsewhere, the retained marks within \(V_0\cap I\setminus A\) have exactly their original independent laws after exposing all remaining marks outside this set.
Indeed the second erasure is specified by entries meeting \(A\), the first by even less of \(X\), and \(V_0\) is specified using the original exposed data.
Only the changing color is needed in this conditional product.
The correction in \(L\) is frozen.
Each changing edge has opposite increments because \(X\) is skew.
The set for mark selection still has \(n-o(n)\) sites and retains the required fixed cut counts.
One may impose a deterministic small bound on the excluded fraction in the failure event.
All the graphs, packet choices and products in the conditional experiment therefore apply unchanged, using this set in place of \(V_0\).
The enlarged scalar observation and joint tests may use the data being varied.
Their role is to restrict the event, not to change the product law.

For the first two cases requiring a new estimate, the [central cube selection](Yin_C_F0442_v1.md#statement) gives a regular pivot \(j\), with 100 positive axes, and a base of minimum \(t\), in an exterior event of polynomial probability as in the first pivot proof.
Every changing leaf lies in \(I\setminus A\).
Use the full normalized pivot columns and their increments for the two pairs in (11)–(12).
The restricted versions are \(x^0,x^p\) and \((y')^0,(y')^p\).
In the case \(a_*\ge u+10\alpha n\) selected for the second formula for \(m_1\), (11) gives
\[
                 |x_i^0(y')_i^p-(y')_i^0 x_i^p|
                                            \ge e^{-t+m_1-o(n)}       \tag{18}
\]
off \(o(n)\) sites in \(I\) on each axis.

In the first case, \(d_*\ge\max(u,a_*)+10\alpha n\).
At \(z_*\),
\[
                            \|x^0-(y')^0\|=e^{-t+d_*+o(n)} .            \tag{19}
\]
Indeed the restricted skew norm of \(B_s\) is \(e^{d_*+o(n)}\) by the extra norm test and the two heights.
The skew part of \(R\) is bounded by \(2e^{u+o(n)}\).
Use the rank-one term for the lower bound and (15) for the upper.
Suppose at least \(2\eta_n n\) sites in \(I\) had the wedge below
\[
                               \beta=e^{-t+d_*-g_0}.
\]
Here \(\beta\le1\) eventually since \(\|Z_s\|_{D^+}\le qn\).
By (12) one has \(\|(y')^0-c x^0\|\le e^{2b^3}\beta\) off at most \(\eta_n n\) sites in \(I\).
The scalar \(c\) has modulus at most \(e^{O(b^4)}\), by the first pair minimum stretch and the actual pivot norms at \(z_*\).
For \(v=(y')^0-c x^0\) on \(I\) the central coordinate is \(1-c\).
Consequently
\[
              \|v\|\ge\|x^0-(y')^0\|/(1+\|x^0\|).
\]
Here the sharper bound \(\|x^0\|\le C e^{2b^4}\) holds by the original leading coordinates at \(z_*\), as in the [joint pivot calculation](Yin_C_F0546_v1.md#first).
Moreover in (19) the lower bound can use \(e^{-t+d_*-O(w+b^4)}\), since the extra norm loss and both height errors are at most \(w\) apiece.
Thus \(\|v\|\ge e^{-t+d_*-O(w+b^4)}\).

By the pivot equation and (7), the residual of \((X+D)v\) modulo \(\mathcal S_T+\mathcal E+\mathbb C^{\{j\}}\) is bounded by \(C\epsilon\|(y')^0\|\), using (9) on the transposed column.
After normalization this is below \(e^{-b^4}\).
The scalar observation theorem with source \(j\notin A\) then gives modulus above \(e^{-b^3}\|v\|\) at all but a fixed small fraction of sites, contradicting (12) since \(w+b^4=o(g_0)\).
This proves (18) in this case too, without a common full-channel isometry for the two orientations.

The [ordered matching proof](Yin_C_F0546_v1.md#matching) uses precisely (18) at the exterior centers, \(m_1\le t/2\), the unchanged full-cofactor bounds and the ordering by \(t\).
The response equations at those centers use only the retained first coordinates because the changing rows and columns are supported there.
Hence the two restricted wedge bounds on the larger disk hold with right side \(e^{-m_1+\alpha n/2}\) off at most twelve positive axes for each permitted comparison.
Subtract the two alternatives and retain one common positive axis on at least half the supplied marks as in that proof.
Use the [original two-column recovery](Yin_C_F0523_v1.md#recovery) on the full columns, with threshold \(m_1-\alpha n\), including their ordinary force tests.
The distinguished marks and the entire common pool only use the retained rows, so every observed wedge is unchanged.
The resulting projections on both full orientations give the required restricted projections by taking their first-channel restrictions on \(I\).
The dimension cost and area errors are unchanged.

<a id="second"></a>
## The second restricted improvement

The [pointwise pivot transport](Yin_C_F0546_v1.md#second) is a calculation with \(B_s\) in place of the ordinary inverse.
We justify the hypotheses at this restriction, since the deleted inverse in that calculation need not itself be invertible after restriction.

Use the same direct ordered alternatives with score \(t-d_*\) at regular centers, with both restrictions now defined on \(I\) fixed across the alternatives.
Choose a passing pivot \(j\) in the base and let \(a_0=P_0^{\mathsf T}e\) attain the column bound
\[
           \|\beta_j(R+R^{\mathsf T})a_0\|(z_*)
                                   \ge e^{-w}\Gamma_j/\sqrt{q|O|}.
\]
In each packet at \(i\) the row difference \(w_i^{\mathsf T}\) and column difference \(v_i\) satisfy \(v_i=-w_i\) and are supported on \(I\).
The padded deleted inverse at \(i\) is common in the full equations.
Its restriction is exactly \(R_i=B_s-B_s e_i e_i^{\mathsf T} B_s/(B_s)_{ii}\) in site coordinates.
Solving those equations before restriction gives the differences \(-R_i v_i,-R_i^{\mathsf T}w_i\) of the restricted normalized pivot columns of the alternatives.
All the quantities entering the skew differences are therefore measured by the restricted height \(d_*\).

At the sampled points of the [annulus argument](Yin_C_F0492_v1.md#statement) the base and alternative pivot cofactor lower bounds have the same probabilities as before.
The restricted normalized column norms are bounded there by the full scaled cofactors divided by their pivot.
Only a lower bound is used on \(|\lambda|\) there, and both \((B_s)_{ii}/\lambda\) and its inverse are bounded by \(e^{o(n)}\) by the cofactor ratios.
Thus (20) of the pivot transport holds with these restricted variables.
The bounds on \(R a_0,R^{\mathsf T}a_0\) follow from the two extra suprema in (15) and the sampled pivot lower bound.
With
\[
                    U_i=I-x e_i^{\mathsf T}/x_i,\qquad
                    V_i=I-y'e_i^{\mathsf T}/y'_i ,
\]
where the identity acts on the retained coordinates, one has
\[
       R_i=U_i R V_i^{\mathsf T}
                    -(U_i R e_i)(e_i^{\mathsf T}R V_i^{\mathsf T})/(B_s)_{ii}.
\]
The two identities on the \(j\)-th axis in (21) there are likewise consequences of (6) there for the restricted matrix.
These use the pivot decompositions, not inversion on the remaining coordinates.
Use precisely the contraction with \(a_0-e_j x^{\mathsf T}a_0\) in that proof.
Since \(u+d_*<t\) by (17), the same estimates give
\[
             |w_i^{\mathsf T}U_i(R+R^{\mathsf T})a_0|
                                                \le e^{-t+h_*+o(n)} .  \tag{19a}
\]

Consider the two columns on \(I\)
\[
                     Y=\left(\beta_j x,\,
                         \beta_j(R+R^{\mathsf T})a_0/\Gamma_j\right).
\]
The wedge of the row at \(i\) with the packet combination of rows on the chosen mark is (19a) multiplied by \(\beta_j^2 x_i/\Gamma_j\) up to sign.
Thus the [transfer to the larger observation disk](Yin_C_F0546_v1.md#second-recovery) gives the bound \(e^{-s_*+h_*+o(n)}\) on \(D_1\) for each mark.
Dividing by its distinguished weight costs at most \(3n\).
The two columns have norm at most \(e^{O(w)}\) on \(D^+\) by the scaled cofactors and choice of supremum.
Their minimum stretch on \(D\) exceeds \(e^{-g_0/4}\) outside relative area \(O((w+\log n)/g_0)\), since the second vanishes at \(j\), its norm has the required pointwise lower bound at \(z_*\) by our column choice, and the scaled pivot is large there.
This is the submean argument in that transfer.

We check their residuals for the linear visibility needed in the [wedge recovery proof](Yin_C_F0523_v1.md#wedge).
The first is the restriction of the original full scaled pivot column, so its scalar equation (7) holds with a source at \(j\).
In the padded deleted equations the full outputs at all other coordinates are exactly the embedded first-channel vector \(E a_0\), for both the original and the transpose.
Apply (7) separately, with the possible extra central coordinate.
Writing \(A_s=X+D\) on the full \(n\) sites, we have
\[
             A_s R a_0\equiv a_0,\qquad
             A_s^{\mathsf T} R^{\mathsf T} a_0\equiv a_0
                          \pmod{\mathcal S_T+\mathbb C^{\{j\}}}
\]
by zero extension.
Subtracting the second equality from the first gives
\[
          A_s(R+R^{\mathsf T})a_0\equiv
                     (D+D^{\mathsf T})R^{\mathsf T}a_0
                          \pmod{\mathcal S_T+\mathbb C^{\{j\}}}.
\]
Modulo the further space \(\mathcal E\) the scaled residual is therefore bounded by
\[
          C\epsilon\|\beta_j R^{\mathsf T}a_0\|/\Gamma_j
                                                   \le e^{-s_*+a_*+o(n)}
\]
by (9) and the extra norm bounds.
After orthonormalizing \(Y\) the loss is at most \(e^{g_0/4}\), so (17) gives residual below \(e^{-b^4}\).
The source \(j\) is outside the reserved interval \(A\).
The scalar observation theorem thus gives the ordinary linear visibility on every unit combination after orthonormalization, exactly at the fraction needed for the two-column wedge test.
It suffices to use this estimate for \(X+D\).

More explicitly, extend the observed rows by zero outside \(I\) and take the perpendicular two-entry vector at each center as in that proof.
The lower bound on minimum stretch gives the required visibility above \(e^{-g_0/2}\) off the fixed fraction for each functional.
Use the [all-coordinate test](Yin_C_F0522_v1.md#statement) at threshold \(m_2-\alpha n\), with the original menus of packet differences prescribed before the marks.
On each resulting family the first column on at least a fixed positive fraction of leaves lies within \(e^{-m_2+\alpha n+10g_0}\) of the fixed low-dimensional space there.
All these leaves are in \(I\).
The first column is the observation of the full scaled pivot column with original unprojected residual at most \(e^{-t}\).
Use (2) of the [original recovery estimate](Yin_C_F0523_v1.md#statement) on this full column and restrict the resulting space to \(I\).
Thus the cost is at most \(n^{3/20}\) additional dimensions and the error at most \(e^{-m_2+\alpha n+12g_0}\), with the same relative area loss \(O(n^{-\rho}+(w+\log n)/g_0)\) for some \(\rho>0\).
No recovery of a full vector from the second column has been assumed.
After dividing by the pivot, the transposed restricted column follows since \(\|x-y'\|\le e^{-t+d_*+o(n)}\) where the pivot lower bound holds.
The leading restricted vectors then satisfy the second improvement with slack.

For both improvements the conditional selection losses are the same as in the [disk experiment](Yin_C_F0546_v1.md#selection).
In particular, after intersection with the stated tests each failure at the specified point has probability at most \(n^{-6}\) for large \(n\), since a larger probability leaves the indicated product event and the recovered columns contradict its failure requirement.
The fixed data in the conditional experiment need no regularity of their own under the conditional law.
Use the [area summation](Yin_C_F0546_v1.md#finish), with the additional scalar tests costing only vanishing area.
On (14), when \(m_1<t/2\), (16) gives a logarithmic loss at most \(84\alpha n+o(n)\) since \(d_*-m_1\le20\alpha n\) and either \(s_*-2m_1\le80\alpha n\) or \(s_*-2m_2=0\).
For \(m_1=t/2\) use the norm bound.
Sum additional dimensions over the \(O(n^{1/100})\) disks, count the common axes and initial spaces once per chart and decrease the fixed tolerances by countable stages.
This proves (13).

Use the [strengthened principal approximation](Yin_C_F0546_v1.md#finish) to make the difference between the original and changed ordinary inverse restrictions at most one also in the second exterior power, off vanishing area.
All scalar tests above were independent of the particular deterministic principal change as hypotheses on the original data or held for that change by the original grid and projection proofs.
The approximation holds after restriction and projection as well.
Hence (13) holds for the first-channel restriction of the actual full inverse, using a level-independent space \(V_s\subset\mathbb C^n\) of dimension \(o(n)\) which includes the axes at \(T\).
Writing \(P_s\) for its complementary projection, we have
\[
                 n^{-1}\log K_*(P_s (M^{-1})_{11}P_s^{\mathsf T})
                                                   \longrightarrow0     \tag{20}
\]
in the same area sense.
This remains true on enlarging \(V_s\), by contraction on the tested vectors.
The subscript \(11\) now refers to the entire first-channel submatrix on \(n\) sites.

<a id="lifting"></a>
## Comparing two projected inverse norms

We return from the scalar inverse submatrix to the [full strict comparison](Yin_C_F0509_v1.md#statement).
On a path with the preceding conclusions enlarge \(V_s\) by the first-channel components of both initial full spaces needed in that comparison, taking a conjugate for the second space, and include all its omitted axes in the first channel.
We will use full spaces of the form \(V_f,\overline{V_f}\), with
\[
             V_f=V_s\oplus V_a,\qquad P_f=\pi_{V_f^\perp}.
\]
Start \(V_a\) with the remaining components of the same initial spaces and omitted axes, with the same conjugation convention.
Thus the two full spaces will meet all the required inclusions.
They can use the entire sample and have no level dependence.

Add to \(V_a\) both auxiliary kernels and the images of \(V_s\) under every coefficient matrix of \(JC\) and \(J^{\mathsf T}B^{\mathsf T}\).
Also include the large left singular directions above \(n\) of each of these coefficient matrices and of \(J,J^{\mathsf T}\).
Their number is \(o(n)\) by tightness.
This still gives \(\dim V_f=o(n)\).
For \(M(f,h)=v\) and \(P_a=\pi_{V_a^\perp}\), the bottom equation as in (5) now gives on each compact regular patch
\[
                         \|P_a h\|\le C n(\|v\|+\|P_s f\|).             \tag{21}
\]
Indeed \(P_a\) kills the kernel, the contribution of the removed part of \(f\), and the large left singular directions of the remaining factors.
The same is true for \(M^{\mathsf T}\), with identical projections.
Let \(E_1\) be the embedding of all first coordinates, and set
\[
                N_s=P_s E_1^{\mathsf T}M^{-1}E_1 P_s^{\mathsf T},
                  \qquad N_f=P_f M^{-1}P_f^{\mathsf T}.
\]
Then \(\|N_s\|\le\|N_f\|\) by restriction.
Apply (21) in the transpose orientation to the forces \(E_1P_s^{\mathsf T}u\) for unit \(u\).
Transposing the resulting map gives
\[
             \|P_s E_1^{\mathsf T}M^{-1}P_f^{\mathsf T}\|
                                        \le(1+C n)(1+\|N_s\|).
\]
Apply (21) to \(P_f^{\mathsf T}u\) in the original equation to get
\[
                        1+\|N_f\|\le C'(1+n)^2(1+\|N_s\|).             \tag{22}
\]
In particular the normalized positive logs differ by \(o(1)\) on these patches.
The strict comparison with cutoffs one and two and the very same prescribed minor term gives \(n^{-1}\log^+s_2^\downarrow(N_f)\to0\) in area since the least active rank is one.
The same holds for \(N_s\) by restriction.

<a id="minors"></a>
## The scalar parity factor has low degree

It remains to show that \(n^{-1}\log^+\|N_s\|\) differs from a scalar by \(o(1)\) in area.
For this step alone work pathwise and approximate \(H\) in (1) by \(H+\lambda_n I\) with sufficiently small positive \(\lambda_n\to0\).
It is invertible for all sufficiently small such parameters at each size, including when \(H\) was singular.
The perturbed full inverse restricted to the first coordinates is the inverse of
\[
                    A_n=X+G-B(H+\lambda_n I)^{-1} C .
\]
It exists over the field at all sufficiently small parameters on the original invertible sizes.
This follows by continuity at any one point where the full inverse exists.
Its entries before inversion have bounded expression degree in fixed generators, precisely because the auxiliary block is constant over the level domain.

Use a level-independent unitary congruence with first \(k=\dim V_s\) columns an orthonormal basis of \(V_s\), for the matrix \(A_n\).
In these coordinates the lower inverse block represents the projected inverse in (20), up to the approximation and unitary factors.
More precisely if \(U_2\) is the complementary basis matrix, the projection gives \(U_2 (U_2^* A_n^{-1}\bar U_2)U_2^{\mathsf T}\).
Norms, singular values with zero padding, skew norms and the tested two by two determinants in maximum are unchanged by this isometric congruence.
Add a second arbitrarily small scalar on the first \(k\) diagonal positions in the congruence coordinates to make this principal block invertible over the field.
Use the empty convention if \(k=0\).
Write \(B_n\) for the resulting lower inverse block, in dimension \(d=n-k\).
Both approximations together can be taken to change the projected inverse and its second exterior power by norm at most one, off area \(1/n\) in \(|z|\le n\) on all sheets, by pointwise continuity and bounded convergence at each size, as for the principal change.
In particular
\[
          \log K_*(B_n)=o(n),\qquad \log^+s_2^\downarrow(B_n)=o(n)
\]
in area, and the positive log norm changes by \(O(1)\) there.

The coefficient matrices of \(A_n\) have tight singular laws, since \((H+\lambda_n I)^{-1}\) does by the same zero-atom argument and the singular value perturbation bound.
Consequently on each compact regular patch the matrix before inversion in the congruence coordinates is a sum of a part of norm at most \(C(1+n)\) and a part of rank \(r_n=o(n)\).
One choice valid across all patches with the same \(r_n\) is to truncate each coefficient matrix at \(n\), keeping the small second change separately.
The Schur complement \(A=B_n^{-1}\) therefore has the same decomposition with rank allowance \(k+r_n<d\) eventually and the same bounded part estimate.

Use the [signed graph ratio](Yin_C_F0422_v2.md#statement) for \(A\) with allowance \(k+r_n\) and both parities, writing it as \(\rho_n\).
The [rank-two proof](Yin_C_F0544_v1.md#argument) and its [compression step](Yin_C_F0544_v1.md#compression) give
\[
             \log K_*(B_n)
                  =\log^+\|B_n\|+\log\rho_n+o(n)                      \tag{23}
\]
in area.
Indeed when the principal block is invertible those steps use the rank allowance only in the two inequalities (5) there, which apply to this graph with the enlarged allowance.
The remaining numerical comparison is independent of it and costs a polynomial in the dimension, bounded-part norm and \(\max(1,s_2^\downarrow(B_n))\).
No bound on the height of the first inverse direction is involved.

Multiply each defining minor of \(A\) by the determinant of the size-\(k\) principal block before elimination.
Both orders in the signed sum then use bordered minors of the same congruence matrix, of order at most \(2k+r_n+1\).
Thus the two maxima in the ratio use nonzero families of degree \(O(1+k+r_n)=o(n)\), with the same multiplier canceled.
They are nonzero by invertibility and the two-parity inequality.
The [algebraic norm bound](Yin_C_F0506_v1.md#statement) gives \(\log\rho_n=b_n+o(n)\) in every finite local area norm, for real scalars \(b_n\).
Now (23), (20) and (22) imply that \(\log^+\|N_f\|/n\) differs from a scalar by \(o(1)\) in area.
The full strict comparison at index one gives (2) in area after changing the scalar, on every disk by exhaustion.
Finally the [centered exponential bound and limit argument](Yin_C_F0506_v1.md#limit) for the original determinant give (2) in all the stated norms.
No norm control of the two regularized inverses on their discarded sets is required.

## Current assessment

[Selected decision](#decision-scalar-reviewed)

## Assessment history

### Decision scalar-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:53 |
| status | open |
| reason | The proof measures the residual on one channel before lifting to a full projection. The comparison with a possibly singular auxiliary block and the two relative tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One scalar channel](#statement) | Arbitrary other colors, constant auxiliary block, no assumed auxiliary invertibility. |
| argument | [Equations](#argument) | Tightness and the two scalar output spaces. |
| support | [Coefficient scale](#threshold) | Uniform level comparison, joint observations and two erasures. |
| support | [Restricted pivots](#pivots) | Scalar compression of the cofactor estimates and thresholds. |
| support | [First improvement](#first) | Proportionality, normalized residual and the matching argument. |
| support | [Second improvement](#second) | Pivot transport on scalar coordinates, visibility, recovery and original inverse. |
| support | [Lifting](#lifting) | Enlarged projections and matching the two leading norms. |
| support | [Small minors](#minors) | Low degree despite a singular auxiliary block, the two approximations and the all-sheet limit. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original convergence problem. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Dimensions and margins of the full block. |
| dependency | [Channel changes](Yin_C_F0394_v1.md#proof) | Log determinant multiplicativity. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Role of the additive constant. |
| dependency | [One-coordinate deletion](Yin_C_F0548_v1.md#argument) | Absence of a shrunk space in the auxiliary block. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Zero-atom exclusion for the auxiliary pencil. |
| dependency | [Input limits](Yin_C_F0397_v1.md#weak) | Singular laws of the inputs and auxiliary pencil. |
| dependency | [Ordinary inverse](Yin_C_F0524_v1.md#statement) | Principal change, the first two positions and their projections. |
| dependency | [Field realization](Yin_C_F0423_v1.md#curve) | Regular evaluations and nonzero germs. |
| dependency | [Joint observation](Yin_C_F0547_v1.md#wedge) | Wedge bounds and proportionality, joint conditioning. |
| dependency | [Force and stretch](Yin_C_F0548_v1.md#relative) | Uniform lower bound on restricted pairs after erasures. |
| dependency | [Area schedule](Yin_C_F0548_v1.md#sites) | Slow deterministic choices in the given coupling. |
| dependency | [Scalar observation](Yin_C_F0549_v1.md#statement) | Extra erasure, independent translations and residual normalization. |
| dependency | [Grid](Yin_C_F0546_v1.md#argument) | Full initial spaces, tail and heights. |
| dependency | [Pivot estimates](Yin_C_F0546_v1.md#pivots) | Pointwise cofactors, one-sided bounds, rank-two calculation. |
| dependency | [Two tests](Yin_C_F0546_v1.md#plan) | Disk distance convention and measurable formulation. |
| dependency | [Improved thresholds](Yin_C_F0548_v1.md#thresholds) | Three cases for first height and the second estimate. |
| dependency | [Oscillation](Yin_C_F0500_v1.md#oscillation) | Added norms at most pivots. |
| dependency | [Conditional experiment](Yin_C_F0546_v1.md#selection) | Exponents, packet and recovery choices. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Signed increments and eligible graphs. |
| dependency | [Central cube](Yin_C_F0442_v1.md#statement) | Active edges and exterior law. |
| dependency | [Original pivot argument](Yin_C_F0546_v1.md#first) | Column sizes and lower bounds at a regular point. |
| dependency | [Scalar matching](Yin_C_F0546_v1.md#matching) | Ordered comparisons at a relative scale. |
| dependency | [Recovery](Yin_C_F0523_v1.md#recovery) | Two original columns, both orientations. |
| dependency | [Original array tests](Yin_C_F0523_v1.md#statement) | Source locations, force and first-coordinate observations. |
| dependency | [Transport](Yin_C_F0546_v1.md#second) | Contracting the pivot identities after restriction. |
| dependency | [Annulus](Yin_C_F0492_v1.md#statement) | Pairwise lower bounds and uniform transfer. |
| dependency | [Second recovery](Yin_C_F0546_v1.md#second-recovery) | Scaling the symmetric column and disk bounds. |
| dependency | [Wedge proof](Yin_C_F0523_v1.md#wedge) | Using linear visibility on the two scalar columns. |
| dependency | [All coordinates](Yin_C_F0522_v1.md#statement) | Uniformity over the tested rows and functions. |
| dependency | [Area and original inverse](Yin_C_F0546_v1.md#finish) | Conditional probabilities, dimensions, approximation including exterior squares. |
| dependency | [Strict comparison](Yin_C_F0509_v1.md#statement) | Same minor at cutoffs one and two, enlarged projections. |
| dependency | [Rank-two test](Yin_C_F0544_v1.md#statement) | Numerical determinant test and directional normalization. |
| dependency | [Graph proof](Yin_C_F0544_v1.md#argument) | Rank parameter in the signed ratio estimates. |
| dependency | [Compression](Yin_C_F0544_v1.md#compression) | No dependence on rank allowance in the remaining argument. |
| dependency | [Two-parity ratio](Yin_C_F0422_v2.md#statement) | Allowance for large singular directions beyond the marked size. |
| dependency | [Algebraic area](Yin_C_F0506_v1.md#statement) | Small degree and exponential bounds. |
| dependency | [Limit](Yin_C_F0506_v1.md#limit) | Passage to finite local norms. |

### Decision scalar-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:01 |
| status | proved |
| reason | The independent review verifies the two erasures, scalar pivot estimates, inverse lifting and parity comparison through a singular auxiliary block. The conclusion is up to a single additive constant per size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One scalar channel](#statement) | Arbitrary other colors, constant auxiliary block, no assumed auxiliary invertibility. |
| argument | [Equations](#argument) | Tightness and the two scalar output spaces. |
| support | [Coefficient scale](#threshold) | Uniform level comparison, joint observations and two erasures. |
| support | [Restricted pivots](#pivots) | Scalar compression of the cofactor estimates and thresholds. |
| support | [First improvement](#first) | Proportionality, normalized residual and the matching argument. |
| support | [Second improvement](#second) | Pivot transport on scalar coordinates, visibility, recovery and original inverse. |
| support | [Lifting](#lifting) | Enlarged projections and matching the two leading norms. |
| support | [Small minors](#minors) | Low degree despite a singular auxiliary block, the two approximations and the all-sheet limit. |
| support | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original convergence problem. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Dimensions and margins of the full block. |
| dependency | [Channel changes](Yin_C_F0394_v1.md#proof) | Log determinant multiplicativity. |
| dependency | [Affine criterion](Yin_C_F0510_v1.md#statement) | Role of the additive constant. |
| dependency | [One-coordinate deletion](Yin_C_F0548_v1.md#argument) | Absence of a shrunk space in the auxiliary block. |
| dependency | [Free finiteness](Yin_C_F0385_v17.md#statement) | Zero-atom exclusion for the auxiliary pencil. |
| dependency | [Input limits](Yin_C_F0397_v1.md#weak) | Singular laws of the inputs and auxiliary pencil. |
| dependency | [Ordinary inverse](Yin_C_F0524_v1.md#statement) | Principal change, the first two positions and their projections. |
| dependency | [Field realization](Yin_C_F0423_v1.md#curve) | Regular evaluations and nonzero germs. |
| dependency | [Joint observation](Yin_C_F0547_v1.md#wedge) | Wedge bounds and proportionality, joint conditioning. |
| dependency | [Force and stretch](Yin_C_F0548_v1.md#relative) | Uniform lower bound on restricted pairs after erasures. |
| dependency | [Area schedule](Yin_C_F0548_v1.md#sites) | Slow deterministic choices in the given coupling. |
| dependency | [Scalar observation](Yin_C_F0549_v1.md#statement) | Extra erasure, independent translations and residual normalization. |
| dependency | [Grid](Yin_C_F0546_v1.md#argument) | Full initial spaces, tail and heights. |
| dependency | [Pivot estimates](Yin_C_F0546_v1.md#pivots) | Pointwise cofactors, one-sided bounds, rank-two calculation. |
| dependency | [Two tests](Yin_C_F0546_v1.md#plan) | Disk distance convention and measurable formulation. |
| dependency | [Improved thresholds](Yin_C_F0548_v1.md#thresholds) | Three cases for first height and the second estimate. |
| dependency | [Oscillation](Yin_C_F0500_v1.md#oscillation) | Added norms at most pivots. |
| dependency | [Conditional experiment](Yin_C_F0546_v1.md#selection) | Exponents, packet and recovery choices. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Signed increments and eligible graphs. |
| dependency | [Central cube](Yin_C_F0442_v1.md#statement) | Active edges and exterior law. |
| dependency | [Original pivot argument](Yin_C_F0546_v1.md#first) | Column sizes and lower bounds at a regular point. |
| dependency | [Scalar matching](Yin_C_F0546_v1.md#matching) | Ordered comparisons at a relative scale. |
| dependency | [Recovery](Yin_C_F0523_v1.md#recovery) | Two original columns, both orientations. |
| dependency | [Original array tests](Yin_C_F0523_v1.md#statement) | Source locations, force and first-coordinate observations. |
| dependency | [Transport](Yin_C_F0546_v1.md#second) | Contracting the pivot identities after restriction. |
| dependency | [Annulus](Yin_C_F0492_v1.md#statement) | Pairwise lower bounds and uniform transfer. |
| dependency | [Second recovery](Yin_C_F0546_v1.md#second-recovery) | Scaling the symmetric column and disk bounds. |
| dependency | [Wedge proof](Yin_C_F0523_v1.md#wedge) | Using linear visibility on the two scalar columns. |
| dependency | [All coordinates](Yin_C_F0522_v1.md#statement) | Uniformity over the tested rows and functions. |
| dependency | [Area and original inverse](Yin_C_F0546_v1.md#finish) | Conditional probabilities, dimensions, approximation including exterior squares. |
| dependency | [Strict comparison](Yin_C_F0509_v1.md#statement) | Same minor at cutoffs one and two, enlarged projections. |
| dependency | [Rank-two test](Yin_C_F0544_v1.md#statement) | Numerical determinant test and directional normalization. |
| dependency | [Graph proof](Yin_C_F0544_v1.md#argument) | Rank parameter in the signed ratio estimates. |
| dependency | [Compression](Yin_C_F0544_v1.md#compression) | No dependence on rank allowance in the remaining argument. |
| dependency | [Two-parity ratio](Yin_C_F0422_v2.md#statement) | Allowance for large singular directions beyond the marked size. |
| dependency | [Algebraic area](Yin_C_F0506_v1.md#statement) | Small degree and exponential bounds. |
| dependency | [Limit](Yin_C_F0506_v1.md#limit) | Passage to finite local norms. |
| review | [Independent review](../audits/reviews/Yin_R_F0553_v1.md#finding) | Independent review of first-coordinate comparison with one skew noise and a level-independent auxiliary pencil. |
