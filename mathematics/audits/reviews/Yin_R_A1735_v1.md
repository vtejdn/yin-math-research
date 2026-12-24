---
author: Yin
---

# Minimal trees in the four-port classification

## Finding

At 2026-12-24T21:34 UTC an isolated agent independent of proof development reviewed the complete [initial proposal](../../claims/Yin_C_A1774_v1.md#decision-initial) of 2026-12-24T21:32 UTC.
The agent received the fixed proposal, access to the cited estimate at its invoked scope and the applicable rules.
No development discussion, defense, other version or prior finding on the proposal entered the review.

**The four-port classification and hence the proposed proof of the bound on the number of ports remain open.**
The assertion about three leads and the three infinite norm computations pass.
The gap occurs in [All additions to the square](../../claims/Yin_C_A1774_v1.md#all-additions-to-the-square), where the proof asserts minimality for every triple of rays.

### A shorter tree in the proposed example

Use \(D\) in (1), with rows \(c_0,c_2,r_1,r_3\) and columns \(c_1,c_3,w_0\), and put a lead at each row.
The ports have degree at least three, and every column has degree three.
Finite truncations satisfy the norm hypothesis by compression from the infinite example checked below.
For ports \(c_0,c_2,r_1\) the tree through \(c_1\) uses three core edges, the minimum for three distinct vertices on one side of a bipartite graph.
The fourth port \(r_3\) has a shortest connection to this tree through \(z=c_3\), giving exactly the negative square of the argument.

Now choose \(c_0,r_1,r_3\).
The tree based on the square uses the four core edges of \(r_1,c_1,c_0,c_3,r_3\).
The star through \(w_0\) uses only three, with the same three leads beyond the ports.
Thus the asserted minimality fails even for arbitrarily long truncations.
Counting the edges needed to connect three square vertices presupposes that the competing tree visits those vertices.
Requiring the entire rays from the square to be retained would invalidate the earlier shortening operation whenever it discards a required initial segment.
The exclusion of contacts beyond the first ray points needs justification before restricting the cancellation equations to four possible contacts.
The example refutes the intervening minimality assertion only.

### Other checks

For the original three tips the tree is minimal by construction, including when ports coincide.
The chord and two-contact shortenings preserve all three tips.
In [C1761 (3)](../../claims/Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image) the loss is local to each tip.
For signs and an arm of length \(L\) it is exactly \((9/2-2)2^{-L}\), so using unequal lengths at least \(h\) costs at most \(9\cdot2^{-h}\) in total.
For \(3\le j\le h-8\) the outside coordinate contributes at least \(2^{-j}/4\ge64\cdot2^{-h}\), exceeding that cost and the allowed excess for an input of squared norm below four.
A port at depth at least three would therefore lie beyond \(h-8\), leaving \(h-10\) consecutive degree-two vertices at depths \(3,\ldots,h-8\) in violation of the separation assumption.

The degree bound and bounded mutual port distances allow the marked limit, and shorter trees for the first triple at fixed truncation would extend to shorter finite competitors.
The norm bound forces the image of the geometric eigenvector to vanish off the original tree.
Parity and the original shortening restrictions give the three listed contact patterns.
For the two matrices \(M\), the displayed vectors give \(M^{\mathsf T}v=(2,1,1)^{\mathsf T}\) and \((1,1,1)^{\mathsf T}\), respectively, with \(MM^{\mathsf T}v=3v\).
The image at the first vertex beyond \(z\) toward the fourth end is therefore nonzero in both cases.
This proves the reduction to a negative square with rays.

Conditional on excluding deeper contacts, the two square eigenvectors give the stated linear forms.
The coefficients of \((x+y)/2\) and \((x-y)/2\) must both be nonzero in a nontrivial signed dependence, forcing exactly one square contact.
The third column of \(D\) then yields magnitudes \(s\) at \(r_0\) and \(2s\) at \(w_0\), so neither adjacent addition can cancel.
The opposite addition gives \(W\).
Direct multiplication gives \(D^{\mathsf T}D=3I_3\) and \(W^{\mathsf T}W=3I_4\), allowing arbitrary column values and excluding further attachments.
The degree and lead conditions then identify the ports, and stabilization through the neighbors of the finite core suffices by connectedness.
Compressing surplus leads to one edge each preserves port degrees and the separation hypothesis and would give a forbidden leaf if the four-port classification were established.

Independently of exhaustiveness, the open ray has norm at most two and first diagonal resolvent entry \(s\) at \(\lambda\).
The reduced form for \(H\) is positive semidefinite with kernel since \(\lambda-s=\sqrt2\) and \(H^{\mathsf T}H=2I_2\).
For \(D,W\) the corresponding conclusion follows from the column identities and \(\lambda(\lambda-s)=3\).
Bipartite symmetry gives norm exactly \(\lambda\) in each example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1774_v1.md#statement) | All hypotheses, repeated ports, three-lead distances, eventual bound, proposed list and infinite norms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1774_v1.md#argument) | Whole proof, including the failure of minimality for a new triple and the conditional deductions after that step. |
| [Finding](#finding) | [C1761 decision](../../claims/Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Only the three-arm estimate (3) and its use for unequal lengths, checked directly. |
