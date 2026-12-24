---
author: Yin
---
# Independent review of the orbit count for nonzero matrix products

## Finding

At 2026-12-24T16:53 UTC an isolated agent reviewing for Yin found the full [C1715 proposal](../../claims/Yin_C_A1715_v1.md#decision-initial) correct.
The reviewer had no role in developing the proof and received the fixed proposal, access to its mathematical prerequisites and the applicable rules.
The review used no development discussions, author defenses or prior findings on the proposal.

The descending image sums and ascending common kernels stabilize by dimension, since equality at one stage propagates.
On the quotient, the zero joint kernel gives left extension and the spanning images give right extension.
Conversely, an intervening word acting trivially on the quotient sends the right length-\(n\) image into the kernel of every left length-\(n\) product.
This proves both the language identification and the bounds in (1), even when the quotient vanishes and \(X\) is empty.

I checked the cycle argument of C1712 over the stated field.
On a nonzero irreducible quotient of dimension \(r\), orbit spans give bridges of length at most \(r-1\).
Strict growth at every length gives at least \(2r\) words at length \(2r-1\), so the bridge inequality at least doubles the count with each additional \(3r-2\) letters.
Otherwise unique extensions and the bridges give a single cycle.
Each length-\(k\) product can act nontrivially on at most one vertex image at the equality length \(k\ge1\).
Their common kernel is zero, giving directness, and surjectivity around the cycle gives isomorphisms.
These steps require no rationality assumption.
The triangular path bound and exponential alternative give the stated finite growth test for rational input.

Every marked window meets a block change on any fixed nonzero path, giving at most \((n-1)L\) marks.
Overlaps of length \(L-1\) determine both phases since the product of two possible periods is at most \(n^2\).
Thus a window containing every mark and the two prescribed margins determines the representative up to shift, and the first mark fixes the window offset.
For any fixed list of \(s\) distinct nonperiodic orbits this gives at least \(sk-O(1)\) distinct words.
The complementary upper estimate for a finite list follows by counting windows meeting each central interval and the finitely many periodic phases outside it.
This proves both alternatives in (2), including \(m=0\).
Splitting into blocks of a subsequence length \(N\) bounds the exponential rate by \(b_N^{1/N}\), with eventual vanishing if \(b_N=0\).
The strict threshold follows from \(a_k\le b_k\).

A gap of at least \(J\) leaves at least \(n^2\) periodic letters between the two whole marked windows.
For \(t\ge n\), left multiplication by \(A\) is injective on the span of \(A^lW\) for \(l\ge t\), since their images lie in the stable image of \(A^n\).
It maps that span into itself, hence onto, so all these tail spans coincide.
Consequently \(UA^nW\ne0\) gives arbitrarily distant surviving pairs of marks, impossible for finitely many orbits.
In the finite case summing the bounded consecutive gaps gives the proposed diameter bound \(P\).
The separation of two disjoint marked windows is \(L+|w|\) in start coordinates, giving exactly the cutoff \(d=P+1-L\).
The increasing image span at step \(j\) covers lengths \(d\) through \(d+j\), and is stable by \(j=n-1\) even if initially zero.
If the test finds no such pair, the enumeration interval contains every possible earlier mark relative to zero and enough unmarked context beyond both extremes.
Each counted word therefore extends uniquely and each nonperiodic orbit contributes once.

As a boundary check, on \(h\) letters take \(M_i=(e_1+\cdots+e_i)e_i^{\mathsf T}\) in dimension \(h\).
Products survive precisely for nondecreasing words.
For \(h=2\) there is one nonperiodic orbit and \(a_k=k+1\).
For \(h=3\) the sequences with constant tails \(1,3\) and arbitrarily many intervening \(2\)'s give infinitely many orbits and \(a_k=\binom{k+2}{2}\).

The only substantive cited input is the checked part of C1712.
I found no missing source for the remaining elementary arguments.
The review excludes the integral return criterion, group substitutions and Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1715_v1.md#statement) | Full quotient, periodic tails, slope alternatives, rational decidability and strict threshold. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1715_v1.md#argument) | All three sections, including the field extension, mark counts, pumping, cutoffs and normalized enumeration. |
| [Finding](#finding) | [C1712 decision](../../claims/Yin_C_A1712_v1.md#decision-reviewed-coefficient-cycles) | Cycle flag and rational growth test as invoked. |
| [Finding](#finding) | [C1712 statement](../../claims/Yin_C_A1712_v1.md#statement) | Conditions 1–3 and the quantitative gap. |
| [Finding](#finding) | [C1712 argument](../../claims/Yin_C_A1712_v1.md#argument) | Bridges, equality, direct sum, triangular paths and the resulting finite comparison. |
