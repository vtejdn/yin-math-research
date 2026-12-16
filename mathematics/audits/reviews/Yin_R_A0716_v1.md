---
author: Yin
---

# Independent review of cyclic functions with fixed affiliated right coefficients in C764 v1

## Finding

At 2026-12-16T07:48 UTC I independently reviewed for Yin the [initial C764 v1 proposal](../../claims/Yin_C_A0764_v1.md#decision-initial) at Git blob `e68ea6933e530df6bdee34096eae238ddd27425f`.
I worked in a separate agent context and took no part in developing or repairing the argument.
I received the fixed input, applicable instructions and scope without drafts, development dialogue, author defenses or prior verdicts on the proposal.
I formed and reported my initial findings from the proposal, the two contracts and the necessary mathematical inputs before consulting prior project reviews of those inputs.
I then checked their relationships and bindings and completed the source checks below.

**The argument proves finite determination and (2) for scalars and fixed matrix sizes, both equalities in (11), and the bound in (13) including the small-rank alternative.**
The subgroup, right coefficients, functions and number of slots are fixed for the uniform assertions.
The overgroup and all group labels may vary subject to the stated infinite orders.
I found no unresolved mathematical dependency.

### Persistence of a relation

Left convolution by subgroup elements acts by identical copies on right cosets, preserving the trace at the identity and the spectral calculus.
For an infinite-order label the Fourier moments of the spectral measure agree with Haar measure at every integer, including zero.
This justifies changing representatives on Haar null sets.
For any one relation, in each class of directions one may take a common multiple of the exponents on one chosen direction and use signed exponents on the others.
The fibers of the signed power map in (3) are cosets of the group of roots of unity of order dividing \(|a|\).
The finite character sum selects exactly the desired value, and the map and its inverse branches preserve null sets.

A positive return \(w_j^r x=xh\) forces \(h\) to have infinite order and transports functions of \(w_j^r\) across \(x\) to functions of \(h\).
In an orbit without a return, any repeated coset for the chosen representative would give a nonzero return, which can be inverted if necessary.
Different representatives for the same \(j\) have disjoint orbits.
Writing each endpoint as \(w_j^a xh\) places \(h\) to the left of its fixed right coefficient.
After taking bases the common contraction \(d=(1+\sum_\eta\eta^*\eta)^{-1/2}\) satisfies \(\sum_\eta(\eta d)^*(\eta d)=1-d^2\).
Thus every resulting coefficient is bounded and independence is preserved by the affiliated inverse of \(d\).
Only the selected equalities enter these rewritings.

For (6), the vectors with different \((n,r)\) are supported in disjoint cosets \(w_j^n x_{jr}H\).
The lower bound within each list is the least eigenvalue of its positive definite Gram matrix.
Bounded right multiplication permits passage from Laurent polynomials to the indicated \(L^2\) limits.
In (7) only the pair of zero powers contributes, and the trace pairing is continuous in the two \(L^2\) norms.
These two calculations require no independence among three directions.

On the maximizing level set the sum of squared normalized coefficients is one, so (6) gives \(\|Z\|_2^2\ge c_0\mu\) with \(c_0\) independent of the level.
Each normalized coefficient has modulus at most one, giving the uniform operator norm bound.
For \(j\ne i\), cyclicity and (7) give \(\|E g(w_j)\|_2^2=\mu\|g\|_2^2\).
The truncated \(g/M\) tend to zero almost everywhere and are bounded by one, yielding (8).
For the join \(P\), subadditivity of dimension follows by comparing the initial and final projections of the part of each new projection outside the previous join.
Since \(PS=SP=S\), the cross terms give \(\|P-S\|_2=O(\mu)\), and hence \(\tau(EP)\le O(\mu^2)+O(\mu^{3/2})\).
Consequently \(\|EPD_j\|_2=o(M\sqrt\mu)\) and \(\|E(1-P)B\|_2=O(\sqrt\mu)\).
All other high parts are killed on the left, while \(EA=A\), giving the asserted bound on \(RA\).

On \(E-Q\) the deficit \(E-R\) is at least \(1/2\), so \(\tau(E-Q)\le2\tau(EP)=o(\mu)\).
The spectral inverse on \(Q\) gives the bound on \(QA\).
The final support of \((E-Q)A\) lies under \(E-Q\), so its initial support \(1-e\) has trace \(o(\mu)\).
Now \(Ae=QAe\) in the affiliated ring and the left normalizing multiplier has norm at most \(1/M\).
Both \(Ze\) and \(Z(1-e)\) therefore have norm \(o(\sqrt\mu)\) in \(L^2\), contradicting the lower bound.
This also works with a single direction and with arbitrarily slow tail decay.
No integrability of an uncut \(Y_j\) is used.

Suppose infinitely many cosets outside the support cosets of \(B\) receive nonzero contributions.
Fix the nonempty list of contributing directions and representatives on a subsequence.
Repetition of a relative label gives \(w_j^{n'-n}=w_k^{m'-m}\), with both differences nonzero because the cosets are distinct.
The relative labels thus escape finite subsets of \(H\).
For fixed finitely supported vectors all corresponding off-diagonal inner products eventually vanish, and approximation gives convergence to zero for the actual vectors uniformly in the translations.
The finite block Gram matrices consequently become invertible, contradicting cancellation even if the Fourier coefficients tend to zero.
A single block is already invertible.
It follows from (5) and independence that all the combined functions have finite Fourier support.
After Laurent replacement, each coset sum reduces by the recorded equalities to a zero coefficient in \(\mathcal N(H)\).
These sums stay zero under further coincidences, including new common powers, and cancellation of \(d\) completes persistence.
When no directions remain the finite coset argument applies directly.

### Uniformity and matrix thresholds

For the initial common contraction \(d\) making the original coefficients bounded, let \(F=\mathbf1_{[b,\infty)}(|T|)\), \(b>0\).
On \(\ker(Fd)\), the vector \(d v\) lies in the domain of \(T\) and \(\|Td v\|<b\|v\|\) for \(v\ne0\).
This kernel has codimension at most \(\tau F\) by polar decomposition, proving the claimed count comparison including atoms at \(b\).
Compression of a bounded coefficient to the subgroup generated by its Fourier support retains its whole vector at the identity.
Extending the compression by the coset decomposition recovers the operator by faithfulness.
The finite union of these supports is countable by square summability, so the subsequent argument with named subgroup elements suffices for arbitrary original \(H\).

Each violation of normality of the limiting relations, injectivity on the subgroup or a designated infinite order would have a finite witness.
Diagonal extraction thus gives an admissible quotient for the countable data.
The estimate for \(d_{A+B}\) follows on the intersection of the two low spectral subspaces, contained in the natural domain of the sum.
Truncation costs at most the Haar tail in rank even after multiplication, since the left range stays in a translate of that tail projection.
For bounded scalar coefficients the two \(L^2\) approximation errors are controlled successively by the norm of the fixed right coefficient and by the supremum norm of the chosen Laurent polynomial.
This allows the same \(b,\delta\) error budget for all markings and all coefficient vectors in the convergent sequence and its limit.

For the resulting group polynomials the uniform norm bound and convergence of every squared singular moment give convergence against continuous tests by polynomial approximation on a common compact interval.
The test on singular values in the proof is continuous as a function of their squares.
Its integral is bounded above along the sequence by \(d_{T_n(c_n)}(b)+\delta\).
In the limit the count for the approximating polynomial above \(3b\) is therefore at most \(\delta\).
One more error of size \(b\) gives \(d_{T(c)}(4b)\le2\delta\).
Arbitrary \(\delta,b>0\) and faithfulness give the required zero.

Persistence for a finite basis gives eventual inclusion of the limiting kernel.
Strict inclusion infinitely often produces a convergent subsequence of unit vectors perpendicular to that kernel whose limit must lie in it.
This proves eventual equality, so pairs agreeing on longer and longer word prefixes cannot have different kernels throughout.
Failure of (2) at thresholds \(1/n\) would give convergence to zero in measure after orthogonal subtraction, with the same contradiction.
Homogeneity gives the rank bound for each nonzero value.

For matrices the entry kernels form a finite list of tuples with intersection the matrix kernel.
On the unit sphere perpendicular to a proper intersection the largest entry distance has positive minimum, so rescaling the selected entry gives a common positive threshold and count.
An intersection equal to the full space gives no test vectors.
Insert the high spectral subspace of the selected entry into its input column and impose bounded spectral cuts of the entries in that column and of the matrix.
The trace lost tends to zero by the intersection inequality.
On the remaining common domain the row projection recovers the entry and the full output norm dominates that row norm.
The subspace therefore has trivial intersection with the strictly lower spectral subspace of the matrix, proving the comparison for the unnormalized trace.

### Subgroup and residual applications

In (11) the nonreturn coefficients before clearing denominators can be taken to be distinct group labels at each representative.
Undoing the multiplier after the Laurent reduction gives group-ring terms.
Return terms already have coefficients in the indicated span over \(H\).
Separating the identity coset while the multiplier is in place and then cancelling it recovers the value in that span.
For rational functions the product of the rotated denominators is invariant under the roots of unity, so the residue components are rational in \(t^{|a|}\), hence also in \(t^a\) for negative \(a\).
The finite pole set costs no spectral mass.
Inclusion gives both converses.

For (13), fixing the matrix positions and function choices gives finitely many templates including the two translates of the fixed \(P\).
The minimum of their positive rank bounds forces equality for errors of sufficiently small rank.
For each resulting kernel the image \(v\) of the target coefficient vector is nonzero since \(1-b\) has an affiliated inverse and \(P\ne0\).
Extending \(v\) to a basis over \(\mathbb Q\) of the rational span yields a functional sending \(v\) to one.
If its values on the slot vectors have common denominator \(D\), then \(1/q\in D^{-1}\mathbb Z\), giving \(q\mid D\) independently of the integer coefficients.

For \(m\ge1\) the two numerator terms and the fixed inverse give the stated expansion of \(S_m(u)\).
A product of \(r\) such sums in the same \(u\) has at most \(2^r\) numerator terms over \((1-u)^r\), also allowing an outer translation on either side.
This calculation gives no assertion for intervening noncommuting translations.
The powers preserve Haar measure, and both logarithms are integrable, giving zero omitted-zero logarithm for each sum.

Before conjugation in C642 the kernel projection of the fixed \(V\) has trace at least the difference of the two widths and \(VP=0\).
Thus the indicated integral residual satisfies (13) with \(q=p^a\) and \(b=s^{p^l}\) of infinite order.
The coefficient representation of C756 multiplies both widths by the field degree, preserving the strict inequality.
With \(c=1-z\) central, \(pD=cI-UV\), the telescoping product in C642 gives \(c^a I-(pD)^a\).
For \(1\le i<a\) the binomial valuation is at least \(l-v_p(i)\ge a\), so the remaining polynomial quotient changes only the left factor modulo \(p^a\).
For \(a=1\) the constant term already vanishes.
C757 preserves the common infinite-order element under the central identifications and both embeddings.
This gives the application separately to each fixed lift of a right factor, without uniformity in that choice.

### Sources and limits

I compared the prior independent findings and their exact bindings with the passages used here.
Restoring the initial selectors and excluding subsequent decisions in memory reproduced the recorded proposal blobs of C581, C642, C709, C756 and C757.
For C158 v3 I checked the relevant argument at the current blob `83df6a98b3334090ee9405fcb043c73ed452f38d` against [R172 v3](Yin_R_A0172_v3.md#locally-indicable-quotients).
The subgroup and multiplier arguments used here require no indicability hypothesis.
[R526](Yin_R_A0526_v1.md#finding) and [R660](Yin_R_A0660_v1.md#finding) cover the earlier overlap, coset and marked-group arguments at their own scopes.
I checked the new estimates and compactness argument directly, without using conditional rank continuity.
I reuse [R593](Yin_R_A0593_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding) and [R709](Yin_R_A0709_v1.md#finding) for the unchanged central groups, orders and factorizations.

I checked [JZ19, journal §3.2, pp. 476–477](../../literature/pdf/JZ19.pdf#page=13) for the affiliated convention.
It treats countable groups with right multiplication, transported to the left action by inversion of the group basis.
For general groups I accept the tracial affiliated algebra and \(L^2\) identification in [Anantharaman and Popa, Theorems 7.2.8 and 7.3.2](../literature/Miy26/Yin_U004.md#miy26-u004) at the recorded draft pages 105–107.
I also accept [MSY23 §5.1](../literature/MSY23/Yin_U004.md#msy23-u004) for matrix amplification and polar supports and [Lin93 §2](../literature/Lin93/Yin_U001.md#routine-lemmas-and-induction) for the actual subgroup embeddings.
The canonical group trace is faithful, normal and finite, including for uncountable groups.
I used those prior source checks without a fresh audit of their foundational proofs.
I checked [Ope26b, 23 September 2026, pp. 1–2 and 8](../../literature/pdf/Ope26b.pdf#page=2) for the conventions and Theorem 1.1.
Its rational inverse and finite negative logarithm serve only as comparison.
I found no remaining substantive attribution issue at this scope and made no priority assessment.

The positive spectral count leaves the rest of the logarithmic integral uncontrolled in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), including in the torsion-free case.
The proof of (11) treats linear spans only and leaves general division-closure descent and deletion of local commutation in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) undecided.
This finding makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C764 v1](../../claims/Yin_C_A0764_v1.md#decision-initial) | Entire candidate and selected inputs at the specified blob. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Fixed data, arbitrary overgroups, finite word tests, (2), rank and matrix thresholds. |
| [Finding](#finding) | [Persistence](../../claims/Yin_C_A0764_v1.md#what-makes-an-exact-relation-persist) | Sufficiency of true equalities under additional coincidences. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_A0764_v1.md#reduction-to-disjoint-cyclic-subgroups) | Signed powers, (3), returns, bases and the affiliated multiplier in (4). |
| [Finding](#finding) | [Large levels](../../claims/Yin_C_A0764_v1.md#no-unbounded-terms-can-remain) | Orthogonality, (6)–(9), the inverse on the cut and removal of the small right support. |
| [Finding](#finding) | [Fourier terms](../../claims/Yin_C_A0764_v1.md#the-bounded-functions-reduce-to-laurent-polynomials) | Escape, independence in (10), finite support and persistence. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_A0764_v1.md#uniformity-as-the-group-varies) | Countability, contraction, convergence in measure, kernel equality and uniform count. |
| [Finding](#finding) | [Subgroup](../../claims/Yin_C_A0764_v1.md#what-survives-on-a-subgroup) | Both equalities of (11), including rational poles and all intersections. |
| [Finding](#finding) | [Residual](../../claims/Yin_C_A0764_v1.md#exclusion-of-a-fixed-number-of-long-sums-in-the-integral-residual) | Full statement and proof of (12)–(13), rank tolerance, rational span, one-variable products, logarithms and applications. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0764_v1.md#source-scope) | Conventions, attribution and scope of comparisons. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated convention for countable groups. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Closed affiliated operations and the tracial square-integrable realization. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U004.md#msy23-u004) | Matrix amplification, polar decomposition and affiliated inverses. |
| [Finding](#finding) | [Lin93](../literature/Lin93/Yin_U001.md#routine-lemmas-and-induction) | Subgroup inclusion on right cosets. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#subgroup-and-cyclic-coordinates) | Fourier restriction and common multiplier only. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Earlier projection estimates. |
| [Finding](#finding) | [C581 cyclic case](../../claims/Yin_C_A0581_v1.md#consequence-for-cyclic-schur-expressions) | Earlier finite-intersection conclusion. |
| [Finding](#finding) | [C709](../../claims/Yin_C_A0709_v1.md#finite-lists-of-rational-formulas) | Diagonal extraction on word tests only. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) | Fixed kernel, unnormalized trace and preconjugation residual. |
| [Finding](#finding) | [C642 precision](../../claims/Yin_C_A0642_v1.md#raising-the-precision) | Telescoping and binomial valuation with a fixed right factor. |
| [Finding](#finding) | [C642 separation](../../claims/Yin_C_A0642_v1.md#a-fixed-kernel-and-a-moving-central-term) | Translation of fixed vectors and rational denominators. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Infinite order, centrality and factorization. |
| [Finding](#finding) | [C756 matrices](../../claims/Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | Prime-field representation and strict width inequality. |
| [Finding](#finding) | [C757](../../claims/Yin_C_A0757_v1.md#all-the-modular-ranks-vanish-on-the-central-difference) | Factorizations at one common central generator. |
| [Finding](#finding) | [Ope26b](../literature/Ope26b/Yin_U001.md#ope26b-u001) | Rational inverse and finite negative logarithm for comparison. |
