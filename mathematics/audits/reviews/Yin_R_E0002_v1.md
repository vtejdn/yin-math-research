---
author: Yin
---

# Independent review of the integral row construction and its coefficient bounds

## Finding

At 2026-12-29T10:58 UTC I found the full argument valid for the stated hypotheses and all products (1) of nonzero fields (2).
I reviewed the initial statement and proof of Yin_C_E0002_v1 at Git blob `a3098f4c284dacc3ec64fa114a27d3c249df52be` as an isolated agent with no role in developing the proof.
This was my sole mathematical input, with no proposer discussion or prior findings supplied.

The regular representation on each right coset preserves the old action, and the identity coset gives the old trace.
The last diagonal entry of \(I-L^*P^{-1}L\) gives \(0\le D\le1\).
Multiplication by \(P+cTT^*\) verifies the solution formula for all \(c\ge0\), including zero.
The two products on the abelian factor have equal modulus between \(1\) and \(3^s\).
Consequently the nontrivial block of the padded Gram matrix before scaling and unitary conjugation is \(A_0 P A_0^*\), with bounds \(\lambda\) and \(9^s K\).
Its inverse gives (5) since \(A_0^{-1}B_0 E=E V^*\), and hence gives \(D'=VDV^*\) with the same spectral law.
The padding and invertible factors preserve injectivity.
Choosing \(l\) to be a power of four makes the Walsh entries rational, so common denominators suffice for a fixed integral template and the stated scaled row bounds.
The constant column assumption concerns the input \(E\).
The output \(E'\) can have nonconstant group ring entries.

Testing a coefficient against a unit vector and using polar decomposition gives the atom cap, with \(\alpha_X\le1\) by trace Cauchy–Schwarz.
Faithfulness gives \(m>0\) for each finite product under consideration.
Zero fields, in particular both column types when \(E=0\), require no normalization.
The absolutely summable auxiliary series act continuously in trace square norm, so the coefficient computations apply to bounded Borel fields without any finite support assumption on them.
For \(g\ne e\) reduced words distinguish both auxiliary group elements even when either is the identity.
For \(g=e\) the scalar term stays at the identity, while the solution column uses \(A_0^{-*}V^*=B_0^{-*}\) with the same squared norm \(3^{-s}\) as \(A_0^{-*}\).
The residual uses disjoint words \(g v^{-1}\) for all \(g\in G\) and \(v\in H\).
In both columns the first Walsh column adds a uniform free letter without cancellation, so \(d=0\).
The inverse norm bound for \(A_0^{-*}\) gives \(\alpha_Z\le9^s\alpha_X\), and the residual cap is unchanged.
The disjoint initial word subspaces in the scalar estimate and the disjoint cancellation inputs and noncancelling outputs in the column estimate give regular norm factors \(2(9/16)^{s/2}\) and \(2/\sqrt l\), respectively.

Deleting \(N\) atoms from one auxiliary coordinate leaves at least \((3/4)4^{-N}\), even using only the positive tail for \(V\).
For \(d<1\), the largest conditional fiber weight in the scalar case is at most \(2\|\rho\|_\infty\alpha_X\) by splitting at \(\alpha_X=1/2\) and using \(d\le\alpha_X\).
For either column it is at most \(9^s\alpha_X/l\).
Thus the mean deletion count is at most \(\alpha_X b/32\) and convexity gives (6).
For \(d=1\) the off-site mass vanishes.
Choosing \(\eta=(\epsilon/4)^2\), then \(s\) and then \(l\), meets all the bounds independently of the fields and product order.

Translations and inversion preserve the regular norm of these real weights.
At coincident sites the two-factor Cauchy–Schwarz inequality gives \(\prod_i\sqrt{1-d_i}\le1-d\).
For two factors the same inequality on nonnegative kernel pairings bounds the regular norm of their geometric mean.
At distinct sites the partition at the first site costs at most \(2\sqrt\eta\) in regular norm.
With at least three factors the off-site supremum and two square norms give the stronger mass bounds used in (7).
For two factors (8) suffices with the smaller cap when \(m\le1/2\), and with the smaller distinguished mass at a common site otherwise.
At different sites with \(m>1/2\), either \(d_1\le1/2\) allows (8) or the entire mass is at most \(\sqrt\eta+1/\sqrt2<15/16\).
These estimates give (3) and (7), including the repeated unshifted field.

For (4), inversion identifies the rectangular kernel with left convolution, giving the square root of the size ratio after normalization.
The cases \(b=1\) and \(m=1\) follow from the atom and mass bounds.
For \(mb\le32\) and \(m\le1/2\), the margin over \(m\) is at least \(\min(1,mb)/16\), sufficient since \(32\epsilon<1/16\).
The other cases using the one-sided interval bound have \(mb\ge1\) and either \(b<64\) or \(b\le2a\).
Then \(\sqrt{b/a}\le8\) and \(d+8\epsilon(1-d)\le m+(1-m)/8\).
For \(mb>32\) and \(b>2a\) there are at least \(\lfloor(b-a)/2\rfloor\ge b/6\) points on each side.
The geometric deficit is therefore bounded by \((1-m)e^{-mb/3}\), which fits (7) since \(32(1/3-\log(4)/16)>\log(16)\) and \(d\le m\).
Applying (7) to each translate of \(B\) imposes no upper bound on the size ratio.

I found no unresolved substantive source dependency in this direct argument.
This review covers the stated construction and estimates only, with no assessment of novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_E0002_v1.md#statement) | All input hypotheses, integral output, spectral law and simultaneous bounds (3) and (4) for products (1) from (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_E0002_v1.md#argument) | Entire proof from the row change through (5), the single-field and mixed estimates (6)–(8) and the rectangle comparison at all sizes. |
