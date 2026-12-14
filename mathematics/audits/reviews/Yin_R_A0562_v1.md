---
author: Yin
---

# Independent review of coefficient recovery on solvable p-groups from one copy

## Finding

At 2026-12-14T13:50 UTC I independently reviewed for Yin the entire [C612 v1 candidate](../../claims/Yin_C_A0612_v1.md#decision-initial) of 2026-12-14T13:46 UTC.
Its unfiltered Git blob was `643042028aa49752466896c00ce275fa8c5dc3e4`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the cited sources before consulting supporting reviews and R508 as a format example.
I then checked the comparison with Robinson below.

**The argument proves (4), its sharpness for a fixed eventual count bound, (2) for every map (1), and injectivity and the bordered comparison at the given prime under separation.**
The precision in (4) is uniform in the finite group, its exponent and the coefficient bound on the generated algebra.
Only \(D(G)\) is assumed among the determinant bounds on powers.
The result leaves open injectivity from \(D(G)\) alone for arbitrary groups and the lower bounds of A0006.

### Precision and lattices

The character estimate in C601 (5) takes an arbitrary map on a finite index set and allows repeated values.
The bound on the denominators of the polynomial coefficients uses the given divergent envelope and the target precision.
At most \(N(l)\) characters are needed, with each detecting precision increased by the sum of all later denominator bounds.
For \(v(b_i)<\infty\), the equivalence \(\lfloor v(b_i)\rfloor<j\) if and only if \(v(b_i)<j\) at integer \(j\) preserves the counts exactly.
Using the original coefficient again adds a nonnegative valuation difference.
Zeros need no rounding.
This proves (5) with the same nonnegative \(D(l)\) for every input field level, including ramified levels and \(p=2\).
The characters and their coefficients may require a larger field.
In particular (6) gives \(k_d(a)\ge a+c\) by induction without requiring monotonicity of the costs.

For each fixed representation, the images of the bounded algebra applied to the coordinate lattice have a common lower bound on coordinate valuations since the group is finite.
Their \(O_n\)-span contains the coordinate lattice and is stable under every algebra element by multiplication.
Discreteness gives the claimed basis by projection and lifting, and changing to a basis adapted to a subspace gives both lattice bounds on the intersection.
No invariance of the lattice under a projection onto that subspace is needed.
Changing representatives and left translating the sum permute the coefficients up to central character units and preserve the stability hypothesis.
In particular left multiplication by the inverse of any chosen representative puts its coefficient at the identity.

For \(L=Z\), translation on \(H/Z\) by a nonidentity coset has no fixed point.
The trace on the induced representation is therefore \(p^{-k}[H:L]b_1\) for the scaled sum.
Its integrality gives \(v(b_1)\ge k-c\ge a\), including \(d=0\) and \(L=Z=\{1\}\).

### The character stabilizer

Quotienting by \(\ker\chi\) leaves \(H/Z\), \(L/Z\) and \(H/L\) unchanged up to the canonical isomorphisms.
The conjugation image on the new normal subgroup is a quotient of the original image, and each required representation lifts with the same matrices.
The last nonzero derived term of \(L/Z\) is characteristic there, so \(A\) is normal in \(H\) and \([A,A]\le Z\).

The relative maximality of \(B\) suffices.
Both \(A\) and \(B\) are normal in \(H\), so \(C_A(B)/B\) is invariant under the finite \(p\)-group acting by conjugation on \(L\).
If nontrivial, its cardinality is divisible by \(p\).
The identity coset is fixed, so the orbit congruence gives another fixed coset \(xB\).
Then \(x\) centralizes \(B\) and every conjugate of \(x\) lies in \(xB\), contradicting maximality via \(\langle B,x\rangle\le A\).

For any extension \(\lambda\), an element of \(I\cap A\) has all its commutators with \(B\) in \(Z\cap\ker\lambda=\{1\}\) by faithfulness after the quotient.
Thus \(I\cap A=B\).
The map \(gB\mapsto gA\) embeds \((I\cap L)/B\) in \(L/A\), reducing the derived length bound by one.
The kernel of \(\lambda\) is normal in \(I\), and \([I,B]\le\ker\lambda\) gives the new central subgroup.
The conjugation image on \((I\cap L)/\ker\lambda\) is a quotient of a subgroup of the old image.
The map \(g(I\cap L)\mapsto gL\) embeds the new index quotient in \(H/L\), preserving the bound \(c\).

### Restriction of the induced representation

For \(g_1,g_2\) acting in succession, the two factors in \(I\) multiply to \(w''^{-1}g_2g_1w\) with \(w''I=g_2g_1wI\).
This verifies the action and centrality gives the scalar \(\chi\) on every summand for \(Z\).
For \(v\in V\) and \(t\in B\) we have
\[
 \rho(t)\rho(r)v=\rho(r)\sigma(r^{-1}tr)v
                 =\lambda(r^{-1}tr)\rho(r)v .
\]
If the coordinate exponents of \(\psi_j\) are \(e_t\), then \(t_j=\prod_{t\in B}t^{e_t}\) realizes the character ratio in (8).
Indeed a homomorphism from a finite cyclic subgroup of \(\Gamma\) into \(\Gamma\) is a power map.
The filter can be fixed before choosing \(\sigma\), so all its scalar data occur at every sufficiently large level.

For \(l=k_{d-1}(f(a))\), (6) gives \(k-l\ge D(l)\).
The prefactor in (8) thus preserves \(\Lambda\), and the displayed scalar calculation proves the equality on \(V\).
For \(r\notin I\) the coefficient \(p^{-l}b_rW(u(r))\) is integral by (5), permitting subtraction on \(\Lambda\cap V\).
The remaining terms have \(W(u(r))=1\) and map \(V\) into itself.
Writing \(r=hs\) yields \(\sigma(hs)=\lambda(s)\sigma(h)\), so the remaining map is precisely \(p^{-l}\sigma(b')\) there.
The intersection is a full \(I\)-stable lattice, and every required representation of \(I/\ker\lambda\) lifts in this way.

The lists \(hs\) for distinct \(h\) are disjoint, and a sum in (7) of valuation below \(j\) needs an original summand below \(j\).
Hence the induction applies with the unchanged \(N\) and target \(f(a)\).
The representatives on \(B/Z\) and their coefficients can be fixed for every extension even though \(I\) varies.
The resulting sums for \(\lambda_0\psi\) each have valuation at least \(f(a)\).
Combining them with the second filter costs at most \(D(a)\), leaving valuation at least \(a\).
Every nonidentity term separately satisfies this same bound by (5), and the identity term is exactly \(b_1\).

### Sharpness and the radical

With a common starting precision \(j_0\), the count at \(j_0\) also bounds all earlier counts, so the divergent case admits one envelope at all precisions.
In the convergent case C606 gives one integer family on \(\Gamma^2\) with identity coefficient one and all Fourier values zero.
Its count sequence and \(N\) have a nondecreasing maximum agreeing eventually with \(N\).
For each \(k\) a finite subgroup containing the support modulo \(p^k\) exists by local finiteness.
Every character on this subgroup extends to \(\Gamma^2\), so the restricted Fourier sums have valuation at least \(k\) by the omitted tail.
Thus the scaled generator has integral character values and finite character inversion bounds the coefficients of the entire algebra with a denominator depending on the subgroup.
This is the case \(r=0\) of C606 (8), with \(H=L\) abelian and \(v(b_1)=0\).
The examples concern general coefficient families and give no kernel element of the rational evaluation.

For \(a_s=x_{ts}\) the translate is \(t^{-1}x\).
After normalization of the pivot, truncation through \(Z^{j-1}\) in C597 uses words of length at most \(j+1\), so (7) there gives an envelope satisfying (3) by harmonic comparison.
For a fixed map choose \(d,c\) and then \(k\ge k_d(a)\) before choosing \(F\).
The lift in C604 (1) may have zero coefficients on \(S\setminus F\).
For the identity quotient of \(F\), C604 (2) bounds the denominators of \(\mathcal A_S\cap\mathbb Q F\) by the order of \(F\).
Its \(\mathbb Z_p\)-span is a ring containing \(\mathbb Z_p F\), and the difference between the two scaled restrictions lies in \(\mathbb Z_p F\).
This proves boundedness with a possibly varying bound, sufficient for (4).

Summing on fibres preserves a lower valuation bound, and distinct fibres of valuation below \(j\) require distinct original terms below \(j\).
The conjugation action on \(H\cap P\) comes from that of the finite subgroup \(H=\alpha(F)\) on \(P\), and \(H/(H\cap P)\) embeds in \(Q\).
Applying (4) and restoring terms of valuation at least \(k\ge a\) gives (2) as \(a\) increases, including empty fibres.
All sums are unconditional because each reduction is finitely supported.

Finite products preserve local finiteness by projection.
The conjugation images lie in a product of finite \(p\)-groups and the quotient bounds add by divisibility of orders.
The product of the normal subgroups has derived length bounded by the maximum of the individual lengths.
For the examples one may use the solvable \(p\)-group images themselves as \(P\), or take \(P\) trivial in each finite target.
The trivial map also covers an empty list of labels to separate.
Isolation at precision \(1+v(x_t)\) then contradicts (2) for any nonzero coefficient.
For \(A\equiv I\bmod p\) and \(BC\not\equiv0\bmod p\), the completed value is nonzero, so injectivity gives a nonzero affiliated value.
Eliminating the invertible pivot gives rank \(n+\operatorname{rk}_G(BA^{-1}C)>n\) with the summed trace, as required in C582 (3).

### Sources and limits

I checked Hungerford II.5.1 and IV.3.9 and their proofs on the retained printed pages.
I accept IV.3.9 for extension since \(p\)-th roots exist in \(\Gamma\) and powers prime to \(p\) act bijectively.
Robinson 5.2.3 gives the related centralizer argument for a maximal normal abelian subgroup of a nilpotent group.
Here \(H\) need not be nilpotent and maximality is restricted to \(A\), so the proof above uses the orbit count on the actual quotient.

Restoring the original selectors and omitting later assessments in memory reproduced the reviewed candidate hashes of C582, C587, C597, C601, C602, C604 and C606.
I checked the interfaces below and used the existing findings for the unchanged underlying results without a new audit of all their source proofs.
I found no unresolved dependency for these uses.
I made no novelty judgment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0612_v1.md#decision-initial) | Open decision of 2026-12-14T13:46 UTC and its selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0612_v1.md#statement) | All hypotheses and conclusions (1)–(4), sharpness with an eventual bound, separation, the examples and the bordered comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0612_v1.md#argument) | Whole proof including (5)–(8), central characters, lattices, both precision costs, uniformity, sharpness and passage to the radical. |
| [Finding](#finding) | [C601](../../claims/Yin_C_A0601_v1.md#a-cost-independent-of-the-finite-group) | Uniform estimate (5) for arbitrary maps as in [R549](Yin_R_A0549_v1.md#finding), with rounding checked above. |
| [Finding](#finding) | [C597 valuations](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible cyclotomic valuations, discrete levels and unconditional sums as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C597 support](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential count (7) for a normalized expression and its restriction to a coset. |
| [Finding](#finding) | [Hun74 extension](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9, [pp. 195–196](../../literature/pdf/Hun74.pdf#page=221), extension into the divisible group of roots. |
| [Finding](#finding) | [Hun74 orbits](../../literature/pdf/Hun74.pdf#page=119) | II.5.1, p. 93, fixed points of the conjugation image on the centralizer quotient. |
| [Finding](#finding) | [Rob96](../../literature/pdf/Rob96.pdf#page=146) | Second edition, 5.2.3, p. 129 and [5.1.3](../../literature/pdf/Rob96.pdf#page=139), p. 122, for comparison with the nilpotent case. |
| [Finding](#finding) | [C606 family](../../claims/Yin_C_A0606_v1.md#statement) | Integer family on two Prüfer groups for each convergent sum as in [R556](Yin_R_A0556_v1.md#finding). |
| [Finding](#finding) | [C606 bounds](../../claims/Yin_C_A0606_v1.md#a-criterion-for-the-finite-tests) | The abelian implication from Fourier vanishing to the simultaneous bounds in (3), used with zero extra coordinates. |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Lift (1), order bound (2) and finite images (3) on the radical under the single determinant assumption as in [R553](Yin_R_A0553_v1.md#finding). |
| [Finding](#finding) | [C587 evaluation](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Inverses, normalization and well-defined homomorphism under the single determinant assumption as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C587 border](../../claims/Yin_C_A0587_v1.md#the-bordered-test-and-stable-finiteness) | Rank excess from injectivity at the specified prime. |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) | Exact bordered comparison (3) as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [C602](../../claims/Yin_C_A0602_v1.md#statement) | Comparison only with the hypothesis on all direct powers as in [R551](Yin_R_A0551_v1.md#finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention, original lower bounds and limits of this result. |
