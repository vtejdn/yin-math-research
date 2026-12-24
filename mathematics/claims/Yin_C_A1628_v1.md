---
author: Yin
---
# Small singular spaces that resist transfer to coset windows

Can a matrix with few terms transport the small singular space of a large sparse system by placing its inputs at distinct coset positions?
The tests of [C1416](Yin_C_A1416_v1.md#the-realizations) and [C1624](Yin_C_A1624_v1.md#statement) compare entire matrices.
Here we impose only two small output bounds on the **same subspace**.
For a family of sparse systems with superlinear negative logarithms, even a fixed positive fraction of the small space is impossible in this comparison if nonzero integral group-ring scalars are injective on torsion-free groups.

I developed this project deduction for Yin on 24 December 2026 UTC as a delegated researcher on torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I add equations to the sparse systems of [C1222](Yin_C_A1222_v1.md#connecting-successive-outputs).
Different input positions use polynomials with roots of different degrees.
Several copies of one input use different unitary functions of a single group element.
This controls correlations even when the changes of coordinates use arbitrary translations in a larger group.

## Statement

### Systems and windows

Use left convolution, the group trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and von Neumann dimensions for closed right invariant subspaces.
For an operator bounded below on its domain put
\[
       \Lambda(A)=\mathrm t\log^-|A|,\qquad
       \log^- u=\max(0,-\log u).
\]
For a restriction use the trace on the domain projection.
Use \(\mathcal P\) for the integral of the logarithm on the positive spectrum of \(|A|\).

Let \(P=2^m\) with \(m\) tending to infinity through multiples of \(2000\), and put \(\epsilon=10^{-9}\).
There are a fixed finitely presented torsion-free group \(J\), integers \(P\le n=P^{O(1)}\), numbers \(\ell\asymp P\) and boundedly invertible integral matrices \(X^0\) on \(J\) of size \(M_0=O(nP^{1-\epsilon})\).
Each row and column has absolute coefficient sum at most ten.
Allow any \(X=X^0\oplus I_{M-M_0}\) with \(M\ge M_0\).
Then
\[
 \begin{split}
      \mathcal P(X)&=-n\ell+O(nP^{1-\epsilon}),\qquad
       \log\|X^{-1}\|=O(P),\\
      \mathrm t\mathbf1_{[0,\exp(-P^{0.97})]}(|X|)&=n .
 \end{split}                                                       \tag{1}
\]
The labels of \(X\) have word length \(O(\log P)\) in a fixed finite generating list of \(J\).

For an integer \(L\ge1\) take any integral matrix \(Y\) on a torsion-free group \(G\) with total absolute coefficient sum at most \(L\).
Use the [windows of C1416](Yin_C_A1416_v1.md#the-realizations) over any subgroup \(H\le G\).
Select \(M\) input positions, each a column index of \(Y\) and a left coset of \(H\), with no repeated pair.
A term of label \(g\) at input coset \(b\) goes to output coset \(gb\) with label \(u_{gb}^{-1}g u_b\in H\), using coset representatives \(u_b\).
Keep every incident output row.
Compare in any common torsion-free overgroup \(\Omega\) of \(H\) and \(J\).

Allow deletion of arbitrary collected terms, then independent multiplication of **each entry** on the left and right by signed group elements of \(\Omega\), and permutations of rows and columns.
Write \(Z\) for the resulting matrix and require that it have no zero column.
This includes the unaltered windows of injective templates.
There is no bound on the number of extra output rows.

### Estimates and the scalar hypothesis

For \(s\ge1\) let \(D_s(u)\) be the supremum of \(\tau\mathbf1_{[0,u]}(|W|)\) for
\[
 W=\sum_{\pi\in S_k}\operatorname{sgn}(\pi)
              (g_{\pi(1)},\ldots,g_{\pi(k)})\in\mathbb Z[K^k],
                 \quad 1\le k\le s,                                 \tag{2}
\]
over all torsion-free groups \(K\) and pairwise distinct \(g_1,\ldots,g_k\in K\).
Set
\[
        \Phi_L(P)=P^{-\epsilon}
                +D_{3L}(P^{-1/400})^{1/(3L)} .
\]
For each fixed \(L\), uniformly over the choices above, the following conclusions hold for all sufficiently large \(P\).

* On any closed right invariant subspace \(V\) with
  \[
       \|X|_V\|\le e^{-P^{0.97}},\qquad \|Z|_V\|\le P^{-1/100},
  \]
  one has \(\dim V=O_L(n\Phi_L(P))\).
* On any closed right invariant subspace \(U\) with just \(\|Z|_U\|\le P^{-1/100}\),
  \[
       \Lambda(X|_U)=O_L(nP\Phi_L(P)),\qquad
       \Lambda\left(\binom{X}{Z}\right)=O_L(nP\Phi_L(P)).               \tag{3}
  \]
  The second bound uses the whole input space.

Let \(\mathsf I\) mean that every nonzero integral group-ring scalar on every torsion-free group is injective.
This follows from complex strong Atiyah.
In fact \(\mathsf I\) is equivalent to injectivity of all nonzero complex scalars on this class.
Under \(\mathsf I\), \(\Phi_L(P)\to0\) for every \(L\), with a computable modulus.
Conversely, if \(\mathsf I\) fails, even for \(M=M_0\) there is a fixed nonzero scalar template with windows giving \(\dim V\ge c n\) and both integrals in (3) at least \(c nP\), for some \(c>0\).
This converse uses a template with a kernel.

Under \(\mathsf I\) one computable choice of padding, independent of \(L\), gives
\[
        -\mathcal P(X)/M\longrightarrow\infty,
       \qquad
        \frac1M\Lambda\left(\binom{X}{Z}\right)\longrightarrow0,
       \qquad
        \frac1M\Lambda(X|_U)\longrightarrow0                         \tag{4}
\]
uniformly at each fixed \(L\).
If in addition the uniform lower bound of A0006 (2) holds just for the scalars (2) at each fixed \(s\), then \(\Phi_L(P)=O_L((\log P)^{-1/(3L)})\).
In this case one may use \(M=\lceil nP/\log\log P\rceil\) for large \(P\).

These statements concern specified sparse systems and the given input changes.
Even under \(\mathsf I\), the qualitative estimate before padding need not bound (3) divided by \(M_0\).
The result leaves open a transfer from other systems or by more general changes of the small space.

## Argument

### The initial equations

Take the one-stage sparse system of [C1222 (7)–(9)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost), before its augmentation change.
Use the embedding of the groups of all stages in the [finitely presented group there](Yin_C_A1222_v1.md#one-fixed-pair-of-generators).
The labels used up through parameter \(P\) have word length \(O(\log P)\) there by the countable code.
Adjoin two direct factors isomorphic to [the dyadic affine group of C1478](Yin_C_A1478_v1.md#a-single-convolution-containing-sparse-matrices-as-submatrices), giving our \(J\).
Take \(c,z\) to be the unit translations in the respective factors.
These commute and each has infinite order.
In either factor conjugation by the dilation doubles a translation, so the binary expansion gives length \(O(\log(2+|j|))\) for the \(j\)-th power of a unit translation.
All regular laws and norm bounds persist under embeddings by decomposition into right cosets.

The initial system has size \(O(nP^{1-\epsilon})\), row and column sums in absolute value at most three and logarithm \(-n\ell+O(nP^{1-\epsilon})\), with \(\ell=\log Q\) there.
Use the balanced circuits, bounds on \(n\) and depth \(P^{0.9+o(1)}\) of [C1620 (6)–(7)](Yin_C_A1620_v1.md#arithmetic-input-repetitions-and-circuit-depth).
The two copies and final translations in C1222 add bounded depth.
Deleting the \(n\) final output rows gives a system solvable uniquely from the outer \(n\) coordinates \(x=(x_i)\) and arbitrary right sides.
The solution operator has norm at most \(\exp(P^{0.9+o(1)})\).
Indeed the defining gates have triangular inverse given by a sum of powers through the depth, with bounded row sums before taking powers.
Passing to the operator norm costs at most a polynomial in the size.
After eliminating these gates, the pivot on the remaining variables besides \(x\) is the positive diagonal integral \(B_0\) of C1222, with inverse norm at most one.
Substitution and recovery cost only a bounded number of products of the preceding bounds.

With the retained right sides zero, the deleted rows give \(H x\) for the matrix of C1222 (7), with
\[
            \|H\|\le e^{-\ell+O(P^{1-\epsilon})},
             \qquad \|H^{-1}\|\le e^{\ell+O(1)} .
\]
Thus the inverse of the initial square system has norm \(e^{O(P)}\).

### Unitary functions on a cyclic group

Put \(R=\lfloor P^{0.04}\rfloor\) and index the \(nR\) pairs \(a=(i,r)\), \(1\le i\le n,\ 1\le r\le R\), by distinct positive integers.
We construct unitaries \(f_a=f(z^{s_a})\) satisfying, for any group containing \(z\) of infinite order and any translations \(h,h'\) in that group,
\[
   \left|\tau(f_d f_a^* h f_b f_e^* h')\right|=O(1/R)
        \quad\text{if } a\ne b,\ d\ne e,\ (d,e)\notin\{(a,b),(b,a)\}.
                                                                    \tag{5}
\]
All constants here are absolute.

Use \(q=\lceil5\log(R+1)\rceil,\ m'=4q\) and
\[
     b_0(w)=\frac{2w-1}{2-w}
          =-\frac12+\sum_{j\ge1}\frac{3}{2^{j+1}}w^j,\qquad
     f(w)=\prod_{\ell'=0}^{q-1} b_0\big(w^{4^{\ell'}}\big).
\]
The factors have modulus one on the circle.
The sums of the absolute coefficients of \(b_0\) in the four residue classes modulo four are \(3/5,4/5,2/5,1/5\) respectively.
Writing the product as \(b_0(w)\) times the product of length \(q-1\) at \(w^4\) thus bounds the largest absolute coefficient of \(f\) by \((4/5)^q\le1/R\).

Keep only the coefficients with exponents in \([0,K_0)\), \(K_0=1+m'4^q\), obtaining \(f_{\rm tr}\).
The coefficient vector has Euclidean norm at most one by unitarity of \(f\) on the circle.
The discarded absolute sum is at most \(q2^{q-1}3/2^{m'+1}=O(1/R)\).
Indeed an exponent beyond the cut must use a term of degree greater than \(m'\) in at least one of the individual series before the power substitutions, and each series has absolute sum two.

Choose positive integers \(s_a\) of size \(P^{O(1)}\) such that substitution \(S_a=s_a\) preserves nonvanishing of every nonzero homogeneous linear or quadratic polynomial with integer coefficients of modulus at most \(100(K_0+1)^2\) involving at most four of the indeterminates \(S_a\).
There are \(P^{O(1)}\) tests because \(K_0,nR\) are polynomially bounded.
On the grid \(\{1,\ldots,B\}^{nR}\) a polynomial of degree \(l\) in the tests vanishes on a fraction at most \(l/B\), the [Schwartz–Zippel bound](../literature/pdf/Rot23--arxiv-v1.pdf#page=6).
Indeed if one variable occurs to degree \(j\), its leading coefficient vanishes on a fraction at most \((l-j)/B\) by induction on the variable count, and otherwise there are at most \(j\) roots.
Choose \(B\) greater than twice the test count and take any successful tuple.
This also gives length \(O(\log P)\) for all powers of \(z\) used as individual labels in the factors.

For \(d\ne a\) the exponents in the first pair after replacing \(f\) by \(f_{\rm tr}\) are \(x=u s_d-v s_a\) with \(0\le u,v<K_0\), all distinct.
The second pair for \(b\ne e\) has the analogous exponents \(y\).
Collapse equal-index pairs to one before truncating.
The change of the trace in (5) is \(O(1/R)\) by the coefficient error and the operator norm bound.

The equation \(z^x h z^y h'=1\) matches each exponent with at most one other.
If there are two or more matches they lie on an affine line of nonzero rational slope.
Indeed the differences satisfy \(z^{\Delta x}=h z^{-\Delta y}h^{-1}\), which forces the same ratio for all nonzero differences since \(z\) has infinite order.
If one pair was collapsed, the other is uncollapsed and the bound follows from a single coefficient.

Otherwise \(\{d,a\}\) and \(\{b,e\}\) are different two-element sets.
On the first side the matching pairs \((u,v)\) lie on a line in the coefficient plane.
To see this when there are at least three matches, replace the \(s_j\) by formal indeterminates \(S_j\).
Every collinearity determinant for three matches still vanishes.
Indeed it is a homogeneous quadratic in at most four variables with integer coefficients of modulus at most \(100(K_0+1)^2\), so the choice of the \(s_j\) applies.

Fix the two nonzero linear forms \(A_1,A_2\) given by one difference of matches in the two coordinates.
For any other difference from the same starting match the forms \(C_1,C_2\) satisfy \(A_1 C_2=A_2 C_1\).
If \(A_1,A_2\) are independent, restricting to \(A_1=0\) forces \(C_1\) to be a multiple of \(A_1\).
If proportional, \(C_1,C_2\) are in the same fixed ratio and supported on the intersection of the two index sets, which has size at most one.
This proves the line assertion, which holds also for at most two matches.

One of the two coordinates is injective on this line of pairs.
Hence the sum of squared absolute values of the first product coefficients there is at most \(R^{-2}\), using the maximum coefficient for the other coordinate.
The corresponding sum on the second side is at most one.
Cauchy–Schwarz proves (5).

### The added equations and the small space

Write \(D=\lfloor P^{0.94}\rfloor\) and \(p_i=6-2c-c^{i+1}\).
We have \(\|p_i\|\le9\), \(\|p_i^{-1}\|\le1/3\).
For each \(a=(i,r)\) add the equations
\[
      y_{a,D}=f_a x_i,\qquad
      y_{a,j}=2 y_{a,j+1}\quad(1\le j<D),\qquad
      p_i y_{a,0}=y_{a,1}.
\]
Use a separate binary copy tree at each \(x_i\), starting with one new copy.
Realize the first equation by the successive factors of \(f_a\), one fresh variable per factor, the last being \(y_{a,D}\).
A step from \(u\) to \(v\) uses \((2-w)v=(2w-1)u\) with \(w\) a group label.
The powers of \(c\) in \(p_i\) also have length \(O(\log P)\) by the polynomial bound on \(n\).
These are square additions of variables and equations with invertible diagonal pivots.
They cost \(O(nR(D+q))=O(nP^{0.98})\).
The row and column sums are bounded by ten, including the last row with \(p_i\).
This gives \(X^0\).
The last pivots and the \(2-w\) pivots each have logarithm bounded in absolute value, and all others have logarithm zero.
The block triangular calculation uses [multiplicativity and unit shears](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
It gives the logarithm in (1), also with the allowed identity summands.

Delete again just the initial \(n\) final output rows.
The solution from \(x\) and the remaining right sides now costs \(e^{O(D)}\) in norm, by the previous estimate and forward substitution through the new equations.
Indeed their depth is \(O(D)\), with bounded row sums and bounded inverse pivots, and the padding solves separately.
The full inverse thus has norm \(e^{O(P)}\).

For zero retained right sides set \(x_i=R^{-1/2}2^{1-D}p_i v_i\) and denote the resulting solution column by \(Fv\).
The part \(F_0v\) in the \(y\) coordinates, extended by zeros elsewhere, is
\[
       (F_0 v)_{a,j}=R^{-1/2}d_{ij} f_a v_i,\qquad
       d_{i0}=1,\quad d_{ij}=2^{1-j}p_i\quad(1\le j\le D).            \tag{6}
\]
Here \(c,z\) commute with each other, even though neither need commute with other elements of \(\Omega\).
The remaining coordinates have norm at most \(e^{-c_0 D}\|v\|\) for an absolute \(c_0>0\) at large \(P\), by the initial solution estimate, the scaling of \(x\) and unitarity at each rational step.
In particular \(F\) is bounded above by an absolute constant and below by one.
Its image has dimension \(n\) with \(\|XF\|\le e^{-\ell+O(P^{1-\epsilon})}\).

Conversely, on any subspace with \(\|X\xi\|\le e^{-P^{0.97}}\|\xi\|\) take \(v\) from its \(x\) coordinates by the same change.
Subtracting the homogeneous solution gives
\[
             \|\xi-Fv\|\le e^{-P^{0.97}+O(D)}\|\xi\| .               \tag{7}
\]
Thus \(\xi\mapsto v\) is bounded above and below by positive constants there and preserves dimension by polar decomposition.
The [spectral dimension comparison of C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) in both directions gives the count in (1).
Moreover
\[
     \Lambda(X)=n\ell+O(nP^{1-\epsilon}),
      \qquad
      \mathrm t\big(\log^-|X|\,\mathbf1_{(e^{-P^{0.97}},\infty)}(|X|)\big)
                   =O(nP^{1-\epsilon}).                             \tag{8}
\]
Indeed the total positive logarithm is at most \(M_0\log 10\).
The \(n\) units below the cut already contribute at least \(n\ell-O(nP^{1-\epsilon})\) to \(\Lambda(X)\) by the bound on \(XF\).

### A nonzero scalar in each copy

Let \(Z_{a,j}\) denote the column of \(Z\) at \(y_{a,j}\), and set
\[
                        T_a=\sum_{j=0}^D Z_{a,j} d_{ij}.
\]
We show that except for at most \(L2^L\) values of \(i\), **every** \(T_{(i,r)}\) has a scalar entry of coefficient Euclidean norm at least \(c_L>0\), supported on at most \(3L\) group elements.
The constants are independent of all the groups, translations and coset sizes.

Choose a row with a nonzero entry \(Q_0\) of \(Z_{a,0}\).
This is possible since no column vanishes.
The corresponding entry of \(T_a\) is \(Q_0+V_0p_i\) with \(V_0\) a sum of dyadic multiples of group elements.
We first exclude \(Q_0+V p_i=0\) for **any** \(V\in\mathbb C\Omega\), apart from the stated exceptional \(i\).

For the polynomial \(6-2X-X^{i+1}\) let \(\rho_i>1\) be its positive root.
The monic polynomial \(X^{i+1}+2X-6\) is irreducible over \(\mathbb Q\) by [Eisenstein's criterion at two](../literature/pdf/Hun74.pdf#page=190).
Indeed a monic integral factorization would force both constant terms even by reduction modulo two, contradicting divisibility of \(6\) by only one power of two.
A rational factorization gives such an integral factorization by clearing denominators and taking primitive parts, since the product of primitive polynomials is primitive by reduction modulo each prime.
No other root has modulus \(\rho_i\), by equality in the triangle inequality.
Thus for every integer \(b\ne0\),
\[
                         [\mathbb Q(\rho_i^b):\mathbb Q]=i+1 .        \tag{9}
\]
Indeed the conjugates of \(\rho_i\) over \(\mathbb Q(\rho_i^b)\) all have that same modulus and the minimal polynomial is separable.

If \(Q_0+V p_i=0\), take a left coset of \(\langle c\rangle\) meeting the support of \(Q_0\).
On writing this part as a left translate of a Laurent polynomial it must vanish at \(\rho_i\).
It uses a nonempty subset of labels \(g\) from one fixed entry of \(Y\), with coefficients \(b_g\) of that entry up to a common sign.
Fix a base label \(g_0\) in this subset.
The group generated by \(g_0^{-1}g\) in \(G\) is infinite cyclic if there are at least two labels.
In fact the ratios of the lifted labels are the conjugates by the input representative in the coset formula, all in \(H\).
Embedding in \(\Omega\) and taking the entry changes only conjugates those ratios again.
On the chosen coset they are powers of \(c\), and distinct labels stay distinct.
A singleton cannot give the required zero.

Choose a generator of that cyclic subgroup in \(G\) and denote the exponents of the ratios by \(k_g\).
For every occurrence of the same subset in the comparison the exponents on the coset relative to the base label are \(b k_g\) for one nonzero integer \(b\) whenever the ratios lie in \(\langle c\rangle\).
Consequently the fixed Laurent polynomial \(\sum_g b_g X^{k_g}\) vanishes at \(\rho_i^b\).
It has at most \(L-1\) distinct positive roots by removing the lowest power and applying Rolle's theorem inductively.
By (9) each such root permits only one \(i\).
There are at most \(2^L\) subsets in all, since the original occupied positions and labels number at most \(L\).
This proves the exclusion simultaneously for every copy.

The coset rule gives absolute sums at most \(L\) in every row and column of \(Z\), since a label specifies a bijection of cosets.
In the chosen entry each summand of \(V_0\) thus has the form \(2^{-j'}b h\), \(j'\ge0\), with the sum of \(|b|\) at most \(L\) and \(b\) integral.
Choose an integer \(q_0\ge1\) with \(9L2^{-q_0}<1/2\).
One of the \(L+1\) intervals \((t,t+q_0]\), \(t=0,q_0,\ldots,Lq_0\), contains no \(j'\).
Retain only \(j'\le t\).
For a nonexceptional \(i\) the resulting entry is nonzero and has coefficient norm at least \(2^{-t}\) by integrality after scaling.
The discarded terms cost at most \(9L2^{-t-q_0}\).
This gives the required \(c_L\) and the support bound follows from (6).

### Spectral counts on the diagonal

For a scalar entry \(A=\sum_{\nu=1}^k a_\nu g_\nu\) just obtained, take distinct labels after collection, so \(k\le3L\) and \(\|a\|_2\ge c_L\).
Use the [alternating tensor of C1602](Yin_C_A1602_v1.md#alternating-tensors) on the direct power \(\Omega^k\).
Change the list of group elements by a scalar unitary with first row \(a/\|a\|_2\).
The alternating tensor changes only by a unit scalar.
If \(E=\mathbf1_{[0,u]}(|A|)\), on \(E^{\otimes k}\) the first changed operator in each permutation costs at most \(u/c_L\) and the others at most \(\sqrt{k}\) each.
Thus (2) has norm at most \(k! k^{(k-1)/2}u/c_L\) on this subspace.
Comparison of dimensions gives
\[
     \tau(E)\le D_{3L}(C_L u)^{1/(3L)} .                              \tag{10}
\]
Since \(T_a^*T_a\ge A^*A\), the same bound applies to \(T_a\), also after right multiplication by \(f_a\).

Write the diagonal matrix
\[
       B_{ii}=\frac1R\sum_{a=(i,r)} f_a^* T_a^*T_a f_a .
\]
For every projection \(Q\) on the \(n\) inputs and \(u>0\) we have
\[
 \mathrm t(QB)\ge u^2\left(\mathrm t(Q)-L2^L
                                 - nD_{3L}(C_Lu)^{1/(3L)}\right).    \tag{11}
\]
Indeed each positive summand before averaging dominates \(u^2\) times the complement of its small spectral projection at \(u^2\).
Pair with \(0\le Q_{ii}\le1\), apply (10) and discard the exceptional positions.

### Correlations of different copies

Write
\[
         (ZF_0)^*(ZF_0)=B+E_0,\qquad
         (E_0)_{ij}=\frac1R
              \sum_{\substack{a=(i,r),\ b=(j,r')\\ a\ne b}}
                    f_a^* T_a^*T_b f_b .
\]
We claim \(\mathrm t(E_0^*E_0)=O_L(n/R)\).
Put \(w_{ab}=\|T_a^*T_b\|_{\ell^1}\) using the absolute coefficient sum.
Both row and column sums of these weights are \(O_L(1)\).
Indeed the matrix of the \(T_a\) has row and column sums in absolute value \(O_L(1)\) by those of \(Z\), the disjoint coordinate lists in (6) and \(\sum_j\|d_{ij}\|_{\ell^1}\le19\).
The bound follows by multiplication.

Expand the squared \(L^2\) norm \(\mathrm t(E_0^*E_0)\) by pairs \((a,b),(d,e)\) from the same entry.
After cycling the trace and expanding both intervening coefficients into translations, (5) applies with the factors in exactly the order \(f_d f_a^* h f_b f_e^* h'\).
Matched and reversed pairs before the factor \(R^{-2}\) cost at most \(2\sum_{a,b} w_{ab}^2=O_L(nR)\) by symmetry.
For all other pairs the cost before that factor is bounded by
\[
        \frac{C}{R}\sum_{i,j}
                  \left(\sum_{a=(i,r),\,b=(j,r')}w_{ab}\right)^2
                  = O_L(nR),
\]
since the inner sums are \(O_L(R)\) and their total is \(O_L(nR)\).
This proves the claim without any commutation requirement on the translations.

For a space \(V\) in the first estimate take \(Q\) projecting onto its image in the \(v\) coordinates of (7).
Then \(\mathrm t(Q)=\dim V\) and
\[
             \|ZF_0 Q\|=O_L(P^{-1/100})
\]
by (7), the exponentially small error in (6) and \(\|Z\|\le L\).
Cauchy–Schwarz for the trace gives
\[
       \mathrm t(QB)\le O_L(nP^{-1/50})+
              \sqrt n\,\mathrm t(E_0^*E_0)^{1/2}
                         = O_L(n P^{-1/50}).
\]
Use \(u=P^{-1/200}\) in (11).
For large \(P\), \(C_L u\le P^{-1/400}\).
Since \(n\ge P\), this proves the dimension estimate.

For either operator of (3) the singular counts up to any threshold are at most those of \(X\) by subspace comparison.
Integrate the counts at \(e^{-t}\) over \(t>0\).
The part through \(P^{0.97}\) costs at most \(nP^{0.97}+O(nP^{1-\epsilon})\) by (8).
At larger \(t\) the small spectral space satisfies both bounds for \(V\), and beyond \(O(P)\) it vanishes by (1).
This proves (3).

### Uniform scalar tests and the converse

The scalar assertion \(\mathsf I\) gives injectivity for every (2) because the direct powers are torsion-free and all tuples in the alternating sum are distinct.
The argument of (10) at \(u=0\) then proves injectivity for every nonzero complex scalar by using its own finite \(k\) and nonzero coefficient norm, as in [C1400](Yin_C_A1400_v1.md#small-positive-ranks).

Here is a finite search giving the asserted modulus under \(\mathsf I\).
For each \(k\le s\) use the positive contraction
\[
          A_k=1-W^*W/(k!)^2 .
\]
The trace of \(A_k^b\) for an integer \(b\ge1\) uses only equalities of words of length at most \(2b\) in the \(k\) letters and their inverses, by computing the identity coefficient in each factor.
For radius \(j\ge2b\) enumerate equivalence relations on the finite ball in the free group.
Require distinct marked generators, compatibility of equivalence with inversion and multiplication whenever the inputs and products are in the ball, and \(w^l\sim1\Rightarrow w\sim1\) for \(1\le l\le j\) and both words in the ball.
These tests are finite.
A consistent limit of such relations at increasing radii gives a torsion-free quotient with distinct marked elements, since the limiting equivalence is a group congruence.

Given \(\delta>0\) rational, some \(b\) gives \(\tau(A_k^b)<\delta/2\) uniformly on actual tuples.
Otherwise take a sequence of counterexamples for \(b\to\infty\) and stabilize the word equalities by a diagonal subsequence.
The limit is an actual tuple with \(\tau(A_k^{b'})\ge\delta/2\) for every fixed \(b'\) by monotonicity on the actual groups.
This contradicts convergence to the kernel trace zero.
For this fixed \(b\) some finite radius certifies the strict bound by the same diagonal argument on the finite relations.
In this second argument only the fixed trace polynomial is used on the finite data.
Search over the pairs \(b,j\) and use the certificates for every \(k\le s\).
When \(bu^2\le1/2\) in each test, \(A_k^b\ge \frac12\mathbf1_{[0,u]}(|W|)\) by the scalar binomial inequality.
Thus \(D_s(u)\le\delta\), giving the computable modulus for \(D_s\) and \(\Phi_L\).

For (4) let \(h(P)\) be the largest integer \(1\le l\le\log_2 P\) for which the preceding finite search with \(b,j\le\log_2 P\) certifies
\[
                         D_{3l}(P^{-1/400})\le l^{-6l},
\]
using one certificate per \(k\), and set \(h(P)=1\) if there is none.
Under \(\mathsf I\), every fixed \(l\) eventually qualifies and \(h(P)\to\infty\).
At fixed \(L\) this gives \(\Phi_L(P)\le P^{-\epsilon}+h(P)^{-2}\) eventually.
Use \(M=\max\{M_0,\lceil nP/h(P)\rceil\}\).
The second term eventually dominates, so (1) and (3) prove (4).
Under the additional uniform logarithm bound the injective \(W\) in (2) satisfy \(\tau\log^-|W|=O_s(1)\) since \(\|W\|\le s!\).
Consequently \(D_s(u)=O_s(1/|\log u|)\) for \(0<u<1\), proving the rate and the explicit alternative padding.

Finally if \(\mathsf I\) fails take a nonzero \(w\in\mathbb Z H\) with kernel trace \(\eta>0\) for a torsion-free \(H\).
Use \(G=H\times\mathbb Z\), \(Y=w\), and \(M\) distinct cosets represented in the cyclic factor.
Then \(Z=w I_M\).
Compare in \(J\times H\), with \(X\) on the first factor.
Intersect its small space from (1) with the kernel of \(Z\), obtaining dimension \(n\eta\) by the product trace.
Taking \(U=\ker Z\) gives \(\Lambda(X|_U)=\eta\Lambda(X)\).
The same contribution occurs in the stacked operator since its input Gram is reduced by the projection onto \(U\).
Equation (8) proves the converse.

## Current assessment

[Selected decision](#decision-reviewed-common-spaces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:12 |
| status | open |
| reason | The cyclic correlations with arbitrary translations, simultaneous scalar exceptions, small-space and integral comparisons and the effective padding await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse systems, allowed coset placements, scalar tests, the quantitative bound on common small subspaces and integrals, padding and the converse for nonzero columns. |
| argument | [Argument](#argument) | Add copies with unitary functions and polynomial pivots, separate different copy pairs by a cyclic trace calculation, test entries by root degrees and alternating tensors, and control the remaining logarithmic mass. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | One-stage sparse system preceding the augmentation change, pivot estimates and the fixed finitely presented torsion-free embedding. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Equation (7) for the arithmetic widths and depth of balanced signed circuits. |
| dependency | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | The dyadic affine group, finite presentation and doubling relation used for the word lengths. |
| dependency | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Coset window convention and label rule (2). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and unit shears on the invertible block systems. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison by polar decomposition. |
| dependency | [C1602](Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) | Alternating tensor estimate adapted to the full small spectral projection of a scalar. |

### Decision reviewed-common-spaces

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:19 |
| status | proved |
| reason | I accept the proof after checking the matched exponent pairs, the simultaneous bound on exceptional indices, the small graph and both integral estimates against the independent inspection. I expanded the logarithm notation for the alternating sums and credited the elementary polynomial tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse systems, allowed coset placements, scalar tests, the quantitative bound on common small subspaces and integrals, padding and the converse for nonzero columns. |
| argument | [Argument](#argument) | Add copies with unitary functions and polynomial pivots, separate different copy pairs by a cyclic trace calculation, test entries by root degrees and alternating tensors, and control the remaining logarithmic mass. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | One-stage sparse system preceding the augmentation change, pivot estimates and the fixed finitely presented torsion-free embedding. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Equation (7) for the arithmetic widths and depth of balanced signed circuits. |
| dependency | [C1478](Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | The dyadic affine group, finite presentation and doubling relation used for the word lengths. |
| dependency | [C1416](Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Coset window convention and label rule (2). |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and unit shears on the invertible block systems. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison by polar decomposition. |
| dependency | [C1602](Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) | Alternating tensor estimate adapted to the full small spectral projection of a scalar. |
| review | [R1588](../audits/reviews/Yin_R_A1588_v1.md#finding) | Independent inspection of the full statement and proof, hypotheses, quantitative choices, padding and converse. The notation and attribution edits preserve the mathematical scope. |
