---
author: Yin
---
# Burton and Juschenko on two families of hyperlinear nonsofic groups

<a id="bj26-u001"></a>
## Kazhdan subgroups and central quotients

The [eight-page v1](readme.md#yin) was inspected on 15 December 2026 UTC for the constructions, statements and proof mechanisms below.
The external expansion, component-group and hyperlinearity theorems are used here at the scope reported by the authors.
The preliminary machine-assisted research and formalization discussed on pp. 7–8 have not been independently checked in this inspection.

### The two covers

In [§1, p. 2](../../../literature/pdf/BJ26.pdf#page=2) the blocks of \(K_0(A)\) over a commutative unital ring \(A\) have sizes \(1,3,3,1\).
The diagonal consists of \(1,B',B,1\) with **independent** \(B',B\in\operatorname{SL}_3(A)\).
All strictly upper off-diagonal blocks are arbitrary and the blocks below the diagonal are zero.
The embedding \(z(t)=I_8+tE_{18}\) is central.
For \(A=\mathbb Z[1/2]\), Theorem A gives nonsoficity of \(K=K_0(A)/z(\mathbb Z)\) and the authors cite Thom, Proposition 3.3, for hyperlinearity.
[Remark 2.3, p. 6](../../../literature/pdf/BJ26.pdf#page=6) gives both conclusions for \(K_\ell\) obtained by replacing \(2\) by any prime \(\ell\).
Reference [4] mentions an erratum on finite presentability.
No finite-presentation assertion is used here.

For \(V=\mathbb Q^{2n}\) with symplectic form \(\omega\), the Heisenberg law on \(H(V)=V\times\mathbb Q\) adds \(\omega(v,w)/2\) to the sum of the two scalar coordinates.
The linear symplectic action and left translations yield a faithful rational affine action of \(J_n=\operatorname{Sp}(V)\ltimes H(V)\) on \(V\oplus\mathbb Q\).
Thus the cover is rational linear by homogenization.
Write \(z_n(t)=(0,t)\) in \(H(V)\).
[Theorem C, p. 7](../../../literature/pdf/BJ26.pdf#page=7) gives hyperlinearity and nonsoficity of \(P_n=J_n/z_n(\mathbb Z)\) for \(n\ge5\).
For hyperlinearity the proof uses residue-field reduction on finitely generated subgroups of the cover followed by Thom, Remark 3.5, on the central quotient.
For nonsoficity the authors embed a finitely generated subgroup of \(K\) carrying the obstruction into \(P_5\), then include the symplectic summand in higher ranks.
The map on the upper unitriangular \(1,5,1\) blocks corrects the scalar entry \(s\) to \(s-u^{\mathsf T}v/2\), so the pulled-back kernel consists precisely of the integral corner translations.
Both rational covers have a central infinite cyclic kernel, the feature used in [C644](../../../claims/Yin_C_A0644_v1.md#statement).

### The action and the proof of nonsoficity

[Theorem B, p. 2](../../../literature/pdf/BJ26.pdf#page=2) assumes an infinite finitely generated Kazhdan subgroup \(\Gamma\) in a countable group \(P\).
Take \(a,b,c,j\in Z(\Gamma)\) with \(abc=j\) of order two and \(Y,D\in N_P(\Gamma)\).
Conjugation by \(Y\) must cycle \(a,b,c\) in that order and \(D\) must satisfy \(Da^2D^{-1}=a\), \(DbD^{-1}=b\).
Then \(P\) is nonsofic.
For the dyadic example [equation (1.2), p. 3](../../../literature/pdf/BJ26.pdf#page=3) supplies the seven-coordinate subgroup before quotienting.
Its image has central columns described by affine functions modulo integral constants.
The classes of \(x,y,1/2-x-y,1/2\) and the displayed cycle and dilation fulfill all the relations.
[C467](../../../claims/Yin_C_A0467_v1.md#the-group) uses this action with a different group.

[Lemmas 2.1–2.2, pp. 4–6](../../../literature/pdf/BJ26.pdf#page=4) recover finite groups for central words on expanding components of an alleged sofic approximation and injective pullbacks for almost matched components.
For a uniform vertex the valuations \(p,q,r\) of the orders of the recovered elements \(a,b,c\) at \(2\) therefore obey two constraints up to errors of probability tending to zero.
The cycle preserves the law and the dilation gives the pair \((\max(p-1,0),q)\) with the same limiting event probabilities as \((p,q)\).
Comparison at \(p<\max(q,1)\) makes \(p=\max(q,1)\) negligible, as are its two cyclic analogues.
On the retained components the maximum of \(p,q,r,1\) occurs at least twice by the commuting product relation, so one of these events must occur.
The prime variant uses the \(\ell\)-valuation, \(j\) of order \(\ell\) and \(Da^\ell D^{-1}=a\).
