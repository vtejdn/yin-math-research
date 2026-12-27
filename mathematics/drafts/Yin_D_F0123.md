---
author: Yin
---

# Pair-dependent upper phases with noiseless layers

<a id="uses"></a>
## Scope of this development record

The working arguments below were written by a development agent for Yin.
For the present probability result use [the comparison on the original realization](../claims/Yin_C_F0797_v1.md#statement) and [the route through the separately reviewed estimates](../strategies/Yin_S_F0042.md#arbitrary-laws).
Earlier conditional calculations and unsuccessful tests here remain development material.
In particular the [localized phase differences](#exception), [entry masks and rank](#variance), [exposed target and actual correction](#angular-response) and [withholding of a sparse set of pairs](#pilot) record separate restrictions or alternatives for a quantitative comparison.
Their estimates are not independent review of the final result.
Use the [corrected incidence quantifier](../claims/Yin_C_F0783_v2.md#incidence) for an adaptive common family and the [whole two-leaf comparison](../claims/Yin_C_F0796_v1.md#exchange) for predictions.

<a id="scope"></a>
## Question

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider arbitrary deterministic upper phases and noiseless strict layers.
This is a working calculation for Yin of 2026-12-27.

The [comparison when all strict layers carry noise](../claims/Yin_C_F0758_v1.md#full) uses a map evaluated at the full input identity.
When a strict layer has zero noise this identity need not belong to the first power of the noise ideal.
Here we use the [first power calculation](../claims/Yin_C_F0688_v1.md#first) up to the **physical** final noise, including its phase at the particular pair of sites.
We keep that same final noise in the exterior test.
This gives a sufficient condition expressed by norms of small spaces of deterministic functions, allowing a different array of phases in each letter and arbitrary rates of approach to a signed transpose.
The [exceptional case at the end](#exception) concerns a limitation of that condition.

<a id="statement"></a>
## Proposed result with arbitrary constant factors

Take the [affine realization, free evaluation and finite Moore–Penrose convention](../claims/Yin_C_F0722_v1.md#statement) for
\[
        M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
        \qquad R(W)=D(W)-C(W)Q(W)^\dagger B(W).
\]
Use free standard semicirculars in a finite von Neumann algebra with faithful normal trace and assume \(Q\) injective there, with the affiliated inverse in the free evaluation.
Use arbitrary strict flags, repeated factors and extensions of the [three groups](../claims/Yin_C_F0621_v1.md#border) of orders \(q,m+q,q\) for denominator and output orders \(q,m\), respectively.
For \(g\) letters keep the [array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) with zero diagonal, qualitative (L-off), arbitrary coupling across sizes and upper entries \(\chi_{ik,j}X_{ik,j}\).
Here the \(X_{ik,j}\) for \(i<k\) are independent centered real entries of variance \(1/n\), and \(|\chi_{ik,j}|=1\) are deterministic.
Reflect \(\chi\) by conjugation and \(X\) by symmetry on reversing two different sites.

For each size choose signs \(\sigma_j\), a deterministic set \(D_*\) of \(n-o(n)\) sites and an anchor \(o\in D_*\).
Set
\[
 q_{ik,j}=\sigma_j\bar\chi_{ik,j}/\chi_{ik,j}\quad(i\ne k),
 \qquad q_{ii,j}=1,\qquad h_j(i)=q_{io,j}.
\]
Thus \(q_{ki,j}=\bar q_{ik,j}\) and \(h_j(o)=1\).
In particular \(q_{ii,j}\) is a convention for channel expressions, independent of the zero diagonal of the actual letters.
Use \(h_0=1\) in the following function spaces on \(D_*\),
\[
 \begin{split}
 \mathcal U&=\operatorname{span}\{\bar h_a:0\le a\le g\},\\
 \mathcal P&=\operatorname{span}\{h_b\bar h_a:0\le a,b\le g\},\\
 \mathcal H_{lj}&=\mathcal U+q_{\cdot l,j}\mathcal U,\qquad
 \mathcal D_{lkj}=\operatorname{span}\{q_{\cdot l,j},q_{\cdot k,j}\}.
 \end{split}
\]
Require one constant \(C_*\) such that for every \(l,k\in D_*\), \(1\le j\le g\), and every function in **each** of \(\mathcal P,\mathcal H_{lj},\mathcal D_{lkj}\) we have
\[
        \max_{i\in D_*}|f(i)|\ \le\
                   C_* \left(\frac1n\sum_{i\in D_*}|f(i)|^2\right)^{1/2}.
                                                               \tag{1}
\]
Only the separate spaces are tested.
There is no lower bound for the smallest nonzero singular value of the displayed lists of generators.
In particular a column can contain a phase difference of size \(e^{-n^2}\), while another letter can be exactly synchronized.

Under (1) the proposed conclusion is weak convergence in probability of the empirical eigenvalue probabilities of \(R(W)\) to the Brown measure of the free evaluation, through all sizes with the given coupling.
Use algebraic multiplicity, mass \(1/(mn)\) and normalized free output trace.
The mean probabilities converge weakly.
Subtracting the respective unit disk averages from the logarithmic potentials, we get convergence in every finite local \(L^v\), \(v\ge1\), in probability and in all positive finite moments of the norm errors.
We give a proof for verification.

<a id="example"></a>
## An example with a growing number of phase patterns

To see some scope of (1), take \(D_*=[n]\), \(o=1\), fixed integers \(b_j\), and
\[
       h_j(i)=\exp(2\pi\mathrm i b_j(i-1)/n),\qquad
       q_{ik,j}=h_j(i)\bar h_j(k)\exp(\mathrm i a_{nj}s_{ik,j}).
                                                               \tag{2}
\]
The \(a_{nj}\) are arbitrary real numbers.
Put \(s_{ik,j}=-s_{ki,j}\), zero at equality or on pairs meeting \(o\), with the other upper values in \(\{-1,0,1\}\).
These specifications give physical phases by choosing square roots of \(\sigma_j/q_{ik,j}\) on the upper pairs.
One can take deterministic arrays of signs and zeroes with (1) uniformly over all choices of the \(a_{nj}\).

Indeed choose the free upper values independently and uniformly on the indicated three symbols.
For every pair of distinct columns \(l,k\ne o\) in one letter, split the rows by the ordered pair of symbols in the two columns.
On the rows off \(\{o,l,k\}\) these pairs are independent uniform choices from nine possibilities.
Use the analogous three choices if only one free column is involved and the one cell for no free column.
The compulsory symbol patterns on the exceptional rows are among the same possibilities.
On each cell every tested function is a trigonometric polynomial of frequencies bounded in terms of the \(b_j\) alone.
For each required frequency difference the normalized sum of its exponentials over a cell differs from its frequency mean times the cell probability by \(o(1)\), simultaneously, with probability tending to one.
For example the exponential Markov bound on each centered real or imaginary sum gives \(2\exp(-c n^{1/2})\) at error \(n^{-1/4}\), using the bound \(\mathbb E e^{tY}\le e^{C t^2}\) for a bounded centered summand and \(|t|\le1\) by Taylor expansion.
The exceptional rows cost \(O(1/n)\), and a polynomial union bound suffices.
The character Gram matrix on each cell divided by \(n\) therefore dominates a fixed positive multiple of identity, by orthogonality on the whole cyclic grid.
This bounds the sup norm on that cell, including the compulsory rows, by a fixed multiple of its normalized square norm.
Fix successful arrays.
They allow \(n\) distinct site phases in one letter and independent choices of the pattern on the other pairs.
For example take \(b_1=1\), \(a_{n1}=e^{-n^2}\).
The columns from sites other than \(o\) are all distinct even up to constant multiples for large sizes, since pairs of such columns have every symbol combination.

<a id="paths"></a>
## Paired maps and active coordinates

Use the [fixed signed coordinates](../claims/Yin_C_F0653_v1.md#signed) \(A_0,\ldots,A_g\) of the physical pencil and \(B_j=\sigma_j A_j^{\mathsf T}\), \(\sigma_0=1\).
Take \(Z_j=\sigma_j W_j^{\mathsf T}\), so \((Z_j)_{ik}=q_{ik,j}(W_j)_{ik}\).
We work after a subsequence fixing the signs, on the usual regular compact regions on each sheet of a finite extension of the spectral level field.
Use the finite additional exclusions for the fixed bases, simple types and inverse substitutions below.
Put \(N_0=(A_0,B_0)\), \(N_j=(A_j,B_j)\), denoting block diagonal pairs by parentheses.
Set
\[
  \tau_j=\max_{i,k\in D_*}|q_{ik,j}-h_j(i)\bar h_j(k)| .
\]
For any \(i,k\in D_*\) use maps from the input at \(k\) to the output at \(i\),
\[
 \begin{split}
      N_{j,ik}&=(A_j,h_j(i)\bar h_j(k) B_j),\\
      \Gamma_{j,ik}&=(0,\tau_j B_j),\\
      M_{j,ik}&=(A_j,q_{ik,j} B_j).
 \end{split}                                                       \tag{3}
\]
The last is the first plus a multiple of the second of modulus at most one, with zero multiplier at \(\tau_j=0\).
Use \(N_0\) at a single site, the local blocks \(F_{ab}\) of the inverse of the simultaneous substitution
\[
             \mathcal V=N_0\otimes I+\sum_{j>0}N_j\otimes U_j ,
\]
and local identities.
The \(U_j\) are the [fixed auxiliary matrices](../claims/Yin_C_F0653_v1.md#flip).
Products respect the two kinds of spaces and all endpoint sites, with target index first.
Bounded expressions use fixed length and count bounds with bounded coefficients.
The flip \(\Phi\) is transpose with exchange of the orientations, reversing the sites.
One has
\[
       \Phi(N_{j,ik})=\sigma_j h_j(i)\bar h_j(k)N_{j,ki},\qquad
       \Phi(\Gamma_{j,ik})
           =\sigma_j\big(\tau_j N_{j,ki}-h_j(k)\bar h_j(i)\Gamma_{j,ki}\big).
\]
For the flip of an inverse block use the [local change of substitution](../claims/Yin_C_F0707_v1.md#paths).
Thus flip preserves bounded expressions.
All components belong to the fixed individual spaces in the respective orientations.

One consequence of (1), also for conjugate spaces, is the following extension rule.
If \(|f|\le L\) outside \(\epsilon n\) sites for \(f\) in one tested space and \(\epsilon<(2C_*^2)^{-1}\), then \(\max|f|\le 2C_* L\), by splitting the sum in (1).
The same holds for vector values by testing unit functionals.
In particular choose a maximum volume basis of the rows of the fixed list defining \(\mathcal P\) on any such complement.
Every row on \(D_*\) has expansion coefficients of modulus at most \(2C_*\), by applying the rule to each coefficient as a function of the row.
The choice depends only on the profiles and the complement.

For product lists at the anchor \(o\) take this row basis on \(D_*\), adding \(o\) to its set of sites.
All intermediate sites may be chosen among the resulting bounded number.
Indeed first expand the last kind of map in (3) by the first two.
At each intermediate occurrence of a site between successive crossings the dependence on that site alone is through \(\mathcal P\).
It comes from at most one entering and one leaving ratio in (3), with the intervening local factors independent of the site.
Local noises \(N_j=N_{j,ii}\) can always be kept local.
The labels of distinct intermediate occurrences can be chosen independently since crossings are allowed between every two sites, also at equality.
Expand each occurrence using the basis.
On this finite set use the [polynomial generating lists](../claims/Yin_C_F0695_v1.md#lists), representing maps by blocks with the indicated endpoints and adjoining the endpoint projections.
Project the resulting lists onto any fixed endpoints.
Thus every additional bounded product has a bounded expansion, even at rank drops.
Only fixed lists of rational formulas with a common bounded degree clearing are used at \(o\).
The site choices for these lists are independent of level and sample.

<a id="projection"></a>
## A decomposition on the active layers only

Let \(J\) insert the nonconstant slots in the three groups, of total order \(a\).
All are in the middle group.
Write \(\mathbf J=\operatorname{diag}(J,J)\), \(\Pi=\mathbf J\mathbf J^{\mathsf T}\).
For \(a=0\) use the [empty comparison](../claims/Yin_C_F0627_v1.md#assembly), so suppose \(a>0\).
There are local terminal maps \(T_j\) from output to input such that
\[
   E_j=T_j N_j,\qquad E_j E_k=\delta_{jk} E_j,\qquad
   e=\sum_j E_j,\qquad e^2=e,
                    \quad \operatorname{diag}_{\rm flag}e=\Pi .      \tag{4}
\]
Here the last equality specifies the successive diagonal blocks in each flag.
The maps are the same at every site and use only \(F_{ab},N_j,N_0\).

Modify [the decomposition into idempotents](../claims/Yin_C_F0759_v1.md#frames) as follows.
Start with \(Q_0=I\) on the full input.
At each step choose the terminal sum \(T'_j\) in that argument to be **zero on all constant diagonal types**.
On the active types prescribe \(Q_{j-1}T'_j N_j Q_{j-1}\) to project onto a complement of the kernel of \(N_j\) on the remaining intersection of the preceding kernels, killing the kernel of \(Q_{j-1}\).
This is possible by [simultaneous diagonal density](../claims/Yin_C_F0628_v1.md#actions), choosing the prescriptions on representatives and transporting to equivalent copies.
The constant and nonconstant types are inequivalent.
Use the polynomial spectral projection \(P'_j\) for the eigenvalue one in that matrix, with zero constant term, and put \(Q_j=Q_{j-1}-P'_j\).
The two spectral values on the diagonal layers are zero and one.
Taking the polynomial congruent to zero and one with multiplicities at least the full order gives the projection on the full triangular matrix, in the \(Q_{j-1}\) corner.
Consequently the \(P'_j\) and \(Q_g\) are pairwise annihilating idempotents summing to identity.
On active diagonal layers the intersection after the last step is zero by joint noise injectivity, and on every constant layer \(Q_g\) has identity diagonal.

Use the invertible local input map
\[
               M=Q_g+\sum_j P'_j T'_j N_j,\qquad
               T_j=M^{-1}P'_j T'_j .
\]
On an active diagonal layer a vector in the kernel of \(M\) lies successively in the kernels of the \(N_j\), by left multiplication by \(P'_j\) and the projection prescription on the preceding intersection.
On every constant diagonal layer \(M\) is identity.
This proves invertibility, and the characteristic polynomial gives bounded expressions for its inverse after the fixed exclusions.
Now \(E_j=M^{-1}P'_j M\), proving (4).
All normalizations are fixed field calculations, with no small phase in a denominator.

Put \(p=\Phi(e)\) on output and write
\[
       L_i=\sum_j T_j N_{j,oi}
                  =\left(e^+,\sum_j\bar h_j(i) E_j^-\right),
       \qquad
       L_i'=\sum_j T_j N_{j,io}
                  =\left(e^+,\sum_j h_j(i) E_j^-\right).              \tag{5}
\]
The local \(T_j\) are taken at the target of the crossing.
Both crossings in this formula are physical, since \(N_{j,oi}=M_{j,oi}\) and \(N_{j,io}=M_{j,io}\).
The two products \(L_i L_i'\) and \(L_i'L_i\) equal \(e\) at the respective sites by (4).
We will never use an inverse on the silent summands.

Take the four spaces of paths at \(o\) on the \(e,p\) corners, sandwiching the finite lists above by the appropriate two idempotents.
This gives the bounded input and output actions, the forward maps and the terminal maps on these corners.
Their products and flips have bounded expansions by the construction.
The [invertible marked map on these spaces](../claims/Yin_C_F0707_v1.md#directions) is obtained at \(o\) by the same diagonal prescription, since \(e,p\) have exactly the active diagonal blocks.
More explicitly, a combination of local forward products through a nonzero noise on each active type can be made invertible on every diagonal copy simultaneously by diagonal density.
Sandwich it by \(p,e\).
Choose a reverse map in the same way, and invert their product in the active input corner by its characteristic polynomial there.
All these choices concern the fixed local tuple at \(o\).

Use the site changes
\[
 \begin{split}
    S_o&=e\Pi+(I-e)(I-\Pi),\\
    S_i&=L_i' S_o\Pi+(I-e)(I-\Pi),\qquad
    \mathcal B_i=\Phi(S_i).
 \end{split}                                                       \tag{6}
\]
They are invertible triangular changes with identity diagonal blocks on the constant layers.
In fact
\[
    S_i^{-1}=\Pi S_o^{-1} L_i+(I-\Pi)S_o^{-1}(I-e)
\]
by (5) and \(S_o\Pi S_o^{-1}=e\).
On each active diagonal block \(L_i,L_i'\) have determinant of modulus one by the direct sum of the idempotent ranges in (4).
In particular \(S_i^+=S_o^+\).
Extend (6) to omitted sites by assigning all \(h_j=1\) there.
All changes and inverses are bounded in their fixed individual algebras, since \(\Pi\) is the original numerical active selector in the [fixed individual spaces](../claims/Yin_C_F0694_v1.md#fixed).
They have a common clearing of bounded degree independent of the number of sites, and the active insertion and extraction depend only on \(1,h_j,\bar h_j\), as required by [the simultaneous stack estimate](../claims/Yin_C_F0757_v1.md#statement).

<a id="most"></a>
## Moving up to the last physical letter

Take the two physical lists on **all** \(n\) sites, in the fixed channel coordinates, and stack any fixed number of solution columns at a site as \(x_l,y_l\).
In each orientation allow arbitrary forces on a bounded number of sites and the independent full Gaussian columns of the [transverse border](../claims/Yin_C_F0623_v1.md#certificates), with deterministic sublinear upper widths dominating the actual width in probability.
We use also the case of no sparse forces with a fixed number of independent probe columns multiplied by deterministic \(1,h_j,\bar h_j\) and a common site mask.
The mask will vanish on the reserve specified below.
All forces are taken with arbitrary coefficients in the indicated spaces, using coordinate copies.
The two lists solve the equations with \(A(W),B(Z)\), respectively.
For arbitrary rows \(\rho,\upsilon\) on the stacks put
\[
           s_l(C)=\rho C x_l,\qquad y_l'(E)=\upsilon E y_l,
      \qquad
           \phi_l(H,p')=s_l(H^+)+p' y_l'(H^-) .
\]
Channel matrices are repeated on the stacks.
Write \(\psi_l(T,p')\) for the corresponding sum on the two forces with terminal maps \(T^\pm\) and \(\psi_{{\rm sp},l}\) for its sparse part.
Use phase lists \(p_l\) given by \(1,\bar h_j(l)\) or \(q_{il,j}\) for fixed \(i\in D_*\), extending by arbitrary deterministic unit scalars on \(D_*^c\).
The prime on \(p'\) denotes a scalar argument.

Fix \(h=(\log n)^3\).
Suppose that on \(J_0\subset D_*\) missing at most \(\eta n\) of all sites,
\[
      \operatorname{dist}\left((s_l(I)+p_l y'_l(I))_{l\in J_0},Z_0\right)
                                                   \le\theta .        \tag{7}
\]
Here \(\theta>0\), and \(Z_0=0\) or is a [prediction space from the incident records](../claims/Yin_C_F0755_v1.md#menu).
At each fixed choice of bounds its dimension is bounded and the menu has size \(\exp(O(n))\), specified for each exposed set of \(o(n)\) centers by the independent specifications and the incident records.
For every sufficiently small fixed \(\delta>0\) and bounded path lengths there is a sufficiently small fixed \(\eta>0\) giving the following estimate with probability tending to one at a prescribed regular level, simultaneously for these tests.
Outside at most \(\delta n\) sites \(l\) we have
\[
       |\phi_l(T_{ri}M_{j,il},p_r)|\le \theta e^{C h}
             \quad (r,i\in D_*,\ j>0).                               \tag{8}
\]
Here \(T_{ri}\) is a bounded sum of terminal products from output \(i\) to input \(r\), each with at least one crossing from (3).
A crossing is allowed at equal sites.
It also gives no individual estimate on a bare final \(\Gamma_{j,il}\).
All constants are taken at fixed dimensions, cut tolerances and compact regions.
The allowable missed fraction \(\eta\) can be taken independently of fixed prediction dimensions and fixed exponential menu rates.

<a id="first"></a>
### The two variations at a typical column

Use the [individual spaces and their first two noise powers](../claims/Yin_C_F0688_v1.md#algebra).
In particular \(\mathscr R,\mathscr T,\mathscr Q\) denote the input, terminal and forward spaces of the unprimed tuple.
Use primes on the spaces of the other orientation.
For the \(k\)-th noise power \(\mathscr J_k\) of \(\mathscr R\) write \(\mathscr Q_k\) for the corresponding output space, and \(P_{k,j} C=A_j C\) from \(\mathscr J_k\) to \(\mathscr Q_k\).
For \(f\in(\mathscr R')^*\) put \((V_j f)(T)=f(T B_j)\), \(t f=f(I)\).
All stars on these spaces denote complex linear duals.
The facts used are
\[
 \begin{split}
   &\mathscr Q_1=\operatorname{span}_{j>0}\{A_j\}+\mathscr Q_2,
       \qquad \mathscr Q_2=\sum_{j>0} A_j\mathscr J_1,\\
   &\mathscr R'=\mathbb C I+\sum_{j>0}\mathscr T' B_j .
 \end{split}
\]
The last equality gives a joint lower bound for \(t,V_j,\ j>0\), including the observation.
Use the inverse repairs at \(1/n\) of \(P_k(W),P'_k(Z),V(Z)\), denoted by \(G_k,G'_k,G_V\).
They cost sublinear rank by the [singular law argument](../claims/Yin_C_F0631_v1.md#observability), since all these systems have invertible substitutions.
This argument and the localized source estimate there use no restriction on the multiplicities of the simple factors.
Every simple type occurring here comes from the fixed full tuple by the [normalized left and right module calculation](../claims/Yin_C_F0683_v1.md#regular), with the first two powers in place of its full left module.

For clarity, fix a desired arbitrarily small exceptional fraction of \(l\)'s and a desired arbitrarily small rank fraction in each of the next conclusions.
In the next calculations \(\doteq\) permits the prescribed rank loss times \(n\) and norm error \(\theta e^{C h}\).
One takes the preceding rank fractions sufficiently small before any fixed number of rank additions.
The tolerances successively required as inputs can all be met by decreasing \(\eta\).
For each retained \(l\) the [first power comparison (12)–(13)](../claims/Yin_C_F0688_v1.md#first) gives site-diagonal maps
\[
       R_i:\mathscr J_1\longrightarrow(\mathscr R')^*,
       \qquad D_i:\mathscr Q_1\longrightarrow(\mathscr T')^*
\]
depending on \(l\), with
\[
 \begin{split}
        V(Z)R&\doteq D P_1(W),\\
        p_i t R_i(C)&=s_l(C)+O(\theta e^{C h}),\\
        (D_i A_j)(T)&=-q_{il,j}\,y_l'(T B_j)+O(\theta e^{C h})
                                                   \qquad (j>0).
 \end{split}                                                       \tag{9}
\]
The last two assertions hold off an arbitrarily small fixed fraction of \(i\)'s, on unit arguments in the fixed bases.
In particular the order is \(q_{il,j}\), whether \(i<l\) or \(i>l\).

Here are details on applying these variations with (7).
They concern the proof **before** its comparison with a common signed middle type.

* The [individual estimate (6) on the first power](../claims/Yin_C_F0688_v1.md#second) uses only a fixed observation fraction for the individual trace system.
  Its space of noise rows is exactly \(\mathscr J_1\).
  Retain the full equations and allow the prescribed independent columns as translations.
  For a fixed mask the terms on these columns are old in the projected estimate, with dimension \(o(n)\).
  In the cap test take the union over all masks by increasing the copy count in [the linear row test](../claims/Yin_C_F0700_v1.md#cap), then decreasing the fixed fraction of large coordinates in its pattern count.
  The projected estimate has the same arbitrary fixed exponential rate by its [projected row argument](../claims/Yin_C_F0700_v1.md#statement), before taking the union over the \(2^n\) masks.
  No mask-dependent force is needed when \(Z_0=0\) and there are sparse forces.
  The maximum volume argument of (6) therefore gives its simultaneous assertion for the individual columns.
  That calculation uses no equality between the two orientations.
* Write \(\mathsf p=\operatorname{diag}(p_i)\).
  For the [one-sided source variation (7)](../claims/Yin_C_F0688_v1.md#second) use the output count from \(\mathscr Q_2=\sum A_j\mathscr J_1\).
  In the [projection on the old variables](../claims/Yin_C_F0631_v1.md#transport) adjoin the coordinate axes on \(J_0^c\) and \(Z_0\) extended by zero.
  In its inclusion (5) the extra dimension is at most \(\eta n+\dim Z_0\).
  Keep the full \(tG_V\) in that inclusion.
  Thus the missed sites are charged in rank here, and all later localizations still have the observation on the full square.
  In particular the [localized lower bound (3)](../claims/Yin_C_F0631_v1.md#observability) uses the noises together with \(t\), even on those sites.
  The interpolation before localization applies on source sets with the exposed menu centers removed, losing only \(o(n)\) rows and columns.
  It gives \(s_l G_2\doteq\mathsf p\,tG_V D_2\) for a site-diagonal \(D_2\) on \(\mathscr Q_2\).
* The [simultaneous variation at one column (8)](../claims/Yin_C_F0688_v1.md#pair) gives
  \[
            s_l G_1 A_j+\mathsf p\, y_l' G'_1 B_j
                                  \operatorname{diag}_i(q_{il,j})
                                                      \doteq0 .
  \]
  At a row \(i\) its derivative in the tested column has components \(A_jx_l\) and \(q_{il,j}B_jy_l\).
  The normalization by the physical increment in that row is valid off the \(o(n^2)\) failed candidate positions of the [internal experiment](../claims/Yin_C_F0631_v1.md#fresh).
  In that proof the rank is first tested at a prescribed positive fraction \(\nu\).
  Discarding \(J_0^c\) in the observed variation costs at most \(\eta n\) in that rank.
  Use the successful prediction coefficients on \(J_0\) as \(\dim Z_0\) additional old scalar variables in the exact corrected equations of the [interpolation count](../claims/Yin_C_F0688_v1.md#interpolation).
  Surjectivity onto the selected scalar rows is unchanged since these coefficients can be held fixed in the correction.
  The old variables added for the independent columns and the losses from removing the exposed menu centers before forming the rectangle are \(o(n)\).
  Taking \(\eta\) below a sufficiently small multiple of \(\nu\) leaves a positive linear saving in the old variables.
  For the one-sided and simultaneous variations take the interpolation degree after the prescribed exponential rate for all set choices and fixed menus, and the small fresh fraction after that degree, as in the two counts.
  The rank tolerances precede these choices.
  The menu at fixed exposed centers uses only records incident to them, so the remaining unordered pairs used in the count keep their original laws.
  This uses a union over choices before any selection of a positive section.
* Complete the basis of \(\mathscr Q_2\) by single \(A_j\)'s as in [the assembly on the first power](../claims/Yin_C_F0688_v1.md#first).
  The embedding \(C\mapsto[E\mapsto y_l'(E C)]\) from \(\mathscr J_1'\) intertwines the primed system into \(V\), with the corresponding output embedding.
  It replaces the primed term by \(\mathsf p\,t G_V(V_j y_l')\operatorname{diag}_i(q_{il,j})\) modulo the inverse repair ranks.
  The same restriction argument identifies the unprimed second power in the first power.
  Use \(D_2\) on the original basis and \(-q_{il,j}V_j y_l'\) on the added elements.
  This gives \(s_lG_1\doteq\mathsf p\,tG_V D\), and localization on finitely many cells gives the last line of (9) also for the other \(j\)'s.
  The [transfer on inputs](../claims/Yin_C_F0631_v1.md#inputs) gives the first two lines.
  In taking fixed rank tolerances one uses the tight singular bounds at each preceding required rank tolerance, cutting any additional large directions first at a fixed constant for that tolerance.
  For example \(D/\|s_l|_{\mathscr J_1}\|\) has such bounds from the full observed inverse on the finitely many cells when the denominator exceeds \(\theta e^{8192h}\).
  Below this threshold use the zero replacement there.
  The [linear precision of the filter](../claims/Yin_C_F0671_v1.md#transport) applies after normalizing the larger row, with the same threshold \(e^{5000h}\theta/\|s_l|_{\mathscr J_1}\|\) as in the assembly.
  Thus only \(\theta e^{C h}\) is lost on restoring its size.
  The initial fixed exponential form of the threshold in those variations is immaterial by common rescaling of the two rows, since (7) uses a linear subspace.

The simultaneous estimates at prescribed fractions suffice here.
Equivalently, if for every decreasing missed fraction the proposed (8) failed with probability bounded below along arbitrarily large sizes at a fixed \(\delta\), one could choose those sizes sufficiently late for all the preceding estimates at successively smaller rank and exception tolerances, with the fixed menu constants at each stage.
Then the rank losses in (9) would be sublinear and the exceptional fractions there would tend to zero.
The proof below controls (8) on such a sequence using only fixed multiples of \(h\) in the precision.
One may take the constant large at a fixed stage, since all interpolation estimates precede the final derivative scale.
In particular no bound on a transfer map enters the estimates on a site where its scalar identities hold.

<a id="move"></a>
### Consequences of the rank relation for the individual colors

For a retained \(l\) write
\[
             u_i(C,E)=(R_i C)(E),\qquad v_i(Q,T)=(D_i Q)(T).
\]
The [validation of the site maps](../claims/Yin_C_F0671_v1.md#validation) in the [version before signing](../claims/Yin_C_F0674_v1.md#sites) gives
\[
        v_i(A_j C,T)=q_{ik,j}\,u_k(C,T B_j)+O(\theta e^{C h})          \tag{10}
\]
off an arbitrarily small fixed fraction of ordered pairs, on \(C\in\mathscr J_1,\ T\in\mathscr T'\) in fixed bases.
Indeed the first line of (9) is a full square comparison, and every nonzero change in a given position has the same phase ratio.
The scalar multipliers in the validation test can have arbitrary size, using homogeneity if its threshold is outside the small range.

For one color and one pair of basis arguments put \(U_i=v_i(A_j C,T)\), \(V_k=u_k(C,T B_j)\).
Call a column good when it has fewer failures than a small fixed fraction of the rows of \(D_*\).
By (10) the fraction of bad columns can be made arbitrarily small.
Fix a good column \(k\).
For every good column \(l'\) the function
\[
                    q_{ik,j} V_k-q_{il',j} V_{l'}
\]
of \(i\) is small outside the two exceptional row sets.
Here and in this calculation small means at most \(\theta e^{C h}\), increasing the constant at fixed steps.
The extension rule for \(\mathcal D_{kl'j}\) gives the bound on **all** of \(D_*\).
Evaluation at \(o\) gives \(V_{l'}=h_j(l') d_j+O(\theta e^{C h})\) with \(d_j=\bar h_j(k)V_k\).
Consequently, for each fixed \(i\), the function
\[
                   q_{ik,j} V_k-q_{il',j}h_j(l') d_j
\]
of \(l'\) is small on the good columns and belongs to \(\overline{\mathcal H_{ij}}\).
It is therefore small on all of \(D_*\).
Setting \(l'=o\) and then taking the maximum over both sites proves
\[
 \begin{split}
       \tau_j |d_j|&\le\theta e^{C h},\\
       v_i(A_j C,T)&=h_j(i)d_j+O(\theta e^{C h}),\\
       u_i(C,T B_j)&=h_j(i)d_j+O(\theta e^{C h}).
 \end{split}                                                       \tag{11}
\]
The last two estimates initially omit an arbitrarily small fraction of \(i\)'s.
In the second line use (10) for the fixed good \(k\).
Work with common good sets over the fixed bases and colors and extend \(d_j\) bilinearly.
In particular this calculation compares \(q\) to an exact site ratio at **absolute** precision, with no bound assumed on the unknown bilinear forms.

On the square of the remaining sites the off-diagonal entries in the first relation of (9) are small by (11), even at a pair not tested by (10).
For the contribution of color \(j\) use the bound for \((q_{ik,j}h_j(k)-h_j(i))d_j\), then the polynomial bound on all entries of the arrays, valid with probability tending to one by the second moments.
The off-diagonal matrix therefore has norm at most \(\theta e^{C h}\).
The diagonal is
\[
                     u_i(C,T B_0)-v_i(A_0 C,T).
\]
It is small off another arbitrarily small fraction of sites, by the rank bound and the zero physical diagonals.
This argument does not fit a diagonal to an untested rare discrepancy.
It uses the uniform control in (11) on the retained square.

On the common remaining sites we have, for every generator \(L_{ik}\) from input to output,
\[
            v_i(L^+_{ik} C,T)=u_k(C,T L^-_{ik})+O(\theta e^{C h}).
                                                                      \tag{12}
\]
This includes each \(\Gamma\) by the first line of (11).
For a local inverse block \(F\) the identity is
\[
            u_i(F^+ Q,E)=v_i(Q,E F^-)+O(\theta e^{C h})
               \quad(Q\in\mathscr Q_1,\ E\in\mathscr R').
\]
Indeed sum (12) on the local substitution with the auxiliary indices as in [the inverse step](../claims/Yin_C_F0683_v1.md#move), inserting its inverse on both arguments.
The inverse blocks take \(\mathscr Q_1\) into \(\mathscr J_1\) on the left and \(\mathscr R'\) into \(\mathscr T'\) on the right, and each next forward coefficient reverses these changes.
Thus no step needs the full identity in the first argument.
Moving a product from the anchor of the observation to the site of \(A_j\) gives
\[
  s_l(T_{ri}^+ A_j)
       =p_r\,v_i(A_j,T_{ri}^-)+O(\theta e^{C h})
       =-p_r q_{il,j}\,y_l'(T_{ri}^-B_j)+O(\theta e^{C h})
\]
by the other two lines of (9).
This proves (8) for products whose sites are all good for this \(l\), with the terminal coefficient \(A_j\in\mathscr Q_1\) kept throughout.

For a product with crossings, first write it using the first two generators of (3).
Between crossings extend all intermediate site choices by the row basis for \(\mathcal P\) on the good sites.
For fixed \(i\) extend the starting observation site \(r\) by the extension rule, since the functions there are in \(\mathcal P\) for \(p_r=1,\bar h_k(r)\), and in \(\overline{\mathcal H_{sv}}\) for \(p_r=q_{sr,v}\).
Only one factor \(h_b(r)\) can arise from the first crossing on the left.
For the final site \(i\), with \(r\) fixed, the dependence is in \(\mathcal H_{lj}\), since at most one \(\bar h_a(i)\) precedes the final \(q_{il,j}\).
For a purely local inverse block at \(r=i\) with no crossing there would be no freedom to separate the two sites.
One can declare a designated local \(N_j\) or \(\Gamma_j\) to be a crossing at equality.
In particular the restriction is automatic for a terminal through (4) by expanding a spare copy of \(e\).
This completes the proof at the required sites.

<a id="exterior"></a>
## An exterior estimate with a different function space at every column

We give the scalar random estimate needed to pass from (8) to all ordinary sites.
For each \(l\in D_*,1\le j\le g\) take the space \(\mathcal H_{lj}\), or any deterministically prescribed space with the same bound (1) and bounded dimension \(b_0\).
Write \(u_{ljt}\) for an orthonormal basis with the normalized square norm in (1), so \(\sup|u_{ljt}|\le C_*\).
Use the actual dimension at each pair of indices and pad missing **inputs** by zero.
Allow a space \(\mathcal L\) of dimension \(o(n)\) prescribed by independent data and finitely many additional independent lists with a common arbitrary mask zero on the reserved rows.
Include a fixed finite set of deterministic profile multipliers on all these lists, still of sublinear total dimension.
The construction of the reserve and the omission may use \(\mathcal L\) but is independent of the additional masked lists.

There are a deterministic reserve \(A\subset D_*\) of \(o(n)\) sites, a switching index \(m_0\to\infty\), \(m_0=o(n)\), and a random \(T\supset D_*^c\) of \(o(n)\) sites in probability, chosen using only independent data and the records meeting \(A\), as follows.
For \(O=T^c\), take \(Y_{ljt}\) arbitrary scalar coefficients at \(l\in O\) and
\[
                 v_l^2=\sum_{j,t}|Y_{ljt}|^2 .
\]
One may simultaneously use row vectors of a common width, with \(v_l^2\) defined by summing the squared norms.
For \(J_1\subset O,\ k\le |J_1|\le4k\) put \(F_0=T\cup J_1\), let \(v_{(k)}\) be the \(k\)-th largest on \(J_1\), and set
\[
       z_i=\sum_{l\in O,j,t}(W_j)_{il}u_{ljt}(i)Y_{ljt}+d_i .
\]
On \(D_*\) the columns of \(d\) can be arbitrary in the sum of the independent spaces just specified and
\[
     \sum_{j,a}\operatorname{diag}(\bar h_a)
           \big(W_j\mathbb C^T+Z_j\mathbb C^T\big),\qquad 0\le a\le g .
                                                                  \tag{13}
\]
With probability tending to one, simultaneously,
\[
      \sum_{l\in O\setminus J_1} v_l^2+
                    \sum_{i\in A'\setminus F_0}\|z_i\|^2
                                      \ \ge\ c_k k\,v_{(k)}^2 .     \tag{14}
\]
Use \(A'=A\) for \(k\le m_0\) and \(A'=D_*\) for \(m_0<k\le\xi n\), with a fixed sufficiently small \(\xi>0\).
The stages can give \(1+c_k^{-1}\le C\log n\).

Here are the changes in the [two exterior ranges (7)](../claims/Yin_C_F0419_v1.md#exterior).
First take a fixed small \(\beta>0\) and \(A\) of size \(\lfloor\beta n\rfloor\) on which all the normalized bases have Gram matrices with eigenvalues between \(1/2\) and \(2\) in the norm divided by \(\sqrt{|A|}\).
Such a deterministic choice follows by independent Bernoulli sampling on \(D_*\) with expected count \(\lfloor\beta n\rfloor\).
Every relevant Gram entry and the count have exponentially small probability of a fixed positive fractional error, by the bounded exponential estimate used in (2).
Take the errors small compared with \(1/(b_0 C_*^2)\), then add or remove sites to attain the specified count using the uniform bound on the bases.
The same Gram lower bound holds on \(D_*\) itself.
Thus, for either set of rows, every unit scalar coefficient vector at one \(l,j\) has evaluated modulus bounded below by \(c>0\) on at least \(c|A'|\) rows, with \(c\) independent of \(\beta\).
This follows by splitting its squared norm and using the upper bound \(\sqrt{b_0}C_*\).
The same holds for vector coefficients by the squared Frobenius norm.

In the [copied-row test (4)–(6)](../claims/Yin_C_F0419_v1.md#direction) on a fixed support, use
\[
       a_{ilj}=\sum_t u_{ljt}(i)Y_{ljt},\qquad b_{ilj}=0
\]
on the ordinary columns, with the other inputs on omitted sites given by (13).
The direction weights of ordinary terms have modulus \(|a_{ilj}|\) for every nonzero difference.
For the probability estimate at fixed scalar parameters this is exactly the same concentration test.
The real dimension in the hyperplane count for the ordinary inputs is at most \(2g b_0\) times the support size, independently of the number of different function spaces.
On the reserve the additional masked lists vanish.
In the whole-set range take the union over \(2^n\) masks as in the cap test above.
One can first take the number of row copies large enough for these choices and then the upper fraction \(\xi\) sufficiently small.
Neither choice in that range uses \(\beta\).

For the first range take \(m_0=\lfloor\gamma n\rfloor\) for sufficiently small fixed \(\gamma\) compared with \(\beta\).
Adjoin successive disjoint violating \(J_1\)'s to the current omission until a first crossing of \(m_0\) added sites, starting with \(D_*^c\).
As in the cited proof, combine the violations after normalizing \(v_{(k)}=1\) by independent standard circular Gaussian columns, one per violation.
At least \(m_0/4\) distinct sites were among the selected large sites of their own violation.
For each of those sites choose a color with combined input row norm at least \(1/\sqrt g\) **in that violation**, before the Gaussian multiplication.
By the Gram bound its evaluated coefficient vector has norm at least \(c/\sqrt g\) on at least \(c|A|\) rows.
On these incidences the corresponding term of the combined scalar sum has Gaussian variance at least \(c^2/g\), since that violation has no omitted input at the selected site and every other violation has an independent Gaussian multiplier.
This applies equally to the combined coefficient of a direction of the difference when other violations use conjugates.
Thus the expectation of the squared modulus truncated at one is bounded below on these incidences.

The final support has at most \(6m_0\) sites.
Removing it from the rows loses at most \(6m_0\) rows per selected column.
The bad positions of the cutoff in the copied-row test have total \(o(n^2)\) for fixed \(\beta,\gamma\).
Consequently the expected sum of the directional energies over the tested good rows is at least \(c'|A|m_0\), for \(\gamma\) small enough.
Each energy is at most \(6gm_0\).
With probability bounded below in the auxiliary Gaussians at least \(\alpha |A|\) rows have energy \(\ge\alpha m_0\), for a fixed sufficiently small \(\alpha>0\).
This replaces a pointwise lower bound on every good row in the original argument.
The expected sum of the squared exterior input and output norms outside the final support is at most \(5 c_k m_0\), taking \(c_k\) constant on the first range.
As in that argument choose this constant small and use Markov's inequality together with the energy event.

Truncating ordinary inputs to the final support gives the copied-row test.
When restoring them use the [clipped estimate by the two triangles](../claims/Yin_C_F0399_v1.md#proof) on each of the fixed number of scalar matrices with entries \(u_{ljt}(i)(W_j)_{il}\), extended by zero as needed.
Indeed on either triangle the entries are independent, centered and have variance at most \(C_*^2/n\), which suffices for the [bounded differences proof](../claims/Yin_C_F0398_v1.md#spread) after division by \(C_*\).
There is no use of equality of the two triangular masks under reflection.
Thus the restored contribution can exceed half the detected threshold on at most \(\alpha |A|/8\) rows by choosing the exterior norm constant sufficiently small at the fixed \(\beta\).
This contradicts the small squared output and proves that an omission can be chosen before the crossing.
The first admissible omission in deterministic order is measurable by the simultaneous finite dimensional tests, or by density on strict violations.
For this choice its **definition** tests only the rows of the reserve and uses no clipped event or masked list.

For the whole-set range use the same energy proof on a single violating list with at least \(k\) large sites and a Gaussian column.
There the full support has size at most \(6k\), and \(k\ge m_0\) ensures the cutoff loss is negligible at each fixed stage.
Take \(\xi\) below the fixed row loss and hyperplane count allowances.
Use the copied-row tests simultaneously for all omitted sets of size at most \(2m_0\), with their columns (13) and all masks.
The restoration argument gives a constant independent of \(\beta,\gamma\) in this range.
Finally decrease \(\beta\) and then \(\gamma\) at sufficiently late stages that \(m_0\to\infty\), the inverse first constant is at most \(\log n\), and the losses and dimensions in the proof have their stated bounds.
This proves (14).

<a id="terminal"></a>
## From a physical last letter to all sites and the sparse forces

We now use (14) with the spaces \(\mathcal H_{lj}\).
Take the unmasked border lists and their products by \(1,\bar h_a\) as independent translations.
Include all additional probe lists with the multipliers \(1,h_a,\bar h_a\) and their products by \(1,\bar h_b\), masked to zero on \(A\).
Put \(O_1=O\setminus A\).
For the sparse case require that the bounded sparse supports be in \(O_1\) and that the projection onto the **unmasked** translation space including (13) have norm at most \(1/2\) on their union, restricting both to \(O\).
This excludes only \(o(n)\) sites by trace, since an individual squared projection length can be required to be below \(1/(4s)\) for a fixed support bound \(s\).
The test uses only the independent lists and records meeting \(T\), after choosing \(T\) on the reserve.
The selection of \(O_1\) uses no probes.

Use any fixed bounded prefix \(P_{ro}\) from input \(o\) to input \(r\).
Write \(\mathcal R_{\rm loc}\) for the local unital input algebra generated by the \(F_{ab}N_j\), \(j>0\).
It has a fixed word basis by the regular exclusions.
With \(P_{ro}\) common, use the following finite list of terminals as functions of \(i\),
\[
        T_{ri}=P_{ro} e C_0 F_{ab} N_{k,oi} C_1 F_{uv},
             \qquad k>0,\quad C_0,C_1\in\mathcal R_{\rm loc}.          \tag{15}
\]
Take \(C_0,C_1\) from a fixed basis including the unit and use bounded linear combinations.
Their components as functions of \(i\) are in \(\mathcal U\), with the first component constant.
At \(i=o\) this list includes in bounded span every \(P_{ro} e C F\) with \(C\in\mathcal R_{\rm loc}\) bounded in its basis and \(F\) a local inverse block.
Indeed write \(e=e^2\) and expand the second copy by (4), with \(T_j\) a bounded sum of local \(C'F'\)'s by [the local drift reduction](../claims/Yin_C_F0707_v1.md#paths).
This puts one \(N_k\) after the retained \(e\).

For every \(l\in D_*\) form the vector functions in the variable \(i\) with components
\[
            w_{lj,T}(i)=\phi_l(T_{ri}M_{j,il},p_r)
                       \qquad(j>0,\ T\text{ from (15)}).
                                                                  \tag{16}
\]
They belong to \(\mathcal H_{lj}\).
Let \(v_l\) be the Euclidean norm of all their normalized orthonormal coordinates together.
Their sup norms are at most \(C_*v_l\), and by (8) we have \(v_l\le \theta e^{C h}\) except on \(\delta n\) sites.
Crucially we also have
\[
                  |\phi_i(T_{ri}N_0,p_r)|\le C v_i
                                      \qquad(i\in D_*).              \tag{17}
\]
For this use \(F_{uv}N_0=\delta_{uv} I-\sum_{j,b}(U_j)_{bv}F_{ub}N_j\).
Each term ending in \(N_j\) is read by (16) at its own site, using \(q_{ii,j}=1\).
For the identity term expand \(C_1\) into local words.
If the word is positive, remove its last normalized noise and use the same reading, with the shortened product in (15).
If it is empty, the word ends with \(N_{k,oi}=M_{k,oi}\).
The preceding terminal is in (15) at \(o\) by the spare copy of the selector.
Use (16) at receiving site \(o\).
This proves (17) without solving for the two summands in a nearly cancelling \(w\).

The original solution equations give, exactly at \(i\in O\),
\[
      \phi_i(T_{ri}N_0,p_r)
            +\sum_{l\in O,j}(W_j)_{il}w_{lj,T}(i)
                    =\psi_{{\rm sp},i}(T_{ri},p_r)
                      \pmod{\text{the translations in (14)}}.       \tag{18}
\]
Indeed a column outside \(O\) enters with \(W_j\) or \(Z_j\) multiplied at the receiving site by an element of \(\mathcal U\), hence gives (13).
All original forces except the sparse part enter the prescribed independent lists with those same multipliers.
No paired map crossing a silent layer has been inverted.

Take \(\delta<\xi/3\) in (8) and let \(v_{(1)}\ge v_{(2)}\ge\cdots\) order the values on \(O\).
Apply (14) to the coefficients of (16) with \(J_1\) the top \(k\) sites, adding the bounded sparse supports in the second range.
They miss \(A\) in the first range, and in the second \(k\ge m_0\) makes the enlarged count at most \(4k\).
On the tested rows the translated outputs equal the negatives of the drift terms, so (17) gives
\[
        k c_k v_{(k)}^2\le C\sum_{d>k}v_{(d)}^2
                \qquad (1\le k\le\lfloor\xi n\rfloor).
\]
For \(F(k)=\theta^2+\sum_{d>k}v_{(d)}^2\) this gives \(F(k-1)\le(1+C/(k c_k))F(k)\).
The product costs \(e^{O((\log n)^2)}\) and the upper endpoint is bounded by \(\theta^2 e^{C h}\) using (8).
All \(v_l\) on \(O\) are therefore at most \(\theta e^{C h}\).
In (18) the whole ordinary sum is now small with this convention by the polynomial norm bound or by summing the entries individually.
Projecting off the translations and using the projection bound on the sparse support gives the same estimate on \(\psi_{{\rm sp},l}(T_{rl},p_r)\).
This last step is used only without probes.

In particular for \(r\in D_*,\,l\in O\), the estimates needed below are
\[
 \begin{split}
          |\phi_l(P_{ro} L_l,p_r)|&\le\theta e^{C h}
                           &&(P_{ro}e=P_{ro}),\\
          |\psi_{{\rm sp},l}(P_{ro} e C F\Phi(L_l'),p_r)|
                    &\le\theta e^{C h}
                           &&(C\in\mathcal R_{\rm loc}).
 \end{split}                                                       \tag{19}
\]
In the first line \(P_{ro}\) is any bounded input path with the indicated support.
By (5) its product is a sum with final \(M_{j,ol}\), preceded by \(P_{ro}e T_j\) in (15) at \(o\).
In the second line \(F\) is a local inverse block and the bounded input prefix can be arbitrary.
Indeed by (5) the product is a sum with \(P_{ro}e C F\) followed by \(N_{k,ol}\) and a local terminal \(\Phi(T_k)\), up to a unit scalar from the flip.
Each term belongs to the bounded span of (15).
This is why we leave a local selector before the last terminal in the next construction.

<a id="response"></a>
## The prescription at an alternative member

Take a letter \(j\) active on at least one nonconstant layer.
At \(o\) use the following finite list, with \(U,V\) from a fixed local terminal basis,
\[
            K=e U N_j e V p,\qquad K'=e U \Gamma_{j,oo} e V p .
                                                                  \tag{20}
\]
Then \(K'=(0,\tau_j K^-)\).
The rightmost terminal \(V p\) is a bounded sum of local \(C F\)'s.
Thus, after any bounded input prefix applied to either member of (20), the second estimate of (19) applies with the displayed second copy of \(e\) retained.
We will need only such prefixes.

Use the [two disjoint cuts](../claims/Yin_C_F0755_v1.md#pools) on available sites.
Take primary centers in the large set and primary leaves and secondary centers in the two small sets.
For a primary center \(h_*\) and signed change \(d=d_{h_*l}\) in its row, take the two identity drives at the changed leaf to have scalar values
\[
                a_l^+=\bar d,\qquad a_l^-=\sigma_j d,
                   \qquad a_l^-/a_l^+=q_{l h_*,j}.                    \tag{21}
\]
Use both physical directions of the changes, so that \(d\) at a lower entry is the conjugate of the change in the upper entry with the same sign.
Let \(X_i^\pm y\) be the resulting combinations of the actual identity responses for the bordered inverse and its ordinary transpose at the alternative, on \(b\) grouped axes with common parameter \(y\in\mathbb C^b\).
In particular \(x_l,y_l\) of (7) for this use stack all the solution matrices on those axes.
Write \(d_*=m+3q\).
Allow \(s_0\) common homogeneous conditions, at most \(m_1\) deletions and \(s_1\) additional rows on the prescribed supports with [the two-leaf assignment conventions](../claims/Yin_C_F0631_v1.md#changes).
Take \(b\ge 2d_*^2+s_0+m_1+s_1\).
The actual additional matrices at the two secondary leaves use \(s_1=2d_*^2\).

<a id="packets"></a>
### The primary alphabets

Each grouped axis at each chosen center will have disjoint support from the other axes there, and its changed leaves will represent the same
\[
                 m_\lambda=(h_1(\lambda),\ldots,h_g(\lambda),1)
\]
by a bounded combination of their \(m_l\)'s.
We recall how to arrange this with the [primary box bound](../claims/Yin_C_F0630_v1.md#grids).
First fix \(b\), the number of selected primary rows and the number of Boolean positions before the [maximum grouping](../claims/Yin_C_F0720_v1.md#corner).
The number of positions depends on the number of stars, the rank of a single star and the polynomial degrees.
Changing an entire packet of leaves at one position still has only one row and one column.
Take an error fraction \(\epsilon_2\) smaller than the primary pool fraction divided by twice the total number of packets used in both words on all those rows.

By the [packing argument for center vectors](../claims/Yin_C_F0755_v1.md#centers) with the two sets exchanged, on all but an arbitrarily small prescribed fraction of primary rows any independent list of \(m_l\)'s missing \(\epsilon_2 n\) leaves of the pool in its coefficient bounds of one has at least \(c n\) eligible neighbors among its misses, for fixed \(c>0\).
Take the cut tolerance sufficiently small and use these as good primary rows.
On a selected row condition on its degree and the ordered marks outside the prescribed packet positions, averaging under the original sampling.
The remaining symbols are a uniform injection from the eligible neighbors apart from \(O(b_n)\) exclusions, with \(b_n\to\infty,\ b_n\le\log n\) the mark parameter.
Use packets of a fixed length \(b_1\) as symbols.
For independent uniform draws the probability that a packet lacks a basis representing all but \(\epsilon_2 n\) leaves with coefficient moduli at most one is at most
\[
               \sum_{t=0}^{g+1}\binom{b_1}{t}(1-c/2)^{b_1-t}.
\]
Indeed a basis of maximum volume from the draws would then have every other draw avoiding its misses.
Replacing independent draws by injections costs \(O_{b_1}(1/n)\) at the finitely many positions.
The box inequality before discarding bad packets has a fixed positive lower bound independent of \(b_1\), since a uniform injection has the same one-corner law by averaging the exposed ordering and degree, followed by Jensen's inequality.
The good-degree lower bound eventually permits every fixed \(b_1\).
Take \(b_1\) sufficiently large that the union of packet failures costs less than half the box lower bound, allowing for the fixed number of row choices.
Thus the indicated representations hold on all packets and their common represented pool contains some \(\lambda\).
Use that \(\lambda\) before the final secondary section.
Each grouped axis changes at least one whole packet.
Availability uses the resulting fixed support bound in the projection test, and no further equations at an alternative are needed.

<a id="fresh"></a>
### The direction count with the physical noise at the first position

For either choice \(K\) in (20) define
\[
      K_{i\lambda}=L_i' K\Phi(L_\lambda'),\qquad
      K^*_{i\lambda}
        =\left(K^+_{i\lambda},
                \frac{h_j(\lambda)}{h_j(h_*)}K^-_{i\lambda}\right).
                                                                  \tag{22}
\]
The desired prescription is
\[
                    (X_i^+ y,X_i^- y)=K^*_{i\lambda}                 \tag{23}
\]
on the stated subspace of the axes with \(\|y\|\le e^{C h}\), except on an arbitrarily small prescribed fraction of sites, with the [reverse average for two additional leaves](../claims/Yin_C_F0696_v1.md#reverse).
We verify it for the original law before the sections.

Take the internal experiment in all letters.
At a tested row \(i\in D_*\), let
\[
             b_{il,v}=(d_{il,v} A_v x_l,\,
                                 \sigma_v\bar d_{il,v} B_v y_l).
\]
All but \(o(n)\) rows have the internal lower cutoff \(|d_{il,v}|\ge1/(2n)\) on all but a prescribed small fraction of \(l\)'s for every \(v\).
Suppose a row functional \((\lambda_+,\lambda_-)\) satisfies
\[
        \max_v |(\lambda_+,\lambda_-) b_{il,v}|\le\theta/(2n)
\]
off a sufficiently small fixed fraction of columns.
For each \(v\) apply (7) with \(p_r=q_{ir,v}\), \(\rho=\lambda_+ A_v,\ \upsilon=\lambda_- B_v,\ Z_0=0\), increasing the threshold to \(\sqrt n\,\theta\).
Use (19) and (21) at any changed leaf \(l\) of a given primary axis.
The sparse supports of the axes are disjoint, and the magnitude of the primary increment is at least \(1/(3n)\) by the [candidate cutoff](../claims/Yin_C_F0441_v1.md#sampling).
Consequently, restricting \(\lambda_\pm\) to this axis, we have
\[
    |\lambda_+ A_v H^+_{rl}
                 +q_{ir,v}q_{l h_*,j}\lambda_- B_v H^-_{rl}|
                                                 \le\theta e^{C h}    \tag{24}
\]
for \(H_{rl}=P_{ro}K\Phi(L_l')\) with any bounded input prefix from \(o\) to \(r\).
This uses precisely the final \(e V p\) in (20).
It holds for every \(r\in D_*\).
The pure minus choice gives the same estimate on \(\tau_j|\lambda_-B_v H^-_{rl}|\) for the first choice, since the two scalar phases have modulus one.
We can therefore replace \(q_{l h_*,j}\) by \(h_j(l)/h_j(h_*)\) in (24).
The dependence on \(l\) now lies in the span of \(m_l\), by the two components of \(\Phi(L_l')\) in (5).
The packet representation proves
\[
    |\lambda_+ A_v H^+_{r\lambda}
            +q_{ir,v}\tfrac{h_j(\lambda)}{h_j(h_*)}\lambda_- B_v H^-_{r\lambda}|
                                                \le\theta e^{C h}.    \tag{25}
\]

In particular (25) bounds the row on all \(M_{v,ir} K^*_{r\lambda}\), including \(i=r\).
It also bounds the drift \(N_0 K^*_{i\lambda}\).
To see this expand \(N_0 L_i'=\sum_k N_0 T_k N_{k,io}\) with \(T_k\) local at \(i\).
Each \(T_k\) is a sum of the \(C F\) used in (19).
On the left use \(N_0 F_{ab}=\delta_{ab}I-\sum_{v,t}(U_v)_{at}N_v F_{tb}\) at the first inverse of a product.
Each term now begins with \(N_v=M_{v,ii}\), with another local noise from the word if an inverse was cancelled, or with \(N_{k,io}=M_{k,io}\).
Everything after the first noise up to \(K\) is an admissible input prefix in (25), using \(r=i\) or \(r=o\), respectively.
This proves the assertion, including the common scalar multiplier in (22) which commutes with the paired actions.
No replacement of \(q_{ir,v}\) was made in (25).
In particular a noise acting only in a constant extension does not require the full output identity.

The fresh direction list at row \(i\) can be taken to consist of the drift images there and the physical noise images just bounded, padded on each axis.
For the latter use a maximum volume basis in \(r\in D_*\) of the row of profiles \(1,q_{ir,v},q_{ir,v} h_k(r)\), \(k>0\), for each \(i,v\).
Every other tested \(r\) has a bounded expansion by (5), (22).
The choice uses the deterministic phases alone.
If \(K_{i\lambda}^*\ne0\), at least one \(M_{v,ii} K_{i\lambda}^*\) is nonzero, since \(e K_{i\lambda}^*=K_{i\lambda}^*\) and \(e=\sum T_v N_v\).
Also \(K\ne0\) implies \(K_{i\lambda}^*\ne0\) at every \(i\), by the two inverses on the active corners in (5).
The contraposition of (25) now gives the [directional count for the actual fresh vectors](../claims/Yin_C_F0683_v1.md#fresh).
Take \(\theta\) equal to the largest absolute evaluation on the list times \(e^{-C' h}\) for a sufficiently large fixed \(C'\).
The zero maximum requires no test.

<a id="correction"></a>
### Interpolation for the response

Use [the single target correction](../claims/Yin_C_F0696_v1.md#correction) at sites of failure of (23).
At a proposed positive fraction of failures take a small positive fraction \(S_1\) of them away from the prescribed additional leaves, fixing deletions by a finite union.
At \(r\in S_1\) the dual row is normalized to take value one on \(K_{r\lambda}^*\), with entries of its residual on the \(b\) axes at most \(e^{-C_2 h}\) after subtraction of the homogeneous rows.
Use an upper cost \(e^{C_2 h}\) in testing failure.
Change the coefficient of \(K_{r\lambda}^*\) in each axis by the negative residual to correct these equations exactly.
This uses no lower norm bound on \(K_{r\lambda}^*\).

For the fresh sample in the [common span selection](../claims/Yin_C_F0631_v1.md#pilot) avoid \(S_1\), the additional leaves, the supports of the drives and \(D_*^c\).
Take the fraction of \(S_1\) small compared with the qualifying column fraction first.
The list just established lies in the stabilized fresh span on all retained interpolation rows, with the required count for the adaptive changes.
The image of a correction at \(r\) in the old equation on row \(i\in D_*\) is exactly the sum of its drift term for \(i=r\) and its physical noise terms
\[
                  (W_v)_{ir} M_{v,ir} K^*_{r\lambda}.
\]
Thus it belongs to that list span with polynomially bounded coefficients, by the profile basis at row \(i\) and the original polynomial entry bound.
The additional leaves see no change.
One can discard the rows outside \(D_*\), with only a sublinear rank cost.

For precision choose the derivative exponent in the [adaptive table test](../claims/Yin_C_F0631_v1.md#tables) to be a sufficiently large fixed multiple of \(h\) compared with the count just proved, and \(C_2\) larger still.
The perturbations of the projected residuals are within its allowances, with all complementary equations unchanged.
The complementary maps on the old variables have rank at least their sum of row ranks less \(2b d_*^2\) times the number of omitted and fresh columns and \(o(n)\), by sublinear physical nullity.
They vanish on the indicated scalar changes.
The [variable count](../claims/Yin_C_F0696_v1.md#count) therefore saves at least
\[
              (b-2d_*^2+1-s_0-m_1-s_1)|S_1|
\]
before charging the small fresh fraction, discarded interpolation rows and sublinear losses.
The differing \(K_{r\lambda}^*\) can each be completed by coordinate vectors, with only fixed choices per site.
The embeddings and graph formulas are rational of polynomial degree in a fixed number of common parameters, since (5) and (20)–(22) use fixed site data.
The old equations and changes are imposed as witness conditions, without conditioning on the verification of (25).
The [interpolation count](../claims/Yin_C_F0696_v1.md#interpolation) applies after choosing its degree for this fixed rank saving and the required exponential rate, then decreasing the fresh fraction.

For the reverse average use [the two-leaf calculation](../claims/Yin_C_F0696_v1.md#reverse) with mark probability \(b_n/n\).
At a good center the reverse weight of an ordered pair is bounded by \(C/(n b_n)\) times its present indicator for the relevant marked position.
Across the distinct centers in \(S_1\) the product of these indicators costs \((b_n/n)^{|S_1|}\) on the original product law.
The specified additional leaf records are kept old in the conditional interpolation.
The factor after summing choices of the two leaves is at most \((C n^2 (b_n/n)/(n b_n))^{|S_1|}\).
Use the relaxed degree ranges of [the disjoint cuts](../claims/Yin_C_F0755_v1.md#pools) and increase the fixed conditional exponent.
The common choices of \(\lambda,h_*\) and the bounded primary supports and groupings cost \(n^{O(1)}\).
This gives (23) and the reverse average with probability tending to one at every fixed tolerance.

<a id="derivative"></a>
## From one member to the derivative bound

Use the [physical insertion and extraction](../claims/Yin_C_F0707_v1.md#observations) with (6),
\[
        \mathcal C_i=(\mathcal B_i^+)^{-1}J,\quad
        \mathcal R_i=J^{\mathsf T}(S_i^+)^{-1},\qquad
        X=I^{\mathsf T}\mathcal R G\mathcal C I
\]
for \(I\) extending \(O_1\) by zero and \(G\) the transverse inverse in the fixed channel coordinates.
All candidates and actual entries use the original Hermitian matrices in the three groups.
Take the [finite derivative list](../claims/Yin_C_F0690_v1.md#derivative) on the initial active slots with both channel slots halved, using the forward directions of the anchor corners in (6).
Use \(g_0=n/(\log n)^6\).
In a polarized multilinear part of a polynomial on this list let \(\sigma_*\) be its largest coefficient modulus before probing, and use the [single Gaussian tuple](../claims/Yin_C_F0720_v1.md#derivative) on the initial pairing variables.
At each occurrence \(\nu\) write
\[
 x_\nu=G\mathcal C I f_\nu,\quad
 y_\nu=G^{\mathsf T}\mathcal R^{\mathsf T}I g_\nu,\qquad
 z_{\nu,l}=\binom{x_{\nu,l}}{y_{\nu,l}},\qquad
 \widehat z_{\nu,l}=\binom{x_{\nu,l}}{h_j(l)^{-1} y_{\nu,l}} .
\]
The hat is used for one mark \(j\) at a time.
The physical probe forces on this tuple are in the permitted masked lists of (7) by (6), with \(O_1\) as the mask.
Write \(p_\nu\) for the corresponding partial derivatives at the common base.

<a id="classes"></a>
### A single mark for each summand of a fixed direction

Partition the active positions into the combined simple classes of [the signed reference](../claims/Yin_C_F0653_v1.md#signed).
Use pairwise annihilating selectors of the classes in the local \(e\) corner summing to \(e\).
Indeed sandwich the zero-shift selector of each class by the remaining input idempotent and project onto eigenvalue one by the same polynomial as in (4), then subtract before proceeding.
The diagonal blocks have the original class values, and the final remainder has only zero diagonal blocks and is idempotent, hence zero.
Use flipped selectors with the transpose classes exchanged to give the corresponding output selectors.
For each class choose a \(j\) with nonzero noise on it.
This is the same letter on all equivalent signed copies.

For any \(i,\lambda\in D_*\), consider the anchor maps
\[
               \Phi(L_i') N_j L_i' K\Phi(L_\lambda') N_j L_\lambda',
                   \qquad K=e U N_j e V p .                          \tag{26}
\]
After allowing arbitrary bounded anchor output and input actions on the two sides, they generate a map invertible between the two selectors of that class, with bounded reverse in the corresponding space.
To see this sandwich by those selectors.
On each diagonal copy all three noises in (26) have nonzero rank after the adjacent changes, by (4)–(5).
The outer local actions and each of \(U,V\) project onto the full corresponding matrix spaces on that copy by diagonal density.
This gives all matrix units there by taking products through the three nonzero maps.
The determinant of a general sum is therefore a nonzero polynomial in its coefficients on that copy.
The finite product of these polynomials is nonzero, giving simultaneous invertibility on all copies including the opposite orientation.
The maximum of the minimum absolute determinant on the coefficient unit ball has a positive uniform lower bound by compactness, including all possible unit phase values in (5).
The local lists and diagonal actions are fixed on each regular compact.
The triangular inverse is bounded, and it has a bounded expression by composing with a local reverse invertible on these diagonal blocks, then using the characteristic polynomial in the selected corner.

Decompose any fixed listed direction by its output selectors.
On a summand \(C\) so obtained apply the reverse just proved followed on the left by the generated isomorphism.
Thus each summand can be represented with bounded coefficients using any \(i,\lambda\) in (26) for its own mark.
The summands are fixed before selecting these sites.
This lets us work on a failed event of positive probability for one summand with one mark, without a common successful section across letters.

<a id="exchange"></a>
### The two physical ends

Suppose the relative derivative test fails with probability bounded below along a subsequence at a prescribed regular level, for instance with factor \(e^{400g_0}\).
By the finite decompositions, polarization and triangle inequality one may keep one summand \(C\) and multilinear part at level \(e^{300g_0}\) on events of probability bounded below.
Use that mark \(j\) throughout.
Select the primary rows of all \(\widehat z_{\nu,h_*}\) together, with the [near-full primary representation](../claims/Yin_C_F0755_v1.md#pools).
Then for every \(r\in D_*,\ \mu\in O_1\) and every \(R_{r\mu}=P_{ro}L_\mu\) with \(P_{ro}e=P_{ro}\) a bounded input map, the row with blocks
\[
                   \binom{R^+_{r\mu}x_{\nu,\mu}}
                         {h_j(r)^{-1}R^-_{r\mu}y_{\nu,\mu}}          \tag{27}
\]
is a combination of the selected rows of blocks, with sum of absolute coefficients at most \(e^{g_0}\).
Indeed test a linear functional on these blocks as the two rows in (7).
On the represented sites its measurements for \(p_l=\bar h_j(l)\) are bounded by a fixed multiple of the maximum at the selected sites.
Apply the first line of (19) with \(Z_0=0\) and a factor \(\sqrt n\) in the initial threshold, using a limit for zero.
Finite dimensional duality gives (27) because \(h=o(g_0)\).
The same coefficients work on all occurrences.

Use the [Boolean derivative inequality (8)](../claims/Yin_C_F0664_v1.md#derivative) and the [bounds at the chosen level](../claims/Yin_C_F0720_v1.md#corner).
The common equations at the alternative include the two homogeneous annihilations for each occurrence, with the usual bounded deletions, and the two additional matrix equations are zero at the secondary leaves.
Their counts precede the choices of \(b\) and the packet length.
At equal border width the insertion, extraction, probes and coefficients are all fixed on the cube.
For a successful change at secondary center \(i\) with removed leaf \(l\) and replacement \(u\), apply (23) at the alternative for both terminal choices in (20).
Writing the primary increment as \(I_{h_*}\alpha_0(y)+\beta_0(y)\pi_{h_*}\), the two equations at the alternative \(t'\) give
\[
    \alpha_0(y)G_{t'} I_i=\sigma_j\tfrac{h_j(\lambda)}{h_j(h_*)}
                                  A_j(K^-_{i\lambda})^{\mathsf T},
       \qquad \pi_i G_{t'}\beta_0(y)=K^+_{i\lambda} A_j.
\]
This follows from (21) with the actual ordering of the increment, with no conjugation of the axis parameter.
The two resolvent identities at the base therefore yield
\[
    \left|\sum_{k\in\{l,u\}}d_{ik}
      \left(q_{ik,j}U_{i,k}
                  +\frac{h_j(\lambda)}{h_j(h_*)}V_{i,k}\right)\right|
                                      \le e^{5g_0}\sigma_* ,          \tag{28}
\]
where \(d_{ik}\) are the signed secondary increments in the row at \(i\), and
\[
 \begin{split}
 U_{i,k}&=\sum_\nu p_\nu y_{\nu,k}^{\mathsf T}
                       A_j K^+_{i\lambda} A_j x_{\nu,h_*},\\
 V_{i,k}&=\sum_\nu p_\nu y_{\nu,h_*}^{\mathsf T}
                       A_j(K^-_{i\lambda})^{\mathsf T} A_j x_{\nu,k}.
 \end{split}
\]
In fact the first product comes from the column coefficient \(\bar d_{ik}A_j\), the second from the row coefficient \(d_{ik}A_j\) with the sign \(\sigma_j\) of (21).
An overall sign is immaterial.
The fixed powers of \(e^{C h}\) in the cost are absorbed in \(e^{g_0}\).
For the pure minus terminal the same bound keeps only the second term with weight \(\tau_j\).

Divide (28) by \(d_{il}\) and multiply by \(h_j(i)/q_{il,j}\).
The desired factor on \(V_{i,l}\) is \(h_j(l)h_j(\lambda)/h_j(h_*)\), and the discrepancy in that coefficient is at most \(\tau_j\).
Use the pure minus estimate at this very exchange to correct it, with a multiplier of modulus at most one, zero for \(\tau_j=0\).
This leaves a known combination of \(U_{i,u},V_{i,u}\) at the replacement leaf, with coefficients determined by the two records and the deterministic data.
The corrected scalar at \(l\), after division by \(h_j(l)\), is
\[
     \sum_\nu p_\nu \widehat z_{\nu,l}^{\mathsf T}
                   \mathcal J D^0_{i\lambda}\widehat z_{\nu,h_*},
       \quad D^0_{i\lambda}=
          \left(h_j(i) A_j K^+_{i\lambda} A_j,\,
                h_j(\lambda) B_j K^-_{i\lambda} B_j\right),           \tag{29}
\]
where \(\mathcal J\) exchanges orientations.
Here \(\sigma_j^2=1\) accounts for the two transposes in the second block.
The bound with the replacement terms is at most \(e^{10g_0}\sigma_*\).
The entries in (29) depend on \(i\) through \(1,h_k(i),\bar h_k(i)\), by (5), and the replacement contractions have the same finite expansion in the site of the center.
Thus take these functions as center vectors, with the replacement coefficients kept in the incident-record menu.
The scalar in (29) is defined even at an unmarked pair.

<a id="section"></a>
### The order of the sections and the prescribed equations

Fix the exterior endpoint \(\xi\), then take \(\delta\) in (8) smaller than \(\xi/3\).
Use the corresponding missed fraction \(\eta\) in (7) for the probe lists, which are fixed by the derivative list.
Take the two small pools and the losses in primary representation and secondary observations sufficiently small for this \(\eta\).
Use the fixed primary widths, Boolean positions and packets above.
For the alternative count one uses (7) separately at the fixed number of solution columns of these axes.
Its required fractions may be smaller and do not enter the number of primary axes or the pool sizes.
The primary and secondary candidate products are disjoint, with the eligible cut bounds imposed before taking positive sections and the border width made common by the [residue and rank argument](../claims/Yin_C_F0630_v1.md#dimensions).
Availability has been chosen with only the reserve and omitted edges and independent data, before the retained marks.
All auxiliary tests, including the averaged reverse failures, are on the original members.
Use the [positive returns](../claims/Yin_C_F0755_v1.md#returns) after the primary box and grouping, taking half the initial probability when computing a lower probability bound for the section.
The reverse tolerance and the number of possible replacements in its pool are chosen after that probability bound.
They add no further alternative leaf equations.
The additional prediction dimension is then fixed, and the menu for (7) has only the [incident record dependence](../claims/Yin_C_F0755_v1.md#menu).
The interpolation degrees proving (7) can pay for these fixed rates without decreasing the prescribed rank accuracy.
In particular (19) applies to these observations on the original law before conditioning.

Consequently one can take a common member and some \(i\in D_*\) on which all the scalars (29), over the selected primary rows and list indices, are observed on more than \((1-\eta)n\) leaves modulo a prediction space with error at most \(e^{11g_0}\sigma_*\).
Use constant scores in the return argument, with the fixed label bounds for the common equations and groupings.
Use (19) first on the leaf observations with \(p_l=\bar h_j(l)\), \(r=i\).
The rows for (7) have blocks \(p_\nu(\mathcal J D^0_{i\lambda}\widehat z_{\nu,h_*})^{\mathsf T}\).
For the primary endpoint use the combinations (27) with \(r=\lambda\) only after this step.
For \(k,\mu\in O_1\) and anchor input actions \(H,R\) supported by \(e\) on both sides, this gives
\[
  \left|\sum_\nu p_\nu (H_{ik}z_{\nu,k})^{\mathsf T}\mathcal J
                  N_j K_{i\lambda}N_j R_{\lambda\mu}z_{\nu,\mu}\right|
                                    \le e^{20g_0}\sigma_* ,
  \qquad
        H_{ik}=L_i' H L_k,\quad R_{\lambda\mu}=L_\lambda' R L_\mu .
                                                                     \tag{30}
\]
Indeed the factors \(h_j(i)^{-1}\) and \(h_j(\lambda)^{-1}\) on the two minus components are paired by \(\mathcal J\) with the two factors in (29).
This use of the observations keeps all occurrences in one tuple and allows rows depending on its realized values.

In the fixed physical coordinates the coefficient of the selected summand \(C\) at \(k,\mu\) is
\[
       \mathcal B_k^{-1}\mathbf J C\mathbf J^{\mathsf T}S_\mu^{-1}
         =\Phi(L_k)\mathcal B_o^{-1}\mathbf J C
                             \mathbf J^{\mathsf T}S_o^{-1}L_\mu .
\]
This is (6) and its inverse formula.
By (26) it is a bounded sum of
\(\Phi(H_{ik})N_j K_{i\lambda} N_j R_{\lambda\mu}\).
The [physical contraction identity (11)](../claims/Yin_C_F0707_v1.md#observations) and (30) bound the derivative at every pair of physical endpoints in this assembled coefficient.
The [Gaussian coefficient test](../claims/Yin_C_F0720_v1.md#probe), at relative threshold \(e^{-g_0}\), costs at most \(k' n e^{-2g_0/k'}\) for \(k'\) probe groups.
Apply it before the selections on the polynomially many fixed endpoint and summand choices, conditional on the unprobed data with the masks fixed.
It bounds every derivative coefficient by \(e^{21g_0}\sigma_*\), including at zero by homogeneity.
Summing on the polynomially many coordinates and endpoints, undoing polarization on the original unit balls and using the finite lists contradicts the failed event.
This proves the required relative bound \(e^{400g_0}\) in probability at almost every prescribed level.

<a id="limit"></a>
## Determinant comparison

Take the [actual completion](../claims/Yin_C_F0694_v1.md#statement) \(N_z\) and its changed middle square \(A\), using the fixed changes and the middle blocks of (6).
Use [the stack with site multipliers](../claims/Yin_C_F0757_v1.md#statement) for \(1,h_j,\bar h_j\) with the actual physical insertion and extraction above.
All their component changes belong to the individual algebras by (4)–(6).
For the products in its pairing argument the directions extended by zero to the full channels lie in the original individual active corners, since each component is a fixed individual action between those selectors after the changes.
For the transposed minus component first take its flip.
The [fixed ideal inclusions](../claims/Yin_C_F0707_v1.md#observations) therefore give the required membership, with bounded coefficients in fixed bases.
In particular no full noise identity is needed there.
Take the conjugation-invariant exclusion of that estimate, enlarged to contain the axes outside \(O_1\) and all the kernel images there with those multipliers.
The dimension is \(o(n)\) in probability and the exclusion is independent of level.
Add at most three real exclusions to make the remaining site dimension \(N\) divisible by four.
Use a real isometry from these \(N\) coordinates and the active insertions \(\iota,\kappa\) on this isometry.
Write
\[
                  D^0=\kappa^* A\iota,\qquad
                  Z^{\rm act}=\iota^* A^{-1}\kappa .
\]
Then \(Z^{\rm act}\) is the corresponding compression of \(X\) by [the projected source equations](../claims/Yin_C_F0757_v1.md#sources).
The diagonal copies of all constant factors are unchanged before compression.
Their nullities are sublinear by the individual singular laws, so the [complementary square argument](../claims/Yin_C_F0707_v1.md#observations) gives \(\dim\ker X=o(n)\).

The paired center has both corners in the finite anchor lists before the site compression, after omitting \(D_*^c\).
In fact each physical coefficient \(M_{j,ik}\) satisfies
\[
     \Pi\mathcal B_i M_{j,ik} S_k\Pi
        =\Pi\mathcal B_o\Phi(L_i') M_{j,ik} L_k' S_o\Pi ,
\]
by (6), and the same holds for \(N_0\) at \(i=k\).
The expression between the anchor changes is already a path between the anchor selectors.
The correction in the completion vanishes after compression by the kernel exclusions.
With the real site isometry the two resulting corners are precisely \(D^0\) and \((D^0)^{\mathsf T}\), since the paired entries and changes reverse under the flip with site transpose.
Each coefficient in the finite expansion has bounded scalar multipliers on the entries of finitely many original letters and bounded diagonal terms.
Its squared Hilbert–Schmidt norm divided by \(n\) is tight by the second moment bound, also after the compression.
In particular the sum of positive logarithms over any \(o(n)\) largest singular values is \(o(n)\) in probability by concavity of \(\log(1+t)\) on the squares.
This step allows general bounded entrywise multipliers with no bound on a factorization of their site matrices.

On an active diagonal layer of the full changed middle square the original fixed representative is multiplied on the left by a block diagonal site matrix of determinant of modulus one, bounded with its inverse, by (4)–(6).
The plus input change has identity diagonal.
Use the [ordinary cutoffs and products](../claims/Yin_C_F0627_v1.md#ordinary) on the fixed representative, transferring them to the full square if necessary by interlacing and the positive tail on all entries.
Replace the bottom excluded singular values by ones in the singular coordinates.
The repaired matrix and its inverse satisfy the positive logarithmic tail bound and its log determinant in modulus is the retained log product.
The additional left change preserves these assertions.
The rank cost is the number of replacements, plus at most twice the layer order times the final exclusion dimension when comparing to the compressed block padded by zeros.
The [two interlacing comparisons (13)](../claims/Yin_C_F0694_v1.md#tails) give both retained tails and the same log product up to \(o(n)\) with the corresponding increased cutoffs.

Apply the [paired algebra and site grouping](../claims/Yin_C_F0707_v1.md#determinant) at \(o\) with the four corner lists above.
They have the bounded multiplication, flip and reverse expressions required in the maximum volume argument there.
The [complementary minor computation](../claims/Yin_C_F0707_v1.md#minors) applies since (6) preserves the flags with unchanged constant diagonal blocks.
Together with the two tail estimates this gives the comparison of the determinant maximum at sufficiently large sublinear rank by [the varying algebra estimate](../claims/Yin_C_F0692_v1.md#statement).
The common degree clearing for the entries of (6) and their inverses gives degree \(O(1+n-N)\) for the inverse polynomial after clearing.
In the [level comparison](../claims/Yin_C_F0707_v1.md#levels) the extra prefactor has modulus one by (5).
For rank \(k\) increments the cleared denominator degree is \(O(k+1)\), by the same minor expansion using the bounded common clearing.
The individual phases, the selection of intermediate sites and the site isometry are all independent of level.

Use the [coupled rank reduction](../claims/Yin_C_F0690_v1.md#statement) on the initial \(X\) with both slots halved.
The derivative test and the nullity bound give logarithmic cost \(O(g_0)\) at rank \(2a\).
This bound transfers to \(Z^{\rm act}\) by the real isometry.
For larger ranks [the stack estimate](../claims/Yin_C_F0757_v1.md#transfer) gives (7) of the rank reduction.
Its reduction to \(O(\log n)\) costs \(o(n)\), and the remaining comparison costs \(O((1+g_0)\log n)=o(n)\).
Thus the determinant maximum costs only \(o(n)\) at the common sufficient sublinear rank.

All probability estimates were at prescribed regular levels.
Exclude the null sets for the physical inverse and transversality by the finite empirical spectrum, Gaussian tests and Fubini, including the finitely many corners of each fixed-size experiment with the prescribed border widths.
Use the [finite rank and polynomial measurability conventions](../claims/Yin_C_F0583_v1.md#convention).
Integration and Markov's inequality give exceptional area tending to zero in probability on regular compact sets.
From each subsequence select a further deterministic one with almost sure vanishing of the exceptional areas and relative rank losses and with the ordinary tails on a compact exhaustion.
The [ordinary and free determinant comparison](../claims/Yin_C_F0694_v1.md#degree) and [passage from area](../claims/Yin_C_F0703_v2.md#limit) give convergence in local planar area of the log determinant of \(R(W)-z\) divided by \(mn\), up to a common scalar, to the free potential.
The [centered kernel bound](../claims/Yin_C_F0510_v1.md#centering) gives local uniform integrability after subtracting the unit disk averages and bounds the remaining constants by convergence in area to a finite almost everywhere function.
Distributional Laplacians give vague convergence to the free Brown probability and hence weak convergence.
The same kernel bound gives convergence in all the centered local norms and in every positive finite moment of their errors.
The subsequence criterion and bounded continuous tests give the stated probability and mean conclusions.

<a id="exception"></a>
## Localized phase differences

The following case is missed by (1).
Take one letter with \(q_{ik}=1\) except at a perfect matching of the sites, with \(q_{ik}\ne1\) on each matched pair.
For distinct columns \(l,k\) of different matched pairs the function \(q_{\cdot l}-q_{\cdot k}\) is nonzero and supported on at most two rows.
This violates the requirement for \(\mathcal D_{lkj}\) even after deleting \(o(n)\) sites, since a positive fraction of the closed matched pairs remain.
Changing the sign cannot remove the obstruction, since differences are then supported on at most the two pairs and nonzero at the other endpoints of those pairs.
The same example can use an arbitrarily small phase difference on each edge.
It is a limitation of the first proof.

We give a second sufficient condition, **without any sup norm hypothesis on the phases**, that includes this example.
Use the [same physical assumptions and conclusion](#statement), including all strict flags and zero diagonal.
For this second assertion take arbitrary deterministic signs and arbitrary deterministic unit scalars \(h_j(i)\) for \(i\in[n]\).
Suppose there is a deterministic simple undirected graph \(\mathcal E\) of maximum degree at most a fixed \(D_1\) such that
\[
               q_{il,j}=h_j(i)\bar h_j(l)
                         \qquad(\{i,l\}\notin\mathcal E,\ i\ne l).
                                                                    \tag{31}
\]
There is no condition on the phases on the edges of \(\mathcal E\), and the rates can differ between edges and letters.
Neither a finite number of values nor any distributional condition on the \(h_j\) is assumed.
Both (31) and \(\mathcal E\) may vary with size.
In particular there may be a linear number of exceptional edges with full rank in a weighted difference, or with very uneven singular scales.

We prove the same probability conclusion under (31).
The main changes are to eliminate the error from a single final letter using the physical transpose equation once, to test the resulting coefficients jointly on disjoint neighborhoods, and to correct a failed response also at its neighbors.
The changes in the marked stars themselves always use pairs outside \(\mathcal E\).
In what follows take \(D_*=[n]\) and initially keep the \(h_j\) in (31) without normalizing at an anchor.
The multipliers \(1,h_j,\bar h_j\) in the stack estimate remain deterministic.

<a id="weights"></a>
## Normalizing a bounded number of edge values at a site

Expose all entries on \(\mathcal E\) before the exterior stars.
Use the actual arrays and write
\[
 \begin{split}
      \Delta_{il,j}&=(Z_j)_{il}-h_j(i)\bar h_j(l)(W_j)_{il},\\
      d_{il,j}&=\Delta_{il,j}h_j(l),
              \qquad d_{li,j}=-\sigma_j d_{il,j}.
 \end{split}                                                       \tag{32}
\]
These are supported on \(\mathcal E\), with zero diagonal.
Only in this part \(d_{il,j}\) denotes a matrix entry of a difference, distinguished from the increments in (21) and (28).
Order the neighbors of \(i\) deterministically as \(l_s(i),\,1\le s\le D_1\), with zero entries for missing neighbors.
Use a stage parameter \(0<\varepsilon<1/(100(D_1+1))\).
We work at fixed \(\varepsilon\) first, with constants allowed to depend on it.

There are weights \(0\le\omega_i\le1\), equal to one except on at most \(\varepsilon n\) sites with probability tending to one, with the following property.
Let \(\mathcal W\) be the scalar span of the following functions of \(i\), each **multiplied by \(\omega_i\)**,
\[
 \begin{split}
       &h_b(i)\bar h_a(i) &&(0\le a,b\le g),\\
       &d_{i l_s(i),j},\quad d_{l_s(i)i,j},\quad
                  \bar h_a(i)\Delta_{i l_s(i),j}
                             &&(0\le a\le g,\ j>0,\ 1\le s\le D_1).
 \end{split}                                                       \tag{33}
\]
Every member has sup norm at most \(C_\varepsilon\) times its Euclidean norm divided by \(\sqrt n\), and the displayed functions are uniformly bounded.
This is a property of the **new weighted functions**, constructed from the sample.

Here are details on the deterministic choices behind this fact.
Give weight zero initially at endpoints where a graph entry in any color exceeds one in modulus.
Only \(o(n)\) sites are involved in probability, since the total expectation of the number of such edges is at most \(g D_1\) by the second moments.
On the remaining sites take the vector of real and imaginary parts of the list in (33) before weighting, of bounded dimension \(b_*\).
If a proper hyperplane of the current span misses fewer than \(\alpha n\) vectors, retain just the vectors in it, assigning zero weight on the others.
One can take a subspace spanned by a subset of the original vectors, so this is a finite selection.
Repeat until the span has the hyperplane margin \(\alpha n\).
The total additional loss is at most \(b_*\alpha n\).
Choose \(\alpha\) small compared with \(\varepsilon/b_*\).
On the remaining vectors use [the local normalization by minimizing a logarithmic average](../claims/Yin_C_F0749_v1.md#weights), at a sufficiently small fixed parameter compared with \(\alpha\) and \(\varepsilon/b_*\).
The hyperplane margin gives coercivity of that minimization at each size as in that proof.
Its weights \(\lambda_i\) satisfy the uniform sup bound by the normalized Gram identity and the average of \(1-\lambda_i^2\) is at most the parameter times \(b_*\).
Take \(\omega_i=\min(1,\sqrt2\,\lambda_i)\) there.
This keeps the norm equivalence with a factor of at most \(\sqrt2\) and proves the count.
For measurable choices one may instead take the first rational weights on the remaining sites meeting the resulting bounds with slightly enlarged constants, by continuity on their fixed span, keeping the sites of weight one fixed.
The construction needs only the exposed records and the deterministic lists.

Choose a maximum volume basis of rows of the two arrays
\[
          (\omega_i d_{il,j})_{j=1}^g,\qquad
          (\omega_i d_{li,j})_{j=1}^g
                       \quad(\{i,l\}\in\mathcal E),
\]
including both orders of the edge.
Use the list of their actual basis rows \(P_b\), also including the coordinatewise signed rows \((\sigma_j P_{bj})_j\).
All entries are bounded, and both arrays expand with bounded coefficients.
In place of the second kind of map in (3) use, from \(k\) to \(i\),
\[
                  \Gamma_{b,ik}=
                       \left(0,\sum_j P_{bj}\bar h_j(k)B_j\right).
                                                                    \tag{34}
\]
The first kind \(N_{j,ik}\) is unchanged.
These two kinds suffice in the path algebra.
The flip of (34) is the corresponding sum of \(\sigma_jP_{bj}\bar h_j(k)N_{j,ki}\) minus the reversed map (34) for the signed row.
In particular the paired coefficient of the physical equation at \(i,l\) is
\[
       \sum_j (W_j)_{il} N_{j,il}+D_{il},\qquad
                    D_{il}=\left(0,\sum_j\Delta_{il,j} B_j\right).
                                                                    \tag{35}
\]
The weighted \(\omega_i D_{il}\) is a bounded combination of (34) at \(i,l\).
This statement uses the whole vector of coefficients on the edge, with no division by a particular discrepancy.

For choosing anchors, use [the deterministic extension for finite lists](../claims/Yin_C_F0757_v1.md#profiles) on the **unweighted** \(\mathcal P\) of (1), with the functions in (31).
Take the allowed number of exceptional sites there to be \(\lfloor\kappa n\rfloor\) for a sufficiently small fixed \(\kappa\) compared with \(\varepsilon/\dim\mathcal P\).
We obtain a deterministic \(D_0\) missing at most \(\varepsilon n\) sites.
For every \(f\in\mathcal P\) bounded by \(L\) off \(\kappa n\) sites, \(|f|\le C_g L\) on \(D_0\).
Equivalently the rows on \(D_0\) have bounded expansion on a maximum volume basis from any such good set.
Indeed the span there contains those rows by applying the estimate at \(L=0\), and each coefficient function is bounded by one on the good set.
This property is for good sets in **all** \(n\) sites, with no restriction that their members lie in \(D_0\).
Choose \(o\in D_0\) with \(\omega_o=1\).
In (5) use the ratios \(h_j(o)\bar h_j(i)\) and \(h_j(i)\bar h_j(o)\), respectively.
They still give the same inverse identities on the active corners.
For brevity renormalize \(h_j\) by \(h_j(o)\) in subsequent displays and renormalize \(d_{\cdot\cdot,j},P_{\cdot j}\) by the same scalar.
This leaves (31), (33) as a space, (34) and (35) unchanged.
The possible anchors are a polynomial list of choices, and the original deterministic multipliers in the stack suffice since the extra unit scalars go into common channel coefficients.

Take paths with all sites in \(D_0\) when forming the finite lists at \(o\) for the determinant.
The expansion on a maximum volume basis of \(\mathcal P\) **on \(D_0\)** has coefficients at most one for other sites in \(D_0\).
Thus the reduction after (3) to a fixed number of intermediate sites still works for the first kind of maps and (34).
Each intermediate site enters by at most one \(h_b\) and one \(\bar h_a\), also for (34).
The corner lists and selectors may use the revealed data of the graph and are fixed before the changes or probes.
They have the same uniform bounds and level degrees at every stage, since all generating entries are bounded and the counts depend only on the fixed orders and \(g\).

<a id="sparse-move"></a>
## Using the rank comparison on the sparse part

In (7) we now require only \(p_l=1,\ \bar h_j(l)\) or \(h_j(i)\bar h_j(l)\) at a prescribed \(i\).
Use (9) with arbitrarily small fixed rank and site tolerances at this stage.
The pairwise test in deriving (9) and the validation (10) can ignore the edges of \(\mathcal E\).
There are only \(O(n)\) such positions.
Thus the last relation of (9) uses the ordinary ratio \(h_j(i)\bar h_j(l)\) on its good sites, and the same ratio occurs in (10).
Use the original law for the comparisons.
The exposed entries on \(\mathcal E\) do not need to be held fixed in this proof of (9).
The phases in (7) are on a deterministic list even if the anchor is selected later, and the prediction records use only the centers of the menu and the independent specifications.
In particular the proof of (9) is uniform before selecting the data-dependent paths.

For a fixed column of the comparison and fixed basis arguments, the second and third lines of (11) follow immediately on almost all sites with an arbitrarily small fixed loss.
In fact dividing \(U_i\) and \(V_k\) in (10) by \(h_j(i)\) and \(h_j(k)\), respectively, gives agreement off an arbitrarily small fraction of pairs.
Use one good column and the common good rows to obtain the constant, denoted here by \(a_j\) to avoid confusion with (32).
Substituting the resulting diagonal profiles into the full rank relation in (9) gives
\[
    \operatorname{diag}_i\{v_i(A_0 C,T)-u_i(C,T B_0)\}
                       \doteq\left(\sum_j d_{il,j} a_j\right)_{i,l}.
                                                                    \tag{36}
\]
The exceptional profiles cost only their row or column ranks, as each is multiplied on one side by a single letter.
The norms of the other errors grow at most polynomially since the actual letters do.

If a matrix supported on a pattern of at most \(d\) positions per row and per column has rank at most \(r\) up to operator norm \(\theta'\), it has at most \(2d^2 r\) entries above \(\theta'\) in modulus.
Indeed among those entries greedily retain one and exclude all candidates in rows meeting its column in the pattern and in columns meeting its row in the pattern.
This removes at most \(2d^2\) candidates per step, and the retained row and column minor is diagonal after reordering.
Its number of singular values above \(\theta'\) is at most \(r\).
Apply this to (36) with \(d=D_1+1\).
Thus the local drift equality used in (12) holds outside an arbitrarily small fraction of sites, and the edge differences on the right of (36) are small outside an arbitrarily small fraction of the \(n\) possible rows and columns.
By the norm equivalence of (33) applied separately to each neighbor slot, both orientations after multiplication by \(\omega_i\) are small at every slot.
This gives
\[
                     \left|\sum_j P_{bj}a_j\right|
                                       \le\theta e^{C h}
                                  \qquad\text{for every }b .         \tag{37}
\]
The signed rows are controlled by the reverse entries in (32).
Choose the rank fractions in (9) sufficiently small compared with \(1/((D_1+1)^2 C_\varepsilon^2)\).
All constants here are fixed before the size tends to infinity at this stage.

Consequently (12) holds on good sites for the ordinary paths and the additional maps (34).
In particular (34) moves with zero plus component by the third line of (11) and (37).
Use (8) ending with \(N_{j,il}\) on the good sites.
The final site \(i\) there must at first avoid an arbitrarily small fraction, including the bounded number of graph neighbors of the measured column.
The intermediate sites and root in \(D_0\) can be used freely by the extension on \(\mathcal P\) above, since \(p_r\) is now a constant times \(1\) or \(\bar h_j(r)\).
For this use of extension expand each intermediate occurrence on a basis from the full good set, with at most \(\kappa n\) failures.
No restriction on the fitted values \(a_j\) was used.

<a id="substitution"></a>
## Eliminating the unmeasured term of a final exceptional edge

Take the terminal list (15), with \(r\in D_0\) and a bounded prefix whose intermediate sites are in \(D_0\).
In this list use the ordinary \(N_{k,oi}\) regardless of whether \(o,i\) are neighbors.
All the following variables are on the full \(n\) sites.
Set
\[
        w_{p,k,T}(i)=\omega_i\phi_p(T_{ri} N_{k,ip},p_r)
                            \qquad(k>0).
\]
The subscript \(p\) now denotes an input site and \(p_r\) is still the observation phase at the root.
For each fixed \(p,k,T\) this function of \(i\) belongs to \(\mathcal W\).
The bounds just proved after (37), and extension in \(\mathcal W\) for the final \(i\), give \(w_{p,k,T}(i)\) small at every \(i\) outside an arbitrarily small fixed fraction of **input** sites \(p\).

Write \(F^-_{ab}\) for the inverse blocks on the second orientation.
For an oriented edge \((i,l)\) put
\[
                       G_{il,T}=T_{ri}^- \sum_j\Delta_{il,j} B_j .
\]
Add the readings
\[
        b_{p,k,T,ab}(i,l)
             =\omega_i p_r\,y'_p(G_{il,T} F^-_{ab} B_k)
                     \qquad (k>0).                                    \tag{38}
\]
These are functions in \(\mathcal W\) of \(i\) at each neighbor slot \(l=l_s(i)\), extended by zero at missing slots.
In fact \(T_{ri}^-\) in (15) is proportional to \(\bar h_{k'}(i)\) for its crossing color \(k'\).
For a typical input column \(p\) apply the movement after (37) to the terminal
\[
                          T_{ri}\,(\omega_i D_{il})\, F_{ab}
\]
with final noise \(N_{k,lp}\).
The second factor is a bounded sum of (34).
This terminal has zero plus component and the additional scalar \(h_k(l)\bar h_k(p)\) on the last letter is a unit.
The result bounds (38) whenever \(i,l\) are both good for the column \(p\), extending the prescribed intermediate sites of the prefix and \(o\) first.
A small fraction of bad \(l\)'s affects at most \(D_1\) times that many \(i\)'s.
Take the original fractions sufficiently small before applying extension in \(\mathcal W\) on each slot.
We obtain, outside an arbitrarily small fixed fraction of \(p\)'s, the bound \(\theta e^{C h}\) simultaneously on all \(w\)'s and all \(b\)'s.
In particular (38) has the extra ordinary letter after the exceptional generator.
We have made no such estimate on \(\omega_i p_r y'_l(G_{il,T})\) itself.

To eliminate precisely this last scalar use the equation on the transpose solution at \(l\).
Write \(f_l^-(H)\) for the minus force measured by \(\upsilon H\).
For each auxiliary column index \(b\) and row \(\lambda=(\lambda_a)_a\) with \(\lambda_b=1\) write
\[
     F^-_{\lambda c}=\sum_a\lambda_a F^-_{ac},\qquad
     b_{p,k,T,\lambda c}=\sum_a\lambda_a b_{p,k,T,ac}.
\]
The inverse identity \(F^-_{\lambda b} B_0=I-\sum_{k,c}(U_k)_{cb}F^-_{\lambda c} B_k\) gives the exact equality
\[
 \begin{split}
       \omega_i p_r y'_l(G_{il,T})
          ={}&\omega_i p_r f_l^-(G_{il,T}F^-_{\lambda b})\\
              &+\sum_{k,c}(U_k)_{cb} b_{l,k,T,\lambda c}(i,l)
                    -\sum_{p,k}(Z_k)_{lp} b_{p,k,T,\lambda b}(i,l).
 \end{split}                                                         \tag{39}
\]
Take \(\lambda=e_b^{\mathsf T}\) and \(\lambda=e_b^{\mathsf T}+e_a^{\mathsf T}\) for every \(a\ne b\), repeating over \(b\).
Consequently the list of final terms in (39) tests **all** blocks of (38) up to a fixed bounded change of coordinates.

Substitute (39) on every exceptional edge in the physical equation after \(T_{ri}\) and row weight \(\omega_i\).
Write \(l\sim i\) for adjacency in \(\mathcal E\).
For every \(T,\lambda,b\) this gives
\[
 \begin{split}
     &\omega_i\phi_i(T_{ri}N_0,p_r)
             +\sum_{l\sim i,k,c}(U_k)_{cb} b_{l,k,T,\lambda c}(i,l)\\
     &\hspace{4mm}
      +\sum_{p,k}\left((W_k)_{ip}w_{p,k,T}(i)
                    -\sum_{l\sim i}(Z_k)_{lp} b_{p,k,T,\lambda b}(i,l)\right)\\
     &\qquad=\omega_i\psi_i(T_{ri},p_r)
          -\sum_{l\sim i}\omega_i p_r f_l^-(G_{il,T} F^-_{\lambda b}).
 \end{split}                                                         \tag{40}
\]
In particular the same-site term in (39) has coefficients among the readings, without using any relative lower bound for \(\Delta_{il,j}\).

For a fixed prefix, represent the \(w\)'s in an orthonormal basis of \(\mathcal W\) for the square norm divided by \(n\).
At each slot represent the \(b\)'s in such a basis of its subspace vanishing at the missing slots.
Let \(v_p\) denote the Euclidean norm of all these coefficients at \(p\), using the original blocks \(a,b\) in (38).
The first line of (40) has norm bounded by
\[
                         C_\varepsilon'\big(v_i+\sum_{l\sim i} v_l\big).
                                                                    \tag{41}
\]
For the first term use the proof of (17) on the weighted readings.
When the shorter terminal ends at \(i\), both readings have the same weight there.
When it ends at \(o\), use \(\omega_o=1\) and \(\omega_i\le1\).
Every other term in (41) is bounded by the sup estimate for its own slot in (33).

<a id="neighborhoods"></a>
## Testing the independent entries from disjoint neighborhoods

Write \(N[F]\) for a set \(F\) with all its graph neighbors adjoined, and \(N^2[F]=N[N[F]]\).
For \(A'\) a set of test rows let \(\mathcal Z_i\) denote the entire sum over \(p,k\) in the second line of (40), stacked over \(T,\lambda,b\), with an arbitrary translation in the permitted spaces below.
Use **all** input sites \(p\), with arbitrary coefficients on them, including arbitrary values on the eventual omission.
Equivalently this linear test takes a scalar \(w\) function and the indicated vector of \(b\) functions per \(p,k,T\) in the prescribed spaces, repeated for \(\lambda,b\) as in (39).
We claim the following analogue of (14),
\[
      \sum_{p\notin F_0} v_p^2+
            \sum_{i\in A'\setminus N^2[F_0]}\|\mathcal Z_i\|^2
                          \ \ge\ c_{\varepsilon,k} k v_{(k)}^2 .     \tag{42}
\]
Here \(F_0=T_*\cup J_1\) with \(T_*\) the common omission of this construction and \(J_1\subset T_*^c,\ k\le |J_1|\le4k\).
The order statistic is on \(J_1\).
Use \(A'=A\) for \(k\le m_0\) and \(A'=[n]\) through \(\xi_\varepsilon n\) for \(k>m_0\).
At fixed \(\varepsilon\) the upper fraction \(\xi_\varepsilon>0\) is fixed, \(A,T_*\) have sublinear size in probability, \(m_0=o(n)\) tends to infinity, and \(1+c_{\varepsilon,k}^{-1}\le C_\varepsilon'\log n\).

The permitted translations in (42) are the unmasked independent border lists and the additional independently sampled probe lists, with the following operations on the site coordinate.
Allow diagonal multiplication by the basis functions of \(\mathcal W\) and matrices with an entry at \((i,l_s(i))\) given by one such slot basis function, zero elsewhere.
Allow the products of these operations on the left of the original deterministic probe multipliers.
The probes before applying these operations have a common mask vanishing on \(N[A]\).
These spaces have dimension \(o(n)\) at each fixed stage, since all the operations are from bounded lists.
This includes the original force terms in (40) except for the sparse drives.
Indeed the first measured force uses the weighted local profile in (15), and the second uses exactly a weighted \(\bar h_a(i)\Delta_{il,j}\) in each slot.
Conditionally on the exceptional graph entries and the independent specifications these spaces at any fixed mask are prescribed, and the probes vanish on the reserve after the operations.
The reserve can use the exceptional graph entries but no other entries.
The choice of \(T_*\) additionally uses only entries between \(N[A]\) and the other sites or internal to \(N[A]\), and the unmasked independent lists.

Here is a proof of (42).
Use the [two ranges of the preceding exterior argument](#exterior), conditioning first on all graph entries.
For fixed \(\beta>0\) choose a reserve \(A\) of \(\lfloor\beta n\rfloor\) sites giving the same Gram bounds on the indicated orthonormal bases.
Their uniform sup bounds depend only on \(\varepsilon\) and the fixed dimensions.
One can take the first such set in deterministic order.
Partition the vertices deterministically into at most \(1+D_1^2\) classes of disjoint closed neighborhoods by greedy coloring of the graph of distances at most two.
For a support \(F_0\) and a row \(i\notin N^2[F_0]\), every entry from a site in \(N[\{i\}]\) to \(F_0\) is on an unexposed pair outside \(\mathcal E\).
For distinct such \(i\)'s in the same class all these unordered pairs are distinct.
The direct \(W\) term and the \(Z\) terms from the separate neighbors therefore have independent real scalar entries on this rectangle.
The prescribed phases remain unit scalars on both orientations, including at a lower entry.

For a fixed scalar component the concentration argument of [the copied-row test](../claims/Yin_C_F0419_v1.md#direction) uses the sum of clipped squared moduli of the evaluated direct and separate neighbor coefficients over all good positions, since their real scalar increments are independent.
The number of possible neighbors is bounded.
The cutoff loses \(o(n^2)\) incidences in a fixed color, including after any of the neighbor maps, since a site is a neighbor of at most \(D_1\) sites.
The copied-row proof applies separately on each color class to any subset of rows with the required energy, with a union over all such subsets.
Here a color class of the graph refers to the disjoint neighborhoods, distinct from the noise letter.
The real parameter dimension is at most a fixed multiple of \(|F_0|\) plus \(o(n)\) from translations.
The number of masks in the larger range is at most \(2^n\).
As before choose the number of copies first, then the upper fraction \(\xi_\varepsilon\) there, or the smaller support fraction in the reserve test.

To verify that the energy bound reaches enough rows in one class, combine violations on a first crossing as in (14).
Project the finite output stack onto one common scalar using a fixed coordinate, and use independent Gaussian multipliers for different violations.
One can choose this coordinate after the violations have been fixed.
In fact for each of the selected large sites of its own violation, some \(k,T,\lambda,b\) and direct or neighbor slot has coefficient norm at least \(c>0\) in that violation.
This uses the bounded left inverse of the finite list of \(\lambda\)'s in (39) and the norm defining \(v_p\).
By a finite pigeonhole choice one component of the output works for a fixed positive fraction of those sites.
For each such site the coefficient has modulus bounded below on at least \(c_\varepsilon |A'|\) rows by the Gram estimate and the sup bounds.
On these incidences the corresponding scalar coefficient after the Gaussian combination has variance bounded below.
No other slot from the same site uses that edge at that output row, since the neighbors are distinct and never equal the row.
The loss from \(N^2[F_0]\) is at most \((1+D_1)^2 |F_0|\) rows.
Choose the support fraction sufficiently small relative to \(\beta\) in the first range and relative only to the whole-set bounds in the second range.
The expectation and truncation argument of (14) therefore gives a fixed positive fraction of the rows with energy bounded below by a fixed multiple of the crossing size, with probability bounded below in the auxiliary Gaussians.
One graph color class contains at least a fixed fraction of those rows.
In the larger range use a single violation and the corresponding single component, with no accumulation needed.

After truncation to the support, the tests on that class apply.
Restoring the exterior inputs uses [the clipped triangle bounds](../claims/Yin_C_F0399_v1.md#proof) on the original letters and their signed transposes.
Indeed each scalar term is a bounded diagonal multiplier or one bounded slot matrix applied **after** the letter on its input coefficient column.
Each slot matrix uses at most one entry per row and at most \(D_1\) per column, so the exceptional rows of the clipped bound increase by at most that factor.
These clipped estimates are imposed on the original law before the comparison, without conditioning on the exceptional entries.
They are simultaneous on the input vectors.
Thus one can use (14)'s proof with the decreased constants to finish the contradiction.
Exterior squared norms remain small under the Gaussian combination because \(N^2[F_0]\) is nested with the supports.
Choosing stages as for (14) proves (42) with probability tending to one.

<a id="sparse-terminal"></a>
## Restoration and the direct sparse forces

Put \(O=T_*^c,\ O_1=O\setminus N[A]\).
Use \(O_1\) for the probe mask.
Allow the bounded sparse supports \(S\) only outside \(N[A]\), and require that no two distinct sites of \(S\) be adjacent in \(\mathcal E\).
In (40) the resulting sparse terms have support in \(N[S]\), which misses \(A\).
Take the initial bound from (38) and the \(w\)'s with fewer than \(\xi_\varepsilon n/3\) exceptional input sites.
In (42) use the \(k\) largest \(v_p\) of \(O\) as \(J_1\) and add \(S\) in the larger range.
This keeps the size requirements since \(m_0\to\infty\).
The sparse forces miss the test rows in both ranges.
The squared norm of (41) on those rows is bounded by a fixed multiple of \(\sum_{p\notin F_0}v_p^2\), since all their neighbors are outside \(F_0\) and each site is used at most \(D_1+1\) times.
The iteration after (18) now gives
\[
                         \max_{p\in O}v_p\le\theta e^{C h}.            \tag{43}
\]
This includes every retained site with weight zero, since the weights are on the receiving rows of the test.
The first assertion of (19) follows for roots and intermediate sites in \(D_0\) and **all** \(l\in O\), using the ordinary final \(N_{j,ol}\) at \(\omega_o=1\).
In particular \(l\) need not be in \(D_0\).
The proof uses the extension inside (33) at the terminal variable of the readings and the earlier extension on \(D_0\) only for the prescribed prefix and anchor.

For the recovery of the sparse forces in (40), add to the unmasked translations the following site spaces,

* the images of \(\mathbb C^{T_*}\) under the original \(W_j,Z_j\) followed by the diagonal and slot multipliers in the proof of (42),
* the coordinate space on \(N[T_*]\).

They have sublinear total dimension.
The first spaces account for the contributions of \(p\in T_*\) in the second line of (40), and the last accounts for the first line at omitted sites and for unbounded neighboring terms of (41).
Use (43), the polynomial norm bound and the finite stacks to conclude that the complete sparse right side of (40) is small modulo these spaces and the unmasked translations.
When choosing available supports impose projection norm at most \(1/2\) onto their sum on \(N[S]\).
Since \(|N[S]|\le (D_1+1)|S|\), the individual trace exclusion at the corresponding threshold and the exclusion of its neighbors still lose \(o(n)\) sites.
All the additional spaces are determined by the independent specifications, the exceptional edges, and records meeting \(T_*\).
The sparse right side therefore has norm at most \(\theta e^{C h}\) after changing the constant.
At \(l\in S\) its value is just \(\omega_l\psi_{{\rm sp},l}(T_{rl},p_r)\), because no other site of \(S\) is a neighbor.
Choose \(S\) with \(\omega_l=1\) throughout.
This recovers the second assertion of (19) there by the same expansion after that formula, with the ordinary ratios and the local selector at the right.

<a id="neighbors"></a>
## Correcting an input also at its exceptional neighbors

For the marked changes use only pairs outside \(\mathcal E\).
The primary probes use all \(O_1\) as before.
Choose the primary leaf pool in \(D_0\) with weights one and the required availability.
Require the secondary centers \(r\) to be in \(D_0\) and every member of \(N[\{r\}]\) to have weight one and to lie in \(D_0\).
This still leaves at least \(n-2(D_1+1)\varepsilon n-o(n)\) choices before reserving the two small pools.
These restrictions can be imposed after exposing the exceptional graph and before the independent marks.
The eligible cut estimates hold simultaneously on all such subsets, since removal of the exceptional graph costs only \(O(n)\) pairs.
Use all the remaining available sites for the large pool, including sites outside \(D_0\) and sites of small weight.
In constructing the primary alphabets also require the distinct leaves of all the packets at a given center to be mutually nonadjacent in \(\mathcal E\).
The additional failure probability is \(O_{b_1,D_1}(1/n)\) at the fixed number of positions, by the linear size of the remaining eligible alphabet and bounded degree.
This is the only use of nonadjacency in recovering the identity drives.

We use just \(K=e U N_j e V p\) of (20) for the marked letter, with \(K_{i\lambda}\) and \(K^*_{i\lambda}\) as in (22).
For all primary increments the ratio in (21) is exactly \(h_j(l)/h_j(h_*)\).
For noise \(v\) at a fresh receiving row \(i\) use the phase in (7) given by \(h_v(i)\bar h_v(s)\) at the root \(s\).
This agrees with the physical ratio away from the bounded graph neighborhood of \(i\), enough for the directional lower count.
By the two estimates recovered after (43), the argument of (24)–(25) gives
\[
   \left|\lambda_+ A_v H^+_{s\lambda}
    + h_v(i)\bar h_v(s)\frac{h_j(\lambda)}{h_j(h_*)}
                          \lambda_- B_v H^-_{s\lambda}\right|
                                       \le\theta e^{C h}              \tag{44}
\]
for \(H_{s\lambda}=P_{so} K\Phi(L_\lambda')\), with all sites of the bounded input prefix in \(D_0\), for each \(s\in D_0\).
This holds at every tested receiving row \(i\), including those outside \(D_0\), since \(h_v(i)\) is just a scalar in the root extension.
In particular it covers the ordinary \(N_{v,is}K^*_{s\lambda}\) and the drift at \(i=s\in D_0\) by the same leading noise calculation.

At this point one cannot infer from (44) that \(D_{ir} K^*_{r\lambda}\) is an allowable fresh direction merely because \(\omega_i=1\).
Its first letter may be a pure minus map, and there is no full output noise identity on a silent factor.
Instead we correct the input at the neighboring row.
Suppose (23) fails on a prescribed positive fraction of the allowed secondary centers at a fixed assignment.
Use a subset \(S_1\) of a smaller fixed positive fraction whose closed neighborhoods are disjoint, and miss all the assigned additional leaves for the chosen centers.
To justify the selection, form the conflict graph of possible failed sites.
Join two sites at distance at most two in \(\mathcal E\), and join a site to any site whose closed neighborhood meets either of its assigned leaves.
The latter rule adds a bounded number of directed conflicts from each site, so every induced subgraph has average degree bounded by a fixed constant.
Deleting a vertex of at most this degree and its neighbors successively gives a positive fractional independent set.
There is no self conflict, because the two actual changed leaves of a secondary center are distinct from it and joined to it by ordinary pairs.
One can discard the bounded primary supports and their neighborhoods first.
The same selection works on the prescribed successful reverse assignments, which are taken only on ordinary pairs.

For a correction by a scalar coefficient of \(v_r=K^*_{r\lambda}\) at \(r\in S_1\), add at each \(i\sim r\) the **same scalar coefficient** times
\[
                             u_{ir}=-F_{aa} D_{ir} v_r                 \tag{45}
\]
for a fixed auxiliary diagonal block.
The letter \(v_r\) in this display denotes the normalization target, separate from the site norms in (43).
The second map of (35) is pure minus and is a bounded combination of (34) since \(\omega_i=1\).
Hence (45) has exactly the prefix form covered by (44), with zero plus component, after the common scalar multiplier \(h_j(\lambda)/h_j(h_*)\).
Its noise image on **any** row \(t\) by the actual letter \(v\) has direction \((0,B_v u_{ir}^-)\) up to a unit scalar, because it is already pure minus.
This is controlled by (44) at \(s=i\) applied to (45).
The same holds if the edge \(t,i\) is exceptional.
At row \(i\) the extra error from the original correction at \(r\) cancels with the leading part of the drift of (45), since
\[
       D_{ir} v_r+N_0 u_{ir}
            =\sum_{v,t}(U_v)_{at}\,N_v F_{ta} D_{ir} v_r .           \tag{46}
\]
Each remaining term has the same allowed prefix preceded by an ordinary \(N_v\), again covered by (44).
The signs in (46) follow from \(N_0 F_{aa}=I-\sum_{v,t}(U_v)_{at}N_v F_{ta}\).
Thus there is only one correction at each affected neighbor, even when the graph has long paths or cycles.
This cancellation concerns the physical old equations, with no change made to their drift.

For the interpolation one can take a bounded list of all the prefixes needed in (44).
Besides those of (25) they use \(F_{ta}\Gamma_{b,is}L_s'\) with \(i,s\in D_0\).
At each receiving row the dependence on the intermediate indices is through finitely many products of the phases.
Take maximum volume row bases on the indicated index sets with the graph data fixed.
The coefficient bounds of at most one give the lower counts on that list and bounded expansions for all these prefixes, using the bounded expansions of \(D_{ir}\) where needed.
Only the rows of the graph data and a fixed number of global coefficients occur in these formulas.

Repeat the [correction and count](#correction) with columns (45) attached to the original correction columns at \(r\in S_1\).
Keep all their supports away from the fresh sample and from the assigned additional leaves in this test, decreasing \(|S_1|/n\) first compared with the qualifying fraction.
Their total size is at most \((D_1+1)|S_1|\).
The complementary maps on these combined columns vanish on the retained interpolation rows by (44)–(46).
The normalized scalar equations at the centers see precisely the original coordinates, since the added columns do not meet any selected center.
One may therefore complete the directions to a basis by the same remaining coordinates as before.
The new change matrix differs by extra entries on the neighbor rows in the selected columns and is triangular in the decomposition into selected centers and all other coordinates.
There is no loss of variables at those other coordinates.
The norm cost of all images is polynomial in \(n\) times the small coefficient, with rational formulas of polynomial degree in the old parameters.
All graph entries are old.
If an internal fresh draw uses a graph pair, leave that pair out of the rectangle and keep its entry old in the residual.
Each row loses only boundedly many possible fresh neighbors, preserving the linear counts.
Equivalently expose the graph first in the interpolation and use independent selectors on the ordinary pairs only, leaving both entries of every exposed edge unchanged in the old equation.
The physical nullity and lower count tests are imposed on the original members as before.
Thus the savings, interpolation exponents, assignments and reverse average are exactly as in the count for (23) on the restricted center set.

<a id="sparse-limit"></a>
## Derivative test and determinant under (31)

Use the [single-mark decomposition](#classes) with the anchor lists from (34).
All four actions in the construction of (26) are still available at \(o\) because the local words there are unchanged.
Test only secondary centers \(i\) and primary representatives \(\lambda\) in the two allowed pools inside \(D_0\).
The primary observation and the predicted observation use the first line of (19) after (43).
In (30) the prescribed prefix for \(H_{ik}\) is \(L_i'H\) at \(o\), and similarly \(L_\lambda' R\) for the other endpoint.
Its sites are in \(D_0\), while \(k,\mu\) range over **all** of \(O_1\).
The marked changes in (28) have \(q_{ik,j}=h_j(i)\bar h_j(k)\), so (29) uses no pure minus subtraction.
The common center vector can use the original deterministic functions \(1,h_j,\bar h_j\) before the common anchor rescaling.
All the factors of that rescaling are common coefficients or belong to a polynomial menu over the anchors.
The replacement coefficients require only the two ordinary records and these functions, even if the remaining channel coefficients depend on the revealed graph.
The probe and interpolation tests are on the original law before the sections.
In particular (7) for a fixed choice of anchor and prediction menu requires no dependence of its coefficients on unexposed graph entries.
One can keep this use of (7) entirely separate from the construction of the weighted basis in (33).
The Gaussian coefficient test on the assembled directions is conditional on the arrays and independent data before probing.

At fixed \(\varepsilon\), the construction of (43) and (44) gives positive tolerances for the missed fractions in (7).
For (43) on the probes, the upper endpoint \(\xi_\varepsilon\) is chosen before the small marked pools.
It uses the dimensions of the terminal list (15), the graph degree and the weights' sup constants, independently of a later prefix, a packet length or a prediction menu.
The same scalar exterior estimate also serves for (44), with arbitrary coefficients in the translations and arbitrary bounded sparse supports.
The possibly smaller tolerances for that use of (7) are chosen after the fixed packet widths, without changing the pool sizes.
The proof of [the derivative bound](#section) therefore applies at each fixed stage, with \(e^{400g_0}\) on \(X\) at almost every regular level in probability.
Its finite lists use the exposed graph records and deterministic data, without any dependence on the selected primary or secondary words.

For the final exclusion add the axes off \(D_0\) and the axes where \(\omega_i\ne1\).
The additional cost is at most \(2\varepsilon n\).
On the retained sites every coefficient (35) now belongs to the path algebra with bounded coefficients.
Indeed \(D_{il}=\omega_i D_{il}\) there.
After the changes (6) the paired center therefore belongs to the same anchor corners as in the [determinant proof](#limit), with the ordinary coefficients and the additional maps (34).
The expansion coefficients from those additional maps are bounded on \(O(n)\) exceptional positions, giving the same tight normalized squared Hilbert–Schmidt bound.
The common degree and numerical bounds of the lists and changes are uniform in the stages.
No inverse of the normalizing map for (33) occurs in the determinant or in any spectral degree calculation.

To pass to sublinear exclusions choose a deterministic sequence \(\varepsilon\downarrow0\) sufficiently slowly.
More explicitly, first at each fixed stage integrate the failure probabilities for the derivative estimate on any given regular compact set.
These integrals tend to zero by the preceding pointwise convergence, and the omission and degree tests have their indicated probability bounds.
For a sequence of fixed stages decreasing to zero take successive ranges of sizes late enough for all these tests on a growing finite compact exhaustion and with the loss fractions tending to zero.
This diagonal choice is made without using a random level, array or probe.
Only at this point do we use the final determinant comparison at sublinear rank.
The remaining [stack, ordinary volume and rank estimates](#limit) apply without change, proving the proposed probability conclusion under (31).

<a id="overlap"></a>
## Reverse prescriptions when neighborhoods overlap

The bounded degree in the [second argument](#exception) had two different uses.
It gave a scalar exterior test on the equations after (39), and it guaranteed that the input corrections (45) could miss all other selected sites and leaves.
We next give an alternative to this **second** use.
It works even for corrections occupying every site.
The prescribed target is allowed to change in the orientation carrying the correction.
We state the counting argument explicitly since repeated rational elimination of equations with a separate unknown row at every site would give excessively high degrees.

<a id="regularizer"></a>
### A common contraction on row spaces

Let \(V_i\) be subspaces of complex rows of length \(n\), with \(\dim V_i\le s\), \(1\le i\le n\).
For each fixed \(L>2s\) there is a positive semidefinite contraction \(R\) on the site coefficients with
\[
        \operatorname{Tr}(I-R^2)\le 2sn/L,\qquad
        \sum_i \pi_{V_i R}\le L I .                                  \tag{47}
\]
Here \(\pi\) projects onto the adjoint columns of the indicated rows.
One may require the choices to be measurable in the given spaces.

First, whenever a nonzero subspace \(E\) of the current row space has
\[
                   \sum_i\dim(V_i\cap E)\ge L\dim E ,
\]
project each \(V_i\) into \(E^\perp\) and work on that complement.
The total dimension removed from the ambient space is at most \(sn/L\), by the decreases of the sum of the dimensions of the given spaces.
After termination write \(B_i\) for orthonormal row bases of the surviving spaces on the remaining ambient dimension \(d\).
For zero rows use determinant one in what follows.
Minimize over positive definite Hermitian \(d\)-square matrices
\[
          f(X)=\operatorname{Tr}X-L\log\det X+
                          \sum_i\log\det(B_i X B_i^*).
\]
The objective is coercive at each fixed size.
To see this take a sequence leaving all compact subsets of the positive cone.
Pass to a convergent subsequence of ordered orthonormal eigenbases, with the corresponding eigenvalues \(x_1\le\cdots\le x_d\).
For each \(B_i\) take the independent columns of its matrix on the limiting eigenbasis greedily from \(d\) down to one, with index set \(J_i\).
The selected maximal minor stays bounded below in modulus along the subsequence.
Cauchy–Binet gives \(\log\det(B_i X B_i^*)\ge \sum_{j\in J_i}\log x_j-O(1)\).
For \(E_k\) spanned by the first \(k\) limiting eigenvectors, identifying rows with their adjoints, we have
\[
           |J_i\cap[1,k]|=\dim(\operatorname{row}B_i\cap E_k).
\]
Indeed the number selected above \(k\) is the rank of the projection of that row space to the final \(d-k\) eigenvectors.
Thus the partial sums \(C_k=\sum_i |J_i\cap[1,k]|-Lk\) are strictly negative for all \(1\le k\le d\).
Summation by parts gives a lower bound
\[
             x_d+C_d\log x_d+
                \sum_{k<d}(-C_k)\log(x_{k+1}/x_k)-O(1).
\]
This tends to infinity if \(x_d\) tends to infinity, if \(x_d\) tends to zero, or if \(x_1\) tends to zero while \(x_d\) stays between positive constants.
These cases after subsequences prove the claim.

At a minimizer, differentiation in arbitrary Hermitian directions and multiplication on the left and right by \(X^{1/2}\) gives
\[
            X-LI+\sum_i X^{1/2}B_i^*(B_i X B_i^*)^{-1}B_i X^{1/2}=0 .
\]
Each last term is precisely the orthogonal projection onto the adjoints of the rows of \(B_i X^{1/2}\).
Take \(R=(X/L)^{1/2}\) there and zero on the previously removed space.
The identity proves the contraction and Bessel bounds.
Its trace gives at most \(sn/L\) additional trace loss.
This proves (47).
The conclusion alone, including the projections by rank strata, uses [finite real polynomial conditions](../claims/Yin_C_F0583_v1.md#convention).
One can select a contraction by these conditions on the given data, for example by taking the smallest admissible projected dimensions in lexicographic order, then successive coordinate minima.
For clarity, the set satisfying (47) is closed since on taking a limit the row ranges can only lose directions from a limit of the projected ranges.
The same is true with upper bounds on the projected dimensions, so those minima exist.

<a id="jacobian"></a>
### Counting polynomial evaluations under exact equations

Let the complex variables be in finitely many groups of sizes \(n_a\).
Let \(F_1,\ldots,F_m\) be polynomials of group degrees at most \(d_a\).
At each point of a set \(\Omega\) suppose all \(F_i\) vanish and their differentials are independent.
For integers \(J\ge0\), \(D_a\ge0\), the rank of restriction to \(\Omega\) of polynomials of group degrees at most \(D_a\) is at most
\[
        \boxed{\quad
        \binom{m+J}{m}^{-1}
                       \prod_a\binom{n_a+D_a+J d_a}{n_a} .\quad}     \tag{48}
\]
Indeed let \(p_\alpha\) have linearly independent restrictions.
The ambient polynomials \(p_\alpha F^\gamma\) for all \(\alpha\) and \(|\gamma|\le J\) are linearly independent.
Otherwise take the least total \(\gamma\)-degree occurring in a nonzero relation.
At each point of \(\Omega\) the Taylor terms of that degree give a linear combination of distinct monomials of independent linear forms, with coefficients the corresponding linear combinations of the \(p_\alpha\) at that point.
Every coefficient must vanish at every point.
This contradicts independence on \(\Omega\).
Counting these polynomials and the ambient monomials proves (48).
No bound on the sizes of the inverse differentials is needed.
When conjugate variables of some groups are counted independently, impose the rank hypothesis on the independent complex variables.
The evaluated points can satisfy the conjugation constraints without imposing them as additional polynomial equations.

For the [table rank bound](../claims/Yin_C_F0696_v1.md#interpolation) use \(J=\lceil L_0 n\rceil\), with \(L_0\) the polynomial interpolation degree.
If the main group has \(N_0=O(n)\) variables, group degree \(O(L_0 n)\) and constraint degrees \(O(1)\), while \(m=O(n)\), the logarithmic contribution of its binomial factor and the denominator of (48) is at most
\[
                    (N_0-m)\log L_0+O(n)
\]
with the constant independent of \(L_0\).
This follows by the binomial upper bound and \(\binom{m+J}{m}\ge (J/m)^m\) for \(m>0\), using boundedness of \(t|\log t|\) on bounded intervals near zero.
An additional group with \(O(\lambda n)\) variables and degree \(O_{L_0}(n)\) after the multiplication costs at most \(n\) by choosing \(\lambda\) sufficiently small after the degree.
A fixed number of remaining variables with polynomial degree in \(n\) costs \(O_{L_0}(\log n)\).
Thus one may retain all the old linear and bilinear equations in the interpolation without eliminating a matrix of linear size whose entries involve as many independent row parameters.

<a id="assembled"></a>
### A response target defined by the old correction columns

Use the [single target interpolation](#correction) with \(q_*=2d_*^2\) coordinates per axis at every site and \(b\) axes.
Write \(X_i\) for the \(q_*\)-by-\(b\) solution matrix at \(i\) in these coordinates, without combining the axes.
The common constraints and a fixed choice of deletions use \(c_0\) rows on the axes.
In addition allow the two matrix equations at the assigned leaves \(l,u\) of each tested center \(i\).
In a scalar dual relation their contributions are linear combinations of the coordinate rows of \(X_l,X_u\), with one common row on each of these matrices across all the axes.
This follows from [the two actual changes](../claims/Yin_C_F0631_v1.md#changes), with the coefficients depending on the edge records.
For this argument allow every row combination on these two matrices, increasing the budget to
\[
                            b\ge 3q_*+c_0+1 .                         \tag{49}
\]
The number of common conditions is fixed before \(b\) as in the marked comparisons.

Suppose that, for each target list index and common primary choices, there is a matrix of allowable corrections
\[
              \mathcal B:\mathbb C^n\longrightarrow(\mathbb C^{q_*})^n,
                    \qquad (\mathcal B t)_i=\mathcal B_i t .
\]
One uses a separate copy on each axis.
The following hypotheses specify exactly the use of this matrix.

1. There are prescribed spaces \(V_i\) of dimension at most \(s\) containing the rows of \(\mathcal B_i\) and \(e_i^{\mathsf T}\), common to all these choices.
   The spaces are fixed before the marks, and are available as old data for the internal rectangle.
   The correction matrix at each test is old once the fixed sets and common parameters have been specified.
2. The correction has polynomial norm.
   In the [selection and correction for a fresh rectangle](../claims/Yin_C_F0696_v1.md#rectangle), on the old variables each change \(\mathcal B t\) vanishing on the fresh sites is mapped to the stabilized span at every retained row, with coefficients in the allowed derivative lists bounded by \(n^C\|t\|\).
   One may also require \(t\) to satisfy \(o(n)\) homogeneous equations before imposing zero on the fresh sites.
   It suffices that these properties be verified on each witness when testing the needed ranks and the existence of small changes.
   The lower counts and fresh hypotheses for the derivative lists, the physical nullity bound, the polynomial description and number of the other parameters are the same as in that rectangle proof.
   In particular the fresh columns and their conjugates can be kept as a group of \(O(\lambda n)\) variables for an arbitrarily small fixed fresh fraction \(\lambda\).
3. Before prescribing the target, take \(R\) of (47) with fixed \(L>2s\) and work on any set of admissible secondary centers on which \((R^2)_{ii}\ge1/2\).
   This removes at most \(4sn/L\) centers from the full set.
   At each such center the target is
   \[
                          v_i^{\rm new}
                         =\frac{\mathcal B_i R^2 e_i}{(R^2)_{ii}} .   \tag{50}
   \]
   The vector \(e_i\) here is a site unit, distinct from the active selector.

Under these hypotheses the prescription with target (50) has cost \(e^{C h}\) except at an arbitrarily small fixed fraction of the allowed sites, with the reverse average on the two ordinary changes.
The reverse assertion uses the same law as in [the two-leaf choices](../claims/Yin_C_F0696_v1.md#reverse), with the following harmless restriction on the assignments.
Write \(P_i=\pi_{V_i R}\).
Declare \(\{i,l\}\) conflicting if \(\|P_iP_l\|>1/8\), also excluding equality of sites.
At each \(i\) the number of conflicting partners is at most \(1+64sL\), since \(\sum_l\operatorname{Tr}(P_iP_l)\le sL\).
One may delete the conflicting pairs from the marked graph before the cuts.
For the two leaves of an exchange the total extra loss from conflicts with each other is \(O_{s,L}(1/n)\) under the lower bound on the unmarked alphabet.
With these conventions the argument also applies if there are no additional leaves.
It gives the average for the indicated distribution of assignments, without a uniform assertion over arbitrary postselection of two leaves for every center.

Here is the proof.
On failure at a center \(i\) use the [normalized dual row](../claims/Yin_C_F0696_v1.md#correction) to obtain
\[
 \begin{split}
          &\rho_i v_i^{\rm new}=1,\\
          &\|\rho_i X_i+\alpha_i X_l+\beta_i X_u-t_i C_0\|
                                                    <e^{-C_1 h}.
 \end{split}                                                       \tag{51}
\]
Here \(C_0\) collects the \(c_0\) common and deleted rows, and \(C_1\) is a sufficiently large fixed constant.
Use any fixed exponential accuracy in the interpolation step of that proof, taking \(C_1\) sufficiently large compared with its derivative exponent in units of \(h\).
A zero target has no failure.
Set
\[
              f_i=(\rho_i\mathcal B_i+
                        \alpha_i\mathcal B_l+\beta_i\mathcal B_u)R .
\]
The contribution of \(\rho_i\mathcal B_i R\) has norm at least \(1/2\) by evaluation on \(R e_i\).
For a nonconflicting triple the squared norm of the sum of any three rows from the respective spaces is at least \(3/4\) times the sum of their squared norms, by the pairwise angle bounds and \(2xy\le x^2+y^2\).
Thus \(\|f_i\|\ge 1/3\).
Divide the second relation of (51) and its row parameters by this norm, and use \(f_i\) from now on for the normalized row.
The resulting scalar residual remains at most \(3e^{-C_1 h}\), regardless of the sizes of the individual parameters.

For a positive fraction of failures take a positive fraction of disjoint nonconflicting triples, justifying this step for the reverse test below.
Write \(m\) for their number.
The matrix with rows \(f_i\) has squared Hilbert–Schmidt norm \(m\) and operator norm at most \((4L/3)^{1/2}\).
Indeed a unit row in the sum of the three spaces has components of total squared norm at most \(4/3\) as above.
By Cauchy–Schwarz its squared evaluation on any column is at most \(4/3\) times the sum of the three squared projection norms.
Disjointness and (47) give the bound.
Consequently at least \(c_L m\) singular values exceed \(1/2\) for a fixed \(c_L>0\), by summing their squares.

Choose the fresh sample avoiding all the selected sites and leaves, after decreasing the fixed fraction of triples sufficiently for the fresh counts.
Restrict the scalar source parameter \(w\) of \(\mathcal B R w\) to make the correction zero at every fresh site and to respect any permitted additional \(o(n)\) homogeneous restrictions.
The loss in dimension is at most \(q_*\lambda n+o(n)\).
The matrix of the normalized rows on this subspace still has at least \(c_L m/2\) singular values above \(1/2\) if \(\lambda\) is sufficiently small, by interlacing.
Take a maximum volume row minor of an isometry of that many left singular vectors, rounding down.
If \(m'\) is this minor's size, every other row is a combination with coefficients of modulus at most one.
The minor therefore has inverse norm at most \(n\), by applying the expansion to each column and using the isometry.
The corresponding \(m'\) normalized rows restricted to the scalar source subspace have a right inverse costing at most \(2n\).

Use that right inverse separately on each axis to make the selected \(m'b\) scalar residuals exactly zero by changes of the form \(\mathcal B R w\).
The scalar source costs at most \(6 n^{3/2} e^{-C_1 h}\) per axis.
The corrections can affect any of the selected leaves and centers.
Those effects have already been included in \(f_i\).
By the second hypothesis the complementary equations do not change and the projected residuals change only by allowable derivative combinations of sufficiently small coefficients.
The selected scalar equations have rank \(m'b\) **on the kernel of the old complementary equations in the input variables**, by the very same right inverse construction, holding all fresh sites and all row parameters fixed.

<a id="bilinear"></a>
### Counting the corrected rows

Use the [old equations and graph annihilators](../claims/Yin_C_F0631_v1.md#rank) of the row-dependent rectangle, keeping just the common good rows of the interpolation table.
Let \(k_0\) be the lower rank there in the old inputs.
It is the sum of their complementary row ranks up to the losses for the fresh sites, omitted columns and physical nullity.
Choose \(k_0\) independent equations at the witness, with at most exponentially many choices.
Together with the \(m'b\) corrected scalar equations they have Jacobian rank \(k_0+m'b\), already in the old input variables.
Only the selected \(m'\) triples require scalar parameters \(\rho_i,\alpha_i,\beta_i,t_i\), at most \(3q_*+c_0\) variables each.
The common rows \(C_0\) are a fixed number of further parameters.
There is no need to specify \(R\), the choice of a right inverse, or the \(\mathcal B\) coefficients as extra variables in this rank count.
The existence of the corrected equations with the stated rank and admissible errors is all that is imposed in the relaxed experiment.

The corrected equations are bilinear in the rows and the inputs, with the common rows held separately.
The old complementary equations are linear in the inputs and have graph coefficients using only the fixed common sample, the channel data and the known candidate records.
After the [common sample selection](../claims/Yin_C_F0631_v1.md#pilot) keep its finitely many columns separately in the fixed group.
Clear denominators there and use the fresh variables separately in the table polynomials as in [the original three monomial counts](../claims/Yin_C_F0626_v1.md#rank).
Clearing a nonzero denominator in an exact equation multiplies its differential by the same nonzero value on the zero set.
The main group degrees of the equations are at most two and the main group degrees of the evaluation polynomials are \(O(L_0 n)\) uniformly in the interpolation degree \(L_0\).
The other two groups have the bounds following (48), including after taking the products of the graph denominators.
One can first take the common sample out of the list of old inputs, losing only bounded rank, or count duplicate fixed parameters for it and retain the full old rank.

Apply (48) to each fixed choice of supports, estimated ranks, pivots, selected equations and table data on this common good row set.
The logarithmic main cost is the old variable count less \(k_0\), further reduced by
\[
                      (b-3q_*-c_0)m'\ \ge\ m'
\]
in the coefficient of \(\log L_0\).
The original [weighted evaluation lower bound](../claims/Yin_C_F0696_v1.md#interpolation) is unchanged because the small projected corrections are on the same permitted lists and the complex powers still give the off-diagonal estimates.
The fixed positive saving \(m'/n\) precedes the choice of the interpolation degree, and the fresh fraction can be decreased after it.
This gives the same contradiction at any prescribed fixed exponential rate.
The sums of row ranks and the discarded good-row losses are exactly those of the original rank count because the new \(m'b\) equations were imposed on the kernel of **all** retained complementary equations before any table losses.

<a id="triples"></a>
### Distinct triples in the reverse average

In the reverse law, first ignore leaves with marked degree above \(4b_n\) on the original graph.
Their total number of incident marks is \(o(n b_n)\) in probability by conditioning on each mark and applying the upper binomial tail on the other incident pairs.
This costs \(o(1)\) of the average weight by the lower bound on the center degrees.
An ignored leaf in the unmarked position also costs \(o(1)\) since there are \(o(n)\) such leaves.
All these tests can be made before taking any sections.

At fixed data with reverse failure average above a fixed positive tolerance, independently sample one reverse assignment per good center.
The total probability of selecting any given retained leaf, summed over centers, is bounded by a fixed constant for each of the two roles.
For the marked leaf this uses \(4b_n\) and the lower marked degree, and for the unmarked leaf the linear bound on the remaining alphabet.
Count only retained, nonconflicting failed assignments.
The expected number of collisions between any two centers in their selected leaves is \(O(n)\), by summing the products of their marginal bounds over leaves.
There are no center-leaf identifications since the pools are disjoint.
With probability bounded below a positive fraction of centers have a retained failed assignment, by the lower expectation and the bound \(n\).
With at least half that probability the collision count is also \(O(n)\), by Markov with a sufficiently large constant.
In the collision graph delete vertices of degree above a fixed threshold large compared with the collision bound divided by the positive fraction.
This leaves a positive fraction of centers of bounded degree, and greedy selection gives the required linear number of disjoint triples.
Further restrict to a common deletion pattern and any sufficiently small fixed positive fraction of those triples.

For a fixed specified subset with its assignments, keep the same factor \(C/(n b_n)\) times the present indicator per center as in the [reverse calculation](#correction).
The corresponding records are old and the ordinary marked pairs on different centers are distinct.
The conditional count for fixed assignments just proved therefore absorbs the assignment sum and all subset choices with the same arbitrary exponential rate.
We only used the old spaces \(V_i\) to verify the existence of suitable triples and ranks, and the deletion of boundedly many forbidden pairs per site does not affect the positive cut margins.

<a id="reverse-use"></a>
## Substitution of the physical correction columns

We spell out one use of (50) with the signed ratios in (31).
For this calculation allow \(\mathcal E\) to have \(o(n^2)\) edges with no degree bound.
Assume the recovery leading to (44) for prefixes using (34), on a prescribed set of roots \(D_0\) of positive fraction, and assume the corresponding ordinary observations for (27) and (30) when using the derivative conclusion below.
The prefixes can be evaluated at the same regular \(s\) in (44) throughout the use of a pure minus map, since the connection phase then has modulus one.
We describe sufficient assumptions on the old difference matrices for the **response and derivative steps**.
This use does not supply the exterior tests for graphs of unbounded degree.

Assume on columns \(r\in D_0\) that
\[
        D_{ir}=\sum_\alpha Y_{\alpha,ir}\Gamma_{\alpha,ir}
                         +D^{\rm loss}_{ir},                         \tag{52}
\]
with boundedly many \(\Gamma\)'s as in (34), bounded entries in their channel coefficients, and scalar matrices \(Y_\alpha\) of polynomial norm.
The site matrices and the coefficients in (34) are prescribed on the old data, independently of level.
Let every scalar channel entry of \(D^{\rm loss}\) be of rank \(o(n)\).
It suffices for the smallness estimate below that
\[
   \max_{i\text{ retained}}\|(Y_\alpha)_{i,\cdot}\|\le C,
    \qquad
   \sum_{i,r\in[n],\,r\in D_0}
       \left\|\sum_\alpha Y_{\alpha,ir}\Gamma_{\alpha,ir}\right\|^2
                                                        =o(n),        \tag{53}
\]
where the second assertion is on the fixed regular compact regions and the first is required only on a pool of prospective centers of fixed positive fraction.
For example a uniformly bounded Gram norm of the row coefficients is sufficient for the first bound.
For this example of the method take the fixed local unshifted \(F\) as in (45) and an ordinary mark on both cuts.

Write \(v_r=K^*_{r\lambda}\) as in (22) and take
\[
   \mathcal B_{ir}=\mathbf1_{r\in D_0}
       \left(\delta_{ir}v_r-
                 F_{aa}\sum_\alpha Y_{\alpha,ir}\Gamma_{\alpha,ir}v_r\right)
                                                                    \tag{54}
\]
with the matrices vectorized in the axis coordinates.
Choose \(V_i\) containing \(e_i^{\mathsf T}\) and all the rows in the site variable \(r\)
\[
             \mathbf1_{r\in D_0} Y_{\alpha,ir}
                                     \bar h_j(r) h_k(r),
                         \qquad 0\le j,k\le g .
\]
The resulting dimension bound is independent of \(b\), \(\lambda\), the primary center, and the level.
Terms after the common scalar multiplier in (22) have the indicated \(r\)-dependence by (5).
For a pure minus prefix in (54) the noise image at any physical receiving row is an ordinary noise image up to a unit scalar, also for the abnormal pairs.
To apply (44) to this prefix use \(F_{ta}\Gamma_{\alpha,sr} L_r'\) with any \(s\in D_0\), since \(\Gamma_{\alpha,sr}\) is independent of its first site and the \(F\)'s are fixed.
The drift of the second term cancels the leading residual by (46).
The exceptional map given by \(D^{\rm loss}_{ir} v_r\) costs only \(o(n)\) scalar source restrictions, by taking each entry of the loss on the corresponding input coordinates times the site multipliers from \(v_r\).
Thus (54) gives the admissible changes of the second hypothesis of the [response argument](#assembled).
The fixed lists for the changes include the ordinary and pure prefixes in (44), with bounded expansions by the same profile basis argument as after (46).
The graph can be exposed in the internal interpolation by retaining its entries in the old equation and choosing the fresh sample from the ordinary pairs.
For this use an \(o(n^2)\) graph removes only \(o(n)\) potential fresh neighbors at each row outside \(o(n)\) rows, and one charges those rows in rank.

The adjusted target at \(i\in D_0\) in (50) has the same plus component as \(v_i\).
For the minus component replace \(L_i'\) in the left position of (22) by \(L_i'+J_i'\), where
\[
       J_i'=-F_{aa}\sum_{r\in D_0,\alpha}
           \frac{(R^2)_{ri}}{(R^2)_{ii}}\,
                      Y_{\alpha,ir}\Gamma_{\alpha,ir}L_r'.            \tag{55}
\]
This pair is pure minus.
It is a bounded expression in the allowed paths from \(o\) to \(i\).
Indeed the sum of absolute coefficients before the path expansions is bounded by the first condition of (53), Cauchy–Schwarz and the lower bound \(1/2\) for the denominator.
For the bounded number of path terms first expand the dependence on \(r\) using a maximum volume basis of \(\mathcal P\) on \(D_0\).
By the second condition of (53) and Cauchy–Schwarz, \(\|J_i'\|=o(1)\) off \(o(n)\) possible centers.
For a choice uniform in level one may impose the second condition in (53) with a sum over a fixed basis of the functions of level in the displayed matrices.
Equivalently the sum may use the entries of their fixed numerical coefficient expansions.
The profiles in \(i\) of (55) involve only the fixed lists of old data
\[
       \sum_{r\in D_0}
         \frac{(R^2)_{ri}}{(R^2)_{ii}}\,
                       Y_{\alpha,ir}\bar h_j(r) h_k(r).
\]
Include their needed products by \(h_j(i)\) in the center vectors and take the graph entries as old specifications for the [return menu](../claims/Yin_C_F0755_v1.md#menu).
This last operation requires that the fresh tests for that menu are on ordinary pairs off the graph.
The internal count then omits graph positions exactly as above, and all other star increments still use the physical ratios on those ordinary pairs.

For (26) with the adjusted target, replace \(L_i'\) **only between the first \(N_j\) and \(K\)** by \(L_i'+J_i'\).
The outer \(L_i'\) in its flip comes from the observation and is unchanged.
The new map is in the same anchor corner and the change tends uniformly to zero on the retained centers, so the positive determinant lower bound on the diagonal copies persists.
This verifies the derivative substitution in (28)–(30) with the enlarged profile list.
There is no need to change the active coordinates in (6) or to insert the auxiliary contraction \(R\) into the determinant comparison.
The unresolved requirements for this application beyond bounded degree are the recovery assumptions preceding (52) and the representation and uniformity conditions there.

<a id="parameters"></a>
## Prediction vectors chosen from more than the incident records

There is a useful extension of the prediction menu in (7).
Suppose the center vectors \(v_i\) in the [return construction](../claims/Yin_C_F0755_v1.md#statement) have a fixed number of coordinates and are fixed before the retained marks, as required for the conditional comparison on the cut.
For the transfer at the original member, they may use arbitrary other records.
Keep the incident-record condition for the scalar replacement coefficients in that construction, or allow those coefficients also to use the center vectors by polynomial formulas of bounded degree with a common bounded number of fixed parameters.
This extension concerns their use in (7)–(9).
It does not allow choosing the directions after seeing the retained marks in the positive return argument.

Indeed take the same [count of the discrete choices](../claims/Yin_C_F0755_v1.md#menu) for \(C,i_0,U\) and the successful marked pairs assigned to the replacement pool.
Include the list \(B_l\) of chosen centers at every represented leaf as a subset of the marked incidences with the same exponential cost.
Order the list by index and choose a nonsingular row minor of its vectors, an additional fixed choice per leaf.
There are only \(O(n/b_n)+O(1)=o(n)\) scalar coordinates of the vectors indexed by \(C\cup\{i_0\}\).
Keep these as free parameters.
For every represented \(l\) introduce \(|B_l|\) further variables \(\gamma_{il}\) for the representation of \(v_{i_0}\) on \(B_l\).
Impose the \(|B_l|\) scalar equations of
\[
                        \sum_{i\in B_l}\gamma_{il} v_i=v_{i_0}        \tag{56}
\]
on the selected minor, keeping its nonvanishing as a witness condition.
The empty list contributes no variables or equations.
The resulting Jacobian in all the \(\gamma\)'s is invertible, block by block.
The prediction column in (7) evaluated at the successful coefficients is a polynomial of bounded degree in the \(\gamma\)'s, the center parameters and the bounded number of free prediction values.
All the remaining coefficients use just the exposed incident data.

In the [source variation](../claims/Yin_C_F0631_v1.md#transport) take the old projection \(E_H\) including the missed coordinate axes but **without the prediction space**.
Apply it to the observation minus the chosen prediction vector.
For the variation keep all parameters of the prediction fixed, so the singular test of \(E_H s G_2\) and the independent corrected scalar equations of its proof are unchanged.
Their differentials are independent on the old variables already with the variables of (56) fixed.
The coefficients of \(E_H\) still use only the fixed group with polynomial degree after clearing.
Likewise in the [two-list variation](../claims/Yin_C_F0688_v1.md#interpolation) subtract the prediction directly in the scalar rows and keep it fixed in their adjustment.
The extra equations (56) add their full count of independent differentials to each of the two systems.
Apply (48) instead of eliminating the parameters of (56).
The group of main variables increases by \(\sum_l |B_l|+o(n)\), its rank increases by \(\sum_l |B_l|\), and the degrees in that group are still bounded for the exact equations and \(O(L_0 n)\) for the table evaluations.
Thus at fixed \(L_0\) the extra cost in the logarithmic count beyond \(O(n)\) is \(o(n)\log L_0\).
The use of (48) avoids counting determinants of size growing with \(n\) in the individual center parameters.
After the source comparison the prediction disappears, as in (9).
This proves the extension with the same precision and rank tolerances.

<a id="angular"></a>
## Testing correction columns containing unexposed real entries

Here we address the loss of the old-data property of (54) when \(q\) is arbitrary.
We work with deterministic directions and the real random entries of the [initial problem](#statement).
The following estimate is for a matrix of scalar changes on the axes.
It only requires old data to specify the **targets** in (50).

For each oriented row \(i\) and letter \(j\) let \(\mathcal A_{ij}\) be a deterministic space of scalar functions of the column \(r\ne i\), of dimension at most \(k_*\).
Fix an arbitrarily small \(\alpha>0\).
Using the [finite-list extension by volume](../claims/Yin_C_F0757_v1.md#profiles) at that row, choose at most \(k_*\lceil\alpha n\rceil\) exceptional columns such that every \(f\in\mathcal A_{ij}\) with \(|f(r)|>2k_* t\) at any remaining column has more than \(\alpha n\) columns with \(|f|>t\).
Use the union over \(j\), and take the undirected graph \(\mathcal E_\alpha\) of pairs selected in either row.
It has at most \(g k_* n\lceil\alpha n\rceil\) edges.
The large values in the preceding implication are counted on the **full row**, including this graph.

Consider a fixed list of disjoint ordered tuples \(I_a\) of at most three sites each, \(1\le a\le m\le n\).
For arbitrary functions \(f_{aij}\in\mathcal A_{ij}\) with \(i\in I_a\), define a matrix \(H\) of \(m\) rows and \(n\) columns by
\[
            H_{ar}=\sum_{i\in I_a,j} f_{aij}(r) X_{ir,j}
                                      \qquad(r\notin I_a),           \tag{57}
\]
allowing completely arbitrary entries at \(r\in I_a\).
The real scalar \(X_{ir,j}\) is the corresponding upper variable reflected symmetrically, with any orientation phases in \(f_{aij}\).
The following assertion is uniform over all the functions, also when chosen from the realized arrays.
Given \(\zeta>0\) and any fixed desired exponential rate \(A>0\), there is \(\beta>0\) such that, except with probability at most \(e^{-A n}\) for all sufficiently large sizes,
\[
   s^\downarrow_{\lfloor\beta n\rfloor+1}(H)\le n^{-20}
    \quad\Longrightarrow\quad
    |f_{aij}(r)|\le 2 k_* n^{-10}
       \ \text{for all }\{i,r\}\notin\mathcal E_\alpha
                      \text{ off at most }\zeta n\text{ tuples }a .   \tag{58}
\]
Only off-diagonal \(r\) are tested.
One can discard a polynomial norm event on the letter entries separately when subsequently multiplying the bound by realized entries.
The estimate (58) itself holds conditionally on arbitrary records on pairs **within** the individual tuples.
The disjoint tuple list must be fixed in this estimate.
An exponential menu fits by increasing \(A\), and the reverse assignment probabilities are handled below.

<a id="angular-proof"></a>
### A low rank test using a sum of rows

Suppose the left side in (58) holds.
Approximate \(H\) in operator norm to \(n^{-20}\) by rank at most \(\beta n\).
Take a maximum volume basis of rows of the approximating matrix.
Each original row is within \((1+n)n^{-20}\) in Euclidean norm of a linear combination of the corresponding **actual** pivot rows, by the coefficient bounds of one.
If the right side fails, choose \(u=\lfloor\gamma n\rfloor\) offending nonpivot rows, where \(\gamma>0\) is sufficiently small compared with \(\zeta,\alpha\), and \(\beta\) is sufficiently small compared with \(\gamma\).
Test on columns outside all sites of the pivot and chosen tuples.
This excludes at most \(3(\gamma+\beta)n\) sites.
For each chosen row at least one of its functions exceeds \(n^{-10}\) in modulus on more than \(\alpha n\) columns by the definition of the graph.
There remain at least \(\alpha n/2\) such columns per row when \(\gamma,\beta\) are small.
By the [difference cutoff](../claims/Yin_C_F0419_v1.md#direction) only \(o(n^2)\) incidences in the whole array can be bad for any of the fixed letters.
Thus on at least \(c_\alpha n\) tested columns there are at least \(c_\alpha u\) distinct chosen rows with such a large coefficient at a good position.
Here \(c_\alpha>0\) is independent of \(\beta,\gamma\) for the specified sizes of these constants.

Expose all entries of the pivot tuples to the tested columns.
The span of their actual restricted rows lies in the resulting fixed space of dimension at most \(3g k_*\beta n\), obtained by allowing every basis function in each of (57) there.
This does not require the pivot functions themselves to be old.
The entries from the selected tuples to the tested columns are still independent from position to position and from the exposed records.
Tuples of the same assignment outside the selected sets may contribute columns but none of the tested pairs is internal to one of the original tuples.
Use **the sum of the \(u\) actual rows times \(n^{10}\)** on the tested columns.
This sum is within \(u(1+n)n^{-10}\) in norm of the exposed space.
Each large coefficient counted above is now larger than one, and terms from different sites in that column involve distinct independent entries.
Consequently, in [the copied-row estimate (4)–(6)](../claims/Yin_C_F0419_v1.md#direction) with the rectangle transposed, at least \(c_\alpha n\) output coordinates have energy at least \(c_\alpha u\).
The coefficient parameters on the selected tuples and the translation parameters in the exposed space have total real dimension at most \(6g k_*(\beta+\gamma)n\).
The norm bound tends to zero and in particular is below any fixed positive multiple of \(\sqrt{u/n}\).

For precision choose the independent copy count in the cited proof first, large enough for rate \(A+10\) and all subsets of the output columns.
The single-coordinate estimate at its fixed disk threshold then holds for all large sizes by (L-off), since \(\gamma>0\) is fixed.
Choose \(\gamma,\beta\) small enough for its hyperplane count.
The unions over pivot and selected row sets each cost at most \(2^n\).
This proves (58) at the stated rate.
The argument did not condition on the values of \(\mathcal E_\alpha\) in the tested rectangle.
In particular significant directions that occur only on the **revealed** part of a row in this comparison may still be used to exclude rank loss on the original law.

<a id="angular-response"></a>
### The exposed target and the actual correction

Use the [response argument with overlapping rows](#assembled) with the following replacement of its first two hypotheses.
There is a matrix \(\mathcal B^{\rm raw}\) whose off-diagonal entries in each fixed output coordinate have the form in (57), with the corresponding row \(i\) alone, using the given deterministic spaces.
Its diagonal can be arbitrary old data.
Define \(\mathcal B^{\rm exp}\) by retaining the diagonal and the pairs of \(\mathcal E_\alpha\), zero elsewhere.
One can add further exposed pairs by enlarging this graph.
Use **only** \(\mathcal B^{\rm exp}\) to define the spaces \(V_i\) and the target (50).
Require the row memberships of \(\mathcal B^{\rm exp}\) in these spaces and the old-data conditions for choosing the target.
The admissible actual correction matrix \(\mathcal B\) can be \(\mathcal B^{\rm raw}\) up to a change of rank \(o(n)\) on the full map with output order \(q_* n\).
In particular no bound on that rank error in norm is used.
The polynomial norm and admissible image hypotheses for the actual corrections are retained.
We only need the latter hypotheses at the witness, without knowing \(\mathcal B\) at the internal exposure.
The fresh lists and complementary equations must have their required variable counts, as in [the bilinear argument](#bilinear).

Use \(R\) on the exposed row spaces as before.
Normalize the dual relation (51) by the norm of
\[
        (\rho_i\mathcal B_i^{\rm exp}
                  +\alpha_i\mathcal B_l^{\rm exp}
                  +\beta_i\mathcal B_u^{\rm exp})R .
\]
This norm is at least \(1/3\).
The normalized exposed rows on disjoint nonconflicting triples have the same Bessel bound as before.
Write \(H\) for the corresponding normalized rows using \(\mathcal B^{\rm raw}\) with **no** right multiplication by \(R\).
They have the form (57), even when their normalizing coefficients depend on all the data.
For off-diagonal entries within a tuple on the allowed ordinary pairs, the exposed row is zero and the full row has cross contributions from the other sites of the tuple.
Those entries require care because (57) only tests the remaining columns.

For (58) with the conclusion on each off-diagonal pair of a retained tuple, including its internal pairs, use the same proof.
Indeed, if a large unexposed coefficient occurs between sites of that tuple, it still forces more than \(\alpha n\) large positions on its full row.
The selected column count after deleting the tested and pivot tuples has the same lower bound.
No value of an internal pair is used when testing on the remaining columns.
Thus (58) controls every coefficient **before summing the different rows within a tuple**, including the ones at such internal pairs.

Suppose that the number of triples retained in (51) is at least \(c n\) for fixed \(c>0\).
Take \(\zeta<c/4\) and then \(\beta\) in (58) sufficiently small compared with \(c/L\).
On the event that the maximum of the physical entries is at most \(n^2\), the implication in (58) would make \(H\) equal to the exposed rows without \(R\), up to a matrix of norm \(O(n^{-7})\) on the surviving tuples.
Indeed each changed entry is a sum of at most \(3g\) terms of modulus at most \(2 k_* n^{-8}\).
The polynomial maximum bound holds in probability by the second moments, used once for the full arrays.
Consequently \(H R\) on those tuples would be within \(O(n^{-7})\) of the normalized exposed matrix.
But the latter has at least \(c_L(c-\zeta)n\) singular values above \(1/2\) by (47), whereas \(H R\) has at most \(\beta n\) singular values above \(n^{-20}\).
This contradiction proves that the actual normalized correction rows have at least \(\beta n-o(n)\) singular values above \(n^{-20}\), by the rank loss between \(\mathcal B^{\rm raw}\) and \(\mathcal B\).
In the final step an arbitrary left multiplication by the matrices of the normalized rows preserves the rank bound.

Use \(\mathcal B w\) as the actual changes, imposing the same vanishing on the fresh sites as above.
One can choose \(\lambda\) sufficiently small after the interpolation degree to leave at least \(\beta n/2\) singular directions.
The maximum volume right inverse now costs at most \(n^{21}\).
This is absorbed in the logarithmic precision in (51).
The [bilinear count](#bilinear) and [reverse averaging argument](#triples) give the same assertion about (50) with \(\mathcal B^{\rm exp}\) there.
In particular \(\beta\) need not be uniform in the desired failure fraction \(c\).
For the probability of (58) on these assignments, fix the disjoint triples and the actual candidate records on their two prescribed pairs first.
The rate in (58) holds conditionally on those internal records.
Drop degree and selection tests before applying it, keeping the present mark indicator at each center.
The original weight sum over assignments is bounded by the same \(C^{|S_1|}\) as in [the two-leaf count](#correction), so taking \(A\) large suffices.
There is no conditioning of the angular test on the other exposed graph values or on the success of the section.

For the physical substitution (54) take \(\mathcal B^{\rm raw}_{ir}\) with the full \(D_{ir}\) of (35) there in place of its expansion.
In the variable \(r\) a sufficient deterministic space for the raw entry from \(i\) and letter \(j\) is the span, for \(0\le k\le g\), of
\[
       \mathbf1_{r\in D_0}
          \chi_{ir,j}\big(q_{ir,j}-h_j(i)\bar h_j(r)\big) h_k(r).
                                                                    \tag{59}
\]
The entries in (59) use the reflected phases below the diagonal.
For the exposed spaces \(V_i\) one may take \(e_i^{\mathsf T}\) and these rows multiplied entrywise by \(X_{ir,j}\mathbf1_{\{\{i,r\}\in\mathcal E_\alpha\}}\).
Thus their dimension bound is independent of \(b\) and \(\alpha\).
It is enough that \(D_0\) be deterministic or that the restrictions involved range over a menu whose exponential cost is allowed in (58).
The actual source changes only require raw membership up to low rank and the admissible image condition.
They can therefore use (52) even if some \(Y_\alpha\)'s depend on the unexposed entries.
When using the adjusted coefficient after (55), one must check the bounded prefix and smallness assumptions **for the exposed part itself**.
One sufficient case is a bounded expansion of its differences on the retained rows in (34) with the corresponding row bounds in (53).
This is an additional condition if one only has an expansion of the full difference up to small rank.
In particular masking an arbitrary low rank matrix on an edge set need not preserve low rank.

The graph used to define (50) can be chosen at an arbitrarily small fixed density for each application of this argument, before the choice of \(\beta\) and the internal interpolation degree.
If the other exterior tests and marked cut parameters have already been fixed, one can take \(\alpha\) small enough for the union with that graph to preserve the required eligible cuts.
For example a deterministic deletion of at most \(gk_* n\lceil\alpha n\rceil\) pairs is smaller than half the eligible edge count on every cut of two prescribed minimum fractions by taking \(\alpha\) sufficiently small.
The response rank estimate can then use correspondingly smaller positive fractions.
The extension at (56) keeps these newly exposed pairs out of the list of records needed for the prediction count.

<a id="signs"></a>
## Diagonal values for the last ordinary letter

We return to arbitrary deterministic phases \(q_{ik,j}\) with \(q_{ki,j}=\bar q_{ik,j}\).
The following deterministic observation is useful when an exterior equation starts with one crossing \(N_{a,oi}\).
Let \(h_a(i)\) be any unit scalars, including \(h_0=1\).
Given \(0<\varepsilon<1\), one can partition the sites into a bounded number of classes \(C\), choose signs \(\nu_{C,j}\) for each class and letter, and choose a set \(D_0\) missing at most \(\varepsilon n\) sites, with the following property.
There are constants \(\eta>0\) and \(K<\infty\) depending only on \(g,\varepsilon\), working at all sufficiently large sizes.
For \(i\in C\cap D_0\), \(j>0\), \(0\le a\le g\), define
\[
        d_{ik}^{a j}=h_a(i)\bar h_a(k) q_{ik,j}.
\]
Then for arbitrary complex \(u,v\),
\[
   |u+d_{ik}^{a j}v|\le t
          \quad\text{for all but at most }\eta n\text{ of }k\in C
       \quad\Longrightarrow\quad
                      |u+\nu_{C,j}v|\le Kt .                         \tag{60}
\]
The same signs work for every \(a\).
Conjugating gives the version with a fixed **column** \(i\) and varying receiving rows \(k\).
There is no assertion here for arbitrary sums over different \(a\)'s inside the modulus.
Only one \(a\) occurs in each tagged terminal of (15).

Here is a proof.
Fix a small \(\eta>0\) to be chosen at the end.
On a cell \(C\) of size greater than \(100\lceil\eta n\rceil\) let \(m_{ia j}\) be a unit scalar of smallest radius \(r_{ia j}\) for which
\[
                  |d_{ik}^{a j}-m_{ia j}|\le r_{ia j}
\]
off at most \(\lfloor\eta n\rfloor\) members of \(C\).
Such a minimizer exists by compactness, with an arbitrary fixed measurable rule in ties.
For fixed \(a,j\), all but \(10\lceil\eta n\rceil\) sites in the cell satisfy
\[
           \operatorname{dist}(m_{ia j},\{1,-1\})\le 6r_{ia j}.        \tag{61}
\]
Indeed if the bad set is larger, the undirected graph of its missing comparisons in either direction has at most its size times \(\lfloor\eta n\rfloor\) edges.
A uniform triple has expected number of missing edges less than one.
On a triple with all comparisons, take \(i\) of largest radius on it.
The three reciprocal comparisons give
\(|m_{ia j}-\bar m_{ia j}|\le 6r_{ia j}\), by the triangle inequality around the three sites.
For a unit scalar the distance to the closer sign is at most its distance to its conjugate, proving the contradiction.

Use the [finite-dimensional extension on rows](../claims/Yin_C_F0757_v1.md#profiles) inside \(C\) for the functions \(h_a\bar h_b\) including constants, with \(2\lceil\eta n\rceil\) missed sites.
Off at most \(2(g+1)^2\lceil\eta n\rceil\) exceptions it bounds every such combination at a site \(i\) by \(K_0=2(g+1)^2\) times a bound off the designated number in the cell.
For two indices \(a,b\), on their common comparisons
\[
   |h_a(i)\bar h_b(i)\bar h_a(k) h_b(k)-m_{ia j}\bar m_{ib j}|
                                            \le r_{ia j}+r_{ib j}.
\]
Evaluation at such a regular \(i\) in the variable \(k\) gives
\[
                        |m_{ia j}-m_{ib j}|\le
                                       K_0(r_{ia j}+r_{ib j}).        \tag{62}
\]
In particular all sufficiently small radii at this \(i,j\) propose the same sign in (61).
Choose a fixed threshold \(r_0>0\) so small that \(2(K_0+6)r_0<1/2\).

Start with a single cell and signs \(+1\).
At each stage mark as exceptional all sites in the small cells and all failures of (61) or the profile extension for the current cells.
Keep the union of the exceptions from every stage, always counting comparisons on the full cells before these exceptions.
For each remaining site change its sign at letter \(j\) to the proposed sign if there is some \(r_{ia j}\le r_0\).
Retain the preceding sign otherwise.
Partition each current cell separately according to the new sign lists, without merging cells.
Keep the inherited signs at already exceptional sites.
A sign once changed cannot change again at a surviving site.
Indeed the old center that caused the change is still within radius \(r_0\) off \(\eta n\) comparisons in every descendant cell.
The new center on the same index has radius at most that old radius, and differs from the old center by at most \(2r_0\) by a common comparison in the cell.
Its nearest sign must therefore agree, and (62) forces the same sign on every index proposing a change.

Stop just before the first stage proposing changes on at most \(\varepsilon n/2\) sites, and put those sites in the exceptional set as well.
There are at most \(2g/\varepsilon+1\) preceding stages, since the total number of changes before loss of a site is at most \(g\) there.
The number of cells is at most \(2^{g(\lceil2g/\varepsilon\rceil+2)}\).
Choose \(\eta\) sufficiently small in terms of these two bounds and \(g,\varepsilon\) so that all losses from small cells and the per-cell failures total less than \(\varepsilon n/2\).
This yields \(D_0\) as required.
At each surviving site \(|m_{ia j}-\nu_{C,j}|\le K_1 r_{ia j}\), with \(K_1=\max(6,2/r_0)\), using the trivial bound two above the threshold.
If the premise of (60) holds with \(v\ne0\), using one of the tested unit values as center shows \(r_{ia j}|v|\le 2t\).
Taking a common comparison with the minimizing center yields
\[
              |u+\nu_{C,j}v|\le t+(K_1+1)r_{ia j}|v|.
\]
The assertion for \(v=0\) is immediate.
This proves (60).

If \(h_j(i)\bar h_j(k)\) approximates \(q_{ik,j}\) with error at most a fixed \(c<r_0\) off \(\eta n\) columns of row \(i\), then the sign for \(j\) at a surviving \(i\) is \(+1\).
Indeed use \(a=j\) at each stage.
The comparison center one is admissible on each descendant cell, and every minimizing center is within \(2c\) of one by a common comparison.
This conclusion can be imposed after discarding all rows with more failures than the stated threshold, even if they had remained in the original cells.

The sign choice permits an exact local inverse identity using
\[
                        N_{C,j}^{\rm loc}=(A_j,\nu_{C,j}B_j).
\]
The two orientations admit a common invertible substitution for each of the finitely many sign lists, since their two individual determinant polynomials on the auxiliary matrices are nonzero at a common amplification and the product is nonzero.
The primed condition follows by signing the auxiliary matrices.
Choose the auxiliary matrices over the same fixed field convention and use a finite further regular exclusion.
Where a sign differs from one the last paragraph forces large phase discrepancy on a fixed positive fraction of that row in the relevant cell, unless the row itself was discarded.
Thus local sign changes can be implemented by the unweighted pure minus direction for letters having this discrepancy on a fixed positive fraction of rows.
For example one can discard cells with fewer than \(\varepsilon n/(2c_*)\) surviving sites for \(c_*\) the fixed cell count, at a further cost at most \(\varepsilon n/2\).
If such a remaining cell has sign minus, the discrepancies above \(c\) number at least \(\eta\varepsilon n^2/(2c_*)\), and (10) with synchronized site comparisons implies the separate pure minus bound at fixed cost.
Here synchronization means the second and third lines of (11) already hold on the tested arguments, as in [the deterministic gauge construction](../claims/Yin_C_F0756_v1.md#gauges).

<a id="local-form"></a>
### A possible use in the ordinary and exceptional parts of an equation

After the construction merge classes with the same final signs.
Property (60) persists, since the premise in the larger set implies the premise in the original cell containing \(i\).
There are now at most \(2^g\) classes.
The use of (60) below refers to all the comparisons on its stated cell, including comparisons at discarded sites.
This distinction is necessary.
For \(q_{ik}=\mathrm i\) above the diagonal, \(-\mathrm i\) below it and \(h_a=1\), the least index of any nonempty retained class with at least two elements sees only \(\mathrm i\) to its right.
Taking just the retained class for the premise would therefore prevent assigning either sign at that index as soon as the single diagonal may be discarded.

For each fixed input column \(p\), class \(C\) and pair \(a,j\), take a unit scalar \(m_{p,C,a,j}\).
If \(p\in C\cap D_0\) use
\[
                        m_{p,C,a,j}=\nu_{C,j}\bar h_a(p).
\]
Otherwise take a minimizing unit center of \(q_{ip,j}\bar h_a(i)\) on \(i\in C\) as in the proof above.
In both cases
\[
    |u+q_{ip,j}\bar h_a(i)v|\le t
           \ \text{off }\eta n\text{ of }i\in C
       \quad\Longrightarrow\quad
               |u+m_{p,C,a,j}v|\le K' t                             \tag{63}
\]
for classes of size greater than \(100\lceil\eta n\rceil\).
Indeed use conjugation of (60) and the unit multiplier \(\bar h_a(p)\) in the first case, and the bound on the minimizing radius in the other case.
Thus the new direct scalar can be measured on almost all **columns**, including columns outside \(D_0\).
The diagonal matching is needed at the **receiving rows** only.
For arbitrary additional scalar \(b\), the function
\[
                u+(q_{ip,j}\bar h_a(i)-m_{p,C,a,j})b
\]
has modulus at least \(|u|/(2K')\) on more than \(\eta n\) rows of that class for \(u\ne0\), by the same implication.
This last estimate concerns a single tagged \(a\).

For instance let the terminal in a class be \(P T_a N_{a,oi} C_1 F\) with \(T_a\) from (4), \(C_1,F\) local in the sign list of that class, and a fixed prefix \(P\).
Writing \(T^+,T^-\) for its components with the last site phase stripped off, its physical reading is exactly
\[
     s_p(T^+ A_j)+m_{p,C,a,j}p_r y'_p(T^- B_j)
       +(q_{ip,j}\bar h_a(i)-m_{p,C,a,j})p_r y'_p(T^- B_j).
                                                                    \tag{64}
\]
The first two terms are one scalar per class.
At \(i=p\in C\cap D_0\) the corresponding local reading on \(N_{C,j}^{\rm loc}\) is exactly this scalar.
At a root where all signs are plus there is an additional useful identity \(E_a T_a=T_a\) by the construction of (4), hence \(T_a=T_a N_a T_a\).
This leaves an earlier occurrence of \(a\) when the terminal is shortened at that root.
The last term in (64) is an explicitly centered angular error.
One can apply (39) to it when the corresponding pure prefix is available.
The reduction (63) by itself does not prove a large singular count for the resulting operator or a recovery theorem for unrestricted phases.

<a id="fill"></a>
## Filling the first edge at a prescribed receiving row

For the [fresh count](#fresh), the phase of a first edge varies in the **root** \(r\), with tested center \(i\) fixed.
The following statement for a whole list of \(h_a\)'s is different from (60).
It allows an arbitrary unit phase at an exceptional position.
Fix a root loss parameter \(\kappa>0\) small compared with \(1/(g+1)^2\).
Take \(D_0\) from the deterministic extension for \(\mathcal P\) with allowance \(2\lceil\kappa n\rceil\).
For any unit list \(q_r\) there is a unit list \(\widehat q_r\) on \(D_0\), differing from \(q_r\) at most on \((g+2)\lceil\kappa n\rceil\) of those sites, such that
\[
 \begin{split}
    &|c+q_r f(r)|\le t\quad\text{off at most }\kappa n\text{ sites},
                    \qquad f\in\operatorname{span}\{h_0,\ldots,h_g\}\\
    &\hspace{12mm}\Longrightarrow\quad
        |c+\widehat q_r f(r)|\le C_g t\quad(r\in D_0).
 \end{split}                                                       \tag{65}
\]
The premise is on the full set of sites.
If \(q_r=q_{ir,v}\) and \(|q_r-h_v(i)\bar h_v(r)|\le \alpha_v\) off \(\kappa n\) sites, then
\[
           |\widehat q_r-h_v(i)\bar h_v(r)|\le C_g\alpha_v
                                         \quad(r\in D_0).            \tag{66}
\]
This follows from (65) itself with \(f=h_v\) and \(c=-h_v(i)\).

To prove (65), first keep \(q_r\) unchanged on the regular rows for the list \(1,q_r h_a(r)\) with allowance \(\lceil\kappa n\rceil\), using the same volume extension.
For the exceptional rows consider all witnesses of the premise with \(t=1\).
Take a bounded truncation and choose a witness \((c,f)\) with \(|c|\) at least half the largest such value.
For every other witness \((c',f')\) in the truncation the functions
\[
                 |f|^2-|c|^2,\qquad c f'-c'f
\]
belong to \(\mathcal P\).
They have bounds \(2|c|+1\) and \(|c|+|c'|\) respectively outside the union of the failures of the two witnesses.
The first follows from \(||f|-|c||\le1\) there, and the second from cancelling the two terms containing \(ff'\).
They therefore have the same bounds up to a fixed factor on \(D_0\).
The same first estimate holds for \((c',f')\).
If \(|c|\) is bounded by a sufficiently large fixed constant depending on \(g\), this bounds \(|c'|+|f'(r)|\) on \(D_0\), so use any unit phase.
Otherwise \(|f(r)|\ge|c|/2\) there, and \(\big||f(r)|-|c|\big|\le C_g\).
Take \(\widehat q_r\) to be the unit projection of \(-c/f(r)\) on the exceptional rows.
The second bound gives \(|c'-c f'(r)/f(r)|\le C_g\), while the first gives \(|f'(r)|\le C_g |c|\).
The projection to the unit circle costs at most \(C_g/|c|\) on the multiplier and hence a bounded error.
At each size pass to a limit of the chosen unit lists along increasing truncations.
Scaling proves (65) for all thresholds including zero.
One can select such lists by the finite polynomial convention, or fix any choice on the deterministic phase data.

Apply (65) separately with \(q_r=q_{ir,v}\) in each receiving row.
The two orientations need no reciprocity in these filled values.
After the replacement of the primary phase in (24), the left side in (25) before absolute values for \(H_{r\lambda}=L_r' K\Phi(L_\lambda')\) is exactly of the form in (65).
Thus, if its bound has been obtained for the **actual** list off \(\kappa n\) roots before their restriction to \(D_0\), it holds with \(\widehat q_{ir,v}\) on \(D_0\).
The same holds for any fixed preceding local input action, using (5) for the root dependence.
The remaining off-diagonal discrepancy in a correction at \(r\) on a receiving row \(i\) is
\[
              \left(0,\sum_v
                   (q_{ir,v}-\widehat q_{ir,v})(W_v)_{ir}B_v\right).
                                                                    \tag{67}
\]
Its support in \(r\in D_0\) is at most \(g(g+2)\lceil\kappa n\rceil\) per receiving row.
Consequently one can include these positions in the exposed graph if \(\kappa\) is chosen sufficiently small for the required eligible cuts.
The additional corrections can then use (45)–(46) on the full columns, with the overlap handled by (47)–(51), provided the pure prefixes have the required bounds.
For the diagonal image \(N_0 K^*_{i\lambda}\) one also has to account for the difference between \(\widehat q_{ii,v}\) and one in the first-noise reduction.
There is a similar issue with an ordinary first crossing at \(o\).

<a id="class-word"></a>
### Protecting one class under the first-noise corrections

Work on the fixed paired local tuple and one combined active class \(\mathfrak c\) as in the [single-mark decomposition](#classes).
Let \(J_{\mathfrak c}\) be the set of letters with nonzero noise on this class.
Choose \(j\in J_{\mathfrak c}\).
One can use a list of \(K\)'s in (20) for this class with both of the following extra properties.

* Each \(K\) has zero diagonal blocks on every other class, and the marked products in (26) with the outer actions still span every matrix on each copy of \(\mathfrak c\).
* For every \(v\in J_{\mathfrak c}\) each \(K\) admits a product expression with an internal occurrence of \(N_v\), still leaving a final \(e V p\).
  Thus if \((0,t_v B_v)\) is a bounded generator at the anchor for some \(0\le t_v\le 2\), the partner \((0,t_v K^-)\) has the required terminal expression too.

Indeed take a word of the form
\[
       e_{\mathfrak c} U_0 N_j U_1 N_{v_1}
                       \cdots U_t N_{v_t}\, e V p
\]
with \(v_1,\ldots,v_t\) enumerating \(J_{\mathfrak c}\), a local class selector on the left and arbitrary local terminals \(U_i,V\) in the fixed basis.
Each inserted noise is nonzero on each diagonal copy under consideration.
The diagonal density argument of (26) applies with these extra nonzero factors, giving the same uniform invertibility argument.
Replacing one occurrence by the pure generator gives the second assertion.
For \(v\in J_{\mathfrak c}\), whenever \(|\widehat q_{ir,v}-h_v(i)\bar h_v(r)|\le C t_v\), its effect on a reading as in (25) can therefore be removed by the pure choice, even for an arbitrary bounded prefix of \(K\) there.
This statement applies on a first local noise or a first crossing when its coefficient has been put into the indicated form.
For \(v\notin J_{\mathfrak c}\), a correction in the minus component with a factor \(B_v\) before \(K^-\) has zero diagonal blocks on all copies, by triangularity and the first assertion.
Such a correction, if bounded and lying in the required path space, preserves the diagonal invertibility argument even at unit size.
These observations concern the allowable directions and the diagonal blocks.
They do not give (25) before the angular extension or the estimates on a sparse source with a terminal discrepancy.

<a id="off-diagonal"></a>
## A matrix estimate after arbitrary diagonal perturbations

The [test of full random columns](../claims/Yin_C_F0764_v1.md#statement) uses a common left contraction to obtain many singular values in a fixed-dimensional matrix space.
When the value at a single final letter is kept free on the tested input columns, an additional diagonal matrix can be arbitrarily large.
Here is a version that controls the part transverse to **all** diagonal perturbations, even after further deletion of a small fixed fraction of output dimensions.
We allow arbitrary prescribed matrices in this deterministic result.
The conditional application below requires independence on the remaining rectangle.

Let \(D_1,\ldots,D_b\) be complex \(n\)-square matrices and put \(D(c)=\sum_{j=1}^b c_j D_j\).
Take \(0<\lambda<1\), \(0<\eta<1/b\).
There is a positive semidefinite contraction \(K\) and a list of unit columns \(u_i\), \(1\le i\le n\), such that
\[
    \operatorname{Tr}(I-K^2)\le(\lambda+b\eta)n,\qquad
    K e_i=\|K e_i\|u_i,\qquad
                       \sum_i u_i u_i^*\le \lambda^{-1}I.            \tag{68}
\]
Define
\[
       B(c)e_i=(I-u_i u_i^*) K D(c)e_i,\qquad
                |B|_2=\|B\|_{\rm HS}/\sqrt n .
\]
Then
\[
                 \|B(c)\|\le\eta^{-1/2}|B(c)|_2.                     \tag{69}
\]
In particular there is no restriction on the dimension of the space of allowed diagonals in the bound
\[
  \inf_{d\in\mathbb C^n}
        \left|\pi_{E^\perp}K(D(c)+\operatorname{diag}d)\right|_2^2
                  \ \ge\ \tfrac12 |B(c)|_2^2 ,
             \qquad \dim E\le \eta\lambda n/20 .                    \tag{70}
\]
More precisely the left side in (70) can be replaced by the smaller quantity
\[
                    \frac1n\sum_i
                      \operatorname{dist}(B(c)e_i,E+\mathbb C u_i)^2 .
                                                                    \tag{71}
\]
The choices are independent of \(c,E,d\).
The bounds hold also when a column \(K e_i\) is zero, with the corresponding \(u_i\) specified by the construction.

<a id="ridge"></a>
### A regularization on the matrix coefficients and the site coordinates

Use the [matrix normalization](../claims/Yin_C_F0763_v1.md#statement) with a term for the coordinate projections and with variable diagonal completions.
At \(\tau>0\) take positive definite Hermitian matrices \(X\) of order \(n\), \(G\) of order \(b\), and columns \(D_j e_i-c_{ij} e_i\) assembled in \(n\)-by-\(b\) matrices \(A_i\).
Minimize
\[
 \begin{split}
    \operatorname{Tr}X-\log\det X+\lambda\sum_i\log X_{ii}
           -\eta n\log\det G+\tau\operatorname{Tr}G
             +\sum_i\operatorname{Tr}(G A_i^* X A_i)
 \end{split}                                                        \tag{72}
\]
over these matrices and complex \(c_{ij}\).
At fixed \(X,G\) the unique minimizers in the last variables are the weighted projections
\[
                       c_{ij}=\frac{e_i^* X D_j e_i}{X_{ii}} .
\]
Indeed each projected residual is \(X\)-orthogonal to \(e_i\), so any further change adds a positive definite quadratic form on that row of coefficients.
The reduced objective is continuous.
By Hadamard's inequality its part in \(X\) before the last sum is at least \(\operatorname{Tr}X-(1-\lambda)\log\det X\).
The part in \(G\) before the sum is coercive for \(\tau>0\), and the sum is nonnegative.
Thus the minimum exists at each fixed size.

Put \(K=X^{1/2}\), \(u_i=K e_i/\|K e_i\|\), \(C_i=K A_i G^{1/2}\) at the minimum.
Differentiating (72) in \(X,G\) holding the minimizing scalars fixed gives
\[
 \begin{split}
           K^2+\lambda\sum_i u_i u_i^*+\sum_i C_i C_i^*&= I,\\
                          \sum_i C_i^* C_i+\tau G &= \eta n I.
 \end{split}                                                        \tag{73}
\]
Here one multiplies the respective differentials on the two sides by \(X^{1/2}\) or \(G^{1/2}\).
The first identity and the traces give (68).
Also \(B(c)e_i=K A_i c\).
Using the first identity on the coefficient \(G^{-1/2}c\) gives \(\|B(c)\|\le\|G^{-1/2}c\|\), since the horizontal concatenation of the \(C_i\)'s has norm at most one.
The second identity yields
\[
                \eta n\|G^{-1/2}c\|^2
                             =\|B(c)\|_{\rm HS}^2+\tau\|c\|^2 .
\]
Take a convergent subsequence of \(K\) and all the \(u_i\)'s as \(\tau\) tends to zero at this fixed \(n\).
This proves (68)–(69) by continuity of \(B(c)\) in those variables, with no bound needed on the scalar completions themselves.
For measurable choices one can use just the compact constraints (68)–(69) in the [finite polynomial convention](../claims/Yin_C_F0583_v1.md#convention).

For (71) abbreviate \(B=B(c)\) and let \(P=\pi_E\).
At most \(2\dim E/\lambda\) indices have \(\|P u_i\|^2>1/2\) by (68).
Discard their total squared mass at cost at most \(2\dim E\,\|B\|^2/\lambda\).
On each remaining index first project \(B e_i\) off \(E\).
The squared loss is \(\|P B e_i\|^2\).
Projection off the remaining direction \((I-P)u_i\) costs at most \(2\|P B e_i\|^2\) further, since \(u_i^*B e_i=0\) and the remaining unit length before normalization is at least \(1/\sqrt2\).
Summing and using \(\|P B\|_{\rm HS}^2\le\dim E\,\|B\|^2\) gives a total squared loss bounded by
\[
                (3+2/\lambda)\dim E\,\|B\|^2
                       \le (3+2/\lambda)\dim E\,|B|_2^2/\eta .
\]
This proves the assertion, including the factor \(1/2\) in (70).
In fact there are also at least \(c_{\eta,\lambda} n\) singular values of \(\pi_{E^\perp} K(D(c)+\operatorname{diag}d)\) above \(c_{\eta,\lambda}|B|_2\) if \(|B|_2>0\) and \(\dim E\le\eta\lambda n/40\).
Otherwise append the ranges of the few large singular values to \(E\) and contradict (70).
Right multiplication by a diagonal unitary preserves all these estimates with the same per-column proof.

<a id="separation"></a>
### A conditional separation test allowing unbounded diagonal coefficients

Use the [independent rectangle and the notation of (6)](../claims/Yin_C_F0764_v1.md#separation) there.
We describe a replacement for the hypothesis on the column maps in that conditional estimate.
As there, \(|F|\le6h\) with \(m\le h\le\xi n\), the additional space \(\mathcal N\) has dimension \(\le\delta n\), and the difference cutoff and bad triples satisfy (2)–(3) there.
All the spaces in this paragraph are prescribed before the entries between \(F^c,F\) are used.
The map per column and letter can be from a bounded-dimensional linear space of maps of the following form, with \(K,u_i,B\) as in (68)–(69),
\[
               T e_i=\gamma_i B(c)e_i+t_i u_i,\qquad |\gamma_i|=1 . \tag{74}
\]
The unit list is prescribed and may depend on the input column and letter.
The scalar list \(t=(t_i)\) and \(c\) can be arbitrary in the specified linear space.
For example \(T=K(D(c)\operatorname{diag}\gamma+\operatorname{diag}d)\) has
\[
                 t_i=\gamma_i u_i^* K D(c)e_i+d_i\|K e_i\|.
\]
We do not require \(\sup|t_i|\) bounded in terms of the size being tested.
For fixed \(\beta,\rho_0>0\) suppose at least \(\beta h\) sites \(p\in F\) have a letter \(j(p)\) with one of
\[
 \begin{split}
          &|B(c)|_2\ge \rho_0,\\
          &|B(c)|_2\le 1/\rho_0,\qquad
                           \#\{i: |t_i|\ge\rho_0\}\ge\rho_0 n .
 \end{split}                                                       \tag{75}
\]
Here \(T,c,t\) are for that site and letter.
Then the same conclusion (6) holds at sufficiently small fixed \(\xi,\delta\) with arbitrarily large fixed exponential rate, allowing the same arbitrary offsets in the conditional experiment.
This is the conditional lower bound, before the restoration of exterior columns.

Use a subset of at least \(\beta h/2\) sites with one common alternative in (75).
The column direction spaces \(V_i\) in the cited proof may be taken to be the span of \(u_i\) and all \(B(c)e_i\).
These have dimension at most \(b+1\), independent of the number of phase lists.
In the random row selection \(I\subset F^c\) of that proof use inclusion probability \(\rho>0\).
For \(i\in I\) put \(E_i=\mathcal N+\sum_{l\in I\setminus\{i\}}V_l\).

For the first alternative take \(P_i\) to project off \(E_i+\mathbb C u_i\), and normalize \(B_p=B(c)/|B(c)|_2\) in the chosen letter.
For each fixed selection \(I\) the bound used to prove (71) gives
\[
   \sum_i\operatorname{dist}\left(B_p e_i,
                  \mathcal N+\sum_{l\in I}V_l+\mathbb C u_i\right)^2
        \ge n-(3+2/\lambda)(\delta n+(b+1)|I|)/\eta .
\]
The bound with the displayed right side remains valid when that side is negative.
To estimate the sum on \(i\in I\), first use independence of inclusion of \(i\) from \(E_i\), then enlarge the subspace in the resulting expectation to the one in this display.
The loss on the forbidden \(F\) indices is at most \(6h/\eta\) per selected \(p\) before the inclusion factor.
The loss from the bad triples summed over these \(p\)'s is at most \(o(m n)/\eta\) there.
Choose \(\rho,\delta,\xi\) sufficiently small.
The expected sum of \(\|P_i B_p e_i\|^2\) for the desired \(p\)'s and good \(i\in I\) is at least \(c n h\).
Thus some \(I\) has this property.
Because \(P_i u_i=0\), its tests do not see the diagonal coefficient at all.
Using the orthonormal basis of \(V_i\) and \(\|B_p\|\le\eta^{-1/2}\) as in [the basis test leading to (8)](../claims/Yin_C_F0764_v1.md#separation) gives the energy lower bound there for one basis index.
The positive lower factor \(\rho_0\) and unit multipliers \(\gamma_i\) are harmless.

For the second alternative use \(r_i=(I-\pi_{E_i})u_i\) as the testing row after adjunction.
If \(\|\pi_{E_i}u_i\|\le t_0\), then at a coordinate counted in (75)
\[
       |r_i^* T e_i|\ge \rho_0(1-t_0^2)
                                   -t_0/(\rho_0\sqrt\eta)
                             \ge \rho_0/2
\]
by choosing \(t_0>0\) small enough.
This uses \(u_i^*B(c)e_i=0\).
The expected number of \(i\in I\) failing the projection bound is at most
\[
       \rho\,(\delta n+(b+1)\rho n)/(\lambda t_0^2)
\]
by the same independence of inclusion followed by enlargement and the Bessel bound in (68).
At most \(6h\) coordinates per \(p\) were lost initially to \(F\), and the bad triples have the same total loss bound as before.
Take \(\rho,\delta,\xi\) smaller if needed.
Some \(I\) therefore gives the same energy lower bound on a positive fraction of its rows, using the fixed \(r_i\) here.

In both cases the testing rows have norm at most one, annihilate \(\mathcal N\) and every other selected \(V_l\), and come from a fixed finite set of choices per \(I\).
The [removal of the large singular directions of the testing rows](../claims/Yin_C_F0764_v1.md#rows) and the independent copied-row count there apply without change.
In particular (75) does not enter the polynomial pattern count, which uses only the linear output inequalities with at most a bounded number of complex parameters per input column and letter.
This proves the conditional estimate.

For using (75) a difficulty remains if the \(t_i\)'s contain an uncontrolled term from the scalar completion of the matrices \(D(c)\), competing with the desired direct coefficient.
Control of (71) separate from the direct term avoids imposing any upper bound on the unmeasured diagonal in the first case.
In the second case one still needs the spread of the **sum** appearing as \(t_i\).
The estimate also needs its \(K\), bases and spaces to be available before the fresh rectangle.
It does not alone give a common omission or the required restoration bounds in a random operator equation.

<a id="right"></a>
## Compatibility of the diagonal completion with left multipliers

The following argument adds a right contraction to (68)–(71).
The right contraction formula and the proposal to use a fixed point with shifts were communicated by the coordinating agent for Yin on 2026-12-27.
We give the joint fixed point with the additional free diagonal completions of (72).

At each fixed \(n\), permit arbitrary complex matrices \(D_j(Q)\) continuous in a Hermitian contraction \(0\le Q\le I\).
In this section \(Q\) denotes the new contraction rather than the denominator.
For statements without feedback take constant \(D_j\).
Use \(D(c)=\sum_j c_j D_j(Q)\) and the notation of (68).
There are choices satisfying (68)–(71) at the resulting \(Q\), with
\[
        \operatorname{Tr}(I-Q^2)
                      \le 2(b+1)(\lambda+b\eta)n .                   \tag{76}
\]
At every site with \(Q_{ii}\ge1/2\), for all \(c\),
\[
   \left|u_i^* K D(c)e_i-\|K e_i\|\,
                  \frac{(D(c)Q)_{ii}}{Q_{ii}}\right|
                                   \le 2\sqrt{2/\eta}\,|B(c)|_2.    \tag{77}
\]
In particular for \(D(c)=\sum_j\operatorname{diag}(f_j)D_j^0\) in the prescribed family the quotient on the left is
\[
             \sum_j f_j(i)\frac{(D_j^0 Q)_{ii}}{Q_{ii}} .
\]
This identity is compatible with every tested left multiplier, even if the weighted orthogonal diagonal completion in (72) would differ for the individual products.
The discarded indices where \(Q_{ii}<1/2\) or \(\|K e_i\|<1/2\) number at most a fixed multiple of \((b+1)(\lambda+b\eta)n\) by trace.

<a id="fixed-point"></a>
### A joint choice without a continuity hypothesis on minimizers

At \(\tau>0\) seek the stationary identities (73) with the weighted residuals \(A_i\) of (72) using \(D_j(Q)\).
Write \(A_j'\) for the \(n\)-square matrix with columns \(D_j(Q)e_i-c_{ij} e_i\), so the columns of \(A_i\) in (72) are the \(A_j'e_i\).
Define
\[
             \widetilde A_j=\sum_k (G^{1/2})_{kj} A_k' .
\]
Fix \(0<\delta<(1-\lambda)/2\).
On the compact convex product \(\delta I\le X\le I,\ 0\le Q\le I\), compute the scalars \(c_{ij}\) by (72) and then
\[
    G=\eta n\left(\tau I+\sum_i A_i^* X A_i\right)^{-1},
      \qquad
    W=I+\lambda\,\operatorname{diag}_i(1/X_{ii})+\sum_i A_i G A_i^* .
\]
Use the continuous map
\[
   (X,Q)\ \longmapsto\
     \left(\delta I+(1-\delta) W^{-1},\
           \left(I+\sum_j \widetilde A_j^*(I-X)\widetilde A_j
              \right)^{-1/2}\right) .                               \tag{78}
\]
Both images lie in the stated sets since \(W\ge I\) and \(I-X\ge0\).
Use the Brouwer fixed point theorem on this finite dimensional product.

At its fixed point
\[
               1-\delta=(XW)_{ii}-\delta W_{ii}\le (XW)_{ii}.
\]
The contribution of \(A_i G A_i^*\) in this last diagonal entry is zero, since \(e_i^*X A_i=0\).
For \(l\ne i\), \(A_l^*e_i\) uses only the original matrix entries because the diagonal completion is at \(l\).
Moreover \(\|X^{1/2}A_l\|\) is bounded by the norm of the matrix with columns \(X^{1/2}D_j(Q)e_l\), by orthogonal projection.
Those quantities are bounded uniformly at fixed \(n\) by continuity on the compact set of \(Q\)'s.
Since \(\|G\|\le\eta n/\tau\) this gives
\[
          1-\delta\le X_{ii}+\lambda+C_{n,\tau}\sqrt{X_{ii}} .
\]
Thus all the \(X_{ii}\)'s stay bounded below by a positive constant independent of \(\delta\) at this size and \(\tau\).
Passing to a subsequence as \(\delta\downarrow0\) gives \(X=W^{-1}>0\) and both exact identities (73), with the second fixed point equation of (78) unchanged.
This procedure does not choose a continuous family of minimizers of (72).

<a id="trace"></a>
### The right bound and its trace cost

Use the latter fixed point with \(K=\sqrt X\).
The horizontal concatenation of the \(K\widetilde A_j\)'s has norm at most one by the first line of (73).
Put \(S=I-K^2\).
For any \(c\) the upper bound on this concatenation and the second equation of (78) give
\[
 \begin{split}
       \left\|\sum_j c_j A_j' Q\right\|
            &\le \sqrt2\,\|G^{-1/2}c\|,\\
      \eta n\|G^{-1/2}c\|^2
            &=\|B(c)\|_{\rm HS}^2+\tau\|c\|^2 .
 \end{split}                                                       \tag{79}
\]
In the first inequality split the squared norm on each input between \(K\) and \(S^{1/2}\).
The first part is bounded by the horizontal norm with coefficient \(G^{-1/2}c\).
The second uses \(\sum_j Q\widetilde A_j^* S\widetilde A_j Q\le I\) and Cauchy–Schwarz in the coefficient index.

Write \(S_1\) for the restriction of \(S\) to \(K^2<1/2\), extended by zero, and \(S_2=S-S_1\).
The contribution \(\sum_j\widetilde A_j^* S_1\widetilde A_j\) has rank at most \(2b\operatorname{Tr}S\).
For the second contribution use
\[
  \sum_j \operatorname{Tr}(\widetilde A_j^* S_2\widetilde A_j)
       \le 2\operatorname{Tr}\left(
                     S_2\sum_j K\widetilde A_j\widetilde A_j^*K\right)
       \le 2\operatorname{Tr}S .
\]
Indeed \(S_2\le2K S_2 K\) by the choice of its spectral support.
The difference between the two inverse matrices with and without the first contribution has rank at most its rank, is positive in the order of the larger minus the smaller inverse, and has norm at most one.
The trace deficit of the inverse with only the second contribution is at most that contribution's trace.
This proves (76).

At each \(Q_{ii}>0\), use
\[
    \left(\sum_j c_j A_j' Q\right)_{ii}
                  =(D(c)Q)_{ii}-\left(\sum_j c_j c_{ij}\right)Q_{ii},
       \qquad
    u_i^*K D(c)e_i=\|K e_i\|\sum_j c_j c_{ij}.
\]
Multiply the first equality by \(\|K e_i\|\) before taking limits.
Use (79) and pass to simultaneous limits of \(K,Q,u_i\) as \(\tau\downarrow0\).
The matrices \(D_j(Q)\) converge by continuity.
The inequalities just obtained have no unbounded scalar completions left.
This proves (77), as well as (68)–(71) by the same reasoning as before.
For a finite real polynomial specification of the data and the continuous dependence, the measurable choice from the final conditions can again be made by the [finite rank convention](../claims/Yin_C_F0583_v1.md#convention).

For instance suppose that in (74) one knows a spread bound for
\[
       d_i+\gamma_i(D(c)Q)_{ii}/Q_{ii}
\]
on a prescribed set of indices with \(Q_{ii},\|K e_i\|\ge1/2\).
Then (77) gives the second case of (75) wherever that spread threshold is sufficiently large compared with \(|B(c)|_2\).
If \(|B(c)|_2\) itself is bounded below, the first case applies without reference to the diagonal.
This specifies a way to use the estimate when the restored observable includes the indicated diagonal shift.

<a id="adaptive"></a>
## Testing with a contraction selected after observing the rectangle

We give a further version of [the conditional test](#separation).
The matrix contraction in (68) can be chosen from the **entire** array in the deterministic proof of a signal lower bound.
It need not be known before sampling the rectangle, provided the uncontracted column spaces and restoration map satisfy the hypotheses below.
The key is to test using a second matrix determined by the cost of restoring the outside inputs.
Only a fixed number of coefficients of a Gram matrix need be specified for that second matrix.

<a id="adaptive-statement"></a>
### The conditional estimate

Use the [independent rectangle of the full column test](../claims/Yin_C_F0764_v1.md#separation), with its support \(F\), scale \(h\) and hypotheses (2)–(3) there.
Thus \(|F|\le6h\), \(m\le h\le\xi n\), the difference cutoff \(\gamma_n\) satisfies \(n\gamma_n^2=o(m)\), and \(o(mn)\) ordered triples may fail the variance lower bound.
The dimensions below are bounded by fixed constants except where stated otherwise.
Work conditionally on all remaining records.

For \(p\in F\) and letter \(j\), let \(T_{pj}\) be any member of a prescribed bounded-dimensional linear space of \(n\)-square matrices.
Let
\[
        V_i=\sum_{p,j}\{T_{pj}e_i:T_{pj}\text{ in its space}\}
\]
have uniformly bounded dimension \(b_0\).
Take prescribed column offsets \(a_{pj}\), and an arbitrary prescribed subspace \(\mathcal N\) of dimension \(\le\delta n\).
Write
\[
             Y=\sum_{p\in F,j} T_{pj}(\pi_{F^c}X_j e_p+a_{pj}).
\]
Here \(X_j\) denotes the random letter in the conditional experiment.
Use also a matrix \(U\) of \(n\) rows and at most \(C_0 n\) columns, including the identity columns.
Suppose its entries are polynomial of bounded degree in a fixed number of real parameters with prescribed coefficients.
The parameters may be chosen after observing the rectangle.
The identity columns ensure \(U U^*\ge I\).

Fix \(b_0,C_0,\beta>0\), the fixed parameter bounds, and a required exponential rate \(A>0\).
Take sufficiently small fixed \(\delta,\xi,u>0\) in terms of these data.
Except with conditional probability at most \(e^{-A n}\), the equation
\[
               Y=U z+y,\qquad \|z\|\le u\sqrt h,\qquad y\in\mathcal N \tag{80}
\]
is impossible under the following condition.
There is a matrix \(K_0\), allowed to depend on the whole rectangle, with
\[
          \|K_0\|\le C_0,\qquad \|K_0 U\|_{\rm HS}^2\le C_0 n,
\]
and at least \(\beta h\) sites \(p\in F\) have a letter \(j\) for which \(K_0 T_{pj}\) has at least \(\beta n\) singular values above \(\beta\).
The constants may equally allow different positive fractions and thresholds by taking their minimum.
This version requires **no upper bound** on the remaining singular values of \(T_{pj}\), nor on its coefficients.
It allows (75) as a source of the required singular count by the following direct argument.

For the first line of (75) the count follows from (70) and the extra projection argument after (71).
For the second, for any projection \(P\) of rank at most \(\delta' n\), all but \(\delta' n/(\lambda t_0^2)\) of the \(u_i\)'s satisfy \(\|P u_i\|\le t_0\).
On each remaining coordinate with \(|t_i|\ge\rho_0\) the estimate in the second case after (75) gives \(|u_i^*(I-P)T e_i|\ge\rho_0/2\) for the matrix \(T\) in (74).
Thus projection off a sufficiently small fixed fraction still leaves squared Hilbert–Schmidt norm bounded below by a fixed positive multiple of \(n\).
Taking \(P\) on the high left directions proves the singular count.
An additional rank change of sufficiently small fraction is harmless by interlacing.

<a id="adaptive-rows"></a>
### Rows for the second matrix

Put \(H=(U U^*)^{-1/2}\).
The matrix \(K_0 H^{-1}\) has squared Hilbert–Schmidt norm \(\|K_0 U\|_{\rm HS}^2\le C_0 n\).
Consequently, by cutting the singular values of \(K_0 H^{-1}\) above a sufficiently large fixed bound, the singular count hypothesis implies that \(H T_{pj}\) has at least \(c n\) singular values above \(c>0\) for the same selected \(p,j\).
Indeed a cut at \(L\) loses at most \(C_0 n/L^2\) directions and the remaining product has singular values at most \(L\) times those of \(H T_{pj}\).
This is the only use of \(K_0\).
We will take a uniform count in the finitely many parameters of \(U\).

Use independent inclusion with small fixed probability \(\rho\) to choose rows \(I\subset F^c\).
For a selected \(i\) put
\[
        N_i=\mathcal N+\sum_{l\in I\setminus\{i\}} V_l,\qquad
                     P_i=\pi_{(H N_i)^\perp}.
\]
We claim some \(I\) gives at least \(c_1 nh\) good incidences at which
\[
                         \|P_i H T_{pj} e_i\|\ge c_1 .                \tag{81}
\]
To see this use the clipped squared norm \(\min(1,\|\cdot\|^2)\).
For any square \(L\) with at least \(c n\) singular values above \(c\), the sum of these clipped squared norms on its columns is at least \(c_2 n\).
In fact cap its singular values at one by contracting on the left, then use the squared Hilbert–Schmidt norm.
The assertion still holds after any projection of rank loss at most \(c n/2\), with decreased \(c_2\).
When taking the expectation for each \(i\), first use independence of its inclusion from \(N_i\), then enlarge \(N_i\) to the common \(\mathcal N+\sum_{l\in I}V_l\).
The codimension lost in the output is at most \(\delta n+b_0 |I|\).
Its probability of exceeding \(c n/2\) can be made below \(1/2\) by taking \(\rho,\delta\) small.
The excluded indices in \(F\) cost at most \(6h\) per selected column, and the total bad incidences cost \(o(mn)\), before the common inclusion factor \(\rho\).
Summing the expectations gives a fixed positive multiple of \(nh\) for sufficiently small \(\xi\).
This proves (81) by the cap of one.

For each \(i\) take the orthonormal basis obtained by Gram–Schmidt on the **projected** space \(P_i H V_i\) in a prescribed order of generating vectors.
Use zero padding.
For one common basis index, say with vector \(w_i\) at row \(i\), the rows \(r_i^*=w_i^* H\) have
\[
       \sum_{\substack{p\in F,j\\(i,p,j)\ {\rm good}}}
            \min(1,|r_i^*T_{pj}e_i|^2)\ge c_3 h
                      \quad\text{on at least }c_3 n\text{ rows}.      \tag{82}
\]
This follows from (81) since the sum of squared coordinates in that basis is the full projected squared norm, and each incident direction lies in the indicated space.
The use of the projected basis avoids a bound for the unprojected column norm.
The rows annihilate \(N_i\) and \(\|r_i^* U\|\le1\), since \(H U\) has orthonormal rows.

<a id="adaptive-round"></a>
### Reducing the number of restoration variables

Write \(\mathcal R\) for the matrix of the \(r_i^*\) on \(I\).
The following elementary approximation will be used with \(L=\mathcal R U\).
If \(\|L\|_{\rm HS}^2\le n\), then for every column \(z\) and \(k\ge1\) there is a \(k\)-sparse \(z'\) with
\[
                       \|L(z-z')\|\le \sqrt{n/k}\,\|z\| .
\]
Indeed sample \(k\) independent indices with probabilities proportional to \(|z_l|\|Le_l\|\), retaining just the nonzero terms.
Use the average of \(z_l e_l\) divided by the sampling probability at each draw.
The expected squared error after applying \(L\) is at most \((\sum_l |z_l|\|Le_l\|)^2/k\), proving the claim by Cauchy–Schwarz.
If the sum is zero use \(z'=0\).

Equation (80) now implies, for \(k=\lceil\omega n\rceil\) with \(\omega>0\) fixed and small,
\[
                    \|\mathcal R(Y-U z')\|\le u\sqrt{h/\omega} .       \tag{83}
\]
This replaces a projection on the high left singular directions used in [the fixed-space row test](../claims/Yin_C_F0764_v1.md#rows).
It keeps the testing formulas rational up to scalar square roots.
The additional choice of support costs at most \(2^{C_0 n}\).

<a id="adaptive-count"></a>
### Uniformity in the parameters of the restoration matrix

For fixed \(I\) and basis index, expose the unused rows of the rectangle.
As in [the copied-row argument](../claims/Yin_C_F0764_v1.md#rows), each row in (83) depends on the unexposed variables only at that row, because \(r_i^*\) annihilates each other \(V_l\) for \(l\in I\).
On a fixed positive fraction of the rows in (82), (83) forces both real and imaginary parts to be less than \(t\sqrt{h/n}\) in modulus for any prescribed small fixed \(t>0\) by taking \(u\) sufficiently small.
For fixed parameters at rows with (82) the same concentration bound there is \(C\sqrt{t^2+n\gamma_n^2/h}\) with a fixed constant for the energy threshold.
Use the independent copies and the permutation count of that argument.
It remains to count output patterns uniformly over the fixed-dimensional parameter of \(U\), since (82) itself is used only at the witness.

At each row the tested real inequalities have the following form, with \(a\) denoting the fixed-dimensional parameters of \(U\) and \(x\) the real coordinates of the \(T\)'s and of \(z'\) on its support,
\[
                  l_{ik}(a,x)\ \le\ t\sqrt{h/n}\,\sqrt{b_i(a)} .     \tag{84}
\]
Here \(k\) includes all row copies and real or imaginary signs.
The form \(l\) is affine in \(x\), with rational coefficients of polynomial degree in \(a\), and \(b_i>0\) is rational of polynomial degree.
To justify this representation, choose a fixed basis \(N\) of \(N_i\).
In untransformed coordinates the projection tests use
\[
      H P_i H
        =Z-Z N (N^* Z N)^{-1}N^* Z,\qquad
                                    Z=(U U^*)^{-1}.
\]
The empty basis gives \(Z\).
This is rational of polynomial degree by the adjugate formula.
For each successive test vector append its independent predecessors in \(V_i\) to the basis \(N\).
The choice of independent vectors is independent of \(a\) because \(H\) is invertible.
The unnormalized row at this step uses the displayed rational matrix, and its normalizing squared length is the corresponding quadratic form \(b_i(a)\).
Zero entries of a padded basis give identically zero rows.
This proves (84).

Here are details of the mixed parameter count.
With \(L_1\) copies per row there are \(M=O((1+L_1)n)\) inequalities and
\[
                   D=O(b_0 g |F|+\omega n+1)
\]
linear variables, increasing \(b_0\) first to dominate also the dimension bound per matrix space.
Use one further scalar by which to enlarge passing inequalities, so that patterns at weak inequalities are counted by strict ones.
At fixed \(a\) the number of linear signs is bounded by \((C M/D)^D\) when \(D\le M/2\), by the [hyperplane bound](../claims/Yin_C_F0401_v1.md#linear).
To count the possible changes of the set of attainable strict sign patterns, take the signs of all minors of the coefficient rows in the homogenized \(D+1\) variables, adjoining the row for the constant coordinate.
They determine this set.
Indeed a prescribed strict sign pattern is attainable exactly when, after changing the row signs and insisting on positive constant coordinate, zero is outside the convex hull of these rows.
One implication follows by the positive functional, and the other by separating the origin using the closest point of the hull and rescaling the last coordinate.
Containment of zero is witnessed by a minimal nonnegative linear dependence, with positive coefficients on its support.
The kernel on that support has dimension one, since another independent relation could be added with either sign until a coefficient vanishes.
The support thus has at most \(D+2\) rows.
Rank and signs of its unique dependence are detected by the minors, using a full independent column sublist and the alternating cofactors.
A zero row is detected separately.
This proves the assertion.

The number of minors is at most \((C M/D)^{C D}\).
After positive denominator clearings each involves rational expressions in \(a\) and at most \(D+1\) square roots from the selected rows.
Its sign is determined by at most \(3^{D+1}\) polynomial signs of degree at most \(2^{O(D)}n^{O(1)}\).
To see this write the expression with the last root as \(A+B\sqrt b\), using \((\sqrt b)^2=b\).
Its sign follows from the signs of \(A,B,A^2-b B^2\) and positivity of \(b\).
Repeat on the remaining roots.
All initial entries have rational degree polynomial in \(n\), and the degrees under each removal grow by at most a fixed factor plus the sum of the degrees of the radicands.
One may take a common positive denominator for the original entries and radicands first, multiplying each root by that denominator and adjusting its square.
The indicated bound follows by induction.
Apply the [polynomial sign estimate](../claims/Yin_C_F0409_v2.md#signs) in the fixed number of real variables \(a\), including equality signs by the additional small threshold used there.
Combining with the linear count gives logarithmic cost
\[
                    O(D\log(C M/D))+O_{L_1}(\log n).
\]
The leading constant is independent of \(L_1\).

The first witness in the copies argument may be taken from a countable dense set with enlarged thresholds and slightly decreased energy, by continuity on each fixed support and rank choice.
Take \(L_1\) large for the desired exponential rate and the subset unions including the sparse approximation support.
Then take \(\omega,\xi\) sufficiently small so the last pattern count fits its margin.
Choose \(t\) small enough for the fixed witness probability and \(u\) small enough for (83).
The bounded number of basis choices and the subset costs are absorbed as in [the full-column separation proof](../claims/Yin_C_F0764_v1.md#rows).
This proves the conditional estimate (80).

<a id="restore"></a>
### A restoration map obtained from a common scalar matrix family

The following specifies how the hypotheses on \(U,K_0\) arise in this test.
It also explains the use of uncontracted spaces even when the most useful norm on them depends on unexposed entries.

Let \(A_1,\ldots,A_b\) be an arbitrary list of full site matrices.
Allow their principal restrictions to \(F^c\) to be prescribed linear combinations of a fixed number of old matrices with coefficients depending on a fixed number of parameters by bounded degree polynomial formulas.
This includes the case of the restrictions themselves being old.
The other entries may depend arbitrarily on the fresh rectangle.
Write \(A(c)=\sum_\alpha c_\alpha A_\alpha\).
Let \(K\) be a contraction chosen on the whole sample.
For scalar coefficient columns \(c_p\in\mathbb C^b,\ p\notin F\), consider the exterior sum
\[
                          \sum_{p\notin F} A(c_p) Z e_p,              \tag{85}
\]
where \(Z\) is a site matrix with prescribed complementary square of squared Hilbert–Schmidt norm bounded by \(C n\).
The bound can be imposed after the test by the same rank truncation convention as in [the exterior restoration](../claims/Yin_C_F0764_v1.md#outside).
Assume the inputs are measured by \(v_p\ge |K A(c_p)|_2\).
Allow a fixed finite sum of such terms.

First restrict the output in (85) to \(F^c\), adding \(\mathbb C^F\) to the translation.
Restrict the intermediate site to \(F^c\) as well.
The cost for the remaining intermediate sites must be handled in the actual equation.
It is **not** assumed that \(A_\alpha\mathbb C^F\) is old.
For example one can substitute the unmeasured scalar as in (39) only on \(F^c\), retaining it as a free diagonal parameter on each tested column of \(F\).
This makes the intermediate restriction in (85) part of the expansion itself.
Terms from \(p\in F\) with intermediate input in \(F^c\) then use the known complementary square and the fresh rectangle.

With \(\pi=\pi_{F^c}\), put \(A_\alpha^0=\pi A_\alpha\pi\) and \(Z^0=\pi Z\pi\).
Cut the singular values of \(Z^0\) above a sufficiently large fixed \(L\) to zero, obtaining \(Z'\).
The discarded terms cost the sum of the images of their left singular directions under the \(A_\alpha^0\)'s.
This is in a prescribed subspace of dimension at most \(C' n/L^2\), using the fixed spanning list before specialization of any parameters.
To define it in advance use the first \(\lceil C n/L^2\rceil\) left singular vectors regardless of the eventual norm test.

Use the positive semidefinite Gram form \(G\) on \(\mathbb C^b\) given by
\[
                         c^* G c=|K A(c)|_2^2 .
\]
Let \(a_1,\ldots,a_b\) be the columns of the inverse square root on its range, extended by zero on the kernel.
They satisfy \(|K A(a_\alpha)|_2\le1\).
For every \(p\) write
\[
           c_p=\sum_\alpha a_\alpha t_{\alpha p}+c_p^0,\qquad
           t_{\cdot p}=G^{1/2}c_p,\quad c_p^0\in\ker G .
\]
For the kernel in this decomposition there is a minor detail.
If \(K A(c_p^0)=0\), the actual raw term on the complementary square need not vanish.
To keep (80) literally in the raw space, use \(G_\theta=G+\theta I\) in place of \(G\) for any sufficiently small \(\theta>0\) at the witness, and take \(c_p^0=0\).
Then \(\sum_p\|t_{\cdot p}\|^2\) is at most \(\sum_p v_p^2\) plus an arbitrarily small number.
The normalized column inequalities hold uniformly in \(\theta\).
There is no lower bound on the Gram eigenvalues in the conditional experiment.

Use as columns of \(U\), in addition to the identity columns, the matrices
\[
                              A^0(a_\alpha) Z'
                           \qquad(1\le\alpha\le b).
\]
These entries have the required bounded degrees in the fixed coefficients of the \(a_\alpha\)'s and the matrix list.
All the remaining exterior terms are now \(U z\) with squared norm cost at most the indicated sum of squares plus any prescribed small allowance.
For the comparison contraction take
\[
                        K_0=\pi_{(K\mathbb C^F)^\perp}\, K.
\]
This differs from \(K\) by rank at most \(|F|\) and
\[
   \|K_0 U\|_{\rm HS}^2\le n+
         \sum_\alpha L^2\|K_0 A^0(a_\alpha)\|_{\rm HS}^2
                                      \le (1+b L^2)n,
\]
since \(K_0 A^0=K_0 A\pi\) and the extra left projection is contractive.
The same calculation holds for a bounded number of lists, also for the terms with \(Z\) a bounded diagonal or identity.
It uses only a normalized Hilbert–Schmidt bound on the measured coefficients.
If the signal count was proved with \(K\) on the full matrices and the tested raw maps differ from them only by restricting both sides to \(F^c\), the rank cost in passing to \(K_0\) on those restricted maps is at most \(2|F|\).
This fits the signal count by decreasing \(\xi\).

There is no circular dependence on \(L\) in this argument.
To spell out the choice, first fix a positive lower bound \(\beta\) for the original signal count and its threshold.
Choose \(L\) large enough for \(C'n/L^2\) to be a small fraction of \(\beta n\), along with all the other raw nuisance dimensions in (80).
In the row proof of (81) arbitrarily small fixed singular thresholds are allowed once the rank fraction is fixed.
In fact in the comparison by \(K_0 H^{-1}\), cut off \(\beta n/8\) directions by taking the threshold \(C''(1+L)/\sqrt\beta\).
The remaining singular threshold of \(H T_{pj}\) can shrink accordingly while the surviving fraction is still at least \(\beta/2\).
In the expectation proof after (81) apply the clipping first to \(H T_{pj}\) divided by this new fixed threshold, with cap one.
The admissible codimensions and row sampling fractions then depend on the rank fraction alone.
Multiply back in the coordinate test, and take the final small disk threshold sufficiently small.
The initial loss from \(F\) is treated by taking \(\xi\) small.
Thus no unknown change of the preconditioner on the fresh entries has been conditioned upon.

For applications where a small residual is known only after multiplication by \(K\), (85) does not by itself transfer that residual to the raw test.
One must give a representation of the residual in the columns of \(U\), or use an equation with a raw small error and prescribed raw translations.
Nor does this conditional lemma assert that a selection independent of the remaining marks can be made when the **norms** \(v_p\) themselves change with those marks.
Both points matter when using the short range of the exterior estimate.

<a id="one-mark"></a>
## Keeping the varying marked letter out of coefficient matrices

The following reduction concerns a single marked letter \(j\) in the [derivative comparison](#classes).
One may take different experiments for different marks.
Consequently one can expose all letters other than \(j\) before the primary and secondary choices for that comparison.
This does not justify conditioning on those letters in a rectangle test on the original law.
The [adaptive test](#adaptive) addresses some of the coefficients that can arise in such a test.

Suppose there is a bounded generator \(\Gamma_j=(0,t_j B_j)\) at the anchor with \(0\le t_j\le2\).
In addition to the [maps for one class](#class-word), the two **exterior** actions used for that class in (26) can each be taken to have an internal occurrence of \(N_j\).
To see this choose the input selector \(e_{\mathfrak c}\) and the input selector for its flipped class.
Both have bounded expressions in the ideal generated by \(N_j\) with the appropriate terminal factors.
Indeed on the diagonal copies of either class the noise is nonzero.
Choose local actions and terminal maps through \(N_j\) attaining identity on those diagonal copies.
Sandwich by the corresponding selector and invert within its corner by a polynomial in the resulting endomorphism, which is identity on those diagonal copies.
Multiplication by this inverse expresses the selector as claimed.
The restrictions to the class and its flip are important since \(j\) can vanish on the other copies.

More explicitly, on the output side of (26) use a local action with a class selector on its right after the output class restriction on the left.
On the input side use a local action with the corresponding input selector on its left.
The diagonal span argument is unchanged and the inverse of the resulting class isomorphism belongs to the reverse corner.
Multiplying a desired output-class summand by that inverse on the left still gives an input factor with the required selector on its left.
The two input prefixes in (30), after flipping the output action, thus each contain a marked occurrence before the final \(L_k\) or \(L_\mu\).
For the primary row representation only these input actions are needed.
For the alternative test the prefixes in (24) retain the internal occurrence from \(K\) of (20).
To use the end of (19) with such a prefix, separate the last local \(e V p\) of (20) first.

For any of these prefixes \(P\) its companion \((0,t_j P^-)\) is a bounded expression, by replacing the indicated earlier occurrence by \(\Gamma_j\).
One can carry that companion throughout the use of (15)–(18), with the same place in the prefix.
At a center where a pure direction was already used there is no need to divide by a vanishing scalar.
At any ordinary position with
\[
                  |q_{ip,j}-h_j(i)\bar h_j(p)|\le C t_j              \tag{86}
\]
the final **marked** letter then needs no substitution of the kind (39).
In fact, for \(T\) having this protected prefix, one has
\[
 \begin{split}
     \phi_p(T M_{j,ip},p_r)
       &=\phi_p(T N_{j,ip},p_r)
              +(q_{ip,j}-h_j(i)\bar h_j(p))p_r y'_p(T^- B_j),\\
     \left|\phi_p((0,t_j T^-) M_{j,ip},p_r)\right|
       &=t_j |y'_p(T^- B_j)|.
 \end{split}                                                       \tag{87}
\]
Thus the new diagonal coefficient in the first equation is a bounded multiple of the pure reading in the second.
Conversely the original ordinary and pure coefficients are bounded by the two actual coefficients, with no division by \(t_j\).
For \(t_j=0\) the discrepancy in (86) is zero.
This argument uses all physical orders.
The companion applied to any other final letter is also pure and hence its coefficient is the corresponding single-orientation reading up to a unit scalar.

For the single crossing of (15) the pure reading has only one phase factor in the receiving site.
Hence (87) recovers the marked terminal coefficients on typical input columns from (8) even with arbitrary remaining phases at the marked pairs, provided (86) holds on all but a small fraction of comparisons at those columns.
If the bound (86) fails on a sparse set of pairs one can keep the discrepancy there as an old coefficient in (39), exposing those pairs before making the changes.
The ordinary discrepancy in (86) on every remaining pair is left in the random column term.
Consequently the **unobserved** final letters to be substituted in (39) can be taken from the unmarked letters and from the previously exposed discrepancies only.
Their coefficient matrices do not change under a toggle of the two retained stars.
The observation estimates and (87) alone do not prove the joint lower bound in (75) when the other, unmarked coefficients can be large.

<a id="variance"></a>
## Entry masks and rank in the actual matrix space

Here is a further uniform estimate at **constant** normalized precision.
Fix a bounded-dimensional deterministic linear space \(\mathcal F\) of families of scalar masks \(f=(f_{il,j})_{i\ne l,j}\) on oriented off-diagonal entries.
The entries in this paragraph use the real arrays \(X\) of the [initial problem](#statement), absorbing deterministic phases into the masks.
Given fixed \(\alpha>0\), there is a deterministic set \(E\) of at most \((\dim\mathcal F)\lceil\alpha n^2\rceil\) oriented triples such that, with probability tending to one,
\[
     s^\downarrow_{\lceil\delta n\rceil}
         \left(\operatorname{diag}d
                   +\left(\sum_j f_{il,j} X_{il,j}\right)_{i\ne l}\right)
                  \ge c_\alpha\max_{(i,l,j)\notin E}|f_{il,j}|        \tag{88}
\]
for all \(f\in\mathcal F\) and every diagonal \(d\), for some fixed \(c_\alpha,\delta>0\).
In particular no upper bound on the other entries of the masks is required.

Take the deterministic exceptional set by the [volume extension](../claims/Yin_C_F0757_v1.md#profiles) on the list of all oriented triples at once, with \(\lceil\alpha n^2\rceil\) allowed exceptions.
When the right-hand maximum is positive normalize it to one.
There are more than \(\alpha n^2\) triples of modulus at least \(1/(3\dim\mathcal F)\), with the zero-dimensional case vacuous.
Some letter has a positive multiple of \(n^2\) such positions.
Some disjoint row and column sets have a fixed positive multiple of \(n^2\) of these positions on their rectangle, by independently labeling the sites with fair bits.
After losing the \(o(n^2)\) entries not meeting the difference cutoff in [the linear row test](../claims/Yin_C_F0419_v1.md#direction), there are still at least \(c n\) columns each meeting at least \(c n\) such rows, for a fixed \(c>0\).
Keep \(m=\lfloor\gamma n\rfloor\) such columns with a sufficiently small fixed \(\gamma>0\).

If the left side in (88) is less than \(t\), a subspace of codimension at most \(\lceil\delta n\rceil\) in these column coordinates has output norm at most \(t\) times its input norm on the indicated rows.
Choose a real vector in this subspace with all entries in \([-1,1]\) and at least \(m-2\lceil\delta n\rceil\) entries of modulus one.
Indeed at an extreme point of the intersection of the cube with the subspace there cannot be more free coordinates than the number of real linear constraints, since otherwise a nonzero variation in those coordinates would be possible in both directions.
Take \(\delta\) sufficiently small compared with \(\gamma\).
By double counting, a fixed positive fraction of the output rows have at least \(c' m\) good terms of modulus at least \(1/(3\dim\mathcal F)\) in their coefficients on this vector.
The copied-row argument there gives at least \(c'' n\) output entries of modulus at least \(c''\sqrt{m/n}\).
For this use allow independent linear combination coefficients of the mask basis in each of the \(m\) input columns.
The real parameter dimension is \(O(m\dim\mathcal F)\), and the bound on large positions uses the clipped energy of that argument.
First take the copy count sufficiently large for all the subset choices, then take \(\gamma\) sufficiently small for the hyperplane count.
The thresholds are fixed since the chosen fractions are fixed.
The output norm thus exceeds \(c''\sqrt{c''m}\), contradicting the subspace bound for sufficiently small \(t\).
There is no diagonal in the tested rectangle.
This proves (88).

For example, if the full matrix family in (68)–(71) is precisely the one in (88) up to arbitrary diagonals and an error of sufficiently small rank, take the trace deficit of \(K\) much smaller than \(\delta n\).
At most \(2\operatorname{Tr}(I-K^2)\) singular directions of \(K\) then have squared stretch below \(1/2\).
Hence (88) lower bounds \(|B(c)|_2\) up to a fixed factor by the uniform sup norm off \(E\), by interlacing and the diagonal completion in (72).
For the limiting construction first use the bound with \(\tau>0\), then take limits of the projected residuals.
This allows changes on the remaining pairs of controlled magnitude to be measured relative to the actual normalized matrix coefficients.
For a fixed small \(\alpha\) the set \(E\) need not have subquadratic size.
One cannot simply declare every entry of \(E\) bad in a test requiring \(o(m n)\) bad entries with \(m=o(n)\).
The distinction between leaving such pairs out of the **marked** graph and using their original randomness in an internal estimate is essential.

<a id="silent-corner"></a>
## Eliminating only the silent input coordinates

We record a further algebraic reduction for arbitrary directions.
It addresses both a mismatch at the silent diagonal and the last bare pure factor.
For clarity take the strict flags at zero drift shifts as in (3).
In (4) now form \(e\) on **all noisy strict layers**, prescribing zero just on the silent diagonal types.
This is the same proof since the noisy types are precisely those with jointly injective noises on the strict diagonal layer.
Use \(p=\Phi(e)\).
On the minus orientation put
\[
        E=e^-,\qquad C=I-E,\qquad P=p^-,\qquad D=I-P .
\]
Here \(C,D\) denote projections on the channel spaces and can be oblique.
The map \(D B_0 C\) from \(C\) to \(D\) is invertible on these corners, with an inverse \(F_s=C F_s D\) in the individual terminal space.
Indeed on every silent diagonal layer it is the full invertible drift.
For membership take the compressed inverse substitution block \(C F^-_{aa} D\), which is the diagonal inverse there.
The resulting products in the two corners are identity up to strictly triangular terms there.
A finite geometric sum corrects the inverse.
Thus
\[
                 F_s B_0 C=C,\qquad
               (F_s B_{j_1} C)\cdots(F_s B_{j_d} C)=0               \tag{89}
\]
for \(d\) at least the number of flag layers, since each \(F_s B_j C\) has zero diagonal on every layer.
If the silent corner is zero use \(F_s=0\).
In particular (89) does not involve a matrix with a different scalar rotation on its diagonal at every site.

For any individual input row multiplier \(H\) the exact transpose equation gives
\[
 \begin{split}
     y'_l(H C)
        ={}&f_l^-(H F_s)-y'_l(H F_s B_0 E)\\
           &-\sum_{p',k} (Z_k)_{lp'} y'_{p'}(H F_s B_k C)
             -\sum_{p',k}(Z_k)_{lp'} y'_{p'}(H F_s B_k E) .
 \end{split}                                                       \tag{90}
\]
The two terms ending in \(E\) have a different status.
If the pure prefix with matrix \(H\) is available before a final ordinary letter in the [first power calculation](#move), the evaluations after it on a fixed basis of the individual stable noise ideal are small on almost all sites.
Indeed that basis can be written with a final ordinary letter by [the stable power identity](../claims/Yin_C_F0657_v1.md#forcing), with the preceding individual factors realized in the pure minus orientation.
Since \(E\) belongs to that ideal, the [stable single-row estimate](../claims/Yin_C_F0668_v1.md#scalar) gives smallness on all ordinary sites after right multiplication by \(E\).
For this use of the estimate apply it to a row already ending in \(E\) and use \(E^2=E\).
Both \(H F_s B_j E\) for \(j>0\) and \(H F_s B_0 E\) are covered.
When using the additional masked probes this last step requires the version of the single-row estimate with those translations, as in [the stable endpoint argument](../claims/Yin_C_F0775_v1.md#stable).
In this application omitted columns in (90) must still be paid for in the physical equations.
On the remaining terms, every further use of (90) on a child strictly advances the number of silent factors on the right, with exact termination by (89).

<a id="centering"></a>
## A common linear choice of angular centers

For a fixed list of scalar functions \(x_i\in\mathbb C^s\) on \(1\le i\le n\), we want a **linear functional on this list** with the robustness property of a quantile.
This allows several dependent angular coefficients in one equation.
Take \(0<\alpha<1/(4s)\).
There are weights \(0\le w_i\le1\) with
\[
      \sum_i(1-w_i)\le\alpha s n,\qquad
      \Lambda(f)=\frac{\sum_i w_i f(i)}{\sum_i w_i},
      \qquad
      |f|\le t\text{ off }\alpha n/2\text{ sites}
                  \ \Longrightarrow\ |\Lambda(f)|\le 2t             \tag{91}
\]
on the span of the given functions.
If constants occur in the span then the estimate applies also after adding an arbitrary constant.
The weights can be chosen by the following continuous regularization, allowing dependence of the vectors \(x_i\) on other bounded parameters of a simultaneous fixed point.

For \(\tau>0\) take a positive semidefinite \(s\)-square matrix \(G\) in the interval \(0\le G\le(\alpha n/\tau)I\).
Use \(w_i=(1+x_i^*G x_i)^{-1}\) and the update
\[
                   G\longmapsto
           \alpha n\left(\tau I+\sum_i w_i x_i x_i^*\right)^{-1}.
\]
The image lies in the same interval.
Take a fixed point by Brouwer, including any other continuous updates on a compact convex product mapping into itself if needed.
At this point
\[
       \alpha n I=\tau G+\sum_i w_i G^{1/2} x_i x_i^* G^{1/2},
                   \qquad \sum_i(1-w_i)\le\alpha s n .
\]
For \(f(i)=x_i^*c\) with \(|f|\le t\) off \(\alpha n/2\) sites, the exceptional sites each cost at most \(\|G^{-1/2}c\|^2\) in the weighted squared sum.
Consequently
\[
      \tfrac12\alpha n \|G^{-1/2}c\|^2\le n t^2+\tau\|c\|^2,
       \qquad
      \sum_i w_i |f(i)|^2\le 2 n t^2+2\tau\|c\|^2 .
\]
Pass to a limit of the weights at fixed \(n\), with convergence of the other parameters specifying the vectors when using a simultaneous fixed point.
For each fixed \(c\) allow \(t\) an arbitrarily small increase before the limit.
Cauchy–Schwarz gives (91), since \(\sum_i w_i\ge3n/4\).
If a full compact product is used at positive \(\tau\), in subsequent formulas one may replace the normalizing denominator by \(\max(3n/4,\sum_i w_i)\) during the update.
This makes the update continuous and agrees at the fixed point.
The argument also works after omitting a prescribed small fraction of rows first and renormalizing the counts by the remaining size.

For each input column \(l\) and letter \(j\) use a version \(\Lambda_{l,j}\) for the functions \(1,q_{\cdot l,j} f_\alpha\), with \(f_\alpha\) a list of profiles on the receiving rows.
For a site-indexed terminal \(T_i\) set
\[
       m_{l,j}(T)=\Lambda_{l,j}(i\mapsto q_{il,j}T_i),
       \qquad
       \epsilon_{il,j}(T)=q_{il,j}T_i-m_{l,j}(T),                    \tag{92}
\]
entrywise on the terminal matrices.
For any scalar \(a\) and linear functional \(b\) on these matrices, (91) implies
\[
 \begin{split}
   &|a+q_{il,j}b(T_i)|\le t\text{ off }\alpha n/2\text{ sites }i
       \quad\Longrightarrow\quad |a+b(m_{l,j}(T))|\le2t,\\
   &\#\{i:|a+b(\epsilon_{il,j}(T))|\ge |a|/4\}>\alpha n/2
                                                          \quad(a\ne0).
 \end{split}                                                       \tag{93}
\]
This holds if all scalar entries of \(T_i\) belong to the indicated span of \(f_\alpha\).
The second assertion follows since the \(\Lambda_{l,j}\) value is exactly \(a\).
It also applies to sums of such centered terms when the same functional is used throughout.
In particular this construction does not require the center for the last letter to be a unit scalar.

<a id="drift-silent"></a>
## Matching the shifted diagonal by a finite triangular recurrence

Here we give the exact equations for the proposed use of (90)–(93).
They concern the algebra of the elimination.
In particular we do not assume that a continuous choice depending on all entries can be used as old data of an independent rectangle.

Fix a crossing from the anchor \(o\) with color \(a\), normalize \(h_a(o)=1\), and take \(U(i)=P_{ro} C_* N_{a,oi}\) with a fixed input prefix and terminal \(C_*\) at the anchor.
The plus component is constant and the minus component has scalar factor \(\bar h_a(i)\).
Use the ordinary fixed substitution \(\mathcal V\) with inverse \(F\).
Keep explicit auxiliary indices and set
\[
               T^0_{i,ab}=U(i) F_{ab},\qquad
               T_{i,ab}=T^0_{i,ab}+(0,R_{i,ab}),\qquad R_{i,ab}D=R_{i,ab}.
\]
In these formulas \(a,b\) on \(F\) and \(R\) denote auxiliary indices, separately from the fixed crossing color.
Apply (92) on \(T^-\) for each block.
For any prescribed \(Q\), weights in (92) and scalar denominators \(d_i>0\), define
\[
     L_{i,ab}(T)=\sum_{j,l}\epsilon_{il,j}(T^-_{\cdot,ab})
                                  B_j (W_j)_{il} Q_{li}/d_i .
\]
One can take \(d_i=\max(1/2,Q_{ii})\) when \(Q\) is as in (76).
Require
\[
    R_{i,ab}=-\left[
          \sum_{j,c}\big(m_{i,j}(T^-_{\cdot,ac})-(T^0_{i,ac})^-\big)
                         B_j (U_j)_{cb}
                        +L_{i,ab}(T)\right]F_s .                     \tag{94}
\]
For fixed weights and \(Q\) this equation always has a unique solution.
Indeed its linear part in the collection of \(R\)'s is a sum of site-index operations and right multiplications by \(B_j F_s\).
After \(d+1\) steps every such word vanishes by (89).
The affine iterates from zero thus give the exact solution, continuous in the prescribed numerical data.
If the weights are nonnegative averages, \(\|Q\|\le1,\ d_i\ge1/2\), and the row norms of the \(W_j\)'s are bounded by \(C\), the iterates are bounded with a constant depending on \(C\) and the displayed fixed data.
For the term containing \(Q\) use Cauchy–Schwarz on the row and its corresponding column of \(Q\).
This argument for boundedness also applies when (94) is imposed only on a prescribed row set with those bounds and \(R=0\) elsewhere.

For the physical expansion abbreviate
\[
 \begin{split}
       z_{l,j,ab}
          &=s_l((T^0_{i,ab})^+ A_j)
                      +p_r y'_l\big(m_{l,j}(T^-_{\cdot,ab}) B_j\big),\\
       G_{il,ab}
          &= \sum_j \epsilon_{il,j}(T^-_{\cdot,ab}) B_j (W_j)_{il},
           \qquad
       G'_{il,ab}=G_{il,ab}-\delta_{il}L_{i,ab}(T).
 \end{split}
\]
The first line is independent of \(i\).
The solution equation after \(T_{i,ab}\) reads
\[
 \begin{split}
   \psi_i(T_{i,ab},p_r)
      ={}& \delta_{ab}\phi_i(U(i),p_r)
          -\sum_{j,c}z_{i,j,ac}(U_j)_{cb}
          +\sum_{l,j} (W_j)_{il} z_{l,j,ab}\\
       &+\sum_l p_r y'_l(G'_{il,ab} C)
          +\sum_l p_r y'_l(G_{il,ab} E)\\
       &+p_r y'_i\left(
           \left[
             R_{i,ab}B_0+
             \sum_{j,c}\big(m_{i,j}(T^-_{\cdot,ac})-(T^0_{i,ac})^-\big)
                         B_j(U_j)_{cb}
           \right] E\right).
 \end{split}                                                       \tag{95}
\]
To check it, expand the noises with (92) first.
The local identity \(F_{ab}N_0=\delta_{ab}I-\sum F_{ac}N_j(U_j)_{cb}\) gives the displayed subtraction with \(T^0\).
Replacing its minus term by the center introduces the **positive** difference in the last line.
The unpaired drift contributes \(R_{i,ab}B_0\).
By (94) and \(F_s B_0 C=C\), the sum of these two corrections on \(C\) is \(-L_{i,ab}(T) C\).
This is precisely the diagonal in \(G'\).
The components on \(E\) have been retained explicitly.

The fourth term of (95) can now use (90) with \(H=G'_{il,ab}\), while the terms ending in \(E\) are candidates for the stable estimate above.
In particular at a site with \(Q_{ii}\ge1/2\), for each channel entry of \(G'\) its matrix on the sites satisfies
\[
                             (G' Q)_{ii}=0 .
\]
This is exactly the cancellation needed on the right of (77) in a test modulo an arbitrary diagonal.
The recurrence is linear in the family of solution functionals, since the maps \(R\) in (94) are prescribed independently of those functionals.
If only the angular profiles and their coefficients are among the variables of a simultaneous fixed point, the nilpotence still proves (94) after those variables are fixed.

For a bounded list of prefixes depending on additional channel parameters, one can test the needed functions in (91) simultaneously without introducing a separate center for each prefix.
At fixed values of the site weights and \(Q\), the entries of (94) and the \(G\)'s are in fixed-dimensional lists of scalar site coefficients with bounded-degree expressions in the auxiliary channel parameters.
This follows by the finite expansion of the iterates, separating each scalar site sum from its channel factor at every step.
Include those coefficients individually in the lists.
In the angular update of (91) use a continuous truncation of the weights as stated there.
For (78) allow the prescribed matrices to depend also on these weights by the same formulas.
At fixed size, all relevant coefficient entries remain bounded on these compact weight and contraction sets, independently of the size of the ridge inverses in (91).
Hence the argument taking \(\delta\) to zero in (78) still applies at simultaneous fixed points with (91), followed by the common ridge limit.
This establishes an algebraic compatibility of the diagonal and angular completions.
It leaves open the use of the resulting site coefficients in a fresh test if they depend on the very rectangle being tested.

<a id="pilot"></a>
## Withholding a random sparse set of pairs for the exterior test

The coordinating agent suggested withholding a sparse set of pairs instead of a whole fresh rectangle.
The following gives the conditional estimate for that use.
It allows the choice of the matrix spaces, including the testing rows themselves, to depend on which pairs were withheld.

For each unordered pair and letter take independent Bernoulli indicators with a common probability \(p_n\in(0,1]\), independent of the array.
Keep the same indicator on reversal.
Let \(\mathcal P_n\) denote the indicated triples.
Take \(m=o(n)\) with \(p_n m/\log n\to\infty\).
Use \(m\le h\le\xi n,\ |F|\le6h\) as in [the conditional estimate](#adaptive-statement).
Allow a fixed set of eligible triples, or a family described by bounded-degree signs in \(O(n)\) real parameters with a bounded number of signs per triple, on an independent specification.
All the following statements are simultaneous on the indicated choices of supports.

Suppose \(\mathcal T\) is a set of at least \(\alpha n h\) eligible oriented triples with \(i\in F^c,\ l\in F\), for fixed \(\alpha>0\).
The triples in \(\mathcal T\) are specified by boundedly many polynomial signs per triple of bounded degree in \(O(n)\) common real parameters, with coefficients independent of the Bernoulli indicators.
Then with probability tending to one
\[
               |\mathcal T\cap\mathcal P_n|\ge \alpha p_n n h/2.      \tag{96}
\]
There are at least \(c_\alpha n\) rows each containing at least \(c_\alpha p_n h\) such incidences.
Indeed, for each fixed support and sign pattern the tested indicators are distinct, since the two site sets are disjoint.
The exponential Markov bound on their binomial sum gives failure at most \(\exp(-c\alpha p_n n h)\).
The [polynomial sign estimate](../claims/Yin_C_F0409_v2.md#signs) bounds the number of patterns by \(\exp(O(n\log n))\), since there are \(O(n^2)\) polynomials.
The same estimate holds including equality as in [the mixed parameter count](#adaptive-count).
This pays for all sizes of the support and all subsets, as \(p_n m\gg\log n\).
For the assertion about the rows use also the uniform upper bound
\[
       \#\{(i,l,j)\in\mathcal P_n:i\in I,\ l\in F\}
                     \le \alpha p_n n h/8
                        \quad(|I|\le c n,\ I\cap F=\varnothing)
\]
for sufficiently small \(c\) depending on \(\alpha,g\).
For fixed \(I,F\) the mean is at most \(6g c p_n n h\), so the exponential Markov bound at one and a subset union prove it.
If fewer than \(c n\) rows have at least \(\alpha p_n h/8\) incidences, their union with the other rows contradicts (96).
No individual row degree bound against an adaptively chosen support was assumed.

In particular (96) applies when the scalar coefficient at a triple is
\[
                \sum_{\nu=1}^b
                     F_{\nu j}(i,l)\,a_{i,\nu j} b_{l,\nu j},         \tag{97}
\]
for a bounded number of prescribed masks \(F_{\nu j}\) independent of the indicators and arbitrary complex row and column parameters.
Use one threshold on the squared modulus.
The row and column variables, the subset of selected letters at each column and the testing rows can all be chosen after the indicator set is known.
For example a term \(r_i^* K D_\nu e_i\) is a **single row parameter** when the dependence on \(l\) is only through the scalar coefficient of \(D_\nu\) and a prescribed unit multiplier \(q_{il,j}\).
The entries of \(K D_\nu\) themselves need no low-degree dependence on those parameters.
This applies also to direct diagonal terms in (74) if the dependence of the diagonal on \(i,l\) is of the form (97).

Now condition on the indicators and on all entries except the eligible indicated pairs between \(F^c,F\).
Assume the conditional law at those remaining positions has the difference bound (2) of [the whole-column estimate](../claims/Yin_C_F0764_v1.md#statement) with
\[
                         n\gamma_n^2=o(p_n m).
\]
Require all the **uncontracted** data of the [conditional experiment](#adaptive-statement) to be prescribed under this conditioning as there.
Assume that the dense incidence conclusion (82) before thinning uses eligible triples and that its evaluated coefficients have the form (97).
These hypotheses are about the formulas before sampling the remaining scalar entries.
They permit the auxiliary contraction \(K_0\) in (80) to depend on those entries as before.

By the unit cap, a fixed positive multiple of \(nh\) incidences in (82) have modulus above a fixed positive constant.
Use (96) on those incidences.
The energy bound in (82) becomes a lower bound of order \(p_n h\) on a fixed positive fraction of the rows.
Consequently (80) holds with \(u\sqrt{p_n h}\) in place of \(u\sqrt h\), at the same arbitrary fixed exponential rate, conditional on the successful thinning event.
Indeed the [sparse approximation](#adaptive-round) preserves the new scale, the disk threshold in each row is now \(t\sqrt{p_n h/n}\), and the ratio in [the linear concentration bound](../claims/Yin_C_F0419_v1.md#direction) uses \(n\gamma_n^2/(p_n h)=o(1)\).
The copies, pattern bound and choices of all fixed constants are unchanged.
The same proof with \(U=I\) works for the [original fixed-space test](../claims/Yin_C_F0764_v1.md#separation).
If a deterministic or random set of eligible triples has already removed all the useful incidences of a direction before thinning, (96) gives no replacement for that loss.
In particular one should either verify the dense incidence bound on the eligible pairs, or count only an \(o(m n)\) loss there before thinning.

<a id="mean"></a>
## Choosing the diagonal before exposing the entries

There is a way to avoid an upper bound on the largest angle in a test of the type [above](#adaptive-statement).
Here we prove the matrix estimate for a fixed family of profiles.
The coefficients of the centering and the scalar diagonal corrections will be old, while the actual left multiplier can be chosen from the full sample.
The result uses independence on the unordered pairs, with no truncation on the size of the entries.
One can first expose a list of candidates at every pair and leave arbitrary independent finite choices at those pairs.
This includes two candidates selected with equal probability.
The deterministic parts and the reflected entries can both be present.

Let \(D_1,\ldots,D_b\) be \(n\)-square matrices depending on at most \(C n\) independent finite records, with \(b,C\) fixed.
Suppose changing any one record changes each \(D_j\) by rank at most \(C\).
In particular one can take a record to be all choices of the strict upper data with a given smaller endpoint.
This works for any fixed entry masks applied to the physical letters and their reflections, since a record then changes one row and one column.
All expectations and probabilities in the proof are conditional on any old data used to prescribe the family and the laws of the records.

Fix \(0<\lambda<1\), \(0<\eta<1/b\).
For any \(\tau>0\) there are deterministic \(t_i>0,\ \theta_{ij}\in\mathbb C\), and a deterministic positive definite \(b\)-square matrix \(G\).
Put \(T=\operatorname{diag}t\), and write
\[
     A_j=D_j-\operatorname{diag}_i\theta_{ij},\qquad
     A(c)=\sum_j c_j A_j,\qquad
     \mathcal B=[A_1\ \cdots\ A_b](G^{1/2}\otimes I_n).
\]
Define, on the full sample,
\[
      X=(I+\lambda T^{-1}+\mathcal B\mathcal B^*)^{-1},\qquad
      K=X^{1/2}.
\]
These choices satisfy
\[
 \begin{split}
     t_i&=\mathbb E X_{ii},&
     \mathbb E(e_i^*X A_j e_i)&=0,\\
      \mathbb E \operatorname{Tr}(I-X)&\le(\lambda+b\eta)n,&
      \|K T^{-1/2}\|&\le \lambda^{-1/2},\\
      \|K A(c)\|&\le\|G^{-1/2}c\|,&
      \mathbb E |K A(c)|_2^2
               &=\eta\|G^{-1/2}c\|^2-\frac{\tau}{n}\|c\|^2 .
 \end{split}                                                       \tag{98}
\]
As before \(|L|_2^2=n^{-1}\operatorname{Tr} L^*L\).
The quotient \(\theta_{ij}=\mathbb E(e_i^* X D_j e_i)/t_i\) uses the **mean** of the weighted diagonal.
For example if \(D_j=\operatorname{diag}f\, Z\), the numerator uses \(\sum_k X_{ik} f_k Z_{ki}\), with the sum inside the expectation.
This formula is linear on the whole prescribed matrix list for the fixed weights \(X\).

Let \(\mathscr L\) be at most \(n^{C'}\) deterministic linear spaces of diagonal matrices, each of dimension at most \(C'\).
The dimension bound is fixed.
For \(\tau=0\) interpret (98) by the limiting procedure below.
With probability at least \(1-\exp(-c_0 n)\), simultaneously for every \(c\) and every \(L\) in the union of \(\mathscr L\), one has
\[
  \#\{k: s_k(K(A(c)+L))\ge c_0 v(c)\}\ge c_0 n,\qquad
           v(c)^2=\eta^{-1}\mathbb E|K A(c)|_2^2>0.                 \tag{99}
\]
Here (99) is asserted at the ridge limit \(\tau=0\).
At a positive ridge use the same conclusion on
\(\tau\|c\|^2\le\tfrac12\eta n\|G^{-1/2}c\|^2\).
In all cases \(\|K A(c)\|\le\sqrt2\,v(c)\) in the indicated range.
The constants depend only on \(b,C,C',\lambda,\eta\).
In particular the spaces can include a separate span of the functions
\(1,q_{\cdot p,j} f_\alpha\)
multiplied by any one prescribed diagonal unitary for each \(p,j\).
There is no bound on the coefficients in these spans, nor a lower bound on their conditioning.
The uncontracted spaces must be known before the independent records.

<a id="mean-choice"></a>
### The stationary identities and the ridge limit

Use the [objective for the diagonal completion](#ridge), with a separate \(X\) for each outcome of positive probability, a common \(G\) and common scalars \(\theta_{ij}\).
Replace \(\operatorname{Tr}X-\log\det X\) and the last sum by their expectations and use the term \(\lambda\sum_i\log\mathbb E X_{ii}\) in place of the previous coordinate term.
At fixed \(X,G\) the minimizing diagonal is the quotient just given, by taking the weighted normal equations.
The reduced objective is continuous, and coercive on the positive definite matrices at this fixed size.
Indeed concavity of the logarithm and Hadamard's inequality give the lower bound
\(\mathbb E(\operatorname{Tr}X-(1-\lambda)\log\det X)\)
for the terms in \(X\) preceding the last sum.
There are finitely many outcomes and each has positive probability.
Differentiation at a minimum in the separate \(X\)'s gives the displayed formula for \(X\).
In the \(G\) variable it gives
\[
       \tau I+\mathbb E\big(\operatorname{Tr}(A_j^*X A_k)\big)_{jk}
                                     =\eta n G^{-1}.
\]
The two matrix equations imply (98) by multiplication and traces, since
\(\mathbb E\operatorname{Tr}(X T^{-1})=n\).

For the limit it suffices to retain \(T,X,\theta\) at each positive ridge, and to use the **Gram form** \(v(c)^2=\eta^{-1}\mathbb E|K A(c)|_2^2\) afterwards.
There is a minor issue at small \(t_i\), since a quotient defining \(\theta_{ij}\) could diverge.
Here is an equivalent formulation avoiding that issue.
Use as raw data the original \(D_j\) and the rescaled completion
\(\widehat\theta_{ij}=\sqrt{t_i}\theta_{ij}\).
Use \(J=K T^{-1/2}\) and
\[
       \widehat A_j=T^{1/2}D_j-\operatorname{diag}\widehat\theta_{\cdot j}.
\]
Thus \(J\widehat A_j=K A_j\).
We have
\[
          |\widehat\theta_{ij}|^2\le\mathbb E\|K D_j e_i\|^2,\qquad
          \|J\|\le\lambda^{-1/2},\qquad
          \mathbb E\|J e_i\|^2=1 .                                  \tag{100}
\]
The first inequality is Cauchy–Schwarz in the weighted columns.
Take a convergent subsequence of \(T,\widehat\theta,J\) at this size on all outcomes.
Use \(K=J T^{1/2}\) in the limit.
The normalized matrices are \(J\widehat A(c)\), and a raw diagonal \(L\) in rescaled coordinates is tested as \(J(\widehat A(c)+L)\).
All estimates involving \(K A\) at zero ridge mean this product \(J\widehat A\), even if some \(t_i=0\).
We prove (99) directly for the rescaled coordinates with any prescribed spaces there.
Taking \(L=T^{1/2}L_0\) gives the original interpretation wherever the unscaled notation makes sense.

<a id="mean-concentration"></a>
### Concentration of the regularized products

For a fixed \(c\) with \(\|G^{-1/2}c\|\le1\) and any deterministic diagonal \(L\) of norm at most one, the normalized traces of
\[
          A(c)^*X A(c),\qquad
           L^* J^*J L,\qquad L^* J^* K A(c)                         \tag{101}
\]
are concentrated at their means within any fixed tolerance \(u>0\), except with probability at most \(6\exp(-c_u n)\) after adjusting the constant.
For the complex trace apply the real estimate separately to its two parts.
The norms are bounded by (98)–(100).
A change in a single record alters each matrix in (101) by bounded rank.
Indeed the difference of the two inverses \(X\) has bounded rank by the resolvent identity, without a lower bound on how small \(T\) can be.
In the last two products use
\(J^*J=T^{-1/2}X T^{-1/2}\)
and \(J^*K=T^{-1/2} X\).
The normalized traces therefore change by at most \(C_1/n\), by bounding the absolute trace by rank times operator norm.
The exponential bound follows by exposing the independent records in order.
The conditional expectation martingale for the normalized trace has increments in intervals of length at most \(C_1/n\).
The exponential moment bound for a centered variable in an interval of length \(a\) is \(\exp(s^2a^2/8)\) at parameter \(s\), by convexity applied to the two endpoints.
Multiplication of these bounds and optimization in \(s\) gives the assertion.
The same concentration holds for \(\operatorname{Tr}X/n\).
The means of the middle and last traces in (101) are respectively \(|L|_2^2\) and zero.

The bounded rank differences pass to the limits of the three product matrices in (101) by closedness.
At zero ridge use \(J\widehat A(c)\) in these products for \(v(c)\le1\).
The norm bounds follow from (98) with the ridge term tending to zero at fixed \(c,n\).
There are finitely many outcomes and every coefficient is in a fixed-dimensional space, so identities for all \(c\) follow by taking the limit on the matrices of the forms.
Thus the martingale argument also applies directly at the limit, including for any deterministic choice of diagonal spaces made **after** the limiting numerical data have been obtained.

<a id="mean-unbounded"></a>
### Deleting the large coordinates of a competing diagonal

Normalize \(\|G^{-1/2}c\|=1\) at positive ridge, or \(v(c)=1\) at zero ridge.
Write \(B=J\widehat A(c)\), so \(\|B\|\le1\) and \(\mathbb E|B|_2^2\ge\eta/2\).
For a zero direction of \(v\) at the limit, \(J\widehat A(c)=0\) at every outcome of positive probability.
One can therefore use the quotient by this null space in the normalization.

Fix \(0<\epsilon<\eta/16\) and a large fixed \(M\).
Within the indicated diagonal spaces the sets
\[
                 S(L)=\{i: |L_{ii}|>M\}
\]
have at most polynomially many possibilities by [the sign bound](../claims/Yin_C_F0409_v2.md#signs) in a bounded number of variables.
The varying threshold can also be included.
Test the middle trace of (101) at the coordinate projections of all these sets.
For \(|S|\ge\epsilon n\) this gives
\[
                    \|J\pi_S\|_{\rm HS}^2\ge |S|/2
\]
simultaneously with exponentially small failure.
Since \(\|J\|\le\lambda^{-1/2}\), this guarantees at least \(c_{\lambda,\epsilon} n\) singular values of \(J\pi_S\) above a fixed positive constant.
On the columns \(S\) of \(J L\) they are multiplied at least by \(M\), by the singular value inequality for right multiplication by an invertible matrix.
Take \(M\) sufficiently large that subtracting the norm-one \(B\) retains the required lower bound.

On the complement of any such \(S\) test the last trace of (101) for the corresponding restricted diagonal space and all its elements of sup norm at most \(M\).
The concentration is uniform by a net of constant cardinality for any fixed tolerance in this bounded-dimensional normed space, using the bound on \(\|J\|\).
For the coefficient \(c\) use the same argument on its unit ball for the stated normalization, using the norm bound on \(B\).
For instance a maximal separated set at mesh \(a\) of the real unit ball of a space of dimension \(r\) has size at most \((1+2/a)^r\) by disjoint balls of radius \(a/2\).
The first trace is similarly uniform.
Consequently, if \(|S|<\epsilon n\), then except with exponentially small failure
\[
      |(B+J L)\pi_{S^c}|_2^2
          \ge |B|_2^2-\epsilon
                 -2\left|n^{-1}\operatorname{Tr}
                                 (\pi_{S^c} L^* J^* B)\right|
          \ge\eta/4
\]
by taking the two trace tolerances sufficiently small.
The loss \(\epsilon\) uses \(\|B\|\le1\).
The operator norm on these restricted columns is at most \(1+M/\sqrt\lambda\).
This gives a positive fraction of singular values above a fixed positive threshold.
Restriction of input columns can only decrease each singular value.
Combining the two cases proves (99), by homogeneity.
All statements here permit a choice of \(L\) depending arbitrarily on the fresh records **inside** one of the specified spaces.
No union over the entries of the matrix \(K\) has been taken.

<a id="successive"></a>
## Successive corrections with a common final matrix estimate

The diagonal choice in (98) can be used repeatedly, with new profiles computed from the **old** diagonal choices only.
This is useful for (94), whose iterates have bounded length.
We describe the inductive statement precisely because simply recalculating the old diagonals after adjoining the new matrices would not preserve the recurrence.

Fix a number of steps and a bound on the number of matrices at each step.
Use the independent finite records of [the preceding estimate](#mean).
The following numerical choices are conditional on the original old data, even at the last step.
We start with \(X_0=I,\ t_{0i}=1\).
At step \(l\) prescribe a finite bounded-length list \(D_{lj}\) of matrices, possibly using the preceding numerical choices.
The rank change on modifying one record must be bounded uniformly at each step, with the numerical choices held fixed.
Assume also
\[
               \sup_{i,j}\mathbb E\|X_{l-1}^{1/2} D_{lj}e_i\|^2
                          \le C .                                  \tag{102}
\]
One can use a separate fixed \(C\) at each step depending on all previous fixed constants.
The dependence on the preceding choices in (102) is allowed, but the matrices as functions of the records must be specified before those records are sampled.
The letter \(l\) in this section denotes a step.

At ridge \(\tau>0\) the construction supplies
\[
         0<X_l\le X_{l-1},\qquad
         t_{li}=\mathbb E(X_l)_{ii},\qquad T_l=\operatorname{diag}t_l,
           \qquad A_{lj}=D_{lj}-\operatorname{diag}\theta_{\cdot,lj}.
\]
The matrices \(X_l\) depend on the records.
All \(T_l\) and diagonals \(\theta_{\cdot,lj}\) are numerical choices made in advance.
For arbitrarily small fixed total loss \(\zeta\) we can require
\[
 \begin{split}
       \operatorname{Tr}(I-T_l)&\le\zeta n,&
       \|X_l^{1/2}T_l^{-1/2}\|&\le C_l,&
            \max_{i,j}\sqrt{t_{li}}\,|\theta_{i,lj}|&\le C_l
 \end{split}                                                       \tag{103}
\]
with fixed constants allowed to grow through the bounded number of steps.
The small losses at the successive steps can depend on the preceding constants.

Write \(A(c)\) for any combination of the full list of all \(A_{lj}\) through the last step \(s\), and set
\[
            v(c)^2=\mathbb E|X_s^{1/2} A(c)|_2^2.
\]
At zero ridge use the rescaled convention below.
Then there are fixed \(c_*,C_*>0\) such that
\[
 \begin{split}
        \|X_s^{1/2}A(c)\|&\le C_* v(c)\quad\text{on every outcome},\\
        \#\{k:s_k(X_s^{1/2}(A(c)+L))\ge c_*v(c)\}
                       &\ge c_*n\qquad(v(c)>0)
 \end{split}                                                       \tag{104}
\]
where the second assertion holds with failure probability at most \(\exp(-c_* n)\) simultaneously for all \(c\) and \(L\) in any union of polynomially many deterministic diagonal spaces of bounded dimension.
The spaces can be chosen from the **completed list of numerical choices**.
No union over all possible such collections is claimed.
The statement for small sizes is only needed for \(n\) above a fixed bound.

<a id="successive-choice"></a>
### Projection on the earlier matrix directions

Use the following inductive description at a positive ridge.
Keep a list \(H_1,\ldots,H_a\) of normalized matrix directions, initially empty.
They have bounded rank changes when one record changes.
Write \(H(u)=\sum u_k H_k\).
With \(X_-=X_{l-1}\), suppose that
\[
    \|X_-^{1/2}H(u)\|\le C_-\|u\|
\]
on every outcome, and that the second assertion of (104) holds for \(X_-,H(u)\) with size \(\|u\|\) in place of \(v(c)\).
This inductive property is for any prescribed collection of diagonal spaces, with constants uniform over the collection subject to the given dimension and cardinality bounds.
For each fixed deterministic choice \(u,L\) it gives, in particular,
\[
         \mathbb E |X_-^{1/2}(H(u)+L)|_2^2\ge c_-\|u\|^2 .          \tag{105}
\]
For (105) use just the span of that \(L\) and take \(n\) sufficiently large.
The assertion holds also for \(L\) of arbitrarily large norm.

Suppress the step in the new matrices \(D_j\).
Use (98) with the following changes to its objective.
Replace \(\mathbb E\operatorname{Tr}X\) by \(\mathbb E\operatorname{Tr}(X_-^{-1}X)\).
Vary also a common matrix \(P\) of scalar coefficients and use residuals
\[
       R_j=D_j-H(Pe_j)-\operatorname{diag}\theta_{\cdot j}
\]
in the last sum.
These \(R_j\) are the residuals for the minimization, distinct from the coefficients called \(R_{i,ab}\) in (94).
The minimum exists.
For fixed \(X,G\) the last variables minimize a positive quadratic least squares problem in a finite-dimensional image.
The projection is common across the new columns and is independent of \(G\), since \(G\) is invertible.
The image of the earlier directions is independent modulo the diagonals by (105).
The Gram inverse on this fixed image is continuous on the positive definite matrices, and coercivity follows exactly as for (98) since \(X_-^{-1}\ge I\).

Use \(X=X_l,\ T=T_l\) at the minimum.
Write \(\mathcal R=[R_1\ \cdots\ R_b](G^{1/2}\otimes I)\), with \(b\) the current number of new matrices.
The stationary equations are
\[
 \begin{split}
     X&=(X_-^{-1}+\lambda T^{-1}+\mathcal R\mathcal R^*)^{-1},\\
     \mathbb E(e_i^* X R_j e_i)&=0,\qquad
                   \mathbb E\operatorname{Tr}(H_k^* X R_j)=0,\\
     \tau I+\mathbb E(\operatorname{Tr}(R_j^* X R_k))_{jk}
                              &=\eta n G^{-1}.
 \end{split}                                                       \tag{106}
\]
Here \(\lambda,\eta\) are chosen anew at the step.
The inverse \(X^{-1}\) and \(X\) have bounded rank changes since \(X_-^{-1}\) does and all numerical coefficients are common across the outcomes.
The comparison contraction \(V=X^{1/2}X_-^{-1/2}\) satisfies
\[
   \mathbb E \operatorname{Tr}(I-V^*V)\le(\lambda+b\eta)n,\qquad
       \|X^{1/2}T^{-1/2}\|\le\lambda^{-1/2}.
\]
The trace bound follows from (106) as for (98).
It also bounds \(\mathbb E\operatorname{Tr}(X_--X)\), since \(0<X_-\le I\).
This proves the first two estimates of (103) by addition.

The normalized trace of \(V^*V\) is concentrated about its expectation to any fixed precision with exponential failure.
To justify the rank argument here one should avoid a difference of two variable square roots.
Use the similar matrix \(X X_-^{-1}\), or equivalently the generalized eigenvalues of \(X_-^{-1}\) relative to \(X^{-1}\).
They lie in \([0,1]\).
Changing one record changes the positive inertia index of \(X_-^{-1}-t X^{-1}\) by at most a fixed constant for each \(t\), by restricting the quadratic forms to the kernel of the difference.
Integrating these counts over \([0,1]\) gives the bounded change of the trace.
The martingale proof of [the concentration estimate](#mean-concentration) applies.

Choose \(\lambda,\eta\) sufficiently small compared with the earlier singular value count.
With exponentially small failure the number of singular values of \(V\) below \(1/2\) is then less than half that count, by its trace deficit.
It follows that the earlier lower bound survives multiplication by \(V\), with decreased constants.
Indeed on the complement of the right singular directions below \(1/2\), multiplication by \(V\) is bounded below by \(1/2\), and imposing that the image land there costs at most the dimension of those directions.
Thus (105) holds with \(X\) replacing \(X_-\), with another fixed constant.
This applies to each fixed deterministic \(L\), including choices from the new minimization, without an independence assertion between the two contractions.

For a new column the minimizing property and (102) give
\[
       \mathbb E|X^{1/2}R_j|_2^2\le
          \mathbb E|X^{1/2}D_j|_2^2\le C .
\]
Apply the last version of (105) to \(D_j-R_j\).
It gives \(\|P e_j\|\le C_1\), by the triangle inequality in the expected squared norm.
The diagonal normal equation now gives
\[
     t_{li}|\theta_{ij}|^2
          \le\mathbb E\|X^{1/2}(D_j-H(P e_j)) e_i\|^2\le C_2 .
\]
Here (102) bounds the original column and the operator norm bound on \(H\) controls the earlier combination.
This proves all of (103).

<a id="successive-test"></a>
### Adjoining the new directions

On the new coefficient space let \(M\) be the Gram matrix of
\(\mathbb E|X^{1/2}R(w)|_2^2\), where \(R(w)=\sum_j w_j R_j\).
Take an orthonormal eigenbasis and retain the eigenvectors with eigenvalues \(m_j\ge\tau/n\).
Adjoin the corresponding \(R(w_j)/\sqrt{m_j}\) to the list of normalized directions.
For their combination \(N(v)\) the last equation of (106) and the operator bound in (98) give
\[
         \mathbb E |X^{1/2}N(v)|_2^2=\|v\|^2,\qquad
         \|X^{1/2}N(v)\|\le\sqrt{2/\eta}\,\|v\|.
\]
The discarded part of \(R(w)\) has contracted operator norm at most
\(\sqrt{2\tau/(n\eta)}\,\|w\|\) on every outcome.
All normalized directions still have bounded rank changes regardless of the eigenvalues, because their scalar coefficients are deterministic.

We check the lower bound for \(H(u)+N(v)+L\) with size \(\|(u,v)\|\).
If \(\|v\|\le c\|u\|\) for a sufficiently small fixed \(c>0\), use the surviving earlier bound after \(V\) and the last operator bound on \(N(v)\).
In the other case normalize \(\|v\|=1\), so \(\|u\|\) is bounded by a fixed constant.
Use the [large-coordinate argument](#mean-unbounded) on \(T^{1/2}L\), with \(J=X^{1/2}T^{-1/2}\).
The norms of \(X^{1/2}H(u)\) and \(X^{1/2}N(v)\) are now bounded.
If the set of large coordinates has at least a sufficiently small fixed fractional size, the same restriction to those coordinates gives the lower bound by taking \(M\) in that argument sufficiently large.
Otherwise retain the complement \(S^c\).
In the squared normalized Hilbert–Schmidt norm expand only the square of \(X^{1/2}N(v)\) and its cross term with \(X^{1/2}(H(u)+L)\).
The square of the remaining sum is nonnegative.
On the full square the mean cross term with \(H(u)\) vanishes by (106).
It is concentrated by the same rank argument as for (101), since \(H(u)^* X N(v)\) has bounded norm and bounded rank changes.
Restriction away from \(S\) changes that normalized trace and the squared norm of the new term by at most a fixed constant times \(|S|/n\), by the operator bounds.
For the cross term with the diagonal use (101) on the restricted diagonal as before, with \(N(v)\) in place of \(A(c)\).
Its mean vanishes separately on every coordinate by (106).
The bounded-dimensional nets apply uniformly to \(u,v\) and the restricted diagonal, even if the earlier and later profiles have extremely different scales.
Taking the tolerances and the fractional size of \(S\) sufficiently small leaves squared normalized Hilbert–Schmidt norm at least \(1/2\) on the retained columns.
The operator norm there is bounded.
This gives the desired singular count and completes the induction.

<a id="successive-limit"></a>
### Returning to the original coefficients

Each \(A_{lj}\) equals its residual in (106) plus a bounded combination of previously retained directions.
Its residual is a bounded combination of the new directions up to the discarded terms just estimated.
Indeed the entries of the unnormalized Gram matrix \(M\) are bounded by (102).
The later contractions only decrease the norm of the discarded terms.
Thus at the end there is a bounded deterministic linear map \(U_\tau\) on the original coefficient list such that
\[
     \|X_s^{1/2}(A(c)-H_{\rm end}(U_\tau c))\|
                          \le C\sqrt{\tau/n}\,\|c\| .                \tag{107}
\]
The number of retained directions may be fixed along a subsequence.
Their contracted operator norms are bounded, and the final lower bound for the retained list, applied with zero diagonal and then averaged, shows that
\[
       c_1\|U_\tau c\|-C\sqrt{\tau/n}\,\|c\|
              \le v(c)\le C_1\|U_\tau c\|+C\sqrt{\tau/n}\,\|c\|.
\]

Take the ridge limit at fixed \(n\) and finitely many outcomes.
Use the old numerical lists with convergent subsequences, as well as \(U_\tau\).
The rescaled raw data are
\[
      J_s=X_s^{1/2} T_s^{-1/2},\qquad
      \widetilde D_{lj}=T_s^{1/2}D_{lj},\qquad
      \widetilde A_{lj}=\widetilde D_{lj}
                   -\operatorname{diag}_i\sqrt{t_{si}}\theta_{i,lj}.
\]
For the limit here assume \(\widetilde D_{lj}\) bounded at the given size along the ridges.
We verify this condition for the recurrence below.
All other displayed quantities are bounded by (103), since \(t_{si}\le t_{li}\).
Use \(J_s\widetilde A(c)\) for \(X_s^{1/2}A(c)\) at the limit and allow an arbitrary deterministic diagonal space in these rescaled coordinates.
The conclusions of (107) and the bounds on the retained list prove (104).
In detail, for any prescribed final rescaled diagonal space use its preimage under \(T_s^{1/2}\) at each positive ridge.
These are deterministic spaces of the same dimensions.
Pass along a subsequence for which the set of successful outcomes for the uniform singular count is fixed, possible since the experiment has finite support at this size.
Then take the limit in the singular values using (107), for each fixed coefficient and rescaled diagonal.
The same fixed set works for all of them.
The numerical limit itself was taken before specifying the diagonal spaces and does not change upon this further subsequence.
The first bound of (104) holds on all outcomes by (107) and the lower bound on \(v(c)\).
This finishes the matrix estimate.

<a id="successive-centers"></a>
## Extending angular centers at the successive steps

The functionals in (92) can be kept fixed on all earlier profiles as new profiles are adjoined.
In fact suppose \(\Lambda\) on a subspace \(V\) of a fixed-dimensional space \(V'\) of functions on the sites satisfies
\[
     |f|\le t\text{ off }\alpha n\text{ sites}\quad
                  \Longrightarrow\quad |\Lambda(f)|\le C t
                      \qquad(f\in V).
\]
Choose the weights in (91) for \(V'\) with its parameter \(\alpha'\) so small that \(\alpha'\dim V'<\alpha/8\).
Use \(\|f\|_w^2=n^{-1}\sum w_i |f(i)|^2\).
Fewer than \(\alpha n/4\) sites have weight below \(1/2\), and off a further \(\alpha n/2\) sites one has \(|f|\le 2\|f\|_w/\sqrt\alpha\).
Thus \(\Lambda\) has norm at most \(2C/\sqrt\alpha\) on \(V\) for this seminorm, including on its null space where it vanishes.
Extend to \(V'\) by orthogonal projection in the quotient by that null space.
The [weighted estimate in the proof of (91)](#centering) gives \(\|f\|_w\le\sqrt2 t\) when \(|f|\le t\) off \(\alpha'n/2\) sites.
This proves the extension with new fixed constants.
Start with evaluation on constants and apply this construction finitely many times, separately for every \(p,j\).
The centers preserve constants exactly.
They need not be positive on the whole space, but (93) still holds with decreased fixed thresholds by the proved robustness.
The tolerances can all be fixed before taking the loss \(\zeta\) in (103) sufficiently small.

<a id="successive-recurrence"></a>
## Applying the matrix estimate to the silent recurrence

Use the assumptions of [the algebraic recurrence](#drift-silent), in particular the constant drift and finitely many fixed crossing profiles there.
For clarity suppose the conditional column energies of the letters are bounded,
\[
                   \sup_{p,j}\mathbb E\sum_i |(W_j)_{ip}|^2\le C .
                                                                    \tag{108}
\]
For the original unconditioned letters this follows from the second moments.
For independent finite candidate lists it is enough to impose (108) on the candidate means of the squared moduli, on a specified regular square.
Restrictions to a regular square and costs of the omitted sites in a physical equation must be arranged separately.
Here the normalized phases \(q_{ip,j}\) in the angular coefficient are prescribed.
The only random variables in this calculation are the physical letters in the independent records.

Work first at a positive ridge.
Expand (94) from \(T^0\) in successive increments.
At step one the profile list consists of the scalar entries of \((T_i^0)^-\).
At each subsequent step it consists of the entries of the last increment.
One can always separate the channel factors and retain just their scalar profiles.
For each new scalar profile \(f\) and letter \(j\) use the matrix
\[
       D_{j,f}(i,p)=
          \big(q_{ip,j}f_i-m_{p,j}(f)\big)(W_j)_{ip}.               \tag{109}
\]
Here \(m_{p,j}(f)=\Lambda_{p,j}(q_{\cdot p,j} f)\) uses the extensions just proved.
The weights and the functionals on the new span are chosen before the current matrix step.
Use (106) on this list.
Denote the corresponding numerical diagonal by \(\theta_{i,j,f}\).
Use each \(\theta_{i,j,f}\) with exactly the channel factor of \(f\) and with the \(B_j\) on the right, and sum over all the new terms.
This is the contribution of the current increment to \(L_{i,ab}(T)\) in (94).
The matrix formula for \(L\) using \(Q\) is replaced here by these numerical diagonal maps.
The derivation of (95) requires only the cancellation in (94), not the separate identity \((G'Q)_{ii}=0\).

More precisely the first increment is the negative of
\[
    \left[
       \sum_{j,c}\big(m_{i,j}((T^0_{\cdot,ac})^-)
                         -(T^0_{i,ac})^-\big) B_j (U_j)_{cb}
                        +L^{(1)}_{i,ab}
    \right] F_s .
\]
For every subsequent increment replace the difference in this display by the center of the preceding increment alone, and \(L^{(1)}\) by the contribution of that preceding increment.
One keeps the scalar profiles of separate words when taking these diagonals, so that the right channel products are carried unchanged.
Each step appends one \(B_j F_s\) to a previous word, with the auxiliary indices as in (94).
The final increment vanishes identically by (89) after a bounded number of steps.
Include the matrix step producing that zero increment to account for all last contributions before multiplication by \(F_s\).
Addition of the increments gives (94) exactly with the new \(L\), because the numerical centers were extended without changing their previous values.
No linearity of the rule selecting a minimizing \(X\) is required.
It suffices to assign the map on the list of separate formal coefficients and use the same assignment for every combination in that list.

Inductively each profile entering step \(l\) satisfies \(\max_i\sqrt{t_{l-1,i}}\,|f_i|\le C_l\).
For the first list this is the boundedness of the initial profiles.
Consequently each center is bounded by the extension estimate, since \(t_{l-1,i}<1/2\) occurs on at most \(2\zeta n\) sites by (103).
The bound on \(X_{l-1}^{1/2}T_{l-1}^{-1/2}\) in (103) and (108) prove (102) for (109).
The bound on the new diagonal in (103) gives the inductive bound on the next increment, since \(t_{li}\le t_{l-1,i}\).
All constants here are fixed before the ridge limit.
The rank change condition follows from the prescribed masks in (109).
This also proves boundedness of the rescaled raw data needed in [the ridge limit](#successive-limit) at the given size and all its outcomes.

Let \(a_i=\sqrt{t_{si}}\) at the final step.
Take the simultaneous limit of the numerical centers and of all profiles and corrections multiplied by \(a_i\), as well as of the matrix choices in that limit.
At a site where \(a_i=0\) keep these weighted limits as they stand.
The physical identity is (95) multiplied on the receiving row by \(a_i\), with \(G'\) given entrywise by the linear combinations of \(\widetilde A_{j,f}\) in (104).
It holds also at \(a_i=0\) by passage to the limit in the finite identity, without dividing by the limiting weight.
In particular \(a_i R_{i,ab}\) is bounded everywhere.
The unweighted centers and the scalar \(z\)'s use their numerical limits.
The weighted angular direct terms retain the following spread bound, for some \(\alpha_0,c_0>0\),
\[
    \#\left\{i:
       \left|a_i z+
          \sum_\nu b_\nu\big(q_{ip,j}\widehat f_{\nu i}
                                  -a_i m_{p,j}(f_\nu)\big)\right|
                                      \ge c_0 |z|\right\}
                 \ge \alpha_0 n\qquad (z\ne0),                     \tag{110}
\]
where \(\widehat f\) denotes the weighted limit.
Indeed before the limit use the robust functional on the whole span for that \(p,j\), which reads the expression before multiplication by \(a_i\) as \(z\).
Then discard \(a_i<1/2\), costing at most \(2\zeta n\) sites.
Pass to the limit with a closed lower threshold for each fixed choice of the coefficients.
The former robustness also implies control of the limiting center from comparisons on almost all rows, provided the comparisons use the same weighted profile and \(a_i\) is bounded below on the tested rows.

<a id="successive-signal"></a>
### The two sources of column signals

Use \(J=J_s\) and the raw rescaled matrices \(\widetilde A(c)\) in (104).
For a fixed \(p,j\) and any unit scalar list \(\gamma_i\) prescribed before the records, put
\[
     T_{pj}=\widetilde A(c)\operatorname{diag}\gamma
                              +\operatorname{diag}d,\qquad
     d_i=a_i z+
          \sum_\nu b_\nu\big(q_{ip,j}\widehat f_{\nu i}
                                    -a_i m_{p,j}(f_\nu)\big).
\]
There are at least \(c n\) singular values of \(J T_{pj}\) above
\(c\max(v(c),|z|)\) when this maximum is positive, simultaneously for all the coefficients, except with exponentially small failure.
Indeed when \(v(c)\ge c_1|z|\) use (104), after right multiplication by \(\operatorname{diag}\bar\gamma\).
When \(v(c)<c_1|z|\) use (110) and
\(\mathbb E\|J e_i\|^2=1,\ \|J\|\le C_s\).
The normalized traces of \(\pi_S J^*J\pi_S\) are concentrated uniformly for the sets \(S\) in (110).
These sets have polynomially many possibilities by the sign estimate and the trace argument of (101) holds for the final \(J\), including at the limit since the bounded changes of rank pass to the limits.
Thus \(\|J\pi_S\|_{\rm HS}^2\ge |S|/2\) there.
As in [the large-coordinate argument](#mean-unbounded), the corresponding columns of \(J\operatorname{diag}d\) retain a positive fraction of singular values above \(c_2|z|\).
Subtracting the norm bound in (104) costs at most \(C_* c_1 |z|\).
Choose \(c_1\) sufficiently small.
The proof applies to a polynomial number of \(p,j\) and prescribed \(\gamma\)'s simultaneously, with constants uniform over these choices.

This conclusion supplies the singular count in [the adaptive exterior test](#adaptive-statement), for example after (90) on the complementary square only, when the raw maps have the form in this display.
The direction spaces \(V_i\) there are contained in the span of \(e_i\) and the fixed list \(\widetilde A_{j,f} e_i\) on that complementary square.
Their numerical masks and diagonal corrections are determined before the records, so conditioning on all but the tested rectangle preserves this description.
Replacing the maps by complementary restrictions costs only the rank change in [the restoration calculation](#restore).
The numerical size \(v(c)\) dominates \(|J\widetilde A(c)|_2\) up to a fixed factor on every outcome and does not change under choices of the fresh records.
Consequently it is also a possible cost for restoring those exterior columns.
This avoids estimating a thinned angular remainder in operator norm.

This is a matrix estimate and an identity for the silent recurrence.
For a full proof on the physical tuple one still has to ensure the transport of the actual pure prefixes after (109), the costs of their remaining forces and the recovery of the original terminal readings.
In particular (110) by itself recovers a centered scalar and does not identify it with any prescribed unit phase at an arbitrary exceptional endpoint.
The argument here assumes the phase masks in (109) are prescribed before the independent records.

<a id="successive-laws"></a>
## Prescribed validation phases for arbitrary complex laws

The preceding estimate applies also to the original independent upper entries without conditioning on two candidates.
Here we give the precise passage, including the use of physical letters in (109).
Use zero diagonal as before.
Take deterministic unit phases \(q^0_{ip,j}\), conjugate on reversal.
For the centers, comparisons of the numerical profiles and spread bound (110) use these phases.
Replace (109) throughout the actual matrix construction by
\[
           D_{j,f}(i,p)=f_i(Z_j)_{ip}
                            -m_{p,j}(f)(W_j)_{ip},
                 \qquad Z_j=\sigma_j W_j^{\mathsf T}.              \tag{111}
\]
This formula has the bounded rank changes for the records of the upper entries grouped by their smaller endpoint.
It satisfies the estimate leading to (102), using the column energies of \(Z_j,W_j\).
In particular (108) for these two lists holds under the original second moments.
The physical identity (95) uses (111) since its entire noise term is the sum of the \(W_j\) terms with the numerical centers and of (111).
There is no equality \(Z_{ip}=q^0_{ip}W_{ip}\) assumed here.

To pass from finite support to arbitrary laws at fixed size, approximate each upper entry by a finite quantization with truncation, converging pointwise and bounded in modulus by the original modulus plus \(1/n\).
Use conjugate reflection and the same deterministic \(q^0\)'s.
This keeps a fixed column energy bound, hence all the constants of (103)–(110).
For each approximation take the ridge limit first.
The deterministic weighted profile lists, centers, weighted diagonals and the matrices of the forms \(v(c)^2\) lie in compact sets at fixed size, by the bounds on the list and (107).
Pass to a common converging subsequence of these deterministic quantities.
The raw weighted matrices from (111) then converge pointwise on the original experiment, and the weighted physical recurrence passes to the limit.
The deterministic comparisons and (110) pass by the same closed lower thresholds.
For the contraction on any given outcome take a further subsequence of \(J_s\), bounded by (103).
The upper estimate in (104) holds for a limiting contraction on every outcome.
On the limsup of the successful events in [the column signal estimate](#successive-signal), take that subsequence among the successes.
The limsup has probability at least \(1-\exp(-c n)\) and the limiting contraction there satisfies both the upper estimate and all the column signal counts.
The count for a fixed positive limiting size follows by continuity of each relevant singular value, then applies simultaneously since the same subsequence was used for every coefficient.
Here a limiting contraction need only exist as a witness, as in (80).
In this passage the deterministic cost \(v\) denotes the limit of the numerical forms, without a requirement of convergence of any selected random contractions in expectation.

<a id="successive-validation"></a>
### The independent rectangle with both physical orientations

Choose \(q^0\) by the [difference validation principle](../claims/Yin_C_F0674_v1.md#sites).
For clarity, at an oriented position write \(d\) for the physical entry minus an independent copy, \(q(d)=\sigma_j\bar d/d\) when \(d\ne0\).
On a good triple use the probability measure on the circle from the weight
\[
        |d|^2{\bf1}_{0<|d|\le\gamma_n},
        \qquad
        \mathbb E |d|^2 {\bf1}_{0<|d|\le\gamma_n}\ge c/n
\]
and the map \(q(d)\).
Choose a unit center \(q^0\) with minimum closed disk radius covering \(3/4\) of this measure, requiring the center on the unit circle.
Take conjugate centers on reversal.
For all \(a,b\in\mathbb C\), at least \(1/4\) of the measure satisfies
\[
                |a+q(d)b|\ge |a+q^0 b|/6.                          \tag{112}
\]
Indeed if \(b\ne0\) and a larger than \(3/4\) set fails, its diameter is at most \(|a+q^0 b|/(3|b|)\).
Any point in it is an admissible center with that radius.
The minimizing disk meets the set and gives a contradiction by the triangle inequality.
The assertion for \(b=0\) is immediate.
The same proof allows any fixed larger covering fraction below one by changing the constants.
On bad triples use any conjugate pair.

In (80) allow the two matrix maps \(T_{pj}^{(1)},T_{pj}^{(2)}\) acting on \(W_j e_p,Z_j e_p\) respectively, with a bounded-dimensional combined direction space \(V_i\) for the two maps at row \(i\).
Require the singular count there for
\[
      K_0\left(T_{pj}^{(1)}
                     +T_{pj}^{(2)}\operatorname{diag}_i q^0_{ip,j}\right).
                                                                    \tag{113}
\]
Allow the offsets and the bounded-dimensional coefficient lists for both maps as in (80).
The [choice of rows](#adaptive-rows) uses (113) for its signal and the combined space in the projection, so (82) concerns the coefficients \(a+q^0 b\), where \(a=r_i^*T^{(1)}_{pj}e_i,\ b=r_i^*T^{(2)}_{pj}e_i\).
The actual random term at an incidence has difference \(d(a+q(d)b)\).
By (112) its contribution to the [linear concentration estimate](../claims/Yin_C_F0419_v1.md#direction) at radius \(R\) is at least
\[
        \mathbb E\frac{|d(a+q(d)b)|^2}{R^2+|d(a+q(d)b)|^2}
              \ge \frac{c'\min(1,|a+q^0 b|^2)}
                            {n(R^2+\gamma_n^2)} .
\]
This uses just the weighted set in (112) and monotonicity of the fraction.
All copies in the pattern test are copies of the physical entry with the two orientations kept together.
The actual thresholds are still linear in the two scalar coefficients for each fixed copy, with at most a fixed factor increase in parameter count.
The remaining proof of (80) is unchanged.

For example in the substitution (90), the complementary child term with \(Z_j e_p\) carries the matrix \(\widetilde A(c)\) built using (111).
The direct \(W_j,Z_j\) terms give the numerical coefficient \(d_i\) in [the column signal test](#successive-signal) after forming (113), with the prescribed \(q^0\).
The child term then has the unit multiplier \(\gamma_i=q^0_{ip,j}\).
Thus (110) and (104) can test this combination on the original law.
The physical complementary square contains both letters with their actual values, while all profiled coefficients in (111) were prescribed by numerical choices before sampling.
No independent choice of a second orientation or uniform variance in a direction transverse to \(q^0\) is used.

<a id="profile-center"></a>
## Projection onto the ordinary profiles and the fitted diagonal

We extend (109)–(113) to the shifted drift and give a way to control the pure prefixes produced by the numerical diagonal corrections.
We use the [weighted reading on the first power](../claims/Yin_C_F0772_v1.md#statement), including the shifts, the rank allowances for the fit and its law \(\pi_{ip,j}\).
The lower cutoff \(1/n\) and upper cutoff \(2\gamma_n\) in that law may be used in (112), with the corresponding constant change in the linear concentration bound.
The validating unit values \(q^0\) in the following construction can be chosen by the minimum disk rule of (112) **after** the gauges and signs of the fit.
They serve only in the numerical centering and the fresh rectangle.

Use the [paired maps and reference changes](../claims/Yin_C_F0767_v1.md#statement).
Write \(W_j^\circ\) for the actual strict letters, \(w_j\) for the retained physical diagonals and \(C_j\) for the fitted ones.
At discarded diagonal sites use the small reassigned values and retain the original exceptions as coordinate forces.
Put
\[
 \begin{split}
      c_j&=w_j+C_j,\qquad V_j=W_j^\circ-C_j,\qquad
      Z'_j=\sigma_j(W_j^\circ)^{\mathsf T}-\sigma_j C_j,\\
      N_0(i)&=\left(A_0+\sum c_j(i) A_j,\,
                       B_0+\sum\sigma_j c_j(i) B_j\right),\\
      \Delta_j&= Z'_j-H_j V_j H_j^{-1}
                       =(F_j-D_j)H_j^{-1}.
 \end{split}                                                       \tag{114}
\]
Here \(F_j,D_j\) in the last expression have the meanings of [the joint fit](../claims/Yin_C_F0762_v1.md#fit), distinct from local inverse blocks.
The fitted shifts may be complex.
Thus the minus noise \(Z'_j\) and the displayed drift together give the physical signed transpose.
Write \(F_i\) for the inverse of the local substitution at \(N_0(i)\) with noises \(N_j=(A_j,B_j)\) and fixed auxiliary matrices \(U_j\), and \(d_i\) for its determinant before inversion.
The \(d_i\)'s and their reciprocals are bounded on the regular compact sets.
The entries of \(d_i F_i\) are polynomial in the small shifts with fixed coefficients in the level field.

Let \(\mathscr F\) be any fixed-dimensional list span of deterministic scalar functions on the sites, including constants, independent of the upper entries and level.
We will include all the scalar profiles of \(d_i U(i) F_i\) for the fixed crossing families \(U(i)\) below and their products with the \(h_j(i)\).
The common channel coefficients can depend on the level.
All the individual unweighted profiles used to generate \(\mathscr F\) are uniformly bounded.
There is a deterministic \(0\le b_i\le1\) with arbitrarily small prescribed loss \(\sum(1-b_i^2)\le\zeta_0 n\) such that the space
\[
                    \mathscr L=\operatorname{diag}(b)\mathscr F
\]
admits the following robust projection.
On \(\mathscr L\), the sup norm is bounded by a fixed constant times the maximum off any sufficiently small prescribed fraction of sites.
Indeed take \(b_i=\sqrt{w_i}\) from (91) applied to a basis of \(\mathscr F\), with its parameter \(\alpha>0\) small compared with \(\zeta_0/\dim\mathscr F\).
At a positive ridge,
\[
           \sup_i w_i |x_i^*c|^2
              \le\|G^{-1/2}c\|^2
              =(\alpha n)^{-1}
                   \left(\sum_i w_i|x_i^*c|^2+\tau\|c\|^2\right).
\]
Pass to the limit at fixed size.
Discarding at most \(\alpha n/2\) sites in the squared sum thus proves the bound for the weighted profiles.
There is no need to omit the rows with very small \(b_i\) in this argument.

Choose a maximum-volume row basis of \(\mathscr L\) in any basis of functions, using the actual dimension.
The evaluations there reproduce all evaluations with coefficients of modulus at most one.
Extend each of those coordinate functionals as in [the extension argument](#successive-centers), starting on \(\mathscr L\).
For each \(p,j\) and at each step include the functions \(q^0_{\cdot p,j} f\) for the new scalar profiles \(f\).
The resulting linear maps \(\mathcal P_{p,j}\) into \(\mathscr L\) are identity on \(\mathscr L\) and agree on every earlier span.
For fixed \(\alpha_1>0,\ C_1\) common to the bounded number of steps they satisfy
\[
     |g_i|\le u\text{ off }\alpha_1 n\text{ sites}
                  \quad\Longrightarrow\quad
                      \|\mathcal P_{p,j}g\|_\infty\le C_1 u .        \tag{115}
\]
Use the vector of centers
\[
                 m_{p,j}(f)=\mathcal P_{p,j}(q^0_{\cdot p,j} f).
\]
Throughout (109)–(111) replace a scalar center by its value at the receiving site.
The proof of (102) is unchanged because (115) gives a sup bound.
The direct coefficient \(z\) in (110) can now be any member of \(\mathscr L\), with size \(\|z\|_\infty\), and the expression \(a_i z\) there becomes \(a_i z(i)\).
In fact before multiplying by \(a_i\) the projection of the expression is exactly \(z\).
Apply (115) and then remove \(a_i<1/2\) using (103).
The proof of [the column signal bound](#successive-signal) is unchanged.
For restoration of the direct terms expand \(z\) on the interpolation functions from the maximum-volume rows.
They have sup norm at most one and the coefficients are bounded by \(\|z\|_\infty\).
Thus their fixed number of diagonal matrices fit (85).

<a id="profile-fit"></a>
### The first pure factors

Denote the cutoffs of the fit by \(\omega_j=\min(t_j^{\rm fit},1)\), distinct from the numerical row weights \(t_{li}\) of (103).
For a prescribed small positive loss, on a deterministic set \(D_0\) missing at most that fraction of the sites we may require
\[
      |q^0_{ip,j}-h_j(i)\bar h_j(p)|\le C n\,\omega_j
                \quad\text{off fewer than }\alpha_1 n\text{ sites }i
                                        \quad(p\in D_0).             \tag{116}
\]
We take \(D_0\) inside the regular sites of the weighted reading and outside the deterministic erasures of the fit.
For (116), on a good pair two passing candidates differ in the signed defect by at most \(2t_j^{\rm fit}\), so their ratio has the desired bound by the lower cutoff in \(\pi_{ip,j}\).
Off the erasure the total probabilities of a failed endpoint of the two-copy test are \(O(n)\) by the [positive allowances of the fit](../claims/Yin_C_F0772_v1.md#allowance).
Their total weighted masses are at most \(C n\gamma_n^2 O(n)=o(n^2)\) by the upper cutoff and the lower bound on the denominator.
Thus on all but \(o(n^2)\) remaining pairs at least \(3/4\) of the measure lies in the disk at the asserted scale about the site ratio.
The minimizing disk in (112) has at most that radius and meets it.
This proves (116) after a further \(o(n)\) column loss and making the deterministic erasure smaller than \(\alpha_1 n/2\).
In particular (116) also applies at \(\omega_j=0\).

For an initial profile \(f=b f^0\) with \(h_j f^0\in\mathscr F\) write
\[
          m_{p,j}(f)(i)=h_j(i)\bar h_j(p)f_i+\delta_{ip,j}(f).
\]
On \(p\in D_0\) equation (115) gives
\[
      \sup_i|\delta_{ip,j}(f)|\le C\min(1,n\omega_j)
                                                       \tag{117}
\]
for the bounded initial profile list.
Indeed the first term is reproduced exactly and (116) applies to the difference.
For later profiles already having a pure factor, it suffices to use (115) without this splitting.

In the first matrix step use, on the square of \(D_0\), the following replacement of (111),
\[
     D_{j,f}(i,p)=
       f_i\sum_\nu P_{\nu j}Y_\nu(i,p)\bar h_j(p)
                           -\delta_{ip,j}(f)V_j(i,p).                 \tag{118}
\]
The intended physical matrix is \(f_i Z'_j(i,p)-m_{p,j}(f)(i)V_j(i,p)\).
By (114) and [the decomposition into site matrices](../claims/Yin_C_F0756_v1.md#coordinates), its difference from (118) is \(f_i\mathcal L_j(i,p)\bar h_j(p)\), with a deterministic small rank output space and the failed endpoint axes on that square.
Use zeros outside the square for the matrix in (118).
The missing columns are then part of the initial omitted inputs, and the missing rows cost coordinate axes in the physical equations.
In every subsequent matrix step use
\[
          D_{j,f}(i,p)= f_i Z'_j(i,p)-m_{p,j}(f)(i)V_j(i,p)          \tag{119}
\]
on the same square, again zero elsewhere.
These are all matrices with bounded changes of rank per upper star.
Indeed each \(Y_\nu\) is a fixed matrix plus entrywise functions of the individual unordered pairs, or an entire \(F_j\).
The former functions can be set to zero on failed edges as in the fit, with the fixed signs on reversal.
Their columns have bounded second moments in squared norm by the bound on \(Y_\nu\) or the entry second moments for \(F_j\).
Thus (102) holds for (118), and for (119) it follows exactly as for (111).
The extension from finite laws in [the preceding section](#successive-laws) can quantize the tuple of entry functions jointly at each unordered pair.
In (118) use the already constructed deterministic parts of \(Y_\nu\) and approximate only the random parts, with each entry error bounded by truncation of the original modulus plus the quantization mesh.
This preserves a uniform column energy bound and pointwise convergence, without a need for continuity of a pass indicator in the original entry.
The physical identity with the original low rank errors is used only after taking this limit.

For a scalar profile \(f\) in the first list consider the sum of (118) multiplied by \(B_j\) on the right, with the same preceding channel factor for all \(j\).
Each entry is a linear combination of the pure markers
\[
      \Gamma_{\nu,ik}^-=\sum_j P_{\nu j}\bar h_j(k) B_j
                         \quad(k\in D_0),\qquad \omega_j B_j .        \tag{120}
\]
The second list is available by the coefficient inequality of the fit.
The same is true of the numerical diagonals \(\sum_j\theta_{i,j,f} B_j\), with coefficients bounded by \(C n\) after multiplication by \(\sqrt{t_{1i}}\).
Here and below the notation \(\theta_{i,j,f}\) refers to the first step of (106), with no preceding \(H\).
To see this use a maximum-volume basis of the rows \((\bar h_j(p))_j\) for \(p\in D_0\), with bounded coordinate functions \(\lambda_k(p)\).
The first term in (118) now uses the scalar matrices
\(\operatorname{diag}(f)Y_\nu\operatorname{diag}(\lambda_k)\)
on that square.
The second uses \(-\delta_{ip,j}(f)V_j(i,p)/\omega_j\), set to zero for \(\omega_j=0\).
The column bounds for these lists in the square root of the expectation of the squared norm are \(O(1)\) and \(O(n)\), respectively.
The same linear functional
\[
             D\longmapsto
           \mathbb E(e_i^* X_1 D e_i)/t_{1i}
\]
defines the fitted diagonal at the given \(i\) on every matrix of that step.
It can also be evaluated on the auxiliary matrices just listed.
After multiplication by \(\sqrt{t_{1i}}\) its modulus is bounded by the column bound, by (100).
The desired marker expression follows by linearity and remains valid in the rescaled limit by compactness at each size.
For the finite approximations one can keep the formal expansion (118) in the quantized entry functions throughout.

Thus (118) yields a pure marker both for the angular remainder and for its diagonal correction.
The coefficient bounds of order \(n\) are needed only to transport a previously established reading with tolerance \(\theta e^{C h}\).
The numerical corrections themselves in (103) and the raw normalized matrix estimates are bounded at fixed cost.
No inverse power of \(\omega_j\) is used to bound those numerical estimates.

<a id="drift-profile"></a>
## Closing the identity term of the shifted equation

The identity term in (95) has to be read from available coefficients.
For this purpose the new projection can be used also on the previous last noise.
The adjustment then advances the same silent product length as in (94).

Use the [partial decomposition at the reference](../claims/Yin_C_F0767_v1.md#statement) with \(e\) on all noisy layers, and use (89) with its \(e,\Phi(e)\).
The silent inverse \(F_s\) here is for the unshifted \(B_0\).
In particular \(F_s\) is common to all sites.
Choose \(o\in D_0\) with \(b_o\ge1/2\), and set \(\gamma_i=b_i d_i\).
Let \(C_\rho=e C_\rho\) be a fixed finite generating list of local terminal paths at \(o\) with this left projection.
Use bounded expansions in this list as in [the finite generating lists](../claims/Yin_C_F0767_v1.md#lists).
With \(\lambda=(\rho,k)\), write
\[
        U_\lambda(i)= C_\rho N_{k,oi},\qquad
        T^0_{\lambda,i,ab}=\gamma_i U_\lambda(i) F_{i,ab},
        \qquad T_{\lambda,i,ab}=T^0_{\lambda,i,ab}+(0,R_{\lambda,i,ab}).
                                                                    \tag{121}
\]
The auxiliary indices are \(a,b\).
Use \(\beta\) for a triple \((\lambda,a,b)\).
A bounded left path from the reference to the measuring row may be applied afterwards to the entire system.
Use the initial profile list consisting of the entries in (121) before any \(R\), separated from their common channel factors.
Thus each minus entry uses the one crossing phase and the local adjugate.
Include the plus entries and the products required for (117) in \(\mathscr L\) as above.

There are bounded coefficients with
\[
                       C_\rho=\sum_\beta l_{\rho\beta} T^0_{\beta,o}.
                                                                    \tag{122}
\]
Indeed expand one spare copy of \(e=\sum_j T_j N_j\) before \(C_\rho\), and write the remaining terminal in local words ending in an inverse block.
There is a last noise before that block.
The preceding terminal has left projection \(e\), so use its expansion in the list and divide by \(\gamma_o\).
The same procedure can be applied to another prescribed bounded terminal with left projection \(e\).
All the operations in (122) take place at \(o\).

Define scalar functions in the receiving variable \(i\) by
\[
 z_{\beta,p,j}(i)=s_p((T^0_{\beta,i})^+ A_j)
              + p_r y'_p\!\left(m_{p,j}(T^-_{\beta,\cdot})(i) B_j\right).
                                                                    \tag{123}
\]
Use \(G_{\beta,ip}\) for the corresponding sum of (118) and (119), with channel factors and the \(B_j\) on the right, and \(\Theta_{\beta,i}\) for the analogous sum of numerical diagonals from (106).
The correction to the previous last noise at \(i\) is
\[
    D_{\lambda,i}^*=\gamma_i\sum_\beta l_{\rho\beta}
        \left[m_{i,k}(T^-_{\beta,\cdot})(o)
           - h_k(o)\bar h_k(i) (T^0_{\beta,o})^-\right] B_k .
\]
The star here is a label, with no adjoint operation.
In particular,
\[
     \gamma_i\sum_\beta l_{\rho\beta} z_{\beta,i,k}(o)
          =\gamma_i\phi_i(U_\lambda(i),p_r)+p_r y'_i(D_{\lambda,i}^*).
                                                                    \tag{124}
\]
Write \(m_{i,j}(T^-_{\lambda,\cdot,ac})\) for the new center of that whole scalar profile list with its channel factors.
Require
\[
 \begin{split}
   H_{\lambda,i,ab}
      ={}& R_{\lambda,i,ab}\sum_j \sigma_j c_j(i) B_j
               -\delta_{ab}D_{\lambda,i}^*\\
        &+\sum_{j,c}
          \left[m_{i,j}(T^-_{\lambda,\cdot,ac})(i)
                    -(T^0_{\lambda,i,ac})^-\right] B_j (U_j)_{cb},\\
      R_{\beta,i}={}&-\left[H_{\beta,i}+\Theta_{\beta,i}\right]F_s .
 \end{split}                                                       \tag{125}
\]
These equations are to be used on \(D_0\), setting the increments to zero elsewhere.
All the sites in the argument of a center are kept, with that convention for the increments.
For the first increment set \(R=0\) in the first two lines and use the numerical diagonals of (118).
For all subsequent increments use the previous increment alone in the \(R\) term and in the two terms containing centers, including (124), omitting all initial terms.
Use the diagonals from (119) on precisely that increment.
Every term advances by a right multiplication \(B_j F_s\), even the term using a different terminal label in (124).
The bounded iteration and its final zero increment therefore follow again from (89).
The scalar profile list can retain every summand separately.
One can first expand the right channel products in each such summand and keep the same maps on all channels of that scalar profile.
The zero at the last increment then holds word by word.

The argument of [the successive recurrence](#successive-recurrence) applies with these extra operations.
The term \(R\sum_j\sigma_j c_j(i)B_j\) uses only bounded deterministic multipliers at one site.
The term (124) uses an evaluation on \(\mathscr L\), bounded by the sup norm, and then bounded \(\gamma_i\) and coefficients from (122).
All site profiles can be formed independently of level.
Indeed \(d_i\) and \(d_i F_i\) have fixed-degree expansions in the shifts, and the operations (121)–(125) and their increments use only a bounded number of these multiplications.
The matrices \(F_s\) and the coefficients in (122) are common channel data.
For each fixed scalar list perform (106) and (115) on the separated site coefficients.
This keeps only a bounded number of site functions and preserves the level dependence in the common channel coefficients.
The boundedness argument in (102)–(103) applies to these formal coefficients individually, including in the continuation after (124).

On \(i\in D_0\), the exact equation at positive ridge, modulo the stated low rank and omitted columns of (118)–(119), is
\[
 \begin{split}
  \psi_i(T_{\lambda,i,ab},p_r)
     ={}& \delta_{ab}\gamma_i\sum_{\beta'}l_{\rho\beta'} z_{\beta',i,k}(o)
              -\sum_{j,c} z_{(\lambda,a,c),i,j}(i)(U_j)_{cb}\\
       &+\sum_{p,j} V_j(i,p) z_{\beta,p,j}(i)\\
       &+\sum_p p_r y'_p((G_{\beta,ip}-\delta_{ip}\Theta_{\beta,i})C)
           +\sum_p p_r y'_p(G_{\beta,ip}E)\\
       &+p_r y'_i((R_{\beta,i} B_0+H_{\beta,i})E).
 \end{split}                                                       \tag{126}
\]
In this equation \(\beta=(\lambda,a,b)\), \(E=e^-,\ C=I-E\).
To verify it, first split the noises as in (114), (118) and (119).
Apply the local inverse identity for \(F_i N_0(i)\) to the initial terminal.
Its first term uses (124) with the correction subtracted, which gives the minus sign in (125).
Its auxiliary subtraction uses \(T^0_i\) and the local noises \(N_j\), so replacing the minus parts there by the centers adds precisely the difference in the second line of (125).
The shift on the additional minus part is the first term of \(H\).
Finally \((R_{\beta,i} B_0+H_{\beta,i})C=-\Theta_{\beta,i} C\) by (89) and (125).
This proves (126).
At the ridge limit multiply the equation on the receiving row by \(a_i=\sqrt{t_{si}}\) before passing to the limit.
All terms have finite limits in that convention.

In particular the first two terms of (126) are controlled at every retained input \(i\) by the sup norms of (123) at that same input.
No separate recovery at the unmodified phase on the preceding last noise is required for this assertion.
The diagonal of \(V_j\) in the third term also costs only those same norms.

<a id="pure-transport"></a>
### The paths of the increments

We give more detail on the path estimates used by this construction.
They concern (126) with the weighted limit taken as specified.
Assume the original matrix entries on the sample have polynomial size, an event of probability tending to one by the second moments.
All marker expansions below use a bounded number of generators and a fixed power of \(n\) in their scalar coefficient bounds.
For finite sums over the sites the polynomial cost can be increased accordingly.

First write the initial profiles in (121) on a maximum-volume basis of the rows of their own scalar profile space restricted to \(D_0\), separating the individual tags.
The coefficients as functions of \(i\) are bounded even at \(i\notin D_0\).
Indeed they are bounded by one on \(D_0\) and the weighted profile estimate preceding (115) applies to the whole space, since the loss to \(D_0^c\) can be taken below the tolerance there.
These coefficient functions belong to the initial space and their products with the required \(h_j\)'s belong to \(\mathscr L\).
Thus (117) applies to them.
In this basis each preceding channel factor is the actual initial path \(T^0_{\beta,i'}\) at some \(i'\in D_0\).
Each term from the first \(G,\Theta\) in (126) thus has such a path followed by a pure marker from (120).
For \(\Theta\) use the bound after the row weight in (103).
The marker can be placed with its receiving site \(i'\), since its displayed matrix is independent of that site.
The same assertion holds for the two initial differences in (125).
For those terms (117) at the input site \(i\) bounds the discrepancy from the ordinary noise by \(C n\omega_j\), using \(h_j(i)\bar h_j(i)=1\) for the local term.

In the remaining increments all continuations after the first pure marker can be made in the individual minus spaces.
This includes \(F_s\) and the silent and noisy projections, which are products or bounded sums in those spaces by (89) and the reference construction.
One can change the substitution to the unshifted one on this side by the [individual inverse argument](../claims/Yin_C_F0775_v1.md#transfer).
The extra fixed products then use ordinary noises and inverses at a regular site, with an arbitrary final crossing when a last noise is present, since its unit scalar can be compensated on the pure orientation.

For clarity, the use of (106) on these later coefficients has a uniform linear estimate.
For any additional matrix \(D\) in the span at one step, with
\(\sup_i(\mathbb E\|X_-^{1/2}D e_i\|^2)^{1/2}\le L\),
its minimizing projection onto the earlier directions and the diagonals has \(\|P(D)\|\le C L\) and \(\sqrt{t_{li}}|\theta_i(D)|\le C L\).
This is the proof after (106) applied to \(D\) by linearity of the projection for fixed \(X\).
It also works for an extra matrix defined on the same records because the projection onto that fixed image can first be defined on every such matrix.
Consequently one can keep the earlier path decomposition and apply each new diagonal map to its scalar coefficients, using (102) and (115) with the polynomial bounds on the preceding weighted coefficients.
Alternatively keep the separate scalar lists from the start, expanding the resulting \(G,\Theta\) only afterwards.
This gives the same bound after each successive row weight.
The factors \(a_i\) in the final limit are at most the earlier row weights, so the representations survive passage to the limit.
For the center terms use (115) on the previous increments before taking the limit, off the rows with their previous weights below \(1/2\).
In particular the center of the minus correction followed by a last ordinary \(B_j\) has a bounded-length pure path expansion with polynomial coefficients.
The center itself as a matrix has bounded norm by (103), (115) and the bounded-coefficient construction before expanding it into marker paths.

Here is the consequence for the initial estimates on most columns.
For an initial terminal the two terms in (123) together are the projection of
\[
       i\longmapsto s_p((T^0_{\beta,i})^+A_j)
                   +p_r q^0_{ip,j} y'_p((T^0_{\beta,i})^-B_j).
\]
For almost all \(p\) this function is small off the number of sites required by (115), by (2) of [the weighted reading](../claims/Yin_C_F0772_v1.md#statement) and (112).
Indeed an entry larger than six times the threshold forces at least \(1/4\) bad mass at that site.
The deterministic multiplying factor \(\gamma_i\) in (121) is bounded.
For subsequent terms in (123) the last ordinary letter follows a pure marker.
The same weighted reading gives the bound on each such individual continuation, since its last unit phase disappears in absolute value.
If the last site has to be specified there too, use the profile extension for the ordinary words, or realize the suffix at any good last site by the unshifted individual inverse identity after the marker.
The latter procedure uses only a fixed generating list of suffixes and a bounded number of changes of substitution.
The simultaneous estimates on the intermediate sites in \(D_0\) are used before taking the indicated polynomial linear combinations.

For the continuation of (90) on \(G-\Theta\) there is still a last noise on the right of that marker in the child terms.
The same argument bounds these readings at almost all \(p\), polynomial factors being absorbed in \(\theta e^{C h}\).
The terms ending in \(E\) are in the scope of the [stable single-row calculation](../claims/Yin_C_F0775_v1.md#stable) after the marker, with its own common omission and probe qualifications.
These assertions use the fixed-root convention in the weighted reading.
With a more general permitted root list the additional missing roots must still be charged before obtaining a statement at a fixed root.

<a id="one-letter"></a>
## Holding the matrix coefficients fixed for a single marked letter

We give a version of (126) for tests with a prescribed mark \(j_*\).
It also explains a restriction on using different such constructions for different marks.
Assume that the left path prefixed to all the \(C_\rho\)'s is \(P\) and that \((0,\omega_{j_*} P^-)\) is a bounded paired expression containing a pure marker.
For example a prescribed earlier occurrence of \(N_{j_*}\) in \(P\) suffices by (120).
One may allow a fixed polynomial cost in the expression.
The stable estimate for this purely marked prefix followed by \(E\) gives
\[
          \omega_{j_*}\left|p_r y'_p(P^- E H)\right|
                                    \le \theta e^{C h}               \tag{127}
\]
for all ordinary \(p\) and every fixed bounded individual input multiplier \(H\).
In fact \(E\) is in the stable ideal and its right multiples stay in that ideal.
Use [the single-row calculation](../claims/Yin_C_F0775_v1.md#stable) with a fixed basis as in [the path discussion](#pure-transport).
At first only the typical-column version is needed.
After the common omission the all-site version will be used.
The factor \(E\) is supplied by the left support of every \(C_\rho^-\), even when the displayed occurrence of the mark in \(P\) is its last noise.

For this one letter, at every step including the first, take
\[
             m_{p,j_*}(f)(i)=h_{j_*}(i)\bar h_{j_*}(p) f_i .          \tag{128}
\]
Use (115) as before on the other letters.
Thus (118) for the new letter has \(\delta=0\) and (119) on it uses \(f_i\Delta_{j_*}(i,p)\).
The diagonal and rank restrictions of (106) apply unchanged to the individual matrix steps.
In fact the estimate (102) for this letter uses directly the previous weighted sup bound for \(f\), multiplying a column of \(Z'_{j_*}-H_{j_*} V_{j_*}H_{j_*}^{-1}\).
The center at \(i\) in (125) costs the same weighted sup bound.
In (124) its evaluation at \(o\) will use \(t_{so}\ge1/2\), with the choice of \(o\) made as described below.
The identity (126) and the nilpotent termination remain exact with (128).

<a id="one-letter-diagonal"></a>
### The extra list of diagonal matrices

For (128) the numerical profile in (123) can leave \(\mathscr L\).
To include the new direct signals, adjoin one final matrix step to (106).
The new matrices are the diagonal matrices with diagonal entries the separated scalar profiles of (123) in the marked letter, including all \(h_{j_*}(i) f_i\) from its increments.
Do **not** minimize over a subtraction on these additional matrices.
Use the positive \(X,G\) and the coordinate regularization in (106) with just the diagonal matrices themselves as the new residuals.
Their columns satisfy (102) by the preceding weighted estimates.
The bounds on the comparison contraction and its trace loss use no projection on the earlier directions and still hold.
Denote the new last step by \(s\) and write
\[
       v_{\rm d}(f)^2=\mathbb E |X_s^{1/2}\operatorname{diag}f|_2^2.
\]
The bound on the new contracted operator, after the ridge limit, gives
\[
   \max_i\sqrt{t_{si}}\,|f_i|\le C v_{\rm d}(f),\qquad
   \|X_s^{1/2}\operatorname{diag}f\|\le C v_{\rm d}(f).               \tag{129}
\]
For the first inequality apply the second to each \(e_i\) and average the square.
Use the weighted interpretation of the entries at the limit.
These estimates are also valid by passage through the finite approximations in [the general laws argument](#successive-laws).

For the new directions of size \(v_{\rm d}(f)\), the lower count follows from (101) on the spectral subspace of the new Gram matrix with eigenvalues at least \(\tau/n\).
The discarded terms have the bound in [the calculation for (107)](#successive-test).
The old lower count for \(A(c)+L\) with any prescribed diagonal space survives the last comparison contraction.
Thus for \(A(c)+\operatorname{diag}f\) the size can be taken to be the maximum of \(v(c)\) from the preceding step and \(v_{\rm d}(f)\).
Indeed when \(v(c)\ge c_1 v_{\rm d}(f)\) use the old count.
Otherwise subtract the old operator bound from the new count, choosing \(c_1\) sufficiently small.
The same applies after right unitary diagonal multiplication of \(A(c)\).
For this argument at positive ridge, use the lower counts on the retained spaces first, with the errors \(C\sqrt{\tau/n}\) times the raw coefficient norms in (107).
Pass to the limit for each coefficient on the common set of successful outcomes as there.
The unmarked signal tests likewise survive the final contraction, using its small trace loss.
For restoration expand the direct profiles in the Gram norm \(v_{\rm d}\).
By (129) the weighted diagonals of all basis functions have bounded sup norm.
As usual zero directions have identically zero weighted diagonals.

One can defer the choice \(o\) until after this step.
In forming the separated profile lists of (121)–(125), treat \(h_j(o)\), \(C_\rho\), \(F_s\) from (89), the reference coefficients in (122) and all previous profile evaluations at \(o\) as common scalar or channel factors.
For an unmarked center at \(o\) first separate its interpolation functions,
\[
                 m_{p,j}(f)(o)=\sum_d \lambda_d(o)\Lambda_{p,j,d}(q^0 f).
\]
The \(\lambda_d\)'s are fixed interpolation functions on the sites.
For a marked center use (128), with just \(f_o\) as an additional common factor.
Each step retains the separate scalar lists even before specializing those factors, so the construction of the numerical weights involves no choice of \(o\).
The preceding weighted bounds give bounded evaluations at any \(o\) with \(t_{so}\ge1/2\), since the weights are decreasing.
Choose \(o\in D_0\) with this bound and \(b_o\ge1/2\), possible by the two trace bounds.
For the weighted limits at \(o\), the earlier unweighted evaluations then have bounded ordinary limits along a subsequence.
Thus the divisions in (122) involve only the fixed reference and are bounded.

For a typical retained input the new direct scalar (123) is small in \(v_{\rm d}\).
For its initial part use first (2) of [the weighted reading](../claims/Yin_C_F0772_v1.md#statement) and (112), and then (116) and the typical version of (127).
This bounds the expression with the site ratio on all but a small fraction of receiving sites.
That expression lies in \(\mathscr L\), so use its weighted sup estimate preceding (115).
For the increments there was already a pure marker before the final ordinary noise.
Their weighted profiles are bounded and their individual readings are small on the same typical inputs by [the pure transport](#pure-transport).
This gives the assertion by the definition of \(v_{\rm d}\).

<a id="one-letter-base"></a>
### A common auxiliary array for all the changes

Use the [sparse selection of possible changes](../claims/Yin_C_F0773_v2.md#sampling) in the prescribed letter.
Require the pair test on both candidates and freeze ineligible choices.
Before the remaining fair bits draw a separate independent fair choice on the possible changes.
Use the resulting array as the auxiliary one for \(G,\Theta\) and the upper and lower matrix estimates.
Its marginal law is the original one.
At all unselected positions its values coincide with the physical array.
The numerical masks, the \(\theta\)'s and the costs in (104) and (129) were specified on the original laws and do not depend on either set of bits.
The contraction witnessing the matrix estimates may depend on the auxiliary array and is not conditioned upon in the fresh test.

At a changed position \(i,p\) in the marked letter, with physical increment \(d\), the change of its residual in (119) is exactly
\[
        f_i\left(\sigma_{j_*}\bar d-
                     h_{j_*}(i)\bar h_{j_*}(p)d\right).              \tag{130}
\]
The same holds for (118) since the fitted low rank and failed-edge errors are unchanged on a pair with two passing candidates.
For all \(p\) on which (127) is available, the action of (130) on the physical minus solution costs at most \(\theta e^{C h}\) after receiving row weights.
Indeed the parenthesis has modulus at most \(C\omega_{j_*}\) by the edge test and the change magnitude bound.
The other factors, after the common left \(P^- E\), have bounded individual expansions or fixed polynomial costs.
For the latter assertion about the original individual spaces one can simply use their fixed bases and the bounded channel entries on the regular sets.
At \(\omega_{j_*}=0\) the change is identically zero.
This estimate is made **before** substituting (90).
Hence in (126) the entire \(G\) may be taken on the auxiliary array at a polynomial cost in the error, provided changed inputs outside the ordinary set are accounted for separately.
In particular there is no product of an uncontrolled sparse force by the difference in (130).
The remaining physical letters in (126) and in (90) use their actual choices.

When checking a column signal on a retained support \(F\), keep the hidden scalar on \(F\) free and substitute (90) at the intermediate positions outside \(F\).
The marked direct map in (113) is the marked profile from (128) plus its correction by \(q^0-h\bar h\).
The latter can be omitted from this *signal calculation* for a column satisfying (127), off the exceptional comparisons in (116).
Indeed its weighted sup norm there is at most \(\theta e^{C h}\) by the same reasoning with \(Cn\omega_{j_*}\).
The bad positions per column in (116) can be required smaller than any fixed fraction needed in the singular count, by using that smaller tolerance when proving (116).
This last loss is used only for the marked letter and is a loss of input coordinates of a single column map.
On the good positions the operator error after \(J_s\) is still at most \(\theta e^{C h}\), since \(\|J_s\|\) is bounded.
This proves the same count when the error is a sufficiently small fixed multiple of the size being tested.
The literal uncontracted column formulas and their finite-dimensional parameter count in (80) still use **both** physical orientations.

For an omitted input lacking (127), keep its direct and child coefficients unrestricted in the fresh test.
No signal is required there unless it is among the large sites of an earlier violation in the common omission argument.
The marked correction for the sum of several such violations requires a further precaution.
Use the full maps for the unmeasured summands.
For a site contributing a signal from its own violation, that summand has the singular count just proved.
The independent Gaussian combination preserves a positive proportion of those signals as explained below.

<a id="reservoir"></a>
## Keeping the same numerical terminals across all marks

The coordinating agent suggested prescribing small reservoirs for the primary leaves and secondary centers before choosing the common omission.
Here is a version that keeps (121)–(126) unchanged at the desired output sites for every mark.
It addresses in particular a difficulty with projecting off an entire reservoir.
The images of its coordinate space by the different physical choices need not have their sum in a prescribed small space.
The row axes of the reservoir alone do not account for these images.

Prescribe small disjoint sets of sites with union \(B\subset D_0\).
Permit changes only on pairs meeting \(B\), in one selected letter at a time.
Use [the sparse sampling](../claims/Yin_C_F0773_v2.md#sampling) simultaneously for the possible letters and independent auxiliary bits at all selected pairs.
Take \(D=D_0\setminus B\).
We use (121)–(126) with scalar matrix steps restricted to the square of \(D\) in place of \(D_0\), setting the increments to zero outside \(D\).
Use (115) on **every letter** in this construction.
All the raw matrices on this square are independent of every remaining choice of marks.
The profile lists and numerical maps are formed on the original laws, and only the witness for the singular count needs the sampled entries.
One can add the final step of [the diagonal estimate](#one-letter-diagonal) for the separated trailing profiles with the site phases of **all** the letters, using their combined list.
The bound on the number of profiles is fixed before choosing the small losses.
Use \(o\in D\) as in that step.
For each fixed comparison with a mark \(j_*\) assume the prefix hypothesis of (127).

Use the physical equations on \(i\in D\).
The following are the treatments of the original columns \(p\notin D\).

* For \(p\notin D_0\) the direct columns on \(D\) are independent of the choices, since neither endpoint is in \(B\).
  They lie in the images of \(\mathbb C^{D_0^c}\) under the prescribed finite list of raw multipliers times the letters and their signed transposes.
  The same applies to the inputs from \(D_0^c\) in (90) on \(D\).
  In a test on a fresh support contained in \(D_0\) expose these columns.
  Although they may contribute arbitrary amounts, the cost is a fixed multiple of \(|D_0^c|\) in dimension.
  This permits changes between \(B\) and \(D_0^c\) in the physical array.
* For \(p\in B\) keep the entire **direct physical input**, prior to any use of (90).
  On that column alone write its ordinary part in the letter currently being changed with (128), using the actual final \(T\) on the receiving rows \(D\).
  Leave the unmarked letters on those columns unchanged.
  Also keep the **child** columns of (90) with final input \(p\in B\).
  Their intermediate positions are in \(D\), so the coefficient matrices of these children still use (118)–(119) on \(D\) alone.
  In particular there is no iteration of (125) at \(p\in B\).
  The special use of (128) in this paragraph changes no entry of \(R,\Theta\) or any numerical terminal.

For the reservoir support the direct list to be measured is therefore just
\[
        i\longmapsto
           s_p((T^0_{\beta,i})^+ A_{j_*})
           +h_{j_*}(i)\bar h_{j_*}(p)\,p_r y'_p(T^-_{\beta,i} B_{j_*})
                              \qquad(p\in B),
                                                                    \tag{131}
\]
in the numerical diagonal norm (129).
Include the marked child coefficients in the preceding matrix norm \(v\).
One may measure the same two lists for all letters whose possible changes have been left unresolved, provided (127) is available for each of them.
Otherwise expose the member choices in the other letters for that test, or use separate experiments as specified below.
For \(p\in D\) continue measuring (123) and the child coefficients as before, with no change of the numerical centers in **any** letter.
The estimates on almost all inputs for (131) follow as for (128).
The profiles in (131) are the same in all comparisons, apart from selection of the marked letter and common channel coefficients.

<a id="reservoir-test"></a>
### A fresh support in the enlarged input list

Fix a test on \(F\subset D_0\).
Restrict the outputs to \(D\setminus F\) and the intermediate positions in (90) to \(D\setminus F\).
On \(D\cap F\) and \(B\cap F\) keep the direct input free in its original physical form.
For the marked letter at \(p\in B\setminus F\), the difference from (131) times \(V_{j_*}(i,p)\) is
\[
         p_r y'_p(T^-_{\beta,i} B_{j_*})\Delta_{j_*}(i,p).
\]
The change of this expression between any two allowed choices is controlled by (127)–(130) on those inputs.
Its value on the auxiliary array belongs to the span of a fixed number of diagonal profiles applied to
\(\Delta_{j_*}^{\rm aux}\mathbb C^{B\setminus F}\).
This space is prescribed on the complementary square.
Use it as a translation, costing \(O(|B|)\) dimensions.
For unmarked columns on \(B\setminus F\) all the corresponding direct and child contributions may likewise be put in the translation if their members have been fixed.
The columns indexed by \(B\cap F\) have **not** been projected off using the values in the fresh rectangle.

At \(p\in F\) in either region the uncontracted column formulas use the physical \(W_j,Z_j\) on the fresh entries.
The terms from (90) use the matrix of \(G-\Theta\) restricted on both sides to \(D\setminus F\), multiplying the physical columns of the signed transpose.
One can use the full \(B_k\) at the right of \(F_s\) in the child terms, combining both terms with \(Z_k\) in (90).
In particular there is no stable estimate being used on an uncontrolled child at a previously omitted input.
At \(p\in D\cap F\) the resulting virtual map of (113) is the map in [the column signal bound](#successive-signal), since
\[
 s_p((T^0_{\beta,i})^+A_j)+q^0_{ip,j}p_r y'_p(T^-_{\beta,i}B_j)
   =z_{\beta,p,j}(i)
       +p_r y'_p\!\left(
           (q^0_{ip,j}T^-_{\beta,i}-m_{p,j}(T^-_{\beta,\cdot})(i)) B_j
                    \right).
\]
The same is true on \(B\cap F\) for the marked letter with (131), using the last signal argument following (130).
The excluded row and column restrictions of the virtual maps cost \(O(|F|+|B|+|D_0^c|)\) ranks.
For the singular count after restriction use the contraction projected off the images of the removed output rows as in [the restoration argument](#restore).

On the exterior columns the direct and child lists are restored by (85) with the fixed profiles from (123), (129) and the common matrix Gram form.
There is a useful version of (85) for the changes on those columns.
In addition to the columns \(A^0(a_\nu)Z'\) there, include \(A^0(a_\nu)\) itself in \(U\).
This preserves the bound on \(\|K_0 U\|_{\rm HS}^2\).
The new coefficient of this block from a changed right letter is \(E t_\nu\), where \(t_\nu\) is the column of normalized scalar coefficients and \(\|E\|=o(1)\) for any allowed change.
Its squared norm is bounded by \(o(1)\|t_\nu\|^2\) before summing different violations.
For the direct diagonals use the bounded weighted profiles and the same calculation with the identity columns.
For the short test project off the coordinate axes and the finitely many raw matrix images of all possible changed neighbors of \(F\) in the complementary square.
This costs \(O(b_n |F|)=o(n)\) by the choice of \(m\) in the sparse sampling.
For the long test the sampled choices on \(F\) are prescribed offsets instead.
None of these projections requires knowing a fresh entry.

For the first test with several comparisons one can arrange that **all letters are allowed on both reservoirs** as follows.
For a given mark there is no need to change the other letters in the positive section of that comparison.
To take a common omission before all remaining bits one must, however, account for the other letters' choices on \(B\setminus F\).
The above projection of their columns assumes they are fixed.
One option is to use disjoint experiments with only one mark, if the final determinant comparison can be made with those separate omissions.
Another option is the rank estimate for sampled choices given below.
This distinction concerns only the dependence of the common omission, not the numerical masks, which are common already.

<a id="gaussian-count"></a>
### The singular count after addition of violations

The following elementary device works with unbounded coefficients in the short test.
Suppose one violating list with unit normalized cost at a given site has a coefficient row on its column width of norm at least \(c>0\), in a fixed-dimensional list of linear coordinates.
This follows from the quadratic costs \(v,v_{\rm d}\) and the finite-dimensional sup norm interpolation in (123), after a fixed rescaling.
There is a unit column in that width obtaining modulus at least \(c\) in the indicated coordinate.
The corresponding scalar image \(M\) after the contraction has at least \(c_1 n\) singular values above \(c_1>0\) in some letter, by the signal count just proved.
This uses (127) at the chosen site for its own violation when (131) is used.
The small absolute errors can be required smaller than a fixed multiple of that normalized threshold.

Under independent circular Gaussian multiplication of the violations, condition on all coordinates except the one in this chosen unit direction.
The resulting scalar image at that site is \(M_0+g M\) with \(g\) standard circular Gaussian, and \(M_0\) is completely unrestricted.
If two independent values \(g,g'\) both give fewer than \(\lfloor c_1 n/3\rfloor\) singular values above \(c_1/4\), then \(|g-g'|\le1/2\).
Indeed subtract the two rank approximants of norm error at most \(c_1/4\).
Their difference has rank less than \(c_1 n\) and norm error at most \(c_1/2\).
The independent difference exceeds \(1/2\) with fixed positive probability.
Consequently the probability of retaining the decreased singular count is bounded below by an absolute positive constant, uniformly in \(M_0\).
This argument costs no upper bound on the unmeasured summands at a site belonging to an earlier omission.
Expectation over the disjoint large sites and then the upper bound \(6m\) on their count give a fixed positive probability of retaining at least \(\beta m\) such sites.
This is the count needed in (80).

<a id="sparse-output"></a>
## The sparse output with frozen correction matrices

We describe the consequence once the ordinary estimates of the preceding tests have been obtained, in a comparison without additional probes.
Assume the fixed auxiliary version of \(G\) can be used in (126) at cost \(\theta e^{C h}\) on the ordinary input columns, with the other columns and the original low rank errors paid for in a prescribed small-dimensional space.
For example (127)–(130) give this property for a single mark when the measuring prefix satisfies the hypothesis there.
Allow the ordinary omission used for this sparse comparison to be chosen separately from a probe mask.
The numerical letters and masks entering the raw force matrices must be fixed before the bits over which their positions or values are being compared.

After all ordinary bounds have been proved, use (90) on **every** ordinary intermediate site, including the sparse force sites.
Before this substitution one uses the fixed auxiliary version of \(G\) just described.
Let \(\widehat G'_\beta\) denote the row-weighted limit of \(G_\beta-\operatorname{diag}\Theta_\beta\), in the notation of (126).
The coefficient of a force at \(l\) is the site column
\[
            W_{\beta,l}(i)=
          \delta_{il}\,\widehat T_{\beta,l}
                      -(0,\widehat G'_{\beta,il} F_s),               \tag{132}
\]
with \(\widehat T\) the row-weighted terminal from (121).
In particular there is no unidentified change of that coefficient from the choice of a bit on the sparse support.
The sign follows by moving the first term of (90) to the force side.
The other terms of (90) with \(B_k\) are included for both input corners in the measured child coefficients.
The remaining term involving \(B_0 E\) has the stable bound after the marker.

One detail is needed in using the numerical child cost \(v\) here.
It bounds the contraction of the matrix coefficients in (104), and need not bound their raw physical images.
Instead apply a **fixed** left contraction \(K'\) to the equation before isolating the sparse force.
At finite support and positive ridge one can use \(J_s\) of the auxiliary sample.
At the limits one can use the witness \(J_s\) on the good event of [the limiting argument](#successive-laws).
Its norm is bounded and it can be chosen with small normalized squared Hilbert–Schmidt distance from the identity.
Indeed at the positive ridge \(J_s T_s^{1/2}=X_s^{1/2}\).
The squared distance of the latter from the identity is at most \(\operatorname{Tr}(I-X_s)\), with the trace loss bounded in expectation by (103).
On the columns \(t_{si}\ge1/2\) the extra squared distance for the rescaling is at most \(2\sum_i(1-t_{si})\).
On the other columns use the expectation of the sum of their squared norms under \(J_s\), exactly their number by (100).
For a fixed trace allowance the high probability conclusion also follows by the bounded rank trace concentration of \(X_s\) and of \(\pi_S J_s^*J_s\pi_S\) for the deterministic set \(S=\{i:t_{si}<1/2\}\).
These bounds survive the same limits as (104).
Choose \(K'=J_s\) with these extra requirements.

After applying \(K'\), the direct and child sums in the equation are small at a polynomial cost by (104), (129) and the polynomial norm bounds of the letters.
Their individual smallness on the ordinary sites is used here for every input coefficient.
The other errors cost only a fixed norm factor under \(K'\).
As in [the sparse support argument](../claims/Yin_C_F0775_v1.md#force), remove the common non-sparse translation space after this multiplication by an orthogonal projection \(P_1\).
Use (132) in the [small support estimate](../claims/Yin_C_F0765_v1.md#supports) with the column spaces of all \(P_1 K' W_{\beta,l}\) and \(e_l\).
Use the scalar expansion before forming the spaces, allowing arbitrary channel measuring rows and a common left prefix.
There are only boundedly many scalar columns per site.
The conflict bound and the contraction \(R\) of that estimate give
\[
       \left\|R P_1 K' W_{\beta,l}
                    \text{ applied to its sparse force}\right\|
                                    \le \theta e^{C h}
\]
at each nonconflicting sparse support, with the two orientations measured together.
Writing \(J_1=R P_1 K'\), its distance from the identity in normalized Hilbert–Schmidt norm can be made arbitrarily small.
Indeed use
\(J_1-I=R P_1(K'-I)+R(P_1-I)+(R-I)\).
Off an arbitrarily small additional fixed fraction of sites, we have
\(|(J_1)_{ll}|\ge1/2\) and \(a_l,b_l\ge1/2\).
Dividing the \(l\)-th component by \((J_1)_{ll} a_l\gamma_l\) therefore tests the terminal
\[
   \mathcal T_{\beta,l}=
      \frac{\widehat T_{\beta,l}}{a_l\gamma_l}
        -\left(0,\frac{\sum_i(J_1)_{li}\widehat G'_{\beta,il}F_s}
                         {(J_1)_{ll}a_l\gamma_l}\right).             \tag{133}
\]
Here the common prefix can be kept outside the displayed expression.
Its insertion into every terminal and all subsequent linear combinations is understood.

The two correction terms, the part of \(\widehat T\) from \(R_\beta\) and the second term of (133), end in the silent inverse \(F_s\).
Thus they have zero diagonal on every noisy layer, with no smallness assumption on their norms.
The diagonal spanning proof of [the sparse terminal construction](../claims/Yin_C_F0775_v1.md#span) applies directly on each active copy.
The norms are bounded at the stated available sites.
For the second correction use the contracted operator bound (104) on each formal matrix coefficient of \(\widehat G'\), followed by the two further contractions.
For raw path expansions allowing polynomial factors use the argument after (126) before the summations and the bounded norm of \(J_1\).
After a further ordinary noise at the right the pure terms can reach any prescribed endpoint by their last crossing.
There is a distinction for the bare expression (133).
If its first and only pure crossing ends at a different site, the pure suffix ending in \(F_s\) by itself does not move that endpoint.
Any use requiring an actual paired path for the **bare** terminal, instead of its numerical matrix or a product with another noise, must verify that additional property.

<a id="packet-corner"></a>
### A possible relaxation on the primary words

For the representation of one common leaf by every changed packet there is a useful symmetry of the box experiment.
Fix any prospective corner of the full primary box before grouping.
Expose that corner's symbols.
Conditional on them, the opposite symbols on its other strings are still uniform injections into their remaining alphabets.
If the vector list of the leaves is determined by the specified corner, the maximum-volume failure estimate for [the primary packets](../claims/Yin_C_F0773_v2.md#primary) applies to these **opposite** packets, provided the incidence lower bounds hold for the resulting vector list.
The same applies to a conflict graph determined at this corner, with a bounded forbidden degree.
Take a union bound over the fixed number of corners before imposing the event on the whole box.
Each group of changes at the chosen corner contains the opposite symbols of at least one packet, on which a sparse force can be evaluated while setting the target coefficients of the other symbols to zero when that is permitted by the response calculation.
The representation part alone therefore does not require the primary vector list to be predetermined across all primary corners.
This observation does not remove a requirement that the prescription at a given primary corner be fixed during the **secondary** product, or the need for incidence on each list.

<a id="ordered"></a>
## One-sided dependence of omissions for decreasing cutoffs

The coordinating agent suggested ordering the letters by decreasing \(\omega_j\) and testing each new derivative with the earlier argument masks already fixed.
We record the precise modification of [the reservoir calculation](#reservoir).
Break ties in any deterministic order.
The numerical recurrence on \(D=D_0\setminus B\) and the extra diagonal step on all the formal lists of (131) are common across letters.
Run the [sparse selection of possible changes](../claims/Yin_C_F0773_v2.md#sampling) in all letters on the cuts between \(B\) and its complement.
The auxiliary array uses independent additional fair bits on the unresolved choices and hence has the original marginal law.
All the numerical site lists precede the fair bits, and the contraction witness for this auxiliary array may depend on the unselected entries.

At letter \(j\) use the actual choices in the preceding letters.
In (131) and in the children on \(B\), retain every letter \(k\) at or after \(j\).
In (127) a prefix protected by the mark \(j\) gives the same estimate with \(\omega_k\) for **each** such letter by \(\omega_k\le\omega_j\).
When \(\omega_j=0\) the discrepancies on the passing candidates in all these letters vanish exactly.
Consequently (130) and the direct signal estimate at (131) apply in all unresolved letters with the same stable comparison, including the letters other than \(j\).
On \(B\setminus F\) the earlier direct and child columns at the already chosen values are projected off as in [the fresh support proof](#reservoir-test).
Their space on the complementary square is prescribed in each conditional test.
On \(B\cap F\) keep all the earlier direct and child columns with unrestricted coefficients in the tested sum, without requiring the singular count in one of those earlier letters.
This accounts for all letters at these inputs.
No observed input from \(D_0^c\) has been imposed in (127), nor is such an input needed at an eligible exchange meeting \(B\).

Use the common short omission proof on this system and on the stable system used for (127).
The latter can also be taken first with all unresolved letters, as in [the stable comparison](../claims/Yin_C_F0775_v1.md#stable).
In that case include its omission in the initial short support.
Choose \(m=o(n)\) enlarged if needed so that the initial sublinear supports fit and \(b_n m=o(n)\).
The losses of a fixed fraction \(|B|+|D_0^c|\) are charged on the receiving side and by the indicated complementary translations, **outside** this sublinear size budget.
They are taken sufficiently small for the singular count and the dimension allowance of the conditional experiment.
The small support test uses the same fixed operators and coefficient norms at every violation.
For unknown physical columns on the growing omission or the selected supports, reapply (126) to the original equations with the **final** union \(F\) as the withheld input set before combining the violations.
Thus no term from an earlier restricted intermediate square has to be declared old after that square changes.
The earlier witnesses used only the ordinary hypotheses, including their stable bounds and the scalar observation at almost all sites.
These hypotheses are retained as conditions on each witness.
An earlier omitted input in another violation needs no individual signal in that violation by [the Gaussian count](#gaussian-count).

<a id="ordered-probes"></a>
### A finite list of masks fixed at successive steps

Here is the sampling argument for the probe qualification in the short test.
It works with finitely many independent Gaussian sources, each with its own mask, using the same mask on all copies of that source.
In this paragraph a mask on the input comparison means a coordinate mask, with zeros on \(D^c\) and on a sublinear omission.
One may take the current omission to contain all earlier sublinear omissions by including their union at the start of the short support argument.
Alternatively keep the earlier masks and include their sublinear omitted sets in the test support without requiring them in the new output mask.
The effect is the same on the final complementary square.
The omission choices can depend on the unselected entries, so one must not expose them before applying the fresh support estimate.

Take a deterministic \(\epsilon_n\downarrow0\) so slowly that \(m/\epsilon_n=o(n)\).
For a fixed current candidate omission consider the conditional probability of a short violation over fresh independent probes, allowing the actual witnesses, levels and all unresolved bits in the test.
Other data, including all earlier masks and choices, are fixed for this definition only.
Seek an omission with conditional probability at most \(\epsilon_n\), also imposing the unprobed test.
An unprobed failure is treated as a violation of probability one.
If there is no such omission, sample at most \(\lceil 20m/\epsilon_n\rceil\) independent probe tuples sequentially, using each only once.
At each success select one violation and add its support as in [the short omission construction](../claims/Yin_C_F0764_v1.md#choice).
Conditional on the data for the definition, until crossing \(m\) added sites the next success probability is at least \(\epsilon_n\).
Thus the probability of reaching the crossing is at least \(1/2\) for large \(m\).
For example the expected waiting time for at most \(m\) successes is bounded by \(m/\epsilon_n\), using the conditional geometric tail at each success, and Markov's inequality suffices.

In the contradiction using the final support, adjoin the **whole list** of trial probes for that experiment to the old translations, with the bounded number of raw site multipliers.
The number of added columns is \(O(m/\epsilon_n)=o(n)\).
On the complementary square all the sublinear differences of the masks are supported in the final \(F\).
Their intermediate columns have not been substituted in (90) and the receiving rows there are also removed.
Consequently all probe terms used on the complementary square belong to the same space obtained from the full trial list with the fixed mask of \(D\).
The fresh estimate is simultaneous over the final \(F\)'s and the trial lists are independent of the array.
There is no conditioning of that estimate on any adaptive choice of the earlier masks, supports or witnesses.
The likelihood of a crossing tends to zero by [the Gaussian count](#gaussian-count), the upper bounds for restoring the summed external terms, and (80).
The conditional lower bound \(1/2\) just proved therefore implies existence of a suitable omission with probability tending to one.
Use the first such omission in a fixed order.
Its conditional probabilities use only the probe laws and the indicated data, with finite-dimensional feasibility for witnesses and integration of the independent Gaussian variables.
Thus this choice uses none of the actual probe draws or the bits at or after \(j\).

In the long test take the sampled choices and actual probes.
Use the union over all possible current and earlier masks of the bounded list, with the final support enlarged by their sublinear differences.
The number of such choices is at most \(\exp(Cn)\), allowed by (80).
This argument requires the masks to be chosen without the probes, or the same finite union to cover any additional choices.
The short test applies to the actual probes by its definition, since all unresolved bit assignments were included.
The choices can therefore be made in order, the omission at \(j\) depending on the earlier choices but independent of all later bits, even when some earlier arguments are retained as probes in the new test.

<a id="bad-input"></a>
## Sparse comparisons allowing marks at every large-pool input

The [ordinary calculation with two pools](#ordered) excludes their rows.
For the sparse force comparison the primary leaves themselves have to be tested.
Here is a different preparation for that comparison, for one mark \(j\), with the same fit and site set \(D_0\) used by the ordinary calculation.
It does not require the loss \(|D_0^c|/n\) to be smaller than the eventual fraction of primary leaves.

Use the whole square of \(D_0\) for the numerical recurrence in (121)–(126), with (128) for \(j\) and (115) for the other letters.
Use the same reference \(o\) in the two applications.
The numerical reference may be chosen at the end among rows with all the finitely many required lower bounds for \(t_{si}\) and \(b_i\).
In the sparse application the choice can also precede selection of the two small pools if no evaluation from (128) at \(o\) is used in the ordinary application on \(D_0\setminus B\).
That application uses (115) throughout and thus requires only \(b_o\ge1/2\) in its recurrence.
Below, take the auxiliary fair-bit choice of \(j\), and the actual unmarked letters, for the matrix witnesses.
The prefix hypothesis of (127) applies to \(j\).

Write \(E_0=D_0^c\).
In the sparse application the positions of \(E_0\) will play the role of **input columns**, in place of \(B\) in the reservoir calculation.
There is a change in the required multiplicities.
The large-pool endpoint is now the input \(p\in E_0\) and the eventual small-pool endpoint is the receiving row \(i\in D_0\).
A loss of a sufficiently small fixed fraction of all possible \(i\)'s is therefore affordable **separately for every \(p\)**, if the small pools are obtained by sampling among available sites.
We first make the preparation for all \(i\in D_0\), without having to prescribe the pools.

<a id="bad-cost"></a>
### A direction norm for one exceptional input

Write \(a_i=\sqrt{t_{si}}\) as in the final row weighting for the sparse comparison.
For input \(p\in E_0\), on a physical difference \(d\) at \(i,p\) in the marked letter, the direct coefficient of \(d\) after row weighting is
\[
     a_i\big(s_p((T^0_{\beta,i})^+A_j)
                   +q\,p_r y'_p(T^-_{\beta,i}B_j)\big)
           =x_{ip}(q)^*u,\qquad q=\sigma_j\bar d/d .                \tag{134}
\]
The right side uses a fixed finite vector of numerical scalar profiles, affine in \(q\), and arbitrary common channel coefficients \(u\).
Use the weighted limit for \(a_i T^-_{\beta,i}\).
Thus the profiles can be prescribed in the laws before sampling the physical data, with their level dependence kept in \(u\), and are uniformly bounded.
Use zero on \(E_0\).
One may take the union of the scalar lists of all the indicated terminals as a single vector, of dimension \(b_*\).
Take also the weighted direction law \(\pi_{ip,j}\) in [the weighted reading](../claims/Yin_C_F0772_v1.md#statement).
Fix a sufficiently small constant \(\alpha>0\).

There is a deterministic seminorm \(w_p\) given by a positive semidefinite Gram matrix on these coefficients with
\[
\begin{split}
   &\sum_i \pi_{ip,j}\{q:\ |x_{ip}(q)^*u|>2w_p(u)
                              \text{ for some }u\}\le 2 b_*\alpha n,\\
   &\sum_i\int\min(1,|x_{ip}(q)^*u|^2/w_p(u)^2)\,d\pi_{ip,j}(q)
                         \ge\alpha n \qquad(w_p(u)>0).
\end{split}                                                         \tag{135}
\]
Indeed for \(\tau>0\) solve the [scalar-weight fixed point](#centering) with the integrals,
\[
   Q=\alpha n\left(\tau I+\sum_i\int
                \frac{x_{ip}(q)x_{ip}(q)^*}{1+x_{ip}(q)^*Q x_{ip}(q)}
                                         \,d\pi_{ip,j}(q)\right)^{-1}
\]
on the compact interval \(0\le Q\le(\alpha n/\tau)I\).
Use \(w_p(u)^2=u^*Q^{-1}u\) at this ridge.
Writing \(r=x^*Q x\), the trace identity gives a sum of integrals of \(r/(1+r)\) at most \(b_*\alpha n\).
The squared ratio in (135) is at most \(r\).
For the second assertion evaluate \(Q^{-1}\) on \(u\).
The integral term divided by \(w_p(u)^2\) uses the squared ratio divided by \(1+r\), which is at most the clipped squared ratio.
Thus the indicated lower bound holds up to \(\tau\|u\|^2/w_p(u)^2\).
Pass to a limit of the bounded matrices \(Q^{-1}\) at fixed size.
Strict failures in the first assertion persist with their corresponding witness, so Fatou's lemma gives the desired bound.
The second assertion follows by bounded convergence at positive limiting size.
The proof applies also to converging scalar profile lists in a simultaneous limit.

On all but an arbitrarily small fixed fraction of inputs the direct costs \(w_p(u)\) are at most \(\theta e^{C h}\) for the actual solutions.
Indeed use (2) of the weighted reading for the initial term and [the individual pure continuation](#pure-transport) for the increments, with total bad mass below \(\alpha n/2\) at each such input.
Then apply the second part of (135).
For an incident phase list used in the initial observation, use this conclusion for roots with the same exceptional-root qualification, treated below.

<a id="bad-signal"></a>
### The fresh estimate with an integrated direction test

On the inputs \(p\in E_0\) include the direct cost \(w_p\) and the marked child cost in the exterior list.
All the unmarked letters on these inputs can be treated as in [the support test](#reservoir-test), since their choices have been fixed.
Use the full direct marked input on the fresh support.
For a proof of the singular count take independent auxiliary variables \(q_i\) with the laws \(\pi_{ip,j}\), independent of the physical array.
Consider the virtual matrix
\[
        \widetilde A(c)\operatorname{diag}q
                     +\operatorname{diag}_i(x_{ip}(q_i)^*u).          \tag{136}
\]
The first term stands for the child coefficient after (90), with any signs in \(c\).
We claim that with probability tending to one on the auxiliary **array**, for every choice of \(p,c,u\), a fixed positive fraction of the **direction lists** give a singular count for (136) after \(J_s\) at size \(\max(v(c),w_p(u))\) when positive.
The direction lists are used only to integrate an inequality.

When \(v(c)\) is at least a sufficiently small fixed multiple of \(w_p(u)\), use (104) with the diagonal space in (136) after right multiplication by \(\operatorname{diag}\bar q\).
Each prescribed list gives a space of bounded dimension.
The exponential failure bound is uniform in the list.
Integration in the directions and Markov's inequality show that with exponentially small failure on the array, the count holds for at least \(3/4\) of those lists simultaneously for all the coefficients in this range.
When the other cost dominates, the second line of (135) gives
\[
   \#\{i: |x_{ip}(q_i)^*u|\ge c_1 w_p(u)\}\ge c_1 n
\]
with probability at least \(c_2>0\), by the unit cap and expectation, for fixed positive \(c_1,c_2\) depending on \(\alpha\).
For every prescribed direction list, the [column square estimate](#successive-signal) for \(J_s\) holds on all these sets simultaneously with exponential failure, again by the polynomial sign count.
Integrate with the smaller exceptional allowance \(c_2/2\).
This gives the singular count for the diagonal alone with direction probability at least \(c_2/2\), and the child term has sufficiently small operator norm by (104).
Take the union over the \(O(n)\) inputs.
For general laws these integrated conclusions pass through [the finite approximations](#successive-laws).
One can first take the limiting numerical profile lists and then use the indicated deterministic spaces for those lists on the approximations, as permitted after (107).
Alternatively, for each fixed coefficient use the reverse Fatou inequality on the indicators of the closed singular counts at positive limiting size.
All coefficient choices use the same successful subsequence.

In (81) use (136) for the virtual signal and the combined space of both physical maps in the projection.
Average also over the directions.
The projected bases in (82) use only those spaces, independently of \(q\).
Thus there is the same positive clipped energy on a fixed fraction of rows, with incidence energy
\[
                   \int\min(1,|a+q b|^2)\,d\pi_{ip,j}(q)
\]
at a marked letter of an exceptional input.
In [the difference calculation](#successive-validation) use the defining measure of \(\pi_{ip,j}\) directly, giving the same lower bound with this integral in the numerator and cutoff \(2\gamma_n\).
At unselected positions the lower density bound for the unselected law gives this estimate up to a fixed factor.
The integrated energy is continuous in the coefficients and enters no pattern count.
In [the Gaussian sum of violations](#gaussian-count) apply the two-copy argument conditionally on a successful direction list for the designated summand.
Integration then gives a positive fixed probability jointly in the Gaussian column and the directions.
By the unit cap a fixed positive probability in the Gaussian column alone gives a fixed positive measure of successful directions.
Thus that proof also works on the exceptional inputs.

<a id="bad-changes"></a>
### The marked changes and the exceptional positions

On \(D_0\) use the ordinary column conditions and the hypotheses of [the single-mark calculation](#one-letter).
For \(p\in E_0\) at \(i\in D_0\) require the first bound of (135) at the actual direction, meaning
\[
                    |x_{ip}(q)^*u|\le2w_p(u)\quad\text{for all }u.
\]
One can add a fixed number of further such bounds on other scalar lists at this exceptional input, for the use of the response calculation below.
In particular apply the same construction to a row of first-edge profiles at \(p\), using the conjugate of the change ratio at \(i,p\).
In these requirements the lists must be specified from the numerical data before sampling the physical upper entries.

Use the [sparse candidate construction](../claims/Yin_C_F0773_v2.md#sampling), additionally requiring the first candidate \(y\) to have modulus at most \(R/\sqrt n\) and \(|d|\ge c/\sqrt n\) for the change \(d=v-y\), only at these exceptional inputs.
Take \(R\) large and \(c>0\) small and require \(|d|\le2\gamma_n\).
These restrictions can preserve a fixed positive eligibility probability at the good positions.
Indeed by the second moments the first restriction costs at most \(2/R^2\) there.
The [endpoint law](../claims/Yin_C_F0441_v1.md#sampling) of \(v\) has at most \(1/2+O(c^2)+o(1)\) of its mass in a disk of radius \(c/\sqrt n\) around any one \(y\).
On its defining weighted pair draw, if both endpoints lie in that disk the squared difference is at most \(4c^2/n\), and otherwise at most one endpoint is in the disk.
The normalizing mass is bounded below by a fixed multiple of \(1/n\).
For the upper cutoff use the common slow schedule of the tail estimates, increasing \(\gamma_n\) if necessary when fixing that schedule.
The endpoint law gives probability \(o(1)\) to \(|v|>\gamma_n\) by the same weighted second moment argument.
On the retained pairs the product law of \(y,v\) is bounded by
\[
      C(1+n |v|^2)\,d\mu(y)d\mu(v)
           \ \le C_{R,c} n|v-y|^2\,d\mu(y)d\mu(v)
\]
by the definition of the endpoint law and the first candidate density bound.
Consequently, by (135), the angular requirements cost at most \(C'\alpha n\) in the sum of the probabilities at any fixed exceptional input.
Choose \(\alpha\) sufficiently small that all but at most \(\kappa n\) positions in that row have a fixed positive conditional probability of eligibility given selection, for a prescribed small \(\kappa>0\).
The original \(o(n^2)\) failed positions can additionally cost a fixed small fraction per row off \(o(n)\) rows by counting.
In the reverse fresh calculation at such an exceptional input the supplementary angular requirements are used only for the chosen changes, not for unexposed unselected entries.

For \(p\in E_0\setminus F\) project off the **full auxiliary direct columns** on the complementary square.
Use all the scalar profiles of (134) and their two orientations, costing \(O(|E_0|)\) dimensions in a space prescribed after conditioning on that square.
For each retained change the physical difference at \(i,p\) in that sum is at most \(2|d|w_p(u)\) in modulus.
The norm of the total change is therefore at most
\[
              C b_n u_n\left(\sum_{p\in E_0\setminus F}
                                                   w_p(u_p)^2\right)^{1/2}
\]
by the row and column sums of the matrix of absolute changes in the sparse sampling.
Here \(u_n\) is its magnitude cutoff, distinct from the coefficients \(u_p\).
The same estimate holds in squared sums over solution columns.
For the short test the possible changes at \(p\in E_0\cap F\) are projected away on the neighbor axes as before, and the long test uses the prescribed offsets.
Use [the extra restoration blocks](#reservoir-test) on the child terms from (90) at these inputs.
The marks at \(D_0\times D_0\) can be treated by (130).
The discrepancy at their ordinary inputs uses the stable bound there before the substitution, and at omitted inputs one uses the physical columns, freezing incident marks after the omission is chosen.
In the short test one always reverts to the full direct physical input on the final \(F\) before combining violations.

For this sparse comparison the input domain in the short test includes \(E_0\).
The outside \(E_0\setminus F\) unmarked columns and their physical images on the complementary square are prescribed and can be added to the same small translation.
In the final force projection of [the sparse output calculation](#sparse-output) include the auxiliary direct columns of all \(E_0\), the actual unmarked images of those inputs, and the unmarked child images there, each with the specified finite scalar expansions.
The list for the marked discrepancy uses the auxiliary array only.
For a marked child at any ordinary input its estimate is already available in the matrix norm.
The omitted inputs use the actual columns after freezing incident marks.
Consequently all the remaining variation on \(E_0\) in the final force estimate is covered by the preceding change bound with the ordinary costs, independently of any membership in a packet.
The case of a zero control norm uses the first line of (135) at each eligible direction.
One can also take a separate common omission for this sparse calculation in each marked letter, holding all other physical letters fixed.
There is no probe argument in this use of the short test.

In particular the sparse force availability from (133) can be determined on a large set **before** choosing the small pools, using the sampling graph on all \(D_0\) and all pairs meeting \(E_0\) as indicated, without conditioning on a successful packet.
The numerical rank allowance for this assertion can be chosen before the small pool sizes.
Indeed choose \(\kappa\) first, then \(\alpha\), then the contraction parameters and the exterior dimensions, and only then the loss in \(D_0\) and the fit.
The signal fraction from (135) uses only \(\alpha\) and the fixed dimensions.
The threshold for the stable estimate and the path expansions can use smaller input tolerances.
On \(D_0\), the direct marked signal used (116) only after (129) gave the required fraction, so its bad comparison tolerance can likewise be taken afterwards.
If several marks are used in different comparisons, the availability sets may be defined using the actual other letters but without the remaining choices of the indicated letter.
For each fixed mark the probability estimates are marginal.

Take the prospective two small pools by independent uniform sampling without replacement inside the large regular set, disjointly and independently of the arrays and sampling records.
For every fixed letter the proportion of unavailable sites in each pool then has the same upper bound up to any fixed additional error, with probability tending to one.
The same holds simultaneously for the at most \(\kappa n\) ineligible positions per exceptional input just described, with a factor accounting for the fraction of regular sites.
These statements follow from the exponential sampling bound for bounded populations, or from Bernoulli sampling followed by conditioning on the counts at polynomial cost.
Use the union over all the inputs and the fixed number of letters.
Thus, after the unavailable sites for the current letter are removed, the two smaller sets can still have prescribed positive sizes and the fraction of deterministic angular exclusions at each eligible large-pool input is as small as needed for a **fixed** small-pool loss.
In using the ordinary calculation conditioning on the independently sampled prospective pools is legitimate.
The sparse preparation just described is made on the full sampling graph before passage to the two cuts, so the high probability statements can be intersected without that conditioning.
The next sections address why the small-pool angular loss need not be smaller than the eventual missed fraction on the large pool.

<a id="angular-packets"></a>
## Completing the two angular packet lists on the exceptional large-pool inputs

We give a finite-dimensional interpolation statement with explicit parameter counts.
Let \(I\) be either of the small pools, of size \(M\), and let \(k\) run over the large-pool inputs.
Only \(k\in E_0\) require this construction.
At each \(i\in I\) let \(Y_i\) be a common bounded-length row of complex numbers, allowed to be selected after the sampling graph and the candidate data but before the surviving bits.
The row to represent at the incidence \(i,k\) is
\[
                              (q_{ik},Y_i),
\]
where \(q_{ik}\) is the candidate unit direction, or its conjugate throughout.
This form includes \((1,\bar q_{ik}Y_i)\) up to a unit factor.
Coordinates multiplied by a common matrix, including a zero matrix, can be obtained after the representation.
Let \(d\) bound the row length.

At each pair of fixed positive conditional eligibility take a deterministic unit center \(q^c_{ik}\) from (112) for the conditional distribution of the eligible candidate direction given selection.
Here eligibility in the definition of \(q^c\) uses only the individual pair tests with numerical data independent of the sampled entries.
The upper degree restriction, removal of sublinear omissions, pool restrictions and deletions at a bounded number of conflict partners are **not** included in this conditional law.
They are handled by the cut choices and the losses in the incidence proof.
Use arbitrary units on the missing pairs.
Consider an independent list \(B_k\) of at most \(d\) rows from the observed incidences and a putative dual column \(z\) with \(\|B_k z\|_\infty\le1\).
If \((q^c_{ik},Y_i)\) is not in the span with coefficients of modulus at most \(12\), then a column \(z\) of that kind gives
\(|(q^c_{ik},Y_i)z|>12\).
Indeed outside the span scale an annihilator, and in the span test the largest coordinate using the right inverse of \(B_k\).
By the conditional version of (112), with fixed positive probability the actual row at \(i,k\) fails representability by that same list with coefficient moduli at most one.
The fixed positive probability includes the eligibility bound conditional on selection.
Here the implication is for fixed numerical values of the list and the \(Y_i\)'s.

Consequently one has the following uniform incidence assertion.
Fix a sufficiently small \(\epsilon_0>0\) independently of the size of the desired large-pool loss.
Assume the fixed losses at each large-pool input in the preceding section are below \(\epsilon_0 M/4\).
For any prescribed small \(\delta>0\), off \(\delta n\) large-pool inputs, every list \(B_k\) missing at least \(\epsilon_0 M\) of the deterministic-center rows at coefficient bound \(12\) has at least \(c b_n\) eligible actual neighbors missing at bound one.
In fact use [the incidence proof for sparse candidates](../claims/Yin_C_F0773_v2.md#incidences) on the set of inputs violating the assertion, allowing one arbitrary independent list per input.
For fixed numbers the lower expectation from the preceding paragraph is at least \(c'\epsilon_0 M\delta b_n\).
At most \(O(nb_n)\) selected pairs occur in two samples except with exponentially small failure.
On those pairs all tests of actual membership in the span with coefficient bounds one are bounded-degree signs in \(O_d(n)\) variables as in that proof, with the candidate ratios taken from the two fixed records in the swap.
The test on the deterministic-center rows is needed only for selecting the original witness and for the expectation, and need not be counted on the full array in the swap.
The [sign estimate with the dimension divisor](../claims/Yin_C_F0773_v2.md#signs) therefore gives the same \(\exp(O_d(n\log(2+b_n)))\) cost.
The independent second sample has the indicated lower count with high probability for the frozen numerical witness.
All subset costs are at most exponential and the event discarding \(o(nb_n)\) edges costs only a marginal failure tending to zero.
This proves the assertion even for the permitted adaptive \(Y_i\).

Use the [packet proof](../claims/Yin_C_F0773_v2.md#primary) with this incidence assertion.
Its maximum-volume basis on the actual drawn rows represents all those rows with coefficients of modulus at most one.
If it misses \(\epsilon_0 M\) of the deterministic-center rows at bound \(12\), every other actual draw has to avoid the actual misses just counted.
Thus the same packet failure estimate holds.
In the secondary product use the [return proof](../claims/Yin_C_F0773_v2.md#returns) with lists of the **actual** marked rows for each given large-pool leaf \(k\).
The list count is still at most \(\sum_{r=0}^d(4b_n)^r\) on that leaf, since the incident records precede the remaining fair bits.
The lower bounds for the marks and the covered marks use the actual misses at coefficient bound one.
The subsequent drawing of centers gives a basis representing all but \(\epsilon_0 M\) of the deterministic-center rows at coefficient bound \(12\) on each retained leaf.
The large-pool loss can be taken as small as desired in this statement by using its own \(\delta\) in the incidence estimate and the sampling and return allowances.
We do not convert the fixed loss \(\epsilon_0 M\) at each leaf to a loss of order \(\epsilon_0 n\) on the large pool.

<a id="angular-code"></a>
### A common target row and the number of phase parameters

For each \(k\) take the finite scalar function list on \(I\) given by
\(i\mapsto(q^c_{ik},Y_i)\).
Use the [profile extension](../claims/Yin_C_F0757_v1.md#profiles) at allowance \(\epsilon_0 M\) to obtain a set \(I_k\subset I\) missing at most \(C_d\epsilon_0 M\).
Every dual column bounded by \(t\) off \(\epsilon_0 M\) rows then has values bounded by \(C_d t\) on \(I_k\).
In particular any successful packet or return basis above represents every deterministic-center row on \(I_k\) with bounded coefficients.
Indeed dual testing of the coordinate functionals on that independent basis, and of its annihilator, gives the assertion.

Choose a further fixed small \(\epsilon_1\) needed in the [unit filling argument](#fill), taking \(\epsilon_0\) much smaller so \(C_d\epsilon_0<\epsilon_1/4\).
There is a common sequence of blocks of a fixed number of indices in \(I\), of length \(O(\log n)\) blocks, with the following property.
For every \(k\) there is one block contained in \(I_k\) with an independent sublist \(B^0_k\) of its deterministic-center rows representing all but \(\epsilon_1 M\) of the deterministic-center rows on \(I\) with bounded coefficients.
The sum of the **block indices** used for all \(k\) is \(O(n)\).
To see this draw independent blocks uniformly with replacement.
Conditional on all indices of one block lying in \(I_k\), a maximum-volume basis represents all but \(\epsilon_1 M/2\) rows of \(I_k\) with probability at least \(1/2\) for a fixed sufficiently large block size.
Indeed enumerate its possible basis positions, then all the remaining draws must avoid its missed set on failure.
The probability of all indices lying in \(I_k\) has a fixed positive lower bound.
The first successful block index thus has a geometric tail with fixed constants, separately at every \(k\).
Use a union bound for the maximum and Markov's inequality for the sum.
This proves the deterministic existence, with no requirement of independence between the successes at different \(k\)'s.

Apply the unit filling proof (65) to the scalar functions
\[
                 q^c_{ik} c+Y_i z,\qquad i\in I .
\]
The regular set \(I_*\) for this procedure is common to all \(k\).
Use the finite profile list of entries of \(Y_i\), their products with the conjugates and the constant.
The discarded fraction can be made arbitrarily small at this step by taking \(\epsilon_1\) sufficiently small.
At each \(i_0\in I_*\) there is a unit \(\widehat q_{i_0 k}\) such that
\[
                     (\widehat q_{i_0 k},Y_{i_0})
                  \text{ is represented on } B^0_k
                           \text{ with bounded coefficients}.       \tag{137}
\]
Here is an explicit choice which also specifies its algebraic complexity.
Consider columns \((c,z)\) with \(\|B^0_k(c,z)\|_\infty\le1\).
Every such column has the bound for the premise of (65) up to a fixed factor, by construction of \(B^0_k\).
If the kernel contains a column with \(c=1\), choose one by a nonsingular minor.
On all the represented rows \(Y_i z=-q^c_{ik}\).
The two product estimates in (65), at zero error for this column, imply \(|Y_{i_0}z|=1\) and give the required bound on every other testing column with \(\widehat q_{i_0 k}=-Y_{i_0}z\).
Indeed for another column \((c',z')\) the function \(Y_i(z'-c'z)\) is bounded on all those represented rows and hence on \(I_*\).
Otherwise \(c\) depends only on the row evaluations on \(B_k^0\).
Use a right inverse from a nonsingular minor and a coordinate column giving maximum modulus of \(c\) among its columns.
This achieves at least \(1/d\) of the supremum of \(|c|\).
If that supremum is bounded by the fixed constant required in (65), take any unit.
The remaining case of that proof gives the unit projection of \(-Y_{i_0}z/c\), changing only the fixed constants there.
This gives bounded evaluations on \(I_*\) simultaneously for all the testing columns, so (137) follows by duality.
The zero-dimensional span causes no difficulty since a represented row has first coordinate of modulus one.

Each successful actual basis above therefore represents the same target (137), with a new fixed coefficient bound.
The target depends only on the indicated short blocks of numerical center rows and the row at \(i_0\), and can be chosen before the relevant symbols on the product.
For the primary comparison the blocks and target may be fixed after specifying the candidate data and the leaf vectors but before selecting the primary rows, when the leaf vectors precede those bits.
In particular a single \(i_0=\lambda\) can be fixed at that point.
There is no need to choose the phase at a primary center after its role in the measurement of the probe tuple has been decided.

The discrete cost of choosing the blocks is \(n^{O(\log n)}\).
The cost of choosing their indices at all \(k\)'s with the bound on their sum is \(\exp(O(n))\), by the elementary count of compositions of an integer bounded by \(C n\).
Basis positions and the minors and alternatives in the formula for a unit cost at most another \(\exp(O(n))\).
The common numerical row variables for these choices number \(O(\log n)\).
All rational expressions at any one \(k\) have bounded degree in them and their conjugates.
For the unit choice use the following rational formula suggested by the coordinating agent.
Take \(z=-Y_{i_0}z'/c\) in the large finite case, with \(z'\) the chosen coefficient column in the notation above.
Choose \(s\in\{1,-1\}\) so that \(\operatorname{Re}(s z)\ge0\), and set
\[
        t=\frac{\operatorname{Im}(s z)}{1+\operatorname{Re}(s z)},
              \qquad u=s\frac{1+\mathrm i t}{1-\mathrm i t}.
\]
This is unit, equals \(z\) for unit \(z\), and differs from \(z\) by at most \(C\big||z|-1\big|\) in the bounded region of use.
Indeed the formula on the chosen closed half plane is Lipschitz on bounded sets, and the radial unit projection of the nonzero \(z\) stays in that half plane.
The allowed error in the proof of (65) is therefore unchanged up to a fixed factor.
Count the sign choices at \(\exp(O(n))\) cost.
Each value and its conjugate are rational of bounded degree in the real and imaginary parts of the short-block variables.
At the observation count impose the local equation for that rational value by clearing its nonzero denominator and impose the analogous one for its conjugate.
These equations have independent differentials on the added local variables.
At the later disjoint cuts one can instead clear the product of the \(n\) denominators at polynomial degree, as explained below.

<a id="algebraic-phase"></a>
### The first-power count with the additional phases

The [count with rational predictions](../claims/Yin_C_F0774_v1.md#statement) admits the same local algebraic variables for the unit phase lists in the observation.
Allow one variable and if needed its reciprocal at each site, with a bounded number of bounded-degree equations per site, independently nonsingular in these variables at the witness.
All the remaining parameters and the menu have the bounds in that count, including the preceding \(O(\log n)\) common variables.
The predicted coordinates may also use these local variables in their numerators and denominators.
The combined differential in all the added local variables is then block triangular with invertible diagonal blocks, first for the phase and its reciprocal, then for the predicted coordinate.

In the simultaneous two-orientation variation the observation equation uses these coordinates directly, with the phase held fixed when correcting the old inputs.
In the one-sided variation one must also keep the projection free of the added variables.
For this write the observed inequality with prediction \(z_i\) in the form
\[
        \left\|(\bar p_i (s_i(I)-z_i)+y'_i(I))_{i\in J_0}\right\|
                                                            \le\theta.
\]
This is the same inequality since \(|p_i|=1\).
In (4) of [the one-sided calculation](../claims/Yin_C_F0774_v1.md#sources) project off the **unweighted** other system and the missed axes, using \(\bar p_i (s_i(I)-z_i)\) for the scalar entries.
The new derivative on the old variables is the original projected map up to a left diagonal unitary.
In fact projection off \(\operatorname{diag}(p)\mathcal L\) followed by multiplication by \(\operatorname{diag}(\bar p)\) equals multiplication by \(\operatorname{diag}(\bar p)\) followed by projection off \(\mathcal L\), including the coordinate axes.
All rank and threshold assertions at the witness are therefore unchanged.
The projected equations now have bounded degree in the added variables before any elimination.
In particular there is no inverse of a full matrix involving the new phase variables in the count.
The [count of independent equations](../claims/Yin_C_F0774_v1.md#count) adds exactly as many independent equations as new local variables and still has the same positive saving.
At the subsequent localization and transfer use the actual unit values.
All fixed mask choices on the finitely many independent probes can be included at exponential cost.

There is a separate parameter count for [the Schur filter and disjoint cuts](../claims/Yin_C_F0631_v1.md#inputs) with [loss \(e^h\)](../claims/Yin_C_F0671_v1.md#transport).
For this count we use the rational formula above.
The additional \(o(n)\) prediction parameters of (2) in the rational prediction argument have already disappeared.
Only the phases remain, and these use **only** the \(O(\log n)\) short-block parameters, the target row and the prescribed numbers \(q^c_{ik}\).
The list of these latter numbers is deterministic from the candidate laws and eligibility requirements, not from any of the sampled incident directions in the prediction.
In particular there are no coefficients in the filter depending on the unexposed rectangle beyond the listed free parameters.
Treat the choices of short-block indices, signs, minors and formula cases as an \(\exp(O(n))\) menu, with no restriction on the variable values except the nonzero denominators of the appropriate expressions.
For \(F=\mathsf p\,t U_V\), \(F^*F\) is independent of \(\mathsf p\) at the witness, and \(F^* s U_P\) is linear in its conjugate entries.
One may therefore form the filter with \(F^*F\) replaced in advance by the unweighted product.
All the remaining eliminations on fixed strata use only a bounded number of sums, products and matrix inverses of polynomial degree in these \(O(\log n)\) real parameters.
In each step common denominators can be used, beginning with the product of the local denominators of degree \(O(n)\).
The mesh of size \(e^{-2h}\) in the [independent rectangle estimate](../claims/Yin_C_F0583_v1.md#random) uses at most \(\exp(O(h+\log n))\) scalar signs of polynomial degree.
Thus the [polynomial sign count](../claims/Yin_C_F0409_v2.md#signs) adds at most \(O((h+\log n)\log n)=o(n)\) to the log of the number of representatives per menu.
Rank strata with the original fixed channel parameters have the same polynomial cost.
The row distance failure \(2^n o(1)^{c n}\) therefore still pays for the filter, all the cut choices and the enlarged menus.
This use of the short blocks would not follow from a bound of \(o(n)\) on the phase parameters alone.

For (137) use the ratio divided by the unit \(h_j(i_0)\), and conjugate the ratio first if the interpolation used its conjugate.
On the regular part of the large pool use \(\bar h_j(k)\), and prescribe that same unit on all remaining sites of \(D_0\).
Thus the new phases differ from the prescribed reference profile only on \(E_0\).
The [extension of the root occurrence](../claims/Yin_C_F0772_v1.md#profiles) then gives the same conclusion at the regular roots.
For this use carry out the **root profile extension** on \(D_0\) itself, obtaining the assertion on a further regular subset of \(D_0\).
In fact before extending the root, the number of failed root occurrences in the transfer can be made smaller than any prescribed fixed fraction of this domain.
The polynomial lists in this variable are the same there as for the original root profile, since the phase equals \(\bar h_j\) on the domain.
Choose the two small pools of actual target roots inside that further subset.
This operation is separate from the extension of the remaining intermediate occurrences on the prescribed regular sites.
One does not delete \(E_0\) from the starting observation.
At the ordinary terminal calculation the missing fraction on the large pool is thus the adjustable one in [the incidence argument](#angular-packets), independently of the fixed fraction of exceptional large-pool inputs.

For the primary comparison the relevant row is
\((\mathcal T_i^+,q_{ik}\mathcal T_i^-)\)
at a primary leaf \(i\) and primary center \(k\).
Use (137) with conjugate ratios when the plus list is independent of \(i\).
For the secondary comparison at center \(i\) and leaf \(k\) it is
\((q_{ik}K_i^+,K_i^-)\)
up to common channel factors and the primary scalar.
Use (137) directly when the plus list is constant.
For the secondary replacements the prediction values at a replacement leaf can be multiplied by the actual incident ratios on the corresponding centers.
These are among the allowed records in [the sparse incidence menu](../claims/Yin_C_F0773_v2.md#menu).
The ratios implicit in the Cramer expansions of (137) involve the same local variables, so the resulting predictions have the permitted dependence in the enlarged count.
In both cases the phase equal to \(\bar h_j\) on \(D_0\) supplies the original root cancellation in [the derivative assembly](../claims/Yin_C_F0777_v1.md#assembly).
On regular marked positions the reduction to this profile uses (127) in the observation or the companion terminal with a protected factor in the response, as in [the actual marked discrepancy estimate](../claims/Yin_C_F0762_v1.md#records).

<a id="plus-fixed"></a>
## Local substitutions with the first orientation independent of the site

We need this convention both for (137) and for the first edge at every receiving row.
In the sparse application of (121)–(126) take auxiliary matrices \(U_v-c_v(i)I\) at site \(i\).
With the paired ordinary noises these give inverse blocks \(F_{i,ab}^\circ\) of
\[
        N_0(i)\otimes I+\sum_{v>0}N_v\otimes(U_v-c_v(i)I).
                                                                    \tag{138}
\]
The plus component is independent of \(i\).
In every auxiliary subtraction in (125)–(126) use \(U_v-c_v(i)I\) at the receiving site.
The verification uses the same local inverse identity at that site only.
The shift terms are bounded and enter as a fixed additional number of scalar monomials in the numerical recurrence.
The weighted determinant \(\gamma_i\) is formed from (138), so division in (133) still gives exactly \(U_\lambda(i) F_{i,ab}^\circ\) on the first orientation.
Thus \(\mathcal T_{\beta,i}^+\) is independent of \(i\).
The alternative substitution at \(o\) gives the same local span in (122).
For example the original inverse is expressed with the new one on the left by the resolvent identity and the difference \(\sum c_v(o)N_v\), and conversely.
The auxiliary matrices in the sparse comparison need not equal those of the ordinary comparison.

One can ensure uniform invertibility of (138) even if in the minus component the coefficient of every noise \(B_v\) there is independently multiplied by a unit.
Choose first the amplification and matrices \(U_v^0\) giving a common invertible substitution at zero shifts as in [the simultaneous substitution](../claims/Yin_C_F0653_v1.md#flip).
Consider the finitely many determinant polynomials in the scalar variables \(z_v\) for the substitutions with \(z_v U_v^0\).
Here the coefficients lie in the common level field.
None of the polynomials is identically zero.
Choose positive integers \(m_v\) for which the distinct exponent vectors in each of the finite supports have distinct weighted degrees, for instance by a sufficiently large positional base.
On the regular compact regions exclude the zeros and poles of the finitely many nonzero leading coefficients of least weighted degree.
Take \(U_v=\epsilon^{m_v}U_v^0\), with a fixed sufficiently small positive \(\epsilon\).
For arbitrary units \(z_v'\) the leading term at \(z_v=z_v'\epsilon^{m_v}\) has modulus at least twice the sum of the moduli of all higher terms.
This follows from the uniform positive lower bound for its coefficient and the bounded upper bounds for the finite remaining coefficients.
The determinant is therefore uniformly bounded away from zero at this fixed choice, and the same holds at the small shifts by continuity.
If the substitutions are chosen on successive compact regions the choice of \(\epsilon\) may be made separately on each region.
No inverse at an arbitrary unit list is needed in the common degree calculation on the final physical center.

<a id="receive"></a>
## First edges in the response calculation

Use the [identity responses at the primary changes](../claims/Yin_C_F0776_v1.md#fresh).
Fix the marked letter \(j\) and a combined active class \(\mathfrak c\) on which it is nonzero.
Use bounded reference input paths \(H\) supported on this class, with an earlier ordinary occurrence of each letter nonzero on the class.
Keep two separate occurrences of the mark.
The [class word construction](#class-word) permits these extra restrictions in the diagonal spanning because those letters are nonzero on every equivalent copy.
Thus the prefixes remain protected by \(j\) even after replacing one designated occurrence of an active letter \(v\) by its pure companion \((0,\omega_v B_v)\).
All the arguments below concern the actual two orientations of the responses.
Keep the primary scalar \(\kappa\) from their drives on the minus part, including the completed value from (137) for an exceptional primary center.

Write \(\mathcal T_\lambda\) for one member of the numerical list (133) at the common primary leaf.
For \(r\in D_0\) use the preliminary vectors
\[
               K_r^\circ=F_{r,ab}^\circ N_{k,ro}H\mathcal T_\lambda,
                          \qquad k>0.                              \tag{139}
\]
When multiplied by ordinary coefficients at a fixed receiving row, their plus part is constant as a function of \(r\) and their minus part has scalar profiles in a fixed-dimensional list given by the entries of \(F_{r,ab}^{\circ,-}\) and those entries times \(h_k(r)\).
These profiles precede the upper data at the given level.
We can use clearings if required, but the constancy of the plus component here uses the actual inverse (138), before such a clearing.

For any receiver \(i\) passing the internal difference counts use the internal root multiplier \(p_r=q^{\rm int}_{ir,v}\).
As in [the fresh direction test](../claims/Yin_C_F0776_v1.md#fresh), a small row evaluation on all but a sufficiently small fraction of the fresh directions gives the scalar observation for this multiplier.
There is no prediction.
The additional exceptional roots of (2) in [the weighted reading](../claims/Yin_C_F0772_v1.md#statement) can be kept as a small fixed fraction at this stage.
Indeed the exceptional input-root pairs for all the finite word lists can have arbitrarily small fixed fractional size, by taking the initial tolerances small.
By counting, off a further small fraction of roots the number of missed inputs is below the exterior and stable thresholds simultaneously.
Apply the sparse comparison at those roots.
Its last projection and the fixed matrix list (133) are independent of the choice of measuring row and root.
Use the maximum over the bounded stack axes and packets, with the corresponding preliminary tolerances.
On the changed leaves this gives the inequality of (9) in the fresh direction test with the actual internal unit \(q^{\rm int}_{ir,v}\) and the actual ratios of the primary drives.
Use the successful packet representation on that axis to get the same bound at \(\lambda\).
For a regular primary center, first change the primary ratio to the site ratio using the protected companion of \(j\) and the edge test.
For an exceptional primary center, use the completed ratio in [the angular packet construction](#angular-packets), with the actual ratios in the representing list.
All these inequalities are simultaneous for the allowed prefix choices.

In particular when \(v\) is nonzero on the class, the same comparison with the protected companion of \(v\) allows a change of the first ratio at cost \(C n\omega_v\) times the unscaled reading on the pure component.
Here the bound obtained from the companion is on the reading *multiplied by* \(\omega_v\).
This assertion also holds on using an incident root list, since that list only multiplies an absolute value on a pure input.
When the primary ratio itself requires the companion of \(j\), use the two separate occurrences to apply both replacements.

<a id="receive-fill"></a>
### The filled phases and the diagonal values

The bounds with the actual internal units transfer to the weighted law \(\pi_{ir,v}\) on \(r\), outside \(o(n)\) receivers at the common good-position counts.
Use the [two-sample validation](../claims/Yin_C_F0772_v1.md#weighted) in the receiving row instead of a fixed column.
The parameters in the profile list of (139) are arbitrary, including the values of \(\mathcal T_\lambda\), the common channel entries, the primary unit and the tested functional.
The sign estimate there is uniform on precisely such lists.
This argument is made on the original law before imposing any success of a response.
Use (112) at the good positions to obtain estimates with \(q^0_{ir,v}\) off a small fraction of \(r\)'s.

On the ordinary receivers \(i\in D_0\), for each letter \(v\) nonzero on the class, replace that last unit by \(h_v(i)\bar h_v(r)\) off the further small fraction in (116) by the companion estimate.
For all \(v\) we use the following convention for units \(q'_{ir,v}\) there.
For the letters just treated take \(q'_{ir,v}=h_v(i)\bar h_v(r)\) at every \(r\in D_0\).
For the others use the [filling rule (65)](#fill) with \(q^0_{ir,v}\), including the scalar profiles of (139), constant functions and \(h_v(r)\) in its list.
The proof of (65) uses only products of two functions in that bounded-dimensional list.
Consequently one can take a common regular set for all letters and receivers, with the allowance for the additional root exceptions just described.
By (66) and the conjugate version of (116), on the regular square
\[
                  |q'_{ir,v}-h_v(i)\bar h_v(r)|\le C n\omega_v .
                                                                    \tag{140}
\]
For the profile extension for the ordinary site ratios and for (65), the lists involving the entries of (138) can be made independent of level after multiplying by the fixed powers of its local determinant in all tested products.
The reciprocal bounds are uniform.
In the implication giving (140) keep the actual bounded functions and apply the product estimate after this clearing.

More precisely, if the exceptional fraction for the incident observation is to be chosen **after** the sparse support availability, one first fixes the profile extension tolerance on a preliminary large regular set.
All subsequent bounds on the number of missing roots are taken below that tolerance.
The actual premise of (65) must use comparisons on its prescribed domain.
One can take that domain to be the original regular root set used in the sparse estimate.
Use the resulting smaller regular set for the correction columns below.
The layers of regular sets permit evaluation at a common anchor by including its choice after the fixed deterministic profile extensions.

It follows that the tested functional has small evaluations on
\[
                   N'_{v,ir} K_r^\circ,\qquad
              N'_{v,ir}=(A_v,q'_{ir,v}B_v)
                                                                    \tag{141}
\]
at all these regular \(i,r\), with the common scaling \(\kappa\).
The unmarked first occurrence at \(r=o\) also gives the same assertion with \(H\mathcal T_\lambda\) in place of \(K_o^\circ\).
To see this express \(e\) as a bounded sum of initial positive words \(F_{o,ab}^\circ N_k C\) of the local normalized tuple.
Use \(e=\sum T_k N_k\) and the resolvent identity after (138).
Apply that expression to \(H=eH\), first using \(F_{r,ab}^\circ N_{k,ro} C H\) for the varying root.
The same scalar profile argument then permits the specialization \(r=o\).
This does not require the initial incident observation itself to hold at \(o\).

For any pure prefix ending at the reference which has the indicated protected history, the first unit in the test drops out in absolute value.
The ordinary deterministic profile extension in \(r\) therefore suffices for that assertion.
In the uses below one can take all the additional scalar coefficients of a pure continuation after its first marker outside the test and expand the channel suffix in the individual spaces.
To justify a prescribed dependence at the starting root, first use the regular-site extension on the finite word list of [the reference argument](../claims/Yin_C_F0767_v1.md#lists), retaining the phase-free absolute value.
Take the polynomial linear combinations only after extending those words.
The protected occurrence of \(j\) can be kept in the common suffix \(H\), independently of the chosen starting site.

<a id="receive-correction"></a>
## Corrections on the regular square and the omitted receiving rows

Use \(D_1\subset D_0\) for the final regular set of [the first-edge estimates](#receive-fill).
All root profiles just used, besides the prescribed regular site phases, have fixed size.
If an extra set \(D_0\setminus D_1\) is used, include it in \(E_0\) for the **eligibility** tests on a change with one endpoint there, while retaining (130) and its ordinary input calculation on the actual original square.
The supplementary exclusions in [the sparse sampling](#bad-changes) use only the deterministic profiles of the test on that exceptional row.
The size of the difference set may instead be included in the initial allowance when prescribing the two regular sets.

For \(r\in D_1\) form the auxiliary inverse and center columns
\[
\begin{split}
   F'_r&=\left(N_0(r)\otimes I+
               \sum_v N'_{v,rr}\otimes(U_v-c_v(r)I)\right)^{-1},\\
   K_r&=F'_{r,ab}N'_{k,ro}H\mathcal T_\lambda.
\end{split}                                                         \tag{142}
\]
Use zeros for the latter columns elsewhere.
All the inverses are bounded by [the choice of the substitution](#plus-fixed).
The plus component is still constant on \(D_1\).
In every individual product before \(\mathcal T_\lambda\), the difference from (139) is pure, with a first discrepancy bounded in the required marker by (140).
For the inverse use the resolvent identity with the original \(F_r^\circ\) on the left of the first difference.
All arbitrary phase-dependent inverse factors on its right can be expressed in the individual spaces with bounded coefficients by the characteristic polynomial and the inverse bound.
They involve only local products at \(r\).
Thus (141) applies also with \(K_r\) in place of \(K_r^\circ\), by the pure continuation just proved.
The formula for the drift is now exactly
\[
        N_0(i)F'_{i,ab}=\delta_{ab} I-
          \sum_{v,t}(U_v-c_v(i)I)_{at}\,N'_{v,ii} F'_{i,tb}.
\]
Every term after \(N'_{k,io}H\mathcal T_\lambda\) uses the tested local first direction.
The identity term uses the specialization at \(o\) in (141).
In particular no assumption \(q'_{ii,v}=1\) for the other letters was made.

For the correction argument use the notation \(v_r=(K_r^+,\kappa K_r^-)\).
All statements about the two maps on a row retain this same scaling.
In the marked letter use its auxiliary choice of bits in the receiving-row matrix below and use the actual values of the other letters.
On \(D_1\times D_1\) subtract the first directions \(N'_{v,ir}\) with scalar coefficients \(V_v(i,r)\) of (114) from the physical operator with that auxiliary choice.
The remaining pure operator has entries
\[
            \sum_v\big(\Delta_v(i,r)
                    +(h_v(i)\bar h_v(r)-q'_{ir,v})V_v(i,r)\big) B_v .
                                                                    \tag{143}
\]
Use the following three parts of this sum.

* If \(v\) is nonzero on \(\mathfrak c\) and \(t_v^{\rm fit}>n^{-2}\), the whole contribution on \(v_r\) can be put directly in the tested row directions.
  In fact \(\omega_v\ge n^{-2}\), so the pure companion of the occurrence inside \(H\) permits the unscaled pure direction with polynomial cost.
* For the remaining terms of \(F_v-D_v\) replace by their expansion in the \(Y_\nu\)'s as in (118), retaining the right factors \(\bar h_v(r)\).
  Collect their small rank errors as \(\mathcal L\).
  The reference to \(D_v\) here is to the fitted diagonal in (114).
  The first group just removed uses separate identity coordinates of the fit.
  Hence the remaining expression still uses the pure marker list (120).
  For the coefficient involving \(q'\) in (143) use (140) directly.
  Denote the resulting operator, supported on this square and extended by zero on the plus orientation, by \(\mathcal D'\).
* The difference of the actual marked entries from the auxiliary choice on \(D_1\times D_1\) has its ordinary part in \(N'_{j,ir}=N_{j,ir}\) and its discrepancy bounded in the marker \(\omega_j\) by (130).
  On \(v_r\) the latter is a tested pure direction by the protected occurrence in \(H\).
  It does not go into \(\mathcal D'\) or \(\mathcal L\).

All coefficients in \(\mathcal D'\) have polynomial size on the original norm events.
Their row norms are bounded off any prescribed small fixed fraction at a possibly larger fixed constant.
For this use the bounded norm of the small coordinates \(Y_\nu\), the squared Hilbert–Schmidt estimates for the identity coordinates and the physical letters, and \(|q'|\le1\).
On the selected class the part of \(\mathcal D'\) acting on diagonal blocks of the \(K_r\)'s tends to zero in operator norm.
Indeed every large coordinate remaining is for a letter zero on that class.
All the small coordinates have \(P\) tending to zero and bounded \(Y_\nu\), and the ratio correction in (143) is zero on letters nonzero on the class.
On the other active classes \(H\) has zero diagonal.
Thus no small operator norm on every off-diagonal channel block of \(\mathcal D'\) is required.

Define \(\mathcal F_0\) with entries \(F'_{i,a_0a_0}\) on \(D_1\), zero elsewhere, for a fixed auxiliary index \(a_0\).
Consider the column operator
\[
                 \mathcal B s=v s-\mathcal F_0\mathcal D' v s,
                       \qquad (v s)_r=v_r s_r .                     \tag{144}
\]
As in [the rank payment before the reverse tolerance](../claims/Yin_C_F0776_v1.md#loss), first restrict \(s\) to kill \(\mathcal L v s\).
In addition require
\[
                 (\mathcal A^{\rm aux}\mathcal B s)_{D_1^c}=0,       \tag{145}
\]
where \(\mathcal A^{\rm aux}\) is the original operator with the auxiliary marked choices.
The additional codimension is at most \(C |D_1^c|\), **before** the small reverse tolerance.
For these restrictions use the full bounded number of separated scalar lists of (142)–(144), allowing arbitrary common channel factors including \(\mathcal T_\lambda\).
The profiles as functions of \(r\) in (142) are just the entries of \(F'_{r,ab}\), multiplied by the fixed units \(q'_{ro,k}\) where needed.
The other site matrices in (144) and (145) are fixed at that level and use no unresolved choice of the mark.
Thus the common space of \(s\)'s has codimension bounded by a fixed multiple of \(|D_1^c|\) and the original rank losses.
It can be used in the row-space construction of [the same rank argument](../claims/Yin_C_F0776_v1.md#loss).
In particular the number of row generators at a tested site is bounded independently of \(\lambda\), the primary center and the realized choices of marks.

<a id="receive-outside"></a>
### The image of the correction under the physical equations

At \(i\in D_1\) the local action of the negative term in (144) cancels \(\mathcal D' v s\) by the displayed drift identity, leaving only first directions applied to a pure continuation of the form
\[
                        N'_{v,ii}F'_{i,t a_0}(\mathcal D' v s)_i .
\]
The same applies to the actual noises on the negative term, with their actual signed transpose entries, since on a pure input the first unit can be compensated by a scalar.
Each product from (143) on \(K_r\) in these expressions belongs to the tested pure list by the marker decomposition and (140).
Use (141) for those directions and the identity term at the appropriate root.
The ordinary contributions from the first term of (144) have already been verified, including the actual changes on the marked letter.
This proves the image assertion on this square.

At \(i\notin D_1\) equation (145) removes the entire auxiliary image.
Only the actual changes into this row remain.
At \(r\in D_1\) use the supplementary test in [the sampling of exceptional inputs](#bad-changes) on this mark for the scalar functions
\[
                     a+q\,f(r),
\]
where \(f\) ranges over the minus profiles of (139), and \(q\) is now the ratio in row \(i\) rather than the one in row \(r\).
The same proof of (135) applies in that order.
The weighted validation of [the first-edge test](#receive-fill) therefore controls the seminorm of the actual evaluated row, by counting the weighted bad mass as after (135).
For this use the bound is on \(r\in D_0\), so use zero profiles at other sites in this supplementary test.
The boundedly many cleared profile lists can be used for eligibility independently of level.
In detail take both sides of the comparison after multiplication by the determinant of (138) at \(r\), include all its scalar monomials on the plus side and the adjugate profiles on the minus side, and undo the bounded clearing after the test.
The true changed direction is thus bounded on the preliminary part (139) by (135).
On every pure contribution of (142) and the second term of (144) the direction is bounded independently of the change ratio by the root extension for the pure lists.
This proves the image assertion at these receivers too, without discarding a fixed fraction of the interpolation rows.
One may still drop the \(o(n)\) rows with excessive losses in the original validation counts.

There is a separate nonzero-direction requirement on such a row, even if it has no eligible marked changes.
For \(i\notin D_1\) include in its test list the directions
\((A_v,\widetilde q_{ir,v} B_v)K_r^\circ\)
for \(r\in D_1\), where \(\widetilde q\) is obtained from the filling rule at this receiver on **every** letter.
The [first-edge argument](#receive-fill) uses the weighted direction bound at this row and the regularity of the **root** \(r\).
In this auxiliary use of the rule no estimate (140) at \(i\) is required.
Use the same convention of retaining indices nonzero on at least one active diagonal copy as in [the response column list](../claims/Yin_C_F0776_v1.md#columns).
The preliminary and corrected columns have identical diagonal values on that copy, and the noises are jointly injective there.
Consequently one displayed direction is nonzero at every such retained receiver, since the auxiliary units have modulus one.
This supplies the nonempty list for the [common sample of the fresh directions](../claims/Yin_C_F0631_v1.md#pilot).
The auxiliary directions do not replace the actual changes in (145).

For the [adaptive table count](../claims/Yin_C_F0631_v1.md#tables) there is one more distinction at an exceptional receiver.
Do not use the realized set of admissible changes as the list of derivative directions.
At each fixed \(i\notin D_1\) use the set of **all** pairs \(r\in D_1,\ q\in\mathbb T\) satisfying the supplementary numerical bound from (135), in the order \(i,r\).
The seminorm argument controls the row evaluation at every such pair, by the definition of the bound for all coefficients.
The numerical set is prescribed without the marked or internal candidates.
On this set take the row of separated scalar coefficients of
\[
                (A_j,q B_j)F_{r,ab}^\circ N_{k,ro}H\mathcal T_\lambda
\]
with the common factors held as formal channel coefficients.
Take a maximum-volume basis of those scalar rows, or one within a factor two of maximum.
The row space has fixed bounded dimension and the basis gives coefficients of modulus at most two.
For an empty set use an empty list.
This keeps a fixed number of derivative directions at that receiver, with **no** discrete choice of an incident selected edge in the table.
The nonzero auxiliary list in the previous paragraph is kept separately.
For the corrections after a pure factor use in the same manner a basis of the finitely many scalar profile lists on regular site indices, with the marker generators before multiplication by the realized coefficients.
For example in a term \(N'_{v,ii}F'_{i,t a_0}(\mathcal D' v s)_i\) first separate a marker in (143) and keep its column index and the finite choices in (142) in the scalar row, leaving the entry of \(Y_\nu\) or the physical letter and the coordinate of \(s\) in the coefficients of the expansion.
The derivative directions themselves are tested before those multipliers.
The expansions at the exact witness cost at most a fixed power of \(n\), since there are boundedly many site summations and the indicated physical norm bounds.
On every receiver all the bases can be chosen from the deterministic data at the prescribed level and the bounded list of common channel parameters.
This is the bounded size and degree requirement for (16) of that table proof.

The numerical dual test now takes exactly the columns (144) with (145) in the construction of the right contraction \(R\) of [the overlapping response argument](../claims/Yin_C_F0776_v1.md#loss).
The target at \(i\) is \((\mathcal B R^2 e_i)_i/(R^2)_{ii}\) with the same scaling.
Its plus part is \(K_i^+\), constant on the regular sites.
Its correction is pure and bounded where \((R^2)_{ii}\ge1/2\) and the indicated row norms are bounded, by Cauchy–Schwarz.
Its active diagonal correction tends to zero by the preceding diagonal estimate.
The separated site lists in (144) are fixed before the surviving bits of the marked letter.
In the [dual scalar rank test](../claims/Yin_C_F0776_v1.md#dual), (145) is part of the initial rank payment in the construction of \(R\), so the later restrictions for the fresh sites still cost at most the number of those sites times the fixed output dimension.
The same [count of the corrected equations](../claims/Yin_C_F0776_v1.md#bilinear) uses no variables for the numerical right inverse or for \(R\).
The tested first rows and the pure word directions may be specified using the deterministic profiles \(h,q',c\), the fixed common channel entries, and the bounded number of entries of \(\mathcal T_\lambda\) as extra scalar parameters.
In particular the existence of the corrected old equations of the asserted rank does not condition the interpolation on the auxiliary marked array.
The [reverse weighting](../claims/Yin_C_F0776_v1.md#weights) is unchanged because the eligibility decisions only decrease the indicators at the prescribed internal pairs.
One still uses the conditional test at each such specified assignment and imposes all marginal estimates before taking successful sections.

<a id="endpoints"></a>
## The endpoint of a sparse terminal and the two different root lists

The sparse reading at a leaf \(l\) is a numerical assertion for the actual force at \(l\) against (133).
No use of that reading on an independent force at another site is implied by (133).
In the response proof the uses of \(\mathcal T_\lambda\) in (139)–(145) either have a prescribed prefix on the left of the numerical list, as in the actual force reading, or are direct matrix calculations with that list, as in (144).
In particular (141) uses the sparse reading with its indicated **left** prefixes before replacing any leaf by the common target.

The algebraic direction required in [the marked class construction](../claims/Yin_C_F0777_v1.md#classes) has, in addition, a physical \(N_j\) on the **right** of this terminal, before the reverse at \(\lambda\).
In that product all the corrective terms in (133) are actual paired paths with the required endpoint.
To see this take a term with its first pure marker ending at \(k\in D_0\).
The remaining individual terminal after the marker can be realized at \(k\), changing its substitution there as after (126).
Now use \(N_{j,k\lambda}\) rather than the local \(N_j\), compensating the minus scalar by \(\bar h_j(k) h_j(\lambda)\).
The plus value of this correction was zero.
This proves the assertion even for a term with only the first marker before the silent inverse.
There is no need to identify the bare terminal with one ending at \(\lambda\) before the final noise.
For a term from the first \(T^0\) the ordinary endpoint was already \(\lambda\).
The same reasoning applies to the further correction in (144) and the target defined by the right contraction, using the bounded number of separated direction spaces.
It gives polynomially bounded coefficients in the original paths.

On the active diagonal copies of the chosen class, (142) coincides with (139).
Indeed a noise which acts on the class uses its ordinary site phase, and every other noise vanishes there.
The \(O(1)\) bound of the additional correction in the target can be made on an arbitrarily large fixed fraction of regular sites by the row bounds after (143).
Its active diagonal effect is \(o(1)\).
Thus the [class spanning calculation](../claims/Yin_C_F0777_v1.md#classes) uses unchanged diagonal ranks and the same compact lower bounds.
The inverse in the class corner uses a fixed degree characteristic polynomial and a determinant bounded away from zero there, so polynomial coefficients in these auxiliary path expansions suffice.
The target matrices themselves are bounded.
This use of polynomial coefficients is only for the test of a prescribed derivative, where a fixed power of \(n\) is absorbed in \(e^{C h}\).
It does not change the generating list or clearing for the final determinant.
The exterior actions in that test can also be taken with a protected occurrence of \(j\) before the terminal list.
Use the class selector on the image of the right action in the factorization through the class, and the corresponding selector after flipping the left action.
Both have expressions through the marked letter, by [the argument for one protected letter](#one-mark).
The selectors act as the identity on the indicated corners, so this insertion does not require the other end of the original direction to be in the same class.

For clarity, write \(p^{\rm pri}_k,p^{\rm sec}_k\) for the two phase lists obtained in [the angular interpolation](#algebraic-phase).
The primary list is computed on the primary leaf pool with \(i_0=\lambda\) fixed before the choice of the primary measurement rows.
On the exceptional inputs use
\[
                \kappa_k=h_j(\lambda)p^{\rm pri}_k
\]
for the completed primary ratio, including the conjugation in the first application of (137).
On the regular part take \(\kappa_k=h_j(\lambda)\bar h_j(k)\).
The packet representation tests at each center \(k\) use the actual primary drives and this value of \(\kappa_k\) at the common leaf.
This choice keeps the resulting \(K_i^{\rm new}\) independent of the primary center after removing \(\kappa_k\).
The center row spaces and the subspace in (145) used all the relevant coefficients separately.

On a secondary exchange on the marked letter the actual relation corresponding to (5) of [the derivative proof](../claims/Yin_C_F0777_v1.md#exchange) uses
\[
              \sum_{l\ {\rm changed}} d_{il}
                       \left(q_{il} U_{i,l}
                                   +\kappa_k V_{i,l}\right),
                \qquad q_{il}=\sigma_j\bar d_{il}/d_{il}.
\]
There are just two changed leaves in that sum.
On an exceptional secondary leaf use the first coordinate in the lifted row of (137) for the factor \(q_{il}\), with the remaining coordinates from the minus list in \(V_{i,l}\).
The plus list of \(K_i^{\rm new}\) is independent of \(i\) by (138) and (144).
Use (137) simultaneously on the finite list of all the indicated channels and axes.
With the small-pool target \(i_0\) this gives the scalar observation at that target with
\[
                q^{\rm target}_{i_0 l}=h_j(i_0)p^{\rm sec}_l .
\]
On the regular secondary leaves one must first use the companion version of the exchange comparison to replace the actual ratio by \(h_j(i)\bar h_j(l)\).
For this retain in the center list also the targets with \((0,\omega_j H^-)\) in place of \(H\) in (139)–(144).
The two correction calculations are linear with the same choices of the row contraction and of all the site operators.
For the pure target there is only one nonzero summand in the exchange pairing, giving the companion observation with the same signed primary scale.
When using it for the other summand one must use the corresponding opposite pure target, obtained by subtracting this one from \(\omega_j H\).
In the presence of the extra corrections the construction with a pure plus target has no minus correction.
The direct coefficient of the regular exchange then differs from the original one by at most a polynomial times the companion bound on a single leaf **if that single-leaf bound is available**.
A bound on the sum on two leaves cannot in general be used separately on those two leaves.
The next paragraph gives a way to avoid that use.

Use the actual lifted vectors for **all** secondary incidences, including the regular ones.
At a regular large-pool input every eligible direction differs from the desired \(h_j(i)\bar h_j(l)\) by at most \(C n\omega_j\).
Adjoin the pure plus and pure minus rows as separate choices of test, using two marked occurrences as above.
Then at each such incidence the ideal row is in the span with polynomial coefficients of the actual row and its pure plus companion at that incidence.
This is a linear combination of **whole** exchange inequalities with the weights set using the removed leaf.
On the replacement leaf this gives the same linear combination of the actual coefficients, which goes into the prediction and need not equal any ideal replacement.
If \(\omega_j=0\) use no companion.
The additional scalars depend only on the incident candidate records, fixed gauges and the nonzero deterministic number \(\omega_j\).
They therefore obey the same prediction count.
The small-pool representation of the remaining ideal vectors on the regular inputs is the ordinary one, and on the exceptional inputs it is (137).
Use a common target \(i_0\) regular for the \(Y_i\) products in (137) and for the ordinary ideal vectors.
The latter regularity gives representation at this \(i_0\) whenever the covered basis represents all but the stated fixed small fraction of the ordinary center vectors.
The same profile extension gives the bounded coefficients without any need to sum the fixed small-pool losses over the large-pool inputs.

The two measurements now use \((x_k,p^{\rm pri}_k y_k)\) on the primary rows and \((x_l,p^{\rm sec}_l y_l)\) on the secondary leaves.
After the two ordinary comparisons the root factors are respectively \(\bar h_j(\lambda)\) and \(\bar h_j(i_0)\), since \(i_0,\lambda\in D_0\).
They cancel the two units multiplying the channel matrices in the original derivative identity.
This explains why the phase lists on the exceptional inputs need not agree between the two comparisons.

<a id="ordered-use"></a>
## Order of the choices in these developments

The following is the proposed use of the separate estimates together.
All the numerical site lists in the ordinary comparison use the original laws.
The sparse comparison may use its own substitution (138), ridge normalizations, contraction, support omission and ordinary thresholds.
It uses the same fitted parameters and reference as the ordinary comparison, so its paired marker expressions after a final noise use the same generating directions.
Only the ordinary comparison determines the numerical endpoint maps and masks in the determinant test.

1. Fix the list lengths for the common channel calculations and the number of copies of each measured stack.
   The correction space dimensions and the lengths of the angular profiles have fixed bounds independent of all later tolerances.
   The number of sparse sites can instead be fixed after the size of the two small pools and the packet lengths, using the rank and conflict convention of [the sparse comparison](../claims/Yin_C_F0775_v1.md#order).
   No sparse site needs to be used in the ordinary probe comparison.
2. Choose the fixed small-pool losses in [the common angular target](#angular-code), then \(\kappa,\alpha\) of [the selection test](#bad-changes) sufficiently small for those losses.
   Choose the numerical contraction parameters and the prescribed profile extension tolerances, with their total trace losses sufficiently small for (110) and sparse force availability.
   For (131) and the marked sparse letter, the final extra matrix step can have a smaller additional trace allowance after the other singular counts are fixed.
   Choose the fixed exterior rank and dimension allowances, including that for (136), and make the losses in \(D_0\), its further regular restrictions and the rank fit smaller than required by these allowances and (145).
   The fixed positive rank allowances of [the weighted reading](../claims/Yin_C_F0772_v1.md#allowance) are used here.
   The paths may have fixed powers of \(n\) in auxiliary expansions only after the finite tests with fixed bounded generators.
3. Use a sufficiently small missed fraction in the scalar observations in the ordinary comparison.
   Its choice is before prediction rates, including the menu (137), and can be made from the dimension bounds and the numerical contraction tolerances.
   Choose the prospective pool sizes smaller than the exterior translation allowance and that missed fraction.
   Choose the actual smaller pools after the availability tests as in [the exceptional input construction](#bad-changes).
   The smaller primary and secondary losses on the large pool now use the adjustable tolerances of the sparse incidence proof.
   The directions on a regular receiver in (141) use the fixed deterministic profile extensions.
   The small fraction of missing roots for the incident comparisons in the sparse proof can be made smaller than their interpolation tolerances.
   The original rank comparisons for the same fit can be run with still smaller errors.
4. In the actual sampling prepare all potential changes on the full array and their independent auxiliary bits first.
   The prospective pools can be sampled independently.
   The ordinary comparison uses their whole union \(B\) for the discarded output rows.
   Freeze changes not in the two prospective cuts for the ordinary argument.
   Use [the ordered omissions](#ordered) and [the probe argument](#ordered-probes) for the actual marked derivatives in decreasing order, each with the preceding choices fixed when needed.
   The preparation of the sparse comparison for a particular letter uses the actual other letters but the auxiliary value of the marked letter, with all its eligible changes included in its short test.
   It may be calculated on the full graph before restricting to the two prospective pools.
   Freeze marks incident to the sublinear sparse omission, and take the nonconflicting and available portions of the pools before the remaining primary and secondary products.
   The sparse comparison is needed on the sampled member at the reverse tests, with the marginal order of [the reverse average](../claims/Yin_C_F0776_v1.md#weights).
5. In the primary product first use (137) with the actual sparse terminal list on its pool, and fix its common target and phase list.
   The chosen primary measurement rows can then use that list.
   In the secondary product use (137) on the target vectors for the fixed primary leaf.
   The number of common variables from those short blocks is \(O(\log n)\), in addition to the sublinear variables from the return argument.
   All the data \(Y_i\) for the two profile calculations are fixed before the corresponding remaining bits.
   Conditional operation on these products is used only for the combinatorial comparisons.
   In particular the first-power and interpolation estimates use their original laws with the separate menus and conditional rank counts, not a law obtained after fixing the success of the angular completions.

These are development arguments for the ordinary and sparse comparisons of the singular sample problem.
The sorted mixed-derivative criterion, the construction of the modified ordinary endpoint maps from (123), and the passage to the determinant and Brown measure are separate questions.
No independent assessment of these draft arguments is asserted here.

<a id="weighted-pair"></a>
### Simplification using two weighted endpoints

The [sampling of two weighted endpoints](../claims/Yin_C_F0783_v2.md#sampling) can replace the sampling at the start of [the exceptional input argument](#bad-changes).
In that case use neither the small lower bound \(c/\sqrt n\) nor the first-candidate cutoff \(R/\sqrt n\) there.
The conditional law of the candidate direction before further restrictions is already \(\pi_{ip,j}\), so the bad mass bound in (135) applies directly.
The cutoff \(1/n\) suffices for the division at a changed leaf and the coefficient bound of the fit.
The upper difference cutoff preserves the exterior change estimates, and the unselected law still dominates a fixed positive multiple of the original law.
The [incidence proof with actual ratios](../claims/Yin_C_F0783_v2.md#incidence) then gives precisely the two-sample argument in the packet section, after retaining the specified angular tests.
When those additional tests cost a small **fixed** fraction at a large-pool input, the deterministic-center comparison there should still use the conditional eligible distribution at each retained pair.
The construction (137) allows that fixed loss without reducing the threshold \(\alpha\) of (135) after choosing the small-pool sizes.

<a id="probe-bank"></a>
## The complementary squares with the bank of probes

The [bank of independently indexed probe tuples](../claims/Yin_C_F0784_v1.md#statement) simplifies the trial argument in [the earlier-mask discussion](#ordered-probes).
Use \(M=\lceil(\log n)^7\rceil\) tuples from that result and include **all** the trial columns in every short test.
The common omission may depend on the draws.
The argument below gives the required old-data checks in [the conditional estimate (80)](../claims/Yin_C_F0770_v1.md#statement).

At a fixed step of [the ordered derivative list](../claims/Yin_C_F0781_v1.md#statement), freeze the earlier argument masks for the whole run of the short omission algorithm.
The current mask at a temporary omission \(T\) is the fixed initial coordinate mask on \(D\) with \(T\) removed.
One can either include the preceding sublinear omissions in \(T\) or leave them just in their own masks.
Only one of these conventions is needed throughout that run.
In particular there is no union of different earlier masks over the individual violations in its accumulated sum.
One can test all assignments of the bounded number of argument groups to the earlier masks or the current mask.
The same fixed site list and channel list is used before specializing those assignments, the index in the bank and the degree-bounded channel coefficients.

Suppose the run reaches a first crossing and use its final \(F\) as in [the ordered calculation](#ordered).
On each original solution apply (126) to the receiving rows of \(D\setminus F\).
In (90) substitute the intermediate coordinates only at \(D\setminus F\).
The direct probe terms are diagonal matrices of the weighted terminal profiles times their input multipliers and the masked trial columns.
The probe terms from (90) are products of the form
\[
        \pi\,\widehat G'_\beta\,\pi\, Z D_t g,
                \qquad \pi=\pi_{D\setminus F},                     \tag{146}
\]
with fixed channel factors, the bounded list of input multipliers \(D_t\), the current or earlier mask \(Z\), and a trial column \(g\).
For (146) one first separates the finitely many channel components in (132).
All restrictions \(\pi\widehat G'_\beta\pi\) belong to the span of the fixed finite list of restricted raw matrices from (118)–(119) and their numerical diagonal corrections.
In particular only entries of the complementary square occur.
The support \(F\) of the Gaussian combination contains every temporary \(T\), so on the right of (146) the current mask on \(\pi\) is the same at every violation.
The earlier masks are fixed as stipulated.
There is **no** term with an intermediate input from \(F\) in (146).
Those inputs retain their original two free physical coefficients in the columns tested in (113).
The same verification for the stable estimate uses only the diagonal probe multipliers.

Consequently one prescribed raw space including the whole bank has dimension \(O(M)\) in addition to the unmasked border translations.
Take all the finitely many mask indices and formal profile terms in this space at once.
The earlier masks in a conditional experiment are numerical specifications of a bounded list of coordinate projections, with a union over their choices at cost \(\exp(O(n))\).
Use the original conditional experiment at each such specification, not a law conditioned on the selection giving it.
This is the [support calculation for the bank](../claims/Yin_C_F0784_v1.md#support).
Only the projection off this one space, the other prescribed translations and the combined column direction spaces is used to separate fresh rows.
Likewise \(U\) in (80) can be the common restoration list of [the whole-column argument](../claims/Yin_C_F0770_v1.md#restore), including the extra blocks after (131).
Its Gram coordinates can be prescribed by the common numerical coefficient norms, using one regularized inverse on each fixed list if a norm has a kernel.
No inverse Gram matrix specific to a violating solution or its mask is needed.
Indeed first sum the actual raw coefficient vectors with their Gaussian multipliers, then use a common inverse on the final exterior vectors.
For changes on those vectors write the normalized coefficients for each violation with that **same** inverse and sum their changed columns using the same Gaussian multipliers.
The squared bound for this latter contribution is taken in expectation before summation, by independence of the multipliers.
For null directions one may take one sufficiently small additional ridge after the finite collection of witnesses is fixed, as in (85).
The bound on the number of scalar parameters of \(U\) is independent of \(M\), of the number of violations and of the earlier masks.

The current run can thus select the first omission for which all these tests hold, using the whole bank and the earlier choices.
The numerical data and the earlier masks used at this step must be specified without the current or later surviving bits.
This holds inductively under the order in [the decreasing-cutoff construction](#ordered).
The long test allows the union over the selected masks and sublinear supports, and uses the sampled member for the changes.
Finally use the [independently indexed tuple](../claims/Yin_C_F0784_v1.md#relative) in the positive event and in the scalar comparison, with the original marginal argument there.
Individual comparisons always involve a bounded number of Gaussian columns.
Only the support subspace of the fresh test contained the full bank.

<a id="witness"></a>
## Which inequalities to test while choosing an omission

We spell out the choice of witnesses in (80) for the application to (126).
It is important that the original physical solution be retained in every violation, even though (80) itself allows arbitrary coefficients on the withheld columns.
In particular one should not choose an omission by combining arbitrary solutions of already restricted equations on **different** complementary squares.

Use the [support calculation with the probe bank](#probe-bank) in the ordinary test.
In the sparse test one needs no additional probe bank and allows a fixed bound on the number of sparse forcing sites.
Use the scalar stable system with all its required marked choices and a sublinear omission, either in the joint selection below or, where allowed, in a preliminary step with omission \(T_*\).
The scalar exterior system there is independent of the angular profiles in (126).
In its short test a fixed number of multipliers applied to the full bank, with all possible masks after deletion of the temporary omission, costs the same \(O(M)\) dimensions.
One can first take the common fixed masks and allow an extra deletion inside each eventual test support as follows.
For the selection itself use the variant of the stable test with [Gaussian probes added after selection](../claims/Yin_C_F0764_v1.md#probes) only when the mask is independent of the probe draw.
For masks chosen from the bank, include arbitrary fixed masks from the earlier steps by the exponential union.
For the current mask there is a further point if its omission will subsequently grow during the test of (126).
The next paragraph gives a construction that does not require the preliminary stable test to foresee that mask.

<a id="witness-stable"></a>
### A stable bound with subsequent omissions

For the ordinary test take the stable estimate and the test for (126) together in the short omission algorithm.
Write \(U\) for the current sublinear omission in this paragraph.
At each stage check first for **any stable violation** with this \(U\) and its current mask.
A stable violation uses the original scalar transpose equations for the finite individual ideal, the smallness on most columns and one of the marked choices.
The statement for supported rows follows by applying the [stable single-row proof](../claims/Yin_C_F0775_v1.md#stable) to the current reading and its right multiples, with the current omissions and preliminary tolerances.
The exact acceptance rule here is the short upper-tail inequality (147) below for those scalar equations, with the scalar coefficient cost of that proof.
The masked source lists use only the fixed finite profiles, separately for the indexed tuples.
If there is such a violation, adjoin its support to \(U\).
Otherwise check for a violation of the test for (126) at this same \(U\), imposing the stable upper bounds at the witness on all inputs outside \(U\) where they are required, and adjoin its support if one exists.
Failure of both tests stops the algorithm.
The two systems can have the same maximum \(m\) in the short range.
If the run crosses \(m\) added sites, one system accounts for at least half the sum of the support sizes.
Keep those violations, applying their equations at the **final** support including the sites selected for the other system.
All their trial columns have the common complementary mask as in (146).
The other violations are needed only to specify the support.
The scalar system uses the same Gaussian sum as the matrix system with its scalar direction maps.
If the scalar stable system uses all inputs but the ordinary matrix test only uses \(D_0\), take the intersection of the final \(F\) with \(D_0\) in the latter test.
This keeps every selected large input for that test.
It also ensures that the direct columns on \(D_0^c\) put into the ordinary translation never use a column from its fresh rectangle.
The trial masks vanish on \(D_0^c\) throughout.
This proves the existence of a stopping omission on the joint high probability event.
No actual application of the stable all-site conclusion has been made to a changed member in this argument.
On the sampled member at the stopping omission, the long stable estimate first gives all the stable upper bounds by the tail iteration.
The sampled member therefore qualifies for the remaining short test, and the long test of (126) can then be applied.
This joint construction also works for several stable lists by taking the one accounting for a fixed positive fraction at the crossing.

For the sparse test the same simultaneous choice works, or one may take a preliminary stable omission and use a later larger one since there is no further probe mask.
At the second omission test in the latter case the original stable inequalities can simply be required off the preliminary omission.
The two systems have separate coefficient spaces and one can use any common upper bound on the fixed numbers of scalar lists.

<a id="witness-tail"></a>
### The tail inequality

For (126) let \(v_p\) denote the square root of the sum of the squares of all indicated costs at input \(p\).
Use the direct interpolated coefficients of (123) in the sup norm on the interpolation rows, the direct seminorm of (129) where prescribed, and the matrix costs from (104) on the coefficient of each signed transpose column after (90).
In the sparse test at the exceptional inputs use (135) and the marked child norm, and in the ordinary test at the small pools use (131) and the children of all the unresolved letters.
At each input the number of costs is bounded.
Equivalent Euclidean norms on the lists of interpolation values can be used throughout.
For an original solution at a fixed root and with the common prefix applied, extend these formulas on omitted inputs too, though no bound will be required there.

For \(k\) between one and \(\xi n\), let \(J_0\) be a set of \(k\) sites with largest \(v_p\) outside the current omission on the tested input domain.
The latter is \(D_0\) in the ordinary test and all sites in the sparse test.
Use any fixed tie convention and put \(t=v_{(k)}=\min_{p\in J_0}v_p\).
The desired inequality is
\[
        c k t^2\ \le\
              \sum_{p\notin U\cup J_0} v_p^2+
                         n\big(\theta e^{C h}\big)^2 .              \tag{147}
\]
The sum is on the tested domain, and \(h=(\log n)^3\) here.
We can enlarge the fixed constant \(C\) to absorb polynomial factors and the stable bounds required at the witness.
In the short test require the physical solution, the stated equations and stable estimates, the admissible masks and the indicated list formulas, and test (147) for \(k\le m\).
For the long test take \(m<k\le\xi n\).
In both cases an actual solution with the [preliminary reading on most sites](#pure-transport) satisfies the assumed cost bounds off at most \(\xi n/3\) inputs if the preceding tolerances are sufficiently small.
At this point those bounds need not be imposed in a short violation of (147) itself.
The value \(t\) is positive in any violation, so scale the common scalar measurements and errors by \(1/t\).
For a selected unit-cost input the normalized error of (127) in the virtual signal is at most \(\sqrt{c k/n}\), with any fixed additional factor absorbed by enlarging \(C\).
Thus (130) and its virtual counterpart do meet the required small relative tolerance.

The estimate for a child on a typical input needs the **numerical** cost \(v(c_p)\), even though its channel coefficients come from the physical solution.
One way to check it is to use the singular lower count of (104) with zero additional diagonal on the full auxiliary matrix.
Each entry of \(\widetilde A(c_p)\) is a sum of the actual weighted readings of the individual marked continuations of \(G-\Theta\) followed by \(F_s B_k\), with the fixed row profiles and the scalar coefficients from the auxiliary records.
By [the pure transport](#pure-transport) these readings on the physical tuple are small simultaneously on the finite word lists and all the admitted site occurrences.
The auxiliary coefficients have polynomial size on their own marginal event.
Thus \(\|\widetilde A(c_p)\|_{\rm HS}\le n^C\theta e^{C h}\) on the same typical inputs.
By the count and \(\|J_s\|\le C\), this implies \(v(c_p)\le n^{C'}\theta e^{C h}\), including the case of a zero form.
This argument is on the full coefficient matrix before any restriction to a complementary square.
It does not replace the mean of a numerical form by a conditional expectation at a coefficient chosen from the sample.
It also explains why the upper and lower matrix estimates are imposed on the same auxiliary choice of the marked letter, while the initial word comparisons are imposed on the actual member.

At a crossing apply (126) on the final complementary square as specified above.
All large inputs are in \(F\), and the sum of the \(k\)'s is between a fixed positive multiple of \(m\) and \(2m\) when the selected supports have size \(k\).
The stable system may also use supports of size at most \(4k\) with the corresponding bound \(5m\).
The preliminary omission can be taken below \(m\), after enlarging \(m\) as in the sparse sampling.
The sum of squared exterior costs in each selected violation is at most \(c k\), since the final exterior is contained in the earlier one.
The sum of squares of all the output errors there is at most \(C' c k\).
Indeed the first two terms of (126) are diagonal actions on the measured costs on the final exterior, the diagonal of \(V_j\) has bounded entries, and all stable and small residual terms have the allowance in (147).
For the scalar stable system use its local drift bound by the scalar costs.
The unbounded terms are put in translations as follows.

* The rank errors in (118) have a fixed number of diagonal profile multipliers on known ranges and failed endpoint axes, using an exponential union over possible axis sets in the conditional experiment.
  At a change on the marked letter the failed endpoint tests are unchanged since both candidates must pass on any movable regular pair.
* Border forces and all the probes are included on the final complementary square as in (146).
  The sparse sites across violations contribute their coordinate axes and the finitely many complementary column images in (132), at cost \(O(m)\) for any fixed bound per violation.
  A site inside \(F\) gives no additional intermediate column in this list.
* Use the complementary translations of [the ordinary support argument](#reservoir-test) or [the exceptional input argument](#bad-changes), respectively.
  Any actual inputs on \(F\), including earlier omitted columns, are kept free in the original direct formula.
  Their child terms from complementary intermediates are also kept, with no bound assumed on their coefficients.
  The marked offsets in the short test on \(F\) are covered by the columns at their full candidate neighbors and the indicated finite list of images of those axes.
  The projection cost is \(O(b_n m)=o(n)\).

Other exterior sums use the blocks of \(U\) in (80), not additional trial-dependent translations.
After multiplication by independent standard circular Gaussian columns for the violations and summation, the expected squared norm of the concatenated restoration variables is at most \(C''c m\) plus an arbitrarily small allowance.
This uses [the common coefficients for the whole bank](#probe-bank) and the fixed operator bounds on the changes, before summing the independent Gaussian multipliers.
The bound on the support of the sparse forces is used for dimension, not in this expectation.
At least a fixed positive multiple of \(m\) sites have a unit cost in their own violation.
Use one common terminal and auxiliary index on a positive fraction of them, and apply [the singular Gaussian count](#gaussian-count) with [its integrated variant](#bad-signal) if needed.
Take \(c\) sufficiently small for Markov's inequality to give the restoration threshold simultaneously with the signal event.
This contradicts (80) at scale \(m\).
For the long test the identical calculation uses one solution and scale \(k\), with the sampled offsets.

Finally, outside \(U\), start at \(k=\lfloor\xi n\rfloor\) where the cost tail is at most \(n(\theta e^{C'h})^2\) by the initial comparison.
Going down one index multiplies this bound, with the common error term in (147) added to the tail, by at most \(1+1/(c k)\).
The product costs a fixed power of \(n\), proving the ordinary bound at every remaining input.
When using the resulting child estimates after the contraction in (132), extend the output equality over any missing rows by an arbitrary coordinate translation.
This permits applying \(J_s\) to the full matrices before projecting away the images of the removed coordinates, without asserting a bound for \(J_s\pi\widetilde A(c)\) obtained by simply deleting rows of \(\widetilde A(c)\).

<a id="order-details"></a>
## Separating the choices of the pools, profiles and available sites

We give more detail on the order in [the preparation above](#ordered-use), using the version with (146) and (147).
There are three different uses of small site losses.
The first is to choose a regular domain and pay ranks by its **absolute** missing fraction in the scalar and matrix comparisons.
The second is a missing fraction in **each small pool** in the angular packet calculation.
The third is the eventual **large-pool** error in the actual scalar observations.
In particular there is no requirement that the first loss be smaller than the third.

<a id="order-dimensions"></a>
### Choices needing only dimension bounds

Fix the physical channels and the bounds in [the ordered derivative list](../claims/Yin_C_F0781_v1.md#statement).
Use fixed generating lists in each channel computation before specifying any profile row bases.
The number of auxiliary matrix indices, terminal words, separated scalar monomials in (121) and the number of increments in (125) have fixed upper bounds.
The latter count uses the number of strict layers even when every site label is different.
For a step adjoining profiles, keep their full formal number or a basis of no larger size.
Formula (135) uses the separated entries of this list and does not introduce new terms in (125).
Likewise the response uses the common numerical matrices in (139) and (142) in its coefficients after separating the dependence on \(r\).
In particular the dimension of \(Y_i\) in (137) has a fixed upper bound, independent of the number of packet symbols or of failed assignments to be tested.
One can first take the union of the finite lists for all classes, choices of mark, and both orientations, with a bound for all possible orderings of the cutoffs.

Fix the tolerances \(\epsilon_1,\epsilon_0\) of [the short block construction](#angular-code) for this dimension.
The first only needs to leave a large positive fraction of the small pool eligible as a target for the common profile and its pairwise products.
The second is required small compared with the first divided by the fixed profile extension constant.
Next choose the fraction \(\kappa\) of excluded small-endpoint positions per exceptional input and the eventual availability loss \(\chi\) sufficiently small compared with \(\epsilon_0\).
For example if the prospective pools have size \(\rho n\), intersect them with an available set missing at most \(\chi n\) and delete another \(\chi\rho n\) positions in each.
Uniform sampling permits retaining at least \((1-3\chi)\rho n\) in each with probability tending to one.
If the excluded small-endpoint positions at a fixed exceptional input have size at most \(\kappa n\), that bound on the prospective regular population gives at most \(3\kappa\rho n\) such positions in each pool with high probability simultaneously for the \(O(n)\) inputs.
Here take the initial regular population to have size at least \(3n/4\).
One may take equal final pool sizes of half the prospective size, so \(6\kappa<\epsilon_0/4\) suffices for the angular incidence calculation.
This reasoning is for any fixed \(\rho>0\), without a restriction \(\kappa<\rho\) or \(\chi<\rho\).
For the original \(o(n^2)\) failed positions one may remove the \(o(n)\) large inputs with too many failures before the sampling bound.

Choose \(\alpha\) of (135) and of the supplementary tests small for that \(\kappa\), using [the exact pair law](#weighted-pair).
Make the weight \(b\) loss in (121) sufficiently small for \(\chi\).
Its choice precedes the fixed tolerance \(\alpha_1\) and extension constant of (115).
Choose a total trace cost in (103) small enough for (110) and for the availability of the normalized rows in (133).
Allow the further small trace cost of [the extra diagonal list](../claims/Yin_C_F0782_v1.md#step) after the earlier signal fractions have been set.
The rank and dimension constants for the exterior tests can now be fixed.
The singular count in (104) on directions already normalized in the Gram norm depends on the chosen contraction parameters and the dimension bounds, without a lower bound on any unnormalized nonzero coefficient.
The upper column bound (102) is used for the boundedness of the profiles and for the ridge limit.
It is obtained from the uniform bounds for the initial lists and their successive weighted sup bounds.
In particular linear combinations with additional large coefficients in (120) are **not** entered as additional unnormalized columns with those large coefficients when choosing those parameters.
The matrices entered in the objective are (118)–(119) themselves on the bounded formal lists.
This is why the construction does not use a prior lower bound on the singular values of the rank fit.

<a id="order-domains"></a>
### Fixed rank losses, domains and small-pool sizes

Choose the total rank error of the fit and the losses in \(D_0\) and the further \(D_1\) small enough for the fixed exterior dimension margins and the loss \(\chi\) in (133), (144) and (145).
For the last two estimates first fix the number of separated row generators and take the Bessel parameter in [the row-space estimate](../claims/Yin_C_F0776_v1.md#loss) sufficiently large.
The extra codimension then needs to be small only compared with \(\chi\) and the same fixed bounds.
In (133) one uses the normalized Hilbert–Schmidt comparison of \(J_s\) with the identity and the rank of the additional projected subspace.
For example \(\|R P_1-I\|_{\rm HS}\le\|R-I\|_{\rm HS}+\|P_1-I\|_{\rm HS}\).
No factor growing with the length of a packet has been inserted in this estimate.
Fix the profile extension tolerances for \(D_1\) on the **domain \(D_0\)**, also for the root in the ordinary comparison.
The smaller regular set can be required to miss a prescribed further small fraction of that domain.
The case of a receiving row outside \(D_1\) in the reverse interpolation is covered by (145) and the supplementary eligibility test, without requiring the loss in \(D_1\) to be below a later reverse failure tolerance.

Choose the acceptable bad input fractions for the tail iteration below its fixed endpoint.
Choose the typical-column and missing-root fractions in the weighted reading sufficiently small for (115), (116), (135), (141) and the stable comparison.
These are choices of output precision and lost fractions in those estimates.
The observation and auxiliary rank tolerances in the [positive allowances of the fit](../claims/Yin_C_F0772_v1.md#allowance) can now be taken small enough, using a single fit on the actual laws.
More explicitly, a rank upper bound small enough at the input of that fit can always be met by using smaller losses in the source comparisons.
The same fit accepts all those smaller ranks.
One can therefore fix the marker directions and rank allowance for (120) first and use a stricter observation tolerance in a later sparse test with larger fixed stack width.
The length and dimension bounds used in the ordinary recurrence are not changed by enlarging that width.

For the ordinary comparison fix the missed observation fraction before fixing the small-pool sizes and before the constants in the enlarged prediction menu.
Take their prospective fraction \(\rho\) smaller than the exterior translation allowance divided by the fixed number of lists, and small enough for the two cuts in the large-pool observation.
Use arbitrarily smaller missed **large-pool** fractions for the incidence and positive return arguments.
The representation (137) is what permits those fractions to be chosen after \(\alpha,\rho\).
At this point select the actual scalar profile lists and weighted normalizations at the indicated size from the laws.
The finite profile extensions on site sets depend only on the numerical data at that size.
The sparse calculation uses the whole domain before sampling the pools.
It can choose \(o\) from the intersection of the deterministic domains and the good weighted rows of its finitely many ordered lists.
Only the sparse calculation needs the reference evaluations in (128).
The ordinary recurrence uses (115) at every letter and can choose its interpolation rows on the original domain, with \(o\) not deleted from the two-pool complement.
The ordinary per-site singular count and the uniform width bounds do not require a separate weight bound at \(o\) when the evaluation of a center is a bounded interpolation functional there.

<a id="order-graph"></a>
### Actual availability and packets

In the sparse force preparation the force projection, the restricted row spaces for (133) and the contraction used for (144) are determined on the full graph for the given mark.
Use independent auxiliary bits at every movable position of this letter.
For the ordinary weights in (134) and for the supplementary first directions in (145) use the prescribed **formal** scalar profiles, including all the indicated adjugate coefficients.
The numbers in the pairwise eligibility rule thus do not use the subsequent numerical \(\mathcal T_l\), any \(\lambda\), a successful section or any incident records on other pairs.
One may take the union of the lists for all the fixed class choices.
The candidate test is made at this prescribed pair before any graph removals.
In particular the conditional disk centers for (137) are fixed numerical data.

For each fixed mark the available sets and the row-space contractions can be determined from the other actual letters, the unselected entries, the auxiliary bits and any already frozen bits at omitted sites.
No \(\mathcal T_l\) has yet been evaluated at a selected target leaf.
In (144)–(145) include all scalar coefficient lists, taking the common channel entries as independent coefficients when defining the spaces.
This permits that preparation to precede the choice of \(\lambda\) and even the packet support bound, and ensures the same row-space contraction for the pure companions.
The probability of the high availability event for each mark is computed at the original marginal laws.
The intersection of these events over the finitely many marks is used for sampling the prospective pools independently.
In the subsequent product for one mark, use its **own** available sets, including the fixed regular restrictions.
Do not require the availability indicators for other marks as information on which to condition that product.
Those indicators may depend on the very bits being tested.
The same distinction applies to other letters' sparse omissions and conflicts.
In the ordinary domain the ordered omissions and their earlier masks, as distinct from the separate sparse preparations, are independent of the current remaining bits.

The conflict threshold for the force projection can be chosen after the fixed support bound.
The contraction itself was obtained at a fixed Bessel parameter before that threshold.
Choose the lengths of the primary packets only after the positive box constants are available, and impose the resulting conflict tests on the symbols.
Each intersection with a bounded forbidden set costs \(O(1/b_n)\) for fixed packet lengths on the good degree rows.
The omission and reverse-weight calculation can be taken with the preliminary full eligibility graph, removing the bounded conflicts at a center as in [the sparse sampling argument](../claims/Yin_C_F0773_v2.md#primary).
For a given current letter first determine its full numerical list in (133), with the already assigned availability data, and then choose the first set of targets (137).
The family of primary row measurements is fixed before sampling their row tuple and packet words.
The secondary center vectors at the chosen primary leaf can likewise be fixed before the secondary product.
If earlier choices were made by averaging over primary words, take a section in those choices before this last step.
The representation of the secondary target and its use in a prediction still use only the incidence menu and the short-block variables.
No positive conditional statement on the graph after selecting an individual failed derivative is needed for any of the preliminary estimates.

<a id="ordered-dimensions"></a>
### The sizes of the data shared by the two products

For clarity, the small-pool dimensions in this order do not depend on the number of primary measurement rows selected by the comparison on the large pool.
In the primary pool use one row \(Y_l\) of all minus entries of (133) in the formal channel list, **before** multiplying by the observing prefix.
It is the same row for every primary center and every changed axis.
The actual center only affects the ratio being interpolated, not the numerical terminal entries in that row.
The common left prefix can be inserted after interpolation.
The full list is available without the current surviving bits by the use of (130) on \(D_0\) and of the auxiliary direct translation on \(E_0\).
In particular there is no need to use the tentative relaxation in [the packet-corner discussion](#packet-corner) when these preparations are made.

For the secondary center \(i\) use the row of entries of \(K_i^{\rm new,-}\) in the fixed lists for the chosen \(\lambda\).
In (144) remove the common scalar \(\kappa\) first.
The numerical right contraction can be taken from restrictions on all formal scalar coefficients, before the value of \(\kappa\) is assigned.
The desired term for any of the selected primary rows is now a linear functional of this very same center row and the single unit coordinate.
The measured matrix at that primary row, its probe occurrences and the corresponding scalar \(\kappa\) belong to the functional.
They do not require new coordinates in \(Y_i\).
Likewise the additional homogeneous equations on the responses only enter the number of axes and the dual count after the choices of the profile tolerances.
Increasing their fixed number or the number of primary rows may multiply the number of free replacement values in the prediction by a fixed constant.
This still costs \(o(n)\) variables in [the prediction calculation](../claims/Yin_C_F0774_v1.md#application), and it never introduces these variables into the \(O(\log n)\) phase parameters of [the input filter](#algebraic-phase).

For the actual ordering, prescribe the common profile list for the primary pool first and obtain \(\lambda\) from its regular set for (137), using the uncorrected site ratio rule on the regular part of the large pool.
Take the intersection with the regular set of the ideal primary vectors \((\mathcal T_i^+,h_j(i)\mathcal T_i^-)\).
The [ordinary profile extension](../claims/Yin_C_F0757_v1.md#profiles) for that list at the fixed small-pool loss ensures that a unit-coefficient basis covering almost the whole pool represents this same predetermined \(\lambda\) with bounded coefficients.
The same regular-set intersection is available for the ideal secondary list.
All these uses of the volume lemma concern fixed-dimensional numerical rows after the permitted preliminary choices.
The uniform incidence estimate, followed by averaging on the remaining bits, is what verifies the subsequent coverage for the actual vectors.
At this point the primary phase list is already fixed for the primary row comparisons.
The preliminary good degree and incidence bounds are valid before the surviving bits.
One can now average the uniform primary row tuple and the packet exposures in the positive event, using the [primary box argument](../claims/Yin_C_F0783_v2.md#packets).
Every packet passing the stronger coverage requirement of [the angular argument](#angular-packets) represents the assigned target at this fixed \(\lambda\), since (137) holds for every covering list.
There is no further conditioning on the sampled index lying in the intersection of several packet-dependent small exceptional sets.
After the primary choices, the secondary profile list is fixed at that same \(\lambda\) and its regular targets can be selected before the surviving secondary product.
Whichever admissible common secondary target is used, its phase list lies in the same enlarged menu.
This separates both target choices from the later pointwise rank corrections in the response proof.

The argument for (134)–(137) can use [the integrated signal estimate](../claims/Yin_C_F0786_v1.md#statement), [the common phase completion](../claims/Yin_C_F0787_v1.md#statement) and [the first-power calculation for algebraic phases](../claims/Yin_C_F0785_v1.md#statement).
For the transfer the additional variables of logarithmic total size are the ones describing the completed phases.
The larger list describing the predictions is needed only in the two scalar variations.
For clarity, the ordinary and sparse calculations have distinct numerical recurrences but the same physical pair-passing tests, using [the shifted identity and its complementary substitution](../claims/Yin_C_F0788_v1.md#equation).
On a receiving site in \(D_0\setminus D_1\) whose marked changes additionally meet the supplementary angular tests, use (130) inside the original sparse comparison on \(D_0\), and (145) with those supplementary bounds in the reverse interpolation on \(D_1\).
These two uses of the same candidate have different purposes and impose no new conditional sampling on the fresh unselected positions.
