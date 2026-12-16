---
author: Yin
---

# Ordered grids with many individual choices in each marked star

<a id="statement"></a>
## Many alternatives at the same cost per change

Fix \(B\ge1,\ 0<\xi<1,\ 0<c<1\) and an integer \(m\ge1\).
Use disjoint sets of centers and leaves in \([n]\), with any deterministic allowed graph between them.
Each center in use has at least \(cn\) available neighbors.
Independently mark allowed edges with probability \(b_n/n\), with \(b_n\to\infty,\ b_n\le\log n\).
Independently order the marked neighbors uniformly at each center, conditionally on the marks.
An event \(\mathcal F\) on the marked sets, and at each center a score in \(\mathbb R\) and a label with at most \(n^B\) values on \(\mathcal F\), are arbitrary.
They need not use information local to the center.
They are specified on the unordered marked configurations.

Use fixed integers \(k_p,L_p\ge1\), \(1\le p\le m\).
One can choose them in the following order.
Take \(k_1\) sufficiently large, then \(L_1\) **arbitrarily large**, then \(k_2\) sufficiently large, then \(L_2\) arbitrarily large, and continue in this order.
In particular the lower bound on \(k_p\) has no dependence on the current or later \(L_s\).
Put \(a=\sum_p k_p L_p\).
In each row of marked degree at most \(2 b_n\), divide the ordering into successive complete groups of size \(a\), ignoring any incomplete last group.
In each complete group take \(m\) consecutive parts, part \(p\) consisting of \(L_p\) successive packets of \(k_p\) positions each.

Except on a set of probability below \(n^{-B}\), every outcome in \(\mathcal F\) has the following property.
There is a **single** set \(U\) of at most \(n^\xi\) leaves.
For every complete group there is a grid of configurations with the following features, with the given outcome called the base.

* In each part one can choose to keep it unchanged or to choose one of its packets and replace it in one of two ways.
  All other packets of the part are unchanged.
  The choices in distinct parts can be combined arbitrarily.
  The rest of the row and all other rows stay fixed.
* Every combination belongs to \(\mathcal F\), has the same label at the center as the base, and has score there at least the base score.
* In each packet there is one distinguished original leaf \(j\).
  The first replacement keeps it and the second removes it.
  The indicator of the first marked set minus that of the second on this row equals
\[
                         e_j+\sum_{u\in U\setminus\{j\}}\beta_u e_u,
               \qquad \beta_u\in\{-1,0,1\},\qquad
                           \#\{u:\beta_u\ne0\}\le2 k_p .              \tag{1}
\]
  The distinguished position can depend on the outcome and is fixed for that packet in all combinations.
  The two replacements have the same size as the original packet.

