---
author: Yin
---

# Almost-sure Brown convergence for arbitrary polynomials with one single-occurrence letter

<a id="statement"></a>
## No direction test on the single-occurrence input

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and any coupling across sizes.
For arbitrary complex scalar noncommutative polynomials \(A,B,C\) in the other letters \(y\), \(B,C\ne0\), take
\[
                            P=A(y)+B(y)x C(y).                          \tag{1}
\]
Then, with no phase, support or direction assumptions on **any** input, the empirical eigenvalue probabilities of \(P(W)\) converge almost surely through all sizes to the Brown probability of \(P(s)\) for free standard semicirculars.
The convergence is weak, on one event for all bounded continuous tests for the specified polynomial.
It includes weak convergence of the mean probabilities and almost-sure and all finite positive moment convergence of the centered potentials in every finite local \(L^v,\ v\ge1\).
The [polynomial power and ordinary potential conclusions](Yin_C_F0393_v1.md#statement) apply with their stated additional hypotheses.

Here the single occurrence means exactly the factorization (1).
For example it includes \(x Q(y)\) for any nonzero polynomial \(Q\).
In an expanded sum \(\sum_i B_i x C_i\), the separate words having just one \(x\) each does not imply the factorization.
No assertion about a polynomial \(A(y)\) alone follows by dropping \(B x C\).

More generally the [top coefficient theorem](Yin_C_F0551_v1.md#criterion) and its [square expressions](Yin_C_F0551_v1.md#statement) hold **without any extra assumption on \(x_1\)**.
Keep the positive lower phase energy condition on \(x_2,\ldots,x_r\) if present, the respective algebraic hypotheses and the input model.
This includes the original exact, nonzero projective, normalized GUE perturbation and Taylor conclusions, all event conventions, centered moments and the scalar criterion for ordinary potentials.
In particular for \(r=m=1\) the rational version of (1) with the prescribed realizations needs only injective free denominators and the stated common substitution hypothesis for \(B,C\) and those denominators.
Free injectivity of \(B,C\) as well is sufficient.

<a id="strict"></a>
## Strict comparison behind the result

In the [strict scalar-channel theorem](Yin_C_F0550_v1.md#statement), remove the skew assumption on the noise with coefficient \(e_1 e_1^{\mathsf T}\), and allow the [determinant property](Yin_C_F0551_v1.md#argument) on the auxiliary tuple in place of level independence.
Thus at every sufficiently large generic substitution size the auxiliary determinant must be nonzero and proportional over the field to a complex polynomial in the substituted entries.
An empty auxiliary block qualifies.
Then almost surely on sizes where the full strict block \(M\) of order \(q\) in channels is invertible over the fixed algebraic extension of \(\mathbb C(z)\), for real constants \(c_n\) common to all disks and sheets,
\[
                 n^{-1}\log|\det M|-c_n\longrightarrow q\,l(M(s))     \tag{2}
\]
in all finite local \(L^v,\ v\ge1\), in planar area with maximum absolute error over the sheets.
The free log determinant uses the normalized channel trace.
The constant may depend on the sample.
The assertion is for the [planar and operator questions](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It gives no eventual invertibility or prescribed-point logarithmic assertion.

<a id="argument"></a>
## Reducing to a nearly skew law

Let \(e_n\) be the [minimum phase energy](Yin_C_F0526_v1.md#statement) of the marked letter, in the normalized units there.
On deterministic subsequences with \(\liminf e_n>0\), (2) follows from the [positive energy proof](Yin_C_F0526_v1.md#strict).
It suffices to prove (2) on every deterministic subsequence with \(e_n\to0\).
Indeed the constants in (2) may always be taken as the mean of the difference before centering on the unit disk on one measurable sheet.
If the conclusion fails with positive probability, fix an integer disk and norm order and a rational positive tolerance witnessing infinitely many failures on invertible sizes with positive probability.
Almost surely there are only finitely many of them at \(e_n\ge1/j\) for each fixed positive integer \(j\).
Consequently on the chosen event there are arbitrarily late failures at \(e_n<1/j\) for every \(j\).
Take successive deterministic finite intervals on which the probability of missing such a failure on this event is at most \(2^{-j}\), by continuity of probability.
Keeping just the sizes of each interval with \(e_n<1/j\) contradicts the small-energy conclusion by summation.
This is the [subsequence argument](Yin_C_F0546_v1.md#finish) and uses no independence across sizes.

On the latter deterministic subsequence conjugate all inputs by a deterministic diagonal unitary whose square is a minimizing phase matrix.
Then the marked zero-diagonal part \(X_0\) satisfies \(n^{-1}\mathbb E\|X_0+X_0^{\mathsf T}\|_{\rm HS}^2\to0\).
This follows by multiplying the symmetric sum on both sides by the diagonal unitaries in the norm identity.
Use the further deterministic gauge \(D_n\) whose square is the [fitted diagonal](Yin_C_F0554_v1.md#argument) of this law.
Write \(X=D_n X_0 D_n^{-1}\) and use the same second conjugation on the other letters.
Both conjugations preserve the input assumptions and the full determinant.
Apply the [many-column implication](Yin_C_F0556_v2.md#statement) in its **conjugated** convention throughout.
Thus the scalar phase appearing in its conclusion multiplies the identity in the new coordinates.
No assertion of exact skewness of \(X\) is used.

<a id="equations"></a>
## Scalar columns, their scale and the order of the tests

Normalize the marked coefficient and put the auxiliary tuple into the [triangular form with constant diagonal tuples](Yin_C_F0551_v1.md#triangular).
The left and right channel changes preserve (2) by the same multiplicativity as in the strict scalar-channel theorem.
Use the [elimination and output spaces](Yin_C_F0550_v1.md#argument), including the triangular inverse formula and both residual spaces in the triangular version.
In particular the auxiliary matrix \(H\) need not be invertible.
Use the original ordinary operator with the principal change, written \(L\) on \(O=T_0^c\).
Use \(A_0'\) for the original reserved interval.
Both \(A_0'\) and \(T_0\) are independent of the spectral level, and the original size, exposure, force, tail and projection conclusions apply.

The two systems on first coordinates now read
\[
    U=X+D,\quad D=\sum_{\nu=1}^p b_\nu D_\nu,\quad V=-U^{\mathsf T},
    \qquad U f-a_0,\quad U^{\mathsf T}\tilde f-\tilde a_0
                                                        \in\mathcal S_{T_0}.       \tag{3}
\]
Here \(a_0,\tilde a_0\) are the original first-channel forces, and \(f,\tilde f\) are extended by zero as in (7) of the elimination.
Include \(b_1=1\) in the complex basis of level functions.
All \(D_\nu\) have tight singular laws almost surely and are specified independently of \(X\) from the other inputs and the diagonals.
In (6) of that elimination include \(\bar X\mathbb C^{T_0}\) as well as \(X\mathbb C^{T_0}\), since \(X^{\mathsf T}=\bar X\).
This is the only change in deriving (3) by the two substitutions.
For any prescribed \(T_0\), the resulting \(\mathcal S_{T_0}\) depends only on independent data and entries of \(X\) meeting \(T_0\), of dimension bounded by a fixed multiple of \(|T_0|\) plus \(o(n)\) independent dimensions almost surely.
All original and transposed auxiliary errors lie in these prescribed spaces by (4) of the triangular extension.

Use the [general complex preparation](Yin_C_F0555_v1.md#statement) with
\[
             F_\nu=D_\nu+D_\nu^{\mathsf T}
                                 +\mathbf1_{\nu=1}(X+X^{\mathsf T}),\qquad
             l_n=\lfloor\delta_n n\rfloor,\quad k_n=4p(l_n+1),\qquad
             \epsilon=\max_\nu s_{k_n+1}^\downarrow(F_\nu)              \tag{4}
\]
for a sufficiently slowly decreasing deterministic fraction \(\delta_n\to0\) chosen below.
Include all independent auxiliary translations and the small independent residual spaces from (3).
Use \(A\supseteq A_0'\), \(T\supseteq T_0\), \(I=T^c\) and \(\mathcal W\) from that preparation.
In particular (3) still holds modulo \(\mathcal W\) after restricting the scalar columns to \(I\) and extending by zero.
On compact regular patches, for \(v\) supported on \(I\),
\[
                \operatorname{dist}((U+U^{\mathsf T})v,\mathcal W)
                                                 \le C n\epsilon\|v\|. \tag{5}
\]
Linear visibility in (3) of that preparation holds for unit scalar columns on \(I\) with residual at most \(e^{-b^4}\) modulo this space and the indicated source sites off \(A\), with \(b=\log n\).
Also off area tending to zero on every such patch we have
\[
                 s_{3(l_n+1)}^\downarrow(U+U^{\mathsf T})
                                                   \ge e^{-b^2}\epsilon             \tag{6}
\]
by the [finite evaluation argument](Yin_C_F0550_v1.md#threshold).
Indeed if this fails at positive area, invert the evaluation matrix on \(p\) well-separated rows of the fixed basis from that area.
The \(p\) approximations of rank below \(3(l_n+1)\) give approximants of rank at most \(k_n\) to each coefficient with errors \(O(e^{-b^2}\epsilon)\), contrary to (4) for \(\epsilon>0\).
This proof uses no independence of the coefficient matrices.

<a id="thresholds"></a>
## Which responses a failure must suppress

Use the [original grid and initial projections](Yin_C_F0546_v1.md#argument) for \(L\) and the [restricted pivots](Yin_C_F0550_v1.md#pivots) on \(I\).
All initial estimates depend on the full operator and its two orientations and are valid for complex entries.
We recall precisely the data that enter the change in the argument.
Put \(g_0=n/b^6,\ w=n^{1-1/1000}\).
Use the log heights \(v_j\) of the scaled ordinary minors of order \(q|O|-j\) on the enlarged disk \(D^+\) of that grid, with the factor \(\det H_0'\) of the changed omitted block.
Set
\[
     t=v_1-v_0,\qquad u=(v_2-v_1)^+,\qquad
                  t\ge 2u+100\alpha n                                 \tag{7}
\]
for the disks needing new estimates, with fixed small \(\alpha>0\) in each test.
Use the first-coordinate embedding \(E:\mathbb C^I\to(\mathbb C^q)^O\), and write
\[
   B_s=E^{\mathsf T}L^{-1}E,\qquad
   Z_s=E^{\mathsf T}(e^{-v_1}\det H_0')\operatorname{adj}(L)E,\qquad
      d_*=\max(0,t+\log\|Z_s-Z_s^{\mathsf T}\|_{D^+}),\quad
      a_*=\log^+(\epsilon e^t),\quad h_*=\max(d_*,a_*).
\]
Here and for zero matrix functions take \(\log 0=-\infty\) before taking positive parts.
The specified point in the grid disk is \(z_*\).
A regular pivot uses the first channel at \(j\in V_0\) of the [ordinary tests](Yin_C_F0523_v1.md#statement), where both paired leading vector entries have modulus at least \(e^{-b^4}\).
When \(j\in I\), use the restricted decomposition
\[
           B_s=\lambda x(y')^{\mathsf T}+R,\qquad
          \lambda=(B_s)_{jj},\quad x=B_s e_j/\lambda,\quad
          y'=B_s^{\mathsf T} e_j/\lambda,\quad \beta_j=(Z_s)_{jj}.
\]
It is the restriction of the normalized full pivot columns and the full inverse with that one coordinate deleted, padded by zeros.
The point and disk estimates (15)–(16) of the restricted pivot calculation apply, including the additional norm tests there and the exceptional area bounds.
Use \(P_0\) on \(I\) projecting off the first-coordinate restrictions of the two removed initial spaces.
For passing pivots take
\[
      \Gamma_j=\|\beta_j(R+R^{\mathsf T})P_0^{\mathsf T}\|_{D^+},
                              \qquad s_*=\min(t,t+\log\Gamma_j).
\]

Use the following first target, paying a fixed tolerance to permit the inverse argument from a hypothetical failure.
\[
           m_1=
           \begin{cases}
              \min(t/2,h_*-10\alpha n),&h_*>u+20\alpha n,\\
              u,&h_*\le u+20\alpha n .
           \end{cases}                                                 \tag{8}
\]
In the first case seek the two leading vector projections at accuracy \(e^{-m_1+2\alpha n}\).
It is sufficient to obtain this even on the full ordinary vectors before restricting to \(I\).
In the other case use the initial projections at the final comparison points.
Always \(m_1\ge u\), and unless \(m_1=t/2\) one has \(h_*\le m_1+20\alpha n\).
Thus the second target remains
\[
                       s_*>2m_1+80\alpha n,\qquad m_2=s_*/2.           \tag{9}
\]
We seek accuracy \(e^{-m_2+2\alpha n}\) on the restricted leading vectors in this case.
The area, rational subspace, regularity and dimension tests use the [disk requirement](Yin_C_F0546_v1.md#plan) on original good points, with the first improvement tested on the full vectors and the second on the restricted ones.
In particular the extra spaces cost at most \(n^{1/5}\) per test per disk beyond the initial spaces and the common axes.

Fix a small fraction \(\delta>0\) for the moment.
Apply the [many-column implication](Yin_C_F0556_v2.md#statement) with exponent \(\alpha\), fraction \(\delta\) and \(M_n=e^{20b^4}\) in the conjugated coordinates.
Take its fixed \(h,\rho\), using its reduced allowance for the common output.
There is no need to change the operator in (3).
At each fixed level the coefficient matrix \(D\) there is independent of \(X\) with tight singular laws.
Require the rank test there for some bounded cutoff \(K\), as specified in the scheduling step below.
Use the simultaneous conclusion with output (3) plus the axes of a bounded set of source sites.
Enumerate all such sets and all \(T_0\) on the size and dimension tests for that implication.
The frozen set is \(Q=T_0\).
The independent data and the entries touching \(T_0\) suffice, and the number of choices is at most \(4^n\).
In particular neither \(T\) nor \(\mathcal W\) enters this earlier test.

<a id="first"></a>
## A central experiment before the second erasure

Use the [failure experiment](Yin_C_F0546_v1.md#selection) for the first case of (8) with the following choices and ordering.
Take \(s=\rho/100\) as the fraction of exterior centers for the [ordered packet test](Yin_C_F0523_v1.md#selection).
Use a fixed integer number \(m\) of positive axes with
\[
                        m>100,\qquad 12 h/m<\rho/100 .
\]
Use the [central cube](Yin_C_F0442_v1.md#statement) at \(B_0=10\) with packet size \(k>4\cdot 2^m(B_0+4)\), and take the exterior probability exponent \(B_*+3\), \(B_*=(B_0+4)2^m\).
Use the original force and visibility tests in both orientations for up to \(1+2mk\) sources, and the original recovery tests at the resulting fixed fractions.
Take original visibility with irregular fraction below \(\rho/100\) and \(1/10\), and keep \(n-|V_0|<\rho n/100\).

For this experiment use **all** the original eligible marks for \(X\) within \(V_0\).
Freeze the independent data and expose the entries meeting \(A_0'\cup T_0\) as in the original ordinary construction, and then the candidate data and marks off this product.
In particular the remaining marks at sites later put into \(T\) or \(A\) have not been exposed solely for that reason.
Use the second erasure, its size and success tests, (6), the restricted heights and the many-column conclusions as parts of the tested event.
They can vary on this product.
The original \(T_0\), \(V_0\) and the correction in \(L\) are frozen.
As in the original experiment, if failure together with these tests at \(z_*\) has probability greater than \(n^{-6}\), the [original marked and eligible cuts](Yin_C_F0441_v1.md#statement) for the fixed fractions leave an event of probability at least \(n^{-7}\), and some frozen data leave probability at least \(n^{-10}\).

Designate all ordered marks within \(V_0\) starting at a regular pivot in \(I\setminus A\), using the actual erasure of each member.
Require \(|T|+|A|< n/20\), so there are at least \(c n b_n\) such ordered marks by the fixed cut bound, with \(b_n\) the mark parameter.
It is enough that the **center** of each such mark survives on this member.
The cube gives fixed choices at \(j\), with exterior probability at least \(n^{-B_*}\).
All corners are in the event and \(j\) is regular and survives there outside \(A\), by the designation on present marks.
Restrict to a common corner minimizing \(t\), at a further cost at most \(2^m\), and use it as base.

Use \(x^0,(y')^0\) and \(x^p,(y')^p\) now for the **full ordinary** pivot columns at that base and their positive-axis increments, respectively.
All their first coordinates below are at the indicated sites.
These are the affine forms in the [scalar deletion](Yin_C_F0525_v1.md#cube).
Their central coordinates are one at the base and zero for the increments.
They are supported as solutions with sources only at \(j\) and the changed leaves.
Define a usable center at the base to be a regular \(i\in V_0\setminus\{j\}\) with
\[
                |x_i^0(y')_i^p-(y')_i^0 x_i^p|
                                       \ge e^{-t+m_1}                  \tag{10}
\]
on at least 13 positive axes at the specified point.

There must be a retained exterior member with fewer than \(s n\) usable centers.
Indeed otherwise apply the [relative matching proof](Yin_C_F0546_v1.md#matching) at every usable center in the exterior event.
Use full cofactor scales and order by \(t\).
Only the lower bound (10), \(m_1\le t/2\), the gap and the regularity of the full pivots are needed there.
The comparison threshold on the larger disk is \(e^{-m_1+\alpha n/2}\).
Explicitly, the two matched linear forms have error bounded by \(e^{o(n)}\sqrt{e^{-t}D_*}\), with \(D_*\) the common absolute scaled second cofactor of that proof.
Above \(D_*=e^{-t+2m_1-\alpha n/2}\) division by the diagonal suffices.
Below it the wedge at the retained axis dominates the matching error, leaving the product bound after restriction to each kernel.
The annulus estimate loses \(o(n)\) in logarithms, and at most twelve positive axes are excluded.
The label test is for comparisons from the given base member only.
Varying \(m_1\) or the later erasure on other members does not enter the score comparison, which uses just \(t\).
The ordered selection therefore supplies one member with the requisite alternatives on at least the required number of marks.
Two alternatives lose at most 24 axes per mark, so some positive axis retains at least half the marks.
The same [unforced column recovery](Yin_C_F0525_v1.md#recovery) with the ordinary row and column weights separately, at threshold \(m_1-\alpha n\), contradicts the full first failure.
That recovery uses the opposite orientation only in its own separate test.
In particular no skewness of the increments was assumed.

<a id="columns"></a>
## Enough simultaneous axes to test the unknown ratios

Choose an exterior member with fewer than \(s n\) usable centers.
At each other regular center at most twelve positive axes satisfy (10).
We can choose \(h-1\) different positive axes so that, except at fewer than \(\rho n\) sites, the pivot is regular there as an exterior center and all the chosen wedges are smaller than in (10).
Indeed sample those axes uniformly without replacement.
The expected number of further exceptional sites on regular unusable centers is at most \(12hn/m\).
Add the sites outside \(V_0\), the irregular centers, the usable ones and the single central site.
This selection is on **all original sites**, including those later removed in the scalar comparison if they are original centers.

Form \(F,G\) on the full \(n\) sites from the first-channel entries of the base columns and the \(h-1\) chosen increments, padding on \(T_0\).
The full ordinary columns satisfy the original equations with sources in the prescribed set consisting of \(j\) and the changed leaves, all in \(V_0\).
The scalar equations (3) give the first condition of (1) of the many-column implication with the allowed output space.
For the second condition use the [force bound](Yin_C_F0523_v1.md#statement) and [ordinary visibility](Yin_C_F0502_v1.md#statement).
For any unit combination of the \(h\) full columns from the original orientation the central coordinate is the coefficient of the base column.
On its complement the residual consists of the other coefficients times disjoint forces of norms at least \(1/(3n)\).
By the force bound, the length of the combination is at least \(1/(3\sqrt2 n^5)\).
Every such vector normalized to one has first channel above \(e^{-b^3}\) in modulus on all but \(n/10\) sites of \(O\), and \(|O|=n-o(n)\).
Thus \(F\) has minimum stretch above \(M_n^{-1}\) after any erasure of \(n/4\) sites.
The use of visibility for these vectors only requires the residual to vanish off the sources.

At the retained good centers put \(p_i=(y')_i^0/x_i^0\), assigning one on the exceptions.
The original gap and pivot regularity give
\[
              |p_i|^{\pm1}\le e^{10b^4},\qquad |x_i^0|\ge e^{-4b^4}.
\]
Indeed at the specified point the normalized full columns differ from the ratios of the leading vectors to their central coordinates by at most \(e^{-t+u+o(n)}\), as in the [cofactor normalization](Yin_C_F0525_v1.md#scale).
The leading coordinates in those ratios range in modulus from \(e^{-b^4}\) to one at regular sites.
Consequently off the exceptional sites, with \(P=\operatorname{diag}(p_i)\),
\[
                   \|G-PF\|_{\rm HS}\le \tau,\qquad
                   \tau=\sqrt{nh}\,e^{4b^4} e^{-t+m_1}
                                           \le e^{-\alpha n}          \tag{11}
\]
for large sizes.
Use \(m_1\le t/2\) and (7).

The many-column implication now gives
\[
 \nu_{L_n\tau}(U+U^{\mathsf T})\le\delta n,\qquad
                  |p_i-z|\le L_n\tau
                  \quad\text{off }\delta n\text{ sites},              \tag{12}
\]
with \((2M_n)^{-1}\le|z|\le2M_n\) and \(\log L_n=o(n)\).
Use at this stage \(\delta_n=\delta\) in (4).
By (6) at \(z_*\),
\[
                   \epsilon\le e^{-t+m_1+o(n)},\qquad
                                  a_*\le m_1+o(n).                     \tag{13}
\]
The exponents in (11) and (12) can have arbitrarily large absolute values.
The little-oh here uses only the multipliers and the loss in (6).

In the case of (8) under test, \(h_*\ge m_1+10\alpha n\).
Thus (13) forces \(d_*=h_*\).
Now restrict the base columns to \(I\) and use again \(x,y'\) for those restrictions.
At the surviving central site \(j\) they both equal one.
The [restricted skew-adjugate bound (19)](Yin_C_F0550_v1.md#first) gives
\[
                           \|x-y'\|\ge e^{-t+d_*-o(n)}.                \tag{14}
\]
In fact the skew norm of \(B_s\) is at least \(e^{d_*-O(w)}\) by the additional norm test at \(z_*\).
The contribution of \(R\) is at most \(2 e^{u+o(n)}\), leaving the rank-one term, which proves (14) since \(|\lambda|\le e^{t+o(n)}\) and the normalized columns have subexponential norms.
For \(v=y'-z x\) the central value \(1-z\) gives
\[
                      \|v\|\ge\frac{\|x-y'\|}{1+\|x\|}.
\]
By (3) and (5), \(Uv\) modulo \(\mathcal W+\mathbb C^{\{j\}}\) has norm at most \(Cn\epsilon\|y'\|\).
Indeed both original equations have only the central source, and the transpose can be moved to the original orientation by subtracting it from \(U+U^{\mathsf T}\).
By (13)–(14), after division by \(\|v\|\) this residual is at most \(e^{-10\alpha n+o(n)}\).
The scalar observation (3) in the general preparation therefore gives first-coordinate modulus greater than \(e^{-b^3}\|v\|\) on all but \(n/10\) sites.
But (12) and the definition of \(p_i\) give modulus at most \(e^{-t+m_1+o(n)}\) on all but \((\delta+\rho)n\) sites of \(I\).
These sets overlap and the inequalities contradict \(d_*\ge m_1+10\alpha n\).
This proves the first improvement.
In particular the argument did not require the center itself to be outside the phase exceptions.

<a id="second"></a>
## The second experiment after the enlarged erasure

Use the [second restricted pivot argument](Yin_C_F0550_v1.md#second), now conditioning on the larger set.
We list the changes for a general complex upper law.
For each fixed test (9), take \(V_0\cap I\setminus A\) as both the site set for the marks and the available centers.
Use the retained candidate graph from the [general preparation](Yin_C_F0555_v1.md#statement), including as a sample test that its deterministic threshold \(u_n\) is at most \(\epsilon\).
The exposed data are the independent specifications, the entries touching \(A\cup T\), and then the candidates and the marks outside the retained product.
These preserve the product law by the [filtration check](Yin_C_F0555_v1.md#visibility).
The correction in \(L\) and the restriction to \(I\) are now fixed.
The tests of the realized error and the actual area properties are imposed on the event only.
This experiment uses the fixed center fraction \(1/2\) and exponent 20, independently of \(\delta\) and the first cube size.

Use the same direct packets, regular centers and order \(t-d_*\).
Take a passing pivot in the base and use the column \(a_0=P_0^{\mathsf T}e\) from that second argument.
For a packet at \(i\) denote the two differences by \(w_i^{\mathsf T},v_i\) in row and column form.
They obey
\[
                      \|w_i+v_i\|\le C u_n\le C\epsilon                \tag{15}
\]
by (5) of the general preparation and the fixed packet size.
The restrictions of the padded inverse deleting \(i\) are the same in the base and alternatives, with
\[
                     R_i=B_s-B_s e_i e_i^{\mathsf T} B_s/(B_s)_{ii}.
\]
The normalized column differences are \(-R_i v_i,-R_i^{\mathsf T}w_i\).
In particular (15) is exactly the error allowed in the [original transport calculation](Yin_C_F0546_v1.md#second).
For clarity, (9) implies
\[
       s_*-h_*>m_2+20\alpha n,\quad t-h_*>m_2+20\alpha n,\quad
                               t>u+h_*+60\alpha n,                    \tag{16}
\]
by \(s_*\le t,\ m_1\ge u,\ h_*\le m_1+20\alpha n\).
Thus (15) times \(\|R_i\|\) is at most \(e^{-t+a_*+u+o(n)}\) on the sampled points of that argument.
In (20) there the separate bound on \(R_i w_i\) therefore holds as well as the difference estimate for \(R_i v_i-R_i^{\mathsf T}w_i\) from the score.
After contraction with \(a_0-e_j x^{\mathsf T}a_0\) the error from (15) is at most \(e^{-t+a_*+o(n)}\) since the deleted inverse and its transpose on this contracted column are bounded by \(e^{o(n)}\) by (21) there.
The pivotal equalities use only the restricted rank-one decomposition with its zero row and column remainder.
Consequently the same transported pairing has upper bound \(e^{-t+h_*+o(n)}\), and the scaled wedge in the second restricted argument has bound \(e^{-s_*+h_*+o(n)}\) on the larger observation disk.

For completeness the two scalar equations for the padded deleted columns give
\[
           U R a_0\equiv a_0,\qquad
           U^{\mathsf T} R^{\mathsf T}a_0\equiv a_0
                                      \pmod{\mathcal W+\mathbb C^{\{j\}}}
\]
on zero extension, by (3).
Thus the second column \(\beta_j (R+R^{\mathsf T})a_0/\Gamma_j\) has residual under \(U\) in this quotient bounded by
\[
          C n\epsilon\,\|\beta_j R^{\mathsf T}a_0\|/\Gamma_j
                                                   \le e^{-s_*+a_*+o(n)}
\]
by (5) and the additional norm tests.
The first column \(\beta_j x\) has only the central source.
The same submean estimate for their minimum stretch and (16) therefore give the linear visibility needed in the [wedge recovery](Yin_C_F0523_v1.md#wedge), using (3) of the general preparation on every normalized combination.
The remaining recovery uses only the original full first column and its original residual.
The distinguished weights retain their polynomial inverse bounds.
The subtraction of the two alternatives and the common-pool observations are used on the actual row weights.
This gives the second restricted improvement at \(m_2\) with the same area and dimension bounds as in the restricted pivot argument.

<a id="schedule"></a>
## Choosing the widths and returning to area

Here is the order of the countable choices.
It separates the small exceptional fraction needed for (11) from the size of the second erasure.

1. Choose the original sites \(T_0\) in the final deterministic gauge by the ordinary construction.
   These satisfy the original [ordinary estimates](Yin_C_F0502_v1.md#statement), including those with arbitrary corrections in the allowed range.
   In particular the first force and recovery tests depend only on the original data and can be used without choosing the principal change.
2. Take a sequence of fixed stages with \(\delta\downarrow0\).
   At each stage use (11)–(12) for each of the first finitely many positive rational \(\alpha\)'s, exhausting them, and finitely many compact regular patches in a countable exhaustion.
   All the associated \(h,\rho,s,m,k,B_*\), source bounds and graph tolerances for the first experiment are fixed at that stage.
   Use sufficiently small coordinate allowances for the finitely many ordinary recovery sets at the chosen error budgets.
   For fixed stage constants the original tests of this kind and the required fractions at \(V_0\) hold eventually almost surely, by the original results.
   For the many-column test use successive integer \(K\)'s, discarding entries where the bound on \(\nu_K(D)\) fails.
   At each fixed point on the patches a finite prefix eventually suffices by tightness.
   The dimension condition follows from \(|T_0|=o(n)\), the independent small residual spaces and the fixed number of source sites.
   Each fixed test applies to all prescribed sets and all \(F,G,P\), by the [jointly measurable version](Yin_C_F0556_v2.md#statement) with the conjugated convention.
   The matrices are jointly measurable in the array and level by the fixed field expressions, numerical inverse and rank strata, and the finite set tests are Borel.
   In particular the needed conclusion at (12) can use \(L_n\le e^{g_0}\) at fixed stage and fixed cutoff eventually, since the rank proof and [phase estimates](Yin_C_F0554_v1.md#argument) cost only fixed polynomial factors in \(n,M_n,1+K\) and fixed constants.
   Alternatively any prescribed fixed loss smaller than \(\alpha n\) in the logarithm suffices.
   Fubini and dominated convergence of exceptional areas apply at each stage as in the [independent coefficient schedule](Yin_C_F0550_v1.md#threshold).
3. Make the stages advance deterministically sufficiently slowly for the given coupling.
   At stage \(j\) require probability below \(2^{-j}\) for any subsequent failure of the fixed almost-sure inputs just listed beyond the respective tolerances and for exceeding the prescribed area tolerance on the tail at those fixed tests.
   When necessary first restrict to a larger finite exhaustion of the regular charts and omit arbitrarily small areas around the finitely many exceptional base points of the fixed original tests.
   Take the starting sizes also large enough for all deterministic inequalities, including \(\sqrt{nh}\) in (11), the finitely many fixed dimension and area costs of the first recovery and the fixed mark-selection estimates.
   In particular at the fixed choices each failure together with its tests at a specified point has probability at most \(n^{-6}\) for all sufficiently large sizes.
   The first proof used the full graph in this estimate, so this starting size has no dependence on the rate for (5) or on the size of \(T\) beyond the imposed constant fraction.
   All estimates depending on the principal change in the first conditional proof are uniform in that change under the stated height and norm tests.
   Use the resulting deterministic \(\delta_n\) in (4).
4. Now apply the general complex preparation, with its own deterministic stages for this \(k_n=o(n)\).
   Its initial enlargement can be larger than \(\rho n\) at the current stage of the many-column test.
   Only the initial \(T_0\), the actual sources and the fraction missing from \(V_0\) were charged there.
   In particular the first experiment used all of \(V_0\) as potential exterior centers, including centers in \(T\).
   The extra scalar visibility needed at (14) has fixed fraction \(1/10\) and one source.
   In the second experiment the cut fractions and graph constants are fixed independently of \(h,\rho,s,m,k\).
   The retained graph therefore satisfies exactly the estimates needed, with no shrinking fixed-cut requirement.
   The scalar visibility used for its recovery also needs just a fixed fraction and one source.
   The deterministic cutoff condition fails with probability at most \(n^{-4}\), which is summable.
   It was included as a test of the member, never subtracted from a smaller conditional probability.
5. The initial full projection estimates, additional norm tests, second experiments and transfer to the true inverse can now be used at each fixed \(\alpha\), compact patch and dimension allowance in the countable exhaustion.
   For the grid use fixed chart geometry on smaller compact regions.
   If a fixed-stage test excludes additional points, cover those finite sets by neighborhoods of arbitrarily small area at that stage and enlarge the starting size so the sum of areas of disks meeting the exclusions is also within the prescribed budget.
   The pointwise algebraic estimates only use the fixed larger regular chart and uniform bounds there, including the annulus and oscillation estimates, or the stipulated smaller compact test regions.
   The latter can be chosen slightly enlarged away from the finite exclusions.
   The original recovery sets are common on each such compact region as in the [ordinary tests](Yin_C_F0523_v1.md#statement).
   The extra norm test for \(Z_s\) and the averages of the restricted pivot suprema use the [integrated oscillation bound](Yin_C_F0500_v1.md#oscillation), uniform in all level-independent choices of spaces and restrictions.
   The lower bound (6) did not require a fixed fraction in (4).

The [area summation](Yin_C_F0546_v1.md#finish) now applies.
For emphasis the specified-point probabilities are integrated for failures intersected with the required hypotheses and original tests.
There are \(O(n^{1/100})\) disks on each fixed chart.
Markov and summation give, almost surely eventually, points on the retained disks passing the tests and both required improvements.
One may take the sum of additional spaces from both tests, using their first-coordinate restrictions on \(I\) for the first improvement, and paying each common set just once per compact region.
The original good fraction, the cofactor lower bounds and the two improvements leave only vanishing area after decreasing the fixed budgets.
The resulting dimensions are \(o(n)\) by the same countable choice of tolerances.
When \(m_1<t/2\), we have \(d_*-m_1\le20\alpha n\) and either \(s_*-2m_1\le80\alpha n\) or \(s_*-2m_2=0\).
For \(m_1=t/2\) use the norm bound.
Thus (16) of the restricted pivot calculation and the non-gap bound there give a normalized log cost at most \(200\alpha+o(1)\).
Letting \(\alpha\) decrease gives (13) there, the vanishing normalized log of the restricted rank-two test.
The simultaneous approximation of the inverse and its second exterior power by a deterministic principal change gives (20) of that calculation for the original inverse.

<a id="conclusion"></a>
## Lifting and removing the input restriction

The [projection lifting](Yin_C_F0550_v1.md#lifting) uses the auxiliary equations and their transpose with no skewness of \(X\).
The [parity calculation](Yin_C_F0550_v1.md#minors) uses only bounded field degrees and tight coefficient singular laws of the regularized scalar Schur matrices.
The marked \(X\) still has tight singular laws under the original array hypotheses.
Both arguments therefore hold with the same triangular substitutions, including the independent spaces for the errors of the two auxiliary inverse products.
This proves (2) on the nearly skew subsequence, hence in general by the initial reduction.

In the [block degree argument](Yin_C_F0551_v1.md#factor) every unmarked strict block is still equivalent to a constant tuple.
Any block meeting \(x_2,\ldots,x_r\) has the positive energy comparison.
For a block meeting just \(x_1\) among the marks, its auxiliary tuple has the determinant property by (5) of that argument.
Apply (2) with the actual laws of \(x_1\).
The [affine assembly](Yin_C_F0526_v1.md#assembly) and the [realizations and substitutions](Yin_C_F0551_v1.md#noise) give all the exact and projective conclusions stated here.
For every positive deterministic normalized GUE perturbation the input model persists and all required positive energies persist by the same assembly.
There is no extra condition on the perturbed \(x_1\).
Thus the same exact limit holds for each such sequence, which gives the Taylor and potential consequences as there.
This argument includes \(r=m=1\) and the everywhere exact realization of (1).

## Current assessment

[Selected decision](#decision-arbitrary-reviewed)

## Assessment history

### Decision arbitrary-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:33 |
| status | open |
| reason | The first experiment uses the full set of original centers and many simultaneous axes, while the second uses the thinner graph after scalar enlargement. The unrestricted single-occurrence result awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Single occurrence](#statement) | Arbitrary upper laws, exact factorization, original assumptions, top coefficient and square expressions. |
| argument | [Subsequences](#argument) | Near-skew reduction and the two deterministic gauges. |
| support | [Strict comparison](#strict) | Determinant property, convergence modulo scalars and all field-invertible sizes. |
| support | [Scalar equations](#equations) | Original output spaces, complex enlargement and the coefficient scale. |
| support | [Thresholds](#thresholds) | Modified first gain and second gain, regular points and many-column hypothesis. |
| support | [First experiment](#first) | Full graph, designated pivots, ordered matching and exceptional counts. |
| support | [Columns](#columns) | Simultaneous forces, fitted phases and the two contradictions. |
| support | [Second experiment](#second) | Retained graph after the second erasure, contractions and recovery. |
| support | [Schedule](#schedule) | Fixed tests, growing widths, single-size selection, stages and area. |
| support | [Lifting](#conclusion) | Original inverse, two projections, affine and noise conclusions. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original task scope. |
| dependency | [Polynomial estimates](Yin_C_F0393_v1.md#statement) | Additional power and ordinary potential conclusions. |
| dependency | [Square expressions](Yin_C_F0551_v1.md#statement) | Substitution and realization hypotheses. |
| dependency | [Top coefficient](Yin_C_F0551_v1.md#criterion) | Degree and projective coefficient property. |
| dependency | [Constant diagonal factors](Yin_C_F0551_v1.md#argument) | Determinant property and auxiliary triangular form. |
| dependency | [Triangular inverse](Yin_C_F0551_v1.md#triangular) | Equations, errors, bounded coefficient degrees, lifting and regularization. |
| dependency | [Block degrees](Yin_C_F0551_v1.md#factor) | Unmarked, positive energy and single marked cases. |
| dependency | [Realizations](Yin_C_F0551_v1.md#noise) | Square and scalar substitutions. |
| dependency | [Strict scalar channel](Yin_C_F0550_v1.md#statement) | Scope, normalization and deterministic operations. |
| dependency | [Elimination](Yin_C_F0550_v1.md#argument) | Padded equations and prescribed auxiliary translations. |
| dependency | [Coefficient test](Yin_C_F0550_v1.md#threshold) | Uniform small-value areas and evaluation argument. |
| dependency | [Restricted pivots](Yin_C_F0550_v1.md#pivots) | Scales, compression, cofactor bounds and rank-two comparison. |
| dependency | [Skew height](Yin_C_F0550_v1.md#first) | Lower bound for the difference of the two normalized columns. |
| dependency | [Second recovery](Yin_C_F0550_v1.md#second) | Restricted transport, residuals, scalar observation and principal approximation. |
| dependency | [Lifting](Yin_C_F0550_v1.md#lifting) | Full projection comparison. |
| dependency | [Parity](Yin_C_F0550_v1.md#minors) | Low degree, regularization and return to the original determinant. |
| dependency | [Positive energy](Yin_C_F0526_v1.md#statement) | Array energy and domain convention. |
| dependency | [Energy proof](Yin_C_F0526_v1.md#strict) | Subsequences bounded below in energy. |
| dependency | [Assembly](Yin_C_F0526_v1.md#assembly) | Exact, projective, normalized noise, Taylor and potential statements. |
| dependency | [Initial estimates](Yin_C_F0546_v1.md#argument) | Original grid, projection and non-gap estimates. |
| dependency | [Distance convention](Yin_C_F0546_v1.md#plan) | Disk tests with rational spaces and area allowances. |
| dependency | [Conditional experiment](Yin_C_F0546_v1.md#selection) | Mark selection order, event probability and fixed fractions. |
| dependency | [Relative matching](Yin_C_F0546_v1.md#matching) | Threshold from a single member, twelve exceptional axes and annulus. |
| dependency | [Transport](Yin_C_F0546_v1.md#second) | Nonzero reflected error and two deleted inverse identities. |
| dependency | [Area summation](Yin_C_F0546_v1.md#finish) | From each fixed point to a disk and random subsequences. |
| dependency | [Scalar deletion](Yin_C_F0525_v1.md#cube) | Full pivot and disjoint sources. |
| dependency | [Cofactors](Yin_C_F0525_v1.md#scale) | Normalized leading coordinate ratios and height comparisons. |
| dependency | [Unforced column](Yin_C_F0525_v1.md#recovery) | Row and column packets separately, with actual weights. |
| dependency | [Candidates](Yin_C_F0441_v1.md#statement) | Full original graph and ordered weights. |
| dependency | [Central cube](Yin_C_F0442_v1.md#statement) | Selected starting centers and probability on exterior edges. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Visibility of spans, allowed correction and exposure. |
| dependency | [Array tests](Yin_C_F0523_v1.md#statement) | Forces, original recovery sets and exceptional centers. |
| dependency | [Ordered alternatives](Yin_C_F0523_v1.md#selection) | Small fixed center fraction at each stage. |
| dependency | [Wedge recovery](Yin_C_F0523_v1.md#wedge) | Use of linear visibility and the first full column. |
| dependency | [Oscillation](Yin_C_F0500_v1.md#oscillation) | Fixed chart costs for the additional norm tests. |
| dependency | [Fitted phases](Yin_C_F0554_v1.md#argument) | Deterministic gauge and fixed polynomial factors in the output tolerance. |
| dependency | [Complex preparation](Yin_C_F0555_v1.md#statement) | Threshold, independent candidate thinning and common observations. |
| dependency | [Second exposure](Yin_C_F0555_v1.md#visibility) | Product law on retained edges, not conditioned on member tests. |
| dependency | [Column implication](Yin_C_F0556_v2.md#statement) | Width and output requirements, rank bound, fitted scalar and joint measurability. |

### Decision arbitrary-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:40 |
| status | proved |
| reason | The independent review verifies the simultaneous columns, separate experiments and order of choices, lifting, top coefficient consequence and all claimed applications. This proves the single factorized occurrence case under the original hypotheses, without a direction assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Single occurrence](#statement) | Arbitrary upper laws, exact factorization, original assumptions, top coefficient and square expressions. |
| argument | [Subsequences](#argument) | Near-skew reduction and the two deterministic gauges. |
| support | [Strict comparison](#strict) | Determinant property, convergence modulo scalars and all field-invertible sizes. |
| support | [Scalar equations](#equations) | Original output spaces, complex enlargement and the coefficient scale. |
| support | [Thresholds](#thresholds) | Modified first gain and second gain, regular points and many-column hypothesis. |
| support | [First experiment](#first) | Full graph, designated pivots, ordered matching and exceptional counts. |
| support | [Columns](#columns) | Simultaneous forces, fitted phases and the two contradictions. |
| support | [Second experiment](#second) | Retained graph after the second erasure, contractions and recovery. |
| support | [Schedule](#schedule) | Fixed tests, growing widths, single-size selection, stages and area. |
| support | [Lifting](#conclusion) | Original inverse, two projections, affine and noise conclusions. |
| support | [Input model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncations. |
| support | [Planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original task scope. |
| dependency | [Polynomial estimates](Yin_C_F0393_v1.md#statement) | Additional power and ordinary potential conclusions. |
| dependency | [Square expressions](Yin_C_F0551_v1.md#statement) | Substitution and realization hypotheses. |
| dependency | [Top coefficient](Yin_C_F0551_v1.md#criterion) | Degree and projective coefficient property. |
| dependency | [Constant diagonal factors](Yin_C_F0551_v1.md#argument) | Determinant property and auxiliary triangular form. |
| dependency | [Triangular inverse](Yin_C_F0551_v1.md#triangular) | Equations, errors, bounded coefficient degrees, lifting and regularization. |
| dependency | [Block degrees](Yin_C_F0551_v1.md#factor) | Unmarked, positive energy and single marked cases. |
| dependency | [Realizations](Yin_C_F0551_v1.md#noise) | Square and scalar substitutions. |
| dependency | [Strict scalar channel](Yin_C_F0550_v1.md#statement) | Scope, normalization and deterministic operations. |
| dependency | [Elimination](Yin_C_F0550_v1.md#argument) | Padded equations and prescribed auxiliary translations. |
| dependency | [Coefficient test](Yin_C_F0550_v1.md#threshold) | Uniform small-value areas and evaluation argument. |
| dependency | [Restricted pivots](Yin_C_F0550_v1.md#pivots) | Scales, compression, cofactor bounds and rank-two comparison. |
| dependency | [Skew height](Yin_C_F0550_v1.md#first) | Lower bound for the difference of the two normalized columns. |
| dependency | [Second recovery](Yin_C_F0550_v1.md#second) | Restricted transport, residuals, scalar observation and principal approximation. |
| dependency | [Lifting](Yin_C_F0550_v1.md#lifting) | Full projection comparison. |
| dependency | [Parity](Yin_C_F0550_v1.md#minors) | Low degree, regularization and return to the original determinant. |
| dependency | [Positive energy](Yin_C_F0526_v1.md#statement) | Array energy and domain convention. |
| dependency | [Energy proof](Yin_C_F0526_v1.md#strict) | Subsequences bounded below in energy. |
| dependency | [Assembly](Yin_C_F0526_v1.md#assembly) | Exact, projective, normalized noise, Taylor and potential statements. |
| dependency | [Initial estimates](Yin_C_F0546_v1.md#argument) | Original grid, projection and non-gap estimates. |
| dependency | [Distance convention](Yin_C_F0546_v1.md#plan) | Disk tests with rational spaces and area allowances. |
| dependency | [Conditional experiment](Yin_C_F0546_v1.md#selection) | Mark selection order, event probability and fixed fractions. |
| dependency | [Relative matching](Yin_C_F0546_v1.md#matching) | Threshold from a single member, twelve exceptional axes and annulus. |
| dependency | [Transport](Yin_C_F0546_v1.md#second) | Nonzero reflected error and two deleted inverse identities. |
| dependency | [Area summation](Yin_C_F0546_v1.md#finish) | From each fixed point to a disk and random subsequences. |
| dependency | [Scalar deletion](Yin_C_F0525_v1.md#cube) | Full pivot and disjoint sources. |
| dependency | [Cofactors](Yin_C_F0525_v1.md#scale) | Normalized leading coordinate ratios and height comparisons. |
| dependency | [Unforced column](Yin_C_F0525_v1.md#recovery) | Row and column packets separately, with actual weights. |
| dependency | [Candidates](Yin_C_F0441_v1.md#statement) | Full original graph and ordered weights. |
| dependency | [Central cube](Yin_C_F0442_v1.md#statement) | Selected starting centers and probability on exterior edges. |
| dependency | [Ordinary sites](Yin_C_F0502_v1.md#statement) | Visibility of spans, allowed correction and exposure. |
| dependency | [Array tests](Yin_C_F0523_v1.md#statement) | Forces, original recovery sets and exceptional centers. |
| dependency | [Ordered alternatives](Yin_C_F0523_v1.md#selection) | Small fixed center fraction at each stage. |
| dependency | [Wedge recovery](Yin_C_F0523_v1.md#wedge) | Use of linear visibility and the first full column. |
| dependency | [Oscillation](Yin_C_F0500_v1.md#oscillation) | Fixed chart costs for the additional norm tests. |
| dependency | [Fitted phases](Yin_C_F0554_v1.md#argument) | Deterministic gauge and fixed polynomial factors in the output tolerance. |
| dependency | [Complex preparation](Yin_C_F0555_v1.md#statement) | Threshold, independent candidate thinning and common observations. |
| dependency | [Second exposure](Yin_C_F0555_v1.md#visibility) | Product law on retained edges, not conditioned on member tests. |
| dependency | [Column implication](Yin_C_F0556_v2.md#statement) | Width and output requirements, rank bound, fitted scalar and joint measurability. |
| review | [Independent review](../audits/reviews/Yin_R_F0560_v1.md#finding) | Independent review of Brown convergence for one factorized occurrence under arbitrary upper laws. |
