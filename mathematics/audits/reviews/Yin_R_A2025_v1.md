---
author: Yin
---

# Independent review of translated boxes in Fourier supports

## Finding

At 2026-12-27T09:34 UTC I reviewed the full statement and argument of [C2058 v1](../../claims/Yin_C_A2058_v1.md#decision-initial), dated 2026-12-27T09:31 UTC, for Yin.
I worked as an isolated agent outside proof development, with the fixed mathematical inputs, the relevant Task contracts and the applicable rules.
I formed my findings before consulting the selected decisions and review coverage of the dependencies.
I received no prior verdict on C2058.

I find (1), (2) and the application under (3) correct.
The subgroup on each side has fixed positive rank, possibly smaller than the ambient rank, and the same two sets work for all pairs of their elements.
The group conclusion retains the Fourier cover and the conjugate intersection assumption of C2056.
It gives a sufficient condition for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and leaves the general question and the deletion problem in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) open.

### Growth and restriction

Put \(R=QQ^*\).
The exceptional torus set is null by slicing in a variable with a nonzero coefficient polynomial and applying induction to that coefficient.
For real \(s>N+2\), the positive-part extension gives a \(C^N\) representative of \(PQ^*R^{s-1}\).
After \(k\) angular derivatives of \(z^{-h}PQ^*R^{s-1}\), factoring out \(R^{s-1-k}\) leaves a Laurent numerator.
Each further derivative replaces that numerator \(U\) by \(R\partial U+(s-1-k)U\partial R\).
Multiplying by \(R^{N-k}\) therefore puts every numerator in one box of side \(O(1+N)\), uniformly in \(s\).
Integration by parts gives exactly the shifted coefficients multiplied by the required monomials in \(n\).

For each fixed \(N\) all minors larger than this box count vanish on a real interval.
On compact subsets of \(\operatorname{Re}s>0\) the factors \(|Q|^{2s}\log^j|Q|\) are essentially bounded uniformly for each \(j\), so the coefficient integrals against \(f\in L^1\) are holomorphic.
The minors vanish throughout the half-plane and converge to the corresponding minors at zero by domination by a constant times \(|f|\) along \(0<s\le1\).
Point evaluations separate each finite span, so this bounds the actual dimension in (4).
Summing bounds handles finite lists and their fixed linear combinations.

For a coordinate plane the \((N+1)^{r-s}\) lifted lists restrict to independent copies on the separate planes because the shift in the last variables is \(-l_0\) and the interpolation factor selects \(l_0\).
Their degrees are at most \((1+r-s)N\), so dividing the ambient bound by the number of copies gives exponent \(s\).
Translation and integral basis changes cost at most linear growth in the shift bound.
A primitive subgroup extends to a basis by reducing a primitive vector by the Euclidean algorithm and continuing in the quotient, where the image is again primitive.
For any subgroup of full rank in its saturation, the coordinate change has a rational inverse, so its polynomials extend with unchanged degree and its shifts remain of size \(O(N)\).
These checks cover arbitrary affine lattice restrictions.

### The supporting component

Noetherianity gives finite irreducible decomposition for both closures used in the proof.
Containment \(C\subseteq C+h\) implies \(p-kh\in C\) for \(p\in C\) and all nonnegative integers \(k\).
Polynomial restriction to this line proves equality, giving antisymmetry modulo translations and the stated maximal choice.
The same line calculation makes \(C\) invariant under the complex span of its stabilizer \(L\), hence \(L\) is saturated.

If a complementary coordinate varies, irreducibility gives infinitely many values of it, each with all first \(s\) coordinates available.
This proves independence of the indicated \(s+1\) variable monomials on each translate.
For a second component \(C'\), an inclusion \(C-h\subseteq C'-h'\) forces equality by maximality, and equality determines \(h'-h\) modulo \(L\).
On the chosen complementary grid this forbids at most one displacement per component and its negative for the reverse inclusion.
Greedy selection thus retains a fixed positive fraction of the grid.
On each selected translate the support points avoiding all other selected closures are dense, since those other closures cut out only a finite union of proper closed subsets there.
Testing a linear relation at those points gives independence across all lists, forcing growth at least of order \(N^{r-s}N^{s+1}\).
This contradicts (4).
The complementary projection is consequently a point and actual integer support points occur on \(C\).
Since \(C\) is infinite, the corresponding affine lattice has positive rank and dense restricted support.