This combines the [ordered alternatives](Yin_C_F0471_v1.md#statement), the [common pool](Yin_C_F0430_v1.md#moves) and the [grid of configurations](Yin_C_F0442_v1.md#statement) in a form for the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The order of the constants allows many differences of the form (1) to use one common functional after a [width estimate](Yin_C_F0496_v1.md#statement).
No simultaneous replacement within a part is asserted.

<a id="fiber"></a>
## A distribution of replacements on one group

Fix \(0<\gamma<\xi/40\).
We give a finite word argument.
Take \(a\) pairwise disjoint alphabets in \([n]\), one per position.
Let \(\mathcal B\) consist of at least \(n^{a-A_0}\) allowed words in their product, with any real score.
Use \(A_0=2B+10\).
We find one base word \(x\in\mathcal B\) and a probability law on grids of the specified form, with every combination in \(\mathcal B\) of score at least that of \(x\).
No pool constraint is imposed yet.

Within each packet a set of positions stays fixed at the base values in both replacements.
Of the other positions one is distinguished, kept only in the first replacement.
Record the new symbols in **all** other slots of the two replacements, including the second choice at the distinguished position.
The record will have distinct entries outside the base word.
The pattern of fixed positions and distinguished positions can be fixed after choosing \(x\).
For each \(r\ge1\) and any specified \(r\) record coordinates, the probability of any prescribed values will be bounded by
\[
                             C n^{-(1-4\gamma)r} .                     \tag{2}
\]
Constants here and below may depend on all the fixed choices.
Only the order of the lower bounds on the packet lengths matters.

Start with the uniform word in \(\mathcal B\).
At each stage keep a law on histories consisting of the full base word, earlier patterns and the record so far, with all previous grid combinations successful and ordered.
The law may lose mass by discarding histories and is left unnormalized.
For each fixed pattern with \(f\) record coordinates, maintain point masses at most
\[
                              n^{-a-f+A} .                            \tag{3}
\]
Initially this holds with \(A=A_0\).
At stage \(p\), \(A\) depends only on the previous choices and \(A_0,\gamma\).

Fix one current packet of length \(k=k_p\).
Condition the history on everything except its \(k\) base symbols, including all previous patterns and record entries.
Except for mass \(O(n^{-2})\), the conditional law of the \(k\) symbols has point masses at most \(n^{-k+A+2}\).
In fact for each pattern discard conditioning atoms of mass below \(n^{-a-f+k-2}\), of which there are at most \(n^{a+f-k}\).
Apply (3) on the others.
Every word in this conditional support can be used in this packet with the fixed earlier replacements, and all the earlier grid combinations then succeed with scores at least that of the base with this word inserted.
This remains true even if earlier selections looked at the current packet.

<a id="cell"></a>
## Keeping one original position in only one of two choices

For each retained conditional law take cells by the following procedure.
While at least \(n^{-\gamma}\) probability remains, normalize on the remainder.
If on any \(r\ge1\) free positions some atom has probability above \(n^{-(1-\gamma)r}\), condition on its values, fix those positions, and repeat on the remaining free positions.
When no such atom remains, take out this cell and start again on the remainder of the original conditional law.
The leftover mass is at most \(n^{-\gamma}\).
The number \(h\) of fixed positions of any cell satisfies
\[
                              h\gamma\le A+2+\gamma .
\]
Indeed its mass before any normalizations is at least \(n^{-\gamma-(1-\gamma)h}\), but fixing \(h\) coordinates leaves at most \(n^{k-h}\) words with the point mass bound just proved.
Take \(k>(A+2+\gamma)/\gamma+1\).
There is at least one free position, and use the first such position as distinguished.
The normalized cell law \(P\) on the free positions satisfies the stated atom bounds for every subset of them.

The actual word in this cell has the cell law.
With failure probability at most \(n^{-\gamma}\) its value \(j\) at the distinguished position has marginal probability at least \(n^{-1-\gamma}\), by the alphabet size.
Let \(P_j\) be the cell law conditional on that value.
Except for conditional probability at most \(2n^{-\gamma}\), the probability of score at least the actual base score is at least \(n^{-\gamma}\) under each of \(P\) and \(P_j\).
Here the scores refer to the base with this packet varied, all other base entries fixed.
Under any finite law the mass of points whose inclusive upper tail is smaller than \(n^{-\gamma}\) is at most \(n^{-\gamma}\), by ordering the scores.
Apply this also conditionally on the distinguished value, then average.
All these failure estimates refer to the history law before any removals for other packets of this part.

Discard histories failing any of these tests in any of the \(L_p\) packets.
The total mass discarded in this stage so far is \(o(1)\) since \(L_p\) is fixed.
For a surviving history independently in each packet draw the first replacement from \(P_j\), the second from \(P\), each restricted and normalized to the indicated upper tail, independently of one another.
Before the upper-tail restriction, for \(r\ge1\) other free positions, \(P_j\) gives any prescribed values probability at most
\[
                     n^{1+\gamma-(1-\gamma)(r+1)}
                                         \le n^{-(1-3\gamma)r}.
\]
The tail restriction costs at most \(n^\gamma\).
Independence now gives a bound \(n^{-(1-4\gamma)r}\) on any \(r\) new record coordinates given the history, also for coordinates using several draws.
Discard any record where a new symbol equals a base symbol or another new symbol, at cost \(o(1)\) by these bounds and independence between the two draws.
Different positions have disjoint alphabets, including those from previous parts.
In particular the second replacement has removed \(j\).

If one packet is replaced, the conditional support assertion and the upper-tail restriction ensure the entire preceding grid is still successful and all its scores are at least the original base score.
Only one packet of this part is used in any combination.
Thus the history condition is preserved.
For each specified extended history with \(f'\le2 k_p L_p\) new record entries, the transition costs at most \(n^{-(1-4\gamma) f'}\) in probability.
Use (3) at the next stage with
\[
                         A\ \leftarrow\ A+8\gamma k_p L_p .
\]
This verifies the order of choices.

After \(m\) stages at least \(1-o(1)\) mass remains.
There is a base word \(x\) with conditional surviving mass at least \(1/2\) given that word.
Fix a final pattern of maximum surviving mass given \(x\), bounded below by a positive constant since there are only finitely many patterns.
After conditioning on it and survival we obtain (2).
Indeed before the last normalization, impose the specified record coordinates in each stage in turn.
For fixed \(x\) and the entire prior history the bounds on the next draws still hold, since the base was already fixed when making those draws.
Requiring a specified pattern and discarding histories only lowers the masses.
Multiplying the stage bounds and dividing by the positive constant proves (2).

<a id="base"></a>
## The same base for all groups

