---
author: Yin
---

# Independent review of free-word separation by congruence-double twists

Date: 2026-12-02T05:58 (UTC).
This is an independent whole-proof review of C376 v1, performed for Yin by a principal reviewer and an isolated assisting reviewer of the native certificate.
Neither reviewer participated in developing C376.
The principal reviewer received the fixed Claim, exact declared dependencies and native J inputs; the assisting reviewer received that same fixed mathematical scope without the development context.
The exploratory draft and proof-development dialogue were not read.
An agent-inventory completion line repeated conclusions already stated in the supplied fixed Claim, without supplying an argument; it was not treated as review evidence.
No earlier review of C376 was consulted.
The principal reviewer checked the complete mathematical argument and all native source files, while the assisting reviewer additionally executed the native verifiers and an independent sparse-polynomial reconstruction.

## Inputs and source depth

The reviewed objects are the complete [statement](../../claims/Yin_C_A0376_v1.md#statement) and [argument](../../claims/Yin_C_A0376_v1.md#argument) in C376 v1, with the exact inputs selected by its [candidate decision](../../claims/Yin_C_A0376_v1.md#decision-candidate).
The [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) was used to check the distinction between separation in these quotient images and the original all-matrix integrality question.
The [C121 decision](../../claims/Yin_C_A0121_v1.md#decision-property-t-bending-test) supplies the specified actual congruence double and its vertex embeddings; its statement and normal-form argument were inspected at that scope.
No earlier rank certificate from C121 is used.

The JZ19 dependency was checked both at its declared [core source anchor](../literature/JZ19/Yin_U001.md#jz19-u001) and at the precise [congruence-group supplement](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups).
The principal reviewer reused the direct primary-source inspection recorded in [R293](Yin_R_A0293_v1.md#congruence-vertex-source-applicability): JZ19 journal pp. 466--468, PDF pp. 3--5, including the discrete-group convention, unnormalized trace, arbitrary finite rectangular complex matrices, noncountable-group convention, subgroup passage and Corollary 1.2(4).
The original [journal PDF](../../literature/pdf/JZ19.pdf#page=5) is the same retained edition.
Here the elementary congruence-group proof was checked again in arbitrary dimension, rather than assuming that the earlier dimension-three application already checked that extension.
The published theorem is accepted at statement-and-applicability depth; this review does not re-audit the complete JZ19 or FL06 proofs.

The [AD07 author version](https://mat.uab.cat/~dicks/PowerSeries.pdf#page=6), dated March 31, 2006 on p. 1, was read directly at Theorem 2.11 and historical remarks 2.12 on p. 6.
Theorem 2.11 states the Magnus--Fox group-ring embedding, and the historical remarks distinguish Magnus's group embedding from Fox's group-ring assertion.
This verifies the attribution used in C376.
It is not substituted for C376's direct alternating-coefficient calculation, and neither the entire AD07 proof nor the original Mag35 proof was audited.

The native inputs actually read are the full [J13 README](../../computations/programs/Yin_J_A0013/readme.md), [probe.py](../../computations/programs/Yin_J_A0013/probe.py), [verify.py](../../computations/programs/Yin_J_A0013/verify.py) and [word_w1.json](../../computations/programs/Yin_J_A0013/inputs/word_w1.json).
The retained JSON, rather than an ignored search output, supplied the certificate.
Actual native checks and their finite limits are recorded below.

<a id="whole-free-word-separation-and-sharp-degree-witness"></a>
## Finding: the complete stated theorem is supported

No mathematical gap was found in the complete fixed statement and argument.
The argument proves separation of every nonidentity word in the specified free subgroup by a word-dependent whole-double homomorphism, simultaneous separation of each finite selected set, the full-centralizer nilpotence bound at each fixed degree, and the exact least-degree-five witness for the specified word.
The common-kernel limitation for the entire diagonal family is also proved.
These conclusions retain the restricted group, family, degree and quantifier scopes stated in C376; they do not prove faithfulness on the double or its strong Atiyah conjecture.

### The subgroup, map and all-word quantifier

Since \(a^m=I+9mE_{13}\) for nonzero \(m\), no such power lies in the cyclic edge \(\langle b\rangle\).
An alternating nonempty product of these powers from different vertices is therefore a reduced amalgam word and cannot be the identity.
This proves freeness on \(a_1,a_2\), rather than merely the absence of one tested relation.

The symmetric-power action uses column monomials consistently: \(b\) sends \(y\) to \(y+3x\), and \(a\) sends \(z\) to \(z+9x\).
A diagonal twist depending only on the \(z\)-degree commutes with the edge action.
For every other admissible centralizer twist, commutation is exactly the same necessary edge-matching condition.
The vertex homomorphisms consequently agree on all powers of \(b\), so the amalgam universal property gives a homomorphism on the entire original group \(G\).
Its existence is not inferred just from the two-generator free subgroup.

For a reduced block word with \(r\) nonzero exponents, the coefficient of its alternating length-\(r\) monomial in the product of exponentials is exactly \(9^r\prod_i m_i\).
Any contribution of exponent at least two from one factor would place two equal adjacent letters in the resulting monomial.
Every factor must therefore contribute at most one letter, and the total length forces all \(r\) factors to contribute one.
There is no second contribution that could cancel it.
The reasoning includes negative exponents and the boundary \(r=1\).

On the chain \(e_j=x^{r-j}z^j\), the conjugation ratio is \(d_{j-1}/d_j=\tau_j\), exactly as written.
For a product written in multiplication order, the rightmost operator acts first at index \(r\), followed by the operator at index \(r-1\).
Thus the factor attached to position \(i\) is \(\tau_i\) precisely when that position is the twisted lowering operator, and the product of the integer lowering coefficients is \(r!\).
Distinct operator words give distinct subsets of the positions, hence distinct squarefree monomials.
This rules out cancellation of the already nonzero alternating coefficient after the weighted-chain substitution.

A term of smaller degree cannot reach \(e_0\) from \(e_r\), and a term of degree greater than \(r\) vanishes on \(W_r\).
The resulting entry is consequently the exact multiaffine polynomial in equation (13), not a truncated approximation to that entry.
Interpolation at the two distinct rational values 1 and 4 in each variable proves that a nonzero such polynomial cannot vanish on the whole grid.
Their coincidence modulo three is irrelevant to this characteristic-zero interpolation.
The grid choice may depend on the complete word, as the statement permits; no one twist or fixed degree is asserted to detect all words.

### Integrality of the images and finite sets

All \(d_j\) are units of \(\mathbb Z_3\) congruent to one modulo three.
The diagonal \(T\) and its inverse therefore belong to \(I+3M_{n_r}(\mathbb Z_3)\).
The entries of an integral symmetric-power representation are integer polynomials in the entries of the original matrix.
Reduction modulo three consequently takes every \(v\in V\) to the identity on the whole integral monomial lattice.
Both complete vertex images and their products lie in the stated \(K_{n_r}\).

For arbitrary \(d\), the congruence filtration of \(K_d\) has successive quotients \(M_d(\mathbb F_3)\) additively, with separated complete inverse limit.
Its ambient chart is an open subset of \(\mathbb Q_3^{d^2}\).
The cubing formula raises the minimum nonzero entry valuation by one even when the initial valuation is one, and exponents prime to three preserve that valuation.
These arguments establish compactness, analyticity, the pro-three property and torsion-freeness in the required arbitrary dimension.
Corollary 1.2(4) and its subgroup convention therefore give complex-coefficient strong Atiyah for the underlying discrete image group.
This is the rank of its complex regular representation; it is unrelated to normalizing the rank of the displayed finite matrices over \(\mathbb Q_3\).

For a nonempty finite set of free-subgroup words, take one detecting block for each selected word.
The block representation again matches the edge, is defined on all of \(G\), and has image inside one finite-dimensional \(K_D\).
Each word survives in its own block.
The empty finite set has a vacuous detection requirement and may use any one of the existing maps.
No uniform bound independent of the selected words is used or proved.

### The complete centralizer obstruction

The finite polynomial logarithm recovers \(3N\) from \(\rho_k(b)=\exp(3N)\) in characteristic zero.
Thus any \(T\) centralizing \(\rho_k(b)\), without an integral-lattice hypothesis, commutes with \(N\) and preserves every \(\operatorname{im}N^j\), as does its inverse.
The displayed description of this image is exact: the preimage monomial is sent to the desired monomial with coefficient \((\ell+j)!/\ell!\), a nonzero element of \(\mathbb Q_3\).
Divisibility of this coefficient by three causes no problem over \(\mathbb Q_3\).

The two generator-minus-identity operators increase this \(x\)-degree filtration by at least one.
The endomorphism spaces \(\mathcal E_j\) multiply with additive filtration indices, and all operators in \(\mathcal E_1\) are nilpotent.
The finite inverse series preserve filtration.
In particular
\[
 [(I+R),(I+S)]-I
   =(RS-SR)(I+R)^{-1}(I+S)^{-1}
   \in\mathcal E_{p+q}
\]
when \(R\in\mathcal E_p\) and \(S\in\mathcal E_q\).
Induction places the \(j\)-th lower-central subgroup in \(I+\mathcal E_j\); \(\mathcal E_{k+1}=0\) proves class at most \(k\).
This is a proof for every centralizer element, not an extrapolation from the finite search basis or its sampled coefficients.

The group identities in the Claim were checked with the stated commutator convention.
Writing \(c=[x_1,x_2]\) and \(d=[x_1,c]\), one has \([x_1^2,x_2]=dc^2\) and \([c,dc^2]=[c,d]\).
Thus the word lies in \([\gamma_2,\gamma_3]\subseteq\gamma_5\), and every degree at most four twist kills it.
Its reduced spelling is the nonempty 16-letter word recorded in the input, with no adjacent inverse letters.
The previously proved free-subgroup embedding consequently proves its nontriviality in \(G\).

### The fifth-degree identity

The operator \(U=z\partial_yP_0\) commutes with \(N=x\partial_y\), preserves homogeneous degree, and squares to zero because its image has positive \(z\)-degree.
Consequently \(T_t^{-1}=I-tU\), and \(t=3\) gives the integral admissible twist.
The principal reviewer recomputed
\[
 Q=(I+tU)D(I-tU)=D+tUD-tDU-t^2UDU
\]
on each of the cases \(s=0\), \(s=1\) and \(s\ge2\), obtaining exactly equation (15).

Both \(D\) and \(Q\) lower total \(y,z\)-degree by one and commute with multiplication by \(x\).
The leading terms of the two relevant group commutators are therefore the claimed \(9^2x^2C\) and \(9^3x^3E\).
In their final commutator, the order-five term is \(9^5x^5(CE-EC)\).
All other terms increase \(x\)-degree by at least six and vanish on the finite homogeneous space \(W_5\); no analytic series convergence or omitted higher-order contribution is involved.

The principal reviewer recomputed both compositions on all six original \(x\)-degree-zero monomials.
On \(y^4z,y^3z^2,y^2z^3\), the pairs \((CE,EC)\) are respectively
\[
 (-48t^4,48t^4),\qquad (12t^3,-24t^3),\qquad (24t^2,0).
\]
They agree on the other three monomials.
Since \(CE-EC\) lowers \(y,z\)-degree by five, every monomial with positive original \(x\)-degree is also killed.
This checks the entire operator table and gives all three coefficients in equation (7) after setting \(t=3\).
Their nonzero values establish degree-five detection; together with the universal lower-degree obstruction, this proves the stated minimum degree within the specified family.

### Native evidence and exact coverage

The assisting reviewer ran the retained standalone verifier and the retained probe in verification mode with Python 3.13.15 and assertions enabled, using separate disposable output paths.
The executed program modes were:

    python -B mathematics/computations/programs/Yin_J_A0013/verify.py --output <isolated review report>
    python -B mathematics/computations/programs/Yin_J_A0013/probe.py verify --seconds 60 --output <separate isolated review report>

They returned exit code zero with statuses exact_certificate_verified and exact_nonidentity.
A further independent sparse-polynomial implementation, executed through Python standard input, imported neither program.
It expanded each transvection directly and applied \(T^{\pm1}\) as \(p\mapsto p\pm3z\partial_yP_0p\).
For \(TaT^{-1}\), it applied \(T^{-1}\) first, then \(a\), then \(T\), and evaluated written products from right to left.
It compared the original nested 20-letter expression, the reduced 16-letter expression and the alternative \([c,[x,c]]\) expression on all 21 basis monomials.
All 441 entries of the matrix difference were checked: precisely the three recorded entries are nonzero and the other 438 vanish.
The output monomial is \(x^5\), and the input monomials are exactly \(y^4z,y^3z^2,y^2z^3\).

The independent reconstruction also checked the complete retained twist, both inverse identities, edge centralization, the generator inverse identities, integer entries and the applicable congruences modulo three.
The cumulative native runtime was approximately 0.31 seconds, within the cooperative 120-second limit.
The reports were removed after inspection; no conclusion depends on a surviving ignored or temporary output.

The full-centralizer basis construction in probe.py was checked separately from its finite sampling.
For source and target Jordan chain lengths \(s,t\), the possible top-vector images give exactly \(\min(s,t)\) independent chain maps.
The factorial change of basis is correctly undone, and division by each map's common factor only rescales that basis vector.
The total dimension at degree five is \(\sum_{j=1}^6j^2=91\).
Zero-based basis index 10 has \((\mathrm{source}_z,\mathrm{target}_z,q)=(0,1,4)\), giving coefficient \(j\) on the indicated monomial and hence exactly \(U\).
The probe verification reassembled the full twist from the 91 retained coefficients and compared all rational matrix entries with their reductions modulo 101.

The two retained verifiers have distinct scopes.
Probe verification does not compare the JSON field containing the complete sparse matrix difference; it checks the full rational value against its modular reduction and the selected nonidentity witness.
The standalone verifier reconstructs without importing the search and compares the entire difference with that JSON field and the three explicit coefficients.
The independent sparse action reconstruction supplies a further independently implemented check of this whole finite identity.
The original separate verifier was written by the proof developer, as J13 accurately states; its mere existence was not counted as independent review.

The historical search counts and lower-degree finite filters were not rerun in this review.
Their trial counts are consistent with the displayed enumeration, but this review does not certify those past executions anew.
Neither the all-word result nor the all-centralizer lower-degree exclusion relies on these samples.

### The common kernel and the remaining Task

The matrix \(s=I+3E_{21}\) substitutes \(x+3y\) for \(x\) and preserves \(z\)-degree.
Every diagonal twist in the separation construction commutes with that action.
It therefore gives identical images to \(s_1\) and \(s_2\), for every degree and every grid choice.
Since \(s\notin\langle b\rangle\), their quotient is a nonidentity reduced amalgam word.
A finite block product still kills that same fixed word.

Accordingly the diagonal family separates the free subgroup but fails to separate the whole double.
The theorem supplies neither one faithful representation of the free subgroup nor an all-word separation result for the full centralizer family on \(G\).
Strong Atiyah for each image group does not identify the regular ranks of arbitrary matrices over \(G\).
The exact A0001 contract remains unresolved.
These are mathematical limits of the checked theorem, not gaps in its stated proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [C376 statement](../../claims/Yin_C_A0376_v1.md#statement) | Complete hypotheses, all free words and finite sets, whole-double maps, arbitrary centralizer degree bound, exact sharp witness and common-kernel limitation. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [C376 argument](../../claims/Yin_C_A0376_v1.md#argument) | Complete proof and every substantive local interface, including quantifiers, interpolation, filtration, exact operator arithmetic and native support. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [C121 exact selected input](../../claims/Yin_C_A0121_v1.md#decision-property-t-bending-test) | Actual congruence double, vertex and edge embeddings and amalgam normal form only; earlier rank certificates are not used. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [C121 statement](../../claims/Yin_C_A0121_v1.md#statement) | Exact V, G, a and b matched to C376; the relevant reduced-word assertions were independently checked. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [JZ19 declared core](../literature/JZ19/Yin_U001.md#jz19-u001) | Exact declared source input and its retained original-proof limits; only the congruence-group corollary and rank conventions are used. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [JZ19 precise supplement](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Arbitrary complex finite matrices, underlying discrete groups, subgroup passage and torsion-free analytic pro-three hypotheses. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [JZ19 edition](../literature/JZ19/readme.md#journal-edition) | Same retained GAFA original, printed pp. 466--468 / PDF pp. 3--5, as directly inspected in the reused source evidence. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [Reused direct source inspection](Yin_R_A0293_v1.md#congruence-vertex-source-applicability) | Only the principal reviewer's unchanged primary JZ19 statement and trace inspection; all new arbitrary-dimension and representation arguments are checked here. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [J13 declared results](../../computations/programs/Yin_J_A0013/readme.md#results-and-limits) | Exact degree-five certificate, centralizer basis and finite-versus-universal limitations; historical finite search counts not rerun. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [J13 reproduction and file scope](../../computations/programs/Yin_J_A0013/readme.md) | Entire README read, retained input and two verification implementations matched to actual native inspection. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [Probe native source](../../computations/programs/Yin_J_A0013/probe.py) | Complete source, Jordan-chain basis, finite sampler, exact and modular verification paths; verification mode executed without rerunning search. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [Standalone verifier native source](../../computations/programs/Yin_J_A0013/verify.py) | Complete source and actual integer replay, word reduction, matrix inverses, edge commutation and all 441 matrix-difference entries. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [Retained native input](../../computations/programs/Yin_J_A0013/inputs/word_w1.json) | Full degree, word, 91 centralizer coefficients, 21-by-21 twist, modular witness and complete three-entry exact difference inspected and reconstructed. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [Formal-series attribution and direct coefficient proof](../../claims/Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient) | AD07 author version Theorem 2.11 and remarks 2.12 checked directly at the cited primary URL; attribution is distinct from the locally verified exponential coefficient proof. |
| [Whole fixed theorem](#whole-free-word-separation-and-sharp-degree-witness) | [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) | Original all-torsion-free-group and all-complex-matrix target remains unresolved; no quotient-rank transfer or Task completion is adopted. |
