---
author: Yin
---

# Prescribed determinant zeros on graphs with a single cycle

<a id="statement"></a>
## Failure of the tree test at every nonzero level

Let \(r\ge2\) be an integer and use four selfadjoint letters with
\[
        P=[X^{2r},Y][U,V],\qquad [B,C]=BC-CB .
\]
For every \(z\ne0\) and every finite tree with one color per edge, allowing complex Hermitian weights and arbitrary real diagonals,
\[
                   \det(P-zI)=(-z)^n .                               \tag{1}
\]
Use zero in every off-diagonal position outside the edges of its assigned color.
Yet for each such \(z\) the [triangular Hermitian model](../tasks/Yin_T_F0013_v2.md#input-model) admits the following phenomena.
All constructions have independent centered entries within the upper triangles and across colors, second absolute moment \(1/n\) on the strict uppers, (L-off) and (D-trunc).
Use normalized entries throughout unless specified.

1. Fix \(2<p<4r/3\).
   With zero diagonals we can have
\[
     n\max_{j,i<l}\mathbb E|W_{j,il}|^p\to0,\qquad
                \det(P(W)-zI)=0
                \quad\text{eventually almost surely}                 \tag{2}
\]
   for every coupling across sizes.
   Even the maximum of the off-diagonal Lindeberg terms tends to zero.
   With the same off-diagonal conditions a joint density and uniformly vanishing **raw** diagonals are possible if the zero in (2) is replaced by
\[
           0<\Delta_n(P(W)-zI)\le e^{-b_n},\qquad
                     \Delta_n(M)=|\det M|^{1/n},                     \tag{3}
\]
   for any prescribed \(b_n\to+\infty\).
   In either case \(\Delta_n\to0\) in every positive finite absolute mean.
2. With zero diagonals, identically distributed strict uppers within each color at each size and a **deterministic bound tending to zero** on all normalized strict uppers, for any \(\epsilon_n>0,\ \epsilon_n\to0\) one can achieve
\[
         \mathbb P\{\det(P(W)-zI)=0\}\ge\epsilon_n
                                   \quad\text{for all large }n .      \tag{4}
\]
   The density alternative with (3) in place of the event in (4) holds with uniformly vanishing raw diagonals and the same strict upper requirements.
   Thus, for example, with independent sizes and \(\epsilon_n=1/n\), almost surely on each parity there are infinitely many failures of the ordinary log and root limits, even with strictly positive determinants in modulus in the density version.

Both constructions work for any countable list of nonzero \(z\)'s at once, with the probability bound in item 2 applying to any fixed finite initial segment jointly for all sufficiently large \(n\).
The free log determinant is finite by the [scalar theorem](Yin_C_F0385_v15.md#scalar) since \(P\) is nonconstant, as is also clear by expanding its distinct words.
For \(|z|>2^{2r+5}\) the free evaluation is even boundedly invertible by the norm estimate on the commutators.
The [word-chain pencil](Yin_C_F0385_v15.md#linearization) has the same determinant in modulus and takes a fixed root of each normalized determinant root.
All conclusions therefore transfer to affine pencils, increasing \(b_n\) by the pencil size factor if necessary.
This addresses [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) and [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions).
It develops the [cycle proposal](../ledger/Yin_L_F0080_v12.md#cycle) beyond the [tree criterion](Yin_C_F0464_v1.md#statement).

<a id="proof"></a>
## A triangle and its incident star

The first commutator on a tree has zero diagonal.
An off-diagonal term in a diagonal product would require the endpoints of a \(Y\)-edge to be joined by an \(X\)-walk, impossible in a tree, while the diagonal products cancel.
Every nonzero entry connects the endpoints of a nonempty simple path in colors \(X,Y\), since the walk contributing to that entry uses only those colors and diagonal steps.
The second commutator has the same properties for \(U,V\).
A nonzero product in \(P^\ell\) would give a walk of \(2\ell\) such simple paths with no immediate backtracking even at the joins, by disjointness of the color pairs.
It would itself be simple since the graph is a tree.
This gives nilpotence and (1).

On sites \(a,b,d\) put
\[
       Y_{ab}=\epsilon_y\omega u,\qquad
       U_{ad}=\epsilon_u u,\qquad V_{bd}=\epsilon_v u,\qquad
       \omega=-z/|z|,\quad u>0 ,
\]
with signs in \(\{1,-1\}\).
Use a star in color \(X\) centered at \(a\) with additional vertices as leaves and squared edge magnitudes summing to \(S\).
Take Hermitian reflections and set everything else to zero, including diagonals.
Then \(X^{2r}e_a=S^r e_a,\ X^{2r}e_b=0\), and
\[
 [X^{2r},Y]=S^r u\epsilon_y(\omega E_{ab}-\bar\omega E_{ba}),
             \qquad [U,V]=u^2\epsilon_u\epsilon_v(E_{ab}-E_{ba}).
\]
In particular \(z\) occurs at \(a\) if the product of signs is one and
\[
                              S^r u^3=|z|.                             \tag{5}
\]
This component has exactly one cycle, with each edge still of a single color.

<a id="incident"></a>
## Many choices of one incident edge

Work at a fixed stage \(k\) on the first \(k\) levels or the whole list if shorter.
Give each active level disjoint triples \(a,b,d\) and a disjoint pool of possible leaves, both of cardinality at least \(c_k n\) for some \(c_k>0\).
Allocate sites so the orientations in the triangle are above the diagonal.
Use the three specified entries of each triple with independent fair signs and \(u=1/\sqrt n\).
For (5) use a single star edge of magnitude
\[
       A_z n^\alpha,\qquad A_z=|z|^{1/(2r)},\qquad \alpha=3/(4r).
\]
Choose \(1+p\alpha<\lambda<2\).
For every possible pair of center and leaf for that level allow this magnitude in \(X\) with probability \(n^{-\lambda}\).

Write \(l=\log\log n\) for large \(n\).
At every strict upper entry except the three already fixed in each triple, allow the ordinary magnitude \(1/\sqrt l\) with probability \(l/n\) except on the candidate star edges where its probability is
\[
                   q_z=l(1/n-n^{-\lambda}A_z^2 n^{2\alpha}).
\]
These probabilities are valid for large \(n\) at the fixed stage.
Use disjoint alternatives within each entry and otherwise zero, with independent fair signs at the nonzero magnitudes.
Generate all independent coordinates separately.
Every strict upper has second absolute moment \(1/n\).
For the \(p\)-th moments multiplied by \(n\) the bounds are
\[
           n^{1-p/2},\qquad l^{1-p/2}+
                      \max_z A_z^p n^{1+p\alpha-\lambda},
\]
where the maximum runs over the active levels.
Both vanish at a fixed stage.

First expose only the ordinary occurrences and triangle signs.
Retain the triples of positive sign product untouched by ordinary entries and all candidate leaves untouched by them.
For each level each count has expectation at least \(c'_k n/(\log n)^C\).
Indeed each meets at most \(12n\) ordinary positions, with occurrence probability at most \(l/n\).
The [bounded martingale calculation](Yin_C_F0464_v1.md#count) applies with differences bounded by two and sum of deterministic conditional variance bounds \(O(nl)\).
For each occurrence indicator compare the conditional expectation with its value when the mark is absent, giving a variance bound \(4l/n\), and use four per sign.
For variance budget \(V\) the calculation bounds a lower deviation by \(t>0\) by \(\exp(-c\min(t,t^2/V))\), using exponential parameter \(\min(1/2,t/(4V))\).
Thus the counts exceed half the indicated lower bound outside probability decaying faster than every power of \(1/n\).

Next expose the large marks, independent conditional on this first stage with probabilities \(n^{-\lambda}/(1-q_z)\) where available.
Count those joining a retained triple to a retained leaf, with no other large mark at either endpoint, including marks involving discarded sites.
On the count event the conditional mean at each level is at least \(c''_k n^{2-\lambda}/(\log n)^{2C}\).
Indeed all such pairs are still available, and at most \(2n\) other candidate positions meet their endpoints with probabilities at most \(2n^{-\lambda}\).
Changing one mark affects the isolated marks only at its endpoints, at most two in each configuration.
The variance budget is \(O(n^{2-\lambda})\) by comparison with absence.
The same deviation estimate shows that each active level has at least one isolated mark except with probability smaller than every negative power of \(n\).
No other candidate positions meet \(b,d\), so the required four-site component is isolated in every color and realizes (5).

Choose strictly increasing deterministic starts \(N_k\to\infty\), using stage \(k\) for \(N_k\le n<N_{k+1}\).
Ensure the probability of missing any active level is at most \(n^{-k-2}\), the bounds on \(n\) times the \(p\)-th moments are at most \(1/k\), and all entry magnitudes are at most \(n\).
All conditions hold for sufficiently large sizes at each fixed stage.
Use ordinary fair signs times \(1/\sqrt n\) above zero diagonals before the first stage.
Summability gives the simultaneous assertions about exact zeros.
For any \(\eta>0\) the off-diagonal Lindeberg summands are bounded by \(\eta^{2-p}\) times the corresponding \(p\)-moment bounds in (2).
The polynomial bound on the entries gives a deterministic bound \(C_{z,r} n^{C_r}\) for each root by the operator norm.
Consequently every fixed positive moment tends to zero.

<a id="small"></a>
## Small entries and rare components on both parities

At stage \(k\), for each active \(z\) use \(u=1/k\).
Choose sufficiently many leaves and equal positive star weights at most \(1/k\) satisfying (5), with positive triangle signs.
The number of leaves and all weights are fixed at this stage.
In each color use independent identically distributed strict uppers.
Give each required edge value in that color and its negative a fixed positive mass divided by \(n\), equal for opposite signs.
Use strictly upper orientations by ordering each template's vertices.
Choose the masses sufficiently small that their contribution to the second absolute moment is less than \(1/n\).
Fill the rest of that moment with a new signed magnitude at most \(1/k\) and the remaining probability with zero, as in the [finite stage laws](Yin_C_F0464_v1.md#laws).
Thus the probability of a nonzero entry is at most \(C_k/n\).

Use the disjoint union of all active templates, one per level, with \(v\) vertices in total and exactly \(v\) edges.
Let \(M\) count the order-preserving injections into the sites giving exactly this union of isolated components.
Thus every other strict upper meeting the image, in any color, must be zero.
For all sufficiently large sizes at the fixed stage,
\[
                   \mathbb E M\ge c_k>0,\qquad
                   \mathbb E M^2\le C'_k<\infty .
\]
Indeed there are \(\binom nv\) injections and each has probability at least a positive stage constant times \(n^{-v}\), by the \(v\) prescribed values and \(O_k(n)\) zeros.
For a pair of injections with compatible requirements, any two overlapping components must coincide as isolated colored components.
Hence the union has the same number \(w\) of vertices and edges, so each pair contributes at most \((C_k/n)^w\).
There are finitely many identifications of the labels at this stage, each with at most \(n^w\) choices.
This proves both estimates.
Cauchy–Schwarz gives \(\mathbb P\{M>0\}\ge c_k^2/C'_k\).
Choose deterministic starts so this is at least \(\epsilon_n\) for every size in the stage.
The upper bound \(1/k\) tends to zero, proving all smallness claims.
For independent sizes with the indicated divergent series on each parity, independence gives infinitely many successes on both parities.
Apply the argument first to each fixed initial segment and then intersect over the segments.

<a id="smoothing"></a>
## Positive determinant roots

Use the [uniform density perturbation](Yin_C_F0464_v1.md#smoothing) on each of the constructions by adding small independent bounded continuous noise and scaling to retain strict upper second moments.
At every fixed size the support before perturbation is finite.
Choose the noise multiplier deterministically, positive and at most \(1/n\), sufficiently small to obtain the upper bound of (3) simultaneously for all active levels with a prescribed component, uniformly over the bounded noise support.
Strict positivity holds almost surely at every size for each nonzero \(z\) on the list by the density and the polynomial zero set test using the all-zero tuple.
The perturbations maintain centering, make the raw diagonal entries uniformly vanishing and preserve the strict upper specifications, including identical laws in the second construction.
For the first, the added term contributes \(O(n^{1-p/2})\) or less to the bound on \(n\) times each \(p\)-th moment before using the sum inequality with factor \(2^{p-1}\).
The polynomial bound on the determinant roots remains valid, so their moments still tend to zero by the same exceptional probability estimates.

## Current assessment

[Selected decision](#decision-cycle-reviewed)

## Assessment history

### Decision cycle-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:45 |
| status | open |
| reason | One incident star makes a prescribed nonzero value on a triangle. The two samplings distinguish eventual determinant failure from a lower bound on failures at independent sizes. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed levels](#statement) | Both samplings, density variants, parity, moments, free value and transfer. |
| argument | [One cycle](#proof) | Nilpotence on every tree and the star computation. |
| support | [Large edge](#incident) | Entry bounds, two exposures and eventual events in every coupling. |
| support | [Small edges](#small) | Templates, second moment and independent parities. |
| support | [Density](#smoothing) | Nonzero near failures and moment control. |
| dependency | [Triangular Hermitian model](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, variances and negligibility hypotheses. |
| dependency | [Scalar theorem](Yin_C_F0385_v15.md#scalar) | Finiteness of the free scalar logarithm. |
| dependency | [Word-chain pencil](Yin_C_F0385_v15.md#linearization) | Affine pencil transfer and normalization. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Affine determinant modes. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar prescribed levels. |
| dependency | [Cycle proposal](../ledger/Yin_L_F0080_v12.md#cycle) | Development proposal, with all calculations given here. |
| dependency | [Tree criterion](Yin_C_F0464_v1.md#statement) | Tree test for comparison only. |
| dependency | [Bounded martingale calculation](Yin_C_F0464_v1.md#count) | Martingale estimate with variable variance budget. |
| dependency | [Finite stage laws](Yin_C_F0464_v1.md#laws) | Fixed stage sampling with prescribed entries. |
| dependency | [Uniform density perturbation](Yin_C_F0464_v1.md#smoothing) | Noise law and rescaling. |

### Decision cycle-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:48 |
| status | proved |
| reason | Independent inspection confirms the tree identity and both constructions on a triangle with an incident star, including the different probability quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed levels](#statement) | Both samplings, density variants, parity, moments, free value and transfer. |
| argument | [One cycle](#proof) | Nilpotence on every tree and the star computation. |
| support | [Large edge](#incident) | Entry bounds, two exposures and eventual events in every coupling. |
| support | [Small edges](#small) | Templates, second moment and independent parities. |
| support | [Density](#smoothing) | Nonzero near failures and moment control. |
| dependency | [Triangular Hermitian model](../tasks/Yin_T_F0013_v2.md#input-model) | Entry independence, variances and negligibility hypotheses. |
| dependency | [Scalar theorem](Yin_C_F0385_v15.md#scalar) | Finiteness of the free scalar logarithm. |
| dependency | [Word-chain pencil](Yin_C_F0385_v15.md#linearization) | Affine pencil transfer and normalization. |
| dependency | [F0013](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Affine determinant modes. |
| dependency | [F0014](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Scalar prescribed levels. |
| dependency | [Cycle proposal](../ledger/Yin_L_F0080_v12.md#cycle) | Development proposal, with all calculations given here. |
| dependency | [Tree criterion](Yin_C_F0464_v1.md#statement) | Tree test for comparison only. |
| dependency | [Bounded martingale calculation](Yin_C_F0464_v1.md#count) | Martingale estimate with variable variance budget. |
| dependency | [Finite stage laws](Yin_C_F0464_v1.md#laws) | Fixed stage sampling with prescribed entries. |
| dependency | [Uniform density perturbation](Yin_C_F0464_v1.md#smoothing) | Noise law and rescaling. |
| review | [Independent review](../audits/reviews/Yin_R_F0486_v1.md#finding) | Tree nilpotence, all levels, two samplings, density variants, free value, parity, moment and affine conclusions. |
