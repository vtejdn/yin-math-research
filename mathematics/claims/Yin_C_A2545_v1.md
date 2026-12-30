---
author: Yin
---

# An integer estimate for a separated band of a signed kernel

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I considered a way around the component restriction in [C2544 (5)](Yin_C_A2544_v1.md#two-bands-in-the-cubic-examples).
One can use the isolation of a whole band at the large end of the singular law.
The estimate below concerns that band alone.
It requires no assumption about ranks over group rings.

## Statement

Let \(G\) be torsion-free and let \(X\) be the disjoint union of \(N\ge1\) copies of the free right \(G\)-set \(G\).
Call the copy containing a site its type.
Use the sum \(\mathrm t\) of the \(N\) regular diagonal traces.
Let \(H\) on \(\ell^2(X)\) commute with right translation and be selfadjoint and positive semidefinite, with real entries and
\[
                      \sum_y|H_{xy}|\le1\quad(x\in X).
\]
Thus \(0\le H\le I\) by symmetry and the row bound.
For \(R>2\) put
\[
 P=\mathbf1_{[1-1/R,1]}(H),\qquad M=\mathbf1_{(1/R,1-1/R)}(H).
\]
There is an absolute threshold for \(R\) above which
\[
  0<\theta\le1,\qquad
  \log(2N/\theta)\le R^{1/200},\qquad
  \mathrm t M\le\frac{\theta}{NR}                                  \tag{1}
\]
imply, for some nonnegative integer \(d\),
\[
                  d-\mathrm t M\le\mathrm t P\le d+\theta.          \tag{2}
\]
In fact \(d\) can be taken to be the number of orbits of a family of disjoint finite signed sets as described below.
In particular, when the middle band has zero trace and \(N\) is fixed, the error allowed on the right can be exponentially small in a power of \(R\).

## Argument

### Signed sets and their boundaries

Write \(p_{xy}=|H_{xy}|\), \(\sigma_{xy}=\operatorname{sign} H_{xy}\) with sign one allowed at zeros, and \(r_x=1-\sum_y p_{xy}\).
For real \(f\in\ell^2(X)\) write
\[
 {\cal E}(f)=\langle f,(I-H)f\rangle
  =\sum_x r_x f_x^2+\tfrac12\sum_{x,y}p_{xy}(f_x-\sigma_{xy}f_y)^2.    \tag{3}
\]
A signed finite set \(S\) has function \(u\) with values in \(\{1,-1\}\) there and zero elsewhere.
Its cost is \({\cal E}(u)\).
It includes all exit weight, all row deficits on the set and four times the weight of unordered internal pairs with inconsistent signs.
A negative diagonal contributes twice its weight.
For disjoint sets the weight between them always uses one orientation only.
Restriction to \(L\subset S\) has cost at most the original cost plus the weight between \(L\) and \(S\setminus L\), by (3).

For the signed thresholds \(u_a(x)=\operatorname{sign}(f_x)\mathbf1_{\{|f_x|^2>a\}}\) one has
\[
 \int_0^\infty {\cal E}(u_a)\,da\le C\|f\|_2\sqrt{{\cal E}(f)},\qquad
 \int_0^\infty |\operatorname{supp}u_a|\,da=\|f\|_2^2.               \tag{4}
\]
Indeed for two real numbers \(b,c\), integrate the squared difference of the two threshold values.
For like signs this gives \(|b^2-c^2|\) and for opposite signs it gives that difference plus \(4\min(b^2,c^2)\).
Both are at most \(2|b-c|(|b|+|c|)\).
Apply this also with one value zero for the deficits, then use Cauchy–Schwarz and the row and column sums in (3).
All nonzero thresholds have finite support for \(a>0\).

Set
\[
                 s=R^{-1/100},\qquad \alpha=s^4,\qquad \delta=s^{20}.
\]
Fix a sufficiently large absolute constant \(K\), specified by the estimates at the end.
Select as many nonempty signed finite sets as possible subject to the following conditions.

1. Their right translates, indexed by the chosen set and by the group element, are pairwise disjoint as sets of sites.
2. Each chosen set \(C\) has cost at most \(K s^2 |C|\).
3. For every \(L\subset C\) the weight of the sign-consistent pairs across the cut in \(C\) is at least
   \((s/10)\min(|L|,|C\setminus L|)\).

The first condition just says that a type occurs at most once in the entire chosen list.
This follows from free transitivity on each type.
Thus a maximum number \(d\le N\) exists, possibly zero.
Write \(Q\) for the projection onto the span, with closure, of all the translated signed indicators.
The indicators normalized by the square roots of their sizes are an orthonormal family.
There is one unit of trace per chosen set by the equivariant isometry from a copy of \(\ell^2(G)\), giving \(\mathrm t Q=d\).

The compression of \(I-H\) to this family has norm at most \(2K s^2\).
Indeed the diagonal entry at \(C\), also using this letter for a translate, is the cost per site.
The sum of absolute off-diagonal entries weighted by \(\sqrt{|C'|/|C|}\) in row \(C\) is bounded by the exit weight divided by \(|C|\), by disjointness.
These bounds give the norm estimate by applying \(2|ab|\le t|a|^2+|b|^2/t\) with the indicated weight on each pair.
In particular the range of \(Q\) has zero intersection with the spectral space of \(H\) through \(1/R\) for large \(R\).
The trace dimension inequality gives the lower bound in (2).

### A bounded almost invariant function

Suppose \(\mathrm t P>d+\theta\).
The projection \(F\) onto \(\operatorname{ran}P\cap\ker Q\) has trace greater than \(\theta\).
All projections here preserve the real subspace, by conjugation invariance.
Let \(x_0\) maximize \(F_{xx}\) over the \(N\) types and put \(b^2=F_{x_0 x_0}>\theta/N\).
Then
\[
          w=F\delta_{x_0}/b^2,\qquad
          w_{x_0}=1,\quad \|w\|_\infty=1,\quad
          \|w\|_2^2=b^{-2}<N/\theta .
\]
The sup norm follows by Cauchy–Schwarz for entries of a projection.
The signed sum of \(w\) on every chosen set and every translate vanishes.

We need an estimate uniform even when \(b\) is very small.
Namely,
\[
                     \|(I-H)w\|_\infty\le C R^{-1/2}.               \tag{5}
\]
To prove it set \(J=\lceil R^{1/200}\rceil\), \(m=\lfloor R^{3/4}\rfloor\) and use the polynomial
\[
                 U(t)=\sum_{j=0}^{J-1}(-1)^j\binom tj(I-H)^j w.
\]
At integers \(0\le i\le m\), the difference from \(H^i w\) has sup norm at most \((m/R)^J\|w\|_2=o(1)\).
This follows first in Hilbert norm by Taylor's formula for \((1-z)^i\) at zero on \(0\le z\le1/R\), with remainder at most \(\binom iJ z^J\) for \(i\ge J\) and zero otherwise.
Use \(Pw=w\) and (1).
All \(H^i w\) have sup norm at most one by the absolute row sums.

For any coordinate polynomial \(p\) of \(U\) we have \(\max_{[0,m]}|p'|\le C J^3 m^{-1}\max_{[0,m]}|p|\).
Indeed after rescaling to \([-1,1]\), expand \(p(\cos t)\) in cosines by orthogonality.
Each coefficient is at most twice its sup norm, and the degree \(j\) cosine polynomial in \(\cos t\) has derivative bounded by \(j^2\) since \(|\sin jt|\le j|\sin t|\).
Summation and rescaling give the estimate.
Comparing a point of maximum with a nearest integer now bounds the maximum by three for large \(R\).
Apply the derivative bound between zero and one, where the polynomial values are exact, to obtain (5).

### Cutting while keeping the cost small

We first find a nonempty signed set \(S\) of size at most \(4N/\theta\) with cost at most \(\delta |S|\) and signed average \(|S|^{-1}\sum_{x\in S}u_x w_x\ge1-s\).
Use \(J_0=\lceil 4 R^{1/200}\rceil\) equally spaced intervals between \(1-s\) and \(1\), of length \(h=s/J_0\).
The counts of \(|w|\ge a\) at their endpoints lie between one and \(4N/\theta\).
By (1) one downward step at most doubles the count.
Let \(a\) be its lower endpoint, \(n_a\) the count there, and take \(f_x=\operatorname{sign}(w_x)(|w_x|-a)_+\).
Then \(\|f\|_2^2\ge h^2 n_a/2\).
The truncation is odd, increasing and one-Lipschitz, so each term of (3) and its bilinear version gives
\[
           {\cal E}(f)\le\langle f,(I-H)w\rangle
                       \le C R^{-1/2} n_a
\]
by (5).
By (4) a nonempty threshold has cost per site \(O(R^{-1/4}/h)=o(\delta)\).
It has the required signed average and size.

For a current signed set \(S\) of size \(n\) and cost at most \(\delta n\), seek a cut with both parts of size at least \(\alpha n\) and with internal weight across the cut at most \(s\) times the smaller size.
Use all the absolute weights, irrespective of signs.
If there is such a cut choose the side \(L\) with larger signed average of \(w\), allowing either in a tie.
Write \(l=|L|\), \(j=\min(l,n-l)\), \(v=u\mathbf1_L\).
The restriction estimate gives
\[
                 {\cal E}(v)\le\delta n+s j\le 2s j .              \tag{6}
\]
To restore the small cost per site, use \(f=Hv\).
For every threshold of \(|f|\) between \(1/3\) and \(2/3\) the signed set function \(u'\) satisfies
\[
           \|u'-v\|_2^2\le 36\|f-v\|_2^2\le 36{\cal E}(v).
\]
Indeed a changed site costs at least \(1/9\) before rounding, and \(0\le I-H\le I\).
By the spectral bounds and (1),
\[
 {\cal E}(Hv)\le R^{-1}l+\|Mv\|_2^2
             \le R^{-1}l+l^2\mathrm t M\le 5R^{-1}l .               \tag{7}
\]
For the middle term every column \(M\delta_x\) has norm at most \(\sqrt{\mathrm t M}\).
We used \(n\le4N/\theta\), which will be preserved.
Integrate (4) on \(1/9\le a\le4/9\) to choose such a threshold with cost \(O(R^{-1/2}l)\).
Its size \(n'\) satisfies \(|n'-l|\le72s j\), so its cost is at most \(\delta n'\) and \(n'\le n-(n-l)/2\) for large \(R\).
The loss in signed average compared to \(L\) is at most \(C s j/l\) by the same count of changed sites and \(|w|\le1\).
Here \(j/l\le2(n-l)/n\le4\log(n/n')\).
Consequently the procedure terminates at a nonempty signed \(S\) with no such cut, and there
\[
         {\cal E}(u)\le\delta n,\qquad
         n^{-1}\sum_{x\in S}u_x w_x\ge 1-s-O(s\log(4N/\theta))
                                         =1-o(1).                  \tag{8}
\]
Since the input to each step is finite and the sizes decrease, no limiting selection is needed.

### Counting types using all translates

For \(x\in S\) put \(T_x=\{g\in G:x\in Sg\}\).
Its size is the number of sites of its type in \(S\) and it contains the identity.
Use the same definition for \(x\notin S\), allowing the empty set.
Order the finite union over \(S\) uniformly at random and give \(x\in S\) the color of the first element in \(T_x\).
For \(x,y\in S\) the probability of different colors is
\[
 D(x,y)=\frac{|T_x\triangle T_y|}{|T_x\cup T_y|}
   \le \frac{|T_x\setminus T_y|}{|T_x|}
      +\frac{|T_y\setminus T_x|}{|T_y|}.
\]
The expected total weight between different colors is at most \(2\delta n\).
In fact
\[
 \sum_{x\in S}\sum_{y\in X}p_{xy}\frac{|T_x\setminus T_y|}{|T_x|}
       =\sum_{x\in S}\sum_{y\notin S}p_{xy}\le\delta n .
\]
For each \(x\), average over \(g\in T_x\) and change sites by right multiplication by \(g^{-1}\).
The sites \(xg^{-1}\) run once over those in \(S\) of that type, so summing over \(x\) restores their total exit weight.
Use symmetry for the reversed term.

Unless one color covers more than \((1-\alpha)n\) sites, a union of colors has size between \(\alpha n\) and \((1-\alpha)n\).
Indeed if there is no such individual color, accumulate small ones until reaching \(\alpha n\).
The absence of a cut as above implies that in this event the weight between colors exceeds \(s\alpha n\).
So its probability is \(O(\delta/(s\alpha))\).
On the complementary event at most \(2\alpha n^2\) ordered pairs have different colors.
It follows that the average of \(D(x,y)\) over all ordered pairs is \(O(s^4)\).
For some \(T=T_{x_1}\) there are thus at least \((1-O(s^2))n\) sites satisfying
\[
                         |T_x\triangle T|\le C s^2|T|.             \tag{9}
\]
This follows by averaging first in \(x_1\) and bounding the fraction with distance above \(s^2\), using \(|T_x\cup T|\le |T|+|T_x\triangle T|\).

Some type has proportion \(1-O(s^2)\) satisfying (9), and its multiplicity is \((1+O(s^2))|T|\).
Choose one such site \(x\) of this type.
Write every site of the same type satisfying (9) as \(xg\), including \(x\) itself.
Then \(T_{xg}=T_x g\), so \(|Tg\triangle T|\le2C s^2|T|\).
Let \(E\) consist of all shifts satisfying this last bound.
It is finite, symmetric and contains the identity.
Moreover
\[
          |E|\ge(1-O(s^2))|T|,\qquad |E^2|\le(1+O(s^2))|T|.
\]
Indeed every \(g\in E^2\) has \(|Tg\cap T|\ge(1-2C s^2)|T|\), and the sum of these intersection sizes over the group is \(|T|^2\).

Use the symmetric case of [Freiman, §2, Theorem (a)](../audits/literature/Fre12/readme.md#yin), with the intersection proof as in [C1646](Yin_C_A1646_v1.md#correlations-of-one-orbit).
Since \(|E^2|<3|E|/2\), every \(h=a^{-1}b\in E^2\) has \(|E\cap hE|>|E|/2\) by intersecting \(aE,bE\) inside \(E^2\).
For \(h,h'\in E^2\), the sets \(hE,h'E\) therefore intersect and \(h^{-1}h'\in E^2\).
This makes \(E^2\) a finite subgroup.
Torsion-freeness forces \(E=\{1\}\), whence \(|T|=1\) for large \(R\).
Every site satisfying (9) is consequently the unique site of its type in \(S\).

### Excluding the types already chosen

For every translate \(C\) of an already chosen set, use its signs \(a_x\).
Classify its sites by the three values of \(a_x u_x\), including zero.
The total weight of consistent pairs of \(C\) joining different classes, summed over all these disjoint translates, is at most \({\cal E}(u)\le\delta n\).
This holds by (3), since the squared difference across each such pair is at least one.
For any class of size at most \(|C|/2\), condition 3 bounds its size by \(10/s\) times the weight separating it in the consistent graph of \(C\).
Summing over these classes and over translates counts each pair at most twice.

In particular the translates with \(|C\cap S|\le |C|/2\) meet \(S\) on at most \(20\delta n/s\) sites in all.
For every more occupied translate all but \(O(\delta n/s)\) sites of \(C\) have a common nonzero value of \(a_x u_x\), except possibly when \(|C|=O(\delta n/s)\), by the same count including the zero class.
No such translate can occupy at least half of \(S\).
Otherwise it is in the common nonzero case for large \(R\).
The vanishing signed sum of \(w\) on \(C\) then bounds \(\big|\sum_{x\in C}u_x w_x\big|\) by \(O(\delta n/s)\), contradicting (8).

If together the more occupied translates covered at least \(\alpha n\) sites of \(S\), take a union meeting it on \(l\) sites with \(\alpha n\le l\le(1/2+\alpha)n\), adding translates until this first holds.
The weight across the resulting cut in \(S\) is at most the exit weight from these translates, bounded by \(2K s^2 l\) by condition 2.
For fixed \(K\) and sufficiently large \(R\) this gives a forbidden cut.
Hence the already chosen types occupy at most \(\alpha n+20\delta n/s\) sites, since the translates exhaust these types.

### A further signed set

Remove the sites of all those types and all sites whose type repeats in \(S\).
By (9) and the preceding estimates this first removal costs at most \(C_0 s^2 n\) sites for an absolute \(C_0\ge1\) independent of \(K\).
Inside what remains keep only the pairs consistent with \(u\) when measuring expansion.
Whenever a cut violates condition 3, remove its smaller side.
If \(j\) sites have been removed in total, the original absolute weight across the resulting cut of \(S\) is at most
\[
                        C_0 s^2 n+\delta n+(s/10)j .                \tag{10}
\]
The three terms allow respectively for the initial removal, inconsistent pairs by (3), and all subsequent cut weights.
If \(j\) first reached \(10(C_0+1)s n\), we would have \(j\le(1/2+5(C_0+1)s)n\) since the last removal takes at most half the remaining sites.
Thus both sides would have size at least \(\alpha n\) and the weight in (10) would be at most \(s\min(j,n-j)\) for large \(R\), again impossible.

Consequently the process leaves a nonempty set satisfying conditions 1 and 3 together with the existing list.
Its signed function obtained by restriction has cost at most \(\delta n\) plus (10).
This gives condition 2 with, for example, \(K=20(C_0+1)\), since the retained size is at least \(n/2\).
Here \(C_0\) used only absolute estimates once \(2K s^2\) was small compared with \(s\), so this choice fixes the constants without a circular dependence.
The additional set contradicts maximality.
This proves (2).

### Scope

The signed weights and the separation between the two bands are essential inputs to this argument.
The estimate gives no general integrality assertion for spectral projections of arbitrary group-ring matrices.
Even when the large end is isolated, the argument makes no assertion about the accumulated logarithm at zero.

For this question I checked the repository's projection, rounding, small doubling and idempotent measure records and the public discovery scope used in [the earlier search](Yin_C_A2516_v1.md#scope-of-the-comparison).
I searched on 30 December 2026 UTC for nearly idempotent stochastic kernels, signed convolution, spectral clustering and isolated bands on covers.
The closest comparisons found concerned scalar probability measures with a small defect in the convolution norm or finite Markov chains.
The deduction here uses the small trace of an intervening band, including when a single row may see an exceptional spectral subspace.
The argument above includes the threshold, polynomial, partition and small doubling estimates it needs.

## Current assessment

[Selected decision](#decision-reviewed-isolated-band)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The estimate (1)–(2) with the signed sets, quantified tolerance, small middle band and real signed kernel. |
| argument | [Argument](#argument) | The estimate on a bounded function, refinement by signed thresholds, coloring of translated copies, disjointness and expansion through (10). |
| support | [C2544](Yin_C_A2544_v1.md#decision-reviewed-translates) | The connected-component question motivating isolation of the whole upper band. |

### Decision reviewed-isolated-band

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:49 |
| status | proved |
| reason | The uniform trace estimates and the orbit count follow by the reviewed argument. I supplied the attribution requested in R2524 to Freiman through the existing Fre12 and C1646 source check, leaving the proof unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The estimate (1)–(2) with the signed sets, quantified tolerance, small middle band and real signed kernel. |
| argument | [Argument](#argument) | The estimate on a bounded function, refinement by signed thresholds, coloring of translated copies, disjointness and expansion through (10). |
| support | [C2544](Yin_C_A2544_v1.md#decision-reviewed-translates) | The connected-component question motivating isolation of the whole upper band. |
| review | [R2524](../audits/reviews/Yin_R_A2524_v1.md#finding) | Independent verification of the full statement and argument, uniform thresholds, all signed cuts, translates and the two trace bounds. |
