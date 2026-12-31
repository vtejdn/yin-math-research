---
author: Yin
---

# Exact ranks and both logarithmic integrals for arbitrary changes at the last level

The recursive groups in [C2833](Yin_C_A2833_v1.md#statement) have a locally indicable limit outside the tree hierarchy.
They allow arbitrary input data at a distant level.
For each fixed expression, on a whole ball of radius proportional to \(2^n\) the rank nevertheless equals that on the limit and the logarithmic estimates are uniform.
This also holds for arbitrary direct products with the choices of levels, words and data made separately in the factors.

An agent-S for Yin found the comparison with the next level for integral word matrices on the four marks on 31 December 2026 UTC for A0006 v2 on S49.
I checked the finite permutation comparison, extended it to products and complex coefficients, and applied [C2835](Yin_C_A2835_v1.md#tests-against-a-model) for the effective radius and the varying parameters.

## Statement

### A comparison with free groups at the base

Let \(D\) be a finite direct product of finitely generated free groups.
Let a group \(T\) act on \(I\) by permutations.
Choose finitely many elements of \(T\) and a finite list of sites of \(I\).
Suppose there are corresponding lists in finite groups \(T_j\) acting on finite sets \(I_j\), such that for every fixed choice of words the following tests eventually agree.

* Test whether a word on the group list is the identity.
* Test whether the images of two listed sites by two words agree.

For any group homomorphism \(\rho:D\to P\), compare
\[
        D^{(I)}\rtimes T \ \longrightarrow\ P^{(I)}\rtimes T
\]
by applying \(\rho\) at each site.
Use the restricted sum and the permutation action.
Take any finite marking with permutation components given by words in the chosen group list and base entries supported on the listed sites.
Use the image marking on the right.
With left convolution and summed regular traces, for every rectangular complex word matrix \(X\),
\[
                       r_{\rm image}(X)\le r_{\rm source}(X).         \tag{1}
\]
Here rank is the trace of the range projection.
The comparison holds on finite products of such maps, including matrices mixing marks from the different factors.
No approximation condition on \(P\) is assumed.

### Changes in the recursive groups

Take \(L,A,Q_n,G_n(P,\rho)\) of C2833, with \(A=\mathbb F(a,b)\).
For any index set \(S\) use the ordinary direct products of discrete groups
\[
        G=\prod_{s\in S}G_{n_s}(P_s,\rho_s),\qquad
        J=\prod_{s\in S}Q_{n_s+1},\qquad L_0=\prod_{s\in S} L ,
\]
where \(n_s\ge2\) and each \(\rho_s:A\to P_s\) is arbitrary.
Fix a marking length \(d\).
In each coordinate \(s\) take \(d\) words on the four marks of C2833 and use these same words at \(s\) in all three groups.
Combine the coordinates into \(d\) marks in each group.
At unrestricted lengths, for every integral word matrix \(Z\) on this marking
\[
                                r_G(Z)\le r_J(Z).                    \tag{2}
\]
This holds also on the corresponding replicated markings of all finite powers.

Fix any finite rectangular expression \(X(z)\) in the \(d\) marks and complex parameters, with integers, arithmetic, blocks, adjoints and relative inverses in the affiliated algebra.
There are computable positive integers \(l,C\) and a computable finite list of nonzero integral polynomials \(\mathcal B\) such that, if every chosen word in coordinate \(s\) has length at most \(2^{n_s-2}/l\), then for every specialization
\[
 \boxed{\begin{split}
           r_G(X(z))&=r_J(X(z))=r_{L_0}(X(z))\in\mathbb Z,\\
           L_+(X(z))+L_-(X(z))&\le C\bigg(1+\log\max(1,\|(z,\bar z)\|_\infty)
                         +\sum_{p\in\mathcal B,\ p(z,\bar z)\ne0}
                                                |\log|p(z,\bar z)||\bigg).
 \end{split}}                                                       \tag{3}
\]
The integrals of \(\log^\pm\) are over the positive singular values omitting the kernel, with the same bound on each of the three groups.
Use norm zero on no parameters.
In particular no choice of the last groups or maps in this construction can give a rank failure at arbitrarily large depth for a fixed integral template on the four marks.

## Argument

### Finite permutation groups

We prove the finite product version of (1) at once.
For each factor use its given \(T_j,I_j\) with the original bottom groups \(D,P\) unchanged.
Collisions and distinctions among the finitely many listed sites are respected for all large \(j\), using the empty word.
At these stages place the same bottom decorations at the corresponding sites.
The markings on both sides converge by finite word tests.
Indeed a fixed product in a semidirect product is determined by the product of its permutation components in the acting group and the products of its bottom letters at transported addresses.
The addresses involve just the images of listed sites under words, also for the inverse of any mark.
These products are tested by precisely the two types of comparisons in the statement, followed by multiplication of the same entries at each matching site in the fixed bottom groups.
For a finite product of groups compare coordinatewise.
Thus all word traces converge, with the same conclusion for words using adjoints of group unitaries.

At each finite stage write \(T_*\) for the finite product of the acting groups, and use coset representatives \(u_f=(1,f)\) for \(f\in T_*\) over the direct product of the bases.
Left convolution becomes a block matrix over this latter group by using the summands on the cosets \(u_f\) times the base.
Its \((f,g)\) block is obtained by retaining just the terms in the base of \(u_f^{-1}X u_g\), entrywise.
The rank of this expanded matrix is \(|T_*|\) times the original regular rank, since each coset contributes the same diagonal trace to the range projection by right translation.
The expansion for the image is obtained by substitution from that for the source, since the maps leave \(T_*\) unchanged.

On the source the base is a finite direct product of free groups.
Its regular rank dominates every normalized Sylvester matrix rank on the complex group algebra by [the calculation in C2073](Yin_C_A2073_v1.md#simultaneous-matrix-substitutions-for-products-of-free-groups).
Apply this to the pullback of the regular rank after substitution.
Division by \(|T_*|\) proves (1) on the finite stages.
Mere maximality in the partial order would not suffice for this comparison.

### Passing to the marked groups

For any fixed complex word matrix the singular laws converge weakly on both sides.
Indeed all positive even moments converge by the trace calculation and there is a uniform norm bound by the formal sum of absolute coefficients, so polynomials in the squared singular value give uniform approximation of continuous functions.
On the image side the rank at the limit is at most the lower limit of the stage ranks, by the open set of positive values.
On the source side we verify convergence of ranks.

The source groups at finite stages admit finite quotients separating every finite subset.
For a finitely generated free group take a ball containing all needed reduced paths, complete the partial left multiplications of its free generators within that ball to permutations and use the finite image.
Evaluating the required words on the identity distinguishes the elements.
For a finite product use separate quotients, and for each semidirect product use the same quotient at all sites permuted by one acting group, keeping the whole finite acting group.
The same separation holds for mixed finite products of these stages.

For an integral word matrix on such a product of marked stages, use finite separating quotients.
There the product of its positive singular values in ordinary left convolution is at least one.
Indeed its square is the absolute value of the lowest nonzero coefficient of the characteristic polynomial of the integral Gram matrix, with empty product one.
After division of the sum trace by group order, the trace mass of \((0,t)\), \(0<t<1\), is at most
\[
                            p\log B/|\log t|,                         \tag{4}
\]
where \(p\) is the input width and \(B\ge1\) bounds the norm by the formal coefficient sum.
This follows by bounding the total positive logarithms by \(p\log B\).
By weak convergence on the open interval the same estimate holds in the original stage products, uniformly in their indices.
It also passes to the limiting distributions.
The integral of \(x\mapsto\min(1,x/t)\) against the singular law therefore approximates rank uniformly as \(t\downarrow0\).
Consequently on any fixed number of separate factors from different stages, all integral polynomial matrix ranks converge as the least stage index tends to infinity.
The moment convergence here follows by factoring traces over the separate coordinates.

Apply [C458 (1)](Yin_C_A0458_v1.md#statement) with the source tuples of unitaries and one scalar generator for each of the finitely many complex coefficients, using products at the required number of distinct indices.
This proves convergence of ranks for the given complex word matrix on the source side.
Together with the lower limit on the image side and the finite stage bound it proves (1).

### The actions at depth \(n\)

For one factor in (2) use \(T=Q_n,\ I=A^n,\ D=A\).
The marking of the source in (1) with this base and the four lifted marks gives \(Q_{n+1}\) as its generated subgroup by C2833.
Its image marking generates \(G_n(P,\rho)\).
Regular ranks on these subgroups agree with those in the ambient products by the orthogonal decomposition over right cosets.

To supply the finite permutation models, take finite quotients \(B_j\) of \(A\) separating each fixed ball eventually, by the construction above.
On the truncated tree with alphabet \(B_j\) through level \(n\), take \(T_j\) to be the finite group of all actions by local left translations in \(B_j\).
Use the same root translations and the directed recursions of C2833 with \(a,b\) projected to \(B_j\), which are distinct and nonidentity at all sufficiently large stages.
Use as \(I_j\) the level \(B_j^n\).
The bottom entries of the four marks in (1) of C2833 occur only at the two listed sites \(e^{n-1}a,e^{n-1}b\), and these sites are projected letter by letter.

For a fixed word in the top marks the local translations at depths less than \(n\) have finite support at each depth.
This is true of the generators and is preserved by products and inverses, which permute the corresponding vertices.
At fixed \(n\), transporting all of these finite supports and the specified sites requires only finitely many multiplications and equality tests on letters of \(A\).
For a generator this follows directly from the recursion.
For a product its support is contained in the union of one support and a transported copy of the other, and the same rule with the inverse permutation handles inverses.
Thus the local translations are eventually exactly the projected products at the matching vertices, with no others.
Their identity tests agree since the quotients separate the finite lists.
The same reasoning gives the comparisons between the transported listed sites.
This verifies both model requirements and gives (2) for finite products, including arbitrary words on the marks.

For arbitrary \(S\) take increasing finite subsets of the coordinates so that both products restricted to these subsets converge to their respective full markings.
One can select a coordinate witnessing each failure of a word identity on either side, since there are only countably many words.
For an empty product the assertion is immediate.
On the image side use weak convergence as before.
On the source side the finite products of \(Q_{n_s+1}\) are locally indicable, since a nontrivial finitely generated subgroup has a nontrivial coordinate image.
The effective bound of [C1271 (3)](Yin_C_A1271_v1.md#statement) for the fixed integral matrix, together with the positive logarithm bound, therefore supplies a uniform bound of the form (4) with possibly larger numerator.
The continuous approximations to rank again give convergence, proving (2).
Repeating the index set finitely many times proves it on replicated markings.

### Uniformity at the stated lengths

Take \(l\) from C2835 for \(X(z)\).
Identity tests up to length \(l\) agree on the three markings.
Indeed each such word at \(s\) is represented by a word of length at most \(2^{n_s-2}\) in the four original marks.
The same equality test is obtained already in \(Q_{n_s}\) by C2833.
Thus any nontrivial subgroup of \(G\) generated by words of length at most \(l\) has nontrivial image in some \(Q_{n_s}\) and maps onto the integers by local indicability.
This gives \(P_l=1\) on the chosen marking.
The groups \(J,L_0\) are locally indicable by the coordinate argument.

Take \(J\) as the comparison model in C2835 (3).
The upper tests at zero error hold by (2) on all the required powers.
Consequently we get (3) on \(G\) and equality of rank with \(J\), and the finite rule also gives the same rank for \(L_0\).
For the logarithmic estimates on the latter two groups use C2835 with each as its own model.
The constants and polynomial list in that result depend only on the expression and marking length, completing the proof.

## Current assessment

[Selected decision](#decision-reviewed-substitution-at-depth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper comparison for permutation actions with specified finite models, arbitrary products of recursive substitutions and effective exact rank and logarithmic bounds on the indicated balls. |
| argument | [Argument](#argument) | Finite group expansion, greatest rank on products of free groups, passage by moments and scalar transfer, approximation of the actions and application of the one-sided test. |
| dependency | [C2833](Yin_C_A2833_v1.md#decision-reviewed-recursive-tower) | The recursive markings, identity tests, local indicability, and description with the identity bottom substitution. |
| dependency | [C2073](Yin_C_A2073_v1.md#simultaneous-matrix-substitutions-for-products-of-free-groups) | Greatest normalized Sylvester matrix rank on finite products of finitely generated free groups. |
| dependency | [C458](Yin_C_A0458_v1.md#decision-reviewed-general-approximation) | Convergence for complex matrices from integral tests on products at distinct indices. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Uniform negative logarithm bound on fixed integral matrices over locally indicable groups. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Effective tests, comparison to a locally indicable model on the same word ball and logarithmic estimates. |

### Decision reviewed-substitution-at-depth

| Field | Value |
| --- | --- |
| date | 2026-12-31T22:48 |
| status | proved |
| reason | The finite comparisons use greatest rank in the required direction and the rank limits are valid on the source. R2826 also verifies the effective range and the arbitrary product argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Upper comparison for permutation actions with specified finite models, arbitrary products of recursive substitutions and effective exact rank and logarithmic bounds on the indicated balls. |
| argument | [Argument](#argument) | Finite group expansion, greatest rank on products of free groups, passage by moments and scalar transfer, approximation of the actions and application of the one-sided test. |
| dependency | [C2833](Yin_C_A2833_v1.md#decision-reviewed-recursive-tower) | The recursive markings, identity tests, local indicability, and description with the identity bottom substitution. |
| dependency | [C2073](Yin_C_A2073_v1.md#simultaneous-matrix-substitutions-for-products-of-free-groups) | Greatest normalized Sylvester matrix rank on finite products of finitely generated free groups. |
| dependency | [C458](Yin_C_A0458_v1.md#decision-reviewed-general-approximation) | Convergence for complex matrices from integral tests on products at distinct indices. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Uniform negative logarithm bound on fixed integral matrices over locally indicable groups. |
| dependency | [C2835](Yin_C_A2835_v1.md#decision-reviewed-one-sided-effective-test) | Effective tests, comparison to a locally indicable model on the same word ball and logarithmic estimates. |
| review | [R2826](../audits/reviews/Yin_R_A2826_v1.md#finding) | Independent review of the full statement and argument, using the specified inputs and checking their applicability. |