For one group call a base admissible if it admits a grid law with (2) for its replacements, with fixed pattern and distinct record entries outside the original row.
Require all combinations to be in \(\mathcal F\), preserving its label and weakly increasing its score at that center.
Use the uniform constant just obtained.
We claim the probability of membership in \(\mathcal F\) and failure of this property at any group is below \(n^{-B}\) for large \(n\).

Fix a center and group number, and require a complete group in a row of degree at most \(2b_n\).
Condition on the other rows, this degree and all ordered positions outside this group.
The group is a uniform injection into at least \(cn-2b_n\) remaining neighbors.
If failure with membership had probability at least \(n^{-B-3}\) on this fiber, at least
\[
                               n^{a-2B-4}
\]
different injections would fail with one common label, using the alphabet bound and the order \(n^a\) of the injection count with a fixed lower factor.
Partition the available neighbors randomly into \(a\) alphabets, assigning each independently and uniformly to one position.
Each injection respects its designated alphabets with probability \(a^{-a}\).
For some partition at least \(n^{a-A_0}\) failing words therefore remain.
Use this very family as \(\mathcal B\), with the center score.
The word argument gives an admissible base among them, since grid words never use the other fixed neighbors of the row.
This is a contradiction.
A union bound over at most \(n^2\) center and group numbers proves the claim.

<a id="pool"></a>
## Choosing the common leaves

For one outcome with all the preceding laws, include each leaf in a trial pool independently with probability \(p_*=n^{-1+\xi/2}\).
For one group with \(f\) entries in its fixed pattern let \(Z\) be the mass of records lying entirely in the trial pool.
Then \(\mathbb E Z=p_*^f\).
Two independent records have at least \(r\) common symbols with probability at most \(C' n^{-(1-4\gamma)r}\), by conditioning on one and using (2) on the other with all choices of matching positions.
Consequently
\[
             \frac{\operatorname{Var}Z}{(\mathbb E Z)^2}
                 \le C'\sum_{r=1}^f n^{-(1-4\gamma)r} p_*^{-r}
                                      =O(n^{4\gamma-\xi/2}) .
\]
The probability of missing this group is at most this bound.
Take a sufficiently large fixed number of independent trials and form their union.
With probability tending to one it hits at least one record for every group, by independence of trials and a union bound over at most \(n^2\) groups.
Its expected size is \(O(n^{\xi/2})\), hence it can have size at most \(n^\xi\) simultaneously.
Fix such a union and one of the records for each group.
Subtracting the two replacements cancels the common fixed positions.
All other symbols except the retained distinguished one are in the pool, giving (1).
This proves the assertion.

## Current assessment

[Selected decision](#decision-ordered-reviewed)

## Assessment history

### Decision ordered-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:23 |
| status | open |
| reason | The support of the conditional law keeps every earlier combination. Many alternatives in one part can therefore be drawn separately. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered grids](#statement) | All groups, same pool, and length choices in succession. |
| argument | [History law](#fiber) | Full proof beginning with conditional density estimates. |
| support | [Position and score](#cell) | Two distributions per packet and transition to the next part. |
| support | [All groups](#base) | Using any large family of failing words. |
| support | [Trial sets](#pool) | Common set via atom bounds. |
| dependency | [Ordered alternatives](Yin_C_F0471_v1.md#statement) | Motivation for scores. |
| dependency | [Common pool](Yin_C_F0430_v1.md#moves) | Cell and second moment methods. |
| dependency | [Grid of configurations](Yin_C_F0442_v1.md#statement) | Earlier binary grid. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended scope. |
| dependency | [Width estimate](Yin_C_F0496_v1.md#statement) | Intended use only. |

### Decision ordered-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:27 |
| status | proved |
| reason | The bounded conditional atoms preserve earlier choices while allowing the number of current alternatives to be selected after the packet length. The independent check verified the history law and the simultaneous pool. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered grids](#statement) | All groups, same pool, and length choices in succession. |
| argument | [History law](#fiber) | Full proof beginning with conditional density estimates. |
| support | [Position and score](#cell) | Two distributions per packet and transition to the next part. |
| support | [All groups](#base) | Using any large family of failing words. |
| support | [Trial sets](#pool) | Common set via atom bounds. |
| dependency | [Ordered alternatives](Yin_C_F0471_v1.md#statement) | Motivation for scores. |
| dependency | [Common pool](Yin_C_F0430_v1.md#moves) | Cell and second moment methods. |
| dependency | [Grid of configurations](Yin_C_F0442_v1.md#statement) | Earlier binary grid. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended scope. |
| dependency | [Width estimate](Yin_C_F0496_v1.md#statement) | Intended use only. |
| review | [Independent review](../audits/reviews/Yin_R_F0501_v1.md#finding) | Full word construction, ordered score, conditional estimates and selection of one pool, with the earlier results used for context. |
