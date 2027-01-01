---
author: Yin
---

# Rank and denominators of the two changes in a finite-dimensional twist

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), agent-S proposed comparing two orders of reduction on the kernel of an arithmetic matrix after a character evaluation.
The following argument of 1 January 2027 UTC includes the resulting test with one stationary coordinate and a cyclic example at its order of magnitude.
I extend the construction to thirteen stationary coordinates and give a separate bound for the product of the denominators associated to individual coordinates.

[C2814](Yin_C_A2814_v1.md#stable-changes-of-basis) tests repeated embeddings of a small block.
The twist in (1) may instead be a single large block with numerical matrices of unrestricted order on a bounded set of labels.
[The augmented lift test of C2821](Yin_C_A2821_v1.md#bounds) allows different blocks but uses their coefficient sizes.
Here no bound on the numerical coefficients of the output is needed for either obstruction.

## Statement

### Arithmetic inputs and the determinant comparison

Use left convolution, regular trace summed on matrix diagonals, and \(\mathcal P\) the integral of the logarithm on the strictly positive singular spectrum.
Use the full matrix of [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) or [C2801 with equal grid weights](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) on its torsion-free data group \(H\) with central generator \(z=\zeta\).
Fix \(1\le j\le 13\).
There is a choice with the first \(j\) spatial coordinates fixed on every line and on every assigned route as specified below.
For \(j=1\) use the [construction of C2820](Yin_C_A2820_v1.md#decision-reviewed-stationary-coordinate).
Write \(X\) for the resulting square with all repetitions and multiplier.
At a sufficiently large permitted scale \(P\) it has \(n\) outer inputs and logarithm at most \(-c nP\) for an absolute \(c>0\).
It is injective with a signed circuit and matrix size together \(O(nP^{1-10^{-9}})\), as in C1108 (1).
Every finite quotient of \(H\) kills \(z\).
Work in an overgroup \(G\) of \(H\).

**Definition.**
For a rational orthogonal representation \(\rho\) of \(G\) of degree \(D\) and a square \(Y=\sum_s Y_s s\) over \(\mathbb ZG\), use the matrix
\[
                     Y^\rho=\sum_s (Y_s\otimes \rho(s))s .
\]
This allows, for instance, a different permutation of a large set of positions for each label.
The permutations must satisfy the actual group relations.

Seek an identity over \(\mathbb QG\) of the form
\[
            L (X\oplus I) M=Y^\rho\oplus B,                              \tag{1}
\]
where \(L,M,B\) have inverses over \(\mathbb QG\), allowing empty stabilizations and an empty auxiliary block.
For this exact equality all blocks are injective in the regular representation, have finite logarithms and satisfy
\[
 D\mathcal P(Y)=\mathcal P(X)+\mathcal P(L)+\mathcal P(M)-\mathcal P(B).
                                                                            \tag{2}
\]
In particular suppose the order and total absolute coefficient sum of \(Y\) are bounded along a sequence, \(G\) is torsion-free, \(D=o(nP)\) and the last three terms together are at most \(c nP/2\).
Then \(\mathcal P(Y)\to-\infty\), disproving uniformity.
One can take a recurring signed template and put all the groups in a restricted direct product as in C2814.
This argument alone would not give individual divergence.

### Characters on the data group and its overgroups

Use the notation
\[
 \begin{gathered}
 s=\lfloor P^{1-10^{-9}}\rfloor,\quad R=\lfloor P^{10^{-6}}\rfloor,\quad
 S=32PR+1,\\
 r=S s^{21},\quad n=\ell R r,\qquad
 I_0=\lfloor P/(2s-1)\rfloor^j .
 \end{gathered}
\]
There are \(\ell\) copies within \(X\), with \(Rr\) outer coordinates each.
Write \(m_g\) for the width of table \(g\), \(m_0\) for its main width and \(m_*=\max_g(m_g-m_0)\).
We can take \(m_*=O(SP^{j+7+4\cdot10^{-6}})\), in particular \(O(SP^9)\) for \(j=1\).
Use sufficiently large stages throughout, so \(I_0\le R\) and \(m_*=o(r)\).
The primes of the product \(Q\) are the chosen table primes in \((P,16P)\), with \(Q_g\) the product for table \(g\).

Partition the first \((2s-1)\lfloor P/(2s-1)\rfloor\) values of each of the first \(j\) coordinates, starting at zero, into consecutive intervals of length \(2s-1\).
Number the resulting \(I_0\) product boxes from zero.
For any integer array \(v=(v_{u,i})\) with \(0\le u<R,\ 0\le i<I_0\), define \(\chi_v:H\to\mathbb Z\) as follows.
Give both kinds of point edges at block \(u\) the value \(v_{u,i}\) in box \(i\), and zero outside the union of the boxes.
Give the central generator \(z=\zeta\) value zero.
On a line use the value at the right block minus the value at the left block.
On an auxiliary edge use the value at its own position.
The point values are independent of sheet and copy.

Suppose \(H\le K\le G\), with \(q=[G:K]<\infty\).
Let \(h_0\) be the dimension over \(\mathbb Q\) of the span of the arrays for which \(\chi_v\) extends to a homomorphism \(K\to\mathbb Z\).
Take any list of \(b\) labels in \(G\) including the support of \(Y\).
Choose representatives \(g_l\) of \(G/K\) with \(g_1=1\).
For each listed \(s'\) impose
\[
        \chi(g_i^{-1}s'g_l)=0
                   \quad\text{when }s'g_lK=g_iK .
\]
These are at most \(bq\) linear conditions.
By taking integer combinations of extensions of independent arrays we obtain characters \(\chi_1,\ldots,\chi_h\) satisfying them, with independent restriction arrays \(v^1,\ldots,v^h\), where \(h\ge h_0-bq\).
Assume \(h>0\).

Put \(x=(x_1,\ldots,x_h)\) and define \(\Phi\) on every \(s'\in G\) by the monomial matrix with entry
\[
                 \prod_{a=1}^h x_a^{\chi_a(g_i^{-1}s'g_l)}
                 \quad\text{at }(i,l)\text{ if }s'g_lK=g_iK
\]
and zero elsewhere.
Multiplication cancels the middle representative, so this gives a group representation and a ring map, extended to matrices in blocks.
In particular \(\Phi(Y^\rho)\) is constant in \(x\).
The same test allows any rational numerical coefficient matrices on those labels.

### Two bounds at the table primes

**Definition.**
For a square invertible matrix \(A\) of order \(N'\) over \(F=\mathbb Q(x)\) define
\[
 d_p(A)=\min_{U,C}\operatorname{rank}_F(A-U C),
 \quad U\in\operatorname{GL}_{N'}\big(\mathbb Z_{(p)}[x_1^{\pm1},\ldots,x_h^{\pm1}]\big),
 \quad C\in\operatorname{GL}_{N'}(\mathbb Q).
\]
Here the inverse of \(U\) must belong to the same ring.
Here \(\mathbb Z_{(p)}\) consists of the rationals integral at \(p\).
The constant \(C\) may have any denominators and may depend on \(p\).
For \(A\) over \(\mathbb QG\) invertible there, let \(\Delta_i^{\rm col}(A)\) be the least common positive denominator of the group coefficients in column \(i\) of \(A\) and row \(i\) of \(A^{-1}\).
Use \(\Delta_i^{\rm row}\) with row and column interchanged.

Let \(a\) be the least integer in \([0,I_0]\) with \(a(R+I_0-a)\ge h\).
Then (1) requires, for every table prime \(p\),
\[
 \boxed{\quad
   \min\{d_p(\Phi(M)),\,d_p(\Phi(L)^{\mathsf T})\}
        \ \ge\ \frac{\ell}{2}\big((a-1)r-m_*\big) .\quad}              \tag{3}
\]
The two terms within the minimum refer to the column and row kernels, respectively.
For any invertible constant rational matrices \(C_L,C_M\) of the corresponding sizes, put
\[
  \Delta_i^L=\Delta_i^{\rm row}(C_L L),\qquad
  \Delta_i^M=\Delta_i^{\rm col}(M C_M),\qquad
  A_*=\ell((a-1)r-m_*) .
\]
Then for \(T=L,M\),
\[
 q\,\#\{i:p\mid\Delta_i^T\}\ge A_*
        \quad (p\mid Q),\qquad
 q\sum_i\log\Delta_i^T\ge A_*\log Q .                                 \tag{4}
\]
The constants can be chosen separately for each prime in the first assertion.

Both bounds apply to integral circuit presentations and to arbitrary rational numerical matrices in place of \(Y_s\otimes\rho(s)\) on the listed labels, with the corresponding square size.
If (1) holds up to an additive error of rank \(e\) over \(F\) after applying \(\Phi\), use \(A_*-2e\) in place of \(A_*\) throughout, including in the lower bound \(A_*/2\) in (3).
With an upper triangular right side having \(Y^\rho\) first and \(B\) last, only the bound for \(M\) is asserted.
With \(B\) first and \(Y^\rho\) last, only the one for \(L\) is asserted.
These variants concern only (3) and (4).

Under the assumptions \(q=1\), \(h_0=RI_0\) and fixed \(b\), \(a=I_0\) eventually since \((I_0-1)(R+1)=RI_0-(R-I_0+1)\).
Thus each tested change needs rank at least \(c' n P^{j\cdot10^{-9}-10^{-6}}\) outside the indicated products, simultaneously for all the primes.
The log sum in (4) for each side is at least \(c'' n P^{1+j\cdot10^{-9}-10^{-6}}\).
In particular a product of changes invertible over the indicated Laurent ring, interspersed with shears of total off-diagonal rank smaller than the rank bound (3), cannot serve as either tested change, even with arbitrary prime powers in the shears and a final constant factor on the right.
Replacing those shears by identities changes the product by at most their total off-diagonal rank, by telescoping.

For equal weights and any \(m\ge2\) there is a torsion-free overgroup with all the characters extending, \(q=1\) and \(Y=1-g\) for \(g^m=z\), realizing (1) with \(D=mn\).
Both distances in (3) can be at most \(\ell((I_0+1)r+m_*)\) for every table prime at once.
Nevertheless \(\mathcal P(Y)=0\).
The changes cancel the entire negative logarithm.
Whether the net cost can stay below the loss by a fixed proportion is open.
The rank obstruction also leaves open overgroups with too few extendible characters and comparisons of small spectral subspaces without such algebraic kernel transport.
It gives no answer to either torsion-free question.

## Argument

### Keeping several coordinates fixed

Use the [direction choices and cycle count of C1108](Yin_C_A1108_v1.md#partitions-and-their-incidence-graphs), with all the dyadic parameters zero for the first \(j\) coordinates.
Take the same length \(N\) as in the selected construction.
In both versions \(N=O(s)<P\) eventually.
All points of a simple cycle of length \(2l\), \(l=2,3\), share the first \(j\) spatial coordinates.
There are \(O(P^{j+(21-j)l})\) point lists, saving \(P^{20-j}\) if a diagonal line occurs since its endpoints agree in the remaining spatial coordinates too.
Consecutive lines have different colors, so all \(l\) colors differ, and at most one is diagonal.
Each off-diagonal line through two of the prescribed points specifies its remaining direction coordinates uniquely at its prime.
The joint probability for \(b'\) such lines is \(O(P^{-(20-j)b'})\) by independence over block pairs and remaining coordinates and the bound for up to three primes in one pair.
Counting the endpoint block and colors, the expected total cycle count in the two families of incidence graphs is at most
\[
  C P^j R \sum_{l=2}^3 (1+PR)^l P^l
                =O(P^{j+6+4\cdot 10^{-6}}).
\]
Choose directions by finite search and delete every off-diagonal line on any such cycle.
Each cycle contributes at most three deletions.

There are \(N\) correction positions per deleted line per sheet.
Consequently the **total** correction width over all tables per copy is \(O(SP^{j+7+4\cdot10^{-6}})=o(r)\), since \(j+7+4\cdot10^{-6}\le 20.000004<21(1-10^{-9})\).
The main width \(m_0=SN(16P)^{20}\) is unchanged and \(m_0/(Rr)=O(P^{20\cdot10^{-9}-10^{-6}})\).
In [the cost of C1108 (17)](Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix) the correction width is multiplied by a bit bound \(O(P^{0.9}\log P)\).
The new contribution is \(o(RrP^{1-10^{-8}})\).
In [the logarithm](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) it is multiplied by at most \(\log Q\), again giving \(o(RrP)\).
These are the only costs requiring the old bound on the number of deletions, also for the [equal weights](Yin_C_A2801_v1.md#line-identities-and-integral-division).
The width estimate preserves the bound on the matrix size and hence on the cost of the final common multiplier.

The arithmetic identities (8)–(13) of C1108 only use that the lines and their active sites have the given form and that the extra positions cancel the deleted contributions.
As in [C2820](Yin_C_A2820_v1.md#directions-with-first-coordinate-zero), omit wrap bits and displacements on the fixed coordinates.
Keeping them unchanged at all steps leaves the original box bounds and uses only the other displacement formulas.
The assigned routes remain in the original lists with arbitrary omissions allowed, each position still recording its roles, time and spatial indices.
Thus the [partial matching, recovery of C1110 and link argument](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms) are unchanged.
The tip incidence graphs now have the required girth, the sheet difference still determines the off-diagonal prime and no pairs are repeated at the auxiliary apex.
[C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) gives the same conclusions about \(H,z\) and \(H/\langle z\rangle\).

For [the characters](Yin_C_A2820_v1.md#the-character-on-the-auxiliary-edges), every line sees just one tuple of first \(j\) spatial coordinates.
The difference of the assigned point values gives the required line value, including zero on the diagonal, since \(z\) has value zero.
Every auxiliary position determines its block and the same tuple throughout its copies, and the difference across an assigned pair again gives the line value.
These are all the face constraints.
The \(bq\) further equations on extensions are homogeneous with integral coefficients on the chosen list of independent extensions.
Solving over \(\mathbb Q\) and clearing denominators preserves independence of the resulting arrays.
The block representation \(\Phi\) is multiplicative by cancellation of the intermediate coset representative.

### Determinant of the twist

For left convolution, the unitary taking the fibre at \(g\) to itself by \(\rho(g)^{-1}\) conjugates each twisted shift to the ordinary shift on \(D\) copies.
Indeed \(\rho(sg)^{-1}\rho(s)\rho(g)=I\), and the fibre at the identity stays fixed.
Thus with summed group trace and zero omitted, \(\mathcal P(Y^\rho)=D\mathcal P(Y)\), also for a divergent logarithm.
This is the regular absorption calculation used in [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks).
Embeddings preserve the regular singular measures by decomposition into right cosets.
Since \(X\) is injective and the changes are invertible, the resulting map and its summands are injective.
[Determinant multiplication as in C2814](Yin_C_A2814_v1.md#the-two-normalizations) gives (2) and finiteness.
There are only finitely many signed entry patterns under the two bounds on \(Y\), using a letter for each distinct label.
The restricted direct product for a recurring pattern is torsion-free and preserves all those singular measures.
In a gate presentation the unit triangular pivot and integral shears used to eliminate the gates contribute zero logarithm.

### Comparing two reductions

For a subspace over a discretely valued field reduce the intersection with the coordinate lattice, as in [C2225](Yin_C_A2225_v1.md#primitive-lattices-and-lost-dimensions).
Dimension is preserved.
Indeed choose any full column basis and a maximal minor of least valuation, and change the basis so that its selected rows form the identity.
Every entry is integral by the ratios of minors, and the zero subspace needs no choice.
The selected rows recover every coefficient, so the new columns are a lattice basis and stay independent.
Inclusions persist, and projection to any fixed coordinate set cannot increase rank on reduction by the minors test.

Write
\[
           \partial(E,F')=\dim E+\dim F'-2\dim(E\cap F')
\]
for subspaces in a common ambient space.
The triangle inequality follows by intersecting the two intersections inside the middle space.
Reduction does not increase this distance since the reduced intersection lies in the intersection of the reductions.

**Definition.**
Starting over \(F\), take the following two paths to \(\mathbb F_p\).

* First reduce successively at \(x_1=1,\ldots,x_h=1\) by the valuations of \(x_i-1\), then reduce at \(p\).
* First reduce at \(p\) by the minimum valuation of the coefficients of a polynomial, extended to quotients by subtraction.
  Multiplicativity follows by reducing polynomials with unit content over \(\mathbb F_p\).
  Then reduce at the same variables in the same order.

For \(E\subset F^{N'}\), denote the two resulting subspaces by \(E_1,E_2\) and set \(j_p(E)=\partial(E_1,E_2)/2\).
A constant subspace has \(j_p=0\).
For \(U\) as in the definition of \(d_p\), both \(U\) and its inverse are integral at every step and their final values are the same in both orders.
Consequently \(j_p(UE)=j_p(E)\).
If \(E_0\) is constant and \(A\) is invertible, then
\[
                    j_p(A E_0)\le 2d_p(A).                            \tag{5}
\]
Indeed \(A E_0\) and \(U C E_0\) agree on the image of the vectors in \(E_0\) killed by \(A-U C\).
Their distance is at most \(2d_p(A)\) for a minimizing choice.
The two reductions of \(U C E_0\) agree because \(C E_0\) is constant, proving (5) by the triangle inequality.
A perturbation of a matrix by rank \(e\) changes its kernel by distance at most \(2e\), by restricting the perturbation to either kernel.
Its \(j_p\) can therefore change by at most \(2e\).

We also need a version without a rank approximation.
Suppose that outside \(b'\) coordinate indices the columns of \(A\) and corresponding rows of \(A^{-1}\) are Laurent polynomials over \(\mathbb Z_{(p)}\).
Let \(W\) be the coordinate space on the remaining good indices.
Then
\[
                            j_p(A E_0)\le b' .                           \tag{6}
\]
Indeed \(A|_W\) has an integral Laurent left inverse given by the good rows.
At each reduction step the integral vectors in \(A(E_0\cap W)\) are precisely the images of the integral vectors in \(E_0\cap W\), by that left inverse.
This continues to hold after each step, since the left inverse identity persists.
Thus the two final spaces obtained from \(A(E_0\cap W)\) agree, and are contained in both reductions of \(A E_0\).
Their codimension in each is at most \(b'\), proving (6).

For (1), the right kernel after applying \(\Phi\) is constant because \(\Phi(B)\) is invertible and \(\Phi(Y^\rho)\) is constant.
Then the column kernel of \(\Phi(X\oplus I)\) is the image of that constant space by \(\Phi(M)\).
For the transposed equation the corresponding change is \(\Phi(L)^{\mathsf T}\).
The same reasoning applies to the asserted ends of triangular outputs, since the auxiliary input coordinates in the relevant kernel have to vanish.
Thus it suffices to prove a lower bound for \(j_p\) of each input kernel.
A rank error on the evaluated equation costs at most \(2e\) in each such comparison.
Adding identity summands and applying the [integral gate elimination](Yin_C_A2814_v1.md#the-two-normalizations) have no effect on \(j_p\), since the shears and their inverses evaluate to integral Laurent matrices.
For (4) we may replace \(\Phi(M)\) by \(\Phi(M C_M)\), adjusting the constant subspace by \(\Phi(C_M)^{-1}\).
Likewise replace \(\Phi(L)^{\mathsf T}\) by \(\Phi(C_L L)^{\mathsf T}\).
When \(p\nmid\Delta_i^T\), all \(q\) corresponding columns and inverse rows of the tested matrix satisfy the integrality condition in (6), because \(\Phi\) uses integral Laurent monomials.
Thus (6) applies with \(b'=q\,\#\{i:p\mid\Delta_i^T\}\).
The second bound of (4) follows from the first by summation with weights \(\log p\), since \(Q\) is squarefree.

### Evaluating the input kernels

First, every finite quotient of \(H\) kills \(z\).
Indeed, in [C1108 (13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), or with [the modified weights](Yin_C_A2801_v1.md#line-identities-and-integral-division), clear denominators and reduce at a table prime \(p\) belonging to table \(g\).
Use \(D_{\rm grid}\) for the diagonal of grid weights times line labels, denoted by \(D\) in C1108, to distinguish it from the representation degree.
For one copy this gives
\[
               U_g V_g=-(Q_g/Q)(1-z)D_{\rm grid}\pmod p ,
\]
where \(Q_g/Q\) is a unit at \(p\) and the diagonal \(D_{\rm grid}\) is invertible modulo \(p\), since the grid weights are one or signed binomials of order less than \(p\).
In a finite quotient of order \(f\) where \(z\) has order \(t>1\), its regular permutation gives \(1-z\) rank \(f(1-1/t)\), by counting cycles even in characteristic \(p\).
The displayed product factors through \(m_g f\) coordinates, hence would require \(m_g f\ge Rr f/2\), impossible since \(m_g=o(Rr)\) by [the main width bound](Yin_C_A1108_v1.md#parameters-and-the-split-weights) and \(m_*=o(r)\).

Thus \(z\) belongs to the core of every finite-index subgroup of \(G\).
Also each \(\chi_a(g_l^{-1}zg_l)\) vanishes, by taking the finite-index kernels of \(\chi_a\) modulo every positive integer inside \(K\), and then their cores in \(G\).
It follows that \(\Phi(z)=I_q\).
The Schur complement in C1108 (13) therefore vanishes exactly under \(\Phi\).
For one copy the column kernel is the graph over the outer coordinates \(w\) of
\[
                  w\longmapsto
                       \big(-Q_{g'}^{-1}\Phi(V_{g'})w\big)_{g'} .    \tag{7}
\]
For the transposed matrix replace the evaluated \(V_{g'}\) by the transposes of the evaluated \(U_{g'}\).
The common nonzero scalar multiplier does not enter either kernel.

For a graph (7), reduction at \(p\) projects on the outer coordinates precisely to the kernel of \(\Phi(V_g)\bmod p\) over the residue field in use.
All other denominators are units at \(p\), and \(Q_g\) has valuation one.
Thus an integral \(w\) gives an integral vector in the graph exactly when its residue lies in that kernel, and any such residue can be lifted.
On the first path, setting the variables equal to one simply evaluates (7) since the identity rows of the graph basis persist and its denominators are constants.
On the second path, the projection rank after the initial reduction can only decrease further.
Consequently \(j_p\) of the graph is at least
\[
 \operatorname{rank}_{\mathbb F_p(x)}(\Phi(V_g)\bmod p)
  -\operatorname{rank}_{\mathbb F_p}(\Phi(V_g)|_{x=1}\bmod p).         \tag{8}
\]
Indeed the two final subspaces have equal dimension, and the difference in ranks of any projection is at most the codimension of their intersection in either one.
The same applies to \(U_g\) on the other side.

The first coset \(K\) is fixed by \(H\), so its coordinate is a direct summand in these evaluations of the data matrices.
All other cosets together contribute a nonnegative difference in (8) by specialization of minors.
On the first coset the second rank is at most \(r+m_*\) by [C2815](Yin_C_A2815_v1.md#at-a-single-table).
For the generic rank put
\[
         A_{u,i}=\prod_{a'=1}^h x_{a'}^{v^{a'}_{u,i}}\qquad
                  (0\le u<R,\ 0\le i<I_0).
\]
The exponents of its entries span dimension \(h\) over \(\mathbb Q\).
Thus the entries include \(h\) algebraically independent monomials over \(\mathbb F_p\), since distinct products in independent exponents never collide.
A matrix of rank \(t\) has all entries rational in the union of \(t\) rows and \(t\) columns at a nonsingular minor, by solving with this minor.
That union has \(t(R+I_0-t)\) entries.
Hence \(\operatorname{rank} A\ge a\), also for the matrix of reciprocal monomials.

In [the interval computation of C2820](Yin_C_A2820_v1.md#separating-the-intervals), retain only the \(I_0\) boxes, all inside \([p]^j\), with \([d']=\{0,\ldots,d'-1\}\).
After undoing the sheet shifts, the block vectors on box \(i\) are the column \(A_{\cdot,i}\) for the transposed \(V_g\) and its entrywise reciprocal for \(U_g\), up to nonzero scalars.
The grid rows on each box span dimension \(s^{21}\).
Every one of the first \(j\) coordinates runs over \(2s-1\) residues, which detect all polynomials of degree at most \(2s-2\).
The \(s\) grid polynomials in that coordinate are independent by evaluation on \([s]\).
The product assertion follows by taking tensor products of the full row spans.
The other spatial coordinates and time can be restricted to \([s]\) to give their coordinate vectors with nonzero weights.
Taking all \(S\) sheets therefore gives rank at least \(ar\) on that coset for each matrix.
Thus (8) gives the lower bound \((a-1)r-m_*\) per copy.
Both reductions commute with direct sums by the coordinate lattices, so \(j_p\) adds and is at least \(A_*\).
The estimates (5) and (6), with the rank error comparison when needed, prove (3) and (4).
For \(q=1\), \(h_0=RI_0\) and fixed \(b\), the displayed powers of \(P\) in the statement follow from \(a=I_0\asymp P^{j\cdot 10^{-9}}\), \(R\asymp P^{10^{-6}}\) and \(\log Q\asymp P\).

### A central root at the required rank and its real loss

Choose an integer \(m\ge2\) and set
\[
 G=(H\times\mathbb Z)/\langle(z,-m)\rangle,\qquad
                  g=[(1,1)] .
\]
Then \(H\) embeds by the first factor, \(g^m=z\), and \(G/\langle g\rangle\cong H/\langle z\rangle\) is torsion-free by [the triangular presentation of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations).
A relation \((1,k)=(z^j,-mj)\) forces \(j=0\) and \(k=0\), so \(g\) has infinite order and \(G\) itself is torsion-free.
Take \(K=G\).
Every array character extends with value zero on \(g\).
For \(Y=1-g\) choose \(\rho\) trivial on \(H\), sending \(g\) to \(n\) copies of the cyclic permutation of \(m\) positions.
This respects the defining relation and has \(D=mn\).
The block \(I_m-g C_m\) for the cyclic permutation matrix \(C_m\) reduces by integral elementary operations and permutations to \(1-z\) and \(m-1\) identity entries.
Indeed the equations on all but the first row eliminate successive variables by \(w_i=g w_{i-1}\), leaving \(w_1-g^m w_1\).
Every such operation evaluates to a constant under our characters.

In one copy of the input let \(B_*=\bigoplus_{g'} Q_{g'}I_{m_{g'}}\), using the concatenated factors \(U,V\) of C1108.
Multiply on the left and right respectively by
\[
       L_0=\begin{pmatrix}I&0\\-U B_*^{-1}&I\end{pmatrix},\qquad
       M_0=\begin{pmatrix}I&-B_*^{-1}V\\0&I\end{pmatrix}.
\]
The two resulting diagonal blocks are \(D_0 B_*\) and \(D_0(1-z)D_{\rm grid}/Q\), with \(D_0\) the common multiplier.
Multiply on the left by their normalizing factors \((D_0 B_*)^{-1}\) and \((Q/D_0)D_{\rm grid}^{-1}\) respectively.
These evaluate to constants, since the diagonal line labels have character zero.
After adjoining sufficient identities and the inverse of the cycle elimination we obtain (1) with \(B\) an identity block.
The constants occur on the right of \(\Phi(M_0)\) and of \(\Phi(L_0)^{\mathsf T}\) in the two changes tested by (3).

For every table prime both \(d_p\) in (3) are at most
\[
                         \ell\big((I_0+1)r+m_*\big).                  \tag{9}
\]
To see this, in the shear involving \(V\) only the rows of table \(g'\) containing \(p\) can have a denominator at \(p\).
In \(\Phi(V_{g'})\) replace the main sheet stack by its prescribed reduction \(C_p^{\mathsf T}\) from [C1108 before (10)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed), retaining the integer grid rows and the point monomials.
Keep the correction rows unchanged.
This gives an integral Laurent lift of the reduction with rank at most \((I_0+1)r+m_*\) over \(F\).
After undoing the sheet shifts, the same grid rows carry at most \(I_0+1\) different block vectors, counting the all-ones vector beyond the boxes.
For each block vector the span has dimension at most \(s^{21}\) per sheet.
The transpose calculation for \(U\) uses the prescribed stack \((Q_{g'}/p)w_p M_p C_p\) with the common mask, yielding the same bound.
Subtract these lifts from the corresponding numerators before dividing by \(Q_{g'}\).
The resulting shears and their inverses are integral Laurent matrices at \(p\), and the changes in rank distance are bounded by the ranks of the subtracted lifts.
Summing over copies gives (9).

Here \(\mathcal P(1-g)=0\) by [the circle integral](Yin_C_A0791_v1.md#the-grid-in-the-original-matrix).
Even taking \(m=o(P)\), so \(D=o(nP)\), the net contribution of the changes in (2) is exactly \(-\mathcal P(X)\).
On the \(n\) outer coordinates the normalization by \(Q\) alone contributes \(n\log Q\).
Both shears have logarithm zero by [the triangular determinant formula](../audits/literature/HS07/Yin_U001.md#block-trace-weights), despite their necessary ranks at the primes.
The example meets the rank requirement up to a constant factor and loses the entire negative logarithm.

## Current assessment

[Selected decision](#decision-reviewed-twisted-changes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arithmetic inputs, determinant transfer, simultaneous rank and denominator bounds on each side, stability under rank errors, and a torsion-free example. |
| argument | [Argument](#argument) | Cycle count with stationary coordinates, comparison of two reductions, ranks on boxes and cyclic elimination. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Full circuit, prime splitting, directions, grid and table factors, and determinant calculation with original weights. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal grid weights, line lengths and corresponding changes to all circuit and determinant estimates. |
| dependency | [C2820](Yin_C_A2820_v1.md#decision-reviewed-stationary-coordinate) | Stationary routing, auxiliary characters and separation of the grid rows. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Auxiliary recovery, girth and cost with arbitrary omissions. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Torsion-free triangle group, infinite central generator and torsion-free central quotient. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Determinant comparison, gate elimination and passage to one template. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | Augmentation rank bound on the main columns and rows of a table. |
| support | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Absorption of the twist in the regular representation. |
| support | [C2821](Yin_C_A2821_v1.md#decision-reviewed-liftable-kernels) | Earlier comparison at the augmented kernel. |
| support | [C2225](Yin_C_A2225_v1.md#decision-reviewed-minor-dispersion) | Reduction of a subspace using its integral lattice. |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Circle integral for an infinite-order element. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Triangular determinant formula with the summed trace. |

### Decision reviewed-twisted-changes

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:13 |
| status | proved |
| reason | Both tests hold on each side under the stated extension hypothesis, including the enlarged number of stationary coordinates. The cyclic realization shows why neither estimate alone secures a net logarithmic gain. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arithmetic inputs, determinant transfer, simultaneous rank and denominator bounds on each side, stability under rank errors, and a torsion-free example. |
| argument | [Argument](#argument) | Cycle count with stationary coordinates, comparison of two reductions, ranks on boxes and cyclic elimination. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Full circuit, prime splitting, directions, grid and table factors, and determinant calculation with original weights. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Equal grid weights, line lengths and corresponding changes to all circuit and determinant estimates. |
| dependency | [C2820](Yin_C_A2820_v1.md#decision-reviewed-stationary-coordinate) | Stationary routing, auxiliary characters and separation of the grid rows. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Auxiliary recovery, girth and cost with arbitrary omissions. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Torsion-free triangle group, infinite central generator and torsion-free central quotient. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Determinant comparison, gate elimination and passage to one template. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | Augmentation rank bound on the main columns and rows of a table. |
| support | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Absorption of the twist in the regular representation. |
| support | [C2821](Yin_C_A2821_v1.md#decision-reviewed-liftable-kernels) | Earlier comparison at the augmented kernel. |
| support | [C2225](Yin_C_A2225_v1.md#decision-reviewed-minor-dispersion) | Reduction of a subspace using its integral lattice. |
| dependency | [C791](Yin_C_A0791_v1.md#decision-reviewed-cost) | Circle integral for an infinite-order element. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Triangular determinant formula with the summed trace. |
| review | [R2928](../audits/reviews/Yin_R_A2928_v1.md#finding) | Independent review of the construction and costs, the determinant comparison, the rank and denominator estimates and the cyclic example. |

I made the reference in the shear consequence explicit as (3), the rank bound tested by telescoping in [R2928](../audits/reviews/Yin_R_A2928_v1.md#the-two-reductions-and-the-estimates).
The intervening logarithmic bound concerns coordinate denominators and has no such use.
