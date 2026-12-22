---
author: Yin
---

# Two abelian factors in arbitrary overgroups in C1298 v1

## Finding

At 2026-12-22T19:09 UTC I found the full [statement](../../claims/Yin_C_A1298_v1.md#statement) established by the [argument](../../claims/Yin_C_A1298_v1.md#argument) of the [open candidate](../../claims/Yin_C_A1298_v1.md#decision-initial) registered at 2026-12-22T19:05 UTC.
I reviewed it for Yin as a separate agent outside proof development.
I received the fixed candidate, review scope and necessary inputs without development dialogue, defenses or prior findings on this candidate.
I examined the proof and the relevant arguments of its dependencies before consulting the reviews of those dependencies at the uses below.
After reporting a slip in the source note I checked its correction at 19:06 UTC, which leaves all commutator calculations unchanged.
I also checked the added locator for the amalgam normal form.

The two covering conclusions hold uniformly in the overgroup, with the coefficient condition confined to part 2.
The additional circuit conclusion uses the extension of the marking.
This finding concerns a particular fixed lift and leaves the determinant questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

### The finite configuration and the line

Moving the three translates to the right conjugates the first subgroup by \(x\) and the second by \(xy\).
Containment of the identity then gives \(A'B'g=A'B'a^{-1}=A'(aB'a^{-1})\) as claimed.
In the resulting product \(AB\), multiplying \(x_i^{-1}x_j\) on the left by \(c_i^{-1}\) and on the right by \(b_j^{-1}\) gives \(d_i a_j\in AB\).
This works for all ordered pairs, including equal indices.

The two needed factorizations are of \((d_i a_s)^{-1}\) and \(d_r a_j\).
In the first conjugation one gets \([h,v_1u_1]=[h,v_1]\) since \(h,u_1\) commute.
In the second one gets \([u_2v_2,k]=[u_2,k]\) since \(v_2,k\) commute.
The other conjugation in each order uses the very same decompositions, because the first keeps \(h\) and the second keeps \(k\).
Equality of the two conjugates means that \(uv(vu)^{-1}\) centralizes \([h,k]\).
Expanding the product of the two conjugated mixed commutators in the proof leaves \(b_i^{-1}b_j\) in the middle, which can be interchanged inside \(B\).
Also \(a_i[a_j,b_i]a_i^{-1}=[a_j,a_i b_i]=[a_j,d_i^{-1}]\) by commutation within \(A\).
Thus all the \([x_i,x_j]\) commute, whereas the commutator of the two indicated commutators is a nonempty reduced word on disjoint pairs of generators.
This uses no global factorization of \(J\).

In block \(i\) the color vector has \(d^{i-1+\sum_{j>i}n_j}\) coordinates, hence at most \(n_i\) values.
The two equal vectors differ in their indexing strings on a nonempty interval, and later block choices only restrict the original contexts.
The induction line on the smaller alphabet therefore retains its color for the deleted letter by successive swaps, including the case of a one-letter smaller alphabet.
Fixing surplus coordinates proves the assertion at every larger length.
A line in \(E^n\) becomes exactly the diagonal copy of \(E\) on the variable positions after removing the fixed coordinates by translation.
Projection to any variable position witnesses the free embedding, and translation preserves form (3) in the full ambient group.

### The fixed lift and the trace

