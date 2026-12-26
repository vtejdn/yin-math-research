---
author: Yin
---

# Exterior products and polynomial derivatives for repeated nonconstant types

<a id="statement"></a>
## Estimates with a common variation on the copies

In [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) retain [the assumptions, notation and equations (1)–(22)](Yin_C_F0647_v1.md#statement) for a marked letter outside the denominator for each type.
Use the pairwise separation condition on the nonconstant types and either (1) or [the weaker action test (6)](Yin_C_F0647_v1.md#support).
Allow all multiplicities.
In particular \(\mathcal B\) is the initial [projected inverse (3)](Yin_C_F0647_v1.md#probes) and (2) is weak Brown convergence almost surely under (L-off), (D-trunc) and arbitrary coupling, with the original normalized traces.
Use the same finite extension, regular regions, sheet conventions and level-independent projections, writing \(g=n/(\log n)^6\).
The conclusions are the [exterior derivative estimate (24)](#exterior), a second criterion (23) for (2), and the [polynomial derivative estimate (35)](#polynomials) including [the reversed endpoint](#dual).
The latter proof includes the assertions on all column subsets and the other insertions specified below.
All are estimates on the initial inverse with its own normalization.
They give no general bound here for a finite change of the inverse.
Use the same [fixed rank criterion](Yin_C_F0639_v1.md#statement) as in the [prescribed column proof](Yin_C_F0647_v1.md#frames) when applying (24) to (2).

<a id="exterior"></a>
## An alternative for repetitions using a determinant of row evaluations

The estimate (4) makes sense on prescribed vectors even when a basis from that list is very ill conditioned in the \(P_c\) norm.
There is a different test in which **all** the input directions are used before the primary cube.
For \(v\in\mathbb C^{m_c}\) write \(\mathcal T_c(v)=\mathcal B_{:,c}(v\otimes I)\), with vectorization \(T_c v\).
Consider the numbers
\[
        \delta_{ac}=
           \inf_{v\ne0}
                \frac{s_{m_a+1}^\downarrow(\mathcal T_c(v))}
                     {\|\mathcal T_c(v)\|_{\rm HS}} .                \tag{23}
\]
In particular (23) is independent of the overall size of any one column combination.
Under the separation and marking assumptions of [the statement](#statement), use for each type \(c\) either (5) or
\[
                 \min_{a\in\mathcal A}\delta_{ac}\ge e^{-o(n)}
\]
uniformly off area tending to zero almost surely on bounded disks and all sheets.
Then (2) holds.
This second choice allows the directions of the largest column combinations to depend arbitrarily on the marked data.
It requires their \((m_a+1)\)-st singular values to be comparable on the indicated logarithmic scale, also for every cancelling linear combination.

We prove a quantitative bound explaining which directions still cause difficulty.
Keep \(a,c\) fixed, put \(s_c=m_c\) and take a standard basis vector \(e_\mu\) of \(\mathscr F_a\) and a unit vector \(w'\) in the final physical output complement in \(\mathscr F_a\).
Write \(\mathcal B_{a\delta,c}\) for the row of blocks for copy \(\delta\) of \(a\).
For \(v\in\mathbb C^{s_c}\) set
\[
         \mathcal S(v)=
           \sum_{\delta=1}^{m_a}
              \mathcal B_{:,a}(e_\delta\otimes e_\mu)
                       (w')^*\mathcal B_{a\delta,c}(v\otimes I).
\]
Let \(S\) be its vectorization as a linear map on the multiplicity vectors, \(Q_c=T_c P_c^{-1}\) and \(\mathfrak d_c=\sqrt{\det(T_c^*T_c)}\).
Then \(Q_c\) is an isometry.
After a further level-independent enlargement of dimension \(o(n)\) we have
\[
       \|(I-Q_c Q_c^*) S P_c^{-1}\|
               +\big|\operatorname{Tr}(Q_c^* S P_c^{-1})\big|
                       \le e^{200g}                                  \tag{24}
\]
simultaneously for all the indicated \(\mu,w'\), with the same area and probability convention as (4).
No hypothesis on (5) or (23) is used for (24).
The same estimate holds simultaneously for **every nonempty subset of columns** of \(T_c\), with the corresponding columns of \(S\).
In that assertion recompute \(P_c,Q_c,\mathfrak d_c\) using the restricted \(T_c\).
More generally one may use any prescribed bounded list of fixed injective matrices on the right of both \(T_c,S\), with orthonormal columns and the same independence requirements as for the vectors of (4).

Indeed we will bound the first derivative of the top exterior product of the columns of \(T_c\) in the direction \(S\), relative to \(\mathfrak d_c\).
The component orthogonal to the column space and the trace of the component acting inside that space will have different roles.
For example when \(s_c=1\) these two components control the whole map.
For general \(s_c\), apply (24) to a unit \(v\) and put \(u'=P_c^{-1}Q_c^* S P_c^{-1}v\).
We have
\[
      \|\mathcal S(P_c^{-1}v)-\mathcal T_c(u')\|_{\rm HS}
                                  \le e^{200g}.
\]
The first matrix has rank at most \(m_a\), so by (23) the second has Hilbert–Schmidt norm at most \(e^{200g}/\delta_{ac}\) if \(\delta_{ac}>0\).
Consequently \(\|S P_c^{-1}\|\le 2e^{200g}/\delta_{ac}\).
The latter bound implies
\[
             \|(P_a\otimes I)Z_{ac}(P_c^{-1}\otimes I)\|
                                  \le e^{210g}/\delta_{ac}.          \tag{25}
\]
To see this take a unit vector \(x\) on the single-copy input complement of \(c\), and set
\[
                b_\delta=(w')^*\mathcal B_{a\delta,c}
                                      (P_c^{-1} v\otimes x).
\]
Then \(\mathcal B_{:,a}(b\otimes e_\mu)=\mathcal S(P_c^{-1}v)x\).
Summing the squared bounds for all \(\mu\) bounds \(\|P_a b\|^2\) by \(4\dim(\mathscr F_a)e^{400g}/\delta_{ac}^2\).
Take orthonormal coordinates in the two final complements and the multiplicity input, and absorb the polynomial factors from summation.
This proves (25).
Using it for the indicated columns and (4) with (5) for any others gives (2) by the same similarity and fixed cutoff.

<a id="argument"></a>
<a id="determinant"></a>
### A single variation for all the rows in a minor

We prove (24).
For this proof let \(J_c'\) denote an inclusion of any nonempty subset of the \(m_c\) coordinates, or one of the indicated prescribed isometries, and take \(s_c\) equal to its number of columns.
Use \(T_c J_c',S J_c'\) in place of \(T_c,S\), including in the definitions of \(P_c,Q_c,\mathfrak d_c\) in this proof only.
Every occurrence of an input \(e_\gamma\) of type \(c\) in a physical probe in this proof denotes \(J_c'e_\gamma\), where \(1\le\gamma\le s_c\).
All the selected column maps are injective by (3), with no lower bound on their singular values required.
The coefficients of \(J_c'\) are fixed throughout the two marked cuts.
These are the only changes for smaller exterior orders.
Use \(s_c\) independent right probes \(f_l^0\in\mathscr F_c\) and \(s_c\) independent left probes \(g_l^0\in\mathscr F\) in one test, \(1\le l\le s_c\).
Write \(\omega\) for the tuple of these right probes and the conjugates of the left probes.
Use
\[
      f_{l\gamma}=JI P_Y(e_\gamma\otimes f_l^0),\qquad
      g_l=(g_l^0)^*P_X^* I^*J^*,\qquad
      N_{l\gamma}=g_l G f_{l\gamma}\quad(1\le\gamma\le s_c).
\]
Thus \(N\) is obtained from \(T_c\) by \(s_c\) linear row evaluations.
They use independent rank-one tests on the physical matrices.
The determinant of \(N\) is a polynomial in these probe variables, even at rank drops of \(N\).

Use the first and second axes at several sites as in [the mixed calculation](Yin_C_F0647_v1.md#mixed).
For the mixed derivative lemma replace its two Boolean polynomials \(F,P\) by
\[
                 F^{s_c},\qquad F^{s_c}\det N(X,Y)
                         =\det\big(F N(X,Y)\big),                    \tag{26}
\]
where \(F\) is still the determinant divided by the base determinant and \(N(X,Y)\) uses the incremented inverse.
Each entry of \(F N(X,Y)\) is a normalized cofactor polynomial.
Use bounds \(M_0,M_1\) for these **two** polynomials of (26), respectively.
We explain the precise changes giving the mixed estimate in this setting.

In [the first Boolean calculation](Yin_C_F0636_v1.md#argument) take all the small matrices \(V G U\) there for the indicated pairs \(g_l,f_{l\gamma}\), and use their direct list as the variables of the two polynomials.
The degree is bounded by \(s_c(2dH_*+1)\) in this list by expanding the determinant.
The same square-free quadratic parts and the bounded list of linear forms of the difference work after concatenation.
Require all the common equations (3) of that calculation for all these pairs.
Thus (4) there holds for (26) with a number of second conditions and deletions bounded in terms of \(d,H_*,s_c,p\), independently of \(b_0\).
For [the second Boolean application](Yin_C_F0636_v1.md#weights), the entries of the differentiated small matrices remain affine in the first variables, with a fixed number of linear parts for each second direction.
The other square-free quadratic parts do not depend on the second direction.
Thus the common subspace and deletion count in (6) there depend only on \(d,H_*,s_c\), and its Gaussian selection and [actual-column replacement](Yin_C_F0636_v1.md#choices) apply to the two scalar polynomials (26).
Adjoin the first equations (1) there for every pair.
As a result, with a bounded list of polynomial choices, the first directions have
\[
               \partial_X F=0,\qquad
               \partial_X N_{l\gamma}=0
\]
at zero, entry by entry.
The resulting directional bounds are
\[
  \begin{split}
       |\partial_Y\det N| &\le C\|Y\|\big(M_1+|\det N|M_0\big),\\
       |\partial_X\partial_Y\det N|
                       &\le C\|X\|\|Y\|\big(M_1+|\det N|M_0\big).
  \end{split}
\]
This follows by the product rule using \(F(0,0)=1\) and the two vanishing first derivatives.
All required first counts are fixed before choosing \(p\), then the second counts before choosing \(b_0\).
The fixed powers and products in (26) preserve the polynomial expression degree \(O(n)\) after clearing denominators.

Use the common kernel (13) with the equations for all \(\delta_{l\gamma}=R_h G_s f_{l\gamma}\) on the right and all \(\gamma_l=g_l G_s E_h\) on the left.
In both derivatives of \(\det N\) just used one sums the corresponding derivatives of \(N_{l\gamma}\) with coefficients \((\operatorname{adj}N)_{\gamma l}\).
Indeed every term differentiating two different entries has a factor \(\partial_X N_{l\gamma}=0\).
Apply [the exact cancellation](Yin_C_F0636_v1.md#cancellation) in that sum, before taking the absolute value.
With the same prescription at the alternative as for (15), the resulting left side for site \(h_j\) is
\[
      \left|\sum_{i'} d_{i i'}
         \sum_{l,\gamma}(\operatorname{adj}N)_{\gamma l}
         (y_{l,h_j} A C_a)\, D_a A\pi_{i'}G_s
                        (\xi_0 f_{l\gamma}-\beta_X\delta_{l\gamma})\right|,
                                                                         \tag{27}
\]
where the outer sum runs over the changed leaves \(i'\) at the secondary center \(i\), and \(y_{l,h_j}=g_l G_s I_{h_j}\).
The bound is \(C\|Y\|\|\xi\|(M_1+|\det N|M_0)\), with \(Y\) the prescribed direction.
In fact one takes minus \(\xi_0\) times the first derivative in \(Y\) and subtracts the mixed derivative, so the two costs add with factors \(|\xi_0|\) and \(\|X\|\).
All adjugates in this formula use the initial member \(s\) at zero axes.
Bounding individual derivatives by a norm of \(N\) before summing would lose the determinant normalization.

<a id="volume"></a>
### The cofactor height and the common primary sites

Use [the matrices of (9)](Yin_C_F0647_v1.md#pivots) with \(s_c\) left probes in place of \(u\) and on the right concatenate the rows for the \(s_c^2\) columns \(G f_{l\gamma}\) before the site choice.
The extra rows of \(S_b^+\) use the same concatenation.
On the left include also the rows
\[
                  \big((g_l^0)^*\mathcal B_{:,b}
                                      (I_{m_b}\otimes e_\mu)\big)_l
                   \qquad(e_\mu\text{ a coordinate in }\mathscr F_b)
                                                                         \tag{28}
\]
concatenated over \(l\) in \(\widetilde S_b^-\).
The scalar recovery proving (10) still holds.
On the right use the trace with the coefficients of the single row on all \(s_c^2\) solutions, and on the left use the same \(P_Y\) applied to the recovered rows for the concatenated functional.
Take \(H_*=s_c^2\max_b m_b\), which bounds both widths.
This time we need only the two augmented matrices \(\widetilde S_b^\pm\) in the minor comparison.
We do not ask for (11).
At \(z_*\) use (10) for the corresponding columns and impose the maximal minor deficits on these augmented matrices.
The [submean and selection proof](Yin_C_F0647_v1.md#sampling) then gives, off relative area \(O(w/g)\), the bounded-cost representations by the selected rows on each side.
Thus (14) holds for the entire expanded kernel.
Indeed the common coefficients of a row in \(\widetilde S_b^+\) give \(M x_i=\sum_j W_j A x_{h_j}\) simultaneously for every \(x_i=\pi_i G_s f_{l\gamma}\).
The left equations were already simultaneous.

Use the logarithmic heights
\[
        v_0=\log\sup_{8D}|\Delta^{s_c}|,\qquad
        v_1=\log\sup_{8D}
                       \|\textstyle\bigwedge^{s_c}(\Delta T_c)\|_\infty,
                         \qquad t=v_1-v_0 ,
\]
where the maximum is over all full minors.
Impose the same two deficits at \(z_*\).
The minors are determinants of \(s_c\) rows of \(\Delta T_c\), each entry a cofactor for fixed physical coordinates.
The primary degree is at most \(2dH_* s_c\), so use [the primary cube construction](Yin_C_F0647_v1.md#cubes) with that degree and the new fixed widths.
In particular the designation count uses only the two concatenated tests for each type at each previous corner.
The grouping uses the maximum over the full minors.
No choice of a multiplicity basis occurs in this maximum.
The second polynomial in (26) at any corner is bounded by the maximum of these minors divided by the modulus of \(\Delta_s^{s_c}\), times a polynomial in \(n\), by expansion in the row evaluations and the probe norm bounds.
Therefore (17) holds as an upper bound for (26) on the good portion of the disk, and there \(e^t\le e^{2g} \mathfrak d_c\) by Cauchy–Binet.

Use [the secondary argument](Yin_C_F0647_v1.md#secondary) with (27), for each of the \(H_*\) sites \(h_j\).
In detail, in the column \(Y_{i'}\) use the functional of \(\xi\) in the inner sum of (27).
Its denominator divides \(\Delta^{s_c+2}\), since the adjugate contributes \(s_c-1\) powers.
The common kernels have the required fixed choices by (26), and (14) supplies the row test.
At each positive alternative the \(Y\) prescription costs at most \(e^{g/100}\).
Hence (27) gives the bound \(e^{t+7g}\) as before.
After the two replacements and subtraction the bound is \(e^{t+9g}\), and applying the prescribed-coordinate result on the disk yields (16) with the new leaf scalar
\[
      \sum_{l,\gamma}
                (\operatorname{adj}N)_{\gamma l}
               (y_{l,h_j} A C_a)\, D_a A\pi_{i'}G f_{l\gamma} .       \tag{29}
\]
Here (16) means the distance to the selected space, with \(\mathfrak d_c\) in place of \(\|T_c v\|\) in its last bound.
Keep the union of the lists and the intersection of retained points for these fixed \(H_*\) sites.
At these points also require each row (28) for \(b=a\) to be a combination of the \(H_*\) selected rows \(s^-_{a,h_j}\) with cost at most \(e^{g/100}\).
The latter is the minor comparison above.
All these properties are included when defining failure on a disk, allowing any one fixed list of \(H_*\) sites on the disk.
The proof applies because the primary construction fixes the sites before testing the secondary product.
This gives the same \(n^{-6}\) probability bound with goodness at each specified point and the actual member tests.
With \(k_n\) independent tests \(\omega_j\), the same integration therefore gives at least half the tests successful at each retained point and the same disk, family and exceptional dimension exponents.

<a id="weights"></a>
### An estimate uniform in the coefficients of a tested column

At a fixed level write \(F_\omega=(f_l^0)_{l=1}^{s_c}\) as a single column.
For an arbitrary coefficient tuple \(\Theta=(\Theta_{l\gamma\delta})\) of dimension \(t_0=s_c^2m_a\), define operators on \(F'=(f_l')_l\) by
\[
 \begin{split}
 L_\Theta F'
   &=\left(\sum_{l,\gamma,\delta}\Theta_{l\gamma\delta}
          e_\delta^{\mathsf T}D_a A\pi_{i'} G J I P_Y
                               (e_\gamma\otimes f_l')\right)_{i'\in O_1},\\
 Y_\Theta F'
   &=\sum_{l,\gamma,\delta}\Theta_{l\gamma\delta}\,
                     \mathcal B_{a\delta,c}(e_\gamma\otimes f_l').
 \end{split}
\]
For each successful test and site \(h_j\), (29) divided by \(\mathfrak d_c\) has exactly the first form evaluated at \(F_\omega\) with coefficients
\[
       \Theta_{l\gamma\delta}=
           \mathfrak d_c^{-1}(\operatorname{adj}N)_{\gamma l}
                            (y_{l,h_j} A C_a)_\delta .
\]
It gives \(\|\pi_{(V')^\perp}\pi_{J'} L_\Theta F_\omega\|\le e^{22g}\) for the corresponding pair.

The [estimate (18)](Yin_C_F0647_v1.md#transfer) for this operator still holds **uniformly** over \(\Theta\).
Use [the simultaneous rational filter estimate](Yin_C_F0639_v1.md#transfer) at threshold \(e^{40g}\) with one Gaussian vector, \(2t_0\) real parameters and index \(h_n\).
The probability bound \(\exp((8t_0-h_n/2)g)\) absorbs the choices of tests and the \(\exp(C n\log n)\) individual menu pairs.
It is crucial that these pairs remain in the discrete family, even though \(\Theta\) can be selected using both probe lists.
In [the forcing proof of (19)](Yin_C_F0647_v1.md#forcing) use the same \(m_a\) copies with the column in copy \(\delta\) obtained by summing \(G J I P_Y(e_\gamma\otimes f_l')\) with weights \(\Theta_{l\gamma\delta}\).
The same fixed row sees \(L_\Theta F'\) in the last quotient and recovers \(Y_\Theta F'\) after projection.
Equation (20) has a sitewise forcing map on the \(s_c p_c\) input channels with arbitrary coefficients.
The sparse input proof bounds its columns by \(e^{42g}\) using (18), giving (19) without changing the exponents or allowing any tested columns in its spaces.

Define the following coefficients for **every** tuple of probes, including those outside the success event.
\[
    \Theta^\mu_{l\gamma\delta}(\omega)=
           \mathfrak d_c^{-1}(\operatorname{adj}N)_{\gamma l}
                 \big((g_l^0)^*\mathcal B_{:,a}
                                          (e_\delta\otimes e_\mu)\big).
                                                                         \tag{30}
\]
For successful test \(j\) use \(E_j\) equal to the sum of the spaces for the \(H_*\) pairs just obtained.
By expressing (28) as a combination of (12) simultaneously over \(l\), the estimates (18) and (19) give for every \(\mu\)
\[
      s_{1+H_* h_n}^\downarrow
         (P_{E_j}^\perp Y_{\Theta^\mu(\omega_j)})\le e^{110g},
           \qquad
       \|P_{E_j}^\perp Y_{\Theta^\mu(\omega_j)} F_{\omega_j}\|
                                                 \le e^{110g}.        \tag{31}
\]
Indeed (30) is then the same combination of the \(H_*\) tested coefficient tuples, at cost at most \(e^{g/100}\).
Intersect their small singular subspaces and use the tested bounds exactly as in (22).
The number of possible individual \(E_j\)'s is still \(\exp(O(n\log n))\).
Let \(E_*\) be the sum over the selected lists, with the dimension estimate (21).

<a id="interpolation"></a>
### Recovering all coefficients after the projection

The right vectors in (31) also enter the adjugate.
To recover an operator bound we use the following elementary fact about the independent tests \(\omega_j\).
For any list of at most \(\exp(C n\log n)\) fixed vector polynomials in the \(O(n)\) scalar coordinates of \(\omega\), assume each is homogeneous of a fixed positive degree \(d_1\) and of degree at most one in each scalar coordinate.
Allow the coefficient span of each polynomial to have dimension at most \(C h_n\).
The list must be fixed before the probes, with no bound on the sizes of its coefficients.
Except with probability \(O(n^{-20})\), simultaneously for every polynomial on the list and every subset of at least \(k_n/2\) tests, every coefficient vector is a linear combination of the polynomial values on the subset, with sum of absolute coefficients at most \(e^{2g}\).

To prove the fact, choose a maximum-volume basis of the coefficient vectors, omitting a zero polynomial.
In its coordinates the coefficients have entries bounded by one and include all coordinate vectors of this span, of dimension \(r\le C h_n\).
For each fixed unit row in these coordinates, the scalar polynomial obtained by applying that row has a monomial of coefficient modulus at least \(r^{-1/2}\).
The probability of modulus at most \(2e^{-g}\) on one test is at most \(e^{-g/d_1}\) for large \(n\).
Indeed, for a monomial of coefficient modulus \(b>0\), divide by its coefficient and use threshold \(t'=2e^{-g}/b\).
A normalized square-free monomial of highest degree \(d_1\) gives the bound \(d_1 n(t')^{2/d_1}\).
For one variable of the monomial condition on the others.
If the coefficient of this variable has modulus at least \((t')^{(d_1-1)/d_1}\), use the complex Gaussian density bound on a disk.
Otherwise apply induction to that coefficient, which has a monomial of degree \(d_1-1\) with coefficient one.
For \(d_1=1\) the coefficient is constant one.
This proves the bound, also with conjugate Gaussian coordinates on the left since the two groups are independent.

On the event that the probe norms are at most \(n\), each vector of polynomial values in these coordinates has norm bounded by a fixed polynomial in \(n\).
Take a mesh \(e^{-2g}\) of the unit rows of size at most \((1+2e^{2g})^{2r}\).
By the one-test estimate and independence, the probability of missing the threshold for a fixed subset and mesh row is at most \(e^{-k_n g/(2d_1)}\).
This absorbs the meshes, \(2^{k_n}\) subsets and the entire list because \(h_n=o(k_n)\) and \(k_n g/(n\log n)\to\infty\).
Outside the stated exceptional probability every unit row therefore sees some value above \(e^{-g}\) on each subset.
The matrix of these value columns has a right inverse of norm at most \(e^g\).
Represent each coefficient using it and use \(\sqrt{k_n r}e^g\le e^{2g}\).
This proves the fact.

Apply this first to \(\Theta^\mu(\omega)\) in (30), for each \(\mu\).
These polynomials are of degree \(2s_c-1\), linear in the left variables of each row and missing the right variables of row \(l\) in component \(l\).
The latter property follows by deleting row \(l\) in the adjugate.
The coefficient space has dimension at most \(t_0\).
For a fixed \(\mu\), choose a maximum-volume basis among the values for the successful tests, and take \(E_\circ\) to be the sum of the corresponding \(E_j\)'s.
There are at most \(t_0\) such spaces.
Every coefficient \(\vartheta\) of (30) is a combination of the selected values with sum of absolute coefficients at most \(t_0 e^{2g}\), by the preceding fact and column replacement.
Thus (31) and addition of the rank approximations give
\[
        s_{1+t_0 H_* h_n}^\downarrow
                      (P_{E_\circ}^\perp Y_{\vartheta})\le e^{115g}
                 \qquad(\text{all coefficients }\vartheta).         \tag{32}
\]
The all-zero case needs no spaces or estimates.

For **every possible** such \(E_\circ\) fix a space \(L'\) of dimension at most \(t_0^2 H_* h_n\) as follows.
Take a maximum-volume basis of the coefficient vectors in (30), before testing, and use the span of the first \(t_0 H_* h_n\) left singular vectors with nonzero singular values of \(P_{E_\circ}^\perp Y_{\vartheta}\) for these basis vectors.
Use any fixed measurable tie choices.
The number of possible \(E_\circ,L'\) is at most \(\exp(C'n\log n)\) because \(t_0\) is fixed.
For the actual \(E_\circ\) satisfying (32) we have
\[
         \|(I-\pi_{L'})P_{E_\circ}^\perp Y_{\vartheta}\|\le e^{116g}
                         \qquad(\text{all coefficients }\vartheta)
\]
by column replacement for this second basis.

Now apply the elementary fact to
\[
         \Phi(\omega)=
            \pi_{L'}P_{E_\circ}^\perp
                              Y_{\Theta^\mu(\omega)} F_\omega
\]
for all these possible spaces, including all \(\mu\).
This is a fixed list before the probes.
Each polynomial is homogeneous of degree \(2s_c\), linear separately in each of the \(2s_c\) groups of probes.
Indeed the multiplication by \(F_\omega\) uses the right variables of row \(l\) precisely on the coefficients missing that group.
The coefficient span is inside \(L'\).
For the actual choice, the polynomial with \(I-\pi_{L'}\) in place of \(\pi_{L'}\) has every coefficient bounded by \(e^{117g}\), using the preceding operator bound.
Its values at the probes are bounded by \(e^{118g}\), since the degree is fixed and probe norms are polynomial.
The actual \(E_\circ\) lies in \(E_*\).
Thus (31) implies
\[
                    \|P_{E_*}^\perp\Phi(\omega_j)\|\le e^{120g}
\]
for every successful test.
The representation of its coefficients on those tests now gives, on adding back the complementary polynomial, a bound \(e^{125g}\) for every coefficient of
\[
                    P_{E_*}^\perp Y_{\Theta^\mu(\omega)} F_\omega .    \tag{33}
\]
In this argument neither \(E_*\) nor the successful subset was fixed before drawing the probes.
The exceptional probabilities used for (31)–(33) are summable after integration and Markov as in [the assembly](Yin_C_F0647_v1.md#assembly).
The argument uses no extra exceptional dimensions beyond the selected lists of (21).

<a id="extraction"></a>
### Which derivative the coefficients represent

Take the final enlargement \(E\) as in that assembly.
Pair (33) against \(w'\) in the remaining physical complement.
Since each monomial uses every group precisely once, the coefficients are obtained by taking a single coordinate vector in each probe group.
Such a choice gives \(s_c\) rows of \(T_c\), permitting repetitions.
For each \(l,\gamma\), the evaluation of \(\mathcal S(e_\gamma)\) on these two probes in row \(l\) is
\[
   \sum_{\delta=1}^{m_a}
     \big((g_l^0)^*\mathcal B_{:,a}(e_\delta\otimes e_\mu)\big)
               (w')^*\mathcal B_{a\delta,c}(e_\gamma\otimes f_l^0).
\]
By (30) the corresponding coefficient in the paired polynomial is precisely the derivative at zero of the determinant of these rows of \(T_c+t' S\), divided by \(\mathfrak d_c\).
This proves a bound \(e^{125g}\) on each coefficient of the derivative of the top exterior product divided by \(\mathfrak d_c\), in the orthonormal exterior basis.
There are polynomially many such coefficients, so its Euclidean norm is at most \(e^{130g}\).
Right multiplication by \(P_c^{-1}\) accounts for exactly the factor \(\mathfrak d_c^{-1}\).
In the derivative at the isometry \(Q_c\), the component along the original unit exterior vector is \(\operatorname{Tr}(Q_c^* S P_c^{-1})\).
The components replacing one column by a vector orthogonal to the range of \(Q_c\) are mutually orthogonal for distinct replaced columns, by their inner product determinants.
Their squared norms therefore sum to \(\|(I-Q_c Q_c^*) S P_c^{-1}\|_{\rm HS}^2\).
This proves (24) for the indicated columns at every exterior order.
The total number of tests of subsets is fixed, at most \(\sum_c(2^{m_c}-1)|\mathcal A|\).
For these and any additional bounded lists, sum the output spaces with the common dimension fractions proportionately decreased and take the union of the area exceptions.
The tests hold simultaneously because the only further condition on \(w'\) is membership in the remaining physical complement.
This proves the additional convergence criterion.

<a id="moving"></a>
### A line depending on the level that escapes every fixed finite list

The singular value test (23) can hold where **no** list in (5) works for the given flag.
Here is an example in which the large direction varies over the area being tested.
Take \(A_0'=W_3\) a normalized GUE and write \(D_n'=\exp(n^2)\).
Use the fixed realization
\[
        Q=\begin{pmatrix}W_1&W_2\\0&W_1\end{pmatrix},\qquad
        B=\begin{pmatrix}I&-A_0'\\0&0\end{pmatrix},\qquad
        C=\begin{pmatrix}0&-A_0'\\0&-I\end{pmatrix},\qquad
        D_{\rm out}=I_2\otimes A_0'.
\]
The two other letters are independent of each other and of \(W_3\).
On the complement of the first \(k=\lfloor\sqrt n\rfloor\) axes \(S_0\) take each of them to be GUE at normalization \(1/\sqrt n\).
On \(S_0\) take diagonals zero for the first letter and \(1/D_n'\) for the second.
Take each strict upper meeting \(S_0\) zero except with probability \(n^{-6}\), when it is a fair sign times \(n^{5/2}\), all choices independent.
These are the [same allowed exceptional entries](Yin_C_F0627_v1.md#repetition), with summable probability of any nonzero exceptional strict upper.
Both (L-off) and (D-trunc) hold.
The free denominator is injective and its affiliated inverse is upper triangular, so the free output is \(I_2\otimes s_3\).

Almost surely eventually \(K=S_0\oplus0\), \(L_0=0\oplus S_0\) and the lower left block of \(Q^\dagger\) is \(D_n'\pi_{S_0}\).
This follows by inverting on \(S_0^\perp\) and using the single nonzero off-diagonal block \(I/D_n'\) on \(S_0\).
Consequently
\[
          R=I_2\otimes A_0'+
                    D_n'\binom{A_0'}{I}\pi_{S_0}(I,-A_0').
\]
Indeed conjugating by the channel matrix with columns \(\binom{I}{0},\binom{A_0'}{I}\) gives a lower triangular matrix with both diagonal blocks \(A_0'\), which also verifies (2) directly.
We use this example to distinguish the two hypotheses of our estimates.

Order the middle channels as denominator one, output one, output two, denominator two.
The numerator becomes
\[
        \begin{pmatrix}
             W_1&I&-A_0'&W_2\\
             0&A_0'-z&0&-A_0'\\
             0&0&A_0'-z&-I\\
             0&0&0&W_1
        \end{pmatrix}.
\]
The sole nonconstant type is the marked scalar pencil \(W_3-z\) with multiplicity two, satisfying separation and (1).
Substitute \(W_1=1,W_2=W_3=0\).
As in [the rotating example](Yin_C_F0647_v1.md#spike), the coefficient of \(W_3\) multiplied on the two sides of the inverse substitution gives \(-1/z\) times itself.
For the middle calculation, that coefficient sends \((y_1,x_1,x_2,y_2)\) to \((-x_2,x_1-y_2,x_2,0)\).
Applying the inverse substitution next gives middle output coordinates \((-(x_1-y_2)/z,-x_2/z)\) and last denominator coordinate zero.
This proves the identity there, and the same identity holds for the whole three-block system by triangularity.
Thus multiplying the normalized input and output generators by \(-z\) gives the two idempotents of the common-unit construction.
On the two consecutive active coordinates both are identity.
Use the corresponding upper triangular basis changes with these two-by-two diagonal parts identity.
The marked coefficient on those copies is already identity.

Here \(S_0\subseteq\mathbb C^T\) eventually by \(k=o(m_n)\) and the initial omitted interval.
The oblique projections on \(O_1\) are the identity.
An active source supported on \(O_1\) in the changed coordinates has, on undoing the middle changes, the same output components and a possible additional first denominator source supported on \(O_1\).
This additional source has no effect on the output, since the lower left block of \(Q^\dagger\) kills it.
The second denominator solution is supported on \(S_0\), so any term from it when extracting the changed active input vanishes on \(O_1\).
Thus (3) is the corresponding compression of \((R-z)^{-1}\).
With \(H=(A_0'-z)^{-1},\ H_1=\iota^* H \iota,\ H_2=\iota^*H\pi_{S_0} H \iota\), where \(\iota\) embeds the single physical copy on \(O_1\), we get
\[
             \mathcal B=I_2\otimes H_1-
                     D_n'\binom{z}{1}(1,-z)\otimes H_2 .              \tag{34}
\]
Indeed \((I,-A_0')(I_2\otimes H)\binom{A_0'}{I}=0\), so the inverse expansion stops at first order.
The identity \(A_0'H=H A_0'=I+zH\) and \(\iota^*\pi_{S_0}=0\) give the two displayed level factors.

On any fixed compact set off the real axis, almost surely eventually \(H_1,H_2\) have bounded norm and \(s_k^\downarrow(H_2)\) has a positive uniform lower bound.
To justify the latter, the GUE has bounded norm eventually, and for every complement \(O_1\) omitting \(o(n)\) sites the rectangular matrix \((A_0')_{O_1,O_1^c}\) has a positive uniform lower bound on its least column stretch.
For the first assertion use a \(1/4\)-net of the complex unit sphere of cardinality at most \(9^{2n}\), since each fixed unit quadratic form is real Gaussian of variance \(1/n\).
Take a sufficiently large constant threshold and use the Hermitian norm test on the net.
For the second assertion a fixed unit vector on the smaller side gives independent circular Gaussians of variance \(1/n\) on the other side.
For \(|O_1^c|\le \alpha n,\ \alpha<1/4\), the probability their squared norm is below \(1/4\) is at most \(e^{n/4}2^{-3n/4}\) by the Laplace transform.
Use a sufficiently small fixed mesh in terms of the norm bound and then a sufficiently small constant \(\alpha>0\) to absorb both the nets of size \(\exp(O(\alpha n))\) and the \(\exp(O(\alpha n\log(1/\alpha)))\) choices of omitted sets.
These summable estimates apply also to the actual omitted set.

The imaginary part identity for the selfadjoint resolvent gives
\[
       \|H_{S_0,S_0} x\|
           \ge\frac{|\operatorname{Im} z|}{(\|A_0'\|+|z|)^2}\|x\|.
\]
On \(O_1\) the equation for \(H_{:,S_0}\) now bounds the least stretch of \(H_{O_1,S_0}\) below by a positive constant.
In fact \(((A_0')_{O_1,O_1}-z)H_{O_1,S_0}=-(A_0')_{O_1,O_1^c}H_{O_1^c,S_0}\), and \(O_1^c\) contains \(S_0\).
The same estimate at \(\bar z\) gives the corresponding row bound on \(H_{S_0,O_1}\), proving the claim about \(H_2\).

For any unit \(v\in\mathbb C^2\) set \(b=D_n'|(1,-z)v|\).
The third singular value of \(\mathcal T(v)\) from (34) is at least \(c(1+b)\) uniformly.
For large \(b\) this follows by the preceding estimate on \(H_2\) and boundedness of \(H_1\).
For bounded \(b\) the second term has rank at most \(k\), whereas \(H_1\) has at least \(n-o(n)\) singular values bounded below.
The Hilbert–Schmidt norm of \(\mathcal T(v)\) is at most \(C\sqrt n(1+b)\), proving (23) with a polynomial loss.

For any bounded list of unit vectors fixed over the levels, omit the points with \(|(1,-z)v|<e^{-n}\) for at least one vector on the list.
On the compact set this costs \(O(e^{-2n})\) area, since the second coordinate of a unit vector meeting this inequality must have modulus bounded below there.
Every remaining normalized \(T v\) has distance at most \(e^{-n^2/2}\) from the common line of the vectorized matrix \(\binom{z}{1}\otimes H_2\), for large \(n\), by (34).
Any two such columns have least stretch at most \(2e^{-n^2/2}\), by killing their projections onto the line.
The same holds for the columns in (5) by equality of Gramians.
Thus no bounded list fixed across levels can satisfy (5) in these coordinates, even allowing dependence on the full sample.

In particular (24) by itself only bounds the trace of the component acting inside the column space.
The next sections treat polynomial tests and their allowed insertions.

<a id="polynomials"></a>
## Derivatives of polynomials in a bounded list of matrix evaluations

The exterior product in (24) uses just one choice of polynomial in a fixed number of probe pairs.
We describe the precise extension to other polynomials, including trace words on different types.
The hypotheses are those for (4), with no input list or conditioning hypothesis required.
Use bounded lists of left and right physical vectors \(g_l^0\in\mathscr F_{b_l}\), \(f_k^0\in\mathscr F_{c_k}\), each of norm at most one.
For each pair define the \(m_{b_l}\)-by-\(m_{c_k}\) matrix
\[
        N_{lk}(\mathcal B)
           =\left( (g_l^0)^*\mathcal B_{b_l\alpha,c_k\gamma} f_k^0
                                                       \right)_{\alpha,\gamma},
\]
using the corresponding copy blocks.
Take a complex polynomial \(p\) of bounded degree in the entries of all \(N_{lk}\), without conjugates of those entries.
Allow a prescribed bounded list of such polynomials.
The coefficients may depend on \(n\), with no magnitude bound, and may be polynomial expressions of uniformly bounded degree in the fixed field generators on the charts.
These expressions must be fixed before exposing the off-diagonal entries in the marked colors and independently of the fresh probes.
Write
\[
             \|p\|_{\mathcal B}=\max_{g_l^0,f_k^0}
                                     |p((N_{lk}(\mathcal B))_{lk})|.
\]
After a further level-independent enlargement of dimension \(o(n)\), with the same area and almost sure convention as in (24), we have
\[
  \sup_{g_l^0,f_k^0}
    \left|\left.\frac{d}{dt'}
       p\left((N_{lk}(\mathcal B+t'\mathcal B V\mathcal B))_{lk}\right)
                                                   \right|_{t'=0}\right|
                      \le e^{200g}\|p\|_{\mathcal B}.                  \tag{35}
\]
Here \(V\) acts only on type \(a\), as \(I_{m_a}\otimes u'(w')^*\).
The vector \(u'\in\mathscr F_a\) is arbitrary of norm at most one and \(w'\) has norm at most one in the final physical output complement of the same type.
The estimate holds simultaneously for all these vectors and types.
For example (35) covers \(\operatorname{Tr}(N_{l_1 k_1}\cdots N_{l_d k_d})\) when the successive copy dimensions match, and any fixed linear combination of such words.
The derivative inserts the common variation in **each** position and sums the resulting expressions.
No separate estimate on the summands of a cancelling sum follows.
The norm on the right uses the initial \(\mathcal B\) with all the raw probe vectors.
The statement does not cover a trace over \(n\) physical indices with a fixed identity contraction, or polynomials of degree growing with \(n\).

<a id="polarization"></a>
### The variables entering a derivative

We first prove (35) with \(\max(\tau_n,\|p\|_{\mathcal B})\) in place of \(\|p\|_{\mathcal B}\) for any deterministic \(\tau_n>0\).
View the probes as formal left rows and right columns.
First decompose the evaluated polynomial into homogeneous parts separately in each of these groups.
Evaluating at independent unit phases in each group and taking Fourier coefficients bounds the norm of every part by \(\|p\|_{\mathcal B}\).
The same decomposition applies for the varied matrix, so it suffices to add the bounds for these finitely many parts.
Terms constant in every group have zero derivative.
Omit any unused groups in each part.
In a group of positive degree \(r\), take \(r\) distinct new probes \(x_j\) of that type, substitute \(\sum_j e^{\mathrm i\phi_j}x_j/r\), and take the coefficient of \(\prod_j e^{\mathrm i\phi_j}\) times \(r^r/r!\).
This multilinear polarization equals the original on the diagonal and multiplies the norm bound by at most \(r^r/r!\).
Use it on all groups.
For the resulting polynomial, still denoted by \(p\), there are \(d_2\) left and \(d_2\) right groups, with \(d_2\) the total degree in the entries of the matrices \(N_{lk}\).
Every monomial uses each group precisely once.
The pairings between groups can vary in a sum of monomials.

Use independent Gaussian probes in all the new groups, writing \(\omega\) for the right columns and conjugated left columns.
Apply [the mixed calculation for (26)](#determinant) with all pairs and copy indices now present, and with
\[
                    F^{d_2},\qquad F^{d_2}p((N_{lk}(X,Y))_{lk})
\]
in place of (26).
These are polynomials of bounded degree in the same list of small matrices, by homogeneity in the cofactor entries.
Include the first equations and the matching equations for all the indicated right and left sources separately.
More precisely the sources are \(JI P_Y(e_\gamma\otimes f_k^0)\) in the corresponding type, and the tests are \((e_\alpha^{\mathsf T}\otimes(g_l^0)^*)P_X^* I^*J^*\) in their types.
Use \(H_*\) at least the maximum of the two source counts times \(\max_b m_b\), then take both group sizes as in that calculation.
The first derivative in the first direction of each entry at zero still vanishes.
In the first and mixed derivatives used for cancellation, replace the adjugate coefficients by
\[
                    p_{l\alpha,k\gamma}
                         =\frac{\partial p}{\partial (N_{lk})_{\alpha\gamma}} .
\]
They are evaluated at the base at zero axes.
Products of two differentiated entries vanish since one has the first direction.
Thus (27) holds with these coefficients and the indicated source and test lists, summed over \(l,\alpha,k,\gamma\).

Take \(\sigma_p\) to be the maximum of \(\tau_n\) and all the moduli of the coefficients in the probe variables of the multilinear polynomial evaluated at \(\mathcal B\).
These coefficients are precisely the values on coordinate vectors of the probes.
Use the two heights of [the volume argument](#volume) with \(d_2\) in place of \(s_c\) and the maximum at each point in the second height equal to \(|\Delta|^{d_2}\sigma_p\).
This maximum is a norm of a polynomial list of degree \(O(n)\), including the scalar \(\tau_n\Delta^{d_2}\).
Every entry has degree at most \(2dH_*d_2\) in the primary variables before grouping.
The full list is fixed across the primary cube.
Thus the primary selection applies, and the two bounds (17) follow as before, using that the expansion in probe variables has polynomially many terms.
This also gives \(e^t\le e^{2g}\sigma_p\) at the retained points, allowing a zero polynomial on an entire sample.
The augmented rows (28) now use the concatenation of the left probes placed individually in each of their stated copies.
The prescribed-coordinate estimate therefore applies to the leaf sums with coefficients \(p_{l\alpha,k\gamma}\).
Their denominators divide \(\Delta^{d_2+2}\).

For (31) use the operators of [the uniform coefficient argument](#weights) with right indices \(k,\gamma\), where \(1\le\gamma\le m_{c_k}\), and the corresponding input spaces \(\mathscr F_{c_k}\).
Use
\[
       \Theta^\mu_{k\gamma\delta}(\omega)
          =\sigma_p^{-1}\sum_{l,\alpha}p_{l\alpha,k\gamma}\,
                  (g_l^0)^*\mathcal B_{b_l\alpha,a\delta}e_\mu .
\]
The number of coefficients is still fixed and the sparse forcing argument involves the fixed sum of the input channel counts.
The bound on the same operator at a probe and on its tail in (31) follows by (28) and the uniform filter, exactly as with (30).
Each displayed coefficient is multilinear of degree \(2d_2-1\) in the Gaussian groups and misses precisely the right group \(k\) in every nonzero monomial.
Thus multiplication by that group in \(Y_{\Theta^\mu(\omega)} F_\omega\) gives the multilinear polynomial of degree \(2d_2\) required in [the two coefficient recoveries](#interpolation).
Apply (33) and pair against \(w'\).
The coefficients obtained are those of the derivative in (35) divided by \(\sigma_p\), for \(u'=e_\mu\).
Expansion over the polynomially many coordinates, including the coordinates of \(u'\), costs a polynomial factor for unit vectors.
Finally \(\sigma_p\) is bounded by the maximum of \(\tau_n\) and the norm of the polarized part, hence by a fixed multiple of \(\max(\tau_n,\|p\|_{\mathcal B})\) for the original polynomial.
This proves the assertion with the positive threshold after undoing polarization and summing the fixed list of parts.

To remove the threshold, fix first a bounded region and the positive area and dimension allowances.
At each size one can enumerate a finite list of all possible enlarged output spaces used in this argument **independently of** \(\tau_n\).
Indeed choose the common and individual recovery spaces for every permitted menu pair before testing as in (19)–(21).
Take all the sums of lists of such spaces permitted by the dimension count, even if they would not be selected at any threshold.
Use the same choices at every threshold since (19) follows from the one fixed row system independently of the size of its multipliers.
The low-dimensional intermediate spaces in (32)–(33) are never included in the output exclusions.
All lists here are finite at each size, without needing a bound on their lengths.
For each candidate output space \(E\) let \(L_E(z)\) be the supremum in (35), also maximizing over the allowed \(u',w'\) for that space.
This is measurable by compact maximization, taking the value zero if the relevant spaces are empty or the inverse is undefined.
At this fixed size the area of points where
\[
        0<\|p\|_{\mathcal B}\le\tau
               \quad\text{or}\quad
        0<L_E(z)\le e^{200g}\tau\quad\text{for some candidate }E
\]
tends to zero as \(\tau\downarrow0\), by finiteness of the list and continuity of measure from above.
The same holds in expectation by bounded convergence, including the finite lists of polynomials, types and sheets.
Choose deterministic \(\tau_n>0\) so small that this expected area is at most \(n^{-4}\).
The area then tends to zero almost surely.
The result with this threshold implies (35) off this further exception, including the zero-norm case.
This argument can be used before exhaustion for each fixed choice of the allowances.

<a id="wordminors"></a>
### Exterior estimates on the coefficients of trace words

For a fixed list \(p_1,\ldots,p_s\) of polynomials as above use one common list of physical variables, adding unused variables if necessary.
Let \(T\) have column \(j\) equal to the full vector of monomial coefficients of the polynomial in these physical variables obtained by evaluating \(p_j\) on \(\mathcal B\).
These variables are the entries of the left rows and right columns.
Let \(S\) be the derivative of this coefficient matrix at \(t'=0\) on replacing \(\mathcal B\) by \(\mathcal B+t'\mathcal B V\mathcal B\).
Then (24) holds with \(T,S\) in place of \(T_c,S\) and \(e^{210g}\) in place of \(e^{200g}\) wherever \(T\) has full column rank.
It holds for all nonempty subsets of columns with that rank condition, using one common enlargement.
For a rank-deficient list the derivative of its top exterior product is zero on the retained points.
This includes lists made up of distinct trace words, without any requirement that the words have common length.

Indeed take the determinant of the \(s\)-by-\(s\) matrix with row \(i\) consisting of the \(s\) polynomials evaluated on the \(i\)-th of \(s\) independent groups of physical variables.
It is a polynomial allowed in (35), as are the analogous determinants for sublists.
By expanding in the disjoint groups, its coefficient indexed by one monomial of each group is the determinant of those rows of \(T\).
The coefficient of its derivative is the derivative of that determinant in the direction \(S\).
The norm of the polynomial on the unit probe balls is at most a polynomial in \(n\) times the norm of the top exterior product, since the total degree and number of groups are bounded.
Conversely every coefficient of its derivative is bounded by the supremum of the derivative on those balls times a polynomial factor.
For this apply Cauchy's formula on the polydisk with scalar radii \(1/\sqrt{C n}\) for a fixed sufficiently large \(C\).
There are only polynomially many coefficients.
Thus (35) bounds the norm of the derivative of the top exterior product by \(e^{210g}\) times its norm, with room for a fixed factor.
For full column rank apply [the orthogonal decomposition of this derivative](#extraction).
For a zero top product use (35) directly.

In particular (4) has a version, with \(e^{210g}\), for prescribed column vectors \(v(z)\) whose entries are fixed polynomial expressions as above.
Use (35) on every scalar entry of a matrix evaluation of \(\mathcal B_{:,c}(v(z)\otimes I)\), with the left test in each output copy in turn.
The derivative in these tests gives every coordinate of \(\mathcal S(v(z))\) for the chosen \(\mu,w'\).
The right side is bounded by \(e^{200g}\|T_c v(z)\|\).
Sum squares over the polynomially many coordinates and use the calculation for (25) without the division by \(\delta_{ac}\).
The bound is homogeneous in \(v(z)\), so one may normalize at the end wherever it is nonzero.
Thus, for example, the level-dependent line of (34) is also accessible using these polynomial tests.
There is still no allowance for coefficients optimized from the full marked sample.

<a id="offdiagonal"></a>
### Other insertions supplied by the channel algebra

When two types \(a,b\) are active on the same marked letter, the following version includes some off-diagonal variations.
They may also be the same type.
Use the physical coordinate maps \(C_a,D_b\) selected in (9) for that letter and define the field space
\[
        \mathcal M_{ab}=\{M'\in M_{m_a,m_b}: C_a M' D_b\in\mathscr W\}.
\]
Then (35) and [the exterior assertion for words](#wordminors) hold also when \(V\) acts just from type \(b\) to type \(a\), by \(M'\otimes u'(w')^*\) with \(M'\) in the evaluated space and of norm at most one.
Here \(u'\) is in \(\mathscr F_a\) and \(w'\) in the final physical complement in \(\mathscr F_b\).
One may increase the two exponents by \(g\).
The original insertion is obtained from the identity on the copies with \(b=a\).
No individual matrix unit on the copies is presumed to belong to \(\mathcal M_{ab}\).

Indeed take a fixed field basis of this space.
For each basis matrix prescribe \(W'=C_a M' D_b\) in the second directions at the alternative, still with \(W=0\).
The first matching calculation uses all the active types as before.
Now the leading row in (15) is \(y_{r,h_j}A C_a M'\) and the observed coordinates are \(D_b A\) applied to the right solution.
The same replacement works in the sum (27).
For the left row span in (28) use type \(a\), multiplying the resulting combinations on the right by \(M'\).
For the sparse forcing and recovery use the \(m_b\) copies with observation \(e_\delta^{\mathsf T}D_b A\), and recover the \(b\) component of the original inverse, again by (10).
In the expansion of the derivative the left row on \(e_\mu\) is therefore
\[
             \big((g_l^0)^*\mathcal B_{b_l\alpha,a\nu} e_\mu
                                                 \big)_{\nu=1}^{m_a} M'
\]
acting on the \(m_b\) possible copies at the observed output.
This gives precisely the insertion claimed.
The fixed field factors do not affect multilinearity or the degree bounds.
On the regular compact sets after excluding rank losses, every unit member has bounded coefficients in the chosen field basis.
Take the finite union of the spaces and use linearity of the derivative, absorbing the bounded factors into the increased exponents.

<a id="dual"></a>
## Reversing the projected endpoint of an insertion

The [polynomial estimate](#polynomials) applies also with only the input endpoint \(u'\) projected, leaving \(w'\) arbitrary of norm at most one in the original \(\mathscr F_a\).
In particular there is one enlargement \(E\) of dimension \(o(n)\) such that, writing \(\Pi_a\) for the orthogonal projection in \(\mathscr F_a\) onto the repeated restriction of \(E\) to \(O_1\), we have
\[
   \sup_{g_l^0,f_k^0}
    \left|\left.\frac{d}{dt'}
       p\left((N_{lk}(\mathcal B+t'\mathcal B V\mathcal B))_{lk}\right)
                                                   \right|_{t'=0}\right|
                      \le e^{210g}\|p\|_{\mathcal B}                  \tag{36}
\]
for every
\[
                V=\bigoplus_a I_{m_a}\otimes F_a,\qquad
               \|F_a\|\le1,\qquad \Pi_a F_a\Pi_a=0 .
\]
Here \(F_a\) need not have bounded rank, and the \(F_a\)'s can be chosen after all the data.
This controls derivatives at the initial inverse with its own polynomial norm on the right.
It does not assert an estimate for a finite change of that inverse.

Indeed transpose the systems and use the arrays \(W_j^{\mathsf T}=\bar W_j\).
The ordinary intervals and omissions can be kept by [the two conjugate estimates](Yin_C_F0502_v1.md#ordinary).
The signed equivalences transpose and the minimizing site phases conjugate.
The transposed denominator has an invertible substitution by transposing the original one with the auxiliary matrices, so [free injectivity](Yin_C_F0385_v15.md#statement) holds there as well.
Reverse the flag order, preserving the indexing of copies within each class by the corresponding permutations.
The input and output algebras interchange by transposition with the transposed substitution, and so do the two identities of (6).
For the original three groups undo their order at transposition to obtain the same upper triangular convention.
The denominator kernels are now \(\overline{L_0},\overline K\), so use \(\bar P_Y,\bar P_X\) in place of \(P_X,P_Y\), interchanging and conjugating the Gaussian lists for the border as well.
The inverse in (3) in the new coordinates is exactly \(\mathcal B^{\mathsf T}\), up to the indicated permutations.
The estimates on the transposed physical equations use the same invertible substitutions after transposition.
In particular all ordinary rank and visibility inputs hold on the transposed arrays.

Use the polynomial in the transposed evaluations obtained by interchanging the left and right groups and transposing the matrix arguments back before applying \(p\).
The norm agrees exactly by taking the new test columns to be the conjugates of the old probes in the opposite groups.
The transposed variation has the original input as its output endpoint after conjugation.
Add the conjugate of the new exceptional space to the original one.
Both rank-one estimates persist by restriction.
Finally write \(F_a=(I-\Pi_a)F_a+\Pi_a F_a(I-\Pi_a)\) and take a singular value decomposition in each term.
There are \(O(n)\) rank-one summands of norm at most one, each with a projected endpoint.
Linearity of the derivative proves (36).

The [coefficient exterior estimate](#wordminors) holds with these variations as well, increasing the exponent there to \(220g\).
This includes (24) for all subsets of the original columns.
To see this directly, take the polynomial for column \(\gamma\) to be
\[
               \sum_{b,\delta} (g_{b,\delta}^0)^*
                                     \mathcal B_{b\delta,c\gamma} f^0
\]
with a separate left group for every output copy and a common right group.
Its coefficient column is precisely the \(\gamma\)-th column of \(T_c\) in a fixed order.
The variation column uses \(\mathcal B V\mathcal B\) in place of \(\mathcal B\).
Apply the determinant calculation there with (36) to obtain the claim.

## Current assessment

[Selected decision](#decision-exterior-reviewed)

## Assessment history

### Decision exterior-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:51 |
| status | open |
| reason | Simultaneous recovery with polynomial weights proposes a relative derivative bound with one restricted endpoint and a determinant test for repeated types. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative and exterior test](#statement) | Estimate (24), criterion (23), polynomial estimates (35)–(36), the further variations and the level-dependent example. |
| argument | [Simultaneous variation](#argument) | Whole proof including (25), the common derivative in (26), recovery of all coefficients and the polynomial tests. |
| support | [Alternative criterion](#exterior) | Recomputed metrics for restricted columns and the rank estimate for all directions. |
| support | [Coefficients](#weights) | Unbounded weights, the operator before testing and the selection order. |
| support | [Interpolation](#interpolation) | Two uses of independent tuples under adaptive selection. |
| support | [Unstable input directions](#moving) | Realization and quantitative separation of criteria (5) and (23). |
| support | [Polynomials](#polynomials) | Bounded lists, polynomial normalization including zero values and permitted directions. |
| support | [Exterior coefficients](#wordminors) | Testing full-rank and singular lists and level-dependent columns. |
| support | [Further insertions](#offdiagonal) | Inserting other channel maps in the given output and input slots. |
| support | [Transpose](#dual) | Reversing the restriction and using the combined variation. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of singular samples. |
| dependency | [the assumptions, notation and equations (1)–(22)](Yin_C_F0647_v1.md#statement) | Initial hypotheses, arrays, test spaces and equation numbering. |
| dependency | [the weaker action test (6)](Yin_C_F0647_v1.md#support) | Permissible replacement of the marked-letter rank test. |
| dependency | [projected inverse (3)](Yin_C_F0647_v1.md#probes) | Oblique maps, active inverse and unprojected column norm. |
| dependency | [fixed rank criterion](Yin_C_F0639_v1.md#statement) | Passage from a controlled similarity to the joint determinant comparison. |
| dependency | [prescribed column proof](Yin_C_F0647_v1.md#frames) | Criteria (4) and (5) and the weak convergence implication. |
| dependency | [the mixed calculation](Yin_C_F0647_v1.md#mixed) | First equations at all primary sites and both prescribed responses. |
| dependency | [the first Boolean calculation](Yin_C_F0636_v1.md#argument) | Bounds for derivatives of the determinant polynomials. |
| dependency | [the second Boolean application](Yin_C_F0636_v1.md#weights) | Weighted test and finite first-deletion bound. |
| dependency | [actual-column replacement](Yin_C_F0636_v1.md#choices) | Reduction to a common finite list of polynomial constraints. |
| dependency | [the exact cancellation](Yin_C_F0636_v1.md#cancellation) | Identities at the two members before taking absolute values. |
| dependency | [the matrices of (9)](Yin_C_F0647_v1.md#pivots) | Simultaneous scalar trace and augmented row lists. |
| dependency | [submean and selection proof](Yin_C_F0647_v1.md#sampling) | Selection costs for the enlarged columns and ranks. |
| dependency | [the primary cube construction](Yin_C_F0647_v1.md#cubes) | Boolean degrees and induction over several primary sites. |
| dependency | [the secondary argument](Yin_C_F0647_v1.md#secondary) | Two alternatives and scalar observation with the prescribed normalization. |
| dependency | [estimate (18)](Yin_C_F0647_v1.md#transfer) | Singular threshold at one probe and fixed menu pair. |
| dependency | [the simultaneous rational filter estimate](Yin_C_F0639_v1.md#transfer) | Uniform tests over linear weights chosen with the probes. |
| dependency | [the forcing proof of (19)](Yin_C_F0647_v1.md#forcing) | Source coefficient and final projection estimates on all inputs. |
| dependency | [the assembly](Yin_C_F0647_v1.md#assembly) | Combining subspaces with the tested probes, then passing to bounded regions. |
| dependency | [same allowed exceptional entries](Yin_C_F0627_v1.md#repetition) | Allowed triangular arrays on the exceptional positions. |
| dependency | [the rotating example](Yin_C_F0647_v1.md#spike) | Pure selectors in coordinates fixed on the nonconstant copies. |
| dependency | [the two conjugate estimates](Yin_C_F0502_v1.md#ordinary) | Common ordinary sites for transposed arrays. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Transposed finite matrix substitution implies free injectivity. |

### Decision exterior-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:01 |
| status | proved |
| reason | The independent review verifies the simultaneous prescriptions, both coefficient recoveries under adaptive projection, the zero norm argument and the transpose. These give the relative derivative at the initial inverse and the conditional convergence tests, with no bound assumed along a finite deformation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Derivative and exterior test](#statement) | Estimate (24), criterion (23), polynomial estimates (35)–(36), the further variations and the level-dependent example. |
| argument | [Simultaneous variation](#argument) | Whole proof including (25), the common derivative in (26), recovery of all coefficients and the polynomial tests. |
| support | [Alternative criterion](#exterior) | Recomputed metrics for restricted columns and the rank estimate for all directions. |
| support | [Coefficients](#weights) | Unbounded weights, the operator before testing and the selection order. |
| support | [Interpolation](#interpolation) | Two uses of independent tuples under adaptive selection. |
| support | [Unstable input directions](#moving) | Realization and quantitative separation of criteria (5) and (23). |
| support | [Polynomials](#polynomials) | Bounded lists, polynomial normalization including zero values and permitted directions. |
| support | [Exterior coefficients](#wordminors) | Testing full-rank and singular lists and level-dependent columns. |
| support | [Further insertions](#offdiagonal) | Inserting other channel maps in the given output and input slots. |
| support | [Transpose](#dual) | Reversing the restriction and using the combined variation. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of singular samples. |
| dependency | [the assumptions, notation and equations (1)–(22)](Yin_C_F0647_v1.md#statement) | Initial hypotheses, arrays, test spaces and equation numbering. |
| dependency | [the weaker action test (6)](Yin_C_F0647_v1.md#support) | Permissible replacement of the marked-letter rank test. |
| dependency | [projected inverse (3)](Yin_C_F0647_v1.md#probes) | Oblique maps, active inverse and unprojected column norm. |
| dependency | [fixed rank criterion](Yin_C_F0639_v1.md#statement) | Passage from a controlled similarity to the joint determinant comparison. |
| dependency | [prescribed column proof](Yin_C_F0647_v1.md#frames) | Criteria (4) and (5) and the weak convergence implication. |
| dependency | [the mixed calculation](Yin_C_F0647_v1.md#mixed) | First equations at all primary sites and both prescribed responses. |
| dependency | [the first Boolean calculation](Yin_C_F0636_v1.md#argument) | Bounds for derivatives of the determinant polynomials. |
| dependency | [the second Boolean application](Yin_C_F0636_v1.md#weights) | Weighted test and finite first-deletion bound. |
| dependency | [actual-column replacement](Yin_C_F0636_v1.md#choices) | Reduction to a common finite list of polynomial constraints. |
| dependency | [the exact cancellation](Yin_C_F0636_v1.md#cancellation) | Identities at the two members before taking absolute values. |
| dependency | [the matrices of (9)](Yin_C_F0647_v1.md#pivots) | Simultaneous scalar trace and augmented row lists. |
| dependency | [submean and selection proof](Yin_C_F0647_v1.md#sampling) | Selection costs for the enlarged columns and ranks. |
| dependency | [the primary cube construction](Yin_C_F0647_v1.md#cubes) | Boolean degrees and induction over several primary sites. |
| dependency | [the secondary argument](Yin_C_F0647_v1.md#secondary) | Two alternatives and scalar observation with the prescribed normalization. |
| dependency | [estimate (18)](Yin_C_F0647_v1.md#transfer) | Singular threshold at one probe and fixed menu pair. |
| dependency | [the simultaneous rational filter estimate](Yin_C_F0639_v1.md#transfer) | Uniform tests over linear weights chosen with the probes. |
| dependency | [the forcing proof of (19)](Yin_C_F0647_v1.md#forcing) | Source coefficient and final projection estimates on all inputs. |
| dependency | [the assembly](Yin_C_F0647_v1.md#assembly) | Combining subspaces with the tested probes, then passing to bounded regions. |
| dependency | [same allowed exceptional entries](Yin_C_F0627_v1.md#repetition) | Allowed triangular arrays on the exceptional positions. |
| dependency | [the rotating example](Yin_C_F0647_v1.md#spike) | Pure selectors in coordinates fixed on the nonconstant copies. |
| dependency | [the two conjugate estimates](Yin_C_F0502_v1.md#ordinary) | Common ordinary sites for transposed arrays. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Transposed finite matrix substitution implies free injectivity. |
| review | [Independent review](../audits/reviews/Yin_R_F0652_v1.md#finding) | Independent review of the exterior and polynomial derivative estimates for common variations and the moving line example. |
