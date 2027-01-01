---
author: Yin
---

# Counting acting elements and the entropy of stopped walks

## Finding

At 2027-01-01T23:04 UTC an isolated agent who had no role in the proof development independently checked the full statement and argument of C2978 v1.
The initial inputs were the fixed claim, the A0006 v2 contract and the cited mathematics at the scopes below.
No development discussion, assessment, defense or earlier review was used.
I find the argument valid, including the case of an action with a kernel and the separate possibility that \(P\) has a kernel.
The entropy lower bounds are conditional on (2).
This is a necessary condition on the product presentation and gives no decision on the two determinant questions in the contract.

### The spectral cut and the directed walk

If \(P\) is injective, finiteness and equality of support traces give full support on both sides for \(U,V\).
Their singular laws and those of their adjoints agree with that of \(P^{1/2}\) since \(UU^*,VV^*\) are trace-preserving translates of \(P\).
In C1327 (4) take the pairs \((U,V^*)\) and \((P^{1/2},P^{1/2})\).
At \(s=t/2\) the expression \(s(F_U(s)+F_{V^*}(s))\) equals \(t\,\tau\mathbf1_{[0,e^{-t})}(P)\).
This proves (5) with the stated closed cut, using only the product calculation of C2948 and the state trace.
A nonzero kernel gives \(p(t)\ge\tau(\mathbf1_{\{0\}}(P))>0\).

Traciality gives \(\tau(Q_t Z)=\tau(Q_t ZQ_t)\), so Cauchy–Schwarz applies in the indicated state to \(gU,gV\).
A zero successor expectation forces zero expectation at \(g\).
The cap preserves the lower inequality for \(F\) even there, and the positive part after subtracting \(M\) has precisely the strict support in the statement.
For finite \(L\), the difference \(f-Tf\) is supported on \(\Omega_t\cup\Omega_t a^{-1}\cup\Omega_t b^{-1}\), has sum zero and is bounded below by \(-(d+M)\).
Thus its positive part has mass at most \(3L(d+M)\), and \(0\le f\le t\) gives \(\langle f,f-Tf\rangle\le 3tL(d+M)\).
Expanding the squares using invariance of counting measure gives the factor \(4\) in (6) for the real \(f\) without any reversibility assumption.
A geodesic in the symmetric metric uses distinct undirected edges, each counted in at least one orientation.
For length at most \(ct/L\) the squared variation is at most \(12c(d+M)t^2=t^2/16\), leaving the endpoint value positive since \(t>2M\).
Every radius occurs in the infinite group, so (7) gives \(L\ge\lfloor ct/L\rfloor+1>ct/L\).
Infinite \(L\) already satisfies the claimed lower bound.

### Exit, volume and point evaluation

Under (2) eventual positivity of \(p\) gives finite \(L\), and the preceding estimate gives \(p(t)=O(t^{-1/2})\).
Normality and faithfulness now give injectivity, as required by C2344.
The two conventions for the spectral endpoint differ only at atoms, a countable set of parameters, so the integrated losses agree.

A finite reachable set closed under right multiplication by both generators is closed under their inverses by injectivity on that finite set.
It would contain the entire group.
Thus from every active state a positive word leaves the ball.
For fixed \(n\), taking the largest length among one such word per state gives a positive uniform exit probability in a bounded number of steps, hence a geometric bound on the number of such blocks needed.
The word length changes by at most one per step, so the exit is on \(S_n\) and \(m_n\ge n\).
Each vertex supplies its own representative for the successor rule in C2344 even when translates coincide.
Combining terminal matrices therefore leaves at most \(|S_n|\) masses.

For \(p(t)=O(t^{-\alpha})\), \(0<\alpha<1\), the integral bound holds down to zero by \(p\le1\).
At \(T=m_nd\) the shifted loss in C2344 (2) vanishes.
The remaining estimate gives
\[
  (m_nd)^\alpha\le C_\alpha\sum_i p_i^\alpha
                     \le C_\alpha |S_n|^{1-\alpha}.
\]
The constant is uniform in \(n\).
Summing over radii gives the exponent \(1/(1-\alpha)\) for balls.
At \(\alpha=1/2\), (7) then gives \(L^3\gtrsim t^2\), including radius zero by the bound in terms of \(n+1\).
Condition (2) yields the next exponent \(2/3\), hence cubic ball growth.

Right translations are isometries on \(\ell^2\), and a letter and its inverse have the same difference norm.
Telescoping therefore bounds the change for each word of length \(n\) by \(n\sqrt{\mathcal E}\).
Conditioning on the preceding product expresses the law of \(y_j\) as an average of left translates of the uniform ball law.
Its \(\ell^2\) norm is \(O(2^{-3j/2})\).
Pairing it with the change by the independent right factor \(x_{j+1}\) costs \(O(2^{-j/2}\sqrt{\mathcal E})\).
These costs sum, the initial change costs at most \(\sqrt{\mathcal E}\), and the expectations tend to zero by pairing the same laws with \(f\in\ell^2\).
Consequently \((t-M)^2\lesssim\mathcal E\lesssim tL\).
This gives \(L\gtrsim t\), while (5) gives \(p(t)\gtrsim 1/t\).
Bounding their product from above gives both reverse bounds.

### Entropy and source scope

Under (2) we have \(d\le K=\limsup_{t\to\infty}t p(t)<\infty\).
The open cut in C2344 is bounded above by the closed cut, so its (3) gives \(H\ge md/K\) for each rule with positive mean \(m\), with the same constant for all rules.
For zero mean the bound is trivial.
At depth \(n\) merging equal translates can only decrease the group entropy, which is subadditive because independent blocks multiply to the endpoint.
Its rate is therefore at least \(d/K\).
Zero rate forces failure of (2), and the two lower bounds in (3) exclude a zero upper limit whenever (2) holds.

C2977 supplies motivation concerning images of a point and imposes no extra hypotheses here.
The supplied C1327 and C2344 arguments support the uses above, including the bounded invertible determinant calculation in the [finite tracial adaptation of FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and the [bounded case of C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
I checked the interfaces of these inputs without re-auditing the original paper or certifying the upstream claims in full.
The positive point capacity estimate under cubic growth is a classical transience implication for the symmetric Cayley graph.
The dyadic argument proves the needed estimate directly.
I found no precise attribution for that classical implication in the supplied text, leaving a bibliographic check outside the fixed inputs and no gap in the local proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2978 v1 statement](../../claims/Yin_C_A2978_v1.md#statement) | All hypotheses and conclusions, including infinite counts, kernels and the conditional entropy assertions. |
| [Finding](#finding) | [C2978 v1 argument](../../claims/Yin_C_A2978_v1.md#argument) | Entire proof from the spectral bound through exit, growth, energy and entropy. |
| [Finding](#finding) | [C1327 v1 product laws](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Equations (4) and (5) for contractions with the same marginal singular laws. |
| [Finding](#finding) | [C2948 v1 product calculation](../../claims/Yin_C_A2948_v1.md#applying-the-two-product-laws) | Half-threshold substitution and normalization only. |
| [Finding](#finding) | [C2344 v1 stopping inequalities](../../claims/Yin_C_A2344_v1.md#the-walk-and-the-loss) | Equations (2) and (3), finite active states, absorption and merged terminal masses. |
| [Finding](#finding) | [C2977 v1 orbit statement](../../claims/Yin_C_A2977_v1.md#a-necessary-infinite-orbit-with-many-repetitions) | Context for the distinction between point images and acting elements. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only, with no Task completion finding. |