I checked [C607 (8)](../../claims/Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) with [R557](Yin_R_A0557_v1.md#finding) for the torsion-free finite presentation, central infinite cyclic subgroup and modular product.
Restriction of scalars gives \(b=8p^6\) and the full \(t\ge p^7/32000000\), so \(t>2b\) eventually without any block deletion.
Killing the starting direct product leaves the stable letters free, so \(g\notin Z\).

The commuting translates of the finite generating set of \(L\) give the restricted direct product by collecting each finite word by position and projecting to its coordinates.
The relations are enumerable, and projection to the shift forces every torsion element into the torsion-free base.
The amalgam embeds both vertex groups and preserves their identified central \(Z\).
Cyclic reduction and the unbounded reduced lengths of powers exclude torsion outside conjugates of the vertex groups.
The presentation is recursive on finitely many generators since the amalgamation needs just the identification of the two copies of \(s\).
This meets [C746 part 1](../../claims/Yin_C_A0746_v1.md#statement) with [R697](Yin_R_A0697_v1.md#finding) for the finitely presented torsion-free overgroup.
No extension of \(\varphi\) to that particular overgroup is needed.

For \(B=[I_b\ \ gI_b\ \ 0]\), the projection \(I-B^*B/2\) has off-diagonal terms orthogonal to the original row on \(hZ\) because \(hZg^{\pm1}\) misses \(hZ\).
Taking the inner product with the original row gives at least half the squared norm.
The kernel formula for the rescaled \(V_0\) converges in norm since \(BB^*=2I_b\), proving (5) uniformly as in [C1297](../../claims/Yin_C_A1297_v1.md#reserving-two-letters).
The coefficient \(p+1\) of the identity exceeds the remaining absolute sum \(\lvert D_0\rvert-1\).
Thus the inverse bound follows by the geometric series, and (6) converges absolutely and telescopes on both sides.
In particular \(VV^*\ge\|Q\|^{-2}V_0V_0^*\) in operator norm notation.

The two changes of the right factor preserve the modular product.
In [C642 (g)](../../claims/Yin_C_A0642_v1.md#raising-the-precision), checked with [R593](Yin_R_A0593_v1.md#finding), centrality of \(1-s\) in \(H\) suffices for telescoping.
For \(1\le i<a\) the binomial valuation is at least \(l-v_p(i)\ge a\), with no such terms for \(a=1\).
This yields (1) with integral remainder at every precision.

In \(J\) the left convolution operators from \(H\) act on copies indexed by right cosets \(Hj\), preserving the projection and group trace.
Polar decomposition gives kernel trace \(t-b\) since \(VV^*\) is invertible.
The stack kernel lies in \(P\), where (2) and the infinite cyclic shift exclude any nonzero kernel vector.
On this same subspace the stack norm is bounded by \(2p^{-a}\).
Projection onto the singular interval \([0,2p^{-a}]\) is injective there by strict inequality on the complementary spectral subspace, giving the dimension bound of [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
Zero has no mass and the upper endpoint is included.
These checks require neither centrality of \(s\) in \(J\) nor torsion-freeness of \(J\).

### Integrality, support and the two different coefficient hypotheses

The retraction to \(K\) is well defined since both maps kill \(Z\).
Quotienting by the central \(Z\) makes the amalgam the free product \((H_0/Z)*K\).
The identity \(VQ=V_0\) gives \(QP_0=PQP_0\), hence \(XQP_0=0\).
Right multiplication by \(P_0\) preserves the restrictions to left cosets \(hH_0\).
Within one such coset \(\rho(xw)=\rho(x)w\) fixes \(w\) for each row label \(x\).
If \(c\notin K\), multiplication by \(w'\) cannot remove the first \(H_0/Z\) syllable of \(c\).
Thus \(w\) must cancel exactly its initial \(K\) segment, possibly empty, and \(xwH_0\) is fixed for that pair.
There are only finitely many pairs.
Elsewhere every pair has \(c\in K\), so the difference of the two labels lies in \(Z\) by trivial intersection of the free factors.
Equation (5) then kills the whole row restriction.
Each exceptional coset has finitely many possible labels by the retraction.
For \(N=XQ\), the height recurrence \(N_k=X_k+pN_{k-1}D\) now starts below finite support and proves (7).

Restricting to \(H\) commutes with right multiplication by \(V\) or \(P\) since a label outside \(H\) stays outside under multiplication by \(H\).
Only after (7) is the finite geometric reduction modulo \(p^a\) in (8) justified.
At height \(n=a-1\) the independent positions distinguish all words, with each letter coefficient congruent to one modulo \(p\).
The translate by \(s^{p^l}\) is disjoint since \(Z\cap K=\{e\}\).
The diagonal coefficients are therefore \(p^n\) modulo \(p^{n+1}\), including the empty word for \(n=0\).
Since \(Y_aQ\) has strictly negative heights, division by \(p^a\) gives (9).

In (1) we have \(N=M_H V_0\), so every indicated word uses some label from row \(i\) of \(M_H\) and a label of \(V_0\).
No size estimate on coefficients enters.
In (2) each omitted coefficient of \(Q\) is paired at a given output label with at most one collected coefficient of \((T_H)_{ii}\).
A fixed nonempty finite truncation with tail smaller than \(1/(pB_0)\) therefore leaves a contributing label for every word by (9).
This uses only the bound on that diagonal in \(H\).
Restricting the integer components to zero and removing \(v^n\) gives \(E^n\) in each case.
Right translation of the original covering sets by the finitely many possible factors and then by \(v^{-n}\) multiplies the color count by at most the fixed truncation or support size.
The line thresholds are independent of \(J\) and the chosen cover.
The stated intersection condition forces both factors of a repeated product label to coincide, so a bounded number of such sums with bounded prefactors satisfies the collected coefficient hypothesis.

### The additional count and sources

A nonzero coefficient in (9) alone requires a diagonal label \(w(d)w^{-1}\).
In (6) each inverse suffix \(w^{-1}\) is a product of terms \(h v\) with \(h\in L\), so it affects only positions at least \(n\) after appending.
The individual labels thus supply all \(2^n\) binary prefixes with zero negative past even if coefficients cancel after applying \(\varphi\).

I checked [C1297's count](../../claims/Yin_C_A1297_v1.md#counting-with-a-blank-past) with [R1248](Yin_R_A1248_v1.md#finding) for the case where the map extends to \(J\).
Each cyclic power contributes at most two translates by the telescoping difference for either sign of nonzero shift, or one multiple for zero shift.
Together with the intervening labels this gives \(d=3r+1\).
Distinct first indices imply independence, so a negative tie fixes relative translation in at most \(d^4\) choices without increasing total dimension.
The at most \(d-1\) mergers with stops give at most \((2d^4)^d\) lists.
Then \((1+dn)^d\) restrictions and at most \(2^d\) binary vectors per restricted span by coordinate projection give precisely (3) of C1297 after multiplying by \(m\).
Unfolding \(h\) gates gives at most \(2^h\) paths and at most \(h\) cyclic factors per path, hence the claimed lower bound by taking logarithms for \(h\le a\), with \(h>a\) immediate.

I found no unresolved source issue for these uses.
I checked the [online lemma and parts (i) and (ii) of Sha24](https://ysharifi.wordpress.com/2024/07/05/itos-theorem/), including the two conjugation formulas and the opening typo whose literal expression simplifies to \(xyxy^{-2}\).
The proof uses the conventional commutator throughout.
The global theorem of Itô is background, and the [published abstract of Pol12](https://annals.math.princeton.edu/2012/175-3/p06) confirms the finite coloring statement for attribution.
I did not rely on the original proofs in Ito55, HJ63 or Pol12.
For the normal forms I checked [Diekert and Weiß, arXiv v3, pp. 21–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=22), particularly Proposition 3.3, Corollary 3.9, Example 3.11 and Remark 3.13(ii), with the two inclusions of \(Z\) and with trivial edge group after quotienting.
I also checked [Chiodo, arXiv v4, §2.1 and Theorem 2.2](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) for the recursive presentation and the embedding preserving torsion orders.
I accept those external inputs at statement and applicability level without a new audit of their general proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1298_v1.md#statement) | Full fixed construction, attainable equation, singular mass, both uniform overgroup conclusions, geometric sums and conditional count and gate bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1298_v1.md#argument) | Whole proof including the corrected source note, finite test, coloring, amalgam, projection, integrality, forced supports, both covers and marking. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#statement) | Full dimensions, central subgroup, stable letters and modular product. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#raising-the-precision) | Central telescoping and binomial valuation for the new lifts in \(H\). |
| [Finding](#finding) | [C1297](../../claims/Yin_C_A1297_v1.md#argument) | Single-coset projection estimate, spectral comparison, prefix count and circuit expansion. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Dimension inequality (4) at the included endpoint. |
| [Finding](#finding) | [C746](../../claims/Yin_C_A0746_v1.md#statement) | Finite presentation and torsion-freeness of an overgroup. |
| [Finding](#finding) | [Sha24](../literature/Sha24/readme.md#yin) | Method of the lemma and both parts of the theorem, with the two local decompositions checked directly. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=22) | Vertex injections and reduced words in the two amalgams. |
| [Finding](#finding) | [Chi14](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Recursive input and torsion orders in Theorem 2.2. |
