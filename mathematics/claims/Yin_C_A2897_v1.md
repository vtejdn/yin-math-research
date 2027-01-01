---
author: Yin
---

# An abelian part of the support in the two automorphism test

I obtained this estimate for Yin on 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The fourth moment test of [C2773](Yin_C_A2773_v1.md#statement) loses its decay if even one orbit stays in a small abelian group.
Here we keep a whole virtually abelian subgroup and test a long polynomial on that part, while still using the fourth moments outside it.
The action need not preserve the subgroup.

## Statement

### Orbit averages and small singular values

Let \(G\) be torsion-free and let the abstract free group \(F=\mathbb F(a,b)\) act by automorphisms.
Assume the stabilizer in \(F\) of each nonidentity element of \(G\) is cyclic, allowing the trivial subgroup.
Use positive words of length \(n\), with the first letter acting last, and set \(N=2^n\).
For any nonempty collection \(W\) of these words put
\[
             \theta=|W|/N,\qquad {\cal A}_W f=N^{-1}\sum_{w\in W}w f .
\]
This acts on group coefficients, also with matrix values.
Use regular left convolution, trace \(\mathrm t\) summed on matrix diagonals, and \(\|f\|_2^2=\mathrm t(f^*f)\).

If \(f\) has finite support off the identity, with at most \(M\ge1\) occupied elements in any single \(F\)-orbit, then
\[
          \boxed{\quad \|{\cal A}_W f\|_2
                    \le C_0(1+\log M)N^{-1/2}\|f\|_2 \quad}           \tag{1}
\]
for an absolute effective constant \(C_0\).
Here \(f_e=0\).

Take a positive contraction \(P\in M_k(\mathbb CG)\), with \(P_e\ge\delta I_k,\ \delta>0\), satisfying
\[
                    (aP)^2\le C P,\qquad (bP)^2\le C P,\qquad C\ge1.  \tag{2}
\]
Here \(aP,bP\) denote images under the automorphisms.
Put
\[
       p(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(P),\qquad S=\operatorname{supp}P\setminus\{e\}.
\]
For \(x\ne e\) define the orbit energy with multiplicities by
\[
       e_W(x)=N^{-3}\#\{(w_1,w_2,w_3,w_4)\in W^4:
                 w_1(x)^{-1}w_2(x)=w_3(x)^{-1}w_4(x)\}.
\]
For a subgroup \(H\le G\) let \(e_W(H)\) be the maximum of \(e_W(x)\) for \(x\in S\setminus H\), taken to be zero for an empty list.
Write \(Y=E_H P\), retaining just the labels in \(H\).

The matrix \(P\) is injective.
For **any** \(H\), \(Y\) is a positive injective contraction.
For an integer \(m\ge1\) put \(Z_m=(I-Y)^m\), let \(M_m\) be the maximum of one and the largest number of its occupied nonidentity labels on one \(F\)-orbit, and set \(u_m=\|Z_m\|_2^2\).
Whenever \(u_m\le1/16\), for all \(T\ge\log(4Cm)\),
\[
         N p(TN)\ \le\
         C_1\left(\theta^{-2}(1+\log M_m)^2u_m
                              +\theta^{-4}m^4 e_W(H)\right).           \tag{3}
\]
The constant \(C_1\) depends effectively only on \(k\) and \(|S|\).

If \(H\) is virtually abelian, there exist \(m_0,\beta>0\) and \(C_2<\infty\) such that at \(m\ge m_0\),
\[
         N p(TN)\ \le\
         C_2\left(\theta^{-2}(1+\log m)^2m^{-\beta}
                              +\theta^{-4}m^4 e_W(H)\right).           \tag{4}
\]
One may use the same conclusion whenever \(M_m\) grows at most polynomially in \(m\) and \(Y\) has a power upper bound on its small singular mass.

For the full set \(W_n\) of length \(n\), any estimate \(e_{W_n}(H)=O(2^{-\sigma n})\), \(\sigma>0\), in the setting of (4) gives
\[
             p(t)=O(t^{-1-\epsilon})\quad(t\ge1)                      \tag{5}
\]
for some \(\epsilon>0\).
In particular \(-\mathrm t\log P<\infty\).
For matrices \(P=AA^*/c^2\) with \(A\in M_k(\mathbb ZG)\) and integer \(c\ge\max(1,\|A\|_{\ell^1})\) bounding the total absolute coefficient sum, this gives a uniform effective finite lower bound on \(\mathcal P_G(A)\) when \(k,c,C\), an index bound for an abelian subgroup of \(H\), the decay exponent and the energy constant are fixed with effective bounds.

### Moving lamps

Use the set \(S_0=(1/2,0)+\mathbb Z^2\) with the translation action of \(\mathbb Z^2\).
For any torsion-free group \(B\), take
\[
      G=\left(\bigoplus_{S_0} B\right)\rtimes\mathbb Z^2,\qquad
      a=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
      b=\begin{pmatrix}1&0\\2&1\end{pmatrix}.                        \tag{6}
\]
Act by these matrices on the translation group and by the corresponding permutations on the lamps.
Then the stabilizer hypothesis holds and for \(H=\mathbb Z^2\) the energy estimate holds with \(\sigma=1\).
The energy constant needs only an upper bound on the number of occupied lamps in any one label of \(S\).
Consequently (5) holds for every \(P\) as in (2) with positive definite identity coefficient on this group, even though \(H\) itself is invariant.
Neither the one-class decay assumption in [C2774](Yin_C_A2774_v1.md#hypotheses-on-the-action) nor an exclusion of all finite orbits in [C2776](Yin_C_A2776_v1.md#a-necessary-finite-orbit) holds here.

In particular the identity
\[
               AA^*=\lambda\,a^{-1}(A)b^{-1}(A)^*,
                    \qquad |\lambda|>1                              \tag{7}
\]
is impossible for an injective finite square over \(\mathbb CG\) with these actions.
The result does not address arbitrary integral matrices on (6) without the two order inequalities.
The unrestricted torsion-free questions of A0006 v2 remain open.

## Argument

### Truncating the free group norm estimate

For the full set \(W_n\), the norm of the sum of the \(N\) permutation operators on the nonidentity elements is at most \((n+1)\sqrt N\).
Indeed the representation splits over the orbits \(F/J\) with \(J\) cyclic.
Choose one representative \(r_x\) at each coset.
Map each basis vector to the normalized indicator in \(\ell^2(F)\) of \(r_x I_l\), where \(I_l\) consists of the powers from \(-l\) through \(l\) of a generator of a nontrivial \(J\), or just the identity if \(J\) is trivial.
This is isometric.
For each fixed word \(w\) the discrepancy in intertwining its action on a fixed basis vector tends to zero, since \(wr_x=r_{wx}j\) for a fixed \(j\in J\) and translating \(I_l\) by \(j\) changes a vanishing fraction.
Apply this to a finite vector and the finite word set, then use density.
The bound on the regular sum is [Haagerup, Lemma 1.4](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain), since the words are distinct with free length \(n\).
For \(W\) a subcollection we may dominate by the full positive sum applied to the absolute coefficients, entry by entry.

Work on one orbit with scalar nonnegative coefficients \(f\).
Take \(l=\lceil 2\log_2(2M)\rceil\).
If \(n\le l\) the preceding bound suffices.
If \(n>l\), expand the squared norm of the full unnormalized sum as a sum over pairs of words.
The pairs having the same first \(n-l\) letters contribute at most \(2^{n-l}(l+1)^2 2^l\|f\|_2^2\) by the bound at \(l\).
For all other pairs let their maximal common prefix have length \(n-j\), with \(j>l\), leaving suffixes \(u,v\) of length \(j\) with different first letters.
For any two given input labels \(x,y\), equality \(u(x)=v(y)\) puts \(u^{-1}v\) in a single coset of a cyclic group, if any pair exists.
This reduced word of length \(2j\) determines the two suffixes.
There are at most \(4j+1\) possibilities, since all such words in the coset are at mutual distance at most \(4j\), and the free length of a power with exponent \(m\) of a nonidentity generator is at least \(|m|\) by cyclic reduction.
After dividing by \(N\) this part of the squared norm costs at most
\[
              \sum_{j>l}(4j+1)2^{-j}\|f\|_1^2
                      \le M\|f\|_2^2\sum_{j>l}(4j+1)2^{-j}
                      \le C'\|f\|_2^2
\]
with absolute effective \(C'\).
Dividing once more by \(N\) and adding the squares across entries and orbits proves (1).

### Testing the remaining labels

As in [C2773](Yin_C_A2773_v1.md#making-the-fourth-moment-large), (2) and operator monotonicity of the square root give \(wP\le C P^{1/N}\) for each such word.
For \(Q=\mathbf1_{[0,e^{-TN}]}(P)\) this gives
\[
                        \mathrm t(Q{\cal A}_W P)\le
                                      \theta C e^{-T}\mathrm t Q .     \tag{8}
\]
First take the full word list and a fixed \(T\) so large that \(C e^{-T}\le\delta/2\).
The pairing with \(P_e\) is at least \(\delta\,\mathrm t Q\).
Cauchy–Schwarz and (1) for \(P-P_e\) give \(\mathrm t Q=O(1/N)\), including when \(S\) is empty.
This proves injectivity.
The compression of \(P\) to \(\ell^2(H)^k\) is \(Y\) there, so \(Y\) is positive, contractive and injective since its quadratic form is positive on every nonzero vector.
The same is true over \(G\) by right cosets.

Suppose \(\mathrm tQ>0\).
For \(x\in S\setminus H\), the fourth power of the trace norm of order four of \(N^{-1}\sum_{w\in W}w(x)\) with the scalar group trace is \(e_W(x)/N\).
This follows by expanding the square of the Gram matrix and taking the identity coefficient.
The numerical matrix \(P_x\) has norm at most one by compression to group coordinates.
Consequently
\[
 \left|\frac{\mathrm t(Q {\cal A}_W(P-Y))}{\theta\,\mathrm t Q}\right|
       \le \frac{|S| k^{1/4}}\theta
                \left(\frac{e_W(H)}{N\,\mathrm t Q}\right)^{1/4}.     \tag{9}
\]
For each term \(Z\), the pairing estimate used here follows by applying Cauchy–Schwarz twice,
\[
         |\mathrm t(Q Z)|^2\le(\mathrm tQ)\,\mathrm t(Q Z Z^*)
              \le(\mathrm t Q)^{3/2}\big(\mathrm t((Z Z^*)^2)\big)^{1/2}.
\]
If the bound in (9) exceeds \(1/(4m)\), we have (3) from its last term.
Otherwise (8) gives \(\mathrm t(Q{\cal A}_W Y)\le\theta\,\mathrm t Q/(2m)\).
Since \((1-y)^m\ge1-my\) on the unit interval,
\[
                  \mathrm t(Q{\cal A}_W Z_m)\ge \theta\,\mathrm t Q/2.
\]
The identity coefficient of \(Z_m\) has operator norm at most \(\sqrt{u_m}\le1/4\) by the sum of the squares of all coefficients.
Subtract its contribution to the pairing and use (1) for the other terms to get
\[
                  \frac{\theta}{4}\mathrm t Q
                  \le \sqrt{\mathrm t Q}\, C_0(1+\log M_m)
                                             \sqrt{u_m/N}.
\]
This proves (3), for instance with \(C_1=16 C_0^2+4^4 k|S|^4\).
The two uses of positivity, before taking the orbit average and in the polynomial, allow \(W\) to be selected after seeing the labels.

### Decay and its uniformity

Suppose \(H\) has an abelian subgroup \(H_0\) of index \(j\).
Restriction in left coset coordinates, as in [C2896 (1)](Yin_C_A2896_v1.md#full-restriction), multiplies the spectral measure by \(j\) and increases the matrix size and the number of terms by at most that factor.
Each product of at most \(m\) original group labels can be read from its action on the identity coset, recording the final coset and the product of at most \(m\) transition labels in \(H_0\).
The latter commute, and there are at most \(j(|S|+1)\) possible transition labels.
Thus \(M_m\le j(m+1)^{j(|S|+1)}\).

Apply [C1746 (2)](Yin_C_A1746_v1.md#statement) to the restricted matrix on the torsion-free abelian group, using no free letters.
One may adjoin an unused free factor by direct product, preserving the regular law.
It gives \(\mathrm t\mathbf1_{[0,x]}(Y)\le C_3 x^\beta\) on the unit interval since the kernel is zero.
We may decrease \(\beta\) to at most one.
The estimate \((1-y)^{2m}\le e^{-2my}\) and integration against this spectral law give
\[
          u_m\le k e^{-2m}+C_3 m^{-\beta}\int_0^{2m}(v/2)^\beta e^{-v}\,dv
                     \le C_4 m^{-\beta}.
\]
This proves (4), also under the two direct growth and spectral hypotheses.

For (5) take \(m=\lceil 2^{\sigma n/8}\rceil,\ T=\log(4Cm)\) in (4).
We get
\[
             p(T2^n)\le C_5 (1+n)^2
                  2^{-(1+\min\{\beta\sigma/8,\sigma/2\})n}
\]
for all sufficiently large \(n\).
The successive arguments have bounded ratio and are \(O((1+n)2^n)\), so monotonicity proves (5) with, for example, half the displayed excess exponent.
The tail integral gives the negative logarithm.

For the specified integral inputs \(|S|\le c^2\) by counting the products of coefficients.
There are boundedly many terms with coefficients of bounded integer numerator and denominator after restriction of \(Y\).
Therefore the exponent and constants in C1746 can be chosen effectively from finitely many expression shapes and rational coefficient choices.
The transition count and all preceding estimates are then uniform.
One can bound the integral up to \(T2^n\) at the first chosen \(n\) with \(m\ge m_0\) by \(kT2^n\), and the rest by summing the last estimate times the consecutive interval lengths.
Polar decomposition gives \(\mathcal P_G(A)=k\log c+\tfrac12\mathrm t\log P\), as in [C2773](Yin_C_A2773_v1.md#determinants).

### Counting the lamps

Both matrices in (6) preserve \(S_0\) and respect its translation law, so give automorphisms of \(G\).
The group \(G\) is torsion-free by projection to the translation factor and then evaluation of each lamp separately in the kernel.
The two matrices freely generate by the [two domains in C2856](Yin_C_A2856_v1.md#size-of-the-exceptional-summand), the Sanov pair in [Morris, Exercises 4.9, 4–5](../literature/pdf/Mor15.pdf#page=92).
In \(\operatorname{SL}_2(\mathbb Z)\) the stabilizer of any nonzero rational vector is cyclic, since one can clear denominators, take the primitive vector in that direction and complete it to an integral basis of determinant one.
The stabilizer then acts by integral shears.
In particular at most two positive words of any given length send a fixed nonzero rational vector to a given point by the [cyclic coset bound](Yin_C_A2773_v1.md#cyclic-stabilizers).

If the translation part of a group label is nonzero this proves the required cyclic stabilizer at once.
If the translation vanishes and the lamp support is a nonempty finite \(V\), the stabilizer preserves \(V\), which contains no zero vector.
Its subgroup fixing \(V\) pointwise has finite index and is cyclic.
If the latter subgroup is trivial the stabilizer is finite and hence trivial.
Otherwise it is normal in the stabilizer, which must preserve its axis on the free Cayley tree and is therefore cyclic, by the same argument in C2773.

For a label \(x=(f,c)\) outside the translations, let \(V\) be the nonempty support of \(f\), and write \(x_i=w_i(x)=(f_i,c_i)\).
The support of \(f_i\) is \(w_i V\).
If \(c=0\) and \(x_1^{-1}x_2=x_3^{-1}x_4\), the graph on the four indices joining intersecting supports has no isolated vertex.
Otherwise at a site of that isolated support a single nontrivial group element would equal the identity.
There are at most two components.
For each possible spanning forest choose one root word per component, with at most \(N\) choices each.
Along an edge the word at the next vertex has at most \(2|V|^2\) choices, by specifying the two sites of \(V\) with the same image and using the cyclic coset bound.
This gives \(O_{|V|}(N^2)\) quadruples.

Now suppose \(c\ne0\).
If \(w_1 V,w_2 V\) meet there are at most \(2|V|^2 N\) choices for this pair.
Since
\[
                         c_4-c_3=c_2-c_1,                             \tag{10}
\]
choosing the third word gives at most two fourth words.
For a disjoint first pair fix any site \(s\) of the nonidentity lamp part of \(x_1^{-1}x_2\).
In the product convention \((f,c)(h,d)=(f\cdot h(\,\cdot-c),c+d)\), the lamp part of \(x_3^{-1}x_4\) is that of \(f_3^{-1} f_4\) translated by \(-c_3\).
Thus for some \(v\in V\) one has
\[
                  s=w_3(v-c)\quad\text{or}\quad
                  s=w_4(v-c)+c_4-c_3.
\]
Here \(v-c\in S_0\) is nonzero and the displacement in (10) is prescribed.
There are at most \(4|V|\) choices of one of the two words together with its index.
The other then has at most two choices by (10).
This again gives \(O_{|V|}(N^2)\) quadruples, proving the claimed energy bound.
No relation tests in the lamp group were used.

Finally under (7), \(P=AA^*/\max(1,\|AA^*\|)\) satisfies (2) with \(C=|\lambda|^2\), has positive definite identity coefficient and obeys
\(\liminf_{t\to\infty}t p(t)\ge k\log|\lambda|\) by [C2771](Yin_C_A2771_v1.md#the-gram-equation) as in C2773.
This contradicts (5).

## Current assessment

[Selected decision](#decision-reviewed-orbit-averages)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T09:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit averages for arbitrary word subsets, the tail inequality with an exceptional subgroup, effective integral bounds in the virtually abelian case, the moving lamps and the exclusion of (7). |
| argument | [Argument](#argument) | Truncation by suffix lengths, cyclic stabilizers, the fourth moment pairing, the long polynomial inside the subgroup, finite-index uniformity and the moving lamp count. |
| dependency | [Haa79](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Lemma 1.4 for a homogeneous sum on the free group. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Power decay at zero for finite matrices over torsion-free abelian groups and effectivity for rational coefficients. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Order bounds and the necessary lower spectral mass in the scaled Gram identity. |
| dependency | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | The order iteration, cyclic cosets, the free group axis argument and determinant normalization. |
| dependency | [C2856](Yin_C_A2856_v1.md#decision-reviewed-nine-terms) | Freeness of the two integer shears, with the attribution to Morris there. |
| dependency | [C2896](Yin_C_A2896_v1.md#decision-reviewed-output-divisibility) | The finite index change of regular spectral measure from (1). |
| support | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Comparison with the abelian class probability hypothesis. |
| support | [C2776](Yin_C_A2776_v1.md#decision-reviewed-qualitative-orbit) | Comparison with the necessary finite orbit. |

### Decision reviewed-orbit-averages

| Field | Value |
| --- | --- |
| date | 2027-01-01T09:08 |
| status | proved |
| reason | The review verifies the averaging bound, the tail estimate and the lamp count under the two order inequalities. The estimate over a word subset retains the full word normalization. The application allows a fixed abelian class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Orbit averages for arbitrary word subsets, the tail inequality with an exceptional subgroup, effective integral bounds in the virtually abelian case, the moving lamps and the exclusion of (7). |
| argument | [Argument](#argument) | Truncation by suffix lengths, cyclic stabilizers, the fourth moment pairing, the long polynomial inside the subgroup, finite-index uniformity and the moving lamp count. |
| dependency | [Haa79](../audits/literature/DR97/Yin_U005.md#haagerup-inequality-accepted-for-the-analytic-chain) | Lemma 1.4 for a homogeneous sum on the free group. |
| dependency | [C1746](Yin_C_A1746_v1.md#decision-reviewed-central-markings) | Power decay at zero for finite matrices over torsion-free abelian groups and effectivity for rational coefficients. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Order bounds and the necessary lower spectral mass in the scaled Gram identity. |
| dependency | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | The order iteration, cyclic cosets, the free group axis argument and determinant normalization. |
| dependency | [C2856](Yin_C_A2856_v1.md#decision-reviewed-nine-terms) | Freeness of the two integer shears, with the attribution to Morris there. |
| dependency | [C2896](Yin_C_A2896_v1.md#decision-reviewed-output-divisibility) | The finite index change of regular spectral measure from (1). |
| support | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Comparison with the abelian class probability hypothesis. |
| support | [C2776](Yin_C_A2776_v1.md#decision-reviewed-qualitative-orbit) | Comparison with the necessary finite orbit. |
| review | [R2886](../audits/reviews/Yin_R_A2886_v1.md#finding) | Independent review of the entire statement and argument, with the normalization, uniform constants, the cited inputs and the lamp example. |

Use \(W\) as a subset of the formal words, with distinct words having the same image counted separately.
In (4) keep \(T\ge\log(4Cm)\) as in (3).
For an effective uniform lower bound the energy constant controls all lengths, or one needs a uniform effective threshold with control of the earlier lengths.
An asymptotic estimate with unknown threshold gives only the individual conclusion.
