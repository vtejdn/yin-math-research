---
author: Yin
---

# Primary decomposition and recovery from local annihilators

## Finding

At 2026-12-20T21:30 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1036_v1.md#statement) and [argument](../../claims/Yin_C_A1036_v1.md#argument) in the [revision registered at 2026-12-20T21:26 UTC](../../claims/Yin_C_A1036_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I formed my findings from the claim, its mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) at the relevant scope.
I received no development discussion, author defense or prior assessment of this proof.
I then compared the reviews of its dependencies at the uses below.

**Mathematical finding.**
The argument proves (1)–(3), including uniqueness, the characterization of extreme points and both directions of the affine correspondence.
I found no unresolved mathematical step for the stated Noetherian algebras or for abstract Sylvester ranks.
The estimate is uniform over bounded input widths for a fixed primary rank.
The result leaves the classification of ranks on the individual local rings open in general and does not settle the wider Task.

### The atoms and their ranks

The hypotheses on \(E,K,A\) give the compact Hausdorff constructible spectrum and regular probability of [C1034](../../claims/Yin_C_A1034_v1.md#a-spectral-measure).
I compared the probability argument with [R993](Yin_R_A0993_v1.md#finding), including the clopen partitions and [Riesz representation](../literature/BHV08/readme.md#regular-probability-measures).
Finite cylinders are a basis and their masses determine the regular probability by uniform approximation of continuous functions.
A scalar outside the proposed prime has all power ranks one when its first rank is one by the Sylvester lower bound.
Conversely a limiting power rank of one forces the first rank to be one by monotonicity.
Thus the two primary tests agree by (1) of C1034.

The ascending chain condition gives a maximal member of any nonempty collection of primes.
Its finite generating set cuts out a clopen set containing only that member within the collection.
For each positive integer \(k\) there are at most \(k\) points of mass at least \(1/k\).
The measure left after subtracting all positive point masses is nonnegative by countable additivity and regular by domination.
Each compact subset of the union of its open null sets has a finite cover by such sets, so that union has measure zero.
If the remainder were nonzero, its support would therefore have an isolated point with an open neighborhood of positive remaining measure concentrated at that point.
This contradicts removal of its point mass.

The [operations in C1034](../../claims/Yin_C_A1034_v1.md#splitting-at-one-central-function) are positive in cone order.
In particular positivity of \(Q_a\) follows from the estimate on \(n\) inputs with error \(n(\rho(a^j)-\rho(a^{2j}))\) tending to zero.
Centrality and the cofinal diagonal in the two exponents give \(P_aP_b=P_{ab}\).
Consequently each additional condition splits a term into two unnormalized ranks and the mass of a finite term is its cylinder probability by inclusion and exclusion.
The finite subsets of \(A\) form a directed set even for uncountable \(A\).
Outer regularity at the singleton makes the infimum of these cylinder probabilities its mass.
Each matrix value decreases to a limit, and closedness of the rank axioms applies both to the terms and to the differences from any fixed earlier term.
The opposite projection at \(a\) therefore kills the limit by positivity as soon as it kills a dominating term.
This inference needs no continuity of that projection.

Finitely many distinct primes are separated by taking one distinguishing element for each pair.
Their limiting ranks together lie below \(\rho\) in cone order by the common finite splitting.
The bound \(\min(m,n)c\) for an \(m\)-by-\(n\) matrix at mass \(c\) gives convergence of the countable sum.
The remaining rank has mass zero and hence vanishes on every matrix.
For any proposed decomposition the same finite projections fix the weighted summand at the indicated prime and send the rest to nonnegative ranks.
Thus that summand lies below \(u_{\mathfrak p}\) in cone order.
The countable mixture of point masses is regular by truncation to finitely many points with arbitrarily small tail.
The same tail bounds the error uniformly in the power in (1) of C1034, so the mixture equals \(\mu_\rho\).
Equal masses force equality of the comparable summands.
Two or more positive masses give a nontrivial convex split, while a point mass forces both parts of any convex split to have that same measure.
This proves the extremality criterion.

### Localization and restriction

I checked [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) and [R979](Yin_R_A0979_v1.md#finding) for preservation of matrix rank under a full central multiplier, and checked the zero divisor case here.
If \(X/s=Y/t\) as matrices in \(B\), finiteness of the entries gives a common \(v\in A\setminus\mathfrak p\) with \(vtX=vsY\) in \(S\).
All three denominators have rank one, so multiplication by their diagonal repeats preserves rank by the Sylvester inequality.
Thus the two numerator ranks coincide.
Clearing a common denominator for blocks and multiplying denominators for products verifies the axioms, and invertibility in the localization forces this extension.
The same calculation gives \(\rho_{\mathfrak p}((a/s)^j)=\rho_{\mathfrak p}(a^j)\) for \(a\in\mathfrak p\).

Each \(\mathfrak m^j\) is finitely generated and acts by central scalars, so \(W_j\) is a submodule defined by finite equations.
The kernel of \(B\to B_j\) is \(B\mathfrak m^j\) by exactness over \(K\).
Hence all choices of lifts act identically on \(W_j\).
The zero lower submodule in [C1034, (4)](../../claims/Yin_C_A1034_v1.md#subquotients-of-systems-of-equations) gives the rank axioms on these images, with mass \(d_u(W_j)\).
The proof uses projections of graphs of additive maps, which do not require a matrix acting on the left to be module linear.

For \(r\) visible and \(s\) hidden coordinates, let \(D x+H y=0\) be a system over \(B_j\).
Write \(\eta\) for the rank induced on \(W_j\) and \(e=d_u(W_j)\).
After restricting all coordinates to \(W_j\), [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) gives projected dimension
\[
  \big((r+s)e-\eta([D\ H])\big)-\big(se-\eta(H)\big)
      =re-\eta([D\ H])+\eta(H).
\]
The second term measures the kernel of projection by setting \(x=0\).
The identity also holds for zero mass.
For \(i\le j\), imposing the equations for \(W_i\) inside \(W_j\) gives exactly \(W_i\), as \(\mathfrak m^j\subseteq\mathfrak m^i\).
The same argument starts over \(B_l\) for \(l\ge j\).
This verifies transitivity for the image formula and consequently the adjacent identities in (2).

### Exhaustion and reconstruction

For \(h>0\), every degree \(hj\) monomial in the \(h\) generators contains some \(a_i^j\).
The intersection bound from [C1034](../../claims/Yin_C_A1034_v1.md#finite-simultaneous-filtrations) gives
\[
  0\le 1-e_{hj}\le \sum_{i=1}^{h}\rho_{\mathfrak p}(a_i^j)\longrightarrow 0.
\]
Monotonicity then gives convergence at every level.
For \(\mathfrak m=0\) all annihilators are already full.
For a normalized rank \(u\) inducing \(\eta_j\), the image and kernel identity gives the exact difference
\[
  u(T)-\eta_j(T_j)
   = n(1-e_j)-\big(d_u(\ker T)-d_u(\ker T\cap W_j^n)\big).
\]
Image inclusion gives the lower bound zero and kernel inclusion gives the upper bound in (3).
This includes empty sizes and is independent of the output height.

Conversely, pulling (2) back along \(B\to B_j\) gives increasing matrix values by image inclusion.
The masses increase to one, so the values are bounded and the closed axioms give a normalized limiting rank.
For fixed \(j\) the restriction to \(W_j\) at every \(l\ge j\) is \(\eta_j\) by transitivity, starting with the full module at \(l=j\).
The dimension formula is a finite linear combination of matrix coordinates and the mass, unchanged by pullback.
It therefore keeps this very value in the limit.
Units outside \(\mathfrak p\) have full rank, and \(a^jW_j=0\) for \(a\in\mathfrak p\) gives \(u(a^j)\le 1-e_j\) by the same input estimate.
Thus the restriction to \(S\) is primary and its unique extension recovers \(u\).
The formulas, denominator clearing and pointwise limits preserve convex combinations in both directions.

The successive quotients \(\mathfrak m^i/\mathfrak m^{i+1}\) for \(0\le i<j\) have finite dimension over \(\kappa(\mathfrak p)\) by finite generation, giving finite length of the local coefficient ring.
At \(j=1\) the residue field is \(\operatorname{Frac}(A/\mathfrak p)\), an arbitrary extension of \(K\) as allowed by [C1023](../../claims/Yin_C_A1023_v1.md#statement).
I checked the successive field and directed union arguments against [R982](Yin_R_A0982_v1.md#finding).
Uniqueness there applies on the tensor product itself to all normalized competitors, hence gives the stated value after rescaling, with the zero rank forced at zero mass.
A nilpotent block of size \(b\) contributes \(\min(j,b)\) to the kernel dimension at level \(j\).
Dividing by total sizes two and four gives the two first masses \(1/2\) and the distinct second masses \(1\) and \(3/4\).

### Source scope

I used the [rectangular rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) of §2.4 and the projection calculation checked in [R940](Yin_R_A0940_v1.md#finding).
The formula agrees with [Liu and Zhang, Lemma 4.9](../literature/LZ26/readme.md#yin), with the two coefficient blocks relabeled and a sign changed.
The cited dependency reviews and source inspections suffice at the uses above.
I did not re-audit the original external proofs.
The countable concentration step is the classical assertion that regular probabilities on compact Hausdorff scattered spaces are purely atomic.
The reviewed argument proves the needed assertion directly.
Its bibliographic attribution remains to be checked outside the supplied sources, as reported to the responsible agent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 statement](../../claims/Yin_C_A1036_v1.md#statement) | All stated ranks and Noetherian algebras, (1)–(3), extremality, affine bijection, Artinian quotients and higher information. |
| [Finding](#finding) | [C1036 argument](../../claims/Yin_C_A1036_v1.md#argument) | Whole argument from scatteredness and cone projections through localization, transitivity, limiting ranks and the Jordan example. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#statement) | Constructible topology, regular probability and central powers. |
| [Finding](#finding) | [C1034 splitting](../../claims/Yin_C_A1034_v1.md#splitting-at-one-central-function) | Commutation, positivity and complementary idempotents. |
| [Finding](#finding) | [C1034 subquotients](../../claims/Yin_C_A1034_v1.md#subquotients-of-systems-of-equations) | Rank on the annihilator with zero lower submodule. |
| [Finding](#finding) | [C1034 filtration](../../claims/Yin_C_A1034_v1.md#finite-simultaneous-filtrations) | Finite monomial bound on dimensions of common kernels. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Projection, kernel, transport and monotonicity for equations on all left modules. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) | Full rank central multipliers and localization, with equality of fractions checked here also for zero divisors. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Uniqueness for the residue extension of the center with the given complete simple regular coefficient ring. |
