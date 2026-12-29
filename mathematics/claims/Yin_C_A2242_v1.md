---
author: Yin
---

# Three columns require nontrivial conjugation on the common coefficients

I obtained this obstruction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It applies to the array from the descending subgroups in [C2236](Yin_C_A2236_v1.md#choosing-the-entries-in-the-descending-subgroups).
At width three the intersection of those subgroups cannot be trivial.
In fact the common coefficients cannot all lie in a central subgroup of the first selected group.
The decisive constraint comes from selfadjointness **after compression**.
A matrix with an extra row and column of blocks keeps the resulting obstruction over the rational group ring.

## Statement

### Two moving labels

Take an infinite signed Gram string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) in a torsion-free group \(G\).
Use \(A_j=I-T_j\) of width \(k\), \(I-T_j^2=A_{j+1}^*D_j A_{j+1}\) and the uniform chain \(H_j\) of [C2075 (4)–(5)](Yin_C_A2075_v1.md#the-iteration).
Write
\[
           H_\infty=\bigcap_{j\ge0}H_j,\qquad X_j=E_{H_j}T_j,
\]
where \(E_{H_j}\) deletes the other coefficients.
The sign \(\chi_j\) is odd on the labels of \(T_j\) and trivial on \(H_{j+1}\).
Use regular left convolution and summed regular traces \(\mathrm t\).
All logarithms of singular values in this result omit zero.

Take the construction of the second array of [C2236](Yin_C_A2236_v1.md#single-group-elements-in-every-entry), including its choice of coset representatives.
Thus the top block of \(R_j\) is \(I-X_j\).
The remaining blocks come from the individual other left cosets of \(H_j\) in \(A_j\), multiplied on the left by the inverse of an occupied label of each coset and padded by zeros.
Suppose the selection in C2236 gives **three classes** on an infinite index set \(J\), counting the identity class.
Then there are two odd representatives \(g_j,h_j\in H_j\) and fixed rational group-ring matrices \(B_1,B_2,C\) over \(H_\infty\) such that
\[
 R_j=\binom{I-X_j}{C},\qquad X_j=g_j B_1+h_j B_2
                                      \qquad(j\in J).                \tag{1}
\]
Each of \(g_j,h_j,g_j^{-1}h_j\) takes pairwise distinct values as \(j\) varies.
The lower block \(C\) can be zero.

### A normal subgroup carrying the fixed coefficients

Let \(K\le H_\infty\) contain all labels of \(B_1,B_2,C\).
Suppose \(K\) is normalized by \(g_j,h_j\) for the selected indices, restricting to any infinite subset as necessary.
Use either of the following hypotheses on \(K\).

* Every square integral matrix over \(K\) has nonnegative omitted-zero logarithm.
  This includes sofic \(K\) by [C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes).
* The division closure of \(\mathbb Q K\) in the affiliated algebra is a division ring, and every injective integral square matrix over \(K\) has finite logarithm.

Write \(P=\pi_{\ker C}\).
The following conclusions hold at every selected index.

1. \(P\ne0\) and \(H_j=\langle K,g_j,h_j\rangle\).
   The quotient \(H_j/K\) is not virtually abelian.
   In particular the normalization hypothesis gives normality in the whole of \(H_j\).
2. Write \(u,v\) for the images of \(g_j,h_j\), interchanging the two names at this index if necessary.
   Then
   \[
        \operatorname{ord}(u)=4,\qquad \operatorname{ord}(uv)=2,
                      \qquad v^4\ne1.                              \tag{2}
   \]
   The support of \(P X_j^2 P\) in \(H_j/K\), meaning the cosets with nonzero Fourier part, is **exactly**
   \[
                           \{u^2,uv,vu\}.                           \tag{3}
   \]
   The three elements are distinct involutions and generate a subgroup which is not virtually abelian.
   Its preimage in \(H_j\) carries a square integral matrix \(W_0\) with
   \[
          \liminf_{t\to\infty}t\,\mathrm t\,
                    \mathbf1_{(0,e^{-t}]}(|W_0|)>0.                 \tag{4}
   \]
3. The pairs of automorphisms of \(K\) given by conjugating by \(g_j,h_j\), in the **fixed** order of (1), are pairwise distinct.
   Even their values on a finite set of labels and the corresponding compositions are constrained as specified in the proof.
   The image of \(H_{j_0}\) on \(K\) by conjugation for the first selected index \(j_0\) has no locally indicable subgroup of finite index.

In particular this excludes a subgroup \(K\) as above central in \(H_{j_0}\), or abelian of rational rank at most two and normalized as above.
These last exclusions require no rank or determinant hypothesis beyond the indicated group properties.
A trivial intersection \(H_\infty\) is excluded by taking \(K=1\).
If \(H_\infty\) is normal in \(H_{j_0}\) and satisfies either hypothesis, the quotient by it must have the torsion in (2), even though the original group is torsion-free.

This does not treat the first array of C2236 in general.
It leaves open nonnormal intersections, the remaining actions on the coefficients, larger widths and the determinant questions in general.

## Argument

### Errors on the first small space

Put \(p_t=\mathbf1_{[0,e^{-t}]}(|A_0|)\).
By [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length), \(\mathrm t(p_t)\asymp1/t\) as \(t\to\infty\).
For a bounded matrix \(U\) with \(k\) inputs say \(U\) belongs to \(\mathcal I\) if for some \(\delta>0\) there are projections \(p_t'\le p_t\) with
\[
             \mathrm t(p_t-p_t')=o(1/t),\qquad
                   \|U p_t'\|\le e^{-\delta t}                       \tag{5}
\]
for all sufficiently large \(t\).
The matrices can have any finite number of rows.
This condition is closed under finite sums, stacking and bounded left multipliers, by intersection of the subprojections with addition of the codimension losses and by decreasing \(\delta\).
The identity does not belong to \(\mathcal I\).

If \(VU\in\mathcal I\) and \(V\) has finite omitted-zero logarithm, then
\[
                       (I-\pi_{\ker V})U\in\mathcal I.               \tag{6}
\]
Indeed the projection of \(|V|\) on \((0,e^{-\delta t/2}]\) has trace \(o(1/t)\) since this decreasing positive tail is integrable.
Further restrict (5) for \(VU\) to the kernel of that projection times \(U\).
The cost is at most the trace of the projection, and (5) for the new product follows with exponent \(\delta/2\).
In particular a difference of two distinct group elements acting diagonally can be canceled on the left, by injectivity and the finite logarithm of \(1-g\) for a nonidentity \(g\) of infinite order.
These facts follow by circle integration on its cyclic subgroup.

Each \(A_j\) lies in \(\mathcal I\).
In fact \(a\|A_{j+1}v\|^2\le L\|A_jv\|\|v\|\), with the fixed lower Gram bound \(a>0\) and norm bound \(L\) on \(I\pm T_j\) in C2074.
Thus each fixed level has exponential decay on the whole \(p_t\).
By [C2075](Yin_C_A2075_v1.md#the-iteration) the positive forms
\[
              R_j^*R_j=E_{H_j}(A_j^*A_j)
\]
are uniformly comparable to \(A_j^*A_j\), so each \(R_j\in\mathcal I\) as well.
They are injective and have divergent logarithm after clearing denominators.

### The two odd classes

All nonidentity labels of the top block of \(R_j\) are odd.
All labels of the other blocks are even since they are ratios of two odd labels.
The latter ratios are in \(H_j\) even if the two individual labels are outside \(H_j\), and the character on the full support subgroup gives the indicated signs.
The class of each representative consists of its left translate of fixed labels in \(H_\infty\), by the constant-ratio selection of C2236.
Hence each class has one sign at each level, with the same positions and numerical coefficients throughout.
There is an odd label in the top block by C2075.

If there were just one odd class, we would have \(I-g_j B_1\in\mathcal I\) for all selected \(j\).
Subtract at two indices and cancel the difference of distinct group elements by (6).
This would give \(B_1\in\mathcal I\) and then \(I\in\mathcal I\).
Thus the two nonidentity classes are odd, leaving the other blocks constant and proving (1).
The three distinctness properties are exactly those of C2236.

### Groups with virtually abelian quotient

Under either hypothesis on \(K\), every rational group-ring matrix over a group \(L\) containing \(K\) normally with finitely generated virtually abelian quotient has finite omitted-zero logarithm.
For the second hypothesis take the preimage of a finite-index free abelian subgroup of the quotient and apply the locally indicable extension and finite-index conclusions of [C513](Yin_C_A0513_v1.md#statement) over \(\mathbb Q\).
Passing between integral and rational matrices only costs a scalar, and rectangular matrices may be tested by their square Grams.

For the first hypothesis use the ordinary coset comparison underlying [C695](Yin_C_A0695_v1.md#products-and-coset-actions).
Here are details for this case.
Take a finite-index normal free abelian subgroup of the quotient, by taking a free abelian subgroup of finite index in a finitely generated abelian subgroup of finite index and intersecting the finitely many conjugates.
There are finite nonempty sets in the quotient with boundary fraction tending to zero under each fixed left multiplication.
Indeed take boxes in integer coordinates in the free abelian subgroup and put their left translates at representatives of the finitely many cosets.
Left multiplication permutes these boxes up to fixed translations in their coordinates.
The finite quotient case allows the whole quotient.

For an integral square matrix compress both sides to the union of the corresponding left cosets of \(K\) in \(L\).
In coset coordinates this is an integral matrix over \(K\) with the same uniform norm bound as the original.
With the summed trace divided by the number of cosets, the singular laws converge weakly to the original law.
Each fixed moment of the Gram matrix agrees on all diagonal positions except a fraction tending to zero, since there are only finitely many intermediate cosets per starting point for the words in that moment.
The diagonal traces at the good positions are the original ones by right translation.
Polynomial approximation on the common compact interval gives the convergence.
The logarithm with value zero assigned at zero is upper semicontinuous and bounded above there.
Its integral in the limit is at least the upper limit of the compressed integrals, for instance by decreasing continuous majorants.
Hence the integral is nonnegative, giving the assertion as before.
In particular the first hypothesis holds for any abelian \(K\), by starting over the trivial group on each finitely generated support subgroup.
Over the trivial group the product of the positive squared singular values of an integral matrix is a positive integer by the characteristic polynomial, with the empty product one.

By the recursive definition in C2075, \(H_j\) is generated by the labels of \(E_{H_j}(A_j^*A_j)=R_j^*R_j\), also for \(j=0\).
Indeed the generating intersection at step \(j\) is contained in the subgroup it generates, and this subgroup is contained in the subgroup used for the intersection.
By (1) these labels lie in \(\langle K,g_j,h_j\rangle\), which itself lies in \(H_j\).
This gives equality and proves normality of \(K\) there.
Since \(R_j\) has divergent logarithm, \(H_j/K\) cannot be virtually abelian.
Also \(C\in\mathcal I\) has finite omitted-zero logarithm over \(K\).
Therefore \(I-P\in\mathcal I\) by (6), so \(P\notin\mathcal I\) and \(P\ne0\).

### What survives compression

Fix a selected \(j\) and omit this index.
Since the exterior components in (1) annihilate \(P\), we have \(TP=XP\).
Since \(X,P\) are over \(H_j\), bimodularity gives
\[
            E_{H_j}(T^2 P)=E_{H_j}(T X P)=X^2 P,\qquad
            P(I-X^2)P=P E_{H_j}(I-T^2)P.                            \tag{7}
\]
The right side is positive and injective on the range of \(P\).
Indeed \(I-T^2\) is the Gram of the next injective \(A_{j+1}\) with a positive boundedly invertible middle factor.
Its compression to the subgroup is injective by strict positivity of the quadratic form on every nonzero vector, and inclusion back by right cosets preserves this.
No selfadjointness of \(X\) is assumed.

Write \(\Lambda=H_j/K,\ u=gK,\ v=hK\) and
\[
    S=\operatorname{supp}_\Lambda(PX^2P)
                    \ \subseteq\ \{u^2,uv,vu,v^2\}.
\]
Each Fourier part on a coset of the normal subgroup is well defined by subgroup expectation after translation.
Only the four indicated terms can occur since \(P\) is over \(K\).
By (7), \(S=S^{-1}\).
We show that the preimage \(L\) of \(\langle S\rangle\) in \(H_j\) already carries (4).

Retain just the cosets in \(S\) of the finite sum \(X^2\), denoting the result by \(Z_0\).
Set
\[
        Z=I-Z_0,\qquad W=\begin{pmatrix}Z&C^*\\ C&0\end{pmatrix}.
\]
These are rational group-ring matrices over \(L\).
Since multiplication by \(P\) on either side keeps each coset within itself,
\[
                 PZP=P(I-X^2)P.
\]
Also \(I-X^2\in\mathcal I\) since \(I-X\in\mathcal I\).
As \(I-P\in\mathcal I\), the displayed compression belongs to \(\mathcal I\).
In particular, for some \(\delta>0\) the positive spectral mass of \(PZP\) on \((0,2e^{-\delta t}]\) is at least \(c/t\) for large \(t\), with \(c>0\).
To see this intersect the two good input projections in (5) for \(I-P\) and \(PZP\), using the smaller exponent.
Mapping this intersection by \(P\) preserves its dimension since \(P\) is bounded below there by \(1-e^{-\delta t}\).
On the image the compression has norm at most \(2e^{-\delta t}\).
The spectral dimension comparison on the range of \(P\), where the compression has no kernel, proves the assertion.

The kernel of \(W\) is precisely \(0\oplus\ker C^*\).
In fact the lower equation first puts the upper input in \(P\), and compressing the upper equation by \(P\) then forces that input to vanish.
For \(x\) in the indicated low spectral space in \(P\), lift it to
\[
                  \big(x,-(C^*)^\dagger (I-P) Z x\big).
\]
Here the dagger is the affiliated inverse between kernel complements, zero on the orthogonal complement of the closed range.
Use a bounded spectral truncation of the dagger, restricting first to those \(x\) for which \((I-P)Zx\) lies in its bounded input cut.
For each fixed \(t\) one may retain at least half the dimension of the low space, since the rank of the discarded projection tends to zero as the truncation bound grows.
On this restriction \(C^*(C^*)^\dagger\) acts as \(I-P\).
The lift is bounded and bounded below by one in norm ratio, has closed image orthogonal to the kernel of \(W\), and gives output \((PZP x,0)\).
This proves (4) by singular value comparison, rescaling the real depth and clearing a common positive integer denominator in \(W\) to obtain \(W_0\).
Since the resulting logarithm diverges, \(\langle S\rangle\) is not virtually abelian by the preceding group comparison.

### Four products and inversion

For clarity we give the group calculation.
Since \(\langle u,v\rangle\) is not virtually abelian, the four products \(u^2,uv,vu,v^2\) are distinct.
Indeed equality would force commutation, equality of the generators or \(u^2=v^2\).
In the last case the common square is central, and the quotient by its cyclic group is generated by two involutions or identities.
That quotient has a cyclic subgroup of index at most two, whose preimage is abelian.
The same reasoning rules out \(u^2=v^{-2}\).

An inverse-closed subset of at most two elements generates a cyclic group or a group generated by at most two involutions.
Thus \(S\) contains at least three products and in particular a square, say \(u^2\).
Its inverse cannot be either mixed product, which would give \(v=u^{-3}\), or \(v^2\) as just seen.
Thus \(u^4=1\).
Every mixed product in \(S\) is likewise its own inverse, since for the two mixed products to be inverses would give \(u^2=v^{-2}\).
Consequently \((uv)^2=1\).

If \(v^4=1\) too, put \(x=v u^{-1}\) and \(x_i=u^i x u^{-i}\) with indices modulo four.
From \((uv)^2=1\) we get \(x_1 x_3=1\) and hence \(x_{i+2}=x_i^{-1}\).
From \(v^4=1\) we get \(x_0 x_1 x_2 x_3=1\), so \(x_0,x_1\) commute.
They generate an abelian normal subgroup with cyclic quotient of order dividing four.
This is excluded, so \(v^4\ne1\) and \(v^2\) cannot belong to \(S\).
This gives (3).
None of the three elements can be the identity since the remaining two involutions would then generate a virtually cyclic group.
This proves (2).

### Why a repeated pair of conjugations is impossible

Return to the fixed order in (1), and put \(s_{1,j}=g_j,\ s_{2,j}=h_j\).
For \(U\in M_k(\mathcal N(K))\) use the maps
\[
        F_{a,j}(U)=s_{a,j}^{-1} U s_{a,j} B_a,\qquad a=1,2.
\]
Because \(I-X_j\in\mathcal I\) we have
\[
        U-g_j F_{1,j}(U)-h_j F_{2,j}(U)\in\mathcal I .              \tag{8}
\]
Suppose at two different levels \(j,l\) both values \(F_{a,j}(U)=F_{a,l}(U)\) agree.
If one of these values belongs to \(\mathcal I\), subtract (8) at the two levels and cancel the difference of distinct labels multiplying the other value, by (6).
It follows that the other value and hence \(U\) both belong to \(\mathcal I\).

In fact the following list of matrices distinguishes any two selected levels.
\[
      F_{a,j}(P),\qquad F_{b,j}(F_{a,j}(P)),\qquad a,b\in\{1,2\}.   \tag{9}
\]
Otherwise apply the preceding observation at such a pair.
By (3) at level \(j\), one of the two square cosets is absent, say the one for \(s_{a,j}\).
The four cosets are distinct, so
\[
                  P s_{a,j} B_a s_{a,j} B_a P=0 ,
       \qquad      F_{a,j}(F_{a,j}(P))P=0 .
\]
Since \(I-P\in\mathcal I\), this puts the double iterate in \(\mathcal I\).
The observation applied first to \(U=F_{a,j}(P)=F_{a,l}(P)\) and then to \(U=P\) gives \(P\in\mathcal I\), a contradiction.
The data in (9) are determined by the two conjugations on the finite labels of \(B_1,B_2,C\) and their ordered compositions of length two on the labels of \(C\).
Indeed the conjugated projection is the kernel projection of the conjugated matrix.
Here we use the convention \(U\mapsto s^{-1}Us\) for each of the two maps.
In particular the ordered pairs of automorphisms cannot repeat.

Now use ordinary conjugation \(s\mapsto(U\mapsto sUs^{-1})\) as a homomorphism on \(H_{j_0}\).
Suppose its image has a locally indicable subgroup of finite index.
Among the infinitely many pairs of images of \(g_j,h_j\), take three pairs lying in the same pair of right cosets of this subgroup.
The subgroup generated by (2) of [C2239](Yin_C_A2239_v1.md#statement) for these three rows, with first label one, has finite abelianization.
Its conjugation image lies in the locally indicable subgroup and is finitely generated.
Thus this image must be trivial, so the three pairs agree.
This contradicts (9).

If \(K\) is central in \(H_{j_0}\), it is abelian and the action is trivial.
If \(K\) is abelian of rational rank at most two, its torsion-freeness makes the action on \(\mathbb Q\otimes_{\mathbb Z} K\) faithful as a representation of the conjugation image.
It factors through \(H_{j_0}/K\).
In dimension at most two over \(\mathbb Q\), a matrix of order dividing four has square \(I\) or \(-I\), by the factorization of \(z^4-1\) and irreducibility of \(z^2+1\).
By (2) the quotient is generated by \(u,uv\), so the image modulo scalar signs is generated by at most two involutions.
It is virtually cyclic, and the same is true before dividing by the finite kernel, by lifting a generator of a cyclic subgroup of finite index.
Every virtually cyclic group has a locally indicable subgroup of finite index.
This final contradiction proves the exclusions.

## Current assessment

[Selected decision](#decision-reviewed-common-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:00 |
| status | open |
| reason | The proposed obstruction awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two odd representatives, the normal subgroup conditions, the three surviving cosets, the conjugation test and the exclusions. |
| argument | [Argument](#argument) | Errors on the small space, determinant inheritance, compressed selfadjointness, lifting off the kernel, inversion and repeated conjugations. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed identities, Gram bounds, injectivity and the initial spectral mass. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Uniform chain, generation, odd labels and comparison with the compressed forms. |
| dependency | [C2236](Yin_C_A2236_v1.md#decision-reviewed-common-band) | Selection of representatives on the descending groups, fixed coefficient blocks and the distinct ratios. |
| dependency | [C2239](Yin_C_A2239_v1.md#decision-reviewed-ratio-subgroups) | Finite abelianization on any three rows of this array. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Extension by a locally indicable quotient and the finite-index result for the second hypothesis. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative integral logarithms for sofic groups. |
| support | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Comparison with the coset argument for amenable quotients. |

### Decision reviewed-common-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:03 |
| status | proved |
| reason | The two odd classes force a selfadjoint compressed square. Lifting its small positive spectrum and separating the four cosets gives the stated group and conjugation obstructions, independently checked in R2207. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two odd representatives, the normal subgroup conditions, the three surviving cosets, the conjugation test and the exclusions. |
| argument | [Argument](#argument) | Errors on the small space, determinant inheritance, compressed selfadjointness, lifting off the kernel, inversion and repeated conjugations. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed identities, Gram bounds, injectivity and the initial spectral mass. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Uniform chain, generation, odd labels and comparison with the compressed forms. |
| dependency | [C2236](Yin_C_A2236_v1.md#decision-reviewed-common-band) | Selection of representatives on the descending groups, fixed coefficient blocks and the distinct ratios. |
| dependency | [C2239](Yin_C_A2239_v1.md#decision-reviewed-ratio-subgroups) | Finite abelianization on any three rows of this array. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Extension by a locally indicable quotient and the finite-index result for the second hypothesis. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Nonnegative integral logarithms for sofic groups. |
| support | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Comparison with the coset argument for amenable quotients. |
| review | [R2207](../audits/reviews/Yin_R_A2207_v1.md#finding) | Full conditional statement and argument including the two determinant hypotheses, the compression and lift, the quotient and the conjugation tests. |
