---
author: Yin
---

# Comparing low-degree minors on algebraic branches of a matrix pencil

<a id="statement"></a>
## Area comparison for families of arbitrary cardinality at each size

Let \(K\) be a fixed finite extension of \(\mathbb C(w)\).
Use a fixed finite list of elements of \(K\) as generators for polynomial expressions, including \(w\) if needed.
Away from a fixed finite set of base points we can evaluate the list at any common branch of the extension.
For an integer \(l\ge0\) take any finite nonempty family \(\mathcal F\) of polynomial expressions of degree at most \(l\) in this list with complex coefficients, having at least one nonzero member in \(K\).
Write \(F(w)\) for the maximum of their absolute values at a common branch, chosen measurably.
There is a number \(c(\mathcal F,l)>0\), independent of the chosen branches and regions, such that on every compact set \(E\) of the punctured plane
\[
             \int_E|\log F(w)-\log c(\mathcal F,l)|\,dA(w)
                                                     \le C_E(l+1) .     \tag{1}
\]
The constant is independent of the number of expressions and their coefficients.
Values on null sets can be ignored.
The same assertion applies to the numerator and denominator of a ratio of two such maxima separately.
No uniform bound on the coefficient ratios is needed.

Take a square tuple of rational matrices over \(\mathbb C(w)\).
There exists a fixed \(K\) as above on which one can use a composition flag, with the specialized diagonal tuples irreducible at every branch outside finitely many base points.
The flag need not specialize to a unitary flag.
Sizes, active colors and existence and transpose signs of signed intertwiners for these tuples are constant off finitely many points.
When an intertwiner exists it can be chosen over \(K\).
At each such level the list with multiplicities is similar block by block up to permutation to the list from any numerical composition flag.

