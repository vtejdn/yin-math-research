---
author: Yin
---

# Independent review of the universal column and its completion

## Finding

At 2026-12-24T14:26 UTC I verified the full statement and argument of [C1684 v1 through its initial decision](../../claims/Yin_C_A1684_v1.md#decision-initial).
The proof establishes both conclusions for arbitrary discrete groups.
I found no mathematical gap.

I reviewed the proposal for Yin as an isolated agent with no role in its development.
I first read the fixed submission and checked its mathematical steps, then checked the invoked free projection estimate and its reduced word argument, including the corresponding passage of [R1295](Yin_R_A1295_v1.md#free-projections-and-affiliated-order).
I had no proposer discussion, defense or earlier review of this submission.
The scope is the individual claim, including the two source comparisons below.

### The fixed choice and freeness

Before each rotation the previous entries have Fourier support in the subgroup generated so far.
Multiplication on one side by the fresh generator or its inverse kills the two cross traces, and conjugation preserves the diagonal traces.
The weight \(1/(k-r)\) adds exactly \((y-x)/k\) to the untouched coordinate and leaves trace \(x+(k-r-1)(y-x)/k\) on the last coordinate.
Thus each prefix is equalized even when \(x=y\).
The rotations and all \(m(m-1)/2+m\) letters are independent of \(G,E,\beta\).

In the cyclic expansion a nonzero scalar part of \(a_{ij}\) joins \(u_i^{-1}\) to \(u_j\) with \(i\ne j\).
Inside each intervening pair the indices differ as well, so even the all-scalar case gives a nonempty reduced word.
With centered entries remaining, the previous subgroup alternates with nontrivial words on the fresh generators.
Trace zero extends one entry at a time since \(\lvert\tau(AxB)\rvert\le\|BA\|_2\|x\|_2\) for the other fixed factors.
For a projection of trace \(t\), its centered element \(a\) satisfies \(a^2=(1-2t)a+t(1-t)I\).
Cycling an odd word and using this identity reduces to even words and shorter odd words.
Conjugating back gives freeness of \(Q\) from each prescribed \(E\) separately.

For \(E,I-Q\) the sum of probabilities is \(s=1+(\operatorname{Tr}E-1)/m\).
In C1342 (6) orthogonality of the initial-letter spaces bounds the squared error by \(1-b\), giving the lower norm bound \(\sqrt{s-b}-\sqrt{1-b}\ge\sqrt{s}-1\) for \(0\le b\le1\).
The normalized matrix trace is faithful, and \(s\ge1+\beta/m\).
Compression removes \(I-Q\) exactly and gives (1) even when \(\operatorname{Tr}E=1+\beta\) or \(E=I\).

### The two inverse square roots

The spectral cutoff gives \(h^j\ge\sigma^j E\) for \(j=1,2\), including \(\sigma=1\).
Since \(0<c<1\), the lower bound on \(B\) dominates \(d=\sigma^2 c^2\).
The inverse \(B^{1/2}(v^*hv)^{-1}\) of \(v^*z\) has norm at most \(d^{-1/2}\), giving both overlap bounds by taking the two orders of the product with the adjoint.
Consequently \((Q-q)^2=Q(I-q)Q+(I-Q)q(I-Q)\le(1-d)I\).
Direct multiplication gives \(C^*C=CC^*=I-(Q-q)^2\).
The resulting polar unitary sends the range of \(Q\) onto that of \(q\), which lies in the support of \(h\) because \(z=hvB^{-1/2}\).
The first column need only have that range.
Real polynomial approximation on \([d,1]\) keeps both inverse square roots in the stated real algebra when the input is real.

### Source scope

The [DHR97 abstract](https://arxiv.org/abs/funct-an/9608001v2) concerns stable rank one and supplies no step of this proof.
The last polar unitary is Kato's formula for nearby projections, as recorded in [Barry Simon, Sim17, arXiv v2, pp. 1–2, (1), (2) and (4)](https://arxiv.org/pdf/1703.05437v2#page=2).
The pair in that formula is \((Q,q)\) here and the bound above gives \(\|Q-q\|<1\).
This identifies the formula for attribution, absent from the initial submission.
Simon's discussion assumes separability, whereas the direct calculation in C1684 works without it.
Neither external proof is used or audited.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1684 v1 statement](../../claims/Yin_C_A1684_v1.md#statement) | Universal real group ring unitary, uniform compression, spectral support, both lower bounds and real form. |
| [Finding](#finding) | [C1684 v1 argument](../../claims/Yin_C_A1684_v1.md#argument) | Whole proof from fixed trace averaging through scalar freeness and quantitative polar completion. |
| [Finding](#finding) | [C1342 v1 decision](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | The selected lower bound (6) for the two projections with the normalized trace. |
| [Finding](#finding) | [C1342 v1 estimate](../../claims/Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) | Initial-letter compressions, norm estimate and endpoints for (6). |
| [Finding](#finding) | [C1330 v1 reduced words](../../claims/Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) | Orthogonality of centered alternating words used in (6). |
