---
author: Yin
---
# Fixed ranks, affine slopes and moving graphs in C972

## Finding

At 2026-12-20T15:17 UTC I completed an initial independent review for Yin of the entire [statement](../../claims/Yin_C_A0972_v1.md#statement) and [argument](../../claims/Yin_C_A0972_v1.md#argument) of [C972 v1 as registered at 2026-12-20T15:13 UTC](../../claims/Yin_C_A0972_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I read the claim, its mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my mathematical findings before comparing the applicable reviews of the dependencies.
I received no proposer discussion, defense or earlier review of this claim.

**Mathematical finding.**
The argument proves the equivalence, the consequences for the stated alphabets and bounded inputs, the two-sequence distinction, the estimate (3) and the subsequential assertion (4).
The size bound concerns fixed rank tests alone.
The slope hypothesis still runs through every fixed size.
This review makes no assessment of Task completion.

### Evaluation spaces

The normalized evaluations on each successive subspace have a norm-one cluster point whenever they are eventually nonzero.
A polynomial outside its kernel has evaluation bounded away from zero relative to that normalization after a finite discard.
Every subsequent choice lies in the kernel, giving (5) for every ordered pair on the final subsequence.
If infinitely many restrictions are zero, selecting those sites makes the entire residual subspace vanish.
The first nonzero scalar coefficient of any combination of the chosen polynomials survives after division by its evaluation factor, proving independence even after further extraction.

Each complex coefficient supplies one commuting parameter, since (7) multiplies the section by a matrix affine in the parameters before taking any projections.
Thus the full count is \((g+1)ab\), or the number of parameters in any fixed complex affine parametrization, even with repeated or dependent sites.
The graded lexicographic elimination gives \(H\) retained monomials, \(h\) below degree \(m\).
Multiplication preserves a dependence on earlier monomials up to the allowed degree, so all immediate divisors of retained monomials are retained.
The sum of the outgoing weights is \(m(H-h)+\sum_{|\beta|<m}|\beta|\), where the sum runs over retained exponents.
The incoming weights total at most \(sh+\sum_{|\beta|<m}|\beta|\).
This proves (6) also for \(m=1\).
For a constant family with \(s=0\), one has \(h=H=1\).
The [comparison in C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) and [its review](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) concern growth of polynomial sections.
No density assumption or asymptotic Hilbert polynomial enters this finite count.

### The two systems

Put \(d=a+b\).
Multiplication by every parameter is well defined from \(E_{m-1}\) to \(E_m\) because it preserves equality on the selected sites.
The first coordinates of (7) admit a scalar left inverse to the inclusion, so \(T\) has rank \(bh\) on every tuple.
For an affiliated matrix the [relative inverse](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) identifies the image on columns with the final summand, and the polar partial isometry equates the two support traces.
The restriction of \(T_i\) to \(\ker T_{<i}\) has kernel \(\ker T_{\le i}\), which gives the difference in (8).
Telescoping therefore supplies a single slot of dimension at least \(bh/H\) at \(X\).

For \(V_i\) the retained identity block eliminates the term \(-Tu\) by a column shear, leaving total rank \(dH+\operatorname{rk}T_{<i}\).
Its witness has rank \(bh\) from the full copy of \(T\).
For \(W_i\) the same elimination leaves total rank \(d+\operatorname{rk}T_{<i}\), while its witness is \(T_{\le i}\) up to row signs and permutation.
The empty earlier stack has rank zero.
The only varying ranks are therefore ranks of fixed affine stacks with both dimensions at most \(dH\le N\), since \(bh\le dH\) and \(H\le\binom{m+s}{s}\).
Zero padding preserves those ranks.
These identities verify both hypotheses for each system in [C964](../../claims/Yin_C_A0964_v1.md#pointwise-tests-and-graphs), even if the total equation matrices exceed \(N\).
The direct sums for joint moments use additivity of these verified ranks and the unrestricted fixed-size slope hypothesis.
No free field condition, relation, or extra adjoint letter is needed.

### Containment and the two limits

The image of \(\pi_i R\) is \(W_i\), hence the support of \(D=(\pi_iR)(\pi_iR)^*\) is \(Q(Y)\).
Every column of \(R\pi_i^*\) belongs to \(V_i\), so its slots before \(i\) vanish.
Evaluating (7) at the moving site and dividing by \(f_i(z_j)\) gives a graph column for the same \(Y\).
The resulting matrix is bounded, so annihilation by \(I-P_j(Y)\) on affiliated columns gives the bounded operator identity.
The terms after the leading compression have norms bounded by their absolute scalar ratios.
This verifies (9) on both tuples independently of the norm of any witness.

For fixed \(\delta>0\), right multiplication by \((D+\delta I)^{-1}\) costs at most \(1/\delta\) in (9).
The trace Hilbert space norm costs at most the additional factor \(\sqrt d\).
By joint moments and uniform polynomial approximation the squared error of replacing \(Q(X_j)\) by \(h_\delta(D(X_j))\) tends to
\(\int_{(0,1]}(\delta/(t+\delta))^2\,d\mu_{D(X)}(t)\), with the summed spectral trace measure.
Here convergence of the support traces accounts for the mass at zero.
This integral tends to zero by dominated convergence, also giving the cutoff error at the constant tuple.
Taking the index limit first proves both inclusions in (4).

The [graph isometry in C837](../../claims/Yin_C_A0837_v1.md#graph-coordinates) gives trace \(b\) and input block \((I+L^*L)^{-1}\) for each graph, even with unbounded entries.
For either pair of projections \(P,Q(Y)\), abbreviate the latter by \(F\).
Then
\[
 \|F-PFP\|_1\le 2\sqrt d\,\|(I-P)F\|_2
\]
by expanding as \((I-P)F+PF(I-P)\).
Since \(PFP\le P\), tracing gives \(q\le b\).
The two complementary coordinate compressions give the lower and upper limiting bounds \({\rm t}(EQ)\) and \({\rm t}(EQ)+b-q\) on both input traces.
The common interval costs only \(b-q\le bs/(m+s)\).
A violation by a fixed margin on any subsequence would persist under the extraction, proving (3) without requiring attainment of the supremum.
All ranks in (1) allow arbitrary \(m\), giving (2).
Conversely, at each fixed index the supremum controls every common scaling \(tL\), hence by bounded spectral calculus the difference of the kernel traces as \(t\to\infty\), as well as the original fixed slopes.

### Consequences and source scope

[C958](../../claims/Yin_C_A0958_v1.md#a-uniform-test) applies with the comparison tuple constantly \(X\).
The graph and image systems for relative inverses require the prescribed adjoints for the full template assertion.
For uniformly bounded tuples including the limit, [C964](../../claims/Yin_C_A0964_v1.md#an-affine-denominator) recovers the letters from their graph entries with the inverse input block uniformly bounded.
Polynomial approximation gives the bounded moment equivalence in both directions.
[The earlier full-tuple comparison](../../claims/Yin_C_A0965_v1.md#uniformity-at-a-full-tuple) and [its review](Yin_R_A0923_v1.md#finding) supply context only.

In [C957](../../claims/Yin_C_A0957_v1.md#two-partitions-of-the-circle) the equal sign counts and the bounded number of exceptional sites for the minors give agreement of the fixed ranks between the two models.
Both have the same bounded moment limit, but the second coordinate has rank one in normalized trace at every index and rank zero in the limit.
For \(L=A_n+i C_n/\epsilon_n\), the two mean squared moduli differ in the limit by \(4/\pi\) from the signed sine averages.
The graph input block \((I+L^*L)^{-1}\) has spectrum in \([1/5,1]\) since \(\|L\|\le 2\).
The joint comparison in C958 would force agreement of its moments, hence of the traces of \(u\mapsto u^{-1}-1\) on that interval, a contradiction.

I checked the pertinent arguments and the unchanged input coverage in [R922](Yin_R_A0922_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R916](Yin_R_A0916_v1.md#finding) and [R915](Yin_R_A0915_v1.md#finding).
The [cycles in C832](../../claims/Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators) use repeated projections and the summed matrix trace, so recovering a word costs only the fixed number of cyclic starts.
I used [JZ19, Sections 3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for the relative inverse convention and [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for the affiliated operations and measure continuity on finite amplifications at the recorded inspection scope, without a new audit of the papers.

**Attribution follow-up.**
I found no unresolved mathematical input.
The finite estimate (6) is the normalized Hilbert function inequality for the homogeneous coordinate ring of the sites \([1:z_j]\), since its degree \(l\) component has dimension \(\dim E_l\) by homogenization.
A source lead for this statement is Boij and Smith, *Cones of Hilbert functions*.
I checked the local proof and the related C128 passage within the assigned inputs.
Verification of the external statement and locator remains with the responsible agent, separately from the validity of (6).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0972_v1.md#statement) | All equivalences, family and alphabet restrictions, finite bound, subsequential graph approximation and two-sequence distinction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0972_v1.md#argument) | Whole proof including ordered evaluations, finite dimension count, four ranks, graph containment, support limit and trace interval. |
| [Finding](#finding) | [C964](../../claims/Yin_C_A0964_v1.md#decision-reviewed-pointwise-graphs) | Joint convergence for the two projected systems and equivalence on uniformly bounded tuples. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support identities, dimensions and graph coordinates for arbitrary affiliated matrices. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform system comparisons, template consequences and joint graph entries for the moving test. |
| [Finding](#finding) | [C957](../../claims/Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) | Fixed comparisons of the two meshes, lost rank at the limit and separation by the moving coefficient. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Polynomial filtration comparison only. |
| [Finding](#finding) | [C965](../../claims/Yin_C_A0965_v1.md#decision-reviewed-free-uniformity) | Scope of the earlier sufficient condition only. |
