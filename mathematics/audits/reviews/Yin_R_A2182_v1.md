---
author: Yin
---

# Independent review of the joint kernel tests and sharp norm distance

## Finding

At 2026-12-29T01:16 UTC an isolated agent for Yin reviewed the entire statement and argument of [C2217 v1 as proposed](../../claims/Yin_C_A2217_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its mathematical inputs without proposer discussion, defenses or prior findings.
The proof passes in all three rows, with the five fixed inputs used at the interfaces below.

### A single test in each failure case

In the positive direction C2213 gives scalar rational regular projections only of trace zero or one, so a nonzero common kernel forces \(e=Q=0\) and admits \(\delta_1\) with constant rate.
Under failure the original selected projection in C2213 is described on the shifted stream and independent factors even in the second support alternative.
The simultaneous embeddings preserve these operator identities, traces and commutation with \(t\).

The even columns are decidable, and the canonical first halt gives at most one odd column per row.
In the recursive presentation case a false positive oracle answer or noncanonical timing fails a finite check, while a false negative has an enumerable witness.
Thus the table on \(j,l+a\) has computably enumerable complement, as required by the two-list construction of C2213.
In the other cases C2197 (5) with third index zero uses a table decidable in \(Y\).
The powered letters for these tests are independent of the two streams.
The subsequent power of \(s^{-1}\) obtained by C2196 depends only on the original stream, so moving the vertical cylinders by conjugation preserves the required rational regular expression.
The product and free product constructions preserve the stated group hypotheses where used.
The original factor gives the lower word problem degree in the product cases, and finite lamp lists and normal forms give the upper bound.
In \(U\) the two-list marks trivial on the ordinary halting set give the lower bound through a fixed embedding, and enumerable relations give the upper bound.

In (3) the two series sum to less than four, so \(\tau(Q)\le 2^{-a}+\tau(V)\le 2^{1-a}\), with positive trace already from the even column on row zero.
The translates of each fixed cylinder exhaust the identity by independence on separated blocks.
Centralizer expectation averages that cylinder separately in each summand, with no disjointness requirement on the \(f_j\).
The two positive lower bounds for \(D\) therefore have supports joining to \(b_*Q_0\vee V\), which itself lies in the centralizer algebra and dominates \(e\).
On \(b_*(1-V)\) both spectral distributions retain the original contributions with the same strictly positive factor \(2^{-a}(1-\tau(V))\), sufficient for every stated divergence.
The single central entry construction uses the new rational regular projection with the same resolvent calculation, giving exactly \(Q=s(\mathbb E_J P_{ss})\).
The kernel here is that of the expected coordinate.

For the first two rows, a vector killed by a conjugated projection of trace \(u\) has at least a fraction \(u\) of each right coset's squared mass off its representative.
Reduced words make these masses disjoint between factors, proving the join assertion when the fractions sum to more than one.
The two applications succeed since \(2(1-\tau(V))>1\) and \(N2^{-a}>1\) for \(N>2^a\).
The untouched factors commute with the corresponding free letters, so the two joins and complement recover \(Q_0\) in the same regular closure.
Its overgroup is still allowed by C2213, in particular because the word problem degree was preserved in the second row.

### Rates and norms

For \(1<p\le2\) the coefficient bounds give \(\sum_g |(f_j)_g|^{p'}\le w_j^{p'-1}\), and at \(p=1\) the supremum bound suffices.
Thus (6) holds on every overgroup after a right translation, and the even columns alone force divergence for \(p<2\) by growth of \(2^{(2-p)l}/(l+1)^2\).
At \(p=2\) a rate and fixed translation length and positive lower bound for the translated coordinate force any odd column on row \(l\) to meet the enlarged ball off the identity.
In \(U\) one can enumerate membership in the union of **all** column subgroups before testing table selection.
The oracle \(0'\) decides membership and triviality, making the search for the unique column of a nonidentity member effective.
The product cases give the same bound directly.
Testing the bounded list with \(Y\) decides \(Y'\), nonuniformly for each vector as claimed.
A finite weighted sum bounded by \(M\) would yield a rate by finding a weight above \(M2^{2m}\).

Distinct column subgroups meet only at one, giving eventual trace equality on finite sums.
For amenable overgroups the affiliated graph in C158 v2 has full input support, hence dense Hilbert input range.
C1092 gives dense finite solutions of those same group-ring equations, so the finite inputs with finite output are dense.
Taking \(x\) among them gives eventual error at most \(\|z\|\|1-x\|_2\) for both the states and the trace on \(z-zx\).
Norm approximation extends the convergence, giving the majorant trace bound and uniqueness for projection majorants by faithfulness.

With \(\delta=1-\|X-Z\|>0\), the positive spectral projection of \(X\) belongs to the algebra by the spectral gap and meets \(1-Q\) trivially, giving \(\tau(r)>1/2\).
Compression of the anticommutator gives \(D_rW+WD_r\ge2\delta r\).
The integral converges in norm and gives \(W\ge\delta D_r^{-1}\) in the corner.
Thus \(\|QrQ\|=\|rQr\|<1/2\), incompatible with convergence of the states supported on \(Q\).
The scalar \(1/2\) attains the distance, also excluding regular membership for amenable overgroups.

On the amenable base, \(x^*(a-1)x\) has finite support for each of the dense graph inputs.
The direct product description permits successive choices of translated columns avoiding this support off the identity and avoiding each other.
Their projection product has positive trace and forces \(Qxg=xg\), so the trace factorization tests positivity of \(a-1\) on a dense subspace.
Adding the norm error to selfadjoint approximants preserves majorization and gives the order conclusion on the closure.

The cited project arguments supply the stated interfaces.
This review covers their use here, without reauditing the underlying results, external sources or attribution, and establishes no Task conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2217_v1.md#statement) | All three equivalences, joint exclusions, trace and order assertions and the central coordinate. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2217_v1.md#argument) | Whole proof, including both support alternatives and all overgroup and degree restrictions. |
| [Finding](#finding) | [C2213](../../claims/Yin_C_A2213_v1.md#decision-reviewed-centralizer-support) | Positive direction, selected streams, tables, embedding, overgroup exclusion, logarithms and central entry. |
| [Finding](#finding) | [C2196](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Conditional powers on independent marker streams. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Solvable array on a fixed slice and finite multiplication. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Affiliated graph equations and Hilbert coordinate support. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density for finite systems over an amenable group. |
