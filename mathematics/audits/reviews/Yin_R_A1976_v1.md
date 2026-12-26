---
author: Yin
---

# Exact rank comparison on a direct product with a free product

## Finding

At 2026-12-26T21:36 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2009_v1.md#statement) and [argument](../../claims/Yin_C_A2009_v1.md#argument) of [C2009 v1, initial decision](../../claims/Yin_C_A2009_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development.
I formed my mathematical judgment from the fixed text, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the relevant mathematical inputs before checking the selected decisions and review coverage of the eight dependencies.
I received no development dialogue, defense or earlier review of this claim.

The proof establishes both versions of (1) and the stated consequences under (2) and (3), including comparison at equality.
The hypotheses on \(K\) enter the maximal rank assertion, while the equivalences in (1) hold for arbitrary countable \(K\).
On groups within the Task contract to which the result applies, deletion still requires closure of the rank residues under negation.
Neither that closure nor the general torsion-free case is decided here.

### The variational equality

For either coefficient class, a finite list of \(K\)-labels in a candidate \(Y\) gives the upper bound by splitting off the complement of \(I_k\otimes e\).
The remaining coefficients commute with \(N\).
The same bound holds in the free extension.
Testing \(e=0,1\) bounds \(b\) by the input dimension and the available rank respectively.

In (6) the rotations preserve the joint law of all first-factor entries because each Haar letter is free from the other letters, \(M\) and the additional semicircular variable together.
The law gives a trace-preserving isomorphism by the trace Hilbert space construction, so tensoring with the identity preserves rank even for the coefficients in \(M\bar\otimes N\).
For a derivative \(D\), rescaling the input by \(I-P+t^{-1}P\) gives the norm limit \(T+DP\), of rank \(\operatorname{rk}T+\operatorname{rk}(QDP)\).
Lower semicontinuity and constant rank give \(QDP=0\).
For the one varied letter, multiplying by the adjoint and conditioning replaces the middle factor by \(1\otimes E(P_{jj})\), since the row times its adjoint is \(P_{jj}\), the unitary conjugation preserves \(E\), and the free semicircular has variance one.
Thus \(QA_{0,i}v\) annihilates each support and hence their join.
Faithfulness on the complementary diagonal compressions proves the minimality defining \(e(P)\).

If \(W_a\le I-Q\), then \(Q(I-W_a)=Q\) and the compressed coefficients belong to the same fixed algebra.
The preceding annihilation therefore puts every \(A_{0,i}v e_a\) in the range of \(I-Q\), giving the induction for \(W_{a+1}\).
Increasing \(W_a\) increases all subsequent input kernels and supports.
For any \(W\le I-Q\), relative inversion gives a surjection from \(\ker((I-W)T)\) onto the affiliated module of \(W\) with kernel \(\ker T\).
The dimension identity and normality show that the increasing limit of the kernels has the full dimension of the kernel at the limit.
Inclusion and faithfulness give equality.
Minimal domination commutes with the join, and boundedness carries a dense increasing union of input spaces to a dense union in the closed image.
Consequently \(W_\infty\) is the stated output support and contains the image under \(T\) of \(I_k\otimes e_\infty\).
The reverse kernel inclusion is minimal domination, so the trial value at \(e_\infty\) is \(k-\nu T\).
This verifies attainment without finite stabilization.

### The two deformations

At two positions exchanged by reversal in the larger factor, one can choose nonidentity syllables that are not mutual inverses.
Thus all four conjugating words can be distinct at the same odd length.
At a junction only the common prefix cancels, and even a single remaining joined syllable has the required factor type.
The intervening nonidentity vertex elements survive.
Disjoint pairs of additional conjugates supply independent infinite cyclic generators, free from both endpoint embeddings.
The group trace is preserved on each copy and on its tensor product with \(N\).
Thus the ranks after every common input cut add exactly as required in (6).

Multiplication of the two triples of elementary matrices at one gives \(\operatorname{diag}(p_i,p_i^{-1})\).
The evaluations preserve products and inverses of elementary operations, which suffices without preservation of adjoints.
Bordering each product at a unit pivot and then stacking the two summands works before evaluation over \((J_1\times K)*_K(J_2\times K)\).
For the resulting width \(a\), C7 v13 (4) applies to both bounded vertex rows with common base \(M_a(N)\).
Its support cut \(P\) need not be rational.
For copy count \(q=1,2\), the conjugators commute with \(P^{\oplus q}\) on the input, so the restricted vertex ranks are \(q\operatorname{rk}(B_iP)\).
The complementary input costs at most \(q(a-\mathrm t(P))\).
Subtracting the added \(qh\) gives \(\operatorname{rk} A_z\le qr\).

