---
author: Yin
---

# Independent review of the finite orbit obstruction in C2776

## Finding

At 2026-12-31T16:56 UTC an isolated agent outside proof development checked the whole statement and argument of [C2776 v1](../../claims/Yin_C_A2776_v1.md#statement).
The initial inputs were the mathematical texts of C2776, C2773 and C2774 at v1 and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
The reviewer saw no earlier assessment of these Claims, proof-development discussion or author defense.
The argument establishes the stated necessary conditions with the indicated project inputs.

### Concentration from one initial class

Positive definiteness and compression give \(0<\delta\le1\), hence \(T>0\).
With empty nonidentity support the gap excludes (2).
Otherwise the finite support gives a common multiplicity bound \(B\), including \(B=2\) under cyclic label stabilizers by [C2773](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers).
If \(t p(t)\ge\epsilon>0\) and \(T2^n\le t<T2^{n+1}\), then \(2^np(T2^n)\ge\epsilon/(2T)\).
Thus on unbounded lengths the parameter \(V_0\) of [C2774](../../claims/Yin_C_A2774_v1.md#tracking-the-group-extracted-from-the-fourth-moment) is bounded by \(2TK_0B^4/\epsilon\).
Its covering calculation from [C2773 (6)](../../claims/Yin_C_A2773_v1.md#making-the-fourth-moment-large) gives both a positive uniform lower bound for a coset probability and a finite uniform upper bound for the length of the cyclic series before any class probability estimate is invoked.
Finiteness of the support permits fixing \(g\) on a subsequence.

The least height with positive upper limit for this \(g\) exists and exceeds zero since \(b_n(0;g)\le B2^{-n}\).
Taking \(\delta_0\) strictly below that upper limit gives actual cosets on unbounded lengths.
Minimality gives \(b_l(h-1;g)\to0\) as \(l\to\infty\), so a single \(l\) works for all those lengths exceeding it.
At each such length the conditional hit probabilities \(p_u\) average at least \(\delta_0\) and are at most one, giving \(\Pr[p_u\ge\delta_0/2]\ge\delta_0/(2-\delta_0)\).
In [C2774 (3)](../../claims/Yin_C_A2774_v1.md#counting-the-possible-prefixes), condition on such a prefix and the previous suffix draws.
The excluded translate for a proper span is a coset of an infinite-index subgroup of \(u^{-1}L_n\), so that subgroup has height at most \(h-1\).
The next draw still starts from \(g\), so its probability there is below \(\delta_0/4\) even though the translate depends on the conditioning.
The first hit and the next \(h\) choices therefore give the finite-index conclusion with conditional probability at least \((\delta_0/4)^{h+1}\).

Averaging over the product of prefixes and suffix lists gives a list successful for a prefix fraction at least \((\delta_0/2)(\delta_0/4)^{h+1}\).
There are only \(2^{l(h+1)}\) lists, so one recurs along unbounded lengths.
For each success \(uJ\) has finite index in the infinite group \(L_n\).
This makes \(J\) nontrivial and gives \(uZ(J)=Z(uJ)=uJ\cap Z(L_n)\) by the torsion-free nilpotent center calculation in C2774.
The intersection has finite index in \(Z(L_n)\).
Thus the starting class of the nontrivial finitely generated abelian group \(Z(J)\) is fixed throughout the subsequence, while the target atom at time \(n-l\) can vary.

### From atom masses to a finite orbit

For each \(j\) the top \(j\) mass is the supremum over sets of size at most \(j\).
Each inverse image under either letter is admissible in the preceding supremum.
Hence these sums decrease, and their successive differences converge to ordered masses \(d_j\).
The lower bound along the subsequence gives \(d_1>0\), while \(d_j\le1/j\) forces a strict drop at some finite \(r\).
Eventually the top \(r\) set lies in the support and has gap at least \((d_r-d_{r+1})/2\).
The two pushforwards are permutations of the masses, so their squared distance is four times the drop in squared norm under averaging.
These drops tend to zero along the full sequence.
Unequal top sets would force a coordinate difference at least the gap, and equal top sets retain the gap under averaging.
Consequently \(aE_n=bE_n=E_{n+1}\) for every \(n\ge N\) with one \(N\).
This gives \(a^{-j-1}ba^jE_N=E_N\) for all \(j\ge0\), including invariance under the inverse generators.
An actual word image \(U\) of \(Z(J)\) representing a point of \(E_N\) suffices.
There is no need to assert a finite orbit for the initial class itself.
Conversely, from a finite invariant set \(E\) both letters carry \(a^jE\) onto \(a^{j+1}E\), giving the asserted bound at each length.
No uniform rate over classes enters either implication.

### Rational action and scope

The domain \(D_v=U\cap v^{-1}U\) and image \(vU\cap U\) have finite index in \(U\).
The composition for \(v_1v_2\) agrees with the actual maps on \(D_{v_2}\cap v_2^{-1}D_{v_1}\), of finite index since the image of \(D_{v_2}\) lies in \(U\).
This proves multiplicativity upon rational extension.
Clearing denominators and passing to both domains makes a common nonzero fixed vector an actual nonidentity fixed point, since \(U\) embeds in its rationalization.
The global cyclic point hypothesis then forces commutation in the abstract free group.
In particular the kernel is abelian.

Finite index gives positive powers of \(c=a^{-1}b\) and \(a^{-1}ca\) in \(\Lambda_0\).
In the basis \(a,c\) the word \(c^p a^{-1}c^q a c^{-p}a^{-1}c^{-q}a\) is reduced for \(p,q>0\).
Thus \(\Lambda_0\) is nonabelian.
A nontrivial abelian normal kernel would give it an invariant line by [C2773](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers), forcing an injection into the integer translations since the free action fixes no vertex and inverts no edge.
This proves faithfulness and rules out rank one.

For the scaled Gram identity, [C2773](../../claims/Yin_C_A2773_v1.md#determinants) supplies the normalized positive contraction, positive definite identity coefficient and (1) with \(C=|\lambda|^2\) for the inverse letters.
Its bound \(\liminf_{t\to\infty}t p(t)\ge k\log|\lambda|>0\) with the summed trace implies (2).
The direct project references supply the required inputs at these scopes.
I found no missing external step in the new argument and did not re-audit earlier dependencies or their sources.
The contrapositive gives \(p(t)=o(1/t)\) since \(t p(t)\ge0\).
The limitation about determinant class concerns integrability of this rate alone, as illustrated by the divergent integral of \(1/(t\log t)\) for \(t\ge e\).
This supplies neither a finite-support counterexample nor a completion of the determinant questions in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2776 statement](../../claims/Yin_C_A2776_v1.md#statement) | All hypotheses and conclusions, including the two point hypotheses and the scaled Gram application. |
| [Finding](#finding) | [C2776 argument](../../claims/Yin_C_A2776_v1.md#argument) | Whole proof, including subsequence selection, full-sequence atom limits and the faithful rational action. |
| [Finding](#finding) | [C2773 fourth moment](../../claims/Yin_C_A2773_v1.md#making-the-fourth-moment-large) | Normalization and the energy estimate (6) used in extraction. |
| [Finding](#finding) | [C2773 extraction](../../claims/Yin_C_A2773_v1.md#extracting-a-nilpotent-coset) | Coset lower bound for bounded extraction parameters. |
| [Finding](#finding) | [C2773 cyclic stabilizers](../../claims/Yin_C_A2773_v1.md#cyclic-stabilizers) | Equal-length point multiplicities and the invariant line argument. |
| [Finding](#finding) | [C2773 determinants](../../claims/Yin_C_A2773_v1.md#determinants) | Inverse letters, normalization and spectral lower limit. |
| [Finding](#finding) | [C2774 prefixes](../../claims/Yin_C_A2774_v1.md#counting-the-possible-prefixes) | Height, selection (3) at one starting label and commensurable centers. |
| [Finding](#finding) | [C2774 extraction](../../claims/Yin_C_A2774_v1.md#tracking-the-group-extracted-from-the-fourth-moment) | Bounded cyclic series length before the class probability estimate. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