### Simultaneous shifts and one rectangle

Finite unions of polynomial exceptional sets remain exceptional, also after translating.
Thus rational scalars and invertible semilinear shifts act on the indicated classes.
For \(m\) independent translates with bound \(H\), polynomial multiples give \(m\binom{N+s}{s}\) independent sequences.
Taking \(N\) to infinity with \(H\) fixed bounds \(m\) independently of \(H\).
In a basis from the translates, uniqueness yields
\[
 M_{h+k}(z)=M_h(z+k)M_k(z),\qquad M_{-h}(z+h)M_h(z)=I.
\]
If the span is zero, all coordinates vanish off a common proper algebraic set.

For each shift restrict the source base and its translated target simultaneously to the open sets of validity of (5), omitting poles and the projection closures of nondominant components.
The two inverse regular maps identify the actual graph points there and hence their relative closures.
Each dominant component meets this open set densely, so the maps permute precisely these components and composition on common open domains gives a group action.
Its kernel has finite index.
On a fixed component the finitely many inverse images of a nonempty open set under shifts in that kernel are dense open on their respective domains.
Intersecting them, avoiding the other components and excluding finitely many base points and their required translates still leaves a nonempty open set containing an actual graph point.
Here dominance and \(s>0\) justify the exclusions.

Dense scalar support forces \(B(z)v\) to be generically nonzero on some dominant component, since otherwise the support projects into finitely many proper closed sets.
For increasing boxes keep an unbounded subsequence of starting points in one residue class modulo the fixing subgroup.
Every finite pattern fits after translation into a sufficiently large box, proving (1).
The series for \(1/(2-z_1)\) has coefficients \(2^{-k-1}\) at \(ke_1\) for \(k\ge0\) and zero elsewhere, confirming the rank limitation.

For vectors, a functional annihilating the span \(V\) of regular values on all the specified components must have finite support upon evaluation on \(a\).
Otherwise the scalar argument gives an affine restriction with dense support, contradicting annihilation on its dominant components.
A basis of the annihilator gives a single finite exceptional set for \(a(x)\in V\), and likewise for \(b(y)\in W\).
If \(\beta\) vanished on \(V\times W\), the exceptional rows and columns would cover the support.
Bilinearity therefore gives two actual regular values \(v_*,w_*\) with nonzero pairing.

Each row box passes the test against \(w_*\) and all earlier columns.
The common open condition contains the point giving \(v_*\), because each earlier column passed the test against \(v_*\).
The column choice obeys the reversed implication.
At each finite stage the previously chosen opposite indices exclude only finitely many additional indices by the two finiteness hypotheses on \(S\).
Initial deletions and repeated indices cost finitely many more.
Every cross pair is checked when its later side is chosen, so independently retaining one unbounded residue subsequence on each side preserves all pair tests.
This proves (2), including the invariance under a common nowhere zero multiplier.

### Application to the projection

The countable reduction, saturation by adjunction and central Fourier uniqueness in C2052 and C2056 retain the entrywise support inclusion on a common conull set.
Finite overlaps make the restricted row output polynomial, and orthogonality to the restricted kernel gives the rational row in C2052 (8).
Consequently the finite corrections in C2056 (4) leave only the pairs in \(E_{ab}\) as possible mixed terms.
These steps use no exclusion of products.

