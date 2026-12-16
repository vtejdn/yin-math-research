---
author: Yin
---

# Functions of a cyclic group element in an ambient rank closure

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0003_v3](../tasks/Yin_T_A0003_v3.md#contract) | Compare regular expressions and rank limits supported on abelian and locally virtually abelian subgroups in the original group versus multi-copy amalgams, extending the C733 and C737 determinant-class descent toward sign-free hypotheses. |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Establish single-matrix determinant-class divergence from any failure of abelian-subgroup rational-function descent across all groups (C733) and torsion-free groups (C737). |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Determine whether complex rank integrality forces the rational subgroup intersection proved for finite-rank subgroups with transcendental eigenvalues in C808. |

## Route

| Field | Value |
| --- | --- |
| parent | [Yin_S_A0013](Yin_S_A0013.md#route) |
| disposition | active |
| priority | Test whether integral ranks give rational abelian intersections and whether the eigenvalue assumption of C808 confines the support to a finitely generated subgroup without a universal determinant hypothesis. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Cyclic traces in S13](Yin_S_A0013.md#divergence-from-a-nonconstant-cyclic-trace) | Carries cyclic and abelian subgroup intersection descent for elements whose nonconstant Fourier coefficients vanish after the 15 December 2026 harmonic singular-count bound. |
| feedback | [S39](Yin_S_A0039.md#absolute-phases-and-individual-divergence) | The orbit construction must retain enough positive singular mass to pay for the interval selection. |
| feedback | [S25](Yin_S_A0025.md#trace-loss-for-layered-matrices) | Both the number of copies of an input and the trace of the corner in which it is evaluated count toward this comparison. |

## Question and criterion

Let \(h\) have infinite order in a discrete group \(G\), write \(U_H=L^0(\mathcal N(H))\) for the \(*\)-algebra of operators affiliated with \(\mathcal N(H)\) on any subgroup \(H\le G\), and let \(E_{\mathbb C}(G)\subseteq U_G\) denote the complex rank closure of the \(*\)-regular closure of \(\mathbb CG\).
Under individual determinant class throughout all groups ([C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent)), and under individual determinant class throughout torsion-free groups paired with failure of torsion-free strong Atiyah ([C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent)), every element of \(E_{\mathbb C}(G)\cap U_{\langle h\rangle}\) (and more generally \(E_{\mathbb C}(G)\cap U_A\) for any torsion-free abelian \(A\le G\)) is now proved to lie in the rational function field \(\mathbb C(h)\) (respectively \(\operatorname{Frac}(\mathbb CA)\)), extending earlier almost-invariant-vector cases ([C548](../claims/Yin_C_A0548_v1.md#statement)) and nonconstant characteristic-function exclusions ([C694](../claims/Yin_C_A0694_v1.md#consequences-for-complete-deletion)).
This conditional baseline simplifies abelian and locally virtually abelian edge intersections under universal determinant class, while two core difficulties survive unconditionally: first, universal individual determinant class itself remains open in A0006, and second, even complete rational descent on abelian subgroups does not by itself recover non-abelian kernel projections over the original group in A0003.
A determinant hypothesis is unnecessary in the following case.
For a finitely generated ambient group suppose every nonidentity element of the abelian subgroup \(A\) has a transcendental eigenvalue in some finite-dimensional unitary representation.
Then [C808](../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues), independently checked in [R760](../audits/reviews/Yin_R_A0760_v1.md#finding), gives freeness of \(A\) and a field in the intersection.
With finite rational rank, equivalently a uniform dimension bound under this hypothesis, the intersection equals \(\operatorname{Frac}(\mathbb C A)\).
The same conclusion holds in groups mapping to the given one identically on \(A\).
The [kernel interpolation proof](../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) and [R759](../audits/reviews/Yin_R_A0759_v1.md#finding) also allow a moving positive-trace eigenspace in a finite tracial algebra.
The [alternate multiplication matrix calculation](../drafts/Yin_D_A0133.md#the-simultaneous-system) remains unverified and is only a possible tool for the coefficient question.

## Mechanism of the conditional determinant-class baseline

1. **Exact regular expressions in a multi-copy amalgam.**
   A uniform positive trace gap \(\gamma>0\) for nonzero projections in \(E_{\mathbb C}(\Gamma_\infty)\cap U_H\) on the countable amalgam \(\Gamma_\infty\) of copies of \(G\) over \(H\) recovers exact subgroup-supported projections from rank approximants via three copies ([C699](../claims/Yin_C_A0699_v1.md#decision-reviewed-three-copies)), allowing high-degree polynomial tests to reuse a single fixed regular expression.
2. **Grid independence and sparse period selection on cyclic orbits.**
   On a cyclic orbit of length \(q\), multiplication in the Fourier representation acts at \(q\)-th roots of one Haar variable, where rectangular monomials \(X^a f(X)^b\) beyond [C548](../claims/Yin_C_A0548_v1.md#passing-between-periods) concentrate small singular values ([C706](../claims/Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials)) and pair with sparse character or two-tree carry selectors ([C732 v2](../claims/Yin_C_A0732_v2.md#decision-reviewed-sparse-sets), [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent)) to eliminate both algebraic and transcendental nonrational functions.

## Algebraic functions and local approximation

[C698](../claims/Yin_C_A0698_v1.md#decision-reviewed-cyclic-algebraic-functions) and [R649](../audits/reviews/Yin_R_A0649_v1.md#finding) give relative algebraic closure of \(\mathbb C(h)\) in the cyclic intersection under individual determinant class for all groups.
With the assumption of determinant class only on torsion-free groups the argument also assumes that complex strong Atiyah fails in that class.
The measurable selection of an algebraic branch can vary from point to point.
One specializes a single approximation, the polynomial, and just two rank inequalities before repairing the branch on a small exceptional set.
The [cost comparison](../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) is uniform in the period for this one expression.

For the rank closure over the algebraic numbers the same proof excludes nonrational functions agreeing locally on a set of positive measure with a holomorphic function.
In the class allowing torsion a smooth function of the angle suffices.
The analytic condition pays for the length of the list used to select positions.
For an arbitrary measurable function the polynomial approximation may be too slow to pay that cost without rectangular monomials of growing degree in both the function and the circle coordinate.

## Exact expressions in an amalgam of three copies

For \(H\le G\) use the amalgam \(\Gamma_\infty\) of countably many copies of \(G\) over \(H\).
Suppose nonzero matrix projections over \(E_{\mathbb C}(\Gamma_\infty)\cap U_H\) have trace at least \(\gamma>0\).
If \(D\) is a projection in the regular closure approximating an \(H\)-supported projection in the rank closure within rank distance \(\gamma/3\), then the join of the three pairwise meets of its three copies is the exact projection.
For a graph one can allow the same bound on the rank distance of the operators.
The [formula in C699](../claims/Yin_C_A0699_v1.md#decision-reviewed-three-copies) and [R650](../audits/reviews/Yin_R_A0650_v1.md#finding) also give finite recovery of the support of the expectation of any regular projection.
The number of copies for this second question can be arbitrarily large.

For infinite cyclic \(H\), the spectral hypothesis [C694 (8)](../claims/Yin_C_A0694_v1.md#statement) gives \(\gamma=1\) without the half projection.
Thus in testing many powers one can use one fixed regular expression after adjoining two copies.
This removes the error from repeated rank approximation.
It leaves the cost of selecting the coefficient intervals, and the distinction between the larger group and the original one for A0003.

## Arbitrary abelian subgroups and short relations

Under individual determinant class throughout all groups, [C703](../claims/Yin_C_A0703_v1.md#decision-reviewed-abelian-algebraic-functions) and [R654](../audits/reviews/Yin_R_A0654_v1.md#finding) give relative algebraic closure for every torsion-free abelian subgroup \(A\).
With individual determinant class assumed only for torsion-free groups one must again assume failure of complex strong Atiyah in that class.
The quantitative version excludes every measurable selection of a root of an irreducible equation of degree \(r\ge2\) by a positive rank distance from the actual regular closure with algebraic coefficients.
The bound depends only on \(r\).

Under the same respective hypotheses [C705](../claims/Yin_C_A0705_v1.md#decision-reviewed-short-words) gives finite generation of a subgroup supporting each function in the intersection with \(U_A\).
For a fixed regular approximant with error at most a fixed \(\delta<1/2\), the subgroup can be generated by the short words in its labels landing in \(A\).
The length bound is uniform over the groups in the class.
[R656](../audits/reviews/Yin_R_A0656_v1.md#finding) checks the strict threshold, the limit of one half in the class with torsion and the change of coefficients.
One can test rational coefficients and actual expressions on finitely generated free abelian subgroups to decide the universal descent assertion.
The working [fixed-subgroup amenable-quotient draft](../drafts/Yin_D_A0132.md#the-coefficient-comparison-at-a-fixed-subgroup) removes the extra circle variables in C705 (2) over the original torsion-free abelian subgroup \(A\) without increasing its rank, leaving exact transcendental functions in a finite expression when determinant-class hypotheses are dropped.

## Concentration and the cost of the last row

The [calculation in C706](../claims/Yin_C_A0706_v1.md#decision-reviewed-rectangular-monomials) gives a subsequence of periods with independent columns for the rectangular monomials \(X^aY^b\) evaluated on a transcendental graph.
Only the field on the indicated amalgams is needed here.
For every fixed \(M>0\), a positive proportion of the singular values are below \(e^{-Md}\) eventually, where \(d\) is the number of powers in \(Y\).
The argument localizes to compact subsets on which the values of the function lie in arbitrarily short arcs.
For individual determinant class on all groups the [reviewed conditional implication](../audits/reviews/Yin_R_A0657_v1.md#finding) still requires the interval projection of (6)–(7) there.

A different use of the small directions is to choose a single polynomial over a lattice in coefficient space.
At a place where the degree in \(Y\) costs only linearly, one can take the degree in \(X\) much larger and require the other embeddings to have small coefficients as well, as carried out under single-group \(D(G)\) via [heights](Yin_S_A0041.md#route), whereas under individual determinant class both the integer coefficient sizes and the number of label occurrences in the last row must be paid.

## A deduction with the integral determinant sign

On a single group satisfying the integral determinant bound, [C710](../claims/Yin_C_A0710_v1.md#decision-reviewed-abelian-functions) gives rational functions for every actual regular expression over algebraic coefficients supported on a torsion-free abelian subgroup.
The argument uses many small directions to select one polynomial with algebraic integer coefficients.
It no longer has to realize the interval projection on the finite orbit.
The [lattice estimates in S45](Yin_S_A0045.md#what-a-single-determinant-bound-gives) record how single-group \(D(G)\) handles coefficient sizes across arbitrary abelian subgroups ([C724](../claims/Yin_C_A0724_v1.md#decision-reviewed-arbitrary-torsion)).

## The value determined by the short words

The [argument in C709](../claims/Yin_C_A0709_v1.md#decision-reviewed-recovery-from-relations), checked in [R660](../audits/reviews/Yin_R_A0660_v1.md#finding), separates two kinds of finite data under the [two sets of hypotheses in C705](../claims/Yin_C_A0705_v1.md#statement).
For comparing different groups containing a common abelian subgroup one needs the actual values of the short words in it.
The same graph can then be recovered even over a presentation retaining just those equations.
For testing a proposed list of rational formulas one can instead record ordinary relations and membership in the distinguished subgroup.
The latter data form a compact space.
If all the functions are rational, the rank gap gives a finite list of formulas for every fixed expression and error threshold below one half.

Testing on one fixed group and one fixed word matrix with a power varying in the group still requires every instance in [C709 (4)](../claims/Yin_C_A0709_v1.md#statement).
An effective resolution does not follow from the coding.
The finite formula conclusion was then proved unconditionally under the determinant-class hypotheses of [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) and [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent), whereas refuting sign-free descent would require a single expression defeating every finite list of subgroup-argument formulas across quotients.

## From one equation to a rational function

The [two estimates in S45](Yin_S_A0045.md#arbitrary-torsion-under-one-determinant-bound) separate algebraicity on a large set from equal weights on each irreducible equation.
With the determinant sign, the first estimate permits an unbounded degree at a fixed rank error.
The second uses a fixed degree but tests a growing exponential of a multiplication matrix.
Under individual determinant class the current method does not bound the cost of those growing coefficient arrays.

In the opposite direction [C720](../claims/Yin_C_A0720_v1.md#decision-reviewed-sparse-intervals) excludes several ways to select the long positions in the proposed test under individual determinant class.
The [restriction in S39](Yin_S_A0039.md#an-obstruction-from-the-marked-limit-of-the-expression) concerns nonamenable marked limits at which the adjoint kernel is not spanned by finitely supported columns.
The next argument realizes sparse selections in overgroups by a fixed expression.

## Descent without the extra interval hypothesis

On 16 December 2026 [C733](../claims/Yin_C_A0733_v1.md#decision-reviewed-descent) proved the rational function assertion for every torsion-free abelian subgroup of an arbitrary group under individual determinant class throughout all groups.
The [exact selector in S39](Yin_S_A0039.md#an-exact-expression-for-a-sparse-set-of-binary-characters) suffices even though a single sequence of intervals meeting all of C706 (1) was not used.

* Take the least common multiples of the periods of eight finite field actions.
  Double the field degrees one at a time.
  At each period \(q\), test all dyadic heights between \(q^{1/8}\) and \(q^{3/8}\).
  Dependence at every height forces the same irreducible equation by a resultant bound.
  The two endpoint heights then bound its two degrees separately, enough for divisibility at the next period and rigidity under rotations.
* Alternatively use one field of period \(q=2^{2^i}-1\).
  Translate many copies of a smaller independent rectangle, using approximate diagonal balancing to bound the rank lost in the union.
  Impose the exceptional root conditions on the sum of evaluations only once.
  Each retained exponent set is sparse enough for C732 v2.

The [independent review](../audits/reviews/Yin_R_A0684_v1.md#finding) verifies both arguments, including the uniform directional bounds and the comparison of projections.
The consequences now include the finite list in C709 and the [locally virtually abelian comparison](../claims/Yin_C_A0734_v1.md#decision-reviewed-directed-unions).
These use individual finiteness on groups with torsion as well.
In the torsion-free class under failure of strong Atiyah, [C735](../claims/Yin_C_A0735_v1.md#decision-reviewed-first-returns) supplies the required cost for evaluating powers.
This left open how to select the positions on the relevant orbits with the same class restriction.
In particular permutation of the sites of independent copies of a half projection does not immediately give the finite linear action on the binary characters used in C732.

## Torsion-free descent by keeping a single iterate

On 16 December 2026 [C737](../claims/Yin_C_A0737_v1.md#decision-reviewed-torsion-free-descent) supplied the selection needed within torsion-free groups under failure of strong Atiyah.
Read a path using independent bits and attach another independent tree at each possible stopping vertex.
The shift \(U\) prepends one bit to the path.
After \(j\) iterations the marked event reads the tree at level \(j\).
The adding machine \(h\) changes that tree only at the selected level \(L\) on a carry.
Thus the other projections commute with \(h\).
In the product of the two rows the total error from these positions is bounded by the sum of the dimensions of their output ranges at the one row selected by the first clock.
That error is \(o(1/d)\) while the desired small singular values retain mass of order \(1/d\).

Consequently individual determinant class throughout torsion-free groups, together with failure of strong Atiyah there, yields the two field intersections on every abelian subgroup, the finite formula lists of C709 and equality of the complex filtrations at locally virtually abelian subgroups.
The [independent review](../audits/reviews/Yin_R_A0688_v1.md#finding) also verifies the [graph consequences](Yin_S_A0002.md#torsion-free-graph-tests), where the failure hypothesis can be dropped.
The working [adaptive bit-clock decision-tree bound](../drafts/Yin_D_A0145.md#an-obstruction-for-adaptive-observations-of-the-clock) explains why locally readable path labels on polylogarithmic-cycle bit permutations cannot substitute for this two-tree carry selector.

## Next step and decision conditions

1. **Support and coefficient fields.**
   For infinite rank in C808, prove that each affiliated element of the intersection is supported on some finitely generated subgroup, or exhibit an element with no such support.
   For an amenable quotient, check the [fixed-subgroup coefficient calculation](../drafts/Yin_D_A0132.md#the-coefficient-comparison-at-a-fixed-subgroup) and whether integral ranks suffice in place of the class hypotheses.
2. **Continuation and pause gates.**
   Continue if sign-free unitary or integral-rank hypotheses close Bass–Serre edge descent on new infinite-edge graphs in [S2](Yin_S_A0002.md#torsion-free-graph-tests); pause this subroute if removing determinant-class hypotheses reduces to the same global small-singular-value control already tracked in parent route [S13](Yin_S_A0013.md#route) and [S35](Yin_S_A0035.md#route).