In one copy the scalar conjugators are units off the midpoint by the geometric series on either side.
Their inverses belong to \(D_L^{\mathrm b}\), which embeds in \(D_G\) since every prescribed inverse remains an inverse there.
The triangular realization puts the inverse factors in their original order, and Schur elimination subtracts a fixed full diagonal size everywhere on the permitted parameter set.
For either path, C22 bounds the sum of rank deficits of each polynomial matrix on every finite parameter set by its degree times its supremal rank.
The two exceptional sets are therefore countable even when the allowed real parameters are disconnected.
At a common good parameter the rank of \((A^{\oplus q})^*A_z\) is \(qr\), so the restriction of \((A^{\oplus q})^*\) to the image of \(A_z\) has zero kernel.
The resulting columns lie in the initial support of \(A^{\oplus q}\), where multiplication again preserves rank.
This proves sufficiency with the indicated coefficients in each case.

### Uniform expansion and the examples

For (10), projecting the image from the identity coset onto the \(d\)-coordinate cannot increase its \(K\)-dimension.
The restricted closed image lies in the global closed image and is supported on \(|C|\) cosets, where the compressed range projection has trace \(|C|\operatorname{rk}_G(xvf)\) by right translation.
This use of C134 requires no coamenability.
The stack over \(B\) has kernel \(1-f\) by (3), and \(vfv^*\le f_B(f)\) permits the selected entry estimate.
Summing gives the first lower bound, while discarding \(n(1-\tau(f))\) input dimensions gives the second.

For projections \(f,g=sfs^*\) of trace \(x\), \(\tau(fg)\ge\tau(f\wedge g)\) gives the asserted displacement bound by the join.
For \(0<x<1\) the recursion increases the odds by a factor of at least \((1+\delta(1-x))/(1-\delta x)\ge1+\delta\) until saturation.
With \(D=(1+\delta)^j\), the two uniform tests are \(cD/(1+(D-1)\eta)\ge r\) and \(n/(1+(D-1)\eta)\le r\).
Their limits permit the same finite \(j\) for all \(e\), giving (9) with \(F=BS^j\).
The endpoint traces and rank zero require no division.

Conjugation preserves the new first syllable in the two disjoint translates of \(Y\) and the translate of \(X\).
The conflicting mass bounds prove the gap, and summing squared displacements on the first nonidentity coordinate gives the finite product gap.
In a single factor, for each nonidentity label the two disjointness properties of C1982 give \((I-P_j)B_j(I-P_j)=0\) and mutually orthogonal \(P_j\).
Orthogonal outputs for the first sum and Cauchy–Schwarz on the orthogonal inputs for the second bound the average by \(2/\sqrt m\).
Independent coordinate averages therefore send the finite sum \(c^*c\) in norm to its positive scalar trace, giving an invertible finite average and (3).
The empty product satisfies both tests directly.
If (3) fails, the common kernel for every proposed finite \(F\) has strictly positive trace and \(c f_F(e)=0\).
The indicated amplification of \(c\) then violates the test at \(k=b=1\).

### Rational operations and dimensions

At positive integer rank the doubled injection has precisely the doubled range by inclusion and faithfulness.
All leading Gram blocks are affiliated units by injectivity of each initial segment of the columns, so scalar Schur pivots give a rational range projection.
Taking a diagonal block and using the adjoint recovers both supports.
A rational Schur realization adds only the integer size of its denominator, and rational invertible coordinate changes transport rational kernel projections by the compressed Gram formula of C1985.
Adjoining a matrix of the opposite residue thus reduces sufficiency in (4) to the integer case.
Conversely a rational kernel projection itself realizes that residue.
The relative inverse formula then gives the stated criterion for \(D_G=R_G\).

