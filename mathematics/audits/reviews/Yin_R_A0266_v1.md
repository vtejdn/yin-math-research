---
author: Yin
---
# Primitive word residues and the bounded flag probe: independent review

## Whole finding

At 2026-12-01T19:43 UTC, an agent outside the development of C_A0110_v8 and its new probe independently reviewed the complete [statement](../../claims/Yin_C_A0110_v8.md#statement), [argument](../../claims/Yin_C_A0110_v8.md#argument), fixed native program and its responsible J documentation for Yin.
No D4 or development messages were read, and the mathematical findings were formed without consulting the candidate's assessment.
Earlier independent inspections of the fixed model and chain interfaces were already in context.
The normal-form and primitive-rank foundations are reused at their previously inspected scopes, including the independent [R_A0145 finding](Yin_R_A0145_v1.md#whole-finding), while every new pole/residue argument, native arithmetic interface and finite-scope conclusion was checked here.

The full argument and the reproduced finite results are supported at the stated scope.
No blocking mathematical error was found.
The first-residue relation is necessary for a degree-one chain but is not sufficient, and the complete 91-pair run adds no support coverage beyond the old adjoint-determinant test.
This conclusion includes an independent complete execution of the bounded probe and separately implemented checks of the two decisive examples, as distinguished below.

### Exact normalization, inverse normal words and primitive reduction

Replacing each negative letter by \(Y_p=\pi(X+c_p)^{-1}\) contributes one denominator \(\pi\); the faithful lift contributes the further factor \(\pi^{-(m-n)/3}\).
Their sum is exactly \(k_w=(m+2n)/3\), a positive integer for a nonempty type-zero word.
The positive and replaced negative factors have reduced norms \(\pi\) and \(\pi^2\), respectively, so \(\operatorname{Nrd}(F_w)=\pi^{3k_w}\).
No sign or inverse-letter denominator has been omitted.

Inverting a positive-then-negative irreducible word again produces a positive run followed by a negative run.
Each forbidden positive pair corresponds under reverse inversion to a forbidden negative pair, and conversely; the mixed join remains noncancelling because its two letter labels remain distinct.
Thus its inverse word is irreducible with the positive and negative counts interchanged, giving \(k_{w^{-1}}=(2m+n)/3\).
This uses the actual [rewriting rules](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system), not an assumption that arbitrary unreduced counts define a group invariant.

The existing [normal-word evaluation argument](../../claims/Yin_C_A0108_v1.md#detecting-a-nonempty-normal-word-at-s1) gives rank two for a nonempty purely positive run and rank one when a negative run occurs.
Its nonvanishing applies to every irreducible word under discussion.
On the basis \(1,\theta,\theta^2\), the matrix of the three embeddings \(1,\sigma^2,\sigma\) sends a coefficient vector for \(z\) to \((z,\sigma^2z,\sigma z)^{\mathsf T}\).
It conjugates multiplication by constants to the prescribed diagonal matrices and Frobenius to the fixed splitting matrix of \(X\) at \(s=1\).
The distinct conjugates of \(\theta\) give its nonzero Vandermonde determinant.
Hence the endomorphism reduction and the fixed splitting reduction are similar after extending constants, preserving ranks and traces.

The numerator matrix of \(\rho(w)\) therefore has at least one entry nonzero modulo \(\pi\), proving the exact maximum entry pole order \(k_w\).
Subtracting \(\pi^{k_w}I\) does not change that reduction, so the same order holds for \(\rho(w)-I\).
For the trace-zero projection, the primitive reduction is exactly \(B_w=T_w+\operatorname{tr}_{\mathbb F_2}(T_w)I\).
If this were zero, the nonzero \(T_w\) would equal the scalar identity over \(\mathbb F_2\), of rank three, contrary to its rank one or two.
Thus the projection is primitive too, and its pole order remains \(k_w\).
These matrix-entry orders are kept distinct from orders of scalar norms.

### Why a rational relation gives a binary residue relation

The [v5 six-vector criterion](../../claims/Yin_C_A0110_v5.md#endpoint-centralizers-and-the-degree-one-case) applies under the actual-pair and original-cubic hypotheses.
Multiplying each of its six vectors by its own \(\pi^{k_w}\) preserves the existence of a nonzero relation over \(K\), while making all six vectors integral and primitive at \(\pi\).
A nonzero relation can be scaled so that all scalar coefficients have nonnegative valuation and at least one has valuation zero.
The residue field of the center \(\mathbb F_2(s)\) at \(s+1\) is \(\mathbb F_2\), so reduction produces a nonzero binary coefficient relation.
Applying the fixed intertwiner gives precisely the six endomorphism matrices in the statement.
This does not replace center coefficients by arbitrary \(E\)-coefficients or assume equal pole orders among the six words.

The converse does not follow because the reduced relation can cancel only the first coefficient.
The map, not just its image and kernel, is retained: over \(\mathbb F_2\) a rank-one map is determined by its image line and kernel plane, whereas a rank-two quotient-to-image isomorphism need not be determined by those two spaces.
The claimed criterion respects that distinction.

### The hand example and its six-coordinate minor

The normal forms \(bca\) and \(cab\) are irreducible, distinct positive words of length three and have type and seven-character value zero.
Their displayed products give the two stated rational expressions for \(U,V\); the coefficients of the \(X\) and \(X^2\) terms agree with the fixed letter parameters.
For a matrix with only those two cyclic diagonals, only the two three-cycle terms survive in the determinant.
Thus \(\operatorname{Nrd}(aX+bX^2)=sN(a)+s^2N(b)\).
The two constant ratios in the candidate have minimal polynomial \(z^3+z^2+1\), so the coefficient norm is \(x^3+x^2y+y^3\) for each.
Dividing by \(\pi^3\) gives exactly \(s/\pi^2\) times that cubic.

Both traces equal one.
Cayley--Hamilton and norm one give \(Q_{u^{-1}}=U^2+U\) and its V analogue, so the two inverse projected residues are the squares of the positive projected residues.
The inverse traces \(1+s/\pi^2\) add the scalar identity back to obtain the primitive unprojected inverse matrices.
Multiplication with the positive primitive matrices gives the last two nonzero trace-zero residues, proving pole order three for those products.
The normal form \(\mathtt{febFFF}\) provides the consistent count \(m=n=3\).

The displayed six matrices were recomputed independently and agree entry by entry.
The specified coordinate minor has determinant one.
The candidate's elimination also checks it directly: its first two equations give \(b=0\), \(a=f\); the difference of the two indicated second-row equations gives \(a=f=0\), and the remaining three equations give \(e=c=d=0\).
The resulting binary independence excludes a degree-one chain at the exact rational pair, without any finite-quotient substitution.

### Native program inspection and complete independent run

The inspected [flag_probe.py](../../computations/programs/Yin_J_A0005/flag_probe.py) imports only the established normalizer and inverse operation from its sibling verifier.
That import constructs the 98 rules but does not invoke the verifier's guarded main function, its word-ball/unique-product searches or the J_A0004 appendix loader.
The normalizer implementation and its retained mathematical justification were read and reused; those older exhaustive tests were not rerun or newly certified.

The new arithmetic was checked against its intended objects.
GF(8) multiplication reduces modulo \(\theta^3+\theta+1\), and the skew polynomial product applies \(\sigma^i\) to a right coefficient at left degree \(i\).
For a term \(cX^{3q+r}\) acting on the right basis column \(X^j\), the code places the entry at row \(r+j\pmod3\), with the correct central carry and coefficient twist \(\sigma^{-\mathrm{row}}(c)\).
This verifies the fixed splitting convention used in every determinant.
The six homogeneous permutation terms and their coefficient choices compute all four cubic coefficients exactly in characteristic two.
Clearing each pair with its common \(\pi^k\) denominator and subtracting \(\pi^kI\) gives the correct numerator pencils, so the common-norm and cubic comparisons are on the same pair.

The residue encoder composes the actual linearized polynomial on the binary basis and projects by its matrix trace.
Its rank routine computes the dimension of the span of those nine-bit matrices.
For the adjoint check, the six off-diagonal matrix units and two stated diagonal vectors form a basis of the trace-zero matrices.
Conjugation by a primitive representative is the same as conjugation by the centrally normalized word.
The specialized inverse, trace-zero coordinates and determinant arithmetic are correct.
All tested \(s\ne1\) avoid the actual denominators, and a nonzero specialization is used only to disprove an identity; exhaustion with zeros would remain unresolved.

The complete bounded run was performed with assertions enabled:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/flag_probe.py --output mathematics/computations/outputs/Yin_J_A0005/flag_probe_independent.json
~~~

It generated its own output, distinct from the author's default output, and completed all 91 unordered pairs of the fourteen nonidentity normalized inputs.
The input rule is exactly the two powers of c and the six commutators with their inverses specified in the J README; no other word search was performed.
The program checked both character conditions on every accessed word and checked 196 distinct primitive words.
The reproduced counts were 60 common-norm passes, 21 original-cubic passes, 27 pairs of residue rank six, and six pairs that both passed the cubic test and had residue rank six.
The full residue-rank counts for ranks one through six were \(1,6,12,9,36,27\).
All 21 cubic passes had nonzero adjoint certificates, with zero unresolved cases.
The README's final mathematics link was confirmed to point to fixed C_A0110_v8, not a development draft.

### Separately implemented key-certificate calculations

In addition to the complete native-program rerun, the reviewer recomputed the two key examples using independent interactive arithmetic.
This calculation used polynomial bit reduction for GF(8), direct products of letter splitting matrices, three-by-three adjugate inverses, a subset expansion for determinants, and composition of the eight-value linear-map tables for primitive residues.
Only the existing exact normalizer was imported; no arithmetic or residue function from flag_probe.py was called.
Exact polynomial numerator determinants were also recomputed from direct letter matrices with a separate polynomial representation.
The replaceable results were written to `mathematics/computations/outputs/Yin_J_A0005/flag_probe_independent_key_checks.json`.
The fixed native generator, explicit inputs and the mathematical certificate values below remain the reconstruction basis; the generated files are not separate formal inputs.

For \(bca,cab\), the six normal words were \(bca,ACB,cab,BAC,febFFF,fffBEF\).
The six residue encodings were \(55,49,472,280,504,63\), with rank six, and the specified minor determinant was one.
The exact norm numerator coefficients were \((s+s^2,s+s^2,0,s+s^2)\) over denominator \(\pi^3\), giving the stated cubic times \(s/\pi^2\).
The independently computed adjoint determinant at \(s=\theta,z=\theta+1\) was the field element encoded by 5, namely \(\theta^6\).

For \(ACB,cab\), the six normal words were \(ACB,bca,cab,BAC,bcfeB,bEFCB\).
The residue encodings were \(49,55,472,280,36,36\), with rank five.
The exact norm numerator coefficients were \((s+s^5,s+s^5,0,s+s^5)\) over denominator \(\pi^6\), again giving the same cubic times \(s/\pi^2\), since \(1+s^4=\pi^4\).
The independently computed adjoint determinant at \(s=z=\theta\) was again 5, or \(\theta^6\).
The first two word pole orders are two for U and one for V, respectively, despite the identical edge norm.
Thus the dependent first residues do not imply any polynomial chain, and the scalar common norm does not determine the maximum entry pole order.

### Scope and conclusion

The whole mathematical argument, program interfaces and declared finite run support the conclusions stated.
The independent examples check the decisive residue and determinant certificates with a different arithmetic implementation; the complete 91-pair count is the reviewed native-program run.
This distinction does not label the full count as a separately reimplemented exhaustive search.
Because every one of the 21 cubic passes already has a nonzero old adjoint determinant, the run demonstrates no additional finite-annihilator support coverage.
The residue independence test is useful as a necessary condition for a degree-one chain, not as a sufficient criterion or a theorem for all flags or all words.
No higher-coefficient bound, longer-word exclusion, higher-chain resolution or completion of A0002 is inferred.
The findings use exact arithmetic and identified fixed inputs, not numerical approximation or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v8.md#statement) | Exact word and inverse pole orders, binary residue necessity, both concrete examples and the complete bounded-run conclusions. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v8.md#argument) | Whole proof, equations (1)--(10), hand minor, specialization consequences and noncoverage/higher-chain boundaries. |
| [Whole finding](#whole-finding) | [Probe documentation](../../computations/programs/Yin_J_A0005/readme.md#separate-common-character-flag-probe) | Exact input rule, encoding, reconstruction command, native dependencies, reported counts and finite limits. |
| [Whole finding](#whole-finding) | [Native probe](../../computations/programs/Yin_J_A0005/flag_probe.py) | Complete new implementation, all 91-pair execution, exact arithmetic and certificate interpretation; run with a separate independent output path. |
| [Whole finding](#whole-finding) | [Normalizer implementation](../../computations/programs/Yin_J_A0005/verify.py) | Read and reused make_rules, inverse and normal_form and checked import/main boundaries; older ball, appendix and unique-product computations were not executed. |
| [Whole finding](#whole-finding) | [Normal-form theorem](../../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system) | Positive/negative normal words, inverse-word irreducibility and the exact normalizer's established group-theoretic interface. |
| [Whole finding](#whole-finding) | [Faithful lift](../../claims/Yin_C_A0108_v1.md#statement) | Letter parameters, type and character maps and the signed-exponent normalization used throughout. |
| [Whole finding](#whole-finding) | [Primitive normal-word ranks](../../claims/Yin_C_A0108_v1.md#detecting-a-nonempty-normal-word-at-s1) | Rank-two positive and rank-one negative/mixed primitive reductions; existing normal-form foundations are reused. |
| [Whole finding](#whole-finding) | [Earlier independent foundation](Yin_R_A0145_v1.md#whole-finding) | Reused normal-form, primitive-rank and faithful-model coverage at its fixed scope; its earlier finite-state and overlap computations are not reported as rerun here. |
| [Whole finding](#whole-finding) | [Splitting representation](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) | Fixed matrix convention, reduced norm/trace and norm-one inverse-trace identity. |
| [Whole finding](#whole-finding) | [Old exclusion tests](../../claims/Yin_C_A0110_v1.md#statement) | Same-pair cubic/common-norm tests and nonzero adjoint-determinant exclusion; no new support coverage is claimed. |
| [Whole finding](#whole-finding) | [Degree-one criterion](../../claims/Yin_C_A0110_v5.md#endpoint-centralizers-and-the-degree-one-case) | Equivalence with dependence of the six trace-zero centralizer vectors under the actual-pair cubic hypothesis. |
