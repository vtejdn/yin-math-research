---
author: Yin
---

# Linear growth or bounded support for powers in a finite union of abelian cosets

A delegated researcher for Yin obtained this argument on 27 December 2026 UTC for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C2035](Yin_C_A2035_v1.md#statement) leaves open the rate of growth when support sizes tend to infinity.
Here a linear lower bound holds under a finite test on the locations of labels, allowing unboundedly many labels in each coset.
The test also controls small singular values without a growth restriction.
It applies in particular to the covering conclusion of [C2037](Yin_C_A2037_v1.md#where-the-powers-are-supported).

## Statement

Let \(G\) be torsion-free and \(X\in M_k(\mathbb CG)\) have at most \(s\) distinct group labels, with \(k,s\ge1\).
Write \(b_n=|\operatorname{supp}X^n|\) after collecting the matrix coefficients.
Use the regular trace summed on matrix diagonals, \(U=L^0(\mathcal N(G))\), and the [space of sums of abelian fractions](Yin_C_A2037_v1.md#statement)
\[
      \mathcal V_G=\sum_{H\le G\ \mathrm{finitely\ generated\ abelian}}
                       (\operatorname{Frac}\mathbb CH)\,\mathbb CG
                           \ \subset U .
\]
For \(m\ge1\) take
\[
       D_0=\max(2,mk^2,k^2,s+1),\qquad
       D_{a+1}=(2D_a)^{4D_a+10},\qquad N=D_{2^m}.
\]
Suppose for some fixed \(m\) right cosets with arbitrary abelian subgroups that
\[
                \bigcup_{n=0}^N \operatorname{supp}X^n
                        \ \subset\ \bigcup_{i=1}^m H_i s_i .          \tag{1}
\]
The groups can differ, need not be normal and need not be finitely generated.
Then the following conclusions hold.

* All nonnegative powers are supported in the same union.
  The groups can even be replaced by finitely generated subgroups, with the same representatives.
* For every \(\lambda\in\mathbb C\), the Drazin inverse of \(X-\lambda\) on affiliated columns, and the idempotent onto the stable image along the stabilized kernel, have entries in \(\mathcal V_G\).
  The meaning is that of [C2037](Yin_C_A2037_v1.md#images-and-inverses).
  If \(X\) is injective, then
  \[
                 \mathrm t\mathbf1_{(0,t]}(|X|)\le C t^\alpha
                                     \quad(0<t\le1),                  \tag{2}
  \]
  with \(C<\infty\), \(\alpha>0\).
  For integral \(X\), these constants can be chosen in terms of \(k,m,\|X\|_{\ell^1}\) alone.
  In fact there is a constant depending only on the indicated subscripts such that
  \[
              \mathcal P_G(X)\ge-C_{k,m,s}\log(2+\|X\|_{\ell^1}).
  \]
  The same logarithmic lower bound holds for singular integral \(X\) if (1) is imposed on \(X^*X\) with its corresponding test length.
* One has the alternative
  \[
                \boxed{\quad\sup_n b_n<\infty
                    \quad\text{or}\quad
                         \liminf_{n\to\infty} b_n/n>0.\quad}           \tag{3}
  \]
  The linear lower bound in the second case holds at every sufficiently large time.
  In particular any injective integral \(X\) under (1) with \(\liminf b_n/n=0\) has \(\mathcal P_G(X)=\log|\det\varepsilon(X)|\ge0\) by [C2035 (4)](Yin_C_A2035_v1.md#statement).
  No uniform slope is asserted in (3).

For the first two conclusions we use the same elimination at every spectral parameter.
The argument for (3) will use that elimination on general trajectories \(v_n=v_0 X^n\) with \(v_0\in M_k(\mathbb CG)\) when all the \(v_n\) have a common covering by finitely many abelian cosets.

## Argument

### Elimination on cosets

Use a central indeterminate \(t\).
Consider finitely many equations
\[
                       \sum_i u_i A_{ij}=b_j,\qquad
           A_{ij}, b_j\in(\mathbb CG)[t],\qquad
                       u_i\in(\mathbb CH_i)[[t]],                    \tag{4}
\]
where the unknowns are scalars on prescribed abelian groups.
Allow a congruence modulo \(t^{N+1}\) in place of exact equations.
One elimination will replace all unknowns on a maximal subgroup \(H\) of the current list by unknowns on proper intersections and possibly the trivial subgroup.
Here maximal means maximal by inclusion and repeated copies are treated together.
Only polynomial operations are used to pass from the old to the new constraints.

First suppose \(H\ne\{1_G\}\).
In each equation split the terms indexed by \(H_i=H\) according to the right cosets \(Hx\) meeting the supports of the corresponding \(A_{ij}\), using all degrees.
The total on any such \(Hx\) is supported, modulo the truncation if applicable, in its intersections with

* the singletons in the support of \(b_j\), and
* the right cosets \(H_l y\) for the other groups, where \(y\) occurs in \(A_{lj}\).

Indeed only those sets occur on moving the remaining terms to the other side.
A nonempty intersection with \(H_l y\) is \((H\cap H_l)z\) for any one point \(z\) of the intersection, and the subgroup is proper by maximality.
For each nonempty intersection introduce an unknown \(w\) on this proper subgroup and use the term \(wz\), with the trivial group for a singleton.
Replace the \(H\)-part of the original equation by these new terms.
Require also that the old \(H\)-part on each \(Hx\) equal the sum of its replacement terms there.
Every original solution gives such a splitting, even at finite truncation, by assigning each occupied label to one intersection containing it.

Remove \(x\) on the right in each additional equation.
Together these equations read \(u M=v\) over \(R[t]\), \(R=\mathbb CH\), where \(u\) is the old row of unknowns on \(H\), and \(v\) is a row of sums of new unknowns multiplied by labels \(zx^{-1}\in H\).
The algebra \(R\) is a domain by restricting any finite product to a finitely generated free abelian subgroup.
Over \(F(t)\), \(F=\operatorname{Frac}R\), take a nonsingular minor \(M_{I,J}\) of full rank \(r\) with determinant \(\Delta\).
Impose the polynomial equations
\[
                  v_J\operatorname{adj}(M_{I,J})M_{I,*}
                                        -\Delta v=0 .               \tag{5}
\]
If \(r=0\) impose \(v=0\).
These constraints hold modulo the truncation for every solution of the additional equations, since the identity in (5) holds on each row of \(M\) by linear algebra and hence as a polynomial identity there.
In particular no division by a power of \(t\) is needed in this direction.
Use (5) together with the replaced original equations for the new system.
If the maximal group selected is trivial, there are no other groups and one simply splits by all labels, including those in the right side, and imposes (5) with the given right side \(v\).
If the list of unknowns is already empty, take the remaining polynomial equations themselves as the residuals.
This ends the elimination.

The union of all groups that can arise has at most \(2^m\) members when the initial groups come from (1), by closing under nonempty intersections and adjoining the trivial group.
An eliminated maximal group cannot reappear.
For the size bound let \(D\ge2\) dominate the numbers of equations and unknowns, the maximal degree and the number of terms in any one polynomial coefficient or right side, counting pairs of a group label and a power of \(t\).
There are at most \(D^2\) cosets on the selected side of each equation and \(2D^2\) sets on the other side.
Thus there are at most \(2D^5\) new variables and at most \(2D^3\) additional compatibility equations, including the final split by labels.
The minors have order at most \(D\) and expand into at most \(D!D^D\) terms with degree at most \(D^2\).
A new variable occurs in just one coordinate of \(v\), and the expansion in (5) has at most \((D+1)D!D^D\) terms per variable coefficient.
At the final trivial group the prescribed entries of \(v\) themselves have at most \(D\) terms and degree at most \(D\).
The resulting residuals have at most \((D+1)D!D^{D+1}\) terms and degree at most \((D+1)D\) by the same expansion.
For integral input the absolute coefficient sums at each step are bounded by polynomials in the initial absolute sums, since each step uses only bounded numbers of sums and products for fixed initial sizes.
In every case \((2D)^{4D+10}\) suffices as the next bound on numbers of variables and equations, term counts and degrees.
If the final polynomial residuals vanish through degree \(N\) and the initial bound was \(D_0\), they vanish identically.
For exact series no degree bound on the residuals is needed.

To justify lifting, take rational functions over each group field inside the common ring \(U((t))\).
The coefficient fields embed there by Fourier inversion of nonzero abelian denominators as in [C2037](Yin_C_A2037_v1.md#statement), followed by formal expansion in the central variable.
These embeddings are injective and compatible for subgroups by uniqueness of the inverse.
In lifting a solution of the reduced system, (5) thus holds as an identity in \(U((t))\).
All of its entries are in the single field \(F(t)\) because each replacement variable is rational on a subgroup of \(H\).
Consequently (5) holds in that field itself.
Set \(u_I=v_J\operatorname{adj}(M_{I,J})/\Delta\), with all remaining components on \(H\) zero.
At rank zero take \(u=0\).
Each lifted variable on \(H\) belongs to \(F(t)\) since all its inputs in \(v\) are on subgroups of \(H\).
This includes the case of free variables with no constraints, for which zero suffices.
All identities in each lifting step hold over the indicated field before restoring the right coset representatives.
Restoring them and adding the split identities gives (4) in any interpretation respecting the rational identities inside each subgroup, their inclusions and right translation of the labels.
In particular no independence of different summands as affiliated operators is required.
For integral inputs the numerators and denominators can be taken as integer polynomials in the group and \(t\).
Their degrees and numbers of terms are bounded in terms of the initial sizes, and their coefficient sums grow at most polynomially in the initial coefficient sums.
Indeed the finite lifting formulas require only a bounded number of operations with fractions, which are cleared within each abelian field without reducing common factors.

### Applying the elimination to powers

Take \(V=\sum_{n\ge0}v_0 X^n t^n\).
The equation \(V(I-tX)=v_0\) has the form (4) after writing the entries of \(V\) as \(\sum_i u_i s_i\) with separate unknowns on the given subgroups for each matrix entry.
If the whole trajectory has the given support cover, this equation has an exact power series solution.
For (1) take \(v_0=I\) and use only the truncation through degree \(N\).
There are \(mk^2\) variables and \(k^2\) equations with the stated initial bounds.
Thus the elimination in either case gives a representation solving that equation with rational functions on the prescribed groups.
We describe two interpretations of this representation.

### Affiliated Laurent series

Embed each \(\operatorname{Frac}\mathbb CH_i\) in \(U\) as in [C2037](Yin_C_A2037_v1.md#statement), using Fourier inversion on the finitely generated subgroup of each denominator.
These embeddings agree under inclusion by uniqueness of the inverse.
In the formal Laurent series ring over \(U\) in a central variable \(w\), substitute \(t=(w+\lambda)^{-1}\).
This embeds every scalar rational function field in the corresponding Laurent series field, since the substitution is invertible as a rational change of variable.
Every lifted identity therefore holds there.
For \(v_0=I\) the resulting matrix, multiplied by \((w+\lambda)^{-1}\), gives
\[
            \left(\sum_{j\ge-h} R_j w^j\right)(wI-Y)=I,
                         \qquad Y=X-\lambda,\quad h\ge0 .
\]
Every coefficient belongs entrywise to \(\mathcal V_G\).
Compare [C143 on formal resolvents](Yin_C_A0143_v1.md#statement).
Here only a left inverse is needed.
Taking a missing coefficient to be zero, comparison gives
\(R_{j-1}-R_jY=\mathbf1_{\{j=0\}}I\).
Consequently \(R_{-1}Y^h=0\) and
\[
                    (I+R_{m-1} Y^m)Y^h=0\qquad(m\ge1).
\]
Use [the stabilized image calculation of C2037](Yin_C_A2037_v1.md#images-and-inverses) with \(C_m=-R_{m-1}\).
It gives the idempotent \(-R_{-1+h}Y^h\) if \(h>0\), or \(I\) if \(h=0\), and Drazin inverse \(-R_hY^h\).
These matrices have entries in \(\mathcal V_G\).

For injective \(X\) and \(\lambda=0\) the inverse is \(-R_0\), since \(X^h\) is a unit in the affiliated algebra.
For integral inputs of bounded total coefficient sum the terms of \(R_0\) are ratios of bounded integer group polynomials on abelian groups, followed by fixed labels, with a bounded number of terms.
Indeed in each scalar rational expression at \(t=w^{-1}\) extract the lowest power of \(w\) from numerator and denominator.
Series division through a bounded order uses only sums and products and division by powers of the nonzero leading Laurent coefficient.
All orders and coefficient sums are bounded by the finite construction above.
Now [the denominator and rank estimates in C2037](Yin_C_A2037_v1.md#uniform-bounds-on-the-abelian-fractions) give (2), and integrating against \(dt/t\) from zero to one gives the asserted lower bound.
For individual complex inputs the same estimates use the fixed actual coefficients.

More precisely at fixed \(k,m,s\) the coefficient sums of the integral numerators and denominators for \(R_0\) are bounded by \(C_1(2+\|X\|_{\ell^1})^B\).
The numbers of terms and the orders of series division are bounded independently of this height.
Every nonzero denominator has a coefficient of absolute value at least one.
Thus the cited estimate for the discarded rank at a denominator cutoff \(u\) has the form \(C_2u^\alpha\) independently of the height, and the retained norm is at most \(C_3(2+\|X\|_{\ell^1})^B/u\).
Taking \(u=2C_3(2+\|X\|_{\ell^1})^B t\) when this is at most one, and using the total trace otherwise, bounds the low mass by
\[
            \min\{k,C_4(2+\|X\|_{\ell^1})^{B\alpha} t^\alpha\}.
\]
Integration against \(dt/t\) up to one gives the logarithmic lower bound by splitting at the equality of the two arguments of the minimum.
The constants can be enlarged to make the splitting point at most one.
For a possibly singular \(X\) with the covering test on \(X^*X\), use the same estimates on its Drazin inverse at zero, now the Moore–Penrose inverse by normality.
Here the series pole order and the power of \(X^*X\) in that inverse are bounded by the degree estimates on the fractions.
The reciprocal comparison is on the positive spectrum and \(\mathcal P_G(X^*X)=2\mathcal P_G(X)\).
The Gram input has at most \(s^2\) labels and coefficient sum at most \(\|X\|_{\ell^1}^2\), giving the claimed parameter dependence.

### A compatible expansion on the group

For the second interpretation use Laurent series at \(t=0\).
Their coefficients on each abelian group \(H\) are rational functions in \(F_H=\operatorname{Frac}\mathbb CH\).
We need linear maps from these fields to functions on their groups which respect translations and inclusions.
Only finitely many groups are involved.
Include for each recovered rational expression the finitely generated subgroup containing its numerator and denominator labels, and close the family under intersections, including the trivial group.

Construct complex-linear functionals \(\ell_H:F_H\to\mathbb C\) in order of inclusion, starting with the identity on the trivial group.
For each proper subgroup \(J\) in the family and \(a\in H\) prescribe
\[
        \ell_H(fa)=
        \begin{cases}\ell_J(fa)& a\in J,\\0&a\notin J,\end{cases}
                        \qquad f\in F_J .
\]
To see consistency, any finite relation among such translates takes place inside \(F_H\).
Use [the splitting argument of C1419](Yin_C_A1419_v1.md#passing-from-a-formal-relation-to-a-finite-identity) inside the abelian parent \(H\) only.
For possibly infinitely generated groups restrict first to a finitely generated subgroup of \(H\) containing all labels of the relation and its fractions, using its intersections with the listed subgroups.
Choose an order on this free abelian group.
The sum of the series expansions of the relation vanishes because they embed in one common ordered series field.
The cited argument partitions the finitely many cosets and retracts the pieces to rational functions on their intersections.
Thus the relation follows from linear identities within a translated subgroup and identifications on the smaller common cosets.
More explicitly, a common piece through a representative \(t\) has the form \(y t\) with \(y\) in the field of the intersection \(L\) of all its original listed subgroups.
Within a containing coset \(Ja\) it is written as \((y t a^{-1})a\).
If \(t\notin J\), then \(a\notin J\) and the prescribed value is zero.
If \(t\in J\), the prescribed value is \(\ell_J(yt)\), which by induction is zero when \(t\notin L\) and is \(\ell_L(yt)\) when \(t\in L\).
Thus its value is independent of the containing coset, also when \(L=J\).
This checks consistency, including for the restricted subgroups since their fractions embed in the original intersection fields.
Extend linearly on a complement.

For \(f\in F_H\) interpret \(fs\) on \(Hs\) by its values
\[
                         hs\longmapsto\ell_H(fh^{-1})
\]
and by zero elsewhere.
The prescriptions give exactly the same function on passage to a larger listed group.
They recover finite group polynomials with their actual coefficients and respect right translations.
Thus all the lifted identities hold coefficientwise in the space of functions on \(G\), with right multiplication only by finite group polynomials.
In particular \(V(I-tX)=v_0\) determines the interpreted Laurent series uniquely, by comparing from the lowest exponent upward.
It has zero negative part and coefficients \(v_0 X^n\) at all \(n\ge0\).
This proves the support assertion including the reduction to finitely generated subgroups.

### A linear gap for Laurent recurrences

Let \(H\) be free abelian of finite rank, \(R=\mathbb CH\), \(F=\operatorname{Frac}R\).
For a finite vector \(w_n\) over \(R\) suppose \(\sum_{n\ge0} w_n t^n\) is rational coordinatewise over \(F\).
Suppose also that on an increasing sequence \(n_j\) the number of monomials of \(w_{n_j+c}\) is \(o(n_j)\) for every fixed \(c\ge0\).
Then on each residue \(n=pm+r\) of some positive period, the supports of \(w_n\) on a tail are contained in finitely many single-label sequences \(h_i^m s_i\), \(h_i,s_i\in H\).
We prove this without any bound on the gaps between the \(n_j\).

After ignoring a finite prefix, a common denominator of the generating series gives a homogeneous recurrence over \(F\) with both endpoints nonzero.
A polynomial series gives the zero tail directly.
Otherwise take a state of consecutive vectors of the recurrence length.
On the cyclic span of the initial state this gives an invertible linear map \(T\) over \(F\) and a cyclic vector \(v\).
Renumber the start and the selected indices by the same shift.
All the state vectors \(T^n v\) in the original coordinates are Laurent vectors and their monomial counts at \(n_j+c\) are \(o(n_j)\) by the fixed-shift hypothesis.

### The width of a power of one root

Take a finite splitting field \(L\) of the minimal polynomial of the cyclic system over \(F\).
For each root \(\beta\ne0\) there is an \(L\)-linear functional on the original coordinate vectors carrying \(T^n v\) to \(\beta^n\).
Indeed on the cyclic span use evaluation of the representing polynomial at \(\beta\), then extend linearly.
Writing \(L\) in a fixed basis over \(F\), clear the finitely many denominators of this functional by \(0\ne a\in R\).
Thus the coordinate vector \(u_n\) of \(a\beta^n\) is Laurent, and along \(n=n_j\) it uses \(o(n)\) monomials.

Identify \(H\) with \(\mathbb Z^l\) and use the Euler derivation \(\partial\) with weights linearly independent over \(\mathbb Q\) from [C2033](Yin_C_A2033_v1.md#separating-powers-by-differentiation).
Its extension to \(L\) has constants exactly \(\mathbb C\).
The case \(l=0\) requires no argument about roots.
In the fixed field basis,
\[
                     b\,\partial u_n=(A+nB)u_n                       \tag{6}
\]
for fixed \(0\ne b\in R\) and Laurent matrices \(A,B\).
Indeed differentiate \(a\beta^n\), whose logarithmic derivative is \(\partial a/a+n\partial\beta/\beta\), subtract the derivatives of the basis vectors, and clear the fixed denominators.
For each fixed \(n\) the solutions over \(F\) of (6) form a one-dimensional **complex** vector space.
In \(L\) this is the assertion that the quotient by \(a\beta^n\) of any solution has derivative zero.

Choose an integer \(D\ge1\) bounding the widths in each coordinate of the union of the supports of \(b,A,B\).
A gap greater than \(D\) between successive occupied values of a coordinate of \(u_n\) would split (6) into the equations for the two nonempty parts separately.
Indeed the derivation preserves monomial positions and multiplication on either side uses only the fixed shifts.
This would give two independent complex solutions with disjoint supports.
Thus the width in every coordinate is at most \(D\) times the number of occupied monomials.
At \(n=n_j\) write
\[
                        \beta^n=z^{m_n} w_n' ,
\]
where \(z^{m_n}\) is a Laurent monomial and \(w_n'\in L\) is a sum of the fixed basis vectors divided by \(a\), with polynomial coefficients of degrees \(o(n)\).
Take the coordinatewise minima in the Laurent support to define \(m_n\).

Put \(d=[L:F]\).
The norm \(N_{L/F}(w_n')\) is a rational function with numerator and denominator of degrees \(o(n)\), by the determinant of multiplication in the fixed basis.
Since
\[
                   N_{L/F}(\beta)^n=z^{d m_n}N_{L/F}(w_n'),
\]
the norm of \(\beta\) is a nonzero constant times \(z^\ell\) for some \(\ell\in\mathbb Z^l\).
In fact the order at any irreducible polynomial other than a coordinate variable is \(o(n)\) on the right, and on the left it is \(n\) times a fixed integer.
The variable orders then give \(n\ell-d m_n=o(n)\) in every coordinate.

Consequently \(\gamma=\beta^d z^{-\ell}\) satisfies
\[
                      \gamma^n=z^{d m_n-n\ell}(w_n')^d .
\]
This forces \(\gamma\in\mathbb C^\times\).
Otherwise \(\gamma\) is transcendental over \(\mathbb C\) and extends to a transcendence basis of the finitely generated field \(L/\mathbb C\), by adjoining independent generators as in [The26b on transcendence degree](../audits/literature/The26b/readme.md#yin-on-transcendence-degree).
Over the rational function field in this basis the extension is finite.
In a fixed vector space basis of that extension, represent multiplication by the original variables, their inverses and the fixed elements used in \(w_n'\) by matrices with a common polynomial denominator.
The right side is a sum of products of length \(o(n)\) in those fixed matrices.
Its entries have numerator and denominator degrees \(o(n)\) in the new variables, by using the common denominator to the maximal length for the entire sum.
The left side acts by the \(n\)-th power of a basis variable times the identity, which has no such representation by polynomial degrees.
This contradiction proves the assertion.

### Removing the fixed denominator

Taking a common multiple \(p\) of the resulting powers for all roots, \(T^p\) has its roots in \(F\), each of the form \(\lambda h\) for \(0\ne\lambda\in\mathbb C,\ h\in H\).
The primary decomposition and the finite binomial expansion therefore give on each residue
\[
                   a' T^{pm+r}v=\sum_i h_i^m C_i(m)
\]
for a fixed nonzero \(a'\in R\).
Here the \(h_i\) are distinct, and the \(C_i(m)\) are Laurent vectors on fixed finite supports with scalar exponential-polynomial coefficients and nonzero bases.
Group all roots with the same monomial and clear the fixed denominators in the primary expansion.

For each residue choose the least \(n_j+c_j\) in that residue with \(0\le c_j<p\).
In terms of \(m=(n_j+c_j-r)/p\), the state vectors at \(m\) and every fixed finite list of successive indices \(m+1,\ldots,m+L_0\) still have \(o(m)\) monomials, by the hypothesis for finitely many shifts.
Use the components in [C2035](Yin_C_A2035_v1.md#recovering-a-row-after-multiplying-by-a-central-coefficient) for the supports before multiplication by \(a'\).
Join two input labels when their translates by \(\operatorname{supp}a'\) intersect.
Each connected component contributes on a set disjoint from the other components, of diameter \(o(m)\) in the free abelian coordinates by the bound on the number of vertices and the fixed step sizes.
Distinct \(h_i^m\) times fixed supports are at distance at least \(m-O(1)\) in the maximum norm.
Thus each component at these indices contributes to at most one direction.
This makes each \(C_i(m)\) separately divisible by \(a'\) in the Laurent module, simultaneously throughout the selected windows.

Take \(L_0\) at least the largest order of the scalar recurrences of these vectors.
Their images modulo the subspace of divisible vectors vanish on a full recurrence window and therefore vanish on the tail by forward recurrence.
On the finite-dimensional complex span of these tail values division by \(a'\) has image supported in a fixed finite set by taking a basis, since \(R\) is a domain.
This proves the claimed support description independently on every residue.

### Passing from a finite cover to the linear gap

We prove the stronger trajectory assertion for \(v_n=v_0 X^n\) covered for all times by finitely many right cosets of finitely generated abelian groups.
Suppose \(|\operatorname{supp}v_{n_j}|=o(n_j)\) on some increasing sequence.
For every fixed \(c\ge0\) this gives \(|\operatorname{supp}v_{n_j+c}|=o(n_j)\) by right multiplication by \(X^c\).
We show that all support sizes are bounded, by induction on the maximal rank of the covering groups.
For rank zero the cover is finite.

First arrange that distinct groups \(H,K\) used in the cover have intersections of strictly smaller rank than each.
Indeed order the groups up to commensurability by containment up to finite index, where \(H\) precedes \(K\) if \([H:H\cap K]<\infty\).
This is transitive by taking successive finite-index intersections.
Choose a representative of each maximal class and split the cosets of each preceding group into finitely many cosets of its intersection with that representative, enlarging them to cosets of the representative.
Remove repetitions.
The desired property follows since a full rank subgroup of a finitely generated free abelian group has finite index.

Apply the exact elimination and compatible expansion to this cover.
For each fixed coset \(Hs\) we get a matrix \(f_n\) over \(F_H\) with rational generating function over \(F_H\), by taking the coefficients at \(t=0\) of its rational terms and dropping the finite negative part.
Its expansion as a function on \(H\), translated by \(s\) on the right, agrees with \(v_n\) away from the intersections with other cosets.
In the coordinates of \(H\) these exceptional sets are finitely many cosets of proper lower-rank subgroups.

For each such exceptional set choose a nonzero integer linear functional \(\chi\) on \(H\) annihilating the subgroup, with constant value \(c\) on the coset.
Let \(\partial_\chi\) multiply the coefficient at \(h\) by \(\chi(h)\), on ordinary functions as well as on Laurent polynomials.
It is a derivation on the latter and extends to \(F_H\).
Apply the product \(P\) of the operators \(\partial_\chi-c\) for these choices, or the identity for an empty list.
On the expanded functions this kills the exceptional sets and leaves a Laurent polynomial supported on the actual occupied labels of \(v_n\) in this coset, after removing \(s\).

This Laurent polynomial is exactly \(P f_n\) in the field.
For a rational entry \(f=a/b\) with \(a,b\in\mathbb CH,\ b\ne0\), its expanded function \(u\) satisfies \(bu=a\) by translation compatibility.
The Leibniz rule holds for multiplication of a function by a finite Laurent polynomial.
For any product \(D\) of \(l\) of the derivations above, \(b^{l+1}Du=b^{l+1}Df\) as Laurent polynomials.
For \(l=0\) this is the given identity.
Differentiating it for the next step, multiplying by \(b\) and subtracting the identical terms involving the derivative of \(b^{l+1}\) proves the assertion by induction.
Using a common sufficient power of \(b\) for the linear combination defining \(P\), and the already established finite support of \(Pu\), gives \(Pu=Pf\) by Laurent division.
No choice of the linear retractions commuting with differentiation is required.

The generating function of \(P f_n\) is rational over \(F_H\), since the coefficient derivations fix \(t\) and act on rational functions by the quotient rule.
The Laurent recurrence result applies by the fixed-shift bounds.
Outside the finitely many affine hyperplanes \(\chi(h)=c\), the original coefficients in the coset can be nonzero only on the resulting finitely many moving single labels.
The hyperplanes themselves are cosets of groups of smaller rank.
Doing this on every coset and taking a common period, choose a residue \(pm+r\) containing infinitely many of the selected exponents.
For large \(m\),
\[
         \operatorname{supp}v_{pm+r}\ \subset\
                  \bigcup_i J_i s_i\ \cup\ \{g_l^m x_l:l\in L\},      \tag{7}
\]
with finitely many lower-rank groups \(J_i\) and finitely many directions.
If only the single labels occur, bounded support on this progression implies the same on every progression by fixed forward shifts.

Whenever a direction \(g_l\) has a positive power in some \(J_i\), its entire list in (7) can be absorbed in finitely many right cosets of \(J_i\) by splitting into residues of that power.
For any remaining direction \(g\) and any fixed \(x\), membership of \(g^m x\) in a fixed \(J_i\)-coset occurs at most once.
Indeed two memberships would give a positive power in \(J_i\) by taking their quotient.
Consequently the remaining moving labels and the fixed lower-rank cosets are disjoint for all large \(m\).
Neither part can send a label into the other at the next time by right multiplication by \(X^p\), by the same argument with the finitely many extra fixed right factors.
There can still be cancellations outside both parts.
To exclude this interference as well, the products of the two parts with \(\operatorname{supp}X^p\) are eventually disjoint from each other by exactly the same membership test.
Therefore the restriction \(w_m\) of \(v_{pm+r}\) to the lower-rank cosets satisfies \(w_{m+1}=w_m X^p\) for every sufficiently large \(m\).
After a fixed initial shift it is an orbit in the induction hypothesis, with the selected sublinear support bound.
Its support sizes are bounded.
Adding the finitely many remaining labels and applying the finitely many forward shifts proves boundedness on all times.
This proves (3) by applying the trajectory assertion to \(v_0=I\) and the cover obtained from (1).

### Scope

For the unbounded case the finite test gives both a linear lower growth rate and the power bound (2) when \(X\) is injective.
For example \(X=1-g\) with \(g\) of infinite order uses exactly \(n+1\) labels at time \(n\), by the binomial theorem.
The same criterion applies to all powers of any matrix over an abelian subgroup regardless of the numbers of labels in the individual powers.
The test can hold even when the polynomial test of [C2037](Yin_C_A2037_v1.md#statement) does not.
Take \(G=\mathbb Z^2*\mathbb Z^2\) with bases \(g,h\) and \(u,v\) in the two factors, and take \(X=\operatorname{diag}(g+h,u+v)\).
The factors are torsion-free and so is their free product by cyclic reduction.
Both entries are injective by torus Fourier transformation and the right coset decomposition.
All powers are covered by the two factors, with \(2(n+1)\) labels at every \(n\ge1\).
A nonzero scalar polynomial of degree \(d\) retains at least the \(d+1\) distinct labels of total degree \(d\) in the first entry.
Hence at most \(b\) linearly independent polynomials can have values on \(X\) with at most \(b\) labels, fewer than the number required there.
For any given cover the support assertion proves that (1) is equivalent to coverage of the entire orbit.
No such cover has been deduced from sublinear support along a subsequence alone.
The unrestricted growth alternative and the determinant bound for general injective integral matrices on torsion-free groups remain unresolved here.

## Current assessment

[Selected decision](#decision-reviewed-finite-coset-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:55 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) with arbitrary abelian subgroups, finite generation, recovery of inverses and stable idempotents, spectral and logarithmic bounds, and the alternative (3). |
| argument | [Argument](#argument) | The finite elimination and both interpretations, quantitative estimates, the Laurent recurrence proof, induction on the covering rank and scope examples. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Affiliated interpretation of abelian fractions, stabilized image calculation, spectral cutoff estimates and comparison with the finite polynomial test. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible splitting of an ordered series relation within an abelian parent, restricted to finitely generated subgroups. |
| dependency | [C2033](Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | The Euler derivation with complex constants in a finite extension of the Laurent field. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Separation of support components on division, and the injective torsion-free logarithm for bounded support. |
| dependency | [The26b Section 9.26](../audits/literature/The26b/readme.md#yin-on-transcendence-degree) | Extending a transcendental element to a transcendence basis by adjoining independent generators. |
| support | [C143](Yin_C_A0143_v1.md#statement) | Comparison with formal resolvents. The proof here uses only the displayed left inverse. |

### Decision reviewed-finite-coset-test

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:02 |
| status | proved |
| reason | I accept the proof after independent review. The cutoff counts terms before evaluating the abelian fractions and the growth argument separates all the lower-rank overlaps. The uniform logarithmic bounds require integral coefficients, with the Gram test covering singular input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Test (1) with arbitrary abelian subgroups, finite generation, recovery of inverses and stable idempotents, spectral and logarithmic bounds, and the alternative (3). |
| argument | [Argument](#argument) | The finite elimination and both interpretations, quantitative estimates, the Laurent recurrence proof, induction on the covering rank and scope examples. |
| dependency | [C2037](Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Affiliated interpretation of abelian fractions, stabilized image calculation, spectral cutoff estimates and comparison with the finite polynomial test. |
| dependency | [C1419](Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Compatible splitting of an ordered series relation within an abelian parent, restricted to finitely generated subgroups. |
| dependency | [C2033](Yin_C_A2033_v1.md#decision-reviewed-spacing-and-cosets) | The Euler derivation with complex constants in a finite extension of the Laurent field. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Separation of support components on division, and the injective torsion-free logarithm for bounded support. |
| dependency | [The26b Section 9.26](../audits/literature/The26b/readme.md#yin-on-transcendence-degree) | Extending a transcendental element to a transcendence basis by adjoining independent generators. |
| support | [C143](Yin_C_A0143_v1.md#statement) | Comparison with formal resolvents. The proof here uses only the displayed left inverse. |
| review | [R2009](../audits/reviews/Yin_R_A2009_v1.md#finding) | Independent verification of the full statement, both elimination interpretations, growth, height dependence and sources. |
