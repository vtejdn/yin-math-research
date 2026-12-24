---
author: Yin
---
# Invariance of both power growth subspaces for finite von Neumann algebras

Both growth tests of Dykema, Sukochev and Zanin give invariant subspaces for every operator affiliated to a finite von Neumann algebra.
In particular the finite case of their [Question A.10](../audits/literature/DSZ17/Yin_U001.md#powers-on-the-hilbert-space) has an affirmative answer without any logarithm assumption.
Even unbounded affiliated intertwiners respect the two subspaces in the affiliated algebra.
When the positive logarithm is integrable, the subspaces identify the Brown projections for the closed disk and the closed exterior, including both copies of the boundary.

I obtained these results for Yin on 23 December 2026 UTC while studying changes of basis for upper triangular extensions in [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They concern the two growth tests and do not assume an implication from hyperinvariance to invariance for arbitrary subspaces.

## Statement

Let \(T\) be a closed densely defined operator on a Hilbert space \(\mathcal H\) affiliated to a finite von Neumann algebra \(M\).
Write \(T_n\) for the \(n\)-th power in the affiliated algebra, with \(T_0=I\).
Write \(T^{(n)}\) for ordinary iteration, with the domain on which every one of the \(n\) successive operations can be performed.
For \(r>0\) define the following subspaces by existence of sequences from \(\operatorname{dom}T^{(n)}\).
\[
\begin{aligned}
 \xi\in E(T,r)&\iff
    \xi_n\longrightarrow\xi,\qquad
       \limsup_n\|T^{(n)}\xi_n\|^{1/n}\le r
                         \quad\text{for some }(\xi_n),\\
 \eta\in F(T,r)&\iff
    T^{(n)}\eta_n\longrightarrow\eta,\qquad
       \limsup_n\|\eta_n\|^{1/n}\le 1/r
                         \quad\text{for some }(\eta_n).
\end{aligned}                                                        \tag{1}
\]
The vector limits use the norm.
Both subspaces are closed and invariant under every bounded operator permuting with \(T\), meaning that it preserves the domain and commutes with \(T\) there.
Their orthogonal projections \(e_T(r),f_T(r)\) lie in \(W^*(T)\).
Each subspace meets \(\operatorname{dom}T\) densely and \(T\) maps that intersection into the subspace.

If \(D T=S D\) in the affiliated algebra, allowing rectangular intertwiners between corners of a finite von Neumann algebra, then for either family \(p=e,f\)
\[
                     D p_T(r)=p_S(r)D p_T(r).                       \tag{2}
\]
No logarithmic condition is needed in (1) or (2).

Now suppose \(M\) has a faithful normal tracial state \(\tau\) and \(\tau\log^+|T|<\infty\).
For the Brown projections of [C1505](Yin_C_A1505_v1.md#statement) one has
\[
             e_T(r)=P_T(\{|z|\le r\}),\qquad
             f_T(r)=P_T(\{|z|\ge r\}).                              \tag{3}
\]
All \(P_T(B)\mathcal H\) for Borel \(B\) are invariant under \(T\) in the above domain sense and under every bounded operator permuting with \(T\).
The positive roots \(|T_n|^{1/n}\) converge in measure and in the strong resolvent sense to the positive affiliated operator with spectral family
\[
                        [0,t]\longmapsto P_T(\{|z|\le t\})
                  \qquad(t\ge0).                                     \tag{4}
\]

## Argument

### Cores and spectral tests

First assume \(M\) has a faithful normal tracial state \(\tau\), with no integrability assumption on \(T\).
Use the [finite affiliated algebra](../audits/literature/AP18/readme.md#central-spectral-variables) with products given by closure.
The graph of \(T^{(n)}\) is contained in the graph of \(T_n\).
For the reverse inclusion after closure put \(b_k=1_{[0,k]}(|T|)\).
For \(0\le j\le n\) impose the input cuts \(1_{[0,k]}(|T_j|)\), and for \(0\le j<n\) impose also the kernel cuts for \((1-b_k)T_j\).
Each of the latter cuts loses at most \(\tau(1-b_k)\) by polar decomposition.
Their common meet with the input cuts is a projection \(a_k\) of trace tending to one.
On \(a_k\mathcal H\) every \(T_j\) is bounded and agrees with ordinary iteration up to that step, by induction since each preceding output lies in \(b_k\mathcal H\).

The graph projection of \(T_n\) belongs to \(M_2(M)\) and has summed trace one, by polar decomposition of the affiliated column \((I,T_n)^{\mathsf t}\).
The graph on \(a_k\mathcal H\) has trace \(\tau(a_k)\) by the same column restricted to that subspace.
The join of these graph projections therefore fills the graph of \(T_n\).
This proves the core assertion.
Consequently (1) is unchanged if one uses the closed powers \(T_n\), since for each \(n\) the input and output can both be approximated within \(\exp(-n^2)\).

Put
\[
  H_n^T(s)=1_{(s^n,\infty)}(|T_n|),\qquad
  L_n^T(s)=1_{[0,s^n)}(|T_n^*|).
\]
Then
\[
\begin{aligned}
 \xi\in E(T,r)&\iff H_n^T(s)\xi\to0 &&\text{for all }s>r,\\
 \eta\in F(T,r)&\iff L_n^T(s)\eta\to0 &&\text{for all }0<s<r .
\end{aligned}                                                        \tag{5}
\]
Indeed the high part of \(\xi_n\) has norm at most \(s^{-n}\|T_n\xi_n\|\), and the low part of \(T_n\eta_n\) has norm at most \(s^n\|\eta_n\|\).
These tend to zero in the respective ranges of \(s\).
Conversely, take thresholds \(s_k\downarrow r\) in the first test or \(s_k\uparrow r\) in the second, strictly on the indicated side.
Choose \(k=k(n)\to\infty\) sufficiently slowly that the corresponding projection error is at most \(1/k\) for all large \(n\), using successive tails of the sequence.
For \(E\) take the input \((1-H_n^T(s_k))\xi\), which has output norm at most \(s_k^n\|\xi\|\).
For \(F\) take \(T_n^\dagger(1-L_n^T(s_k))\eta\), of norm at most \(s_k^{-n}\|\eta\|\), using the affiliated inverse between the supports extended by zero.
Its image is \((1-L_n^T(s_k))\eta\).

These are closed linear spaces by (5) and the uniform projection bounds.
They reduce every unitary in \(W^*(T)'\), so the projections lie in \(W^*(T)\).
Hyperinvariance follows directly from (1), since a bounded operator permuting with \(T\) preserves the domains of ordinary iteration and commutes on them.
This recovers [DSZ17 Proposition A.9](../audits/literature/DSZ17/Yin_U001.md#powers-on-the-hilbert-space).

### Intertwining in measure

On uniformly bounded sequences convergence to zero in measure is equivalent to strong convergence.
Indeed strong convergence gives convergence of the traces of the absolute squares by normality.
Conversely, projections of trace tending to zero tend strongly to zero.
Every subsequence has a further subsequence with summable traces, on which the tail joins decrease to zero by faithfulness.
Cutting the absolute values at any fixed positive threshold now gives the converse for uniformly bounded operators.
We use continuity of products in measure, also valid for rectangular corners by working in a matrix algebra.
As in [C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm), a factor may be cut at fixed norm with arbitrarily small loss of rank, and rank does not increase on multiplication.

For \(p=e_T(r)\) and \(r<s<a\) we have \(H_n^T(s)p\to0\) in measure by (5).
Thus the difference
\[
          H_n^S(a)Dp-H_n^S(a)D(1-H_n^T(s))p
\]
tends to zero in measure.
The second term equals
\[
          H_n^S(a)S_n^\dagger D T_n(1-H_n^T(s))p
\]
because \(S_nD=DT_n\) and \(H_n^S(a)\) lies under the initial support of \(S_n\).
If \(D\) in this last expression is cut at norm \(K\), the result has norm at most \(K(s/a)^n\) and the discarded term has rank bounded by the trace of \(1_{(K,\infty)}(|D|)\).
It follows that \(H_n^S(a)Dp\to0\) in measure.
Multiplying on the right by \((Dp)^\dagger\) proves \(H_n^S(a)q\to0\) strongly for the final support \(q\) of \(Dp\).
As \(a>r\) was arbitrary, \(q\le e_S(r)\) by (5).

For \(p=f_T(r)\) and \(0<a<s<r\), use \(L_n^T(s)p\to0\) in measure.
Up to an error tending to zero in measure, \(L_n^S(a)Dp\) equals
\[
 L_n^S(a)D(1-L_n^T(s))p=L_n^S(a)S_n D T_n^\dagger(1-L_n^T(s))p.
\]
Cutting \(D\) at norm \(K\) now gives a norm bound \(K(a/s)^n\) with the same rank control.
Again the final support of \(Dp\) lies under \(f_S(r)\).
This proves (2).

In particular take \(D=T=S\).
For either \(p\) we have \((1-p)Tp=0\) in the affiliated algebra.
The intersection \(p\mathcal H\cap\operatorname{dom}T\) is dense in \(p\mathcal H\), since \(p\wedge b_k\) increases to \(p\) by trace comparison.
On this intersection the actual composition \((1-p)Tp\) vanishes because it is contained in the zero operator.
This is the required \(T\)-invariance.

For a general finite \(M\), decompose the identity into orthogonal central projections whose summands admit faithful normal tracial states.
Indeed take a maximal disjoint family of supports of normal states on the center, which covers the identity since every nonzero central projection supports a nonzero normal positive functional.
Compose the states on their supports with the [faithful normal center-valued trace](../audits/literature/AP18/readme.md#central-averaging).
The closed affiliated powers and spectral cuts decompose over these summands.
For the core assertion, approximate graph vectors first by finite central sums, then on each summand by ordinary iteration.
Thus (5) applies globally, and by uniform boundedness of the cuts it identifies the spaces with the Hilbert direct sums of their component spaces.
The assertions about the projections, hyperinvariance, invariance and (2) follow, using the common central decomposition for all corners in (2).

### Limits for logarithmically integrable operators

Now use the additional hypotheses of (3).
At each \(s>0\) where \(\mu_T(\{|z|=s\})=0\) put \(p=P_T(\{|z|\le s\})\) and \(d_n=1-H_n^T(s)\).
The weak radial law of [C1505](Yin_C_A1505_v1.md#statement) gives \(\tau(d_n)\to\tau(p)\).
We show that
\[
                            d_n\longrightarrow p
                       \quad\text{strongly}.                          \tag{6}
\]
If \(p\ne0\), use \(T_np=(pTp)^n\) and the radial law in \(p\) with the inherited trace.
For \(0<b<s\), let \(u_n\le p\) cut the absolute value of this corner power to \([0,b^n]\).
Then
\[
 \|(1-d_n)u_n\|\le (b/s)^n,\qquad
 \limsup_n\tau(p-u_n)\le \mu_{pTp}(\{|z|\ge b\}).
\]
The first bound uses the inverse of \(|T_n|\) on its high part and the second uses the closed upper tail of the limiting law.
The right side tends to zero as \(b\uparrow s\) by the choice of \(p,s\).
Hence \(\|(1-d_n)p\|_2\to0\), also true when \(p=0\).
Expanding \(\|d_n-p\|_2^2\) now gives (6).
The strict lower cutoff at \(s^n\) has the same limit, since the trace of the difference tends to zero by the radial law.

The projections \(P_T(\{|z|\le t\})\) form a right continuous increasing family, with supremum \(I\) by the lattice laws of C1505.
They define a positive affiliated operator \(A\) as in (4), with negative spectral half-line projection zero.
Approximate the identity function on \([0,K]\) by steps of arbitrarily small mesh with all positive endpoints continuity radii, including \(K\).
The step operators for \(|T_n|^{1/n}\) converge strongly to those for \(A\) by (6).
The omitted tails above \(K\) have arbitrarily small limiting trace as \(K\to\infty\).
This gives convergence in measure.
The same steps applied to \(t\mapsto(t-i)^{-1}\) give strong resolvent convergence, since the sup norm of that function on the omitted tail tends to zero.

Take continuity radii decreasing to \(r\) in the first test of (5).
By monotonicity of the cuts these radii suffice.
By (6) the resulting intersection is exactly the first space in (3).
For the second test take continuity radii increasing to \(r\) and apply (6) with strict lower cuts to \(T^*\).
The Brown measure of the adjoint is the conjugate measure, so the same radii work.
The second space is then the range of \(I-P_{T^*}(\{|z|<r\})=P_T(\{|z|\ge r\})\), as claimed.

Finally apply (3) after scalar shifts, which leave the bounded permuting operators unchanged.
Both closed disks and closed exteriors give hyperinvariant ranges, and increasing unions give the open versions.
The sets for which both the set and its complement give hyperinvariant ranges form a sigma algebra by the projection lattice laws, since closed spans and intersections preserve invariance under a bounded operator.
They include the open disks and hence all Borel sets.
Invariance under \(T\) follows as above from \((1-p)Tp=0\) for each Brown projection.

## Current assessment

[Selected decision](#decision-reviewed-power-spaces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:55 |
| status | open |
| reason | The domain argument, covariance for unbounded intertwiners and Brown identification await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariance and unbounded covariance of the two Hilbert space growth tests, and their Brown interpretation and root limits in the logarithmic class. |
| argument | [Argument](#argument) | Pass to the closed powers by graph approximation, estimate the spectral cuts in measure and identify their limits at continuity radii. |
| dependency | [AP18 on affiliation](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated algebra and spectral calculus in the tracial case. |
| dependency | [AP18 on the central trace](../audits/literature/AP18/readme.md#central-averaging) | Existence in the finite case for the reduction to tracial summands. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products and truncation in measure. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown projection laws and weak radial limit for the logarithmic conclusions only. |
| support | [DSZ17 U001](../audits/literature/DSZ17/Yin_U001.md#powers-on-the-hilbert-space) | Ordinary iteration, permutation, hyperinvariance and Question A.10. |

### Decision reviewed-power-spaces

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:58 |
| status | proved |
| reason | I accept the proof. Graph approximation respects the original domains and both growth estimates. Spectral cuts transfer the estimates through arbitrary affiliated maps and identify both boundary conventions in the logarithmic class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariance and unbounded covariance of the two Hilbert space growth tests, and their Brown interpretation and root limits in the logarithmic class. |
| argument | [Argument](#argument) | Pass to the closed powers by graph approximation, estimate the spectral cuts in measure and identify their limits at continuity radii. |
| dependency | [AP18 on affiliation](../audits/literature/AP18/readme.md#central-spectral-variables) | Affiliated algebra and spectral calculus in the tracial case. |
| dependency | [AP18 on the central trace](../audits/literature/AP18/readme.md#central-averaging) | Existence in the finite case for the reduction to tracial summands. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Products and truncation in measure. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown projection laws and weak radial limit for the logarithmic conclusions only. |
| support | [DSZ17 U001](../audits/literature/DSZ17/Yin_U001.md#powers-on-the-hilbert-space) | Ordinary iteration, permutation, hyperinvariance and Question A.10. |
| review | [R1465](../audits/reviews/Yin_R_A1465_v1.md#finding) | Independent check of the full statement, ordinary iteration in DSZ17, graph cores, the two cutoff arguments, direct sums and the Brown and root conclusions. |
