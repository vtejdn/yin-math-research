---
author: Yin
---

# A qualitative obstruction from the action on a single abelian subgroup

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) the scaled Gram identity requires a lower tail on every sufficiently large logarithmic scale.
To rule it out one can dispense with a uniform rate of escape in [C2774](Yin_C_A2774_v1.md#hypotheses-on-the-action).
We describe the subgroup of the acting free group that would have to preserve a finite set of abelian commensurability classes.

## Statement

### A necessary finite orbit

Take a positive contraction \(P\) of finite group support over a torsion-free discrete group \(G\), of size \(k\ge1\).
Use left convolution, regular probability trace summed over the matrix diagonals, denoted \(\mathrm t\), and
\[
           p(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(P).
\]
Assume the numerical identity coefficient \(P_e\) is positive definite.
Let the abstract free group \(F=\mathbb F(a,b)\) act by group automorphisms, with
\[
                   (aP)^2\le C P,\qquad(bP)^2\le C P
                              \qquad(C\ge1).                          \tag{1}
\]
Assume that for each nonidentity label in \(P\), the number of positive words of any one length sending it to any one point is bounded independently of length and point.
This holds in particular if the point stabilizers of these labels in \(F\) are cyclic.

Define
\[
                       \Lambda=\langle a^{-j-1}b a^j:j\ge0\rangle\le F .
\]
If
\[
                        \limsup_{t\to\infty}t p(t)>0,                 \tag{2}
\]
there is a nontrivial finitely generated abelian subgroup \(U\le G\) whose commensurability class has finite orbit under \(\Lambda\).
Two subgroups are commensurable when their intersection has finite index in both.
In particular, for that \(U\) the number of classes of \(wU\), over all positive words \(w\) of length \(n\), is bounded independently of \(n\).
The classes themselves may depend on \(n\).
If all \(\Lambda\)-orbits of such classes are infinite, then \(p(t)=o(1/t)\).
This rate alone does not imply determinant class.

### A rational representation of the stabilizer

If the point stabilizer of **every** nonidentity element of \(G\) is cyclic, then in (2) the stabilizer
\[
                     \Lambda_0=\{v\in\Lambda:vU\sim U\}
\]
has a faithful representation in \(\operatorname{GL}(U\otimes_{\mathbb Z}\mathbb Q)\) by the actual commensurations of \(U\).
No two noncommuting elements have a common fixed nonzero rational vector.
In particular \(\operatorname{rank}_{\mathbb Z} U\ge2\).

These necessary conditions apply to any injective finite square \(A\) over \(\mathbb C G\) in
\[
        X=AA^*=\lambda\,\alpha(A)\beta(A)^*,\qquad |\lambda|>1,
\]
when imposing the corresponding point hypothesis, with \(P=X/\max(1,\|X\|)\), \(a=\alpha^{-1}\), \(b=\beta^{-1}\).
We do not assume that \(\Lambda\) or either generator of \(F\) fixes \(U\) as an actual subgroup.

## Argument

### Fixing a subgroup before taking long prefixes

Use [C2773](Yin_C_A2773_v1.md#orbit-data-and-the-bound) with \(\delta>0\) bounding \(P_e\) below and \(T=\log(2C/\delta)\).
If there are no nonidentity labels then (2) fails by the gap.
The uniform point bound \(B_n\le B\) on the support follows by finiteness, with the cyclic case covered by the equal-length word count in [C2773](Yin_C_A2773_v1.md#cyclic-stabilizers).
By monotonicity of \(p\), (2) implies \(2^n p(T2^n)\ge c>0\) for unbounded \(n\), taking \(T2^n\le t<T2^{n+1}\) on a witnessing sequence.

Use the fourth moment extraction in [C2773 (6)](Yin_C_A2773_v1.md#extracting-a-nilpotent-coset) and [the length bound in C2774](Yin_C_A2774_v1.md#tracking-the-group-extracted-from-the-fourth-moment).
Only the covering calculation preceding the use of (5) there is needed, with no hypothesis on class probabilities.
Indeed \(V_0\) there is bounded above by \(K_0 B^4/c\) at these lengths.
Thus one fixed nonidentity label \(g\) of \(P\), after passing to a subsequence, has a fixed positive probability lower bound for landing in a left coset of a nilpotent subgroup admitting a central series of cyclic factors of bounded length.
The subgroup and coset may vary with \(n\).

Use \(h(L)\) as in C2774, the largest number of successive infinite indices in a subgroup chain.
For this one \(g\) let \(b_n(h;g)\) be the supremum of the probability of landing in a left coset \(xL\) with \(h(L)\le h\), allowing all nilpotent subgroups with a finite central series of cyclic factors.
Take the least \(h\) with \(\limsup_n b_n(h;g)>0\).
It is finite by the extraction and positive since \(b_n(0;g)\le B/2^n\).
Choose \(\delta_0>0\) so that for infinitely many \(n\) we have cosets \(x_n L_n\) of probability at least \(\delta_0\) at that height, and fix \(l\) with \(b_l(h-1;g)<\delta_0/4\).
Take the subgroups \(L_n\) to be nontrivial by discarding finitely many lengths.

Write \(w=u v\), with \(v\) the suffix of fixed length \(l\) and \(u\) of length \(n-l\).
A fraction at least \(\delta_0/2\) of prefixes have conditional probability at least \(\delta_0/2\) of a hit.
For each such prefix use [the independent selection in C2774 (3)](Yin_C_A2774_v1.md#counting-the-possible-prefixes).
The argument uses only the bound at the one initial label \(g\) for the discarded lower height.
With probability at least \((\delta_0/4)^{h+1}\), the differences of the \(h+1\) independent suffix images from the first generate a subgroup of finite index in \(u^{-1}L_n\).
Consequently there is a tuple of actual suffixes whose difference subgroup is carried to finite index in \(L_n\) by a fraction at least \((\delta_0/2)(\delta_0/4)^{h+1}\) of prefixes.
Only finitely many tuples are available at the fixed \(l\).
Along a further subsequence fix one tuple and denote its difference subgroup by \(J\).
It is nontrivial and nilpotent with a finite central series of cyclic factors.

By the center argument of C2774, a fixed positive fraction of prefixes now sends the commensurability class of \(Z(J)\) to the class of \(Z(L_n)\).
Here \(Z(J)\) is a fixed nontrivial finitely generated abelian subgroup.
The claim concerns a single starting class, even though the target can change at every length.

### An atom persisting at unbounded lengths

Let \(a,b\) act by bijections on any set.
Starting at a point \(z\), let \(\mu_n\) be the distribution of its image by a uniformly chosen positive word of length \(n\), starting with \(\mu_0\) the point mass.
If the maximum atom has positive upper limit, there is some \(N\) such that **a point in the support of \(\mu_N\)** has finite \(\Lambda\)-orbit.

Indeed for each \(j\ge1\) the sum of the \(j\) largest atom masses, padding by zeros, is nonincreasing.
This follows by taking the supremum of the mass on at most \(j\) points and using
\(\mu_{n+1}=(a_*\mu_n+b_*\mu_n)/2\).
Thus the \(j\)-th largest mass converges to a number \(d_j\).
We have \(d_1>0\), \(d_j\le1/j\), so choose \(r\) with \(d_r>d_{r+1}\).
At all sufficiently large times the top \(r\) points form a well-defined set \(E_n\) with a uniform gap to the remaining atoms.
Moreover
\[
  \|a_*\mu_n-b_*\mu_n\|_2^2
             =4(\|\mu_n\|_2^2-\|\mu_{n+1}\|_2^2)\longrightarrow0
\]
since the norms decrease.
Hence \(a E_n=b E_n\) eventually, since otherwise one coordinate would differ by the uniform gap.
The common set is \(E_{n+1}\) by averaging.
For all \(j\ge0\), starting at a sufficiently large \(N\),
\[
                  b a^j E_N=b E_{N+j}=a^{j+1}E_N .
\]
This proves invariance of \(E_N\) under \(\Lambda\).
Conversely, from a finite \(\Lambda\)-invariant set \(E\) both letters send \(a^j E\) to \(a^{j+1} E\).
Thus the numbers of images at each length of any point of \(E\) are bounded by \(|E|\).
Apply the result to the class of \(Z(J)\) and take for \(U\) any of its images at the indicated \(N\) in \(E_N\).

### The action on rational vectors

For \(v\in\Lambda_0\), the actual isomorphism by \(v\) sends the finite-index subgroup \(U\cap v^{-1}U\) into \(U\) with finite-index image.
Extend it by rational linearity.
The subgroup \(U\) is free abelian of finite rank by torsion-freeness and finite generation.
The extension is unique and invertible, and respects composition since the defining maps compose on a subgroup of finite index.
Explicitly for \(v_1v_2\) take elements of the domain for \(v_2\) whose images are in the domain for \(v_1\).
Any common fixed nonzero rational vector of two such maps has a nonzero multiple in \(U\) lying in both actual domains.
It is fixed as an element of \(G\).
Cyclicity of the point stabilizer forces the two maps' defining elements in \(\Lambda_0\) to commute.

The group \(\Lambda_0\) is nonabelian.
It has finite index in \(\Lambda\), so contains positive powers of both \(a^{-1}b\) and \(a^{-2}ba\).
These powers do not commute, since \(a\) and \(a^{-1}b\) form a free basis and the commutator of the two indicated powers is reduced in this basis after expanding the conjugation.
The representation kernel is abelian by the common fixed vector property.
A nontrivial abelian normal subgroup would force \(\Lambda_0\) to preserve its common axis in the free group's tree and hence to be cyclic, by the argument of C2773.
Therefore the representation is faithful, which also excludes rank one.

The scaled Gram application follows from (1) and the strictly positive lower limit in [C2773](Yin_C_A2773_v1.md#determinants) with the two inverse letters.
The conditions are necessary and do not construct such an identity.

## Current assessment

[Selected decision](#decision-reviewed-qualitative-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A necessary finite orbit for (1)–(2) at bounded point multiplicity, the rational action with cyclic point stabilizers and the scaled Gram application. |
| argument | [Argument](#argument) | Minimal height and fixed suffix choices, ordered masses under averaging, a finite invariant set and commensurations of the center. |
| dependency | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | Fourth moment and coset estimate, cyclic coset and axis arguments, and the scaled Gram lower bound. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height bound for the extracted nilpotent subgroup, sampling before the class probability estimate, and transport of the centers. |

### Decision reviewed-qualitative-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-31T16:58 |
| status | proved |
| reason | With bounded point multiplicities one fixed starting class has a bounded family of images at each length after a finite prefix. The orbit belongs to the subgroup in the statement, and the little-oh conclusion alone leaves open integrability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A necessary finite orbit for (1)–(2) at bounded point multiplicity, the rational action with cyclic point stabilizers and the scaled Gram application. |
| argument | [Argument](#argument) | Minimal height and fixed suffix choices, ordered masses under averaging, a finite invariant set and commensurations of the center. |
| dependency | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | Fourth moment and coset estimate, cyclic coset and axis arguments, and the scaled Gram lower bound. |
| dependency | [C2774](Yin_C_A2774_v1.md#decision-reviewed-orbit-classes) | Height bound for the extracted nilpotent subgroup, sampling before the class probability estimate, and transport of the centers. |
| review | [R2762](../audits/reviews/Yin_R_A2762_v1.md#finding) | Independent review of the complete proof, with the fixed counting and sampling results as inputs. |
