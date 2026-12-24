---
author: Yin
---
# The full logarithm under a change of basis by an arbitrary affiliated unit

Two operators with integrable positive logarithm may be similar through an operator whose own logarithm has neither part integrable.
The full logarithms of the two operators still agree, including at a divergent negative integral.
As a consequence an affiliated intertwiner can only use the common part of their Brown measures.

I obtained the result on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) in [S49](../strategies/Yin_S_A0049.md#route).
It allows arbitrary changes of metric in testing a logarithmic obstruction on an upper triangular extension.
Compare the [bounded case of C869](Yin_C_A0869_v1.md#intertwiners-and-corners).
The argument here uses two regularizations of the change of basis.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\) its affiliated algebra and \(L=\{X\in U:\tau\log^+|X|<\infty\}\).
Use \(\log^+0=0\) and \(\ell(X)=\tau\log|X|\), including zero in this last integral.
Let \(\mu_X\) be the Brown probability of \(X\in L\).
For \(X,Y\in L\) and a unit \(S\in U\) with \(SX=YS\),
\[
                  \ell(X-zI)=\ell(Y-zI)\quad(z\in\mathbb C),
                  \qquad \mu_X=\mu_Y .                               \tag{1}
\]
There is no assumption on either logarithmic tail of \(S\).

More generally use any finite matrix algebra over \(M\), with summed traces and Brown measures multiplied by the total trace of the respective corner.
Suppose \(X,Y\) belong to the logarithmic rings of two corners and \(D\) is a rectangular affiliated intertwiner, \(DX=YD\).
The Brown measure of the compression of \(X\) to the initial support of \(D\) equals that of the compression of \(Y\) to the final support.
It is dominated by both original Brown measures and has mass \(\operatorname{rk}D\), the trace of either support.
In particular mutual singularity forces \(D=0\).

## Argument

### Truncating the positive logarithm

We use the [logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Brown formula with invariant corners](../audits/literature/HS07/Yin_U002.md#hs07-u002).
Recall the following details of convergence in measure in a finite algebra.
An error tending to zero can be split into a norm-small part and a part of small rank with both bounds tending to zero, by spectral truncation.
Conversely such splittings give convergence, since on the kernel of the small-rank term only the norm bound is needed.
Products are continuous for this convergence.
Indeed truncate the two fixed limits at a large norm with arbitrarily small discarded ranks and expand using the two error splittings.
Every term with a discarded factor has at most its rank, and the remaining errors tend to zero in norm.
Bounded strong convergence gives convergence in measure by normality and the trace square norm.

Write \(F_Z(t)=\tau 1_{(t,\infty)}(|Z|)\).
An error of norm at most \(\delta\) and a further error of rank at most \(\eta\) give
\[
           F_{Z+\mathrm{errors}}(t+\delta)\le F_Z(t)+\eta .
\]
Indeed on the intersection of the low singular subspace and the kernel of the rank error the bound is \(t+\delta\).
A higher singular projection of larger trace than the complementary dimension would intersect this subspace.
Thus convergence in measure implies weak convergence of singular laws by applying the estimate in both directions.
For a family \(Z_j\to Z\) in measure with \(\log^+|Z_j|\) uniformly integrable,
\[
                     \limsup_j\ell(Z_j)\le\ell(Z).                     \tag{2}
\]
To see this first clip the logarithm below at a finite level.
Its integral then converges by upper tail control and bounded continuous truncation.
Let the lower level decrease to \(-\infty\).
In particular this works if all \(F_{Z_j}(t)\), for \(t\ge1\), are bounded by a fixed finite sum of constant multiples of \(F_B(t/c)\) for \(c>0\) and fixed \(B\in L\), by integration in \(\log t\).

### Two changes of metric

By polar decomposition and unitary conjugation of \(Y\) we may assume \(S>0\) with zero kernel.
For \(\varepsilon>0\) put \(P=(S^2+\varepsilon I)^{1/2}\) and \(Z=PXP^{-1}\).
In \(U\) we have
\[
           Z^*Z=C Y^*Y C+D X^*X D,\qquad
              C=SP^{-1},\quad D=\sqrt{\varepsilon}\,P^{-1}.            \tag{3}
\]
Indeed \(X^* S^2 X= S Y^*Y S\).
Both \(C,D\) are contractions.
Removing the parts of \(Y\) and \(X\) above singular value \(t\), and intersecting the kernels of the removed parts after right multiplication by \(C,D\) respectively, gives
\[
                    F_Z(\sqrt{2}\,t)\le F_Y(t)+F_X(t).
\]
Here (3) compares \(Z\) to the column with entries \(YC,XD\), by equality of their Grams, so the estimate also applies to unbounded entries.

Repeat the construction on \(X^*\) with intertwiner \(P^{-1}\) and target \(Z^*\).
This time the regularized intertwiner is \(Q=(P^{-2}+\varepsilon I)^{1/2}\).
Both \(Q\) and \(Q^{-1}\) are bounded.
On taking adjoints the result is
\[
                      W_\varepsilon=Q^{-1}XQ,\qquad
             F_{W_\varepsilon}(2t)\le F_Y(t)+2F_X(t).
\]
We used that the singular laws are unchanged by taking adjoints.
By spectral calculus \(Q\to S^{-1}\) and \(Q^{-1}\to S\) in measure as \(\varepsilon\downarrow0\).
Thus \(W_\varepsilon\to Y\) in measure and (2) gives
\[
                   \ell(X)=\limsup_{\varepsilon\downarrow0}
                                  \ell(W_\varepsilon)\le\ell(Y)
\]
by multiplicativity for the bounded changes of basis.
Reverse the roles using \(S^{-1}\) for the other inequality.
The same proof with any scalar shift gives (1) by uniqueness of the Brown probability.

### Rectangular intertwiners

Write \(p,q\) for the initial and final projections of \(D\) and use relative complements in their original corners.
The kernel \(1-p\) is invariant under \(X\), and \(q\) is invariant under \(Y\).
Indeed \(DX(1-p)=0\) and \(YD=DX\) give the two identities on multiplying by the affiliated inverse between the supports.
Hence \(D\) intertwines \(pXp\) and \(qYq\) as an isomorphism between their affiliated modules.
The partial isometry in its polar decomposition identifies the corners preserving their traces.
Apply (1) there with normalized traces and then restore their common mass.
The two invariant-corner decompositions dominate this common measure by \(\mu_X,\mu_Y\), respectively.
For zero supports take the zero measure.

## Current assessment

[Selected decision](#decision-reviewed-affiliated-similarity)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:46 |
| status | open |
| reason | The clipping inequalities, limiting argument and corner application await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full logarithm and Brown invariance under arbitrary affiliated similarity, with an overlap bound for rectangular intertwiners. |
| argument | [Argument](#argument) | Regularize a positive change of metric and its inverse in sequence, control upper tails and pass to support corners. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and ordinary multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by the logarithmic potential and Brown additivity for invariant corners. |

### Decision reviewed-affiliated-similarity

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:49 |
| status | proved |
| reason | I accept the proof. Regularizing the two metrics successively gives a uniform integrable upper logarithmic tail. Applying upper semicontinuity in both directions also covers a divergent negative logarithm. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full logarithm and Brown invariance under arbitrary affiliated similarity, with an overlap bound for rectangular intertwiners. |
| argument | [Argument](#argument) | Regularize a positive change of metric and its inverse in sequence, control upper tails and pass to support corners. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and ordinary multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by the logarithmic potential and Brown additivity for invariant corners. |
| review | [R1463](../audits/reviews/Yin_R_A1463_v1.md#finding) | Independent inspection of both regularizations, convergence, all scalar shifts, the rectangular corner argument and the invoked HS07 interfaces. |
