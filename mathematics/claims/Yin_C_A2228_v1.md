---
author: Yin
---

# Two choices per generator in compatible free bases and a relator move detecting the logarithmic integral

For Yin on 29 December 2026 UTC, a delegated strategy researcher proposed adding tags to row zero of [C2220](Yin_C_A2220_v1.md#statement) and moving generators along disjoint rays.
I use this construction for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0006](../tasks/Yin_T_A0006_v2.md#contract) and the associated rank and deletion questions.
The new scalar block is boundedly invertible, giving control of all singular scales and an exact logarithmic correction.
A simultaneous elementary move on the relative relators then detects the rank and the two logarithmic bounds by the limit and the summability of one difference.

## Statement

### Realization

Use the hypotheses and notation of [C2220](Yin_C_A2220_v1.md#quotients-of-relative-fox-matrices).
Thus \(H=G\times F_r\), \(G\) finitely generated torsion-free, \(r\ge2\), \(A\in M_n(\mathbb ZG)\), \(n\ge1\).
We take the same family of subgroups \(K\le F_r\) given by the valence or missing word condition there with any fixed word length bound.
In particular it includes every subgroup of rank less than \(r\).
Write \(d=2r\) and now set
\[
                        m=2+(1+d)(n+1).
\]
There is a finite relative presentation of \(\Gamma\) over \(H\) with \(m\) new letters and \(m\) relators, retracting to \(H\) by killing the new letters.
Its nontrivial kernel \(N\) is free.
The group \(\Gamma\) is torsion-free, and is finitely presented whenever \(G\) is.
The relative Fox matrix \(D\) in \(\Gamma\) is injective with nonnegative full logarithm.
Its retraction \(Q\) presents \(N_{\rm ab}\) by its rows, with exact sequence (2) of C2220 for the new \(m,J\).
Total absolute coefficient sums of \(D,Q\) are bounded in terms of \(n,r,\|A\|_{\ell^1}\) alone.

In a suitable order
\[
             Q=\begin{pmatrix} B&0\\ C&-A\end{pmatrix},
       \quad T=CB^{-1},\quad E=\pi_{\ker A^*}.
\]
The norms of \(B,B^{-1},C\) are bounded by constants depending only on \(n,r\).
The kernel of \(Q\) is the original kernel over \(H\) with zeros adjoined.
All decreasing singular values of \(Q\) are comparable, with factors depending only on \(n,r\), to those of \(I_{m-n}\oplus A\).
With the summed trace \(\mathrm t\), put \(G_t(V)=\tfrac12\mathrm t\log(VV^*+tI)\) for \(t>0\).
Then
\[
 \begin{split}
 \lim_{t\downarrow0}\big(G_t(Q)-G_t(A)\big)
      &=\log(d-1)+\tfrac12\mathrm t\log(I+ETT^*E)=:\gamma ,\\
 \mathcal P_H(Q)&=\mathcal P_G(A)+\gamma .                         \tag{1}
 \end{split}
\]
The first limit is finite even when both omitted-zero integrals in the second identity are \(-\infty\).
In particular \(\gamma=\log(d-1)\) for injective inputs.

### Compatible bases

The free bases \(\mathcal B_K\) of \(N\) can be indexed by **the same free \(H\)-set** \(H\times\{0,\ldots,n\}\).
Each indexing \(b_K\) is \(G\times K\)-equivariant.
At each index of positive type the value is always \(y_{i,h}\).
At each index \((h,0)\) it is one of two specified elements \(x_h,z_h(z'_h)^{-1}\).
Both choices occur, and indexing on nontrivial subgroups can be made natural under conjugation in \(F_r\).
For \(K,L\) the isomorphism taking \(b_K\) to \(b_L\) at identical labels

* commutes with \(G\times(K\cap L)\) and composes exactly through any third choice,
* fixes every common basis element, with even equality of abelianized values forcing equality of labels,
* preserves every regular \(H\)-homomorphism \(N_{\rm ab}\to\ell^2H\) after abelianization.

On each \(J\)-tree it also fixes the \(x\)'s over the subtree spanned by the axes of the stabilizer in \(K\cap L\).
The action of \(H\) on the nonzero elements of \(N_{\rm ab}\) is free.
Nevertheless **no** invariant probability on integral bases of \(N_{\rm ab}\) exists, even allowing arbitrary elements.
For the specific choices above every probability on the closure of their zero-one configurations changes in total variation by at least \(1/(2d)\) under some member of an explicit list of \(d+1\) elements of \(F_r\).

### A change of relators

Enlarge the presentation by \(m\) generators set equal to one, and compare leaving the old relators alone with prefixing each by the corresponding new generator.
For the two matrices over the same group, before or after retraction, this gives
\[
       V_0=\begin{pmatrix}I&0\\0&V\end{pmatrix},\qquad
       V_1=\begin{pmatrix}I&0\\I&V\end{pmatrix},
       \quad V=D\text{ or }Q.
\]
Write
\[
    \Delta_V(t)=2(G_t(V_1)-G_t(V_0)),\quad
    p(t)=t+\frac{t}{1+t},\quad t_0^{\rm reg}=1,\quad
    p(t_j^{\rm reg})=t_{j-1}^{\rm reg}\quad(j\ge1)
\]
using positive parameters.
Then
\[
 \begin{split}
   \lim_{t\downarrow0}\Delta_V(t)&=\nu(V)\log 2,\\
   \sum_{j\ge1}
    \left(\Delta_V(t_j^{\rm reg})-
                \nu(V)\log\frac{t_{j-1}^{\rm reg}}{t_j^{\rm reg}}\right)
     &=\mathrm t\log(I+VV^*)-2\mathcal P(V) .                         \tag{2}
 \end{split}
\]
Every summand is nonnegative.
Before retraction the limit is zero and the sum bounded in terms of size and coefficient sum.
After retraction, asking that the limit be an integral multiple of \(\log 2\) is equivalent, over all inputs, to the corresponding rank question.
Asking for summability or for uniform boundedness of the sum is equivalent to the corresponding torsion-free logarithmic question.
The ranges of groups, including the single fixed \(G=U\) for finitely presented inputs, and the rank and deletion equivalences are as in [C2220](Yin_C_A2220_v1.md#scope-of-the-test).
These tests work for each fixed \(r\) and word length bound.
No identification of the traces before and after the retraction is used.

## Argument

### Tags in the first equation

Use the [word construction of C2220](Yin_C_A2220_v1.md#choosing-the-words) with indices
\[
        *,*',\qquad (i,a)\quad(0\le i\le n,\ a\in\Sigma),
                    \qquad i\quad(0\le i\le n),
\]
where \(\Sigma\) is the alphabet of \(d\) directed letters of \(F_r\).
Thus the elements \(t_j=W_j c W_j^{-1}\) freely generate \(J\), the tag words \(W_{i,a}\) begin with \(a\), and all words contain all the required short words.
Use the relative relators \(t_j x t_j^{-1}x^{-1}R_j^{-1}\) with
\[
 \begin{split}
  R_* &=z,\qquad R_{*'}=z',\qquad R_{i,a}=u_{i,a},\\
  R_0 &=\prod_a u_{0,a},\qquad
  R_i=w_i[z,y_i]\prod_a u_{i,a}\quad (1\le i\le n)
 \end{split}
\]
and \(w_i\) as in C2220 for the \(i\)-th row of \(A\).
All products use a fixed ordering.
Exactly as in the [indexed presentation there](Yin_C_A2220_v1.md#the-group-and-the-two-matrices), the relations of \(N\) are
\[
                              x_{ht_j}=R_{j,h}x_h.                    \tag{3}
\]
One root \(x\) on each tree \(hJ\) and all auxiliary letters \(z,z',u,y\) with their indices form a free basis by substitution along unique paths.
This proves the group assertions and the abelianized presentation and extension, since all \(R_j\) use only auxiliaries.
Counting new letters in the relative relators bounds coefficient sums.

For the actual Fox matrix, eliminate the negative identity block of the singleton equations.
The first diagonal entry becomes
\[
            t_0-R_0-\sum_a\Big(\prod_{b<a}u_{0,b}\Big)
                                        (t_{0,a}-u_{0,a}).
\]
On the preimage of \(G\times J\) under retraction use the height selecting \(t_0\) in \(J\).
There is just one term at height one with all other terms at height zero.
After left multiplication by \(t_0^{-1}\), [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) with reversed height gives injectivity and nonnegative logarithm.
The remaining diagonal block in the \(y\)'s is exactly the block calculated for \(D\) in C2220, using the same free product subgroup and height there.
The logarithmic ring and block elimination as in C2220 give the conclusion for \(D\).

### The scale and logarithm comparisons

In \(Q\), the equations in \(z,z',u\) have an invertible negative identity in these variables, the other entry in each such row being \(t_j-1\) at \(x\).
The \(0\)-th equation after eliminating these variables has scalar coefficient
\[
             L_0=d-1+W,\qquad W=t_0-\sum_a t_{0,a}.
\]
It uses no \(y\).
In the other large equations the \(y\)-block is \(-A\) and all preceding coefficients are bounded in terms of \(n,r\).
This gives the displayed \(B,C\).

To see why \(L_0^{-1}\) is bounded, a convolution \(f\) supported on length \(k\) in a free group has norm at most \((k+1)\|f\|_2\).
This is the homogeneous case of [Haagerup's inequality, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain), for which the short proof follows.
Indeed separate the convolution on a finite vector by the exact number \(l\) of cancellations.
Write the two input words as \(uv,v^{-1}w\) with \(|v|=l\), \(|u|=k-l\), all these concatenations and \(uw\) reduced.
At each output there is at most one split \(uw\) of this kind.
Cauchy–Schwarz in \(v\) and summation over \(u,w\) give the squared bound \(\|f\|_2^2\) times the squared input norm for that \(l\).
The sum over \(l\) proves the estimate.
Freeness gives \(\|W^k\|_2=(d+1)^{k/2}\).
Since \(d-1>\sqrt{d+1}\) for \(d\ge4\), the geometric inverse series converges in norm with a bound depending only on \(d\).

Moreover \(\ell(L_0)=\log(d-1)\).
Along \(Z_s=I+sW/(d-1)\) for \(0\le s\le1\) the derivative of \(\frac12\mathrm t\log(Z_s^*Z_s)\) is
\(\operatorname{Re}\mathrm t(Z_s^{-1}Z_s')=0\) by the same series and vanishing of the positive word traces.
The derivative formula follows by expanding the logarithm about a sufficiently large scalar on the common compact positive spectral interval and cycling the trace.
These facts pass from \(J\) to \(H\) by coset decomposition.
Thus \(B\) has bounded inverse and full logarithm \(\log(d-1)\) by the singleton elimination.

Factor \(Q\) as \(\left(\begin{smallmatrix}B&0\\C&I\end{smallmatrix}\right)(I_{m-n}\oplus(-A))\).
The first factor and its inverse are uniformly bounded at fixed \(n,r\).
Comparing squared norms on every subspace gives the singular value comparison by spectral dimension, and the kernels agree.
In \(QQ^*+tI\) the Schur complement of \(BB^*+tI\) is
\[
          AA^*+tI+t C(B^*B+tI)^{-1}C^* .
\]
Block elimination and multiplicativity in C513 now give
\[
  2(G_t(Q)-G_t(A))=
   \mathrm t\log(BB^*+tI)
      +\mathrm t\log\big(I+E_t C(B^*B+tI)^{-1}C^* E_t\big),
  \qquad E_t=\sqrt t(AA^*+tI)^{-1/2}.
\]
Since \(E_t\to E\) strongly and the second logarithm uses a common compact positive interval, the limit gives (1).
Equal nullities cancel the contributions at zero, so monotone convergence off zero gives the stated identity of integrals.

### Outward edges and disjoint rays

On each tree with vertices \(hJ\) root the tree at the subtree spanned by the axes of its stabilizer under \(G\times K\) if nontrivial.
When the stabilizer is trivial choose a root vertex.
Make the choices by transport over orbits of trees, possible since a trivial stabilizer fixes every choice and the nonempty subtree is canonical.
The [missing edge argument of C2220](Yin_C_A2220_v1.md#directions-in-a-free-group) applies also to the new block of tags for \(i=0\).
At each vertex \(h\) and each \(i=0,\ldots,n\), choose the first positive edge \(t_{i,a}\) pointing outwards, increasing distance to the chosen root set.
Such an edge exists on the nonempty axis subtree by that argument, at an isolated root by construction and elsewhere because just one edge points inwards.
The endpoints \(h t_{i,a}\) of the chosen edges are distinct since each has a unique inward edge.

Eliminate every \(z,z',u\) by the singleton relations in (3).
In each remaining row \((h,i)\) solve for \(x_{h t_{i,a}}\) at its chosen endpoint.
It occurs just once.
The \(x\)'s still used in this expression are at \(h\) or other neighbors of \(h\).
If a neighbor is at the same distance as the chosen endpoint, its unique incoming edge from nearer the root is the edge from \(h\).
For the other labels in this row that edge was not chosen in any row, since each tag belongs to just one row at \(h\), and the large and star labels are never chosen.
Thus any remaining endpoint that needs substitution is strictly closer to the root.
Recursion terminates at finite depth, yielding a free basis of all \(y\)'s and the \(x\)'s away from chosen endpoints.
Indeed the substitutions into the free group on these letters satisfy each relation and invert the map given by keeping those letters.

Start at each chosen endpoint and continue in the positive \(t_*\) direction forever.
Every step increases distance, since the incoming edge at the start has a different label and thereafter carries positive \(t_*\).
A noninitial point is never a chosen endpoint.
Rays are disjoint by following unique inward edges.
Let \(S\) be their union.
The map \(h\mapsto ht_*\) on \(S\), identity elsewhere, is a bijection from all vertices onto the complement of the chosen endpoints.
At every \(h\in S\) the other child \(h t_{*'}\) is outside \(S\) by its distinct incoming label.
Thus replacing the shifted \(x_{ht_*}\) by
\[
                       x_{ht_*} x_{ht_{*'}}^{-1}=z_h(z'_h)^{-1}
\]
is an invertible change by unchanged generators, even simultaneously.
This proves the indexing and equivariance assertions.
The \(x\)'s on the axes subtree of a common stabilizer are unchanged throughout, since these axes lie in both root sets.

For conjugation naturality, on one representative of each conjugacy class of nontrivial \(K\) make all choices using \(N_{F_r}(K)\) in place of \(K\).
Its axes subtree in \(F_r\) equals that for \(K\).
Indeed the latter is nonempty and invariant under the normalizer, so contains its axes by the orbit argument of C2220, and the reverse inclusion follows from containment of groups.
The normalizer therefore meets the same condition.
Transport now defines the choices consistently for all conjugates, using equivariance by the normalizer.
The axes of the original tree stabilizers are still contained in the new root sets.
For \(K=1\) take just the \(G\)-equivariant construction.
Some ray sites and some sites off rays occur for any nontrivial cyclic subgroup generated by \(t_0\), since there is a nonempty axes subtree and there are chosen endpoints.
Translation and naturality give both alternatives at each site.

The values at all possible labels are distinguished already in the abelianization.
In the original basis with one root per tree, the \(y\)'s and \(z-z'\) differences have distinct auxiliary coordinates and no root component.
Each \(x\) has one root component.
For distinct vertices on the same tree, sum the increments on their connecting path modulo all \(y\)'s.
At each source vertex an edge contributes, up to sign, \(z,z'\), one \(u\) or the sum of all tags at one \(i\).
These increments at a given source are distinct and nonzero.
A simple path uses at most two edges with that source and then with opposite signs.
There can be no cancellation to zero, since other sources have disjoint coordinates.
This proves distinction and the overlap assertion.
The other composition properties follow by matching identical indices.
The regular homomorphisms vanish on \(x,z,z',u\) by the invertible block \(B\), so are preserved.
For a nonidentity element of \(H\) use the indexing for the cyclic subgroup generated by its projection to \(F_r\).
It acts on this basis with all orbits infinite.
Thus it fixes no nonzero element of \(N_{\rm ab}\), and [C2226](Yin_C_A2226_v1.md#density-for-the-adjoint) rules out any invariant probability on integral bases.

For the quantitative assertion give subsets of \(H\) the product topology on their indicators.
Every possible \(S\) satisfies \(S t_*\subset S\) and for each \(h\) some \(h t_{0,a}\) belongs to \(S\setminus S t_*\), by the chosen edges.
These are closed conditions.
For any law on their common closed set let \(\delta\) be the largest total variation change under left translations by \(t_*,t_{0,a}\).
The probability that the identity is in \(S\setminus S t_*\) is at most \(\delta\), by subtracting the two membership probabilities at \(1,t_*^{-1}\).
At each \(t_{0,a}\) the same event has probability at most \(2\delta\) since inverse translations have the same total variation cost.
The union has probability one, as desired.

### A telescoping identity

The two presentations after adding trivial generators still define the same group, retraction and kernel.
Their two Fox matrices have the stated form by the product rule evaluated at a new generator equal to one.
They still have equal full logarithms before retraction, by the elementary shear in C513.
Eliminating \(I+tI\) in \(V_1 V_1^*+tI\) gives the Schur complement \(VV^*+p(t)I\).
For \(V_0\) it gives \(VV^*+tI\).
Consequently
\[
                \Delta_V(t)=\int\log\frac{s+p(t)}{s+t}
                                         \,d\mu_{VV^*}(s).
\]
The integrand is between zero and \(\log2\), tending to zero off the origin and to \(\log2\) there.
For the sum remove the contribution at zero.
The parameters decrease to zero since \(p\) is strictly increasing with \(p(t)>t\) for \(t>0\).
The integrands telescope on the positive half-line to \(\log((s+1)/s)\), proving (2) by monotone convergence.
This uses a single change of relators across all scales, complementing the [two regularizations of C1877](Yin_C_A1877_v1.md#statement).

The term \(\mathrm t\log(I+VV^*)\) is nonnegative and bounded at fixed size and coefficient sum.
Thus (2) together with (1) gives both logarithmic equivalences, including uniformity, since \(\gamma\) is uniformly bounded there.
In the converse direction the input occurs as a block in \(Q\).
The nullity identity gives exactly the rank equivalences by the same reductions to integral squares and the universal group in C2220.
No summability assumption is needed to read the rank from the limit.

## Current assessment

[Selected decision](#decision-reviewed-compatible-bases)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:45 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two alternatives, overlap and probability assertions, singular comparison, logarithmic correction, relator change and scope of the tests. |
| argument | [Argument](#argument) | Tagged relative presentation, bounded inverse, substitution along trees, disjoint rays and telescoping. |
| dependency | [C2220](Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Subgroup family, words, kernel, Fox block on y, missing directions and reductions to the indicated integral tests. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height inequality, block elimination and multiplicativity. |
| dependency | [C2226](Yin_C_A2226_v1.md#decision-reviewed-invariant-bases) | No invariant law on integral bases for this free action and square relative presentation. |
| support | [C1877](Yin_C_A1877_v1.md#statement) | Earlier comparison at two regularization levels. |
| support | [Haa79](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Attribution of the locally proved homogeneous convolution bound in Lemma 1.4. |

### Decision reviewed-compatible-bases

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:49 |
| status | proved |
| reason | Disjoint rays realize both alternatives with exact matching on overlaps. The bounded inverse gives (1), and the Schur complements telescope in (2). R2192 checks the proofs, the absence of an invariant law and the reductions for each range of groups. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two alternatives, overlap and probability assertions, singular comparison, logarithmic correction, relator change and scope of the tests. |
| argument | [Argument](#argument) | Tagged relative presentation, bounded inverse, substitution along trees, disjoint rays and telescoping. |
| dependency | [C2220](Yin_C_A2220_v1.md#decision-reviewed-relative-fox) | Subgroup family, words, kernel, Fox block on y, missing directions and reductions to the indicated integral tests. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Height inequality, block elimination and multiplicativity. |
| dependency | [C2226](Yin_C_A2226_v1.md#decision-reviewed-invariant-bases) | No invariant law on integral bases for this free action and square relative presentation. |
| support | [C1877](Yin_C_A1877_v1.md#statement) | Earlier comparison at two regularization levels. |
| support | [Haa79](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Attribution of the locally proved homogeneous convolution bound in Lemma 1.4. |
| review | [R2192](../audits/reviews/Yin_R_A2192_v1.md#finding) | Independent inspection of the full proof, logarithms with possible divergence, intersections, probability bounds and the stated input interfaces. |
