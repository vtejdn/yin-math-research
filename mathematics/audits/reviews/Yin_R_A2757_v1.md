---
author: Yin
---
# Independent review of the common word and the logarithmic loss on the intersection

## Finding

At 2026-12-31T16:27 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the entire [statement](../../claims/Yin_C_A2771_v1.md#statement) and [argument](../../claims/Yin_C_A2771_v1.md#argument) of C2771 v1.
The agent received the fixed mathematical texts and the interface questions before forming this finding, with no development discussion, author defense or prior verdict on this proof.
The argument establishes the stated conclusions, including one choice of \(w\) for the prescribed finite list and all continuations.

### A single choice despite coset mergers

The automorphism carries \(\mathcal I(P)\) onto \(\mathcal I(vP)\) by unitary conjugation of the affiliated products.
The inclusion from [C2770 (2)](../../claims/Yin_C_A2770_v1.md#rows-relative-to-a-positive-matrix) therefore iterates on generators, and \(P\) belongs to its own module.
The identity in the monoid gives \(D\le H\), and closure under composition gives \(uD\le D\).
Every subgroup \(K\le H\) with \(uK\le K\) for all \(u\) lies in \(D\).
The [splitting test](../../claims/Yin_C_A2770_v1.md#two-subgroup-tests) includes the least splitting subgroup and applies to \(H=\langle\operatorname{supp}P\rangle\) because then \(E_HP=P\).

Each cut partitions a finite support within each row, and an automorphism preserves distinct labels.
Keeping the pieces separate makes their total count nondecreasing and bounded even when different pieces reach the same coset.
At a maximum, each pair \(a,b\) of current labels in a piece satisfies \(v(a^{-1}b)\in H\) for every \(v\), since a single violation gives a further split.
Thus the piece lies in \(aD\), and its image under any \(u\) lies in \(u(a)D\).
Adding the pieces in each occupied coset recovers the actual row parts in the module.
Their partitions can only coarsen, including after marking the identity in each row.
The minimum of the total class count over continuations is attained and precludes even one subsequent merger in any row.
The class through the fixed marker therefore selects exactly the same original labels for every \(u\) in (2).
The choice precedes the choice of \(\mathcal F\), and restriction and relabeling preserve the claimed coefficient bounds for \(Y\).

### Spectral estimates

Compression to the subgroup preserves strict positivity of the quadratic form on nonzero vectors.
Decomposition into right cosets then preserves injectivity and the regular spectral law on extending back to \(G\).
The nonempty sums remain positive injective, and the injective matrix test of C2770 forces divergence since their rows lie in the proper module.

For (3) take a common exponent \(\eta=2a>0\) as in [C2770](../../claims/Yin_C_A2770_v1.md#logarithmic-costs-and-powers).
With \(C=Z_{\mathcal F}P^{-\eta}\), \(Q=\mathbf1_{(0,e^{-t}]}(P)\) and \(R=\mathbf1_{(e^{at},\infty)}(|C|)\), we have \(at\,\mathrm t R\le\mathrm t(R\log^+|C|)\to0\).
The kernel of \(RP^\eta Q\) within \(Q\) has trace at least \(\mathrm t Q-\mathrm t R\) by polar decomposition.
On this kernel \(P^\eta\) maps into \(I-R\) with norm at most \(e^{-\eta t}\).
Its range lies in the domain of \(P^{-\eta}\), so the closed product gives \(CP^\eta=Z_{\mathcal F}\) there with norm at most \(e^{-at}\).
The kernel has zero intersection with the spectral space strictly above \(e^{-at}\) for \(Z_{\mathcal F}\), giving (3) even at atoms.

In the finite square algebra the polar isometry of \(A\) is unitary.
Both orders of the Gram product in (4) give \(X^2\le q^2c\,\alpha X\) and \(X^2\le q^2c\,\beta X\), respectively.
This yields the bounded generator products on the dense range of \(P^{1/2}\).
The four contractions used in [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) are injective, with individual singular law that of \(P^{1/2}\) and products \(P/q,P\).
At \(t/2\) each normalized strict tail equals \(\mathrm t\mathbf1_{(0,e^{-t})}(P)/k\), so the lower bound is \(k\log q\) for \(\liminf t p_P(t)\).
This implies divergence and gives \(\liminf t p_{B_{\mathcal F}}(t)\ge a k\log q\) by (3) at \((t+\log c)/a\).

### The order bound and the scope of the result

Take \(H=\langle\operatorname{supp}P\rangle\) and concatenate the chosen word for \(w\) with any continuation in order of application.
For \(r=v_n\cdots v_1=u w\), membership of a final label in \(J_r\) tests membership in \(H\) initially and after each \(v_i\cdots v_1\).
Each row of \(P\) contains the identity by positivity of the identity coefficient matrix on nonzero numerical vectors.
A surviving label stayed with that identity at all cuts up to the maximum, so its final image lies in \(D\), including for an empty maximizing word.
This proves \(E_{J_r}E_D(rP)=T_r\) without assuming that every final \(D\)-label survived the cuts.

Deleting \(v_1\) gives \(J_r=J_{r'}\cap rH\), with \(rP\) supported in \(rH\).
The compression square inequality and the generator bound transported by \(r'\) yield \(T_r^2\le q^2 T_{r'}\).
Monotonicity of the positive square root gives the factor \(q^{2(1-2^{-n})}\le q^2\) and power \(2^{-n}\), starting from \(T_1=P\).
By [C2075 (2)](../../claims/Yin_C_A2075_v1.md#a-subgroup-determined-by-a-positive-form), stacking the untranslated \(D\)-coset parts of \((rA)^*/\sqrt c\) gives a Gram factor for \(E_D(rP)\) still using only \(s\) labels.
The same estimate at \(J_r\) therefore costs at most \(s\), proving (6).
For finite orders the monoid is a group and preserves the module in both directions.
All translates split, and finitely many subgroup tests isolate any specified coset part of a finite row even for an arbitrary intersection.
This justifies \(w=1\) in (2) and (5).

The cited project inputs supply the required interfaces.
The review checked their applicability, without recertifying their full dependency chains or auditing external sources.
[C2769](../../claims/Yin_C_A2769_v1.md#statement) supplies context only.
For integral \(A\) the single restricted Gram would refute both bounds of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) in the class containing \(D\).
Even over complex coefficients a trivial \(D\) is impossible because the injective numerical restriction would have finite logarithmic integral.
The claim supplies no such example and makes no Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2771_v1.md#statement) | All hypotheses and conclusions, including the common word, finite lists, finite sums and the scaled Gram specialization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2771_v1.md#argument) | Entire proof and the module, coset, spectral and order interfaces identified above. |
