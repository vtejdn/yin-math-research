---
author: Yin
---

# Independent review of the single finite test for sofic quotients and integral ranks

## Finding

At 2026-12-14T04:21 UTC I completed the mathematical review for Yin of the [open C558 v1 candidate](../../claims/Yin_C_A0558_v1.md#decision-initial) dated 2026-12-14T04:14 UTC, unfiltered Git blob `5d53574a9a412600fad0a103262c748f4cf918ef`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator and hash, the requested scope and the source locations without proposer dialogue, defenses or prior verdicts.
I formed my initial findings from the candidate, the questions, the mathematical inputs and the original source passages before consulting prior project reviews or an example for format.
I then compared the unchanged inputs with the findings identified below.
For [C557 v1](../../claims/Yin_C_A0557_v1.md#argument) I inspected the proof at unfiltered Git blob `844bed2f1026384a7abf0253bf16d8987aacd9ef` and checked the actual uses here against [R501](Yin_R_A0501_v1.md#finding), including the use of [C556](../../claims/Yin_C_A0556_v1.md#statement) covered by [R500](Yin_R_A0500_v1.md#finding).

**Mathematical finding.**
The whole argument establishes both alternatives for one computable pair on two letters, including every positive finite power, every additional subgroup in (1) and the omitted-zero determinant bound in the halting case.
The nonhalting implication excludes even solutions in sofic groups with torsion.
I found an indexing slip in the source proof of the numerical bound and verified below that the stated bound still follows.

### The numerical bound and the seven blocks

In [EJZ10, arXiv v2, §3.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=9) the constant uses maximum displacement on the generating set in representations without nonzero invariant vectors.
[Theorem 6.9](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) at \(n=7\) over \(\mathbb Z\) with basis \(1\) uses precisely \(42(d_0+1)\) positive symbols, with \(x_0=1\) and relations (E1)–(E6).
The named map onto \(H_7\) distinguishes these symbols and their inverses by position and signed entry.
Inversion preserves each displacement norm, and pulling back a representation of a quotient preserves its invariant subspace.

In [EJZ10, p. 38](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=38) the order in Claim 6.4 makes the next displayed ratio equal to one for the block sizes \(2,2,3\).
I checked [Corollary 3.3(b)](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=13) with \((\Gamma_2,\Gamma_3,\Gamma_1)\) instead, keeping the union of generating sets fixed.
This puts \(1/\sqrt8\) on the first pair and \(1/2\) on each other pair, so \(\varepsilon_0^2=1/(2-1/\sqrt2)<64/81\).
With (6.4) the lower bound is at least \(\sqrt{1-\varepsilon_0}/(2\sqrt{d_0+1})>1/(6\sqrt{d_0+1})\).
The [source note](../literature/EJZ10/Yin_U001.md#ejz10-u001) records this correction to the derivation of Corollary 6.5.
Equation (6.5) and the quotient in Theorem 6.9 give exactly the lower bound used in C558 (2).
Since \(\sqrt{140/3+130}<14\), the factor \(6(\sqrt{140/3+130}+12)\) is below \(156\).
This suffices for \(\kappa_*\).
The integer search terminates since the left side of the desired inequality is \(2/\sum_{j=0}^6 2^{ja_0}\).

The [test in C495](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) uses one simultaneous choice of readable signs at a point.
In the perfect model the sign flip is central and free, and the losing joint projections vanish by edge commutation and the faithful trace.
In the reverse direction doubling the set if needed allows a fixed-point-free involution on all points, and the repairs for separate questions share only that involution.
On its antisymmetric space the parity comparison uses \(\tau(PUQV)=\tau(QPUV)\) by commuting \(Q\) with \(V\) and cycling the trace.
The exceptional pairs have vanishing weight, so passing fractions tending to one would give finite-dimensional strategies eventually above \(1/2\).
This uses only the [weak nonhalting bound](../literature/BCV24/Yin_U001.md#bcv24-u001), with the qualifications on the compression estimates checked in [R440](Yin_R_A0440_v1.md#from-machines-to-finite-permutation-tests).

I checked the change from three to seven blocks in [C494](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) against the original calculation in [R436](Yin_R_A0436_v1.md#effective-words-and-finite-rules).
The shift, projection and final shift take slot \(j\) alone to slot \(i\), also for \(j=0\).
A third block implements polynomial multiplication in the required order.
For distinct slots in the same block the commutator through another block works on the specialized coordinates since the reverse product of the two matrix units vanishes.
The needed identities hold after projection and specialization, so no relation for arbitrary polynomial entries in \(\Delta\) is presumed.
Elimination uses only additions and swaps over \(\mathbb F_2\).
The even length permits the diagonal formula on pairs, using \(T_b^{-1}=T_b\) in the perfect model.
Pullback preserves the constant difference across the \(J\)-pairs, which can equal one since the pairs are free.
Each block generator acts on the difference vector by an invertible addition, changing only its row block.
Thus the nonzero difference test, the successful loops on the first coordinate, the signed pullback tests and the commuting actions all hold simultaneously.
The lists, words and free word ball are finite and computable without the model.

### Finite presentation and the reverse implication

In [FV01, arXiv v1, (26)](../../literature/pdf/FV01.pdf#page=30) multiplying the second equality on the right by \(e_{ij}^{-1}e_{jk}^{-1}\) gives the stipulated commutator, and the commuting pairs and fourth power agree as well.
In \(N(D_0)\), moving \(U_i(d)\) past \(V_k(1)\) adds \(+\delta_{ik}d\) to the central entry.
A collected product \(V(v)U(u)Z(z)\) has coordinates exactly \((u,v,z)\), so equality in the coordinate group forces equality of every collected exponent.
The action \((u,v,z)\mapsto(uh^{-1},hv,z)\) preserves the cross term and is computable in both directions.
Collection with the linear factor last proves the presentation of \(B(D_0)\).
Centrality of the added \(Z\)-letters here is internal to this group.
The later relations impose only the stated actions, in particular centralization of \(B(\mathbb Z\,2j)\) by \(x\).
These extra relations are finite because that subgroup has the indicated finite generating set and the pattern and word lists are finite.

Detection makes C556 (3) applicable to the image of \(B(\mathbb Z\,2j)\) inside the image of \(B(D_0)\).
The simultaneous transports in [C557 (4)](../../claims/Yin_C_A0557_v1.md#the-relations-and-the-transfer-of-orders) preserve the exponent for \(j\) under each coloring generator up to vanishing error.
Thus \(|Y_n|/|V_n|\ge1/2-o(1)\) and the completions on \(Y_n\) cost \(o(|Y_n|)\) for either sign of each generator.
The inverse dilations preserve each comparison threshold and decrement a positive exponent by one.
Stationarity therefore excludes positive ties up to vanishing weight, and the shear excludes a maximum below the positive exponent of \(j\).
The color sums detect membership of the unique maximizing pattern and give the required colors with the rightmost letter acting first.
For a fixed word, pull the exceptional sets back through the successive completed permutations.
Their union still has size \(o(|Y_n|)\).
An ambient identity has only \(o(|V_n|)\) failures, and a nonidentity only \(o(|V_n|)\) fixed points, both negligible relative to \(|Y_n|\).
This proves the full fixed-word test on the image \(H_0\) along the same subsequence, including collapsed labels.

A finite ring quotient retaining a nonzero coefficient in each required difference from the identity detects every nonidentity value on the prescribed ball in \(H_7\).
The regular action has no fixed points for those nonidentity values.
On the product, the fixed fractions multiply, so the limiting identity test has kernel exactly the intersection of the two kernels in \(\Delta\).
The diagonal image surjects onto the infinite \(H_7\) and inherits (2) from \(\Delta\).
All color comparisons pull back unchanged, and the mixed commutators act trivially on the second coordinate.
This verifies [C493](../../claims/Yin_C_A0493_v1.md#statement) with the row blocks, the signed inverse words, \(L_i=i\) and \(N_i=\{J\}\).
In the [row estimate](Yin_R_A0435_v1.md#transport-and-separation-of-rows), the fraction of nonzero differences supported in one block is at most \((2^{a_0}-1)/(2^r-1)\) up to vanishing error conditional on positive limiting mass.
The strict bound gives limiting distance zero or greater than \(3/4\), as needed for the unweighted actions.
No approximation of \(\Delta\) itself or effective convergence rate is required.

### The normal subgroup and extra direct factors

In the exact case the homomorphism to \(J\) uses the permutation action of \(\Lambda\) on the finite model.
The second coordinate of \(j\) is constantly one, so \(Z(j)^{\pm1}\) lies outside \(B_*\) and the commutator survives by the reduced HNN word.
I use [C557 (5)–(7)](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) for soficity of \(J\).
Its finite tables need residual finiteness of \(\Lambda\), supplied by the free group and the same polynomial truncations, and a finite permutation image on the sites.
The additional letters still give the triangular action with amenable image.
The free factor \(F(B)\) is torsion-free by cyclic reduction.
For a torsion element in the elementary factor of \(\Lambda'\), the level-three calculation forces its constant matrix to be the identity.
Its first nonzero homogeneous correction would be multiplied by the power exponent, so it too must vanish.
The torsion argument of C557 therefore applies to the actual kernel \(J'\) in \(J\).

For (1) the congruence layers have additive quotients \(M_d(\mathbb F_3)\), and a nonidentity matrix of depth \(j\ge1\) has depth \(j+v_3(m)\) after the \(m\)-th power by the binomial expansion.
These compact analytic pro-three groups are torsion-free.
[JZ19, pp. 467–468](../../literature/pdf/JZ19.pdf#page=4) uses discrete group ranks, including for uncountable groups.
Inverting the group basis and transposing the matrix indices with inverted labels converts left convolution to the right action there with the same summed trace.
Right cosets preserve the rank on restriction to any subgroup containing the matrix support.
Thus \(H\) can be reduced to a finitely generated subgroup throughout.

On the empty word, truncated left concatenation sends a monomial of length \(k\) within the cutoff to \(3^k\) times its own basis vector.
Hence each fixed nonzero entry survives eventually, and all positive degree terms vanish modulo three.
Taking seven copies of the module and adjoining the free group, \(L'\) and \(H\) in diagonal blocks yields homomorphisms separating each fixed nonidentity eventually on every finite marking of \((L'\times\Lambda')^l\times H\).
The images are residually finite by congruence reduction and have integral ranks by restriction from (1).
The common logarithmic bound is zero by ES05, so [C476, part 3](../../claims/Yin_C_A0476_v1.md#statement) applies to fixed complex word matrices as checked in [R418](Yin_R_A0418_v1.md#marked-convergence-and-the-atiyah-implications).
The limit rank is integral.
Taking subgroups also allows unequal numbers of the two types of kernel factors.

The extra \(H\) acts trivially in the representation detecting \(N(D)^l\) in the notation of C557.
Each block flag still has rational quotients with finite image or dimension at most three over the torsion-free sofic base just checked.
Thus [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) gives integral ranks on \((V')^l\times H\).
In each replacement by \(J'\), all other factors together with \(H\) form a countable torsion-free sofic group \(W_0\).
For C557 (8), [C459 (2)](../../claims/Yin_C_A0459_v1.md#statement) applies with coefficient group \(B'(D)\times W_0\), whose powers are sofic, and the trivial subgroup of the kernel of the site action.
That kernel has finite index in \(\Lambda'\).
For (9) the subgroup generated by each finite test has a finite orbit in the coset action, and each stabilizer intersects the original subgroup in finite index by placing a conjugating representative in a common lattice stage.
Thus [C417, parts 2–3](../../claims/Yin_C_A0417_v1.md#conclusions) give equality of filtrations at both incidences.
The edge ranks are integral by restriction from the current vertex product, so the edge regular closures are rank closed.
Equation (5) there preserves the additive nullity group at each replacement.
This proves the asserted ranks for \((J')^l\times H\) for the same \(J'\) throughout.

### One coordinate and two shifts

Evaluation at zero modulo three and the elementary integer matrices determine both finite image tables in \(E\).
The \(L\)-letters and the \(g_s\) for the elementary symbols of \(\Delta\) generate the two factors of \(E\) under this projection.
The conjugation relations on the killed coordinates project to identities and the two linear factors commute.
The map \(P\to E\) thus exists before choosing any model.
If the pattern list is empty, the perfect model is impossible and \(1\ne1\) gives the required negative output.
Otherwise \(w_*\) projects to the identity.
For the normalized section each \(f_q(e)\) projects to \(e^{-1}\bar q\bar q^{-1}e=1\), and \(f_q(e)f_{q'}(\bar q^{-1}e)=f_{qq'}(e)\).
In particular \(f_{w_*}(1)\) equals the surviving commutator, so one inequality suffices.
Conversely all coordinate equations together with the fixed projection give a homomorphism, and this inequality detects the word.
Using the same permutation approximation in every coordinate and an extra regular \(E\)-action gives a sofic target whenever \(K\) is sofic.
Hence its image is a sofic quotient to which the reverse implication applies.

For \((K^{\mathbb Z})^l\times H\) one can retain a nonempty finite set of coordinates separating all the required differences on each successive marked ball, retaining \(H\) unchanged.
The image sits in \(K^m\times H\) for some positive \(m\).
Thus the same marked convergence argument applies even to the unrestricted product.
Adjoin the \(l\) independent shifts one at a time.
After a height translation the entries of the finite sections are conjugates of complex group-ring entries in the preceding kernel.
By [C509 (1)](../../claims/Yin_C_A0509_v1.md#statement) the rank is the limit of integer differences \(\rho_n-\rho_{n-1}\), hence integral.
I checked the rank identity against [R452](Yin_R_A0452_v1.md#height-coordinates-and-rank).
The sofic shift construction of C555 first chooses a Følner interval and then a common model for its finitely many base tests.
Torsion-freeness passes by projection to the shift and inspection of the kernel.

Both unrestricted wreath products therefore preserve all three properties.
In [C555 (5)](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) the odd displacement \(2^i-1\) forces the smaller of the two support positions to be \(1\) and the larger to be \(2^i\).
The outer commutator there has value \([p_i,u]\), which has the prescribed value at inner position zero and is trivial elsewhere.
All variables are thus realized in the same copy, including identity values.
Passing to the two-generator subgroup preserves every product rank by restriction.
Evaluation of the substituted words in any sofic solution recovers a solution of the original coordinate system.
These two implications give the many-one reduction.
Every finite power of the resulting positive example is sofic, and [ES05, §6](../../literature/pdf/ES05.pdf#page=16) applied with \(A=B^*B\) yields the nonnegative omitted-zero logarithm of \((B^*B)^2\), four times that for \(B\) in the summed trace.

### Source coverage and limits

I found no remaining unsupported source input for these deductions.
I checked the two new source statements in the cited editions and the specific intermediate estimate of EJZ10 above.
The indexing issue concerns arXiv v2 at size seven.
[FV01, p. 39](../../literature/pdf/FV01.pdf#page=39) identifies [M] as Milnor's book, which I did not independently inspect.
I checked BCV24 Theorem 2.31, AT26 Definition 2.1, Theorem 2.5 and Proposition 4.5, BJ26 Lemma 2.1, Sha99 Theorem 2.1, JZ19 Corollary 1.2(4) and ES05 Theorem 5 at their stated uses.
I accept these external inputs with the limits of the cited source units and independent findings, without re-auditing their full proofs.
The section and two-shift precedents are identified in [C555](../../claims/Yin_C_A0555_v1.md#source-coverage-and-limits) and [R499](Yin_R_A0499_v1.md#sources-and-limits-of-inspection).
This is a proof of an effective construction without an implementation or size bound.
It makes no assertion of soficity for the full output presentation and no completion decision for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0558_v1.md#decision-initial) | Open decision of 2026-12-14T04:14 UTC with the stated dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0558_v1.md#statement) | Both alternatives on two letters, all powers and subgroups in (1), and the determinant bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0558_v1.md#argument) | Whole proof including (1)–(3), both presentations, extraction, diagonal action, rank transfers, coordinate system and substitution. |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Effective simultaneous test, perfect model and recovery at the weak threshold. |
| [Finding](#finding) | [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) | Theorem 2.31 and limits of the nonhalting threshold. |
| [Finding](#finding) | [C494](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Specialized elementary words, binary function table and finite tests at seven blocks. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#statement) | Diagonal approximation, simultaneous color tests, strict bound and unweighted finite actions. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | arXiv v2, §3.1, Corollary 3.3(b), pp. 36–41, especially (6.4)–(6.6) and Theorem 6.9 at size seven. |
| [Finding](#finding) | [EJZ10 source note](../literature/EJZ10/Yin_U001.md#ejz10-u001) | Reordering in Corollary 3.3(b) and recovery of the bound at size seven. |
| [Finding](#finding) | [FV01](../../literature/pdf/FV01.pdf#page=30) | arXiv v1, (26) at size three and the attribution on p. 39. |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#argument) | Coordinate law, exact and approximate models, positive density, actual subgroup, graph and rank argument with additional factors. |
| [Finding](#finding) | [R501](Yin_R_A0501_v1.md#finding) | Prior independent coverage of C557 v1 and its inputs at their unchanged uses. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Fixed projection, section formula and soficity of the finite extension. |
| [Finding](#finding) | [Two shifts](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Unrestricted products, soficity, torsion-freeness and the words in (5). |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Discrete congruence groups and subgroup restriction in every dimension. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for the congruence images and the unrestricted products with common constant zero. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Formula (1) on the complex rectangular matrices at each infinite cyclic extension. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 with the summed regular trace and the kernel omitted on sofic groups and powers. |
