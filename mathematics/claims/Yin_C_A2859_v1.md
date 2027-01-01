---
author: Yin
---

# Finite encoders and exact local decoders for entropy bounds from a random past

For a Bernoulli shift on a finite alphabet, the cost of predicting an observation from its random past can be attained up to any positive error by another observation with a finite window.
The decoder of the original observation also has a finite window.
If the original observation generates almost surely, a further correction of small entropy gives recovery of **every** input, again with a finite window.
This permits using the logarithmic estimates on the actual finite patterns of an integral convolution.

I obtained the construction on 1 January 2027 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
For the measurable upper bound using priorities of the group sites see [Seward, Corollary 7.2](../literature/pdf/Sew16--arxiv-v2.pdf#page=23).
The argument here treats separate priorities at finitely many output types and constructs the finite maps directly.

## Statement

Let \(G\) be countably infinite, and \(X_g,\ g\in G\), independent with the same full-support law on a finite alphabet.
Use right translates of the indices, so a window \(D\) at the identity reads \(Dg\) at \(g\).
An observation and all its translates are given by a fixed function of such a finite window.
All alphabets below are finite and all logarithms are natural.
Use \(n\ge1\) observations \(Y_{g,i}\) of the input, with \(1\le i\le n\).
Set \(o_i=(1,i)\) and give \(I=G\times\{1,\ldots,n\}\) independent continuous uniform priorities defining an order \(\prec\) independent of the input.
Write
\[
        h(Y)=\sum_{i=1}^n\mathbb E_\prec
                      H(Y_{o_i}\mid Y_y:\ y\prec o_i),                  \tag{1}
\]
where the conditional entropy for a fixed order is the decreasing limit over finite pasts.
The expectation in (1) is over the order only.

For every \(\varepsilon>0\) there is one observation \(Q\) of the input such that
\[
                             H(Q_1)\le h(Y)+\varepsilon                \tag{2}
\]
and all \(Y\) are recovered on every input by fixed finite windows in the translates of \(Q\).
If the translates of \(Y\) generate the input modulo null sets, \(Q\) can be taken to recover the input itself by a finite window on every configuration.

In particular the infimum of \(H(Q_1)\) over finite observations with such an everywhere defined local recovery on the image equals the infimum over countable measurable generating partitions modulo null sets.
For a nonconstant Bernoulli shift this last infimum is its Rokhlin entropy.
This is a statement about one-site entropy.
It does not assert that the encoded process has independent coordinates or uses fewer symbols.

## Argument

### Finite priorities and rare marks

For a deterministic input law the conclusion is immediate.
Otherwise choose an alphabet letter of probability \(0<\theta<1\).
First choose a finite set \(F\subset I\) so that restricting the past of each \(o_i\) to \(F\) costs at most \(\varepsilon/5\) in total over (1).
Such a choice follows by bounded convergence.
Use the translated set at every other site.
Write \(T=F\cup\{o_1,\ldots,o_n\}\).

We will give all sites and types stages \(1,\ldots,l\).
On \(T\) their law will be independent and identical with maximum point probability at most \(2/l\), independent of the vector \(Y_T\).
Use only strictly earlier stages of \(F\) to predict each \(Y_{o_i}\).
The probability of a tie anywhere on \(T\) is at most \(2\binom{|T|}{2}/l\).
In the absence of a tie the order is uniform.
Thus taking \(l\) sufficiently large makes the sum of the expected prediction costs at most \(h(Y)+2\varepsilon/5\), since each conditional entropy is bounded by the log alphabet size.
More precisely, for a given subset of earlier variables take the negative logarithm of the ordinary conditional probability of the actual symbol given these variables, computed under the original law of \(Y\).
Its expectation for that subset is the conditional entropy by the independence on \(T\).
Since only finitely many subsets and configurations occur, these costs have a finite common upper bound \(C\).
All combinations arising from any input have positive probability on their finite windows, by full support.

Use a large integer \(k\) and a single observation \(m_g\) marking \(g\) exactly when the selected letter occurs everywhere on \(Dg\), for \(|D|=k\).
Its probability is \(p=\theta^k\).
Fix a set \(A\subset G\) of size \(\lceil p^{-2}\rceil\).
We need independence of the marks on \(A\), and also the stage law just specified.

Choose \(b\) so that the maximum atom of \(b\) independent Bernoulli variables of parameter \(p\) is at most \(1/l\).
A function of these variables has a law on \(l\) stages with maximum mass at most \(2/l\).
For example arrange the atoms in consecutive intervals of their lengths on the unit interval and assign each atom to the bin of length \(1/l\) containing its left endpoint.
Apply this one function to the marks at \(h_{ij}g,\ 1\le j\le b\), to assign the stage of \((g,i)\).
To do so, take \(W\) to be the finite set of group coordinates in \(T\), and choose the \(h_{ij}\) so that the sets \(h_{ij}W\) are pairwise disjoint and disjoint from \(A\).
This is possible since each new choice excludes finitely many group elements.
For the union \(V\) of all these sets and \(A\), choose the \(k\) elements \(d\) of \(D\) so the \(dV\) are pairwise disjoint and avoid all input coordinates read by \(Y_T\).
This is again a finite exclusion at each step.
Now the marks on \(V\) are mutually independent and independent of \(Y_T\), as required.
The translated conclusions hold at every root.
We use no independence assumption about all the stages over the whole group.

### Encoding at the marks

Send \(m_g\) at each site.
Assign the whole group site \(g\) to the first marked site \(ag,\ a\in A\), using a fixed order of \(A\).
If no such mark exists, send all the \(Y_{g,i}\) there on an extra track and otherwise send a default symbol on this track.
The exception probability is \((1-p)^{|A|}\le \exp(-1/p)\).
The entropy of the mark and this track tends to zero as \(k\) grows, by bounding it by the two binary entropies for marking and exception and the exception probability times the sum of the log alphabet sizes.

At each marked site \(g'\) the assigned sites are a subset of \(A^{-1}g'\), known from the marks.
In stage \(j\) jointly encode the symbols of that stage among the assigned sites, in a fixed order of their offsets and types.
For each such symbol the decoder will know the prescribed earlier-stage values, hence its conditional distribution.
Use the product of those distributions for a binary prefix code for the whole tuple, whether or not its entries are conditionally independent.
For a tuple of positive product probability \(q\) one may take length \(\lceil-\log q/\log 2\rceil\).
Indeed the corresponding dyadic interval lengths sum to at most one.
In order of decreasing interval lengths, place the intervals consecutively starting at zero.
Each is aligned to its own dyadic grid, and its binary address gives a prefix code.
The empty tuple requires no bits.
All data used to choose these codes come from finite sets once the parameters are fixed.

Send one string per stage at a mark, and the empty strings otherwise.
The decoder first sees all marks in the needed finite windows and knows the assignments and stages.
It decodes the strings in order of increasing stage.
Each stage needs only a fixed finite set of earlier outputs per assigned symbol.
Since there are finitely many stages, the entire decoder of the vector at one site uses a fixed finite window.
The encoder also uses just a finite window, since it reads the original symbols directly.
The positivity of all actually needed probabilities holds on every input, regardless of ties or exceptional sites.

### Entropy of the finite output

Let \(L_j(g')\) denote the length of the stage \(j\) string.
Given the vector of lengths, the entropy of the strings at the identity is at most \((\log 2)\sum_j\mathbb E L_j(1)\), with the conditional entropy averaged over the lengths.
Given the mark, recording the lengths costs at most
\[
             p\,l\log\left(2+\left\lceil C n |A|/\log 2\right\rceil\right)
\]
in conditional entropy, since they vanish at unmarked sites and there are at most \(n|A|\) symbols to encode at a mark.
This tends to zero as \(k\) increases.
The expected rounding cost in string lengths is at most \(pl\log 2\).

The remaining expected cost at the identity is exactly the expected cost sent out by the assigned symbols of the identity, with unassigned sites contributing zero.
Indeed the received amount is the sum over \(a\in A\) from sites \(a^{-1}\) assigned to the identity.
Right translation by \(a\) gives the same expectation as the amount sent from the identity to \(a\), by invariance.
Every assigned site sends to just one mark.
All costs are nonnegative, so discarding the assignment requirement in this outgoing sum bounds it by the full sum of expected prediction costs.
No independence from the assignment event is needed.
Taking \(k\) sufficiently large gives the required entropy bound with room for an arbitrarily small extra cost.

### Exact recovery

If \(Y\) generates the input modulo null sets, for any \(\delta>0\) a finite window of \(Y\) predicts \(X_1\) with error probability at most \(\delta\).
Indeed the sets approximable in measure by events of finite windows form a sigma field, by first truncating any countable union in measure.
Approximate the finitely many events specifying \(X_1\) and resolve overlaps in a fixed order.
The encoder can run the predictor and send a default symbol on agreement and the actual input otherwise.
This costs at most the entropy of the error flag plus \(\delta\) times the log alphabet size, tending to zero.
Since the predictor is also available to the decoder, recovery now holds for every configuration.
This proves (2) with the additional recovery assertion.

Conversely every finite observation with an exact local decoder is a measurable generator.
To compare infima, take any countable generating partition of finite entropy and first predict \(X_1\) up to error \(\delta\) by finitely many translates of a finite coarsening, using the same approximation in measure.
That finite coarsening has no greater entropy.
Approximate its symbol by a function of a finite input window with the same finite alphabet and arbitrarily small error probability.
Its entropy changes by an arbitrarily small amount by continuity, and the total extra prediction error is bounded by the sum of errors over the finitely many translates.
Send the same correction as before.
Letting \(\delta\) and the approximation error tend to zero proves equality of the infima.

For a nonconstant Bernoulli shift the action is ergodic since distant translates of any two cylinder events are independent, and these events approximate all measurable events in measure.
It is free almost surely, since for each nonidentity translation one can choose infinitely many disjoint pairs of sites exchanged or connected by that translation, with a fixed positive probability of unequal symbols in each pair.
Thus the generating partition definition of [Rokhlin entropy](../literature/pdf/Sew19--arxiv-v4.pdf#page=1) has the claimed form.

## Current assessment

[Selected decision](#decision-reviewed-local-decoder)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite observations with exact local decoding at the random-past entropy cost up to arbitrary error, including the comparison to all measurable generators. |
| argument | [Argument](#argument) | Rare marks and priorities simulated on finite test sets, assignment to finite groups of sites, coding in stages, accounting for lengths, and direct corrections. |
| support | [Sew16](../audits/literature/Sew16/readme.md#random-priorities) | Randomized past upper bound for measurable generating partitions. The finite maps here are constructed directly. |
| support | [Sew19](../literature/pdf/Sew19--arxiv-v4.pdf#page=1) | Generating partition convention for ergodic actions. |

### Decision reviewed-local-decoder

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:52 |
| status | proved |
| reason | The finite independence requirements can be met by disjoint translates. The expected packet cost is bounded before any conditioning on assignment, and the length overhead vanishes. The error track upgrades almost sure to everywhere recovery. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite observations with exact local decoding at the random-past entropy cost up to arbitrary error, including the comparison to all measurable generators. |
| argument | [Argument](#argument) | Rare marks and priorities simulated on finite test sets, assignment to finite groups of sites, coding in stages, accounting for lengths, and direct corrections. |
| support | [Sew16](../audits/literature/Sew16/readme.md#random-priorities) | Randomized past upper bound for measurable generating partitions. The finite maps here are constructed directly. |
| support | [Sew19](../literature/pdf/Sew19--arxiv-v4.pdf#page=1) | Generating partition convention for ergodic actions. |
| review | [R2848](../audits/reviews/Yin_R_A2848_v1.md#finding) | Independent review of the finite encoding, exact decoding, expected cost and equality of infima. |
