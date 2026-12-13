---
author: Yin
---

# From nonuniform spectral bounds to one injective integral matrix of determinant zero

For [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract), failure in a marked limit would force the small positive spectrum described in [C447](Yin_C_A0447_v1.md#statement).
Here we remove the kernel entirely when finitely presented torsion-free groups have integer ranks.
More generally, on the hypothesis of a failure of integrality, pointwise determinant class for injective integral matrices implies a uniform lower bound for each fixed template, on all torsion-free markings where the template is injective.

## Statement

Let \(\mathsf A\) denote complex strong Atiyah for all torsion-free groups and \(\mathsf A_{\rm fp}\) the same assertion for finitely presented torsion-free groups.
For a finite matrix \(T\) over a group ring let \(\sigma_T\) be the spectral measure of \(|T|\), using the canonical group trace and the sum of the diagonal matrix traces.
Write
\[
           b_T(u)=\sigma_T((0,u]),\qquad
           L(T)=\int_{(0,1]}-\log u\,d\sigma_T(u).
\]
Thus a square **injective** operator has Fuglede–Kadison determinant zero exactly when \(L(T)=\infty\).

Suppose \(\mathsf A\) fails.
Fix a square matrix \(Y\) over the integral group ring of a finitely generated free group.
There is another fixed positive integral matrix template \(T\) and a positive integer \(c\), such that for every sequence of torsion-free markings \(Q_j\), \(j\ge0\), there is a finitely generated torsion-free marked group \(J\) with
\[
 \begin{split}
   \nu_J(T)&=\sum_{j\ge0}2^{-j-2}\nu_{Q_j}(Y),\\
   b_T(cu)&\ \ge\ \sum_{j\ge0}2^{-j-2} b_{Y(Q_j)}(u)
                                                   \quad(0<u\le1).  \tag{1}
 \end{split}
\]
The markings \(Q_j\) use the generators of the original free group and \(Y(Q_j)\) denotes evaluation.
Here positive integral means a Gram matrix of an integral group-ring matrix.
If the sequence of word problems is uniformly decidable in \(X\ge_T0'\), one can take \(B_J\equiv_T X\).

In particular, under failure of \(\mathsf A\), if **each** injective square integral group-ring matrix over **each** finitely generated torsion-free group has positive determinant, then for every fixed \(Y\)
\[
      \inf_{\substack{Q\ {\rm torsion\!-\!free}\\Y(Q)\ {\rm injective}}}
                         \det_{\mathcal N(Q)}Y(Q)>0                 \tag{2}
\]
when the testing class is nonempty.
An analogous uniform bound on \(L(Y(Q))\) for all markings follows if each individual \(L\) is finite also for singular inputs.

Now assume \(\mathsf A_{\rm fp}\) holds and \(\mathsf A\) fails, without any determinant assumption.
There is a single template \(T\) as above such that for every \(X\ge_T0'\) and every \(X\)-computable sequence of positive rationals \(u_j\le1\) there is such a \(J\), \(B_J\equiv_T X\), with
\[
               T(J)\text{ injective},\qquad
                        b_{T(J)}(u_j)\ge 2^{-j-4}\quad(j\ge0).        \tag{3}
\]
The group may depend on the sequence.
In particular, taking \(u_j=2^{-4^j}\) gives **one injective positive integral matrix with determinant zero**.
Hence \(\mathsf A_{\rm fp}\) and individual determinant class for injective positive integral matrices over finitely generated torsion-free groups of word problem degree \(0'\) suffice for \(\mathsf A\).
This does not require the determinant lower bound one.

## Argument

### Dimension at a singular value threshold

We use the elementary comparison for a bounded operator matrix \(Z\) in a finite tracial von Neumann algebra.
If a closed right invariant subspace of its input has dimension \(a\) and \(\|Z\xi\|\le u\|\xi\|\) throughout that subspace, then
\[
                           \sigma_Z([0,u])\ge a .                    \tag{4}
\]
Indeed the projection onto the spectral subspace for \([0,u]\) is injective on the given subspace, since every nonzero vector supported on \((u,\infty)\) has strict reverse inequality.
Compare dimensions by polar decomposition.
For groups this is the variational characterization in [Lück, Definition 2.1, Lemma 2.2(2) and Lemma 2.3, printed pp. 73–74](../literature/pdf/Luc02--book-manuscript.pdf#page=86) at nonnegative parameters.
The argument here establishes the finite tracial version directly.

In particular, consider a bounded Schur complement \(Z=D-C L^{-1}B\) over a group, with \(D,C,L,B\) bounded matrices and \(L\) square invertible in affiliated matrices.
Write
\[
                            W=\begin{pmatrix}D&C\\ B&L\end{pmatrix}.
\]
Then \(\nu(W)=\nu(Z)\) by affiliated elimination and
\[
                            b_W(u)\ge b_Z(u).                        \tag{5}
\]
For the latter use the spectral subspace of \(|Z|\) for \([0,u]\).
Use the graph of the restricted affiliated operator.
More precisely let \(P\) be its spectral projection and take the affiliated column \((P,-L^{-1}BP)^{\mathsf T}\), written in block notation.
Its right support is \(P\), since the top block is \(P\) and the whole column is unchanged by multiplying by \(P\) on the right.
Its closed image thus has dimension \(\operatorname{tr}P\).
On its operator domain a vector of this image is \((P\xi,-L^{-1}BP\xi)\), and applying \(W\) gives \((ZP\xi,0)\).
Indeed the product of the bounded matrix \(W\) with this column has closure \((ZP,0)^{\mathsf T}\), so it agrees with that bounded column on its initial domain.
The input norm dominates \(\|P\xi\|\).
Taking the closed image and applying (4) gives the comparison on \([0,u]\), and equal nullities give (5).
No bound on \(L^{-1}\) is used.

### The interval operator with no free boundary variables

Fix a finitely generated torsion-free group \(P\) with \(B_P\le_T0'\) and a projection \(p\in D_{\mathbb Q}(P)\) of trace \(1/2\), as given by [C414, (4)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) under failure of \(\mathsf A\).
Use the group \(B=\langle b,s\rangle\) with the sequence \(Q_j\) at odd distances from [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
Write \(v=s^{-2},y'=s^{-1}bs\).
The words in \(b,v^j y'v^{-j}\) for the original generators realize the prescribed embedding of \(Q_j\).
Choose the linearization of \(Y\) there, giving
\[
                       M_j=A_0+bA_1+v^j y'v^{-j}A_2
\]
of fixed size \(n\), with integral coefficients.
The added equations compute intermediate word values and have a triangular invertible block over the group ring with diagonal signed group elements.
In particular \(Y(Q_j)\) is a Schur complement of \(M_j\) up to permutations, with its group embedded in \(B\).
Thus the nullities agree and \(b_{M_j}(u)\ge b_{Y(Q_j)}(u)\) by (5) and the subgroup inclusion.

Work over \((P\wr\mathbb Z)\times B\) with the fair bits \(s_k\) at the sites and shift \(t\), as in [C447](Yin_C_A0447_v1.md#the-two-endpoint-conditions).
Use two columns \(\xi_k,\eta_k\) of size \(n\) at each site.
At site \(k\) take the following two output blocks.
\[
 \begin{split}
   &s_k(\xi_{k+1}-v\xi_k)
               +(1-s_k)\big((A_0+bA_1)\xi_k+A_2\eta_k\big),\\
   &s_k(\eta_{k+1}-v\eta_k)
               +(1-s_k)(\eta_{k+1}-y'\xi_{k+1}).
 \end{split}                                                         \tag{6}
\]
This is a fixed square matrix \(Z\) of bounded elements of the rational-coefficient division closure.
Indeed \(s_k\) denotes the origin projection in the random representation, and a shift from \(k+1\) to \(k\) is \(t^{-1}\).

At an open edge the two outputs are propagation errors.
At a closed edge the first output belongs to the interval on its left and the second to the interval on its right.
Thus an interval from \(i\) to \(i+j\) has \(2n(j+1)\) inputs, the \(2nj\) propagation equations and exactly \(2n\) additional boundary equations, with no free auxiliary entries.
The intervals are almost surely finite.
Call this block \(Z_j\).
Its kernel is identified with \(\ker M_j\) by evaluation at \(\xi_{i+j}\).
Explicitly, from a column \(a\) at this endpoint set
\[
        \xi_{i+l}=v^{l-j}a,\qquad
        \eta_{i+l}=v^l y' v^{-j}a\qquad(0\le l\le j).
\]
All outputs vanish except the right boundary \(M_j a\).
Conversely all propagation equations and the left boundary force these values.
The column of inputs has norm \(\sqrt{2(j+1)}\,\|a\|\), since every multiplier is unitary.
Applying (4) to the indicated embedding of the spectral subspace of \(|M_j|\) for \([0,u]\) gives
\[
                   \nu(Z_j)=\nu(M_j),\qquad b_{Z_j}(u)\ge b_{M_j}(u).
\]
This includes an isolated vertex when \(j=0\).

For each realization \(Z^*Z\) is block diagonal on the input intervals, since the outputs just assigned to the intervals are disjoint.
The expectation of a spectral projection at the origin therefore sums the unnormalized block dimensions with weights \(2^{-j-2}\), the probabilities of the beginnings of those intervals.
Indeed one sums over the \(j+1\) possible positions of the origin as in C447, including for the projection at zero.
It follows that
\[
       \nu(Z)=\sum_j2^{-j-2}\nu(M_j),\qquad
       b_Z(u)=\sum_j 2^{-j-2} b_{Z_j}(u).
\]
The group trace gives exactly this expectation by the independent lamp representation.

Make an integral matrix \(W_0\) by a finite Schur realization of \(Z\) and clearing a positive integer denominator \(a\) as in C447.
Before clearing, (5) applies with the rational group-ring blocks, and the realization uses fixed rational expressions for \(p\).
Thus \(\nu(W_0)=\nu(Z)\) and \(b_{W_0}(au)\ge b_Z(u)\).
For \(T=W_0^*W_0\) we obtain \(b_T(a^2u^2)\ge b_Z(u)\), so (1) follows with \(c=a^2\) by monotonicity on \(0<u\le1\).
The group \(J\) and word problem claims follow by the same direct factor for the word problem as in C447, without changing singular-value measures.

### Individual finiteness forces uniform bounds

By integrating distribution functions of finite spectral measures,
\[
              L(T)=\int_0^1 b_T(u)\,\frac{du}{u}.
\]
Indeed a singular value \(0<t\le1\) contributes \(\int_t^1 du/u\), whereas zero contributes nothing.
Apply (1) at \(0<u\le1/c\) to obtain
\[
           L(T)\ \ge\ \sum_{j\ge0}2^{-j-2} L(Y(Q_j))
                              -\frac{N}{2}\log c,                  \tag{7}
\]
where \(N\) is the original size of \(Y\).
The discarded integral from \(1/c\) to 1 is at most \(N\log c\) per term.
All these statements hold also with infinite integrals by nonnegative summation.

If the individual \(L\) are finite but unbounded on the tested markings, take \(L(Y(Q_j))\ge 4^j\).
Then \(L(T)=\infty\).
If all the chosen matrices are injective so is \(T\) by (1).
This proves the two uniform assertions, since a uniform bound \(L\le C\) gives determinant at least \(e^{-C}\) in the injective case.
No algorithm for selecting this sequence is used.

### The case where the finitely presented groups have integer ranks

Assume \(\mathsf A_{\rm fp}\) and failure of \(\mathsf A\).
Fix a square positive integral \(Y\) with nullity \(1/2\) on some torsion-free marking, by [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities).
The construction of (1) fixes \(c,T\) before any choice of sequence.
Take a marking \(Q\) with word problem computable in \(0'\) and
\[
     \nu_Q(Y)\ge1/2,\qquad
     h_s(Q)\le5/8
\]
for a fixed \(s\) and the moments in [C447, (3)](Yin_C_A0447_v1.md#word-tests-and-traces).
The nonempty closed choice giving this is the one in [the proof of C447](Yin_C_A0447_v1.md#from-any-failure-to-the-two-alternatives).

Given \(X\ge_T0'\) and the sequence \(u_j\) in (3), take the same integer \(D>\|Y\|^2\) as for those moments, uniformly over the markings, with \(D>1\).
Choose \(k_j\) computably in \(X\) large enough for
\[
                     N\left(1-\frac{u_j^2}{c^2D}\right)^{k_j}
                                                        \le1/4 .
\]
Keep the finitely many word tests computing \(h_s(Q)\) and \(h_{k_j}(Q)\).
Take \(Q_j\) to be the universal torsion-free quotient with just the resulting word equalities imposed.
It satisfies all the tests by its map to \(Q\).
These groups are recursively presented individually and have word problems uniformly decidable in \(X\).
Indeed the finite lists of relations are obtained using \(X\).
Once a list is given, equality is computably enumerable by the torsion-free quotient rule in [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), so \(0'\) decides it.

Each \(Q_j\) embeds in a finitely presented torsion-free group by the same result.
Hence \(\nu_{Q_j}(Y)\) is an integer and is at most \(5/8\), so is zero.
But \(h_{k_j}(Q_j)=h_{k_j}(Q)\ge1/2\).
The contribution of singular values exceeding \(u_j/c\) is at most \(1/4\) by the choice of \(k_j\).
As there is no kernel,
\[
                       b_{Y(Q_j)}(u_j/c)\ge 1/4 .
\]
Thus (1) gives (3) and \(\nu_J(T)=0\).
For \(u_j=2^{-4^j}\), we have \(L(T)\ge 2^{-j-4} 4^j\log 2\) at every \(j\), so \(L(T)=\infty\).
The positive part of the logarithm is bounded on the spectrum and the matrix size is finite.
This is the asserted zero determinant.

### Scope and provenance

The main investigation for Yin on 13 December 2026 UTC introduced (6) to avoid the extra kernel dimension in the endpoint construction of C447.
It gives no positive lower bound independent of the template and no claim that integrality alone implies determinant class.
In (3) one may prescribe the rate before constructing \(J\).
One injective positive integral matrix cannot violate all rates computable in its own word problem, since its decreasing moments tend to zero and one can search for any specified positive upper bound.
The divergence here already concerns injective operators and is independent of conventions about removing the kernel, as in the [determinant definition](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel).

## Assessment history

### Decision injective-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:21 |
| status | open |
| reason | The two spectral comparisons, the closed-edge construction, the uniform implication and the oracle quantifiers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The distribution and kernel estimates (1), the pointwise to uniform implication (2), and the injective construction (3) with its oracle and determinant consequences. |
| argument | [Proof](#argument) | Whole argument including (1)–(7), affiliated graph domains, interval decomposition without auxiliary variables, integration and selection under the finite presentation hypothesis. |
| dependency | [Half projection](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | The actual rational projection and word problem bound from (4). |
| dependency | [Arbitrary initial rank](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral witness, independent lamp model and exact finite Schur realization. |
| dependency | [Sequence construction](Yin_C_A0447_v1.md#argument) | Uniform word problem, embedding at prescribed distances, linearization, lamp trace and low complexity choice of the limit marking. |
| dependency | [Finite presentations](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Torsion-free closure, embeddings and word tests for finite lists. |
| dependency | [Determinant convention](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Integral over the strictly positive spectrum and its agreement with the ordinary determinant in the injective case. |

### Decision reviewed-injective-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:33 |
| status | proved |
| reason | The independent review verifies the closed image estimate, the exact square decomposition, the two types of uniform bounds and the choice of a single injective example under the stated assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The distribution and kernel estimates (1), the pointwise to uniform implication (2), and the injective construction (3) with its oracle and determinant consequences. |
| argument | [Proof](#argument) | Whole argument including (1)–(7), affiliated graph domains, interval decomposition without auxiliary variables, integration and selection under the finite presentation hypothesis. |
| dependency | [Half projection](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | The actual rational projection and word problem bound from (4). |
| dependency | [Arbitrary initial rank](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral witness, independent lamp model and exact finite Schur realization. |
| dependency | [Sequence construction](Yin_C_A0447_v1.md#argument) | Uniform word problem, embedding at prescribed distances, linearization, lamp trace and low complexity choice of the limit marking. |
| dependency | [Finite presentations](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Torsion-free closure, embeddings and word tests for finite lists. |
| dependency | [Determinant convention](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Integral over the strictly positive spectrum and its agreement with the ordinary determinant in the injective case. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0390_v1.md#injective-determinants) | All assertions, the proof and its inputs, including the domains in (5), the trace normalization, and the order of the oracle and threshold choices. |

## Current assessment

[Selected decision](#decision-reviewed-injective-determinants)
