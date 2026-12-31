---
author: Yin
---

# Recognizing long subwords in two lists for a fixed determinant tester

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) for Yin from [D206](Yin_D_A0206.md).
The two lists of [C561](../claims/Yin_C_A0561_v1.md#the-two-lists) can force all homomorphisms to a sofic group to be trivial by using the free product with \(J\) of C2535.
I want a polynomial oracle word algorithm and a linear lower bound on lengths at the same time.

Set \(D=J*\langle r\rangle\), \(J=\langle b,c\rangle\), and use \(u=w r w r w r^{-2}\) with \(w=[c^{-1}b c,b]\) as in D206.
The word \(u\) is the product of the three conjugates of \(w\) by \(1,r,r^2\).
Use \(v=r^4u r^{-4}\), freely independent of \(u\) by the disjoint conjugate indices in the kernel of the exponent of \(r\).
The words \(u,v,v^j u v^{-j}\) for \(j\ge1\) die under every sofic image.
Their nonzero powers are mutually distinct and can be recognized by conjugating back to \(u\).
Under the signed count of the \(r^{-2}\) and \(r^2\) syllables, any \(p\)-th power of any of these conjugates gives \(p\) up to an absolute constant, since the count has bounded defect.
The other allowable labels \(r,br,cr\) use the ordinary exponent instead.
Projection killing the given \(Q=\langle g_i\rangle\) retains all the recognition data for the labels \(g_i v^j u v^{-j}\) as well.

Use a left free product \((Q*D)*\langle a\rangle\) and a right one \(D'*\langle d\rangle\).
First equate \(a^M\) with \(u'\) and \(u\) with \(d^M\).
Then use loops at residues \(1,2\), pairing \(u\) with \(v'\) and \(v\) with \(u'\).
Thus the only repeated labels occur on loops at \(0\) and \(1\) on the left, \(0\) and \(2\) on the right.
Take a nonloop from \(4\) to \(3\) opposed to a loop at \(5\) and the reverse assignment for the next row.
Use fresh conjugates of \(u\) and \(u'\) on these two rows, so killing them forces \(a=d=1\).
Continue with loops at consecutive residues starting at \(6\) for the actual generators and encoded \(g_i\)'s, opposite fresh conjugates.
Take \(M\) larger than all residues.
As in C561 the lists are free.
Each listed label is recovered from \(a,d\) after the first four rows.

For either free product, suppose a concatenation of edge words and \(l\) individual vertex letters represents an edge element.
Its recovered length in the abstract edge basis should be at most the sum of those of the input edge words plus \(C l\).
Merge adjacent edge words first.
In the free product reduction the surviving syllables of each reduced input form an interval, with only the first and last possibly merged with syllables of other inputs.
An internal group syllable has an exact number of row occurrences by its projected label and exponent.
For a merged group syllable use the maximum of the two absolute counts on \(D\), with bounded additive error per source.
For a run of the free letter with exponent \(s\) the row cost is \(|k|\) where \(s=i'-j+kM\).
On untouched internal intervals this agrees in both parsings.
Only the repeated \(u\) can leave a residue ambiguous, and its possible displacement is \(0,1,-1\) on one side or \(0,2,-2\) on the other.
Equality modulo \(M\) of the displacements at both ends of a run forces equality as integers.
Near the endpoints and mergers estimate by \(|s|/M\) up to one per syllable.
In the full graph normal form computation keep edge words in their abstract free basis through successive reductions.
The total length of edge letters is \(O(N)\) since each explicit vertex letter is charged at most once.
For a word belonging to \(Q\), inspect the final left vertex input after killing all generators outside \(Q\), with at most one \(Q\)-letter produced by each edge letter.
This gives a linear bound on the original length, and the same control of intermediate lengths gives a polynomial oracle word algorithm.
The ordinary embedding preserves all spectral measures with the same matrix costs.
No assertion of the Bernoulli bound for this second embedding is planned.