The adjoint of the single-copy construction compresses rows to the maximal rank.
For \(X\oplus I_h\) the line to an identity corner keeps maximal product rank and makes the corner invertible simultaneously.
A common affiliated left unit bounds the coefficients of each pencil without changing ranks, so C22 applies.
Schur elimination loses exactly \(h\) and leaves rational rows.
The same perturbation for \(C^*\oplus A^*\) gives an invertible \(l\)-square first block, whence the stack of \(C,AV\) has rank \(\min(l,\operatorname{rk}C+\operatorname{rk}A)\).
Projection onto the first output subtracts exactly \(\operatorname{rk}C\), proving (5).
Interpolation of these stacks retains finitely many maxima at once.

An injection of \(d\) columns into a rational image removes \(d\) dimensions by its rational Gram projection.
Together with identity summands this realizes every nonnegative rank in the indicated residues.
For a desired kernel dimension \(t\), a matrix of residue \([-t]\) can have nullity \(t+d\) after adjoining zero columns.
By (5) one can append \(d\) rows mapping that kernel onto \(U_G^d\), leaving nullity \(t\).
A second use injects this kernel into the prescribed image.
For the resulting injective stack \(F\) with rational left inverse \(L\), the equation \((I-FL)(0,y)^{\mathsf T}=0\) cuts out that image of the kernel by rational equations.
Necessity follows from the rank of the defining matrix.
An idempotent and its complement give both residues, and (4) gives a rational range projection with the same rational column module.
Conversely every permitted rank gives such a projection, and (5) between two projections of equal rank gives a map with those supports and a rational relative inverse by (4).
An isomorphism on rational columns preserves rank by the same matrix identities on affiliated columns.

### Sources and limits

I checked the cited decisions against their selected independent findings at the uses below.
In particular the [C7 review](Yin_R_A0020_v13.md#whole-finding) and the [BBL21 source check](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) cover the general base and the bounded-inverse hypothesis in arXiv v2, Theorems 3.2 and 3.5(vii).
C7 first enlarges the two kernel projections by the small spectral cut of the expected meet, then removes the cut by normality.
I accept this input at that scope without a fresh audit of the analytic subordination theorems.
No additional external premise is needed for the new steps.
C1900 identifies (3) by taking complements and replacing \(v\) by \(v^{-1}\).
For C1970 the linked four optima describe the loss, while the actual coamenable comparison and its limitation on attainment occur in the [following subsection](../../claims/Yin_C_A1970_v1.md#passage-to-an-amenable-quotient).
This distinction affects only the background locator.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2009 v1 statement](../../claims/Yin_C_A2009_v1.md#statement) | Both tests, hypotheses on K, (4)–(5), simultaneous choices, dimension and projective assertions, products and necessity. |
| [Finding](#finding) | [C2009 v1 argument](../../claims/Yin_C_A2009_v1.md#argument) | Whole proof through (10), including the infinite increasing limit, the two paths, uniformity in the projection, rational operations, examples and limits. |
| [Finding](#finding) | [C976 v1](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Haar rotation, rank variation, covariance and repeated compression as adapted to a tensor factor. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Unit-pivot product splitting and the algebraic stack with added identities. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Formula (4) on the expected support for the undeformed amalgamated stack. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Countable exceptional sets for bounded polynomial matrices, including after clearing inverse blocks or weighting coefficients. |
| [Finding](#finding) | [C134 v1](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Trace of the finite coset compression and domination of the restricted image. |
| [Finding](#finding) | [C1982 v1](../../claims/Yin_C_A1982_v1.md#decision-reviewed-permutation-comparison) | Free product cylinders and both same-sign disjointness conditions in (1) for the finite averages. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Reduced conjugates, rational borders, Gram inverses, stabilization, interpolation, (6) and its arithmetic consequences. |
| [Finding](#finding) | [C1980 v1](../../claims/Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Constructions and necessity in (6)–(8) using rational comparison and recovery from opposite residues. |
| [Finding](#finding) | [C1900 v1](../../claims/Yin_C_A1900_v1.md#statement) | Terminology for finite coverage of the adjoint only. |
| [Finding](#finding) | [C1970 v1](../../claims/Yin_C_A1970_v1.md#four-optima) | Background on the loss and attainment of the four optima. |
| [Finding](#finding) | [C1970 v1 coamenable comparison](../../claims/Yin_C_A1970_v1.md#passage-to-an-amenable-quotient) | Scope of the normalized limiting comparison, used only for context. |
