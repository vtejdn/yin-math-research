---
author: Yin
---

# Comparing a tracial group law with the regular law

## Finding

At 2026-12-20T08:49 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0908_v1.md#statement) and [argument](../../claims/Yin_C_A0908_v1.md#argument) of C908 v1 [registered at 2026-12-20T08:44 UTC](../../claims/Yin_C_A0908_v1.md#decision-initial).
I worked in a separate agent context for Yin and took no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract) for scope.
I formed my findings from the claim and its dependencies before consulting the independent reviews of the input claims listed below.
I received no proposer discussion, defense or earlier review of C908.

The argument proves (2), its consequences for convergence and normality, the separation for distinct extreme ranks and both applications including (3).
I found no remaining mathematical gap.
Extremality in the C834 application concerns the induced Sylvester ranks.
The fractional values belong to the competing traces and give no violation of the denominator conditions for the regular trace.
This review makes no Task completion judgment.

### The two bounds

Even when the original state kills nonzero elements of the group ring, left and right group multiplication act by unitaries on the tracial quotient.
The commuting right action is cyclic on the trace vector, so the trace on the generated left algebra is faithful and normal as in [C844](../../claims/Yin_C_A0844_v1.md#which-germs-occur).
The central projections in (1) refer to that generated algebra.
For each finitely generated subgroup of \(\Delta\), intersection of the generators' centralizers gives a center of finite index \(k\).
The determinant in C399 kills commutators and takes the \(k\)-th power of a central group element.
Each commutator thus has \(k^2\)-th power trivial.
Torsion-freeness makes \(\Delta\) abelian.
Countability puts all unitary and multiplication identities on a common spectral set of full measure in the character space.
The regular measure is Haar by C455, and each central regular coefficient vanishes on an infinite conjugacy class by square summability.

The real and imaginary parts of the marked unitaries are bounded self-adjoint generators on both sides.
The same finite heat iterates in [C848](../../claims/Yin_C_A0848_v1.md#finite-scale-and-iteration) act componentwise on each word, including words with inverses.
Convergence for the averaged trace implies convergence in both components, giving the center-valued traces there.
The normal coordinate maps preserve kernel projections, their countable meet and the joint subgroup spectral projections.
Consequently \(q_*\) restricts to \(I,q\).
Since it is central, the two terms in the common test are orthogonal projections even when the subgroup projection is noncentral.
The component traces are \(m(B)\) and \(1-\tau(q)+\nu(B)\).

[C881](../../claims/Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) applies to each marginal for the averaged trace, including singular laws.
The retained disjoint rectangles have connected complement and locally constant data extend holomorphically to disjoint neighborhoods.
Approximation of each adjoint in measure, continuity of products, bounded strong density and coefficient rounding therefore apply simultaneously to the two tuples.
For a projection of trace \(t\) multiplied by \(R>1\), the limits at scale one in C897 are \(t\) and \(tR^2/(1+R^2)\).
The tail bounds for the approximating sequence use only the two spectral values \(0,R\).
The possible exceptional level \(R\) has zero weight in the integral for the second test.
Taking \(R\) to infinity after approximation gives the lower bound for each finite \(c\).
Single-scale equality applies to both tests since every coordinate is unitary.

For the upper bound, \(g^{-1}g'\in\Delta\) exactly when the two terms are in the same left coset.
The coset squares consequently prove positivity of each extension by zero.
Its unit vector gives an expectation between zero and one without any traciality assumption on that extension.
The coefficient sum bounds the polynomial norm uniformly, so continuous approximation on the common squared-norm interval justifies both integrals.
Here the two functionals are the regular state and the unnormalized cut \(a\mapsto\tau(q\,u(a))\), where \(u\) denotes the linear extension of the group representation.
The latter has mass \(\tau(q)\), vanishes off \(\Delta\) by trace pairing and has Fourier measure \(\nu\) on \(\Delta\).
Integrating superlevel sets against \(\nu-cm\) bounds its contribution after subtraction, and the complementary mass is at most \(1-\tau(q)\).

Writing \(\nu=h m+\nu_s\), a null carrier of \(\nu_s\) together with \(\{h>c\}\) realizes the supremum \(\nu_s(K)+\int(h-c)_+\,dm\).
This includes arbitrary singular continuous and atomic parts.
At \(c=0\) the full right side of (2) is one.
As \(c\) increases without bound, domination by \(h\) leaves \(1-\tau(q)+\nu_s(K)\).
Faithfulness and C897 give precisely the sequence criterion.
An empty meet gives \(I\), including the abelian case, while for a trivial \(\Delta\) the supremum at \(c=1\) vanishes.

### Normal extensions and domination

The subgroup expectation kills the basis elements off \(\Delta\) by orthogonal projection and fixes the others.
Integration against an \(L^1(m)\) density gives a normal functional with the prescribed values, tracial by separate ultraweak continuity and density.
This applies also to the \(q\)-cut whenever its measure is absolutely continuous, in particular when the full restriction is, by domination.

For the converse let \(\rho_e,\rho_f\) be the functionals on the abstract group ring obtained from central cuts \(f\le e\).
The normal extension of \(\rho_e\) is positive since it is positive on squares there and bounded strong approximation of square roots tests all positives.
For \(t=\tau(e)>0\) use the C896 modulus \(\omega\) of the extension divided by \(t\).
For \(x\) of regular norm at most \(L>0\), Cauchy–Schwarz and domination on the group ring give
\[
 |\rho_f(x)|^2\le\tau(f)\rho_e(x^*x)
 \le \tau(f)t L^2\omega(\|x\|_{2,G}^2/L^2).
\]
If \(t=0\) both functionals vanish.
This estimate uses the regular norm only, with no bound assumed for the competing representation.
Applied to differences on each ball it makes the extension by trace-vector approximation unique and continuous there.
Bounded products converge in tracial \(L^2\) by estimating each difference with the other factor's norm, and adjoints preserve the tracial \(L^2\) error.
Thus the extensions on nested balls give a positive tracial linear functional.
For \(0\le x_i\uparrow x\) the squared \(L^2\) error is at most \(\|x\|\tau_G(x-x_i)\to0\), proving normality for nets.

Averages of \(n\) distinct conjugates have regular norm at most one and regular \(L^2\) norm \(n^{-1/2}\).
Constancy of their cut trace therefore gives \(\tau(fu_g)=0\) for every central \(f\le e\) and every \(g\notin\Delta\).
Simple central functions on \(e\) approximate \(e E_Z(u_g)^*\), so the trace pairing and faithfulness force \(e E_Z(u_g)=0\).
This proves \(e\le q\).
Normal restriction to the subgroup gives an absolutely continuous measure, identified by its character integrals.
Taking \(e=I\) proves necessity, and the preceding construction on \(q\) proves the stated maximality.

### Extreme ranks and the two families

If two factorial probabilities are not mutually singular, the smaller of their densities against their sum gives a common part of positive mass.
By C849 the normalized common part and each normalized nonzero remainder have barycenters satisfying all group relations in the same marking.
For each fixed rectangular group-ring matrix the summed singular measure has total mass the column count.
Subtracting the mass at zero gives its rank, so the same convex coefficients split the full rank functions on the abstract group ring.
Extremality forces equality with the common rank on both sides, immediately also for common mass one.
Thus distinct extreme ranks require mutually singular measures, with no torsion restriction.
A separating Borel set gives traces zero and one on the two restrictions of a common central projection.
Faithfulness gives actual components zero and identity, and C897 gives one rational complex polynomial sequence without adjoints.
The same carriers yield \(d_c=1\) in both directions.

In C834 the parity action is trivial on \(T\), and \(H/T\) acts by four sign changes.
An odd action gives free abelianizations \([w]+2[x]\) under conjugation by \(x\in F\).
An even action with \(w\ne e\) gives the infinite free conjugacy class.
For the remaining \(h\in H\setminus T\), conjugating by \(nv\) adds the distinct translations \(n(v-hvh^{-1})\) for a moved lattice vector \(v\).
Thus \(\Delta=T\).
The free normal subgroup, virtually abelian quotient \(H\) and torsion-freeness meet the hypotheses of Linnell's theorem used in C834.
In C844 a convex decomposition preserves fullness on the inverted matrices, and the bordered rank formula forces descent of both parts to the division ring, where elimination gives uniqueness.
C834 gives a distinct extreme rank by the nullities zero and \(1/4\) and the simple Artinian closure.
Regularity on the edge gives \(\nu\le m\), so \(d_1=1\) forces \(q=0\).

In C835 the product over the selected surfaces and all four sign transforms vanishes on every diagonal coset entry of the added component and is nonzero almost everywhere in each entry for Haar measure.
The scalar kernel integral takes its endpoint values one and zero, so its Borel integrand has those values almost surely for the respective factorial measures.
By affinity the two disjoint carriers have weights \(1-\delta,\delta\) for the mixture and \(1,0\) for the regular law.
The excess coefficients are \(1-\delta-c,\delta\) in the forward comparison and \(1-c(1-\delta),-c\delta\) in reverse.
Summing positive parts gives (3) for all stated parameters, consistently with the bounded and finite agreements.

### Source scope

I checked [AP18, Theorem 2.3.1](../../literature/pdf/AP18.pdf#page=40) and [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) in the retained draft.
I accept their unit-ball density for the weakly dense group star algebra and their normal trace-preserving projections onto the subgroup algebra and center.
The [Den09 Fourier convention](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) uses inverse right translations, which changes characters by inversion and preserves Haar measure.
I used [Runge approximation](../literature/GW25/Yin_U001.md#gw25-u001), [finite-trace measure continuity](../literature/FK86/Yin_U001.md#measure-topology-interface) and [Linnell, Theorem 1.3](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) at their recorded scopes.
For unchanged inputs I used [R854](Yin_R_A0854_v1.md#finding) for scalar comparison and finite measure decomposition, [R804](Yin_R_A0804_v1.md#finding) for factorial resolution, [R798](Yin_R_A0798_v1.md#finding) for localization and [R788](Yin_R_A0788_v1.md#finding) and [R789](Yin_R_A0789_v1.md#finding) for the two constructions.
I found no unresolved source use and did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0908_v1.md#statement) | All hypotheses and conclusions, including both scalar tests, the two normality criteria, distinct extreme ranks and both families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0908_v1.md#argument) | Whole argument for (1)–(3), with simultaneous approximation, unnormalized measures, dominated cuts, disintegration and the applications. |
| [Finding](#finding) | [C897](../../claims/Yin_C_A0897_v1.md#decision-reviewed-factorial-comparison) | Normal coordinates, common projections, scalar density, both scales and the sequence criterion. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Abelianity of the finite conjugacy subgroup. |
| [Finding](#finding) | [C455](../../claims/Yin_C_A0455_v1.md#projections-on-direct-powers) | Regular Fourier trace on the countable abelian subgroup. |
| [Finding](#finding) | [C896](../../claims/Yin_C_A0896_v1.md#a-normal-representation-controls-every-matrix-size) | Modulus for a normal state applied to a scaled square. |
| [Finding](#finding) | [AP18 density](../literature/AP18/Yin_U001.md#ap18-u001) | Strong density on norm balls for trace-vector approximation. |
| [Finding](#finding) | [AP18 expectation](../../literature/pdf/AP18.pdf#page=146) | Normality, positivity and trace pairing. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#decision-reviewed-factorial-resolution) | Center coordinates, relations on supports, affinity and singular measure integration. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#ranks-and-rational-charts) | Tracial matrix ranks and extremality at the division rank. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Group action, edge restriction, regular division rank and distinct extreme ranks under bounded tests. |
| [Finding](#finding) | [C835](../../claims/Yin_C_A0835_v1.md#decision-reviewed-exact-observations) | Reduced mixture, finite observations and the separating lattice kernel. |
