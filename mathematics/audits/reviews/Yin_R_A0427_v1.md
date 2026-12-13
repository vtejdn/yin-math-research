---
author: Yin
---

# Independent review of cancellation in circuits for sums of local subgroup averages

## Finding

At 2026-12-13T20:03 UTC I concluded for Yin that the entire [statement of C485](../../claims/Yin_C_A0485_v1.md#statement) follows from its [argument](../../claims/Yin_C_A0485_v1.md#argument).
I checked the [open decision of 2026-12-13T19:52 UTC](../../claims/Yin_C_A0485_v1.md#decision-initial) in the unfiltered working file with Git blob hash `b2f4112c3f4905cd17ecd4bcda38f75d98117ded`.
I was a separate reviewing agent with no role in the development of this proof.
I received the fixed input, scope and source locator without development dialogue, defenses or prior verdicts on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the originals before consulting previous project reviews.
I use [R419](Yin_R_A0419_v1.md#finding) for the unchanged construction in C477 at its recorded scope.

The estimates hold for every sufficiently large even \(N\), every choice of the specified data, every overgroup and circuit, every diagonal coordinate and every prime attaining the maximum number of holes.
The same threshold works for all those choices.
The estimates impose necessary cancellations on a sequence with divergent ratio.
They leave the existence of such a sequence and both lower-bound questions in A0006 v2 open.

### Input data and spectral estimate

I checked the data in [C477](../../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression), including the use of its argument before adjoining the stable letters.
For \(r\in\mathcal S\), write \(a=\lfloor\log_r D_r\rfloor\).
The coprime pair \(r^{100}-1,r^{100}\) in [Xylouris, Theorem 1.1, pp. 65–66](../../literature/pdf/Xyl11.pdf#page=1) gives \(r^{100}\mid D_r\) and \(\ell_r\le Cr^{518}\).
I accept this theorem at statement level without auditing the analytic proof.
Thus \(a\ge100\) is uniformly bounded, and the scale \(r^5W_r/D_r^2\) exceeds \(r^{8a+203}\) since \(W_r=r^{10(a+20)}\).
The bounds of three to six times this scale give (5) for each maximizing \(p\) and \(|V_r|/\ell_r^2\le m_r/r^4\) for every \(r\).

I checked the [interpolation and line sums](../../literature/pdf/Ope26a.pdf#page=4) and [avoidance lemma](../../literature/pdf/Ope26a.pdf#page=20) in the OpenAI preprint of 23 September 2026 against their uses in C477.
In particular \(2\lfloor(r-2)/2\rfloor=r-3\) and the hole values are the coordinate vectors.
The outer products sum to zero over the affine space and subtracting the holes gives \(-I_{m_r}\).
In the expansion of each point group sum into the identity and the nonidentity line elements, each full line has zero matrix sum modulo \(r\).
The leading minus sign thus gives \(S_r\equiv I_{m_r}\).
Repetition and principal compression preserve this identity before scaling.
The inverse residue cancels \(q/r\) modulo \(r\), so every coefficient of \(qB_N\) is divisible by the squarefree \(q\).

Each complex summand before the minus sign has range projection of trace at most \(1/\ell_r^2\) in the sum trace, since the scalar matrix has rank at most one and the subgroup average has identity coefficient \(1/\ell_r^2\).
Right cosets preserve the regular action and the trace at the identity.
Polar decomposition bounds the dimension of a closed span by the sum of the dimensions and bounds the dimension of a projected range by its original dimension.
Since \(\lceil t/m_r\rceil\le2t/m_r\), the total codimension of the common kernel is at most \(\sum_r 2t/r^4\le2t/N\).
No commutation of different matrices is needed.
Positivity of the scaling factors gives \(|B_N|=-B_N\ge q^{-1}I_t\), with equality on that kernel.
The negative part of the logarithm is consequently at most \(\log q\) on the spectrum and equals it on a subspace of dimension at least \(t-2t/N\).
This proves (1).

### Short relations and intersections

I checked the presentation, Lemma 3.2 and Figure 1 in [Ope26a, pp. 7–9](../../literature/pdf/Ope26a.pdf#page=7).
The local injectivity proof uses incidence girth at least twelve and distinct subgroup directions, independently of the characteristic of the group ring.
In the source, only the exceptional white endpoint can have degree one, so at most one face lacks the girth bound.
The new argument requires a different count because it fixes a black vertex of degree \(d\).

The signed word congruence includes free cancellation in both directions since every line has a point.
Contiguous insertions and deletions allow disjoint wires in each strip, with a planar fan over the initial word.
Opposite weights on each lifetime give the white balances and the ordinary black sums are the relator sums up to sign.
In the comparison class, summing ordinary parallel edges or deleting a zero-sum pair preserves all balances.
Retaining the component of \(\ast\) keeps every incident edge there.
The arc between consecutive equally labelled ordinary neighbors can be drawn in the narrow sector along the two edges, even at a bridge.
Its contraction adds balances with the same maps and does not change the rotation, labels or weights at \(\ast\).
Parallel edges there may remain.
For ordinary vertices the reduced graph has white degrees at least two and black degrees at least three, since two distinct directions cannot balance nonzero vectors.

A face missing \(\ast\) projects to a cyclically nonbacktracking walk, including its closing turn.
At a single visit to \(\ast\), the intervening walk joins distinct consecutive line labels with no common point, hence has length at least four before the two sides at \(\ast\) are restored.
For \(j\ge2\) visits the bound \(12-6j\) is nonpositive.
Counting corners with multiplicity gives exactly \(d\) visits over all faces, including repeated visits on one boundary.
Thus vertices plus faces number at most
\[
  1+(e-d)/3+e/2+(2e+6d)/12=e+1+d/6<e+2
\]
for \(2\le d\le5\).
This contradicts Euler's formula for the connected plane multigraph.

For two factors the common point and its embedded plane give uniqueness of the line of a nonidentity element.
For three, the third factor lies in the same point group as the adjacent pair by inversion of their product in cyclic order.
For \(1\ne g\in\Lambda_p\) this confines solutions of \(ab^{-1}=g\) to point groups on the line of \(g\), also when \(a\) or \(b\) is the identity.
For \(g\in N_{0,p}\setminus\Lambda_p\), comparison with \(a_0b_0^{-1}=g\) excludes the two adjacent pairs giving \(g^{\pm1}\).
If the common point is on the \(b,b_0\) side, then \(a^{-1}a_0=b^{-1}b_0\in\Lambda_p\).
Equality \(a=a_0\) is harmless and otherwise the three-factor case applies.
Thus the possible \(a\)'s lie in at most \(p\) groups of order \(\ell_p^2\).
If \(g\in G\) has a nonidentity coordinate outside the \(p\)-factor, then \(gb\in\Lambda\) forces the \(p\)-coordinate of \(gb\) to be trivial and determines \(b\in\Lambda_p\) uniquely.
If \(g\notin G\), then \(gG\) misses \(G\).
This verifies (4) without any normality assumption on \(G\) in \(J\).

### Diagonal support and the circuit

For a maximizing \(p\), coordinate \(o\) belongs to a full copy.
The interpolant equals one at its hole, so its total number of zeros is at most \((W_p-1)(p-3)/(2(p-1))<W_p/2\) by partitioning the other points into lines through the hole with that hole removed.
After deleting all holes at least \(W_p/3\) points still contribute strictly negative coefficients at every element of their groups.
No other diagonal term can cancel them.
At most \(p\) incidences per line and \(\ell_p-1\) disjoint nonidentity contributions per line yield \(|T|\ge W_pD_p(\ell_p-1)/(3p)=A\).

Expanding the gates, with repeated input occurrences counted as separate edges, gives zero signed coefficient for every path product outside \(\Lambda\).
Suffix products ignore these signs.
Right multiplication by a fixed edge label injects the head's suffix set into the tail's.
The initial set has at least \(|T|>1\) elements, so the selected value cannot be an input.
At the final gate only the empty suffix remains.
On each path there is exactly one edge where the number of suffix products drops to one, and the circuit has at most \(2s\) edges.
The circuit order allows any prefix ending at the tail to be followed by the chosen alternate suffix.
For prefix product \(x\), replacing \(d_i x\) by \(d'_i x\) multiplies on the left by \(g_i=d'_i d_i^{-1}\ne1\).
This gives \(|T_i|\le M+R_o\), with the maximum well defined even for infinite \(J\) since all counts lie between zero and \(E_o\).

For distinct edges with equal multipliers the translated parts are disjoint.
For unequal multipliers (4) applies after left translation by \(g_j^{-1}\).
Thus the multiplicity function on \(\mathcal E_o\) has sum \(h\) and sum of squares at most \(h+4s^2M\), counting ordered pairs.
Cauchy–Schwarz gives \(h^2\le E_o(h+4s^2M)\), hence \(h\le E_o+2s\sqrt{ME_o}\), including \(E_o=0\).
Together with \(|T|\le2sM+h\) this proves both bounds in (2).

From (5), \(A/M=W_p(1-\ell_p^{-2})/(3p^2)\ge tp^{193}/36\).
For \(E_o=0\) one has \(R_o=0\).
For \(s\le tN\le tp^2\) one gets \(R_o/M\ge p^{191}/72-1>p^{191}/100\) eventually.
If \(E_o/M\le p^{382}/10^4\), dividing the second bound by \(Mtp^{193}\) gives
\[
  1/36\le2p^{-191}+1/50+p^{189}/(10^4t),
\]
impossible since \(t>p^{1000}\).
This checks the strict bounds in (3).

The central binomial coefficient contributes at most \(\sqrt N\log N\) from small primes and at most one copy of each larger prime.
Its lower bound \(2^N/(N+1)\) gives \(\log q\ge N/2\) eventually.
The dyadic upper bounds sum to at most \(4N\log 2\).
Thus \(L(B_N)\) has order \(tN\), while \(H(2t+3s)\ge2t+3s\) directly from C482.
Divergence forces \(N\) to tend to infinity and \(s=o(tN)\), so (3) applies separately at every coordinate.
I found no missing substantive source input.
Only the definitions and motivation in C482 enter here, and I did not re-audit its template construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0485_v1.md#statement) | All choices of data, overgroup, circuit, coordinate and maximizing prime, (1)–(3) and the sequence implication. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0485_v1.md#argument) | Whole proof, including the distinguished vertex, (4), (5), suffix changes and ordered overlap count. |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0485_v1.md#decision-initial) | Open input of 2026-12-13T19:52 UTC and its declared mathematical inputs. |
| [Finding](#finding) | [C477](../../claims/Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) | Prime parameters, affine geometry, girth, interpolation, embedded groups, modular product and packing count before extension. |
| [Finding](#finding) | [R419](Yin_R_A0419_v1.md#finding) | Unchanged C477 geometry, sampling, avoidance and line trades. |
| [Finding](#finding) | [Ope26a local groups](../literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | Section 3.1, Lemma 3.2 and Figure 1 checked in the original, including the comparison class and the limits of the original face count. |
| [Finding](#finding) | [Ope26a original](../../literature/pdf/Ope26a.pdf#page=7) | 23 September 2026, pp. 7–9, presentation and full embedding proof, also Lemmas 2.1–2.2 and 5.7 on pp. 4–5 and 20–21. |
| [Finding](#finding) | [Xyl11](../../literature/pdf/Xyl11.pdf#page=1) | Theorem 1.1, pp. 65–66, statement and applicability through C477. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes) | Central binomial coefficient estimate for the specified primes only. |
| [Finding](#finding) | [L103](../../ledger/Yin_L_A0103_v1.md#a-target-without-the-stable-letters) | Provenance of the unextended matrix and comparison of the lifts, compression and scaling. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#statement) | Left circuit model, sum trace, negative logarithmic integral, cost function and interpretation of the ratio. |
