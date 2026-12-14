---
author: Yin
---

# Independent review of twisted traces and rational evaluation with locally finite normal torsion

## Finding

At 2026-12-14T11:33 UTC I independently reviewed for Yin the entire [C601 v1 candidate](../../claims/Yin_C_A0601_v1.md#decision-initial) dated 2026-12-14T11:29 UTC.
Its unfiltered Git blob was `ce137ede2475b2ce28b90adc8c052edf0c63fe82`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the cited passages before reading the supporting project reviews and R508 as a format example.
I then checked the additional attribution to Robinson below.

**The proof establishes (2), the finite assertions (4)–(6), injectivity and both modular consequences under their stated hypotheses.**
The argument permits nontrivial perfect subgroups in the largest normal subgroup under consideration.
It assumes local finiteness there and the determinant bound on every positive direct power of \(G\).
The general lower bounds of A0006 remain open.

### The ordinary trace on the regular space

For each group element \(g\), right multiplication by \(g^{-1}\) turns the coefficient at \(g\) into the identity coefficient.
In a mixed product every occurrence of (4) has its own summation variable, including repeated uses of the same generator.
An inverse in an output word can be replaced by a positive power congruent to \(-1\) modulo the exponent of \(F\).
Each variable then occupies its own set of slots across all the output words.
The generator indexed by that set copies exactly the same group element into every such slot, with just one weight \(p^{-k}b_f\).
The empty set is allowed.
In coordinate zero the variable and constant factors retain their original order.
The other constants use separate slots, so their placement among the multipliers in the larger group does not constrain the output order.

For a cycle of length \(a\), left translation after the specified permutation gives \(x_1=u_1\cdots u_a x_1\).
If the product is the identity, each choice of \(x_1\) determines the other entries uniquely by substitution from the last equation backwards.
Otherwise the cycle has no fixed tuple.
This tests the ordered product even for noncommuting constants and works for a single identity slot.
Together with coordinate zero there are \(s+1\) independent tests.
Thus the trace is \(|F|^{s+1}\) times the desired coefficient, with no factor for the number of copies of a variable.

For this product the larger algebra lies between the integral group lattice and a fixed dilation of it.
Splitting off a lift of a least-valuation generator of the first coordinate leaves a kernel containing the integral lattice on all remaining coordinates.
Induction gives a full free lattice.
Left multiplication preserves it by the algebra property, and permuting the positive coordinates preserves it by permuting all the subsets indexing (3).
In a lattice basis the twisted operator therefore has integral trace.
Dividing by \(|F|^{s+1}\) gives the bound in (4) for any product, even though its lattice may depend on the number of slots.
The same bound survives integral linear combinations.
This uses neither a \(p\)-group assumption nor the count condition.

### Uniform choice of characters

The extra term \(\lceil\log_p(1+k)\rceil\) makes the nondecreasing \(m_k\) unbounded even for a bounded envelope.
If \(1+\log_p(1+N(k))<\log_p(1+k)\) infinitely often, then \(m_k=O_p(1+\log_p(1+k))\) along this subsequence.
The partial sums of \(1/m_j\) through such \(k\) are at least \(k/m_k\) and are unbounded.
If the subsequence is finite, comparison with (1) gives divergence.
Thus \(r_m\) is finite and tends to infinity, and the total available decrease after any \(M\) exceeds one.
The proportions reach zero in finitely many steps.

For \(r_m>0\), monotonicity gives \(m_{r_m}<m\), whence \(N(r_m)<p^{m/2}\).
The number of distinct exceptional roots is bounded by the number of exceptional indices, even when several indices have the same image.
For \(r_m=0\) there are no exceptions.
The added normalized factors have total denominator valuation at most \(\sum_{m>M}p^{m/2}/d_m<1\) by the choice of \(M\).
The finite index set makes their product finite without a further cutoff.

At level \(j\) in C597 the selected set has size \(\lfloor\lambda_j d_j\rfloor\), so the coefficient loss is at most \(\lambda_j\).
For a root of the same level away from the zeros, a ratio of order \(p^u\) contributes \(1/d_u-1/d_j=\sum_{i=u}^{j-1}p^{-i}\).
Subtraction of endpoint floors gives at least \(\lfloor\lambda_j p^i\rfloor\) selected positions in each relevant coset of size \(p^i\).
This loses at most \(1/(p-1)\) after summation.
At lower levels each normalized factor has valuation zero.
These estimates also hold for \(p=2\) and level one.

At an unremoved root of level \(m>M\), the loss after combining the earlier factors and the level \(m\) gain is bounded by
\[
 \sum_{j<m}j(\lambda_j-\lambda_{j+1})+\frac1{p-1}+1
 \ \le\ \frac{r_m}{4}+\frac1{p-1}+1 .
\]
At each \(j\), the quantity \(j(\lambda_j-\lambda_{j+1})\) is at most one quarter of the number of indices with \(m_k=j\).
The coefficient has valuation at least \(r_m\), giving the required precision \(L\) by the choice of \(M\).
The bound \(d(L)=\lceil1+\sum_j\lambda_j\rceil\) on denominator cost uses only \(p,N,L\).
In particular neither the levels of the exceptional roots nor the cyclotomic field chosen for them enter this bound.

At most \(N(l)\) characters suffice by extending a faithful character from the cyclic subgroup generated by each required nonidentity value.
For the first character detecting any given value, all earlier polynomial values are one.
Each later value has valuation at least the negative of its assigned cost, already reserved in the detecting precision.
Undetected nonidentity values have coefficient valuation at least \(l\) and every factor equals one there.
Padding with trivial characters fixes the list of costs in advance, with the empty product giving the trivial character and zero cost.
The ultrametric inequality preserves the coefficient bound when we expand the product into characters and collect equal terms.
This proves (5) for arbitrary maps, including repeated values and empty index sets.

### Extracting a single coefficient

For an abelian normal subgroup \(A\) maximal among such subgroups, \(C_F(A)\) is normal and contains \(A\).
If its quotient by \(A\) is nontrivial, the fixed cosets for conjugation by \(F\) have cardinality divisible by \(p\) and include the identity.
Any other fixed coset has a representative centralizing \(A\) whose conjugates lie in that coset.
Adjoining it gives a strictly larger abelian normal subgroup, a contradiction.
Thus every commutator in (7) lies in \(A\) by normality and the entire tuple equals the identity exactly on \(A\).
This also covers \(A=F\), including the trivial group.

For a chosen expansion in (5), place the commutator words in one block at a time.
All these elements and the integral subgroup algebra lie in the same bounded algebra by (4).
Their products stay supported on \(F\times(A^A)^m\).
Taking the span over the valuation ring in a common finite cyclotomic field preserves the bound.
Evaluating the extra factor at the product of the \(m\) characters is one algebra homomorphism, since the extra factor is a direct product and each character is multiplicative.
It sends the generator for block \(\alpha\) to the sum weighted by \(\chi_\alpha(u(f))\), with no multiplicativity required of \(u\).
Every image coefficient is a sum of coefficients times units.

For \(k\ge l+D(l)\), all \(p^{k-l}c_\alpha\) are integral.
The weighted sum has coefficients \(p^{-l}b_f W(u(f))\), integral off \(A\) and equal to \(p^{-l}b_f\) on \(A\).
The image contains the whole integral group algebra over this valuation ring, so subtraction leaves \(Z\) and all its powers in the same bounded algebra.
Each power is supported on \(A\).
Evaluating there at any character gives powers of one scalar with a common lower valuation bound, forcing that scalar to have nonnegative valuation.
Thus all the character sums on \(A\) have valuation at least \(l\).

Restriction to \(A\) preserves the envelope at every precision.
With \(l=a+D(a)\) the second use of (5) produces a linear combination of the character sums with valuation at least \(l-D(a)=a\).
Its nonidentity terms also have valuation at least \(a\), and its identity term is \(b_1\).
Replacing \(b_f\) by \(b_{gf}\) preserves the counts and multiplies each generator in (3) on the left by \(\Delta_U(g)^{-1}\).
The boundedness hypothesis is preserved, giving (6) at every label.
Both choices of cost precede the choice of finite subgroup.
Thus at any target precision \(a\) one may take \(F\) containing the prescribed label and the support modulo \(p^k\), with the original coefficients on \(F\) even at higher precisions.
Applying (6) and varying \(a\) proves (2).

### Application to rational evaluation

The finite-product argument of C595 uses the locally finite \(p\)-group quotient \(AB/A\) and finite generation of the finite-index kernel inside each finitely generated subgroup of \(AB\).
Thus the directed union defining \(N_G\) is again a locally finite \(p\)-group satisfying the stated conditions.
In C600 the regular permutation representation of the auxiliary factor \(J^m\) multiplies the sum trace by \(|J|^m\).
Thus \(D(G^{(r+1)m})\) supplies the required determinant bound on the product for every \(m\).
For a subgroup considered there, the commutators of each projection with \(G\) lie in its coordinate intersection.
The quotient is an abelian \(p\)-group, which gives local \(p\)-indicability of the projection by testing finitely generated subgroups.
Hence the largest subgroup in the auxiliary product is exactly \(N_G^{r+1}\times\{1\}\).

The kernel element \(t^{-1}x\) has coefficients \(x_{th}\) on \(N_G\).
Each diagonal embedding preserves rational evaluation by subgroup inclusion, and the distinct finite coordinates separate the chosen right cosets while coordinate zero excludes labels outside \(N_G\).
The single expansion in C595 (1) therefore supplies its bound (2) on arbitrary products mixing these lifted coefficients.
Restriction to the prescribed subgroup algebra and changing the lifts by integral terms give precisely (3) for every \(r,k,F\).
This use of C600 precedes any restriction to perfect subgroups.
The normalized geometric expansion in C587 has at most \(k-1\) internal labels and two outer labels modulo \(p^k\).
Thus C597 (7) gives the exponential bound also on each coset, implying divergence in (1).
By (2) the identity coefficient of each restricted family is zero, so \(x_t=0\) for every \(t\).

Under \(D(G)\), C587 gives the evaluation homomorphism and affiliated pivot inverses.
For \(A\equiv I\bmod p\) and \(BC\not\equiv0\bmod p\), the completed value has nonzero residue.
Its affiliated value has positive rank by injectivity and faithfulness, and elimination adds this rank to the full pivot size with the sum trace.
This proves C582 (3).
For C582 (5), the inverse entries belong to the rational regular closure, so finite support gives rationality by C582 (1) over \(\mathbb Q\).
Applying the prime comparisons to the integral multiple clearing the least denominator excludes each prime of the modulus from that denominator.
For a lift \(F_0\) of the inverse modulo the entire modulus \(m\), the same reasoning applies to
\[
 \frac{BA^{-1}C-BF_0C}{m}=BA^{-1}\frac{I-AF_0}{m}C .
\]
This proves the full congruence, including repeated prime factors.

### Sources and limits

I checked Hungerford's Lemmas II.5.1 and IV.3.9 and their proofs in the retained printing.
The first gives the orbit congruence used above.
I accept the second for character extension since \(p\)-th roots exist in \(\Gamma\) and powers prime to \(p\) act bijectively.
For the known centralizer assertion the candidate gives a direct proof from the orbit congruence.
The Claim should also credit Robinson, second edition, 5.2.3, which I checked together with 5.1.3 for nilpotence of finite \(p\)-groups.
This supplies attribution for the local proof.
I checked the counts and valuations in Fresnel and de Mathan, Lemmas 2–3, against C597 (4).
The uniform envelope and the two applications in C601 are justified in the project argument.

I checked the uses of C600 and C597 at blobs `daf635c5911bb1cc8822c3b236ea8a533509660b` and `84f72ac2c6a55a70f1324e16bcf1a7d4d6be6b3c`, respectively, and compared them with R548 and R545.
For C595, C594, C592, C587 and C582, restoring the candidate selectors and removing the later assessments in memory reproduced the reviewed hashes.
I used those findings at their checked scopes without a new audit of all underlying analytic source proofs.
I found no unresolved mathematical dependency.
This review covers neither novelty nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0601_v1.md#decision-initial) | The open decision of 2026-12-14T11:29 UTC and its selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0601_v1.md#statement) | Both hypotheses on the group, injectivity, the modular conclusions, uniqueness (2) and the finite assertions (4)–(6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0601_v1.md#argument) | Whole proof including ordered slot cycles, the lattice, the uniform denominator cost, both character selections, commutators (7) and the passage to the kernel. |
| [Finding](#finding) | [C600 simultaneous bounds](../../claims/Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test) | The auxiliary product, separated cosets and the common bound for mixed products as in [R548](Yin_R_A0548_v1.md#finding). |
| [Finding](#finding) | [C600 selection](../../claims/Yin_C_A0600_v1.md#selecting-characters-at-a-prescribed-precision) | Reverse assignment of precisions and the first detecting character, extended here to arbitrary finite maps with a common envelope. |
| [Finding](#finding) | [C597 zeros](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible valuations and the polynomial estimates (4) as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C597 proportions](../../claims/Yin_C_A0597_v1.md#decreasing-proportions-give-uniqueness) | Telescoping loss and the exceptional roots with the modified levels in C601. |
| [Finding](#finding) | [C597 support](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential count (7) for the normalized expression and its coset restrictions. |
| [Finding](#finding) | [C595 subgroup](../../claims/Yin_C_A0595_v1.md#the-locally-finite-subgroup) | Largest subgroup under the local finiteness hypothesis as in [R543](Yin_R_A0543_v1.md#finding). |
| [Finding](#finding) | [C595 finite tests](../../claims/Yin_C_A0595_v1.md#tests-at-finite-precision) | (1)–(2) with the full list of right cosets in C600. |
| [Finding](#finding) | [C594 obstruction](../../claims/Yin_C_A0594_v1.md#a-matrix-obstruction) | Nonabelian finite subgroup case of (1) used in C595 as in [R542](Yin_R_A0542_v1.md#finding). |
| [Finding](#finding) | [C587 evaluation](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Homomorphism, normalization, geometric expansion and division as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C587 border](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Rank excess from injectivity at the specified prime. |
| [Finding](#finding) | [C582 modular conditions](../../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) | Rationality from (1), the bordered test (3) and finite-support comparison (5) as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [C582 composite modulus](../../claims/Yin_C_A0582_v1.md#a-single-prime-and-a-composite-modulus) | Denominator argument and (12) with a lift for the entire modulus. |
| [Finding](#finding) | [C592 modular consequences](../../claims/Yin_C_A0592_v1.md#the-remaining-support-and-injectivity) | Final implication from injectivity under \(D(G)\) as in [R540](Yin_R_A0540_v1.md#finding). |
| [Finding](#finding) | [C592 rings](../../claims/Yin_C_A0592_v1.md#finite-character-values-and-division) | Monic presentations, level changes and uniformizer powers for C597. |
| [Finding](#finding) | [Hun74 extension](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, pp. 195–196, for extension into the divisible group of roots. |
| [Finding](#finding) | [Hun74 orbits](../../literature/pdf/Hun74.pdf#page=119) | II.5.1, p. 93, for the action on the centralizer quotient. |
| [Finding](#finding) | [Rob96 nilpotence](../../literature/pdf/Rob96.pdf#page=139) | 5.1.3, p. 122, matching the finite groups in (6) to the nilpotent case. |
| [Finding](#finding) | [Rob96 centralizer](../../literature/pdf/Rob96.pdf#page=146) | 5.2.3, p. 129, attribution of the centralizer equality proved directly in C601. |
| [Finding](#finding) | [FM78](../../literature/pdf/FM78.pdf#page=8) | Lemmas 2–3, equations (9)–(16), pp. 231–233, for the distribution of zeros and valuation estimates. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, sum trace and limits of the conditional result. |