For \(K=B_i\cap B_j\), inserting \(u_e\) and \(u_e^{-1}\) for \(e\in K\) preserves the formal product and enumerates its decompositions at \(xy\) exactly once.
The averaged array \(T'\) satisfies
\[
 |K|\alpha(x,y)T'(x,y)=\widehat{(F_i F_j)_{ab}}(xy).
\]
Thus in the original idempotent equation every nonzero position requires a competing product or a single coset or point.
An infinite intersection of \(xB_j\) with \(B_s v\) requires \(s=j\) and \(x\in B_j\), and with \(vB_s\) it requires \(s=j\) and \(x\in vB_j\).
Each permits only finitely many \(x\in B_i\) since \(i\ne j\).
Inversion gives the column assertion.
After those finite deletions the remaining single cosets and points give an admissible forbidden set.

A finite partition into pairs of lattice cosets preserves failure of strip support on at least one piece.
On each side translate the representative back on the right and compress to the lattice.
A common left Laurent denominator commutes with compression, since lattice translations preserve the lattice and its complement.
This identifies the compressed bounded function with the corresponding rational coefficient almost everywhere, including for factors modified by the intersection units.
The change from lifted monomials times the representative to the twisted basis contributes one common phase per index on each side.
Thus (2) applies to the complete coset arrays with the indicated deletions.
The two affine lattices give right cosets of fixed positive-rank subgroups of \(Y_i,Y_j\), so the rectangle forces \((i,j)\in D'_{ab}\).
This use of C2055 needs neither abelian quotient groups nor its extra hypotheses for reversing factors.

Outside \(D'_{ab}\), evaluation on pairs separates the finite tensor spans by linear injectivity on bounded factors.
Truncating first to the strip rows and then to the remaining parts of the strip columns therefore preserves the formal tensor and puts its product in \(\mathcal W\).
All pairs were tested against the original identity.
For the remaining pairs (3) ensures that the two exterior multipliers of C2056 (5) clear at least one factor of every product.
An empty list requires no multipliers.
Linear injectivity on \(\mathcal W\) and cancellation of the formal units prove idempotence entrywise.
The original expression still has the linear form and selfadjointness required for the unchanged character descent, giving the formal lift and the integer trace summed on the diagonal.

### Sources and limits

I checked the selected decisions and the applicable independent coverage in [R2019](Yin_R_A2019_v1.md#finding), [R2022](Yin_R_A2022_v1.md#finding) and [R2023](Yin_R_A2023_v1.md#finding) for the unchanged inputs above.
I used the primary-source check recorded in C F0091 for the Stacks Project, Section 10.31, tag 00FM, on finite type algebras over a field.
It applies to the polynomial coordinate rings over \(\mathbb C\), where ascending chains of vanishing ideals give stabilization of descending chains of closed sets.
I did not re-audit the source proof or the full chains behind the accepted group results.
C1373 supplies a comparison with a one-variable shift space only.
I found no unresolved substantive source input and make no judgment on novelty or the completeness of the bibliographic search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2058 v1 statement](../../claims/Yin_C_A2058_v1.md#statement) | All hypotheses and conclusions (1)–(3), fixed cosets and steps, exceptional positions, group trace and formal lift. |
| [Finding](#finding) | [C2058 v1 argument](../../claims/Yin_C_A2058_v1.md#argument) | Whole proof, including (4) for singular quotients, affine restrictions, maximal components, (5), simultaneous boxes, the single rectangle and the twisted application. |
| [Finding](#finding) | [C2056 v1](../../claims/Yin_C_A2056_v1.md#decision-reviewed-two-ends) | Entrywise active pairs, decomposition, two exterior multipliers, linear injectivity and descent after the strengthened strip test. |
| [Finding](#finding) | [C2052 v1](../../claims/Yin_C_A2052_v1.md#decision-reviewed-projection-support) | Recovery through (8), averaging (9)–(10) and formal tensor truncation independently of the earlier product exclusion. |
| [Finding](#finding) | [C2055 v1](../../claims/Yin_C_A2055_v1.md#decision-reviewed-reversed-product) | Exceptional cosets and rational coefficients with common phases, checked for both factors in the present virtually abelian groups. |
| [Finding](#finding) | [C F0091 v1](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Recorded source verification of Noetherianity for the finite-dimensional affine spaces used here. |
| [Finding](#finding) | [C1373 v1](../../claims/Yin_C_A1373_v1.md#a-uniform-bound-on-consecutive-zeros) | Comparison only with the semilinear action on eventual sequences in one variable. |
