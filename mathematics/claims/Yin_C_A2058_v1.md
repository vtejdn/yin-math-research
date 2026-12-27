---
author: Yin
---

# Translated lattice boxes in the Fourier support of a rational function

The product test in [C2056](Yin_C_A2056_v1.md#a-test-for-a-longer-list) asks for infinite sets in two virtually abelian groups.
The actual coefficients of a kernel projection impose more than infinitude.
One can require **one rectangle whose two sides each contain arbitrarily large translated boxes with fixed steps**.
The steps on a side may span a proper subgroup of that side's ambient lattice.
Both the steps and the affine lattice in which the boxes lie can be kept fixed.

I obtained the argument for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), and for the study of outputs on abelian cosets in [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The ingredient is a dimension bound on the space of polynomial multiples of translates.
It holds for the actual two-sided Fourier coefficients, even when the denominator has zeros on the torus.

## Statement

For a free abelian group of rank \(r<\infty\), use additive coordinates \(\mathbb Z^r\) and its dual torus with Haar probability.
If \(f\) is integrable and agrees almost everywhere with the quotient of two Laurent polynomials with nonzero denominator, let \(a(n)=\widehat f(n)\).
If \(a\) has infinite support, there are a point \(n_0\in\mathbb Z^r\) and a subgroup \(L\le\mathbb Z^r\) of positive rank such that
\[
  \boxed{\quad\text{for every finite }F\subset L\text{ some }v\in L
       \text{ satisfies } a(n_0+v+h)\ne0\quad(h\in F).\quad}         \tag{1}
\]
Equivalently the support contains translates within \(n_0+L\) of boxes of all sizes in one basis of \(L\).
Call a set with this property thick in that coset, referring only to its intersection with the coset.
In particular arbitrarily long arithmetic progressions with one common nonzero step occur.
The assertion does not require the coefficient on an entire infinite progression to be nonzero.
A fraction depending on just the first coordinate in ambient rank at least two, for instance \(1/(2-z_1)\), shows why full ambient rank need not hold.

Consider next two finite vectors \(a(x),b(y)\) of such coefficient sequences, on possibly different lattices, and a complex bilinear form \(\beta\).
For
\[
                     T(x,y)=\beta(a(x),b(y))
\]
suppose the nonzero positions are not contained in the union of finitely many rows and finitely many columns.
Let \(S\) be any additional set of forbidden positions with finite intersection with every row and every column.
Then there are sets \(E,F\), each thick in a coset of a positive-rank subgroup of its respective lattice, such that
\[
       \boxed{\quad T(x,y)\ne0,\qquad(x,y)\notin S
                             \quad(x\in E,\ y\in F).\quad}            \tag{2}
\]
One may first delete any specified finite sets of rows and columns.
The assertion is unchanged by multiplying the array by any nowhere zero function of the two indices.

For the application keep the notation and hypotheses of [C2056](Yin_C_A2056_v1.md#statement) up to its entrywise test, with no bound on the number of infinite quotient subgroups.
Use the normal free abelian lattices \(Y_i\le B_i\) there.
For each entry \(ab\) replace \(D_{ab}\) by the set \(D'_{ab}\) of pairs \((i,j)\in E_{ab}\) with
\[
       EF\subseteq\bigcup_{(s,t)\in E_{ab}\setminus\{(i,j)\}} B_sB_t
\]
for some \(E\subseteq B_i,\ F\subseteq B_j\) each thick in a right coset of a positive-rank subgroup of \(Y_i,Y_j\) respectively.
In multiplicative notation for the first side this means that \(E\) contains \(vDg\) for each finite \(D\subset L\) with some \(v\in L\), for one fixed \(L\le Y_i\) of positive rank and \(g\in B_i\).
The same convention applies on the second side.
All the conclusions of C2056, including the integer summed trace and the formal selfadjoint lift, hold if at each entry with \(D'_{ab}\ne\varnothing\) there are \(i_0,j_0\) such that
\[
               (i,j)\in D'_{ab}\ \Longrightarrow\
                          i=i_0\ \text{or}\ j=j_0 .                  \tag{3}
\]
In particular a failure of integrality under the cover and intersection assumptions requires rectangles with this extra property.

## Argument

### Polynomial multiples of shifts

For a finite vector \(a\) of sequences on \(\mathbb Z^r\), put
\[
 \mathcal L_N(a)=
    \operatorname{span}_{\mathbb C}
       \{ n^\alpha a_j(n+h):|\alpha|_1\le N,\ |h|_\infty\le N,\
                                               j\text{ a coordinate}\}.
\]
We will use
\[
                        \dim\mathcal L_N(a)=O((1+N)^r).             \tag{4}
\]
For a finite list it suffices to check this for each member.
It is preserved by fixed linear combinations.

We first verify (4) for a single integrable quotient \(f=P/Q\).
Let \(Q^*\) be the Laurent polynomial equal to the complex conjugate of \(Q\) on the torus.
For a real parameter \(s>0\) take the coefficients of
\[
                          f_s=f\,|Q|^{2s}.
\]
For \(s>N+2\) real, this is \(C^N\), since off the zero set it is
\(P Q^* (Q Q^*)^{s-1}\), which extends with that regularity by the positive-part power on the real line.
The zero set is Haar null by induction on the number of variables and the one-variable root bound.

A translate of the coefficient sequence is obtained by multiplication of \(f_s\) by a monomial, and multiplication of coefficients by \(n_j\) is differentiation by \((1/\mathrm i)\partial_{\theta_j}\) in angular coordinate \(j\).
Consequently all the functions representing \(\mathcal L_N(\widehat f_s)\), after removing the common factor \((Q Q^*)^{s-1-N}\), are Laurent polynomials supported in one box of side \(O(1+N)\).
Indeed each differentiation either differentiates the current Laurent numerator or contributes one derivative of \(Q Q^*\), and raising all terms to the same denominator costs at most \(N\) factors of \(Q Q^*\).
The initial shift costs at most \(N\) in each direction.
This proves (4) with a constant independent of \(s>N+2\).

For complex \(s\) with \(\operatorname{Re}s>0\), every individual coefficient is holomorphic by integration, since positive real powers of \(|Q|\) times any fixed power of its logarithm are bounded on compact parameter sets in this half-plane.
Every finite minor violating the bound in (4), formed by evaluating the generating list at finitely many indices, vanishes for real \(s>N+2\), hence throughout the half-plane.
Taking \(s\downarrow0\) on the real line gives the same vanishing for \(f\) by dominated convergence.
Finite independent lists of functions have independent evaluations on some finite set, since all the evaluations span the dual of the finite span.
This proves (4) without differentiating the possibly singular original quotient.

### Affine restrictions

Condition (4) passes to a translate of a rank \(s\) sublattice, with exponent \(s\).
First use the coordinate plane given by \(n=(m,l)\) with \(l=0\in\mathbb Z^{r-s}\).
Take a basis of the restricted \(\mathcal L_N\) from its generators.
For each fixed \(l_0\in\{0,\ldots,N\}^{r-s}\), lift those generators to the full lattice using shift \((h,-l_0)\) and the original polynomial in \(m\).
Multiply by the product of the univariate Lagrange polynomials equal to the indicator of \(l_0\) on this finite box of \(l\)'s.
The degrees are at most \(N+(r-s)N\).
On all the planes in this box the lists are independent together, by testing one plane at a time.
Thus their total size is \((N+1)^{r-s}\) times the restricted dimension, proving the bound.
Translations and changes of integer basis preserve (4), since they change the bounds on shifts and degrees at most by a constant factor with an additive constant.
By the integer basis theorem for subgroups of a finite-rank free abelian group this covers all primitive sublattices.
Restriction to a further full-rank sublattice in the chosen coordinates preserves the bound too, since its shifts have size \(O(N)\) and its coordinate polynomials are restrictions of polynomials of the same degree.

### Finding a lattice on which the support is dense

Use the Zariski topology over \(\mathbb C\).
We use finite decomposition into irreducible components by [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
In a closed set obtained as the closure of a set of points, the points on any component away from the others are dense in that component.
This follows by testing the relatively open sets disjoint from the other components.
In particular a finite union of proper closed subsets of an irreducible component cannot cover it.

Let \(c\) be a scalar sequence satisfying (4) with infinite support.
In the closure of its support choose an infinite irreducible component \(C\) maximal under inclusion up to lattice translations.
To justify the choice, a component contained in its own translate by \(h\) equals that translate.
Indeed it then contains, from each of its points, the whole sequence of nonnegative translates by \(-h\).
Every defining polynomial vanishes on the full complex line in that direction by the one-variable root bound if \(h\ne0\).
Thus inclusions up to translates form a partial order after identifying translates.

Let \(L=\{h\in\mathbb Z^r:C+h=C\}\) have rank \(s\).
The same line argument gives invariance under the complex span of \(L\).
In particular \(L\) is primitive.
Take integer coordinates making \(L\) the first \(s\) axes.
The projection of \(C\) on the other axes must be a point.
Otherwise at least one of the other coordinates, say \(z\), takes infinitely many values there by irreducibility.
On each translate of \(C\), polynomials in the first \(s\) coordinates and \(z\) are independent as polynomial functions, since each attained \(z\) permits all first coordinates.
In particular their monomials of total degree at most \(N\) give \(\binom{N+s+1}{s+1}\) independent restrictions.

Take all shifts \(h\) with first \(s\) coordinates zero and remaining coordinates in \(\{0,\ldots,N\}\).
The \(C-h\) are distinct.
For a fixed shift \(h\), a different shift \(h'\) can have some component of the shifted support closure containing \(C-h\) only in case of equality with it, by maximality.
For each original component there is at most one such \(h'\), by the definition of \(L\).
Selecting a shift and discarding all the other shifts with these coincidences therefore leaves a list of size at least a constant times \((N+1)^{r-s}\) with no such inclusions in either direction.
Indeed any equality \(C-h=C'-h'\) gives the displacement \(h'-h\) uniquely in the last coordinates for \(C'\), and in the other direction its negative.
Discard both displacements at each selection.

For each selected shift multiply \(c(n+h)\) by the displayed monomials.
Together these sequences are independent.
On \(C-h\) away from the other shifted closures only this list can contribute, and there is a dense set of points there with \(c(n+h)\ne0\).
Thus every vanishing combination gives a zero polynomial on this translate in the indicated coordinates.
The lower bound of order \(N^{r+1}\) contradicts (4).
We conclude that \(C\) is a translate of the complex span of \(L\) through an integer point.
It is infinite, so \(s\ge1\).
On the corresponding affine lattice the support is Zariski dense.

### Shift maps on the graph of a sequence

Now work in coordinates on any positive-rank affine lattice, with a vector \(a(n)\), \(n\in\mathbb Z^s\), satisfying (4) there with exponent \(s\).
Identify scalar sequences agreeing off the zeros of a nonzero polynomial in \(n\).
The resulting classes form a vector space over \(\mathbb C(n_1,\ldots,n_s)\) by assigning arbitrary values where a denominator vanishes.
The integer translations act invertibly and semilinearly.
The span of the classes of all translates of all coordinates is finite dimensional.
Indeed for any \(m\) independent translates with maximum shift size \(H\), their products by monomials of total degree at most \(N\) are independent, so
\[
           m\binom{N+s}{s}\le\dim\mathcal L_{N+H}(a).
\]
Letting \(N\to\infty\) bounds \(m\) independently of the shifts.
This is the several-variable use of a shift span as in [C1373](Yin_C_A1373_v1.md#a-uniform-bound-on-consecutive-zeros).

Choose basis sequences from those translates and put them into a column \(v(n)\).
For each \(h\in\mathbb Z^s\) there are rational matrices satisfying
\[
                  v(n+h)=M_h(n)v(n),\qquad a(n)=B(n)v(n)              \tag{5}
\]
off a proper polynomial zero set depending on \(h\).
Invertibility and the composition rule for the matrices \(M_h\) hold as rational identities by uniqueness of the basis coordinates and the shift laws.
The zero-dimensional span causes no difficulty, with \(a(n)\) then zero off a proper algebraic set.

Take the closure of the graph \((n,v(n))\).
Consider just the components whose projections to the index coordinates are Zariski dense.
There is at least one, since a finite union of proper polynomial zero sets cannot contain \(\mathbb Z^s\), by successive one-variable interpolation.
Each shift permutes these components by the rational coordinate map
\[
                     (z,v)\longmapsto(z+h,M_h(z)v).
\]
Indeed on removing from the base the exceptional algebraic sets for both directions, the poles, and the closures of the projections of the other components, this is an isomorphism between the corresponding open sets of the graph closure.
Take the open set in the source and its translate in the target, imposing all the indicated restrictions on both.
The maps identify the actual graph points there by (5), hence their closures in those open sets.
Every component with dense projection meets the open set densely.
This proves the permutation assertion and composition is preserved by the same restriction to common open sets.

A finite-index sublattice fixes all those components.
On any one such component \(C_0\), for any nonempty relatively open subset \(O\) and any finite set of shifts in this sublattice there is an actual graph point whose translates by **all** the shifts belong to \(O\).
Indeed impose the finitely many inverse images of \(O\), with the open domains where (5) holds.
The resulting intersection is open dense by irreducibility and contains actual points by density.
One may also require avoidance of any prescribed finite set of indices before and after the shifts, since \(s\ge1\).

If \(a\) is a scalar with Zariski dense support, at least one of these components has \(B(z)v\) not identically zero.
Otherwise all nonzero terms would lie over a finite union of proper algebraic subsets.
Use its nonvanishing open set in the assertion just proved.
The translates have starting points in finitely many residue classes of the fixing sublattice.
Applying the assertion to increasing boxes and keeping one residue occurring for unbounded sizes yields (1).
The affine restriction and the preceding component argument apply to every infinitely supported scalar sequence satisfying (4), so this covers the original Fourier coefficients.

### Keeping a single rectangle

For the vector \(a\) take the span \(V\) of all values of the rational maps \(B(z)v\) on their regular open domains in the components just used, for all positive-rank affine lattice restrictions.
Every linear functional killing \(V\) kills all but finitely many \(a(x)\).
Otherwise its evaluation on the vector sequence is a scalar satisfying (4) with infinite support.
The affine component argument gives a restriction with dense support, so on at least one of the corresponding components the functional on \(B(z)v\) is nonzero.
This is a contradiction.
Taking a finite basis of the annihilator of \(V\) now shows \(a(x)\in V\) for all but finitely many \(x\).
Define \(W\) for \(b\) in the same way.

The absence of support on a strip of finitely many rows and columns implies that \(\beta\) is nonzero on \(V\times W\).
By bilinearity choose one component for each vector sequence, with its own affine restriction and fixing sublattice, and regular values \(v_*,w_*\) from these two components with \(\beta(v_*,w_*)\ne0\).
On the row component write \(v'\) for the value of its rational map, and on the column component write \(w'\) for the other value.

Choose a translated row box requiring \(\beta(v',w_*)\ne0\) throughout.
Choose a translated column box requiring both \(\beta(v_*,w')\ne0\) and nonvanishing against each of the chosen row values.
The column conditions hold at the chosen point giving \(w_*\), so they define a nonempty open set after restricting to regular domains.
In choosing the next row box require all earlier column tests as well.
They hold at the point giving \(v_*\).
Continue alternately with increasing sizes.
At each step exclude previously used indices, any initially deleted rows or columns and all positions forbidden by the finitely many earlier opposite indices.
This costs only finitely many indices by the hypothesis on \(S\).
The graph assertion therefore supplies every box.
Retain arbitrarily large boxes from one residue class on each side as above.
The unions of those boxes satisfy (2) with fixed steps and cosets, including every pair taken from different stages.

### The projection on each central character

Use [C2056 (4)–(6)](Yin_C_A2056_v1.md#recovering-the-single-subgroup-terms) for the twisted projection on each of the specified central characters.
Fix an entry \(ab\) and a pair \((i,j)\in E_{ab}\).
As in [C2052 (9)–(10)](Yin_C_A2052_v1.md#an-ordered-product-in-the-idempotent-identity), the tensor for the \(ab\) entry of \(F_i F_j\) is averaged over \(B_i\cap B_j\).
Its factors are bounded with coefficients in the indicated rings of fractions.
The finite rank array on \(B_i\times B_j\) is nonzero only where \(xy\) lies in a competing product or in a fixed finite union of single subgroup cosets and points.

For these last exceptions first remove finitely many rows and columns so that every remaining row and column has only finitely many exceptional positions, by [the coset argument of C2055](Yin_C_A2055_v1.md#application-to-the-support-of-a-kernel-projection).
In detail the intersection of \(xB_j\) with \(B_s v\) can be infinite only if \(s=j\) and \(x\in B_j\), giving finitely many \(x\in B_i\).
For \(vB_s\) one needs \(s=j\) and \(x\in vB_j\), again only finitely many possibilities.
Inversion reverses the roles of the rows and columns.
These arguments use only the intersection assumption (1) of C2056.

If the array does not have strip support, the same is true on some pair of right cosets of \(Y_i,Y_j\) inside the two subgroups, since their indices are finite.
On each such coset the Fourier coefficients of each factor are those of a bounded rational function of the lattice variables, up to a common phase at each point, as in [C2055](Yin_C_A2055_v1.md#the-row-functions).
Indeed translating back by the chosen representative and compressing to the lattice recovers the rational coefficient, and using the product of the lifted monomial and representative in place of the twisted basis at a point changes all the coefficients by the same scalar there.
This argument applies to the first factors as well as the second, including after multiplication by the intersection units.
Consequently (2) applies with the remaining exceptions as \(S\).
It gives exactly the rectangle required in the definition of \(D'_{ab}\).

Thus every pair outside \(D'_{ab}\) has strip support and can be reduced to linear terms by [formal tensor truncation in C2056](Yin_C_A2056_v1.md#removing-the-other-pairs).
Under (3) the other pairs are handled by clearing one subgroup on the left and one on the right, and the same linear injectivity and descent prove the asserted conclusions.
No assertion is made that the intersection condition alone excludes these rectangles.

### Scope of the support argument

On 27 December 2026 UTC I checked the local recurrence and Fourier support arguments and searched external bibliographic records for polynomial recurrences, zeros of differential series and supports of multivariate sequences.
This search did not supply (4) for the actual two-sided coefficients together with the simultaneous avoidance in (2).
No external zero-set or differential-equation classification is used here.
The argument gives translated finite configurations even when the denominator vanishes at points of the torus.
It does not classify the full zero set.

## Current assessment

[Selected decision](#decision-reviewed-translated-boxes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:31 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonvanishing of Fourier coefficients on translated finite sets (1), the simultaneous rectangle (2), and the strengthened test (3) for integral kernel trace, with their stated scopes. |
| argument | [Argument](#argument) | Growth of polynomial multiples of translates, affine slices, the maximal support component, the shift maps on the graph, two successive choices of translated blocks and the application on twisted fibers. |
| dependency | [C2056](Yin_C_A2056_v1.md#decision-reviewed-two-ends) | The two-end clearing proof (3)–(6), the active ordered pairs, and the lift and dimension conclusions. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Fiberwise rational restrictions, the averaged array and the truncation argument in (9)–(10). |
| dependency | [C2055](Yin_C_A2055_v1.md#decision-reviewed-reversed-product) | The lattice coset phases in the arrays and removal of the exceptional cosets. |
| dependency | [Yin C F0091](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity of a finite type algebra over a field, Stacks tag 00FM. |
| support | [C1373](Yin_C_A1373_v1.md#a-uniform-bound-on-consecutive-zeros) | Earlier use of semilinear shifts in one variable. The growth estimate and the graph argument here are proved for the present two-sided coefficients. |

### Decision reviewed-translated-boxes

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:37 |
| status | proved |
| reason | I accept the proof for integrable rational functions, including singular denominators on the torus. The steps in the two sets in (2) are fixed within their respective affine lattices. The resulting stronger product test is sufficient under the stated group and support hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nonvanishing of Fourier coefficients on translated finite sets (1), the simultaneous rectangle (2), and the strengthened test (3) for integral kernel trace, with their stated scopes. |
| argument | [Argument](#argument) | Growth of polynomial multiples of translates, affine slices, the maximal support component, the shift maps on the graph, two successive choices of translated blocks and the application on twisted fibers. |
| dependency | [C2056](Yin_C_A2056_v1.md#decision-reviewed-two-ends) | The two-end clearing proof (3)–(6), the active ordered pairs, and the lift and dimension conclusions. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Fiberwise rational restrictions, the averaged array and the truncation argument in (9)–(10). |
| dependency | [C2055](Yin_C_A2055_v1.md#decision-reviewed-reversed-product) | The lattice coset phases in the arrays and removal of the exceptional cosets. |
| dependency | [Yin C F0091](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Noetherianity of a finite type algebra over a field, Stacks tag 00FM. |
| support | [C1373](Yin_C_A1373_v1.md#a-uniform-bound-on-consecutive-zeros) | Earlier use of semilinear shifts in one variable. The growth estimate and the graph argument here are proved for the present two-sided coefficients. |
| review | [R2025](../audits/reviews/Yin_R_A2025_v1.md#finding) | Independent review of growth, affine restrictions, shifts on dominant components, the construction of the single rectangle, and the formal projection application. |
