---
author: Yin
---

# Comparing two word lengths at the same small spectral projection

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route) on 1 January 2027 UTC, I tested the disjoint sequences of classes in [C2941](Yin_C_A2941_v1.md#why-both-classes-must-move).
At one length the terms in an orbit average can have many repeated differences.
Shorten a dense family of words by deleting a common prefix.
At some bounded decrease of the length, the two averages have too few differences in common to act nearly identically on the same small spectral projection.
The proof also relaxes cyclicity of stabilizers to a condition on large subsets of the positive words.

## Statement

### Large sets of words

Let \(G\) be a torsion-free discrete group with an action of \(F=\mathbb F(a,b)\) by automorphisms, with the rightmost letter acting first.
Write \(W_n\) for the \(2^n\) positive words of length \(n\), including \(W_0=\{1\}\).
Let \(D\le G\) be carried into itself by \(a,b\).
There is no requirement of invariance under their inverses.

**Definition.**
Use the following condition on the images of one point at a time.
For each fixed \(z\in D\setminus\{1\}\) and each \(\eta>0\) there is a constant \(c(z,\eta)>0\) such that at every \(n\ge0\),
\[
         U\subseteq W_n,\quad |U|\ge \eta 2^n
            \quad\Longrightarrow\quad
         |\{w(z):w\in U\}|\ge c(z,\eta)\,2^n .                       \tag{1}
\]
For \(w\in W_n\) let \(m_n(z,w)\) count the words in \(W_n\) with the same image of \(z\) as \(w\).
Equivalently, with the uniform distribution at the indicated length,
\[
                 \lim_{B\to\infty}\sup_n
                        \Pr(m_n(z,w)>B)=0                            \tag{2}
\]
for each such \(z\).
This holds for example when each such point stabilizer in \(F\) is contained in some finitely generated infinite-index subgroup, possibly depending on the point.
In particular it holds for cyclic stabilizers.

Assume (1).
For every finite nonempty \(S\subseteq D\setminus\{1\}\), put \(d_*=1+|S|^2\).
Along a subsequence of **any** sequence of lengths tending to infinity there are \(U_n\subseteq W_n\) of density bounded below, with a common prefix of length \(d_*\), and a choice of \(1\le d\le d_*\) such that the following holds.
For \(w\in U_n\) denote by \(w'\) the word obtained by deleting its first \(d\) letters on the left.
In the left regular representation, with \(\|\cdot\|_2\) given by the regular trace,
\[
 \begin{split}
       X_x&=|U_n|^{-1}\sum_{w\in U_n} w(x),\qquad
       Y_y=|U_n|^{-1}\sum_{w\in U_n} w'(y),\\
       \max_{x,y\in S}\|X_xY_y^*\|_2&=o(2^{-n/2}).                   \tag{3}
 \end{split}
\]
One can fix the prefix and \(d\) on the subsequence.

### Spectral implication

Keep (1) and use regular trace \(\mathrm t\) summed over matrix diagonals.
Let \(P\) be a positive contraction of size \(k\ge1\) over the group von Neumann algebra of \(G\).
Let \(B\in M_k(\mathbb CD)\) be another positive contraction with positive definite numerical identity coefficient \(B_e\).
Suppose there are constants \(C,\alpha>0\) with
\[
                        wB\le C P^{\alpha 2^{-n}}
                           \qquad(w\in W_n,\ n\ge0),                 \tag{4}
\]
using the automorphisms entrywise.
Then
\[
                      \mathrm t\mathbf1_{[0,e^{-t}]}(P)=o(1/t).
                                                                        \tag{5}
\]
In particular this holds when \(P=B\) and
\[
                  (aP)^2\le C_0 P,\qquad(bP)^2\le C_0 P              \tag{6}
\]
for some \(C_0\ge1\).

Consequently an injective \(A\in M_k(\mathbb CG)\) cannot satisfy
\[
             AA^*=\lambda\,a^{-1}(A)b^{-1}(A)^*,\qquad|\lambda|>1      \tag{7}
\]
if (1) holds even just for
\[
        H=\langle\operatorname{supp}(AA^*)\rangle,\qquad
        D=\bigcap_{n\ge0,\ w\in W_n} w^{-1}H .                         \tag{8}
\]
In particular a realization would require in this intersection a nonidentity point whose stabilizer is contained in no finitely generated infinite-index subgroup of \(F\).
More precisely for that point one can find a fixed positive fraction of the words at each sufficiently large length whose number of distinct images is \(o(2^n)\).
The proof establishes (5) without a summable decay rate, so it leaves determinant class and the original uniform bound open.

## Argument

### Counting images and stabilizers

At most \(2^n/B\) points have multiplicity greater than \(B\).
Taking the set of all words reaching those points proves (2) from (1).
Conversely, choose \(B\) making the exceptional probability less than \(\eta/2\).
Then any set as on the left of (1) has at least \(\eta2^n/(2B)\) distinct images, proving (1).

Along successive independent letters multiplied on the left the multiplicity of the current image never decreases.
Indeed every word giving that image extends by the same next letter.
If (2) fails there is some \(\epsilon>0\) such that for every integer \(B>0\) the exceptional probability is at least \(\epsilon\) at all sufficiently large lengths.
Choosing thresholds tending to infinity sufficiently slowly as a function of length gives the last concentration assertion of the statement whenever (1) fails.

Suppose that the stabilizer of \(z\) lies in a finitely generated infinite-index subgroup \(K\le F\).
In the right coset graph on \(K\backslash F\), all prefixes of reduced words representing elements of \(K\), starting at \(K\), stay in a fixed finite set of vertices \(E\).
Indeed the paths for a finite generating set and its inverses are loops through finitely many vertices.
Concatenating the paths and cancelling backtracks visits no new vertices.
A walk by independent right multiplications by \(a^{-1},b^{-1}\) has exponentially small probability of remaining in \(E\) for \(l\) steps from \(K\).
From each vertex there is a path by these letters leaving \(E\).
Otherwise a nonempty finite reachable set would be invariant under both permutations and their inverses, impossible by transitivity and infinite index.
Uniformly positive exit probability in a fixed block length now suffices.

If two words of length \(n\) have the same image, remove their maximal common prefix, leaving \(u,v\) of length \(l\) with distinct first letters, unless the words coincide.
Then \(u^{-1}v\) is reduced and belongs to \(K\).
The inverse of the suffix of length \(l\) of the first word therefore stays in \(E\) when read from \(K\).
If \(m_n(z,w)>2^l\) with \(l<n\), at least one other word giving the image differs from \(w\) before its last \(l\) letters.
Thus the inverse of the suffix of length \(l\) of \(w\) stays in \(E\), by the same argument for the longer suffix.
These reversed inverse letters are uniform independent choices for uniform \(w\), proving (2).
For cyclic stabilizers one can also use [C2773](Yin_C_A2773_v1.md#cyclic-stabilizers) directly.

### Choosing cosets on a dense family of words

Fix the sequence of lengths and put \(N=2^n\).
Pass to subsequences below, and retain word sets of size at least a fixed positive multiple of \(N\), changing this multiple finitely often.
First apply (2) to all the labels in \(S\).
Discarding at most half the words, we can assume a common bound \(B_0\) on the multiplicity of each label image within the retained sets.
This bound persists upon taking subsets.

Consider one label \(x\) on the current sets.
Count ordered quadruples of words with images \(z_1,z_2,z_3,z_4\) of \(x\) satisfying
\[
                          z_1^{-1}z_2=z_3^{-1}z_4 .                  \tag{9}
\]
If this count is \(o(N^3)\), keep this property for \(x\).
Otherwise pass to a subsequence on which the count is at least \(cN^3\) for a fixed \(c>0\).
The image set itself then has at least \(cN^3/B_0^4\) distinct ordered quadruples, by the multiplicity bound.
Apply [the positive energy argument of C2898](Yin_C_A2898_v1.md#from-positive-energy-to-small-products).
It uses [C2549 (5)–(7)](Yin_C_A2549_v1.md#argument) on the image set and the [nilpotent cover of Gupta](../audits/literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup).
Only the lower bound for the set count is needed in that step.
This gives a dense restriction of the words, with image set \(A_n\) satisfying
\[
                A_n\subseteq x_n L_n,\qquad
                   |(A_n^{-1}A_n)^j|\le C_j N\qquad(j\ge1),           \tag{10}
\]
where \(L_n\) is nilpotent with a finite central series of bounded length and cyclic factors.
Each \(C_j\) is independent of \(n\).
Here \(G\) is torsion-free, so the finite normal subgroup in that cover is trivial.

Use the height of [C2774](Yin_C_A2774_v1.md#counting-the-possible-prefixes), the largest number of successive infinite indices in a subgroup chain.
The height is bounded by the series length, and decreases strictly on passing to a subgroup of infinite index.
Among all choices satisfying (10) at positive density in the current sets on subsequences choose one of smallest constant height.
Height zero would make \(L_n\) trivial, impossible by (1).

We detail why the [suffix argument of C2898](Yin_C_A2898_v1.md#aligning-the-difference-groups) still works for this single label with (1).
Call a list of suffixes \(v_0,\ldots,v_r\) of one fixed length \(l\) frequent if, on a subsequence, a fixed positive fraction of the prefixes \(u\) of length \(n-l\) satisfy \(uv_i\) in the selected sets for every \(i\).
The list consisting just of the empty word qualifies.
Choose a frequent list maximizing the height of
\[
                  J=\langle v_0(x)^{-1}v_i(x):1\le i\le r\rangle .
\]
This height is bounded since \(uJ\le L_n\) for each successful prefix, where \(uJ\) denotes the image by the automorphism \(u\).
Use the subsequence witnessing frequency, with success fraction at least \(c_0>0\).

For each fixed \(q\ge1\) write \(u=w v\), with \(v\in W_q\).
If \(wv,wv'\) both succeed at a positive fraction of \(w\)'s on a subsequence, the combined list \(v v_i,v'v_i\) is frequent.
Its difference group contains \(vJ\) and \(v'J\), hence both with finite index by maximality.
Thus, outside a fraction of \(w\)'s tending to zero, all successful \(v\)'s for that \(w\) send \([J]\) to the same class.
There are only finitely many pairs to discard for fixed \(q\).
Also \(J\ne\{1\}\).
Otherwise take \(q\) so large that by (1) any fraction \(c_0/2\) of \(W_q\) gives at least two images of \(v_0(x)\).
This is a nonidentity element of \(D\) by the forward invariance.
For a positive fraction of \(w\)'s at least that fraction of \(v\)'s succeed, by averaging.
A fixed pair giving distinct images occurs together with positive frequency on a subsequence.
The combined list would give positive height, a contradiction.

For every fixed \(q\) the largest atom of the class of \(vJ\) for uniform \(v\in W_q\) therefore has mass at least \(c_0/2\).
Use the [ordered atom argument of C2776](Yin_C_A2776_v1.md#an-atom-persisting-at-unbounded-lengths) with a limiting gap whose lower end is less than \(c_0/4\).
Starting at some fixed \(q\), the sets of the top \(s\) classes for some fixed \(s\) contain all atoms of mass at least \(c_0/4\) and each of the two letters sends the set at one time onto the next.
Discard the exceptional \(w\)'s and those with a fraction below \(c_0/4\) of successful \(v\)'s.
Each successful \(v\) still counted sends \([J]\) into the top set at \(q\), so \(wv\) sends it into the top set at \(n-l\).
A fixed positive fraction of prefixes thus succeed and send \([J]\) to one class at each length.

Take a fixed nonidentity \(z\) in the center of \(J\).
Such a point exists by nilpotence and lies in \(D\).
By (1) its images under the last selected prefixes form a set of size at least \(c_1 N\), for a constant \(c_1>0\), since \(l\) is fixed.
Writing \(z\) as a fixed word in the chosen differences puts all those images inside \((A_n^{-1}A_n)^j\) for some fixed \(j\).
The images lie in the centers of pairwise commensurable subgroups \(uJ\) of \(L_n\).
By [C2774](Yin_C_A2774_v1.md#counting-the-possible-prefixes) those centers are commensurable, and elements with commuting positive powers commute in the torsion-free nilpotent \(L_n\).
Thus the images generate an abelian subgroup \(B_n\le L_n\) of rank at most the height of \(J\), since powers of all images lie in a single one of those centers.

The number of occupied left cosets of \(B_n\) in \(A_n\) is bounded.
Indeed multiply one point of \(A_n\) per occupied coset by the full set of these images on the right.
The products are disjoint between representatives and are contained in a translate of \((A_n^{-1}A_n)^{j+1}\) by any fixed member of \(A_n\).
By (10) this proves the bound.
A densest coset retains a positive fraction of the words, so by minimality the height of \(B_n\) equals that of \(L_n\) eventually.
Hence \(L_n\) has an abelian subgroup of finite index and is itself abelian by the same commuting-powers argument.
The heights of \(J,B_n,L_n\) all agree.
For every successful prefix we now have \(uJ\le L_n\) of finite index.

### Locating the classes in disjoint sets

For each fixed \(z\in J\setminus\{1\}\), its images by the successful prefixes commute and their differences lie in \((A_n^{-1}A_n)^{2j}\) for an exponent \(j\) depending on \(z\).
The argument of [C2941 (1)](Yin_C_A2941_v1.md#a-restriction-on-images-of-an-abelian-subgroup) excludes finite full orbit of \([J]\).
Here is the precise change of hypothesis.
In the [proof using commensurations](Yin_C_A2941_v1.md#applying-the-norm-test-to-actual-group-elements), the point \(z\) selected in a rational subspace belongs to \(J\le D\).
The only use of cyclic stabilizers in that proof is to give a fixed positive multiple of \(2^m\) distinct images at length \(m\) after keeping a fixed quotient state and prefixing its return word.
This follows directly from (1), even though the commensurations on the whole group can use inverses of the letters.
The annulus count uses only one word per distinct point.
Thus both alternatives of the fixed-length norm test are still impossible.

By the preceding top atom argument, the actual class \([L_n]\) lies at time \(n-l\) among those top \(s\) classes.
Write the top set at time \(q\) as a union of orbits of
\(\Lambda=\langle a^{-i-1}b a^i:i\ge0\rangle\).
Invariance follows because both letters send the successive sets onto the next one.
Each class there is an image of \([J]\), hence of infinite full orbit.
Passing to a subsequence and using [the disjointness argument of C2941](Yin_C_A2941_v1.md#why-both-classes-must-move), we obtain, for this label \(x\), a finite set \(E_x\) and a fixed integer \(r_x\) such that
\[
  [L_n]\in E_{x,n-r_x},\qquad
  E_{x,i}=a^i E_x,\qquad
  a E_{x,i}=b E_{x,i}=E_{x,i+1}\qquad (i\ge0).                       \tag{11}
\]
Indeed \(r_x\) is \(l\) plus the starting time for the top sets and \(E_x\) is one of the orbits there.
The \(E_{x,i}\) are pairwise disjoint for this fixed \(x\).

We also have a bound uniform over all cosets of all subgroups of \(L_n\) of strictly smaller rank.
The number of retained words whose image of \(x\) lies in any one such coset is \(o(N)\).
Otherwise restricting to such a coset at a fixed positive density on a subsequence would preserve (10) and lower the height.
This contradicts the choice of \(L_n\).

Perform the selection successively for each of the finitely many labels.
When processing a new label we may restrict to arbitrary positive-density subsets on subsequences of the current sets.
For an earlier label, (9) with count \(o(N^3)\) or else the coset containment, (11) and the uniform lower-rank bound all persist under these operations.
There is no need to reselect suffix lists on the resulting subsets.

### A length difference avoiding all matches

Among the retained sets choose a common prefix of length \(d_*\) keeping a fixed positive fraction of all \(N\) words, and fix that prefix by a subsequence.
Take these words for \(U_n\).
For \(1\le d\le d_*\) let \(p_d\) denote the initial part of length \(d\) of the common prefix.
Deletion gives distinct shorter words, and their images of \(y\) are the images under the longer words followed by the common automorphism \(p_d^{-1}\).
In particular all multiplicity and difference counts for this label are preserved.

For each label with (10) write \(L_{x,n}\) for the corresponding group.
For a pair of such labels \(x,y\), equality of the two classes
\[
                      [L_{x,n}]=[p_d^{-1} L_{y,n}]
\]
holds for at most one \(d\), once \(n\) is sufficiently large.
In fact the class on the right lies in \(E_{y,n-r_y-d}\), by the two shift equalities in (11).
These sets for different \(d\) are disjoint.
There are at most \(|S|^2\) ordered pairs.
Choose \(d\) avoiding all matches and take a subsequence to fix it.

By expansion of the group coefficients, \(|U_n|^4\|X_xY_y^*\|_2^2\) counts all equalities
\[
                         s t^{-1}=s' t'^{-1},
                   \quad\text{or equivalently}\quad
                         s'^{-1}s=t'^{-1}t,                         \tag{12}
\]
with words counted separately, where \(s,s'\) are the two longer images of \(x\) and \(t,t'\) the two shorter images of \(y\).
For each side a given difference occurs at most \(B_0 N\) times, fixing the first word and then the second image.
The squared sum of the difference counts on one side, namely its count in (9), is thus \(O(N^3)\).
If either count in (9) is \(o(N^3)\), Cauchy–Schwarz gives \(o(N^3)\) in (12).

Otherwise the common difference lies in
\[
                            L_{x,n}\cap p_d^{-1}L_{y,n}.
\]
This intersection has strictly smaller rank than at least one of the two groups, since otherwise the groups would be commensurable.
On that side, for each first word, the second image must lie in a single left coset of this intersection.
The uniform lower-rank bound gives \(o(N)\) choices for the second word, pulling back by the inverse of the common change if needed.
Thus at most \(o(N^2)\) pairs contribute on that side, and each pairs with at most \(B_0 N\) choices on the other.
This proves (3) since \(|U_n|\) is bounded below by a positive multiple of \(N\).

### The common projection

Suppose \(Q=\mathbf1_{[0,e^{-t}]}(P)\) has \(t\,\mathrm t Q\) bounded below by a positive constant on a sequence tending to infinity.
Choose a large fixed \(T>0\), and set \(n=\lfloor\log_2(t/T)\rfloor\), discarding bounded initial lengths.
Then \(N\,\mathrm tQ\) is bounded below by a positive constant depending on \(T\), since \(N=2^n>t/(2T)\).
For **every** word \(w\) of length at most \(n\), (4) and positivity and contractivity of \(wB\) give
\[
             \|(wB)Q\|_2^2
                 \le\mathrm t(Q(wB)Q)
                 \le C e^{-\alpha T}\mathrm tQ .                    \tag{13}
\]
Choose \(T\) so large that \(\|B_e^{-1}\|\sqrt C e^{-\alpha T/2}\le1/8\).

Take \(S=\operatorname{supp}B\setminus\{1\}\).
If empty, (13) is already impossible by invertibility of \(B_e\).
Otherwise apply (3) at the lengths above.
Average \(I-(wB)B_e^{-1}\) and \(I-(w'B)B_e^{-1}\) over the longer list \(w\in U_n\) to obtain \(X,Y\), respectively.
By (13), \(X^*Q,Y^*Q\) differ from \(Q\) in the norm \(\|\cdot\|_2\) by at most \(\sqrt{\mathrm tQ}/8\).
Their inner product therefore has magnitude at least \(\mathrm tQ/2\), by the triangle inequality and Cauchy–Schwarz.
But \(X,Y\) are fixed finite linear combinations of \(X_x,Y_y\) with numerical matrix coefficients since their identity terms have been subtracted.
Equation (3) gives \(\|XY^*\|_2=o(N^{-1/2})\) even with the summed matrix trace.
Hence
\[
                  \mathrm tQ/2\le |\mathrm t(Q X Y^*)|
                       \le\sqrt{\mathrm tQ}\,o(N^{-1/2}),
\]
a contradiction.
This proves (5).

For (6), the square root is operator monotone and the letters preserve functional calculus.
Thus \(wP\le C_0 P^{2^{-n}}\) by iterating the generator bounds, as in [C2897](Yin_C_A2897_v1.md#testing-the-remaining-labels).
This supplies (4) with \(B=P\).

### Applying the result on the smaller subgroup

Suppose (7) holds.
Let \(q=|\lambda|\), \(P=AA^*/\max(1,\|AA^*\|)\) and take \(H,D\) as in (8).
Then \(aD,bD\le D\).
The identity coefficient \(P_e\) is positive definite by injectivity of \(A^*\), which follows from injectivity of the square \(A\) and equal support traces.
By [C2771](Yin_C_A2771_v1.md#the-gram-equation), \(\liminf_{t\to\infty}t\,\mathrm t\mathbf1_{[0,e^{-t}]}(P)\ge k\log q>0\).
Use [C2771 (2) and (6)](Yin_C_A2771_v1.md#keeping-an-explicit-exponent) with these inverse letters.
There is one fixed positive word \(v\), possibly empty, such that \(B=E_D(vP)\), retaining the coefficients in \(D\), satisfies
\[
                    wB=E_D(wvP)
                       \le s q^2 P^{2^{-(|v|+|w|)}} ,
\]
where \(s\) counts the distinct labels of \(A\).
This \(B\) is a positive contraction of finite support with \(B_e=P_e\).
It gives (4) with \(\alpha=2^{-|v|}\), contradicting (5) if (1) holds in \(D\).
The rest follows from the count at the start of the proof.

## Current assessment

[Selected decision](#decision-reviewed-two-lengths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:52 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Point images on positive-density sets, sufficient stabilizer condition, two lengths, small spectral projection bound and exclusion of the scaled Gram identity. |
| argument | [Argument](#argument) | Multiplicity tails, simultaneous selection, recurrent classes, counting common differences, comparison at neighboring lengths and localization to the intersection. |
| dependency | [C2941](Yin_C_A2941_v1.md#decision-reviewed-moving-classes) | Fixed-length norm alternatives and their application to commuting images with few differences, disjointness of shifted orbits. |
| dependency | [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) | Single-label extraction from positive energy, reduction from nilpotent to abelian subgroups and the frequent suffix argument. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Popular differences giving the approximate group with controlled products. |
| dependency | [Gup26](../audits/literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) | Corollary 1.2(1) of arXiv v2 for the nilpotent coset cover in a torsion-free group, as used in C2898. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height bounds, commuting powers and centers of commensurable nilpotent groups. |
| dependency | [C2776](Yin_C_A2776_v1.md#decision-reviewed-qualitative-orbit) | Ordered atom sets and the two letters acting from one set onto the next. |
| support | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | Cyclic coset comparison. |
| dependency | [C2897](Yin_C_A2897_v1.md#decision-reviewed-orbit-averages) | Iteration of the two order inequalities. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Positive lower limit and the projected Gram estimate at all word lengths on the forward invariant subgroup. |

### Decision reviewed-two-lengths

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:58 |
| status | proved |
| reason | At some bounded decrease of the length the mixed difference count is negligible. The two averages cannot both approximate the identity on the required small projection. Pointwise control on the forward invariant subgroup suffices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Point images on positive-density sets, sufficient stabilizer condition, two lengths, small spectral projection bound and exclusion of the scaled Gram identity. |
| argument | [Argument](#argument) | Multiplicity tails, simultaneous selection, recurrent classes, counting common differences, comparison at neighboring lengths and localization to the intersection. |
| dependency | [C2941](Yin_C_A2941_v1.md#decision-reviewed-moving-classes) | Fixed-length norm alternatives and their application to commuting images with few differences, disjointness of shifted orbits. |
| dependency | [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) | Single-label extraction from positive energy, reduction from nilpotent to abelian subgroups and the frequent suffix argument. |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | Popular differences giving the approximate group with controlled products. |
| dependency | [Gup26](../audits/literature/Gup26/Yin_U001.md#from-the-local-box-to-a-global-subgroup) | Corollary 1.2(1) of arXiv v2 for the nilpotent coset cover in a torsion-free group, as used in C2898. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height bounds, commuting powers and centers of commensurable nilpotent groups. |
| dependency | [C2776](Yin_C_A2776_v1.md#decision-reviewed-qualitative-orbit) | Ordered atom sets and the two letters acting from one set onto the next. |
| support | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | Cyclic coset comparison. |
| dependency | [C2897](Yin_C_A2897_v1.md#decision-reviewed-orbit-averages) | Iteration of the two order inequalities. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Positive lower limit and the projected Gram estimate at all word lengths on the forward invariant subgroup. |
| review | [R2932](../audits/reviews/Yin_R_A2932_v1.md#finding) | Independent review of the full proof, including the weaker multiplicity assumption, the two extractions, the fixed common prefix, the spectral bound and the localized Gram exclusion. |
