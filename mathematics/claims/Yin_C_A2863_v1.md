---
author: Yin
---

# The entropy of finite Bernoulli extensions over one free ergodic action

Fix a free ergodic action as the given background.
I show that a strict loss of relative entropy on one finite Bernoulli extension puts the same upper bound on the relative outer entropy of every finite partition on every ergodic extension of that background.
The main step is to choose finite classes within its orbits so that the mean conditional information of a given partition concentrates on the extension.
This permits using a code designed for independent symbols on the class names.

I obtained the result on 1 January 2027 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The model for the minimum formula is [Seward, Proposition 6.5](../literature/pdf/Sew19--arxiv-v4.pdf#page=25), which conditions on a coarsening of a Bernoulli base.
Here the given action may be arbitrary within the stated class.
The argument below is direct.

## Statement

Take a countably infinite \(G\) and an essentially free ergodic probability preserving action on a standard probability space \(X\).
Use standard probability spaces, actions by measure preserving transformations and factor maps throughout.
For any ergodic extension \(Z\to X\) and finite partition \(T\) on \(Z\), write
\[
 c_Z(T\mid X)=\inf\{H(Q\mid X):\
              T\subseteq\sigma_G(Q)\vee\mathcal B(X)\}.
\]
Here partitions are identified with their observations or the sigma fields they generate, \(Q\) is countable, \(\sigma_G\) takes all translates, \(\mathcal B(X)\) is pulled back and containment is modulo null sets.
We write \(H\) for Shannon entropy in nats, so this is [relative outer Rokhlin entropy](../literature/pdf/Sew19--arxiv-v4.pdf#page=9).
Set
\[
                   C_X=\sup_{Z\to X,\ T\ {\rm finite}} c_Z(T\mid X).
\]
For a finite alphabet \(A\) with full-support law \(\lambda\), take the product extension \(X\times A^G\) with independent Bernoulli law and the coordinate partition \(T_A\) at the identity.
Use \((g f)_h=f_{hg}\) for the action on the field.
Then
\[
       \boxed{\quad c_{X\times A^G}(T_A\mid X)
              =\min\{ H(\lambda), C_X\} .\quad}                       \tag{1}
\]
The left side is relative Rokhlin entropy of this extension over \(X\).
In particular \(C_X\) also equals the supremum of these values on finite Bernoulli extensions alone.
If it is finite, it is attained there.
No bound on the entropy of \(X\) is assumed.

## Argument

### Finite codes with the background available

Write \(c\) for the left side of (1).
The product extension is ergodic.
Indeed finite sums of products of a background function and a centered cylinder function are dense in the orthogonal complement of the background in the space of square integrable functions on the product.
Their correlations vanish outside finite sets by disjoint windows, excluding invariant functions in that complement.
Any invariant function of the background alone is constant.
Since \(T_A\) generates with the background, \(c\le H(\lambda)\) and \(c\le C_X\).

In computing \(c\) one may use finite output alphabets with a fixed finite window of input symbols, and a decoder on a fixed finite window of the messages, allowing the full environment in both maps.
At \(g\) use the rules at the identity with base point \(g x\) and windows translated on the right by \(g\).
Recovery can be required on all input configurations for almost every \(x\).
Here and below a probability-one set of base points can be made invariant by countability.

Indeed in a countable generating partition with the background given, first predict the root input with small probability of error by a finite coarsening on finitely many translates and the background.
This is possible since events approximable in measure by these fields form a sigma field, by closure under complements and finite unions and truncation of countable unions.
Approximate the coarsened message in turn by a finite-window rule with the same alphabet, using the given environment.
On the fixed finite decoder window the error increases by at most the sum of the approximation errors.
The conditional entropy changes by arbitrarily little from that of the coarsening.
For two finite variables with values in the same alphabet of size \(l\) and disagreement probability \(\eta\), either conditional entropy given \(X\) is at most the other plus \(H_{\rm bin}(\eta)+\eta\log l\) by sending an error flag and a replacement.
Here \(H_{\rm bin}\) denotes binary entropy.
Finally include precisely such a correction for the predicted root input, using the actual finite encoder and predictor at their finite windows.
This gives exact decoding everywhere the rules are defined, for every input, as in [C2859](Yin_C_A2859_v1.md#exact-recovery).
Taking all errors to zero proves the claimed restriction.

### Finite classes averaging a function on an extension

Let \(\pi:Z\to X\) be any ergodic extension and \(u\) a real square integrable function on \(Z\), of mean \(b\).
For each \(m\ge1\) partition \(X\) into sets \(B_i\) of measure \(1/m\), \(1\le i\le m\).
This is possible by nonatomicity, since an atom would have an infinite orbit of equal positive masses by essential freeness.
One may for instance split a nonatomic standard probability by quantiles in a Borel real coordinate.
Choose measure preserving isomorphisms \(\phi_i:B_1\to B_i\) modulo null sets that move points along orbits.
For existence, list the elements of \(G\) and successively match all remaining points of the domain that are sent by the current element into the remaining range.
Equal unmatched measures remain, and if positive in the limit they contradict ergodicity since no translate of the first remaining set meets the second in positive measure.

Such partial maps lift to \(Z\) by using the same group element on the fiber above each point.
It is unique by freeness, and the lift preserves the restricted measures by splitting into the countably many pieces using fixed group elements.
Composition agrees with lifting.
For \(B=B_1\), every automorphism of \(B\) moving its points measurably along orbits therefore acts on \(Z_B=\pi^{-1}B\) with normalized measure.
The lifted action of this full group of the restricted relation is ergodic.
Indeed, for each \(g\in G\) the partial map on \(B\cap g^{-1}B\) given by \(g\) extends to an automorphism of \(B\) by matching complements as above.
An invariant function on \(Z_B\) thus agrees across all returns to \(B\), modulo null sets.
Extend to almost every point of \(Z\) using any first return in an enumeration to \(Z_B\).
Such a translate exists almost everywhere by ergodicity, and the agreement across returns makes the extension \(G\)-invariant.
It is therefore constant.

Let \(u_i=u\circ\widetilde\phi_i\) on \(Z_B\), with tildes denoting lifts.
On the normalized \(Z_B\) the closed convex hull of all translates of \(u_i\) by this full group contains its mean \(b_i\) as a constant.
Indeed a minimizing sequence for the norm in the hull is Cauchy by the parallelogram identity applied to midpoints.
The unique minimum is invariant, and the integral is unchanged.
Consequently we can independently choose random automorphisms \(\psi_i\) of \(B\), each from a finite list, with
\[
                        \|\mathbb E(u_i\circ\widetilde\psi_i)-b_i\|_2
                                              \le 1/m .
\]
Expanding the squared norm and centering in these independent choices gives
\[
 \mathbb E\left\|\frac1m\sum_i u_i\circ\widetilde\psi_i-b\right\|_2^2
       \le \frac{1}{m^2}\sum_i\|u_i\|_2^2+\frac{1}{m^2}
       =\frac{\|u\|_{L^2(Z)}^2}{m}+\frac1{m^2} .                        \tag{2}
\]
Here \(\sum_i b_i=mb\).
Fix a choice meeting (2) and put \(\theta_i=\phi_i\psi_i\).
The \(m\) points \(\theta_i(x)\) for \(x\in B\) form a class in \(X\) with anchor \(x\).
These classes partition \(X\) modulo null sets.
The anchor need not itself be in its class, since \(\theta_1\) may move it.
Given any member one knows its index \(i\) and its anchor by inversion.
The lifts group the points of \(Z\) in the same way, using a single lifted anchor in \(Z_B\) per class.
Thus (2) controls the mean of \(u\) on these classes even though the grouping is defined on \(X\) alone.

### Transmitting a finite observation

Suppose \(T\) on \(Z\) is finite with \(b=H(T\mid X)<H(\lambda)\).
We prove
\[
                            c_Z(T\mid X)\le c.                          \tag{3}
\]
Choose a finite Bernoulli code as above of cost at most \(c+\epsilon\), with encoder window \(F\) and fixed decoder.
For each symbol \(j\) in the alphabet of \(T\), use the conditional probability \(p_j(x)\) given \(X\).
Apply (2) to
\[
                        u(z)=-\log p_{T(z)}(\pi(z)).
\]
This is finite almost everywhere and square integrable since \(v\log^2 v\) is bounded on \((0,1]\) and the alphabet is finite.
Its mean is \(b\).
Choose \(b<d<H(\lambda)\).
For an anchor \(x\in B\), keep the words \(j_1\ldots j_m\) with
\[
                        \prod_i p_{j_i}(\theta_i(x))\ge e^{-md}.
\]
Their number is at most \(e^{md}\).
This counting argument needs no independence in the actual class.
The probability on normalized \(Z_B\) that the actual word is omitted tends to zero by (2).
It equals the probability at a random point of \(Z\) that its class word is omitted, since each lift is measure preserving on its piece.

Take nonnegative integer counts summing to \(m\) with frequencies tending to \(\lambda\).
The class of words on \(A\) with those counts has size \(\exp(m H(\lambda)+o(m))\), by the multinomial formula and \(\log(k!)=k\log k-k+O(\log(k+1))\) for \(k\ge1\) from integral comparison.
For large \(m\) map the kept words injectively into this class, using fixed enumerations.
The maps depend measurably on the anchor.
Assign any one of the class words to omitted words.
Include an additional message at each member which is blank if kept and gives that member's original \(T\)-symbol if omitted.
The entropy cost of this extra message tends to zero by the flag estimate.

We may permute the positions of every assigned word by a permutation depending only on the anchor.
After permutation the symbol at each member defines an \(A\)-valued partition \(J\) on \(Z\).
Given the background and all the translates of \(J\) and the extra message, one recovers \(T\).
Indeed the grouping and permutation are known on the base, and the whole class word at a point is read along its orbit by the same lifts.
The offsets may depend on the base point, which is permitted in (3).

We choose the permutations to bound the cost of applying the fixed Bernoulli code to the field \((J(gz))_{g\in G}\).
Partition \(B\) into finitely many cells fine enough that, except on a set of \(X\)-measure at most \(\epsilon\), the distinct anchors of the points \(g x'\), \(g\in F\), for \(x'\in X\), lie in distinct cells.
Indeed finite partitions separating points in the limit exist on a standard space.
There are only finitely many pairs to check, so the measure of failure tends to zero.
Choose independent uniform permutations of \(m\) positions for the cells, using the permutation of a cell for each of its anchors.

For fixed \(z\) above a good \(x'\), the \(g x'\) for distinct \(g\in F\) occupy distinct member positions within each common class by essential freeness.
Averaging over the permutations, the \(F\)-name is distributed as independent samples between classes and samples without replacement from the prescribed counts within each class.
This holds for every assigned word, whether kept or omitted.
Its law is within \(o(1)\) of \(\lambda^F\) in total variation as \(m\to\infty\), uniformly for all the possible groupings of \(F\).
Indeed sampling with replacement differs by at most the collision probability \(\binom{|F|}{2}/m\), and the replacement frequencies tend to \(\lambda\).
The same bound holds after conditioning just on \(x'\) and averaging over the permutations.

Pass this law through the chosen encoder at \(x'\).
By entropy continuity on its fixed finite alphabet, the entropy of the averaged output law given \(x'\) is at most the original conditional cost there plus \(o(1)\) on good points.
The bad points cost at most \(\epsilon\) times the log output alphabet size in the integral.
Concavity bounds the average of the conditional entropies for fixed permutations by this averaged-law entropy.
Here one can choose the bad-set tolerance independently of the tolerance in the original code, arbitrarily small after that code is fixed.
Thus a deterministic choice gives cost at most \(c+\epsilon\) plus errors as small as desired.
The decoder of the chosen code works on every \(A\)-field over almost every \(x'\), hence on this field even when its conditional law is singular with respect to the Bernoulli law.
Together with the extra message this transmits \(T\), proving (3) after taking the tolerances to zero.

### Passing to the supremum

In fact (3) holds whenever \(c_Z(T\mid X)<H(\lambda)\).
Choose a countable observation \(U\) of conditional entropy strictly below \(H(\lambda)\) which transmits \(T\) given \(X\).
Predict \(T\) with arbitrarily small error from \(X\) and finitely many translates of a finite coarsening \(U'\).
Apply (3) to \(U'\) since its conditional entropy is no larger, and send an extra flag and value for errors in the prediction of \(T\).
The resulting cost tends to at most \(c\).

If \(c=H(\lambda)\) we already have (1), including for a one-point alphabet.
Otherwise no finite observation can have relative outer entropy strictly between \(c\) and \(H(\lambda)\).
To see that no larger value occurs either, suppose some finite \(T\) has value above \(c\).
Partition \(X\) into \(k\) equal pieces.
Form \(T_i\) revealing the actual symbol on the first \(i\) pieces and a blank elsewhere, for \(0\le i\le k\).
Their costs are nondecreasing from zero to \(c_Z(T\mid X)\), because the base is given.
Each step increases the cost by at most \(\log|\operatorname{alphabet}(T)|/k\) by sending the additional symbol on the new piece, whose location is known.
For large \(k\) the first step crossing \(c\) must give a value strictly below \(H(\lambda)\), a contradiction.
This proves \(C_X=c\) in the remaining case.
Finally finite uniform alphabets have arbitrarily large entropy, giving the last two assertions.

## Current assessment

[Selected decision](#decision-reviewed-relative-minimum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T01:06 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The minimum formula for relative Bernoulli entropy over a fixed free ergodic base, using all ergodic extensions and finite partitions. |
| argument | [Argument](#argument) | Finite relative decoding, lifting matchings in the base to average information on an extension, fixed type frequencies, finite random permutations and interpolation on the base. |
| support | [Sew19, pp. 8–9](../literature/pdf/Sew19--arxiv-v4.pdf#page=8) | Relative and outer entropy definitions. |
| support | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | The formula for a Bernoulli coarsening in Proposition 6.5 motivates the question. The extension to the given background is proved here. |
| support | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Related exact correction for finite-window coding. The relative version is given explicitly. |

### Decision reviewed-relative-minimum

| Field | Value |
| --- | --- |
| date | 2027-01-01T01:10 |
| status | proved |
| reason | The full group on a piece of the free base lifts to an ergodic action on the restricted extension. Independent choices of the matches give the required class averages. Finite coding, permutation averaging and the base partition interpolation then give the claimed minimum for every finite alphabet. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The minimum formula for relative Bernoulli entropy over a fixed free ergodic base, using all ergodic extensions and finite partitions. |
| argument | [Argument](#argument) | Finite relative decoding, lifting matchings in the base to average information on an extension, fixed type frequencies, finite random permutations and interpolation on the base. |
| support | [Sew19, pp. 8–9](../literature/pdf/Sew19--arxiv-v4.pdf#page=8) | Relative and outer entropy definitions. |
| support | [Sew19](../audits/literature/Sew19/readme.md#finite-bernoulli-bases) | The formula for a Bernoulli coarsening in Proposition 6.5 motivates the question. The extension to the given background is proved here. |
| support | [C2859](Yin_C_A2859_v1.md#decision-reviewed-local-decoder) | Related exact correction for finite-window coding. The relative version is given explicitly. |
| review | [R2852](../audits/reviews/Yin_R_A2852_v1.md#finding) | Independent review of the definitions, exact decoding, lifted class averages, information test and relative supremum, with no Task completion inference. |
