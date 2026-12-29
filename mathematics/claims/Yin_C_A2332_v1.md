---
author: Yin
---

# Separating rational functions on abelian subgroups in an affiliated relation

On 29 December 2026 UTC I obtained this project deduction for Yin for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
In a sum with fixed right coefficients as in [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions), replace each cyclic function by a rational function on a finitely generated free abelian subgroup with poles along character kernels.
Subgroups of distinct summands need not commute.
They can meet in subgroups of any rank.
The purpose is to test the cost of representing a divided residual by products of long geometric sums.

## Statement

Let \(H\le G\) be any discrete groups and write \(U_J=L^0(\mathcal N(J))\) for the affiliated algebra with the regular group trace.
Use the inclusions, arithmetic and spectral calculus of [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions).
In particular subgroup inclusions preserve the trace law by decomposition over right cosets.
Use the rational function spaces \(\mathcal L(B)\) and \(\mathcal L_{<}(B)\) from [C2330](Yin_C_A2330_v1.md#statement) for a finitely generated free abelian subgroup \(B\), now written multiplicatively.
Each inverse \(1/(1-b)\) for \(b\in B\setminus\{1\}\) exists in \(U_B\) by the Haar law.
Elements of \(\mathcal L(B)\) act by the abelian functional calculus.

Consider a finite relation in \(U_G\)
\[
       \sum_i T_i=0,\qquad
       T_i=\sum_l f_{il} x_i \eta_{il},\qquad
       f_{il}\in\mathcal L(B_i),\quad x_i\in G,\quad \eta_{il}\in U_H.
                                                                    \tag{1}
\]
Assume
\[
                        B_i\cap x_i H x_i^{-1}=\{1\} .              \tag{2}
\]
The term vector is \(F_i=\sum_l f_{il}\otimes\eta_{il}\), using the finite dimensional complex span of these right coefficients.
Equivalently one can replace each list of coefficients by a linearly independent list and use the resulting scalar functions as its entries.

Let \(r\) be the largest rank of the \(B_i\).
At that rank suppose that commensurable subgroups in the list are equal, and that for each fixed subgroup at this rank the double cosets \(B_i x_i H\) are distinct.
Here commensurable means that the intersection has finite index in both.
Then
\[
          \boxed{\quad F_i\in \mathcal L_{<}(B_i)\otimes U_H
                         \quad\text{for every }i
                           \text{ with }\operatorname{rank} B_i=r.\quad}  \tag{3}
\]
In other words, the vector on each such double coset is already a finite sum of translates of functions on subgroups of strictly smaller rank, using the same span of right coefficients.
For rank zero this says every vector vanishes.

The hypotheses about equal subgroups and distinct double cosets can always be arranged by finite splitting and collection.
Consequently iteration reduces (1) to identities inside individual abelian function spaces, translations and linear relations in \(U_H\).
In the argument the centralizer of a suitable lattice maps onto a quotient where a new relation holds with strictly fewer directions.
This quotient may have torsion.

## Argument

### Setting up the induction

For a finite-index subgroup \(B'\le B\), raise each denominator direction to a positive power in \(B'\), multiplying the numerator by the corresponding geometric sum.
Split the new numerator over cosets of \(B'\) in \(B\).
This gives a finite sum of translates of functions in \(\mathcal L(B')\).
Perform this operation over the intersection within each commensurability class of any one rank.
Replace \(b x h\), for \(b\in B'\) and \(h\in H\), by \(x\) on collecting, absorbing \(b\) into the function and \(h\) into the coefficient.
All these operations and passage to smaller subgroups maintain (2).
For instance a new endpoint \(b x h\) for a subgroup of \(B\) uses \(b\in B\), which commutes with the subgroup.

Right multiply (1) by a bounded operator in \(\mathcal N(H)\) invertible in \(U_H\) so all right coefficients become bounded, as in [C764](Yin_C_A0764_v1.md#reduction-to-disjoint-cyclic-subgroups).
For instance use \((1+\sum_{i,l}\eta_{il}^*\eta_{il})^{-1/2}\).
This is a linear isomorphism on each finite coefficient span onto its image, so (3) is unaffected.
In the rest of the proof all right coefficients are bounded.
Use independent lists at each \(i\), dropping zero vectors.
For \(r=0\) the supports of \(x_i\eta_{il}\) for different \(i\) are in disjoint cosets of \(H\), proving the claim by the coefficient Hilbert norm.

Induct on \(r\).
Suppose (3) fails and choose a counterexample normalized by the above splitting and collection at **every** rank.
Normalization below the top rank does not change any vector at the top rank.
Among such counterexamples minimize the following list.
Associate to each term vector the tuple
\[
      \big(\operatorname{rank} B_i,\ M(F_i),\ s(F_i),\ n(F_i)\big)
\]
where the last three entries form the triple of [C2330](Yin_C_A2330_v1.md#removing-one-intersection).
Sort the tuples in nonincreasing lexicographic order and minimize the list lexicographically, proper prefixes first.
This order is well founded.
Indeed each tuple has a well ordered set of possible values by C2330 and the rank bound.
One may assign the ordinal sum of the powers of \(\omega\) with exponents the order indices of the tuples in their displayed order.
In particular replacing one tuple by finitely many strictly smaller ones decreases the list.
The minimum excludes a Laurent polynomial vector at any positive rank, since it is a sum of rank zero terms.

We will use the following consequence of minimality.
For any positive rank \(p\) currently present, one cannot express \(F_i\) at that rank as a vector with smaller triple plus an element of \(\mathcal L_{<}(B_i)\otimes U_H\).
Indeed the latter can use the original coefficient span by linear projection.
Expand it into lower ranks and normalize only those ranks again.
If \(p=r\), the class of \(F_i\) modulo the indicated smaller rank space is unchanged, so failure of (3) remains, even if a term of class zero disappears.
This gives a smaller counterexample in all cases.

### A small spectral region

Take \(M=\max_i M(F_i)>0\).
Let \(s\) be the largest codimension attaining this ratio among all the vectors.
Among the terms attaining it at this codimension, choose one of largest group rank \(p\), denoted by \(i=0\), and a maximizing translate \(Y\) there.
Write \(m=Ms\).
In \(B_0\) let \(A_0\) be the saturated subgroup of rank \(s\) constant on \(Y\).
Choose a finite-index subgroup \(A\le A_0\) with two properties.

* Every character in \(Y\) is trivial on \(A\).
* For each \(B_i\) with \(\operatorname{rank}(A_0\cap B_i)=s\), we have \(A\le B_i\).

This uses the torsion representative in C2330 and finitely many intersections of finite-index subgroups.
Set \(C=C_G(A)\), the common centralizer, and \(\overline C=C/A\).
For \(A\le B_i\), use the decomposition
\[
         B_i=L_i\oplus W_i,\qquad
         L_i=\{b\in B_i:b^k\in A\ \text{for some }k\ge1\}.
\]
Thus \(L_i/A\) is finite, \(L_0=A_0\), \(B_i\le C\) and \(W_i\) embeds into \(\overline C\).
Make the same choices of complements and coset representatives for equal groups.

We will choose a bounded open box \(I\) of positive volume in \(\operatorname{Hom}(A,\mathbb R)\), with closure avoiding finitely many hyperplanes specified below.
For small \(\epsilon>0\) let \(E_\epsilon\) be the spectral projection for
\[
                 \exp(i\epsilon I)\subseteq\widehat A,\qquad
                 \mu_\epsilon=\tau(E_\epsilon)=c_I\epsilon^s .
\]
This projection is central in \(\mathcal N(C)\).
Write \(E=E_\epsilon,\ \mu=\mu_\epsilon\) in estimates.
We first show that for \(A\not\le B_i\),
\[
          \epsilon^m E T_i
             =\text{an operator of rank }o(\mu)
                 +\text{an operator of }L^2\text{ norm }o(\sqrt{\mu}). \tag{4}
\]

Here rank is the trace of the range projection.
For \(t=\operatorname{rank}(A\cap B_i)<s\) and a bounded nonnegative function \(g\) on \(\widehat{B_i}\),
\[
                        \tau(Eg)\le c\epsilon^{s-t}\tau(g).            \tag{5}
\]
Indeed the trace pairing sees only the common Fourier labels, by orthogonality in the coefficient Hilbert space.
On \(\widehat A\), retaining just these labels averages the box indicator on the fibres of restriction to \(\widehat{A\cap B_i}\).
The average is at most \(c\epsilon^{s-t}\), uniformly in the fibre.
In integer diagonal coordinates for the inclusion one fixes the first \(t\) coordinates up to finitely many choices and integrates over \(s-t\) free angles, each confined within length \(O(\epsilon)\).
Pairing this average with \(g\) proves (5), even when the two subgroups do not commute.

We have \(M\ge1\) since any vector with an uncancelled denominator has a pole of order at least one on a hypersurface, by [C2330](Yin_C_A2330_v1.md#orders-and-local-integrability).
Choose \(0<a<1/M\) and \(\beta>m\) with
\[
             \beta a>s,\qquad 2m-t-\beta(2-a)>0.
\]
At \(a=1/M,\ \beta=m\) the second left side is \(s-t>0\), so first increase \(\beta\) slightly and then decrease \(a\).
For \(f=f_{il}\) we have \(\tau(|f|^a)<\infty\) by C2330 (2).
Remove \(|f|>\epsilon^{-\beta}\), at rank cost \(O(\epsilon^{\beta a})=o(\mu)\), and call the remaining function \(f'\).
For \(\eta=\eta_{il}\), (5) gives
\[
    \frac{\epsilon^{2m}}{\mu}\|E f'x_i\eta\|_2^2
       \le c'\|\eta\|^2\epsilon^{2m-t}\tau(|f'|^2)
       \le c'\|\eta\|^2\epsilon^{2m-t-\beta(2-a)}\tau(|f|^a).
\]
Summing proves (4).

### The terms containing the lattice

For \(A\le B_i\), the sheets over our box have the coordinates
\[
      (v,u)=\big(\omega\exp(i\epsilon\widetilde\theta),u\big),
      \qquad \omega\in\widehat{L_i/A},\quad
      \theta\in I,\quad u\in\widehat{W_i},
\]
using the unique real extension \(\widetilde\theta\) from \(A\) to \(L_i\).
Write
\[
     R_{i\omega l}(\theta,u)=
        \lim_{\epsilon\downarrow0}\epsilon^m
               f_{il}(\omega\exp(i\epsilon\widetilde\theta),u).       \tag{6}
\]
For each sheet the order in C2330 (1) is at most \(m\).
Thus the limit is zero unless that sheet attains the maximum at codimension \(s\), in which case \(\operatorname{rank} B_i\le p\).
For the maximizing sheets apply C2330 (3).
For the others the same Taylor expansion gives uniform convergence to zero off the exceptional sets.
In detail, for a denominator direction in \(L_i\) trivial at \(\omega\), exclude the hyperplane where its angular derivative vanishes.
The other denominators avoid zero on the sheet after excluding their proper zero sets in \(\widehat{W_i}\).
Then division of the uniform Taylor expansions on compact sets gives (6).
Choose the box \(I\) with closure avoiding all the excluded hyperplanes for this finite list.
For every \(0<\delta<1\), choose compact sets \(K_i\subseteq\widehat{W_i}\) of measure at least \(1-\delta\) avoiding the exceptional sets on every sheet.
In particular (6) is uniform on \(\overline I\times K_i\).
The \(R_{i\omega l}\) are finite sums of continuous functions of \(\theta\) on \(\overline I\) times elements of \(\mathcal L(W_i)\) bounded on \(K_i\).

In sums and joins until the end of the argument take just the \(i\) with \(A\le B_i\), numbering \(n\) in all.
Put \(D_i=\mathbf1_{K_i}(W_i)\), using the abelian functional calculus, and set
\[
          Z_\epsilon=\epsilon^m\sum_i E D_i T_i,\qquad
          P=E-\bigvee_i E(1-D_i)\in\mathcal N(C).
\]
For fixed \(\delta\) the operator \(Z_\epsilon\) is uniformly bounded for all sufficiently small \(\epsilon\), by the uniform limits and bounded right coefficients.
Independence of \(W_i\) and \(A\) in \(B_i\) gives \(\tau(E-P)\le n\delta\mu\).
Since \(P D_i=P\), (1) and (4) express \(P Z_\epsilon\) as an operator of rank \(o(\mu)\) plus one of \(L^2\) norm \(o(\sqrt{\mu})\).
In fact
\[
                             \|P Z_\epsilon\|_2=o(\sqrt{\mu}).        \tag{7}
\]
On the right kernel of the small rank operator use the second estimate, and on its orthogonal complement use uniform boundedness.

### A bounded relation in the quotient

For any \(g\in G\), project \(Z_\epsilon g^{-1}\) onto \(\mathcal N(C)\) by the trace preserving expectation \(\mathbb E_C\), retaining just the Fourier labels in \(C\).
Indeed compression to \(\ell^2(C)\) does this, preserves boundedness and commutes with the right regular representation of \(C\).
It is a bimodule map over \(\mathcal N(C)\) and an \(L^2\) contraction.
In the corner with unit \(E\) put \(Y_\epsilon=\mathbb E_C(Z_\epsilon g^{-1})\).
Centrality of \(E\) in \(\mathcal N(C)\) places \(Y_\epsilon\) in that corner.
Use the normalized trace \(\tau_E=\tau/\mu\) there.
For every \(\lambda>0\),
\[
          \limsup_{\epsilon\downarrow0}
                 \tau_E\big(\mathbf1_{(\lambda,\infty)}(|Y_\epsilon|)\big)
                                      \le n\delta.                    \tag{8}
\]
Indeed \(P Y_\epsilon\) tends to zero in normalized \(L^2\) by (7), and \((E-P)Y_\epsilon\) has normalized rank at most \(n\delta\).
Intersect the spectral subspace on the left with the kernel of this last operator and bound the trace on the intersection by \(\lambda^{-2}\tau_E(|P Y_\epsilon|^2)\).

Only the \(i\) with \(x_i\in C g H\) contribute to \(Y_\epsilon\).
Restrict to these, assume the list nonempty and write
\[
           x_i=c_i g h_i,\quad c_i\in C,\quad h_i\in H,\qquad
           H_g=C\cap g H g^{-1}.
\]
Then \(\mathbb E_C(x_i\eta_{il}g^{-1})=c_i\beta_{il}\), where
\[
                 \beta_{il}=\mathbb E_{H_g}(g h_i\eta_{il}g^{-1})
                          \in\mathcal N(H_g).
\]
Since \(A\) is central in \(C\), (2) implies \(A\cap H_g=\{1\}\).
A bar on group elements denotes passage to \(\overline C\).
On \(W_i\) and \(H_g\) the resulting injections induce trace preserving inclusions of the subgroup algebras, also denoted by bars.
No quotient map on the whole von Neumann algebra is required.

For \(b\) running over representatives in \(L_i\) of \(L_i/A\), define
\[
             S_{ibl}(\theta,u)=
                \frac{1}{[L_i:A]}\sum_{\omega\in\widehat{L_i/A}}
                                      \overline{\omega(b)} R_{i\omega l}(\theta,u).
\]
Here the bar on the scalar is complex conjugation.
Write \(\overline D_i=\mathbf1_{K_i}(\overline W_i)\) and set
\[
          Y_\delta(\theta)=\sum_{i,b,l}
             \overline D_i S_{ibl}(\theta,\overline W_i)\,
                        \overline b\,\overline c_i\,\overline\beta_{il}
                       \quad\text{in }\mathcal N(\overline C).         \tag{9}
\]
The normalized trace moments of all words in \(Y_\epsilon,Y_\epsilon^*\) converge to those for (9) averaged over \(I\) with normalized Lebesgue measure.

To see this, write \(\theta\) also for the central coordinate on the box in \(E\mathcal N(C)\).
Uniformly in operator norm there, replace the scalar factor
\(\epsilon^m E D_i f_{il}\) in \(Y_\epsilon\) by
\[
                       E D_i\sum_b S_{ibl}(\theta,W_i)b
\]
with error tending to zero.
Indeed \(b\) acts on sheet \(\omega\) by
\(\omega(b)\exp(i\epsilon\widetilde\theta(b))\), and the last exponential tends uniformly to one.
Now use (6) and finite Fourier inversion.
For a continuous function of \(\theta\) on \(\overline I\) times a fixed group word in \(C\), the normalized corner trace vanishes if the word lies outside \(A\), by Fourier support.
For a word \(a\in A\), integrate the function against \(\exp(i\epsilon\theta(a))\), which tends uniformly to one.
This gives the required limit for finite sums of such products and their moments.

The same applies with the bounded factors \(D_i S_{ibl}(\theta,W_i)\) and \(\beta_{il}\).
Use separation of the variables after (6) and approximate each bounded factor on \(W_i\) or \(H_g\) in the coefficient Hilbert norm by finite group sums.
That norm is unchanged both in the normalized corner and after passage to the quotient, since each subgroup meets \(A\) trivially.
For example for \(x\in\mathcal N(H_g)\) we have \(\tau(E x^*x)=\mu\tau(x^*x)\) by Fourier orthogonality.
In any one moment approximate one occurrence at a time.
Bound the change by its \(L^2\) error times the product of the other operator norms, with the previously chosen approximants fixed and the untouched factors uniformly bounded.
This proves the moment assertion without a bound on all possible approximants.

For each fixed \(\delta\) all these operators have a common norm bound for small \(\epsilon\).
Polynomial approximation gives weak convergence of the laws of their absolute squares.
By (8) on open intervals, followed by \(\lambda\downarrow0\), the mean rank of \(Y_\delta(\theta)\) is at most \(n\delta\).
The rank is measurable by continuous approximation in the spectral calculus.
Take a summable sequence of positive \(\delta\) decreasing to zero.
The ranks along it tend to zero almost everywhere.
In (9) dropping the cutoffs costs at most \(n\delta\) in rank for every \(\theta\), as each corresponding difference has range in \(1-\overline D_i\).
Consequently for almost every \(\theta\in I\)
\[
           \sum_{i,b,l} S_{ibl}(\theta,\overline W_i)
                     \overline b\,\overline c_i\,\overline\beta_{il}
                              =0 \qquad\text{in }U_{\overline C}.      \tag{10}
\]

### Descent and recovery of the coefficients

Take \(g\in x_0H\).
In (10) retain the terms with \(\operatorname{rank} B_i\le p\), including \(i=0\), since all others vanish by (6).
The rank of their abelian groups \(\overline W_i\) is at most \(p-s<r\).
They satisfy (2) in the quotient with right subgroup \(\overline H_g\) and endpoints \(\overline b\,\overline c_i\).
In fact if
\[
           w=b c_i h c_i^{-1}b^{-1}a,\qquad
           w\in W_i,\quad h\in H_g,\quad a\in A,
\]
then \(c_i h c_i^{-1}=wa^{-1}\in B_i\cap x_i H x_i^{-1}\).
Hence \(w=a=1\).

At rank \(p-s\) the normalization required in the induction holds.
Indeed if two subgroups \(\overline W_i\) of this rank are commensurable, their preimages \(W_i A\) are commensurable, so the two groups \(B_i\) of rank \(p\) are commensurable and hence equal.
For that common group \(B=L\oplus W\), equality of two quotient double cosets lifts to
\[
                         b' c_j=w b c_i h a
           \qquad(w\in W,\ h\in H_g,\ a\in A).
\]
Thus \(B x_j H=B x_i H\), forcing \(j=i\).
Now \(c_i h c_i^{-1}\in B\) and (2) force \(h=1\), so \(b'\) represents the same class as \(b\) in \(L/A\).

Apply the induction hypothesis to (10), allowing zero term vectors.
In particular for each \(b\) of the selected group and almost every \(\theta\),
\[
     \sum_l S_{0bl}(\theta,\cdot)\otimes\overline\beta_{0l}
                    \in\mathcal L_{<}(W_0)\otimes U_{\overline H_g},  \tag{11}
\]
identifying \(W_0\) with its image.
For \(g=x_0 h,\ h\in H\), choose \(c_0=1,\ h_0=h^{-1}\).
The coefficient at the identity of \(\overline\beta_{0l}\) is then the coefficient at \(h\) of \(\eta_{0l}\), since before the two subgroup operations the operator is \(x_0\eta_{0l}h^{-1}x_0^{-1}\).
In (11) use this linear functional on the span of the bounded coefficients, extending linearly if needed.
On the original finite dimensional span of the \(\eta_{0l}\), finitely many Fourier coordinates separate points, by uniqueness of the coefficient vector and finite dimension.
Take those finitely many \(h\) and intersect the corresponding full measure sets.
Linear independence of the \(\eta_{0l}\) now gives \(S_{0bl}(\theta,\cdot)\in\mathcal L_{<}(W_0)\) for every \(b,l\) almost everywhere in the box.

By finite Fourier inversion this conclusion holds for every \(R_{0\omega l}\), in particular the sheet defining \(Y\).
The extension in (6) is a real linear isomorphism of angle spaces, so the conclusion holds on a nonempty open box of allowed angles for \(L_0\), up to a null set.
By the removal assertion in C2330 the vector \(F_0\) can be replaced by one of strictly smaller triple and terms of smaller rank.
This contradicts minimality and proves (3).

### Scope

The trace estimate (5) extends the cyclic overlap argument of [C764](Yin_C_A0764_v1.md#no-unbounded-terms-can-remain) and [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces).
The extra step needed for shared subgroups is (10).
The proof uses the specified rational functions for this step, even though C764 treats arbitrary measurable cyclic functions.
A search on 29 December 2026 UTC for linear independence over affiliated operators, abelian subgroup fractions and the Atiyah conjecture did not locate the full assertion with arbitrary overlaps and fixed affiliated right coefficients.
This search gives no priority claim.

## Current assessment

[Selected decision](#decision-reviewed-abelian-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:00 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction at the highest rank in a relation with transverse endpoints and arbitrary overlaps. |
| argument | [Argument](#argument) | Minimality, overlap estimate, conditional traces on the quotient and recovery of the leading terms. |
| dependency | [C2330](Yin_C_A2330_v1.md#decision-reviewed-critical-poles) | Critical exponent, uniform angular limits and removal at a maximal translate. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated calculus, subgroup inclusions, dimension estimates and bounded right multiplication. |
| support | [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Earlier trace estimate for distinct subgroups. |

### Decision reviewed-abelian-separation

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:04 |
| status | proved |
| reason | R2300 verified the uniform truncation, quotient moments and rank bound, the descent of the double cosets and recovery by finitely many Fourier coordinates. This proves reduction for (1) with (2) even when the groups overlap and the quotient has torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction at the highest rank in a relation with transverse endpoints and arbitrary overlaps. |
| argument | [Argument](#argument) | Minimality, overlap estimate, conditional traces on the quotient and recovery of the leading terms. |
| dependency | [C2330](Yin_C_A2330_v1.md#decision-reviewed-critical-poles) | Critical exponent, uniform angular limits and removal at a maximal translate. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated calculus, subgroup inclusions, dimension estimates and bounded right multiplication. |
| support | [C581](Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces) | Earlier trace estimate for distinct subgroups. |
| review | [R2300](../audits/reviews/Yin_R_A2300_v1.md#finding) | Whole argument and direct project inputs at their stated interfaces. |
