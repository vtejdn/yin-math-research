---
author: Yin
---

# Fourth moments on words of comparable probability for groups with finite abelianization

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route) on 1 January 2027 UTC, I tested the weighted reduced words suggested by [C2344](Yin_C_A2344_v1.md#the-rate-for-two-and-three).
Unlike the binary words of C2942, these words do not all have the same number of letters.
Conditioning on the count of each letter allows the suffixes to be changed without changing probability.
It also gives control of signed relations in the acting group.

## Statement

### Words and probabilities

Let a group \(F\) with finite abelianization be generated **as a group** by a finite alphabet \(\Sigma\) with at least two letters.
Assign each letter a probability \(p_s>0\), with sum one.
Use formal words \(w\) in these letters, including the empty word, with the rightmost letter acting first.

**Definition.**
Set
\[
  \ell_s=-\log p_s,\qquad
  \ell(w)=\sum_{s\in\Sigma}\ell_s m_s(w),\qquad
  p(w)=e^{-\ell(w)},\qquad
  \mathcal W_r=\{w:r\le\ell(w)\le r+C\},                               \tag{1}
\]
where \(m_s(w)\) counts the occurrences of \(s\) and \(C\ge\max_s\ell_s\) is fixed.
Put \(N=e^r\) for \(r\ge0\).
The words in \(\mathcal W_r\) are counted separately even if their actions agree.

Let \(F\) act by automorphisms on a torsion-free discrete group \(\Gamma\), with \(D\le\Gamma\) carried into itself by the letters.
Assume that for each fixed \(z\in D\setminus\{1\}\) and \(\eta>0\) there is \(c(z,\eta)>0\) such that
\[
   U\subseteq\mathcal W_r,\qquad |U|\ge\eta N
           \quad\Longrightarrow\quad
      |\{w(z):w\in U\}|\ge c(z,\eta)N .                               \tag{2}
\]

### Counting products

Fix \(x\in D\setminus\{1\}\) and \(b<\infty\).
For \(U\subseteq\mathcal W_r\) such that each image of \(x\) occurs at most \(b\) times on \(U\), the number of ordered quadruples in \(U^4\) with
\[
            w_1(x)^{-1}w_2(x)=w_3(x)^{-1}w_4(x)                       \tag{3}
\]
is \(o(N^3)\) as \(r\to\infty\), uniformly over these subsets.

In particular, inside any prescribed sets of at least \(\eta N\) words and for any finite nonempty \(S\subseteq D\setminus\{1\}\), one can keep sets \(U\) of at least \(\eta N/2\) words with bounded multiplicities for all \(x\in S\) and
\[
             \max_{x,y\in S}\|Z_x Z_y^*\|_2=o(N^{-1/2}),\qquad
             Z_x=|U|^{-1}\sum_{w\in U} w(x),                         \tag{4}
\]
using the scalar regular trace on \(\Gamma\).
One word set suffices without the shortening in C2942.

## Argument

### Summing the probabilities

In a sequence of independent letters of probabilities \(p_s\) added on the left, the increasing total cost visits \([r,r+C]\) at least once and at most \(M=1+C/\min_s\ell_s\) times.
Taking expectations gives
\[
                 1\le\sum_{w\in\mathcal W_r} p(w)\le M,\qquad
                 N\le|\mathcal W_r|\le M e^C N .                      \tag{5}
\]
By (2), given \(\epsilon>0\) one can delete at most \(\epsilon N\) words to bound point multiplicities for a fixed finite set of points, exactly as in C2942 (2).
Indeed the images of one point taken more than \(b\) times number at most \(M e^C N/b\), so for large enough \(b\) the words giving them are fewer than the prescribed fraction.
Apply this separately with fractions summing to \(\epsilon\).

### An atom after conditioning on the counts

Let \(F\) act by permutations on any set and take a point \(y\).
Let \(M_n\) be the vector of counts of \(n\) independent letters, and for each nonnegative integer count vector \(m\) let \(\mu_m\) be the distribution of \(w(y)\) for uniform words with that vector.
This is the conditional distribution given the counts.
We show that
\[
             \limsup_n\mathbb E\max_z\mu_{M_n}(z)>0
                     \quad\Longrightarrow\quad |F y|<\infty .         \tag{6}
\]

View these distributions as vectors of a permutation Hilbert space.
With \(e_s\) a coordinate vector put \(a_n=\mathbb E\|\mu_{M_n}\|_2^2\).
Averaging over the last added letter conditional on the final counts gives
\[
     \sum_s p_s\,\mathbb E
          \|s\mu_{M_n}-\mu_{M_n+e_s}\|_2^2=a_n-a_{n+1}.              \tag{7}
\]
Indeed the conditional mean of the first vector inside the norm is the second vector, and the action preserves the norm.
Thus \(a_n\) decreases and the right side tends to zero.

For every fixed integer vector \(b\), with \(j=\sum_s b_s\), the laws of \(M_n+b\) and \(M_{n+j}\) have total variation distance tending to zero.
For \(m\) with all \(m_s/n\) within \(n^{-1/4}\) of \(p_s\) the ratio
\[
   \frac{\Pr(M_{n+j}=m+b)}{\Pr(M_n=m)}
      =\frac{(n+j)!}{n!}
             \prod_s p_s^{b_s}\frac{m_s!}{(m_s+b_s)!}
\]
tends uniformly to one by finite products.
Such \(m\) have probability tending to one by the variance bound, proving the assertion.
Negative coordinates in intermediate vectors below may therefore be ignored on sets of probability tending to zero.

For a fixed signed word with vector \(b\) of signed letter counts, (7) now shows that applying it to \(\mu_{M_n}\) gives \(\mu_{M_n+b}\) up to an error tending to zero in mean square.
Indeed at any intermediate step shift the starting counts by the preceding fixed vector, using total variation and boundedness of the norms.
For an inverse step use the forward step from the count vector one lower in the indicated coordinate and apply the inverse isometry.
Telescope along the word.
In particular words with zero signed counts asymptotically fix this distribution.

These words map onto \([F,F]\), since they include products of commutators of lifted elements and are trivial in the free abelianization.
The subgroup \([F,F]\) has finite index and is finitely generated.
Indeed choosing one representative per coset, the changes between representatives on following a letter and its inverse give a finite generating set by telescoping along loops.
Choose lifts with zero signed counts for these generators.

By the hypothesis of (6), some \(\epsilon>0\) gives a probability bounded away from zero of an atom of mass at least \(\epsilon\) along a subsequence.
For arbitrarily large such indices choose one count vector with such an atom and errors arbitrarily small at the finitely many lifts, by (7) and the preceding argument.
Among the first \(k=\lceil 2/\epsilon\rceil\) gaps in the decreasing list of atom masses, padded by zeros, one is at least \(\epsilon/(2k)\), since the \((k+1)\)-st mass is at most \(1/(k+1)\).
Errors in Hilbert norm strictly below this gap imply that all those generators permute the nonempty set above the gap.
The index of \([F,F]\) is finite, so any member of this set has finite \(F\)-orbit.
All are in the orbit of \(y\), proving (6).

### Suffixes with a common count vector

Suppose (3) holds for at least \(\delta N^3\) quadruples along a sequence \(r\to\infty\), for some \(\delta>0\).
The image set then has at least \(\delta N^3/b^4\) quadruples with that equality, and by (5) its size is \(O(N)\).
It has size at least a constant times \(N\) since three entries determine the fourth.
Apply the [extraction of C2942 (9)–(10)](Yin_C_A2942_v1.md#choosing-cosets-on-a-dense-family-of-words).
This step only uses the two set bounds, the torsion-free hypothesis and the transfer back to words.
It uses the small product argument of C2898 and C2549 with the [nilpotent cover of Gupta](../audits/literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup).
We obtain a subset \(U_r\) of at least a fixed positive multiple of \(N\) words, with image set \(A_r\) such that
\[
           A_r\subseteq x_r L_r,\qquad
                  |(A_r^{-1}A_r)^i|=O_i(N)\quad(i\ge1),               \tag{8}
\]
where \(L_r\) is nilpotent with a central series of bounded length and cyclic factors.

Use the height of C2774, the largest number of successive infinite indices in a subgroup chain.
It is bounded on these \(L_r\) by the series length, and decreases strictly on passage to a subgroup of infinite index.
Call a finite nonempty list \(v_0,\dots,v_l\) of suffixes with the same vector of counts frequent if on a subsequence at least a fixed positive multiple of \(N\) prefixes \(u\) satisfy
\[
                        u v_i\in U_r\qquad(0\le i\le l).
\]
Call such \(u\) successful for that list.
For each successful prefix \(u\) the group
\[
            J=\langle v_0(x)^{-1}v_i(x):1\le i\le l\rangle
\]
satisfies \(uJ\le L_r\) by (8), using \(uJ\) for the action by automorphism.
The list consisting of the empty word qualifies.
Choose a frequent list with the height of \(J\) maximal, and use the subsequence witnessing frequency.
All successful prefixes belong to \(\mathcal W_{r-\ell(v_0)}\), so their total probability is at least a fixed \(c_0>0\).

Take \(y=[J]\), the commensurability class of \(J\), if \(J\ne\{1\}\), and \(y=v_0(x)\) otherwise.
For any fixed integer \(n\), write \(u=u' w\) with \(w\) the suffix of \(n\) letters, possible for all sufficiently large \(r\).
If \(w,w'\) have identical count vectors and both \(u'w,u'w'\) succeed at a positive multiple of \(N\) prefixes \(u'\) on a subsequence, the combined list \(wv_i,w'v_i\) is frequent.
Its group contains \(wJ,w'J\).
They have finite index in it by maximality of height.
When \(J\) is trivial the combined group is trivial by torsion-freeness.
Thus in both cases \(w(y)=w'(y)\).

For fixed \(n\) there are only finitely many pairs to consider.
Discard \(o(N)\) prefixes \(u'\) where this conclusion fails, costing total successful probability \(o(1)\).
For a given count \(m\) of total \(n\), put \(l_m=\sum_s m_s\ell_s\).
The remaining \(u'\) for that count lie in \(\mathcal W_{r-\ell(v_0)-l_m}\).
For each such \(u'\) the successful \(w\) of count \(m\) send \(y\) to one point.
Their total probability is therefore at most
\(\Pr(M_n=m)\max_z\mu_m(z)\).
Using (5) for \(u'\), summing over \(m\) and letting \(r\to\infty\) gives
\[
                        c_0\le M\,\mathbb E\max_z\mu_{M_n}(z).
\]
Since this works for each \(n\), (6) gives a finite orbit.
For \(y=v_0(x)\) this contradicts (2) and (5), since \(v_0(x)\in D\setminus\{1\}\).
Thus \(J\) is nontrivial and its class has finite orbit.

The center \(A=Z(J)\) is a nontrivial finitely generated abelian subgroup of \(D\).
Its class also has finite orbit, by commensurability of centers in [C2774](Yin_C_A2774_v1.md#counting-the-possible-prefixes).
Among successful prefixes retain a positive fraction sending \(A\) to the same class at each \(r\).
The images of any one \(z\in A\) under these prefixes commute, since they have positive powers in a common abelian subgroup and belong to the torsion-free nilpotent \(L_r\), again by C2774.
They lie in \((A_r^{-1}A_r)^i\) for some fixed \(i\) depending on \(z\), by writing \(z\) in the generators of \(J\).
Thus the set of their differences has size \(O_z(N)\).

### Norms in an interval of costs

Here is the form of the [real norm calculation in C2941](Yin_C_A2941_v1.md#norms-at-a-fixed-word-length) needed below.
Let \(F_0\) be a finite-index normal subgroup of \(F\) and \(\rho:F_0\to\operatorname{GL}(V)\) a real representation in finite positive dimension irreducible on every subgroup of finite index in \(F_0\).
For \(v\ne0\) and fixed \(L>0\), either
\[
  \sup_{R>0}\sum_{\substack{w\in\mathcal W_r,\ w\in F_0\\
                           R\le\|\rho(w)v\|\le e^L R}}p(w)
                                 \longrightarrow0                   \tag{9}
\]
or some Euclidean norm makes all of \(\rho(F_0)\) isometric.
Here membership in \(F_0\) is tested on the group value of the formal word.

Cut the independent sequence of letters into consecutive first returns to the identity of \(F/F_0\).
Write \(Z_i,L_i\) for the return word and its cost.
These pairs are independent with the same law, and the number of letters in each return has an exponential tail, since positive paths of bounded length and probability bounded below reach the identity in this finite quotient.
Use a nonempty return loop for the identity.
Each cost is between fixed positive multiples of the number of letters.

For each state \(j\) choose a positive representative \(b_j\), empty for the identity.
For the transition \(j\mapsto i\) by \(s\) the element
\[
                  b_i^{-1}s b_j=(d_i b_i)^{-1}(d_i s b_j)            \tag{10}
\]
is a ratio of positive loops if \(d_i\) is a positive representative of the inverse state.
Every positive loop is a product of first returns.
Telescoping over signed loops shows that first returns generate \(F_0\) as a group.
This also gives \(\log\max(\|\rho(Z_i)\|,\|\rho(Z_i)^{-1}\|)\le C_0 L_i\) since there are finitely many transitions.

As in C2941 use [Benoist and Quint, Theorem 4.11(a),(c)](../literature/pdf/BQ16--arxiv-v1.pdf#page=26) for one real representation and the centered products of return matrices.
I use the same checked arXiv v1 theorem and conventions as in C2941, without a new audit of its proof.
The semigroup is strongly irreducible since a finite invariant union of nonzero proper subspaces would give a permutation of the largest subspaces by all generators, contradicting irreducibility on a finite-index subgroup.
The displayed norm bound gives the moment requirement.
Use \(c\) equal to the drift of the products of \(\rho(Z_i)\) divided by \(\mathbb E L_i\).
The matrices \(M_i=e^{-c L_i}\rho(Z_i)\) then have zero drift by the law of large numbers.
The variables
\[
             Y_m=\log(\|M_m\cdots M_1 v\|/\|v\|)
\]
divided by \(\sqrt m\) have a Gaussian limit uniformly in the initial direction.
This limit is nondegenerate for projectively unbounded image.

If the limit is degenerate, the projectively bounded case of the same calculation in C2941 gives a Euclidean norm in which all \(M_i\) in the support are isometries.
Indeed after dividing by the absolute determinant to the power \(1/\dim V\), the compact closure preserves a Euclidean norm.
The logarithms of the similarity ratios then have mean zero, and positive variance would give a nondegenerate limit.
Thus every positive loop \(w\) acts by a similarity of log ratio \(c\ell(w)\) before centering.
For (10) this gives \(c(\ell_s+\ell(b_j)-\ell(b_i))\).
Sum these changes on any signed word representing the identity, using opposite changes on inverse steps.
The representative terms cancel, so \(c\) times the signed sum of the letter costs vanishes on all relations.
Therefore \(s\mapsto c\ell_s\) defines a homomorphism \(F\to\mathbb R\).
Finite abelianization forces \(c=0\) and generation by the loops proves the isometry alternative.

Otherwise put \(S_m=\sum_{i=1}^m L_i\) and \(R_t=\max\{m:S_m\le t\}\), including \(S_0=0\).
The [random index argument C2941 (4)–(5)](Yin_C_A2941_v1.md#passing-from-returns-to-letters) applies with these real costs and \(m_t=\lfloor t/\mathbb E L_i\rfloor\).
Indeed the two properties used there are the finite second moments of the costs and log norm bounds, and tightness of the centered increments divided by the square root of the number of returns, uniformly in the initial direction.
The costs need not be integer.
Chebyshev at \(m_t\pm\lceil K\sqrt t\rceil\) bounds the probability of \(R_t\) outside that range by \(O(K^{-2})\) in the upper limit.
On that range take a grid with gaps at most \(\epsilon\sqrt t+2\).
At its boundedly many points the displacements of \(Y_m\) from \(Y_{m_t}\), divided by \(\sqrt t\), tend to zero in probability by the uniform tightness on increments.
Between grid points bound the displacement by the sum of the log norm bounds for \(M_i\), at most a constant times \(\epsilon\sqrt t\) plus \(o(\sqrt t)\) in probability by the finite variance bound.
Taking \(\epsilon\) small and then \(K\) large gives
\[
           (Y_{R_t-j}-Y_{m_t})/\sqrt t\longrightarrow0
                       \quad\text{in probability}
\]
for each fixed nonnegative \(j\), using any value for an index below zero.
Thus \(Y_{R_t-j}/\sqrt t\) has a continuous limiting law.

The sum in (9) is the expected number of visits to the indicated set.
Take \(t=r+C\).
All returns in the interval have indices \(R_t-j\) for \(0\le j\le M\) since all costs are positive and bounded below.
On each such visit \(c S_{R_t-j}\) differs from \(ct\) by at most \(|c|C\).
So each possible \(j\) in (9) requires \(Y_{R_t-j}/\sqrt t\) to lie in an interval of length at most \((L+2|c|C)/\sqrt t\).
The probabilities tend to zero uniformly in the location of the interval by continuity of the limiting law, as in C2941.
This proves (9).

### Applying the norm test

Use the [rational subspace and real quotient of C2941](Yin_C_A2941_v1.md#applying-the-norm-test-to-actual-group-elements) for the finitely generated abelian \(A\) whose class has finite orbit.
The stabilizer of its class acts by commensurations on \(A\otimes\mathbb Q\).
Choose a nonzero rational subspace of smallest dimension invariant under a finite-index subgroup of this stabilizer.
On its real span take the quotient by a proper subspace of largest dimension invariant under a further subgroup of finite index.
Take \(F_0\) normal of finite index in \(F\) inside that last subgroup.
Minimality gives injectivity of the quotient map on the chosen rational subspace, and maximality gives irreducibility on every finite-index subgroup of \(F_0\).
Choose \(1\ne z\in A\) in the rational subspace and let \(v\) be its nonzero image in the quotient representation.

Keep successful prefixes from the earlier selection in one state of \(F/F_0\), fixing it on a subsequence.
Prepend one fixed positive word carrying this state to the identity.
The resulting words belong to \(F_0\) and to \(\mathcal W_{r'}\) for \(r'=r+O(1)\), with at least a constant times \(e^{r'}\) distinct formal words.
The images of \(z\) still commute, and there are \(O(e^{r'})\) differences.
By (2) these images number at least a constant times \(e^{r'}\).
As in C2941 their map to \(\rho(w)v\) preserves cardinality and differences.
Indeed one common positive power puts all these finitely many commuting elements into \(A\).
Taking that power and dividing by the exponent in rational coordinates gives an injection of the generated subgroup by torsion-freeness.
The values lie in the chosen rational subspace, on which the real quotient is still injective.

We now have a set of nonzero vectors of unbounded size with at most a fixed multiple of its size in differences.
By the [two elementary bounds of C2941](Yin_C_A2941_v1.md#two-elementary-bounds-for-a-finite-set), a fixed fraction lies in an annulus of norm ratio three, and the set cannot all lie on one Euclidean sphere.
The first conclusion contradicts (9), since each realizing word has weight at least \(e^{-r'-C}\) and we may keep one per vector.
The second contradicts the isometry alternative in its invariant norm.
This finishes the proof for (3).

Finally select \(U\) as after (5), using \(\epsilon=\eta/2\).
The number of coincidences of a difference of two images of \(x\) with a difference of two images of \(y\) on this set is \(o(N^3)\) by Cauchy–Schwarz applied to the two difference counts and the result for (3).
By C2942 (12) this is \(|U|^4\|Z_x Z_y^*\|_2^2\).
Taking the maximum over the fixed finite list proves (4).

## Current assessment

[Selected decision](#decision-reviewed-comparable-probabilities)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:41 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fourth moment under bounded multiplicities, and simultaneous product bounds on dense word sets whose members have comparable probabilities. |
| argument | [Argument](#argument) | Conditional atom for given counts, extraction of a group from equal-count suffixes, returns indexed by cost, isometry alternative and the count of mixed products. |
| dependency | [C2942](Yin_C_A2942_v1.md#decision-reviewed-two-lengths) | Multiplicity cuts, extraction of a coset at positive energy, the use of frequent suffixes and the count of mixed products. |
| dependency | [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) | Small product extraction with controlled powers after passage to a nilpotent coset. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Popular differences in the small product argument. |
| dependency | [Gup26](../audits/literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) | Corollary 1.2(1) of arXiv v2 for the nilpotent cover, in the same scope as C2898. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height bounds, finite generation, centers of commensurable groups and commuting powers. |
| dependency | [C2941](Yin_C_A2941_v1.md#decision-reviewed-moving-classes) | Rational and real representations, random return estimates and the two elementary bounds for finite sets. |
| dependency | [BQ16](../literature/pdf/BQ16--arxiv-v1.pdf#page=26) | Theorem 4.11(a),(c) for one real representation and the products scaled by return cost, with uniformity in the starting direction. |
| support | [C2344](Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Reduced syllable weights for the case of two and three. |

### Decision reviewed-comparable-probabilities

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:46 |
| status | proved |
| reason | For sets inside \(\mathcal W_r\), the conditional distributions at neighboring counts agree asymptotically after the corresponding permutation. A persistent atom forces a finite orbit. On the resulting rational representation the norm estimate at returns of comparable costs rules out small difference sets, using finite abelianization also in the similarity case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fourth moment under bounded multiplicities, and simultaneous product bounds on dense word sets whose members have comparable probabilities. |
| argument | [Argument](#argument) | Conditional atom for given counts, extraction of a group from equal-count suffixes, returns indexed by cost, isometry alternative and the count of mixed products. |
| dependency | [C2942](Yin_C_A2942_v1.md#decision-reviewed-two-lengths) | Multiplicity cuts, extraction of a coset at positive energy, the use of frequent suffixes and the count of mixed products. |
| dependency | [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) | Small product extraction with controlled powers after passage to a nilpotent coset. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Popular differences in the small product argument. |
| dependency | [Gup26](../audits/literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) | Corollary 1.2(1) of arXiv v2 for the nilpotent cover, in the same scope as C2898. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height bounds, finite generation, centers of commensurable groups and commuting powers. |
| dependency | [C2941](Yin_C_A2941_v1.md#decision-reviewed-moving-classes) | Rational and real representations, random return estimates and the two elementary bounds for finite sets. |
| dependency | [BQ16](../literature/pdf/BQ16--arxiv-v1.pdf#page=26) | Theorem 4.11(a),(c) for one real representation and the products scaled by return cost, with uniformity in the starting direction. |
| support | [C2344](Yin_C_A2344_v1.md#decision-reviewed-gram-entropy) | Reduced syllable weights for the case of two and three. |
| review | [R2937](../audits/reviews/Yin_R_A2937_v1.md#finding) | Independent review of the full counting proof, including the thinning, the conditional atom, the nilpotent extraction, the weighted return times and the sources at their stated scopes. |
