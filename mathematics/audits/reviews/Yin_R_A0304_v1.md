---
author: Yin
---

# Independent review of complex strong Atiyah for relatively closed analytic doubles

## Review arrangement and inputs

The review was performed for Yin at 2026-12-02T06:53 UTC by a separately organized reviewing agent outside the substantive development of this proof.
The reviewer received the fixed Claim, its necessary mathematical dependencies, the exact Task contract and the applicable rules.
No exploration draft, proof-development dialogue, strategy summary or previous project-review conclusion about this proof was supplied or consulted.
The source unit was consulted for the cited statements, conventions, known source qualifications and inspection limits, after checking the local construction.
The reviewer supplied no substantive repair.

The inspected Claim is [Yin_C_A0377_v1](../../claims/Yin_C_A0377_v1.md), including its entire Statement, Argument, actual congruence-double instance and Source and limitation boundary.
The reviewed text includes the explicit definition of \(b=I+3E_{12}\) before the displayed power formula.
The [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) was read to check its quantifiers and trace convention, without reviewing or accepting completion of that Task.

The external rank inputs were checked directly in the [JZ19 journal original](../../literature/pdf/JZ19.pdf), printed pp. 466–470 / PDF pp. 3–7.
The rank and noncountable-group conventions on printed p. 467, the subgroup convention and Corollary 1.2(4) on p. 468, and Conjecture 3 with Corollary 1.4 on p. 470 were checked against the original; PDF pp. 4, 5 and 7 were also inspected visually.
The relevant portions of [Yin_U001](../literature/JZ19/Yin_U001.md#jz19-u001) supplied the retained source qualifications and the explicit limits of earlier proof inspection.
[Mor15, Exercise 4.9#4](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=92), version 1.0 of April 2015, printed p. 76 / PDF p. 92, was read directly for the two-domain ping-pong attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#whole-proof-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#whole-proof-finding) | [Exact statement](../../claims/Yin_C_A0377_v1.md#statement) | All hypotheses and conclusions, including tail separation, every finite complex matrix, eventual integer ranks and the actual congruence double. |
| [Whole-proof finding](#whole-proof-finding) | [Complete argument](../../claims/Yin_C_A0377_v1.md#argument) | Every local construction and deduction, all group maps and inverses, topology, residual finiteness, marked convergence, rank conventions and the concrete instance. |
| [Whole-proof finding](#whole-proof-finding) | [Source and limitation boundary](../../claims/Yin_C_A0377_v1.md#source-and-limitation-boundary) | Exact external inputs, accepted-theorem depth and exclusion of unrestricted Atiyah, universal-localization and Tor conclusions. |
| [Whole-proof finding](#whole-proof-finding) | [JZ19 source unit](../literature/JZ19/Yin_U001.md#jz19-u001) | Actual declared dependency: Corollaries 1.2(4) and 1.4, their source conventions, recorded qualifications and proof-inspection limits; no new whole-article proof audit. |
| [Whole-proof finding](#whole-proof-finding) | [JZ19 rank conventions](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex rectangular ranks, unnormalized matrix trace, finite-support convention and convergence through sofic marked groups, checked against journal pp. 466–470. |
| [Whole-proof finding](#whole-proof-finding) | [JZ19 analytic-group input](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Torsion-free analytic pro-three groups regarded as discrete groups and restriction to their torsion-free subgroups, checked against journal pp. 467–468. |
| [Whole-proof finding](#whole-proof-finding) | [Original contract](../../tasks/Yin_T_A0001_v1.md#contract) | Comparison of scope and left-convolution normalization only; the Claim proves a group class and does not complete this all-torsion-free-group contract. |

<a id="whole-proof-finding"></a>
## Finding: the stated double theorem is proved

No unresolved mathematical gap was found in the complete local proof of the stated group-class theorem, with JZ19 Corollaries 1.2(4) and 1.4 accepted at their verified published scope.
The argument establishes every conclusion in the Statement, including the original \(\Gamma(3)\) double and all of its finite complex group-ring matrices.
The following checks give the grounds for this conclusion.

### Cosets, the double and torsion

Compactness and the countable bases of three-adic analytic charts give the required countable identity-neighborhood base.
Refining it by open normal subgroups of the pro-three group and taking finite intersections gives the decreasing cofinal sequence used in (6).
Relative closedness separates each \(v\notin H\) from the closure of \(H\), and the quotient image of that closure equals the image of \(H\) because the quotient is finite and discrete.
For distinct left cosets, the relevant test element is \(v_j^{-1}v_i\), as used in the text.
Decreasing kernels make every separation permanent at larger levels.
This verifies both the single-coset statement and the simultaneous finite-coset statement, without any finite-generation assumption on \(H\).

Formula (8) sends the base relation \(x_B=1\) to the identity and composes in the stated order.
The vertex map \(a_2\mapsto(x_{aB},a)\) is a homomorphism by its explicit cocycle identity and agrees with the first vertex map on \(B\).
The inverse assignment \(x_{aB}\mapsto a_2a_1^{-1}\) is representative independent, and expansion of (11) gives exactly the semidirect covariance relation.
Both composites fix the vertex generators and the free generators, so (9) is an isomorphism, not merely a surjection.
This verifies the full free-kernel description for arbitrary \(A,B\), including the use with \(V,H\).
The finite-order projection argument then proves that the original double is torsion-free.

### Free embeddings and the analytic overgroups

For \(|z|<1\), every nonzero power of \(u\) sends \(z\) outside the closed unit interval.
For \(|z|>1\), the estimate \(|3nz+1|\ge 3|z|-1>|z|\) gives the asserted image under \(v^n\), and the image of infinity is also in the other domain.
The conjugation step for a reduced word with different end generators can be made with a nonzero power avoiding cancellation of the first block; it then has equal end generators and moves the opposite domain to a disjoint domain.
Together with the visibly nontrivial pure powers, this verifies the local ping-pong proof.
The cited exercise supplies exactly this two-domain principle.
Expansion of a reduced word in \(u^iv u^{-i}\) leaves nonzero intermediate powers of \(u\), so all finite free ranks, including the separately treated rank-zero case, are covered.
The faithful integer representation remains faithful over \(\mathbb Q_3\).

For \(K_d=I+3M_d(\mathbb Z_3)\), the successive congruence layers have three-power orders, and the kernels separate all points.
The binomial expansion in the text has leading valuation \(j+1\) after cubing; its parenthesized matrix is congruent to \(C\) modulo three.
A power prime to three retains valuation \(j\).
Factoring any positive exponent into its three-power and prime-to-three parts therefore proves torsion-freeness.
Compactness, openness in \(\mathrm{GL}_d(\mathbb Q_3)\) and analytic group operations give the remaining properties used of \(K\) and of the concrete ambient \(P\).

The quotient map on free bases preserves the base relation and satisfies (14), so (15) is a homomorphism with the unchanged \(P\)-coordinate.
In (17) the identity coordinate is \(\psi_l(f)\), which proves injectivity.
The \(r\)-coordinate of the equivariance identity is indeed indexed by \(r^{-1}q\), since \((q^{-1}r)^{-1}=r^{-1}q\).
This checks the permutation action and proves the embedding (20).

The action defining \(E_l\) is locally constant and hence analytic, on a finite product of compact analytic manifolds.
For \(h\ge l\), \(P_h\) acts trivially on the base group, which is essential to the normality and quotient formula (21).
The congruence subgroups of the base are preserved by coordinate permutations, so those kernels are normal and give finite three-group quotients separating every point.
They also form a product neighborhood base as \(j,h\) increase.
The finite-order projection to \(P\), followed by coordinatewise torsion-freeness of \(K\), proves torsion-freeness of the entire \(E_l\).
No ascent from a subgroup of finite index is required.

### Tail separation, coefficients and trace

For a nonidentity pair \((f,v)\), a nontrivial second coordinate is retained at every level.
Otherwise the reduced free word uses finitely many distinct nonbase cosets.
Their images eventually remain distinct and nonbase, so no letter disappears and no new cancellation occurs.
This proves separation at every sufficiently large level for every nonidentity element, rather than only separation of individual vertex syllables.

Each \(G_l\) is a subgroup of the discrete group underlying \(E_l\), and both groups have finite-subgroup least common multiple one.
The original JZ19 statement therefore gives complex strong Atiyah for \(G_l\).
The profinite quotients restrict to finite quotients separating its elements, proving residual finiteness and the exact finite local models needed for soficity.
Finite generation of \(V\) supplies one fixed finite marking for \(G\) and all its images.
Every relation is preserved by the quotient homomorphisms, and every nonrelation eventually remains a nonrelation.
The resulting marked convergence is exactly the convergence in JZ19 Corollary 1.4; nested kernels are not required there.

A fixed matrix over \(\mathbb CG\) has a finite word lift over the common marked free group.
Applying Corollary 1.4 to that lift proves (4) with every complex coefficient unchanged.
The source theorem is stated over \(\mathbb C\), and its finite-support convention also permits the possibly uncountable ambient \(E_l\).
It concerns discrete regular ranks, not Haar-measure ranks or the ranks of the finite-dimensional three-adic representations.

The convention change can be checked by the linear unitary \(U\delta_g=\delta_{g^{-1}}\).
For the linear inversion anti-homomorphism \(\iota(\sum c_g g)=\sum c_g g^{-1}\), applying \(U\) coordinatewise identifies left multiplication by the \(m\times n\) matrix \(A\) with right multiplication on rows by the \(n\times m\) matrix whose \((j,i)\)-entry is \(\iota(A_{ij})\).
The identity vectors and sum of diagonal traces are preserved.
Thus the source uses precisely the unnormalized dimension required by the Claim and Task.
Every image rank lies in the same finite set of integers from zero to \(\min(m,n)\), so convergence implies eventual constancy and the kernel dimension is \(n-\operatorname{rk}_G(A)\).

### The actual congruence double and limits

Integer row reduction gives finite generation of \(\mathrm{SL}_3(\mathbb Z)\) by the indicated elementary matrices, and finite-transversal rewriting applies to its finite-index congruence subgroup.
The inclusion of integers into three-adic integers is faithful and sends \(\Gamma(3)\) into \(I+3M_3(\mathbb Z_3)\).
The closure of \(\langle I+3E_{12}\rangle\) is the displayed one-parameter compact subgroup, because \(\mathbb Z\) is dense in \(\mathbb Z_3\).
An integer lying in \(3\mathbb Z_3\) lies in \(3\mathbb Z\), so the intersection with \(\Gamma(3)\) is exactly the stated cyclic group.
If all other entries of a vertex element equal those of the identity, this congruence condition already puts the element in that cyclic group.
Hence the entrywise separation test for every remaining vertex element is also correct.
The boundary cases \(H=V\), trivial free kernels and trivial \(V\) introduce no exception to the construction.

The result proves the stated sufficient class and the actual double in (5), with all matrix sizes and arbitrary complex coefficients.
It does not prove the all-torsion-free-group statement in A0001, a theorem for unequal vertex groups or arbitrary edge maps, universal-localization injectivity, or exact Tor vanishing.
Those exclusions agree with the inspected contract and the Claim's own limitation section.

### External-proof and verification boundary

JZ19 Corollaries 1.2(4) and 1.4 are accepted established external theorems after direct checks of their exact original statements and their applicability here.
The source unit's constant-function qualifications and cutoff distinctness/codomain corrections were read and retained as limitations of its source-proof evidence; this review neither erases them nor asserts a freshly corrected edition.
Their recorded application boundaries do not change the two cited corollary statements.
The separate local completion cited by that source unit, the full JZ19 proof and FL06 were not independently re-audited in this review.
The review therefore certifies the complete local argument relative to the two accepted published inputs, not a foundational reproof of them.
Mor15 was checked for the exact attribution, while the parameter-three argument was verified directly above.
No numerical experiment, structural check or formal proof-assistant verification is used as a substitute for these mathematical checks.
