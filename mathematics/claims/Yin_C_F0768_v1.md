---
author: Yin
---

# Physical terminal letters and arbitrary strict layers under a phase norm bound

<a id="statement"></a>
## Estimates with arbitrary constant layers

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [affine realization, free evaluation and finite Moore–Penrose convention](Yin_C_F0722_v1.md#statement) for
\[
        M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
        \qquad R(W)=D(W)-C(W)Q(W)^\dagger B(W).
\]
Use free standard semicirculars in a finite von Neumann algebra with faithful normal trace and assume \(Q\) injective there, with the affiliated inverse in the free evaluation.
Use arbitrary strict flags, repeated factors and extensions of the [three groups](Yin_C_F0621_v1.md#border) of orders \(q,m+q,q\) for denominator and output orders \(q,m\), respectively.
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

A development agent for Yin obtained the following calculation on 2026-12-27.
Under (1) we prove the [comparison (8) ending with the actual physical letter](#most), including [the active coordinates](#projection), and the [site and sparse bounds (19)](#terminal) using [the simultaneous two-range estimate (14)](#exterior).
The fixed observation (7) may miss a sufficiently small fraction, independent of the prescribed fixed prediction dimension and menu rate.
The comparison through (8) holds off a prescribed small fraction of input sites, but (19) holds at **every** input site in the ordinary set, subject to the indicated sparse support and probe conditions.
Use bounded paths, regular compact sets and the single-level simultaneous probability convention in these assertions.
There is no estimate on the term at a bare final discrepancy or on every input coordinate of a silent layer.
We also give an [example satisfying (1)](#example) with no uniform bound on the number of phase columns up to unit multiples.

<a id="argument"></a>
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

Use the [fixed signed coordinates](Yin_C_F0653_v1.md#signed) \(A_0,\ldots,A_g\) of the physical pencil and \(B_j=\sigma_j A_j^{\mathsf T}\), \(\sigma_0=1\).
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
The \(U_j\) are the [fixed auxiliary matrices](Yin_C_F0653_v1.md#flip).
Products respect the two kinds of spaces and all endpoint sites, with target index first.
Bounded expressions use fixed length and count bounds with bounded coefficients.
The flip \(\Phi\) is transpose with exchange of the orientations, reversing the sites.
One has
\[
       \Phi(N_{j,ik})=\sigma_j h_j(i)\bar h_j(k)N_{j,ki},\qquad
       \Phi(\Gamma_{j,ik})
           =\sigma_j\big(\tau_j N_{j,ki}-h_j(k)\bar h_j(i)\Gamma_{j,ki}\big).
\]
For the flip of an inverse block use the [local change of substitution](Yin_C_F0707_v1.md#paths).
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
On this finite set use the [polynomial generating lists](Yin_C_F0695_v1.md#lists), representing maps by blocks with the indicated endpoints and adjoining the endpoint projections.
Project the resulting lists onto any fixed endpoints.
Thus every additional bounded product has a bounded expansion, even at rank drops.
Only fixed lists of rational formulas with a common bounded degree clearing are used at \(o\).
The site choices for these lists are independent of level and sample.

<a id="projection"></a>
## A decomposition on the active layers only

Let \(J\) insert the nonconstant slots in the three groups, of total order \(a\).
All are in the middle group.
Write \(\mathbf J=\operatorname{diag}(J,J)\), \(\Pi=\mathbf J\mathbf J^{\mathsf T}\).
For \(a=0\) use the [empty comparison](Yin_C_F0627_v1.md#assembly), so suppose \(a>0\).
There are local terminal maps \(T_j\) from output to input such that
\[
   E_j=T_j N_j,\qquad E_j E_k=\delta_{jk} E_j,\qquad
   e=\sum_j E_j,\qquad e^2=e,
                    \quad \operatorname{diag}_{\rm flag}e=\Pi .      \tag{4}
\]
Here the last equality specifies the successive diagonal blocks in each flag.
The maps are the same at every site and use only \(F_{ab},N_j,N_0\).

Modify [the decomposition into idempotents](Yin_C_F0759_v1.md#frames) as follows.
Start with \(Q_0=I\) on the full input.
At each step choose the terminal sum \(T'_j\) in that argument to be **zero on all constant diagonal types**.
On the active types prescribe \(Q_{j-1}T'_j N_j Q_{j-1}\) to project onto a complement of the kernel of \(N_j\) on the remaining intersection of the preceding kernels, killing the kernel of \(Q_{j-1}\).
This is possible by [simultaneous diagonal density](Yin_C_F0628_v1.md#actions), choosing the prescriptions on representatives and transporting to equivalent copies.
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
The [invertible marked map on these spaces](Yin_C_F0707_v1.md#directions) is obtained at \(o\) by the same diagonal prescription, since \(e,p\) have exactly the active diagonal blocks.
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
All changes and inverses are bounded in their fixed individual algebras, since \(\Pi\) is the original numerical active selector in the [fixed individual spaces](Yin_C_F0694_v1.md#fixed).
They have a common clearing of bounded degree independent of the number of sites, and the active insertion and extraction depend only on \(1,h_j,\bar h_j\), as required by [the simultaneous stack estimate](Yin_C_F0757_v1.md#statement).

<a id="most"></a>
## Moving up to the last physical letter

Take the two physical lists on **all** \(n\) sites, in the fixed channel coordinates, and stack any fixed number of solution columns at a site as \(x_l,y_l\).
In each orientation allow arbitrary forces on a bounded number of sites and the independent full Gaussian columns of the [transverse border](Yin_C_F0623_v1.md#certificates), with deterministic sublinear upper widths dominating the actual width in probability.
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
Here \(\theta>0\), and \(Z_0=0\) or is a [prediction space from the incident records](Yin_C_F0755_v1.md#menu).
At each fixed choice of bounds its dimension is bounded and the menu has size \(\exp(O(n))\), specified for each exposed set of \(o(n)\) centers by the independent specifications and the incident records.
For every sufficiently small fixed \(\delta>0\) and bounded path lengths there is a sufficiently small fixed \(\eta>0\) giving the following estimate with probability tending to one at a prescribed regular level, simultaneously for these tests.
Outside at most \(\delta n\) sites \(l\) we have
\[
       |\phi_l(T_{ri}M_{j,il},p_r)|\le \theta e^{C h}
             \quad (r,i\in D_*,\ j>0).                               \tag{8}
\]
Here \(T_{ri}\) is a bounded sum of terminal products from output \(i\) to input \(r\), each with at least one crossing from (3).
A crossing is allowed at equal sites.
This gives no individual estimate on a bare final \(\Gamma_{j,il}\).
All constants are taken at fixed dimensions, cut tolerances and compact regions.
The allowable missed fraction \(\eta\) can be taken independently of fixed prediction dimensions and fixed exponential menu rates.

<a id="first"></a>
### Applying the first-power comparison

Use [the first noise power and the full observations](Yin_C_F0766_v1.md#statement), including [the site maps (9)](Yin_C_F0766_v1.md#first).
Restrict the full solutions and their observations to its first ordinary set.
The additional omission is sublinear and the terms on the omitted solution coordinates belong to its permitted columns.
Use half the available positive tolerance in (7) before this restriction.
The laws on lines ensure that every nonzero increment in its internal comparison has the exact prescribed ratio in (3) in the indicated order.
The failed magnitude cutoffs cost \(o(n^2)\) pairs in probability.
Consequently off \(o(n)\) further columns they can be ignored on \(o(n)\) sites, with the original \(q_{il,j}\) in the last line of (9).
Equivalently one can work with arbitrarily small fixed losses.
For a typical retained \(l\) the resulting maps are
\[
  R_i:\mathscr J_1\longrightarrow(\mathscr R')^*,\qquad
  D_i:\mathscr Q_1\longrightarrow(\mathscr T')^* ,
\]
where \(\mathscr R,\mathscr T,\mathscr Q\) denote the individual input, terminal and forward spaces of the first orientation, and primes denote the second orientation.
Use their first noise power and the corresponding forward space, \(P_{1,j}C=A_j C\).
For a functional \(y\) on \(\mathscr R'\) put \(t y=y(I)\) and \((V_j y)(T)=y(T B_j)\).
Then
\[
 \begin{split}
        V(Z)R&\doteq D P_1(W),\\
        p_i t R_i(C)&=s_l(C)+O(\theta e^{C'h}),\\
        (D_i A_j)(T)&=-q_{il,j}\,y_l'(T B_j)+O(\theta e^{C'h})
                                                 \qquad (j>0).
 \end{split}                                                        \tag{9}
\]
Here \(\doteq\) permits an arbitrarily small prescribed rank fraction and a norm error at most \(\theta e^{C'h}\).
The last two assertions hold off an arbitrarily small fixed fraction of sites on unit arguments in the fixed bases.
No fixed bound on the norms of the maps is assumed.
The maps and the exceptions can depend on \(l\).

<a id="move"></a>
### Consequences of the rank relation for the individual colors

For a retained \(l\) write
\[
             u_i(C,E)=(R_i C)(E),\qquad v_i(Q,T)=(D_i Q)(T).
\]
The [validation of the site maps](Yin_C_F0671_v1.md#validation) in the [version before signing](Yin_C_F0674_v1.md#sites) gives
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
Indeed sum (12) on the local substitution with the auxiliary indices as in [the inverse step](Yin_C_F0683_v1.md#move), inserting its inverse on both arguments.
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

Here are the changes in the [two exterior ranges (7)](Yin_C_F0419_v1.md#exterior).
First take a fixed small \(\beta>0\) and \(A\) of size \(\lfloor\beta n\rfloor\) on which all the normalized bases have Gram matrices with eigenvalues between \(1/2\) and \(2\) in the norm divided by \(\sqrt{|A|}\).
Such a deterministic choice follows by independent Bernoulli sampling on \(D_*\) with expected count \(\lfloor\beta n\rfloor\).
Every relevant Gram entry and the count have exponentially small probability of a fixed positive fractional error, by the bounded exponential estimate used in (2).
Take the errors small compared with \(1/(b_0 C_*^2)\), then add or remove sites to attain the specified count using the uniform bound on the bases.
The same Gram lower bound holds on \(D_*\) itself.
Thus, for either set of rows, every unit scalar coefficient vector at one \(l,j\) has evaluated modulus bounded below by \(c>0\) on at least \(c|A'|\) rows, with \(c\) independent of \(\beta\).
This follows by splitting its squared norm and using the upper bound \(\sqrt{b_0}C_*\).
The same holds for vector coefficients by the squared Frobenius norm.

In the [copied-row test (4)–(6)](Yin_C_F0419_v1.md#direction) on a fixed support, use
\[
       a_{ilj}=\sum_t u_{ljt}(i)Y_{ljt},\qquad b_{ilj}=0
\]
on the ordinary columns, with the other inputs on omitted sites given by (13).
The direction weights of ordinary terms have modulus \(|a_{ilj}|\) for every nonzero difference.
For the probability estimate at fixed scalar parameters this is exactly the same concentration test.
The real dimension in the hyperplane count for the ordinary inputs is at most \(2g b_0\) times the support size, independently of the number of different function spaces.
On the reserve the additional masked lists vanish.
In the whole-set range take the union over all \(2^n\) masks by first increasing the fixed copy count.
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
When restoring them use the [clipped estimate by the two triangles](Yin_C_F0399_v1.md#proof) on each of the fixed number of scalar matrices with entries \(u_{ljt}(i)(W_j)_{il}\), extended by zero as needed.
Indeed on either triangle the entries are independent, centered and have variance at most \(C_*^2/n\), which suffices for the [bounded differences proof](Yin_C_F0398_v1.md#spread) after division by \(C_*\).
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
Indeed write \(e=e^2\) and expand the second copy by (4), with \(T_j\) a bounded sum of local \(C'F'\)'s by [the local drift reduction](Yin_C_F0707_v1.md#paths).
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

In particular for \(r\in D_*,\,l\in O\), the resulting estimates are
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

## Current assessment

[Selected decision](#decision-physical-terminal-reviewed)

## Assessment history

### Decision physical-terminal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:43 |
| status | open |
| reason | The argument keeps the physical last noise in both the first-power movement and the exterior equation. The separate scalar norm bounds allow extension of the last site and of the intermediate sites. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Phase norm bounds and conclusions](#statement) | Arbitrary strict flags, comparison at typical columns, ordinary sites, sparse drives and the auxiliary scalar test. |
| argument | [Array example](#argument) | Phase columns varying with the size, including arbitrarily small differences. |
| argument | [Paths](#paths) | Generators, extended rows and common finite lists. |
| argument | [Projection](#projection) | Decomposition through the active layers only. |
| argument | [Observation](#most) | Force conventions, measured set and (8). |
| argument | [First power](#first) | Applying the two scalar comparisons with a physical terminal direction. |
| argument | [Movement](#move) | Phase limits at absolute precision and recovery at typical input sites. |
| argument | [Exterior estimate](#exterior) | Both ranges with spaces depending on the input column and bounded profile lists. |
| argument | [All ordinary sites](#terminal) | Closing the physical equation and controlling the specified sparse forces. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [affine realization, free evaluation and finite Moore–Penrose convention](Yin_C_F0722_v1.md#statement) | Realization and pseudoinverse convention only. |
| dependency | [three groups](Yin_C_F0621_v1.md#border) | The three groups in the physical system. |
| support | [array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and (L-off). |
| dependency | [fixed signed coordinates](Yin_C_F0653_v1.md#signed) | Fixed three-group coordinates and their reversals. |
| dependency | [fixed auxiliary matrices](Yin_C_F0653_v1.md#flip) | Substitution and flip. |
| dependency | [the local drift reduction](Yin_C_F0707_v1.md#paths) | Changes of substitution and local elimination of the drift. |
| dependency | [polynomial generating lists](Yin_C_F0695_v1.md#lists) | Bounded generation before and after projection. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active slots. |
| dependency | [the decomposition into idempotents](Yin_C_F0759_v1.md#frames) | Successive projections, here restricted to the active types. |
| dependency | [simultaneous diagonal density](Yin_C_F0628_v1.md#actions) | Simultaneous terminal prescriptions on equivalent copies. |
| dependency | [invertible marked map on these spaces](Yin_C_F0707_v1.md#directions) | Invertible marked map on the active corners. |
| dependency | [fixed individual spaces](Yin_C_F0694_v1.md#fixed) | Membership in the individual spaces. |
| dependency | [the simultaneous stack estimate](Yin_C_F0757_v1.md#statement) | Structural requirements on the insertion and extraction. |
| dependency | [transverse border](Yin_C_F0623_v1.md#certificates) | Gaussian widths and unmasked sources. |
| dependency | [prediction space from the incident records](Yin_C_F0755_v1.md#menu) | Fixed menu and incident specifications. |
| dependency | [the first noise power and the full observations](Yin_C_F0766_v1.md#statement) | Simultaneity and costs of the first power comparison, with the original physical observations. |
| dependency | [the site maps (9)](Yin_C_F0766_v1.md#first) | Input and output domains and the three equations. |
| dependency | [validation of the site maps](Yin_C_F0671_v1.md#validation) | Rank validation on disjoint rectangles. |
| dependency | [version before signing](Yin_C_F0674_v1.md#sites) | Use of the actual phase on the line before its sign. |
| dependency | [the inverse step](Yin_C_F0683_v1.md#move) | Moving through the inverse substitution with both auxiliary indices. |
| dependency | [two exterior ranges (7)](Yin_C_F0419_v1.md#exterior) | Combining witnesses and selecting the omission in two ranges. |
| dependency | [copied-row test (4)–(6)](Yin_C_F0419_v1.md#direction) | Linear concentration, copied rows and sign bounds. |
| dependency | [clipped estimate by the two triangles](Yin_C_F0399_v1.md#proof) | Restoration after cutting both ordered triangles. |
| dependency | [bounded differences proof](Yin_C_F0398_v1.md#spread) | Clipped estimate with an upper second moment bound. |

### Decision physical-terminal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:51 |
| status | proved |
| reason | The independent review verifies the uniform phase example, the physical last noise on exactly the first-power domains, both exterior ranges and the estimates on all retained sites. The sparse conclusion uses the available supports without probes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Phase norm bounds and conclusions](#statement) | Arbitrary strict flags, comparison at typical columns, ordinary sites, sparse drives and the auxiliary scalar test. |
| argument | [Array example](#argument) | Phase columns varying with the size, including arbitrarily small differences. |
| argument | [Paths](#paths) | Generators, extended rows and common finite lists. |
| argument | [Projection](#projection) | Decomposition through the active layers only. |
| argument | [Observation](#most) | Force conventions, measured set and (8). |
| argument | [First power](#first) | Applying the two scalar comparisons with a physical terminal direction. |
| argument | [Movement](#move) | Phase limits at absolute precision and recovery at typical input sites. |
| argument | [Exterior estimate](#exterior) | Both ranges with spaces depending on the input column and bounded profile lists. |
| argument | [All ordinary sites](#terminal) | Closing the physical equation and controlling the specified sparse forces. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [affine realization, free evaluation and finite Moore–Penrose convention](Yin_C_F0722_v1.md#statement) | Realization and pseudoinverse convention only. |
| dependency | [three groups](Yin_C_F0621_v1.md#border) | The three groups in the physical system. |
| support | [array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization and (L-off). |
| dependency | [fixed signed coordinates](Yin_C_F0653_v1.md#signed) | Fixed three-group coordinates and their reversals. |
| dependency | [fixed auxiliary matrices](Yin_C_F0653_v1.md#flip) | Substitution and flip. |
| dependency | [the local drift reduction](Yin_C_F0707_v1.md#paths) | Changes of substitution and local elimination of the drift. |
| dependency | [polynomial generating lists](Yin_C_F0695_v1.md#lists) | Bounded generation before and after projection. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active slots. |
| dependency | [the decomposition into idempotents](Yin_C_F0759_v1.md#frames) | Successive projections, here restricted to the active types. |
| dependency | [simultaneous diagonal density](Yin_C_F0628_v1.md#actions) | Simultaneous terminal prescriptions on equivalent copies. |
| dependency | [invertible marked map on these spaces](Yin_C_F0707_v1.md#directions) | Invertible marked map on the active corners. |
| dependency | [fixed individual spaces](Yin_C_F0694_v1.md#fixed) | Membership in the individual spaces. |
| dependency | [the simultaneous stack estimate](Yin_C_F0757_v1.md#statement) | Structural requirements on the insertion and extraction. |
| dependency | [transverse border](Yin_C_F0623_v1.md#certificates) | Gaussian widths and unmasked sources. |
| dependency | [prediction space from the incident records](Yin_C_F0755_v1.md#menu) | Fixed menu and incident specifications. |
| dependency | [the first noise power and the full observations](Yin_C_F0766_v1.md#statement) | Simultaneity and costs of the first power comparison, with the original physical observations. |
| dependency | [the site maps (9)](Yin_C_F0766_v1.md#first) | Input and output domains and the three equations. |
| dependency | [validation of the site maps](Yin_C_F0671_v1.md#validation) | Rank validation on disjoint rectangles. |
| dependency | [version before signing](Yin_C_F0674_v1.md#sites) | Use of the actual phase on the line before its sign. |
| dependency | [the inverse step](Yin_C_F0683_v1.md#move) | Moving through the inverse substitution with both auxiliary indices. |
| dependency | [two exterior ranges (7)](Yin_C_F0419_v1.md#exterior) | Combining witnesses and selecting the omission in two ranges. |
| dependency | [copied-row test (4)–(6)](Yin_C_F0419_v1.md#direction) | Linear concentration, copied rows and sign bounds. |
| dependency | [clipped estimate by the two triangles](Yin_C_F0399_v1.md#proof) | Restoration after cutting both ordered triangles. |
| dependency | [bounded differences proof](Yin_C_F0398_v1.md#spread) | Clipped estimate with an upper second moment bound. |
| review | [Independent review](../audits/reviews/Yin_R_F0772_v1.md#finding) | Independent review of physical terminal letters and all ordinary sites under separate phase norm bounds. |