Here is the application to [the signed ratio](Yin_C_F0422_v1.md#statement).
Use one of the nonconstant diagonal blocks of the preceding flag, with even size \(q\), and form the monic pencil
\[
                M(w)=1+\sum_j B_j(w)\otimes W_j
\]
on \(N\) sites with arbitrary complex matrices \(W_j\) independent of the variable \(w\) in the formula.
For a fixed set \(T\) of sites put \(O=T^c\), \(k=\min(q|T|,q|O|)\), and assume \(O\ne\varnothing\).
Suppose the eliminated block \(M_{T,T}\) is invertible over \(K\).
Write \(L=M_{O,O}-M_{O,T}M_{T,T}^{-1}M_{T,O}\).
Take any fixed \(q\)-square formula \(C\) rational over \(K\) in finitely many extra scalar parameters with a fixed presentation by polynomials and denominators.
Specialize these parameters to complex constants for which the denominators are nonzero in \(K\).
A fixed diagonal unitary \(\widehat U\) on the sites is allowed.
Then for some real \(\gamma\) independent of the level,
\[
     \int_E\left|\log\rho\big(C(w)\widehat U_O^*L(w)\widehat U_O,k\big)
                          -\gamma\right|\,dA(w)\le C'_E(1+|T|).         \tag{2}
\]
The finite deleted base set can depend on the original flag and the fixed formulas, but is independent of \(W_j,T,N,\widehat U\) and all extra scalar values.
Other poles of the specialized ratios may occur and are ignored only at their actual null sets.
In particular at two independent uniform levels on fixed positive-area subsets of such a compact set, with the **same** input sample and \(|T|=o(N)\) in probability, the difference between the two logs in (2) divided by \(N\) tends to zero in probability.
Here all parameters, matrices and sets used in the formula must be jointly independent of the levels, and the hypotheses on the specializations need hold only with probability tending to one.

<a id="curve"></a>
## A connected surface of evaluations

Use the [primitive element theorem, Hun74, V.6.15(i), pp. 287–288](../literature/pdf/Hun74.pdf#page=313), for the finite separable extension in characteristic zero.
Thus \(K=\mathbb C(w)[u]\) for an element \(u\) with monic irreducible minimal polynomial \(p(w,x)\in\mathbb C(w)[x]\) of degree \(s\) in \(x\), with basis \(1,u,\ldots,u^{s-1}\).
Remove from the plane all poles of its coefficients and zeros of its discriminant and any other prescribed finite set.
On the resulting open set \(\Omega\) the roots give a surface
\[
                       \mathcal X=\{(w,x):w\in\Omega,\ p(w,x)=0\}.
\]
Each base point has a disk on which this is a disjoint union of \(s\) holomorphic graphs by simplicity of the roots.
Projection gives the complex coordinate on each graph.
The inverse image of every compact subset of \(\Omega\) is compact by the root bound and closedness there.
A measurable choice is available, for instance by local labeling on countably many disks and taking the first available disk.

This surface is connected.
This is the curve case of [Mil24, Proposition 15.1, pp. 1–2](../literature/pdf/Mil24.pdf#page=1), since after localization the monic polynomial gives a domain by irreducibility over \(\mathbb C(w)\), and the root derivative is nonzero.
We cite this for attribution and give the argument needed here directly.
If the surface has a nonempty proper open and closed part, the number of roots above \(w\) in that part is locally constant and hence constant on \(\Omega\).
It is strictly between zero and \(s\).
The monic factor formed from precisely these roots has single-valued holomorphic coefficients on \(\Omega\).
They grow at most as a fixed power of inverse distance near each removed point and at most polynomially at infinity, by the root bound from the rational coefficients of \(p\).
Thus they are rational.
Indeed multiply away the finitely many possible poles, then apply the Cauchy coefficient estimate to the resulting entire functions of polynomial growth.
The other factor has the same property, contradicting irreducibility.
This argument works after any further finite deletions.

A nonzero element of \(K\) can vanish at only finitely many base points across all branches away from its rational coefficient poles.
To see this, multiply its multiplication matrix on the power basis by the evaluation matrix of the powers at the distinct roots.
The latter matrix is Vandermonde and invertible, and intertwines multiplication with the diagonal matrix of the values.
The multiplication determinant is a nonzero rational function.
This proves the assertion, including that a nonzero common denominator can be used on every sheet away from finitely many points.

<a id="basis"></a>
## A common normalization by polynomial coefficients

Fix a nonzero polynomial \(Q(w)\) clearing all denominators in the multiplication matrices of the fixed generators.
Include its zeros in the deleted set.
Then each member \(f\) of the family satisfies
\[
                      Q(w)^l f=\sum_{i=0}^{s-1} p_{f,i}(w)u^i,
                  \qquad\deg p_{f,i}\le C_0 l                          \tag{3}
\]
with polynomials \(p_{f,i}\), by multiplying the matrices along monomials and padding with \(Q\).
The degree bound uses only the list.
Take \(c(\mathcal F,l)\) to be the largest absolute coefficient on the right over all \(f,i\).
It is positive by the field basis and the nonzero member.
Divide (3) by this number.
On every fixed compact subset of the surface all the normalized right sides have absolute value at most \(e^{C(l+1)}\), by the degree bound, coefficient bound and boundedness of the coordinates.
There is no factor for the size of the family.

Fix one closed disk of positive radius inside \(\Omega\).
Choose a member \(f_0\) and \(i\) attaining the common coefficient bound.
The corresponding normalized polynomial has supremum at least \(e^{-C(l+1)}\) on this disk.
Indeed bound its Taylor coefficients about the center by the supremum and inverse powers of the radius, then translate back to zero by the binomial formula.
The fixed center, radius and degree bound give at most an exponential factor in \(l+1\).
The Vandermonde inverse is uniformly bounded on the disk, since all roots are distinct and the set above the disk is compact.
Thus for this \(f_0\) the normalized function
\[
                           g=Q^l f_0/c(\mathcal F,l)
\]
has \(\log |g|\ge-C(l+1)\) somewhere above the fixed disk.
This point may depend on the coefficients, and can be on a different sheet from any of those used in (1).

<a id="propagation"></a>
## Propagating a lower logarithmic bound across the sheets

Use finitely many open coordinate disks of radii \(r_i>0\) on \(\mathcal X\) whose closures enlarged concentrically by a factor four are still in respective projection charts.
Require the original disks to cover the compact sets above both the fixed disk and \(E\), and to have connected intersection graph.
Such a chain exists by compactness followed by adjoining finitely many disks along paths.
The connected surface is path connected since it is locally path connected.
Equivalently the class reachable by intersecting disks is open with open complement.

Take a common constant \(B\) such that \(v=B(l+1)-\log|g|\ge0\) on the enlarged disks.
At a point of an original disk of radius \(r_i\) where \(v\le B_i(l+1)\), the disk of radius \(2r_i\) about that point contains the original disk and lies in the enlarged one.
The disk mean inequality for \(\log|g|\) gives
\[
                    \int_{\text{original disk}}v\,dA
                                      \le 4\pi r_i^2 B_i(l+1).
\]
Locally this inequality follows by separating the finitely many zeros on the compact disk and using the harmonic mean identity for the nonvanishing factor and the circular mean \(\log\max(r,|a|)\) for \(\log|z-a|\) at center zero and radius \(r\), then integrating in \(r\).
The latter mean follows from the power series for \(\log(1-z)\) for the two strict radius inequalities, sufficient for the integral.
The function is nonzero as a field element and has only isolated zeros here.

On the overlap with each next disk there is a point where \(v\) is bounded by a constant times \(l+1\), using the positive area of that fixed overlap.
Starting at the point from the coefficient estimate and iterating, we get the integral bound \(O(l+1)\) on every original disk.
All starting disks and required paths belong to one fixed finite collection, so the constants can be uniform.
Integrating over the inverse image of \(E\) uses just these area elements from projection, counting every sheet.
In particular the same bound holds on any measurable choice of one sheet per point.
For the logarithm of the maximum use the common upper bound and this lower integral bound for \(f_0\).
Removing \(l\log|Q|\) costs \(O_E(l)\) since \(Q\) is bounded away from zero on \(E\).
This proves (1).

<a id="flag"></a>
## Algebraic irreducible factors at numerical levels

Over an algebraic closure of \(\mathbb C(w)\), take a composition flag of the given rational tuple by successive choices of invariant subspaces of smallest positive dimension on the successive quotients.
Use a basis adapted to this flag.
Its finitely many entries lie in one finite extension \(K\).
On every diagonal quotient choose a list of words, including the empty word as needed, forming a basis of its full matrix algebra over the algebraic closure.
Here we use [the Jacobson density theorem, Hun74, IX.1.12, pp. 420–421](../literature/pdf/Hun74.pdf#page=446).
Indeed the generated unital algebra acts faithfully and simply on the quotient.
Any endomorphism commuting with the action is linear over the algebraically closed field because scalar matrices are present.
Subtracting an eigenvalue gives a nonzero kernel invariant under the action, so the endomorphism is scalar.
Density thus prescribes arbitrary images on a finite field basis of the quotient, giving the entire matrix algebra.
The chosen word matrices have entries in \(K\) and nonzero basis determinant there.

Remove the finitely many base points needed for the denominators and invertibilities of the change of basis and these word determinants.
On every remaining branch the flag specializes with the same sizes and with irreducible diagonal blocks, since their words still span full matrix algebras.
Remove also any exceptional values for the active entries.
For each block and sign pattern the equations \(S B_j=\sigma_jB_j^{\mathsf T}S\) are a linear system over \(K\).
Any nonzero solution over the algebraic closure is invertible by irreducibility and uniqueness holds up to scalar by the same commutant argument.
Transposition preserves the system, giving a fixed transpose sign in the one-dimensional case.
Nonvanishing pivots give the same dimension after specialization, and a nonzero solution over \(K\) when one exists.
Exclude the finitely many extra singularities of these pivots and solutions.
This proves the asserted consistency for every branch.

For completeness, two numerical flags have the same simple factors up to permutation and isomorphism.
Induct on dimension and compare their first nonzero simple subspaces \(V_1,V_2\).
If equal, pass to the quotient.
Otherwise their intersection vanishes, and one can compare the quotients by each of them with flags beginning with the image of the other, using induction.
The two new lists have the same remaining factors by induction on the common quotient by \(V_1+V_2\).
This gives the claim.
The same multiplicities also follow from [the comparison by word traces](Yin_C_F0418_v1.md#rational).
For two Borel flags the permutation and channel similarities can be chosen measurably by finite tests for equivalence and linear elimination for the intertwiners.

<a id="minor"></a>
## Applying the area bound to the signed sums

Absorb \(\widehat U\) into the \(W_j\).
Choose a fixed list of generators containing the \(B_j\) entries and the finitely many \(K\)-coefficients of the presentations for \(C\), and use a common denominator \(h\) with \(C=C_0/h\).
After specialization of the scalar parameters the entries of \(C_0,h\) have bounded degree in these generators.
Let \(H=M_{T,T}\).
For individual channel and site coordinate lists \(I,J\) on \(O\) of the same order \(r\le k+1\), multiply the minor of \(CL\) by the **same** factor
\[
                                 h^{k+1}\det H .
\]
The result is
\[
        h^{k+1-r}\det\begin{pmatrix}
                    H & M_{T,J}\\
                    (C_0 M_{O,T})_{I,:}&(C_0 M_{O,O})_{I,J}
                    \end{pmatrix}
\]
by Schur complementation, with the empty-block conventions.
Its degree in the fixed list is \(O(1+|T|)\), since \(r\le q|T|+1\).
This works for either ordering of \(I,J\) in the signed sum.
The common factor is nonzero in \(K\), hence nonzero off a finite exceptional set depending on the specialization.
Both families for the ratio contain a nonzero member by the empty order.
Apply (1) to the two cleared families with the same degree allowance.
Their log normalizations subtract to give \(\gamma\) and the common factor cancels.
This proves (2).

For the probabilistic assertion first restrict to the stated hypotheses and \(|T|\le\delta N\) for fixed \(\delta>0\).
Conditional on the data, (2) on the two bounded regions and the triangle inequality give a mean bound of order \(\delta+1/N\) for the absolute log difference divided by \(N\), with the reciprocal areas absorbed in the constants.
Take the upper limit using Markov and then let \(\delta\downarrow0\).
This proves the assertion without any magnitude bound on the matrices or on the coefficients of the minors.

## Current assessment

[Selected decision](#decision-branches-reviewed)

## Assessment history

### Decision branches-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:15 |
| status | open |
| reason | A common coefficient bound supplies one lower value over a disk. Propagation through a finite chain of charts controls all measurable branches. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Area comparison](#statement) | Arbitrary families on a finite extension, flags and two levels of a signed ratio. |
| argument | [Curve](#curve) | Full proof starting with the field and connectedness of the root surface. |
| support | [Basis](#basis) | Fixed list, degrees, coefficient maximum and lower bound on some sheet. |
| support | [Propagation](#propagation) | Disk integrals on every selected sheet. |
| support | [Flag](#flag) | Word determinants, sign systems and comparison of numerical flags. |
| support | [Minors](#minor) | Simultaneous clearing and conditional comparison. |
| dependency | [Primitive element](../literature/pdf/Hun74.pdf#page=313) | Hungerford V.6.15(i), pp. 287–288, for a finite separable extension. |
| support | [Connectedness](../literature/pdf/Mil24.pdf#page=1) | Milne Proposition 15.1, pp. 1–2, attribution for the smooth curve case proved directly. |
| dependency | [Density](../literature/pdf/Hun74.pdf#page=446) | Hungerford IX.1.12, pp. 420–421, on the faithful simple module over the generated algebra. |
| support | [Word trace comparison](Yin_C_F0418_v1.md#rational) | Earlier comparison of the multiplicities in numerical flags. |
| dependency | [Signed ratio](Yin_C_F0422_v1.md#statement) | The two orders of maxima defining the statistic. |

### Decision branches-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:20 |
| status | proved |
| reason | A lower estimate on one sheet propagates through the connected surface, with constants independent of the chosen members and of the specialization. Independent inspection verified the field, area, flag and minor arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Area comparison](#statement) | Arbitrary families on a finite extension, flags and two levels of a signed ratio. |
| argument | [Curve](#curve) | Full proof starting with the field and connectedness of the root surface. |
| support | [Basis](#basis) | Fixed list, degrees, coefficient maximum and lower bound on some sheet. |
| support | [Propagation](#propagation) | Disk integrals on every selected sheet. |
| support | [Flag](#flag) | Word determinants, sign systems and comparison of numerical flags. |
| support | [Minors](#minor) | Simultaneous clearing and conditional comparison. |
| dependency | [Primitive element](../literature/pdf/Hun74.pdf#page=313) | Hungerford V.6.15(i), pp. 287–288, for a finite separable extension. |
| support | [Connectedness](../literature/pdf/Mil24.pdf#page=1) | Milne Proposition 15.1, pp. 1–2, attribution for the smooth curve case proved directly. |
| dependency | [Density](../literature/pdf/Hun74.pdf#page=446) | Hungerford IX.1.12, pp. 420–421, on the faithful simple module over the generated algebra. |
| support | [Word trace comparison](Yin_C_F0418_v1.md#rational) | Earlier comparison of the multiplicities in numerical flags. |
| dependency | [Signed ratio](Yin_C_F0422_v1.md#statement) | The two orders of maxima defining the statistic. |
| review | [Independent review](../audits/reviews/Yin_R_F0427_v1.md#finding) | The full assertion, including arbitrary measurable choices of sheets and the conditional two-level estimate. |
