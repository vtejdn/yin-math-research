---
author: Yin
---

# Four long paths in a signed bipartite graph

## Finding

At 2026-12-24T21:37 UTC I independently checked the full statement and proof of [C1774 v2 as proposed](../../claims/Yin_C_A1774_v2.md#decision-initial), including the three models and the estimate invoked from C1761.
I was an isolated agent with no role in developing the proof.
I read the fixed proposal and then the cited estimate, without consulting other versions, development discussions, defenses or prior findings on the proposal.
The proof establishes all the stated conclusions.
In particular, the bound for three leads holds from \(h=40\), while the classification has a uniform but unspecified threshold.

### Three leads and the limit

Minimizing the edge count leaves exactly the three prescribed leaves, even for coincident ports, since each tip forces its whole lead.
The unique branch lies in \(K\).
A cross-arm chord replaces a segment of length at least two by one edge, and an outside vertex touching two arms replaces the deeper segment by two edges.
Together with the same-arm shortcut and parity, this confines any second contact accompanying a depth \(j\ge3\) to \(j\pm2\) on that arm, with no third contact possible.

On the switched tree a tip at distance \(R\) contributes a deficit of exactly \((\lambda^2-s^{-2})2^{-R}=(5/2)2^{-R}\) in the squared image norm.
This verifies the use of (3) of C1761 separately for the three lengths \(R\ge h\).
The available squared norm outside is at most \((9+4)2^{-h}\), whereas even opposite signs leave at least \(2^{-j}/4\ge64\cdot2^{-h}\) for \(3\le j\le h-8\).
A port beyond that interval would leave \(h-10\) consecutive degree-two vertices in \(K\), violating the hypothesis.

Testing coordinate vectors bounds the degrees by four, and the port distances are at most four.
Thus stabilization of marked balls retains all four specifications and the bounded connecting part of the chosen tripod.
A shorter connection to any fixed truncation in the limit would transfer to a finite ball and extend along the remaining leads, contradicting minimality there.
Testing finite supports gives the limiting norm bound.
For each induced subgraph used below a square-summable \(\lambda\)-eigenvector already attains the full bound inside, forcing its zero extension to have zero image outside.

### The fourth ray and all further contacts

On the tripod the only cancellations are an opposite pair at depth one or two, or the center against two depth-two values.
The shortest connection to the fourth port supplies a continuation from \(z\) whose next vertex has no tripod contact.
In the two depth-two cases I obtain \(MM^{\mathsf T}v=3v\) and \(m^{\mathsf T}v=1\) for the respective displayed choices.
The row rays contribute \(sv\), so the next vertex sees a lone nonzero contribution of modulus \(1/\lambda\).
This leaves the opposite depth-one pair and hence the negative square.

Keeping the original tripod fixed is sufficient.
Distance from it increases by one at every step from \(z\) through the fourth port and then along its lead.
Contacts confined to that ray, including \(z\), have at most two distinct depths differing by two and cannot cancel nonzero geometric values.
A vertex also meeting the tripod can reach only \(z\) or its first successor on the fourth ray.
The tripod permits just one candidate beyond the four first ray points, the second point at \(c_0\).
In the two free square coordinates \(x,y\), cancellation of the \(y\) coefficient forces both half forms or neither, leaving an integer coefficient of \(x\) before the extra \(\pm x/2\).
This rules out that candidate.

For the remaining contacts the half forms have coefficients \(a,b\in\{0,\pm1\}\).
The coefficients at the two square vertices must be \(-(a+b)/2,-(a-b)/2\).
A nontrivial relation therefore uses both half forms and exactly one square vertex.
Interchanging the sides gives the same test since the two opposite vertex values on either side are independent.
The degree bound allows only one addition per square vertex.
After choosing \(w_0\), the third column of \(D\) gives the uncancelable value \(\pm s\) at either prospective adjacent addition, even allowing a further contribution \(\pm2s\) from \(w_0\).
The opposite addition gives precisely the last column of \(W\).
For \(B=D,W\) I obtain \(B^{\mathsf T}B=3I\), so row values \(Bu\) realize arbitrary column values \(3u/\lambda\).
No vertex meeting only the new columns can survive the zero-image test.

All final core vertices have degree at least three with the rays attached, while all open ray vertices have degree two.
Thus the original unbranched leads start at the four distinct ray origins.
A stabilized ball containing the finite core and its neighbors exhausts the marked core by connectedness.
Shortening excess leads preserves the old degrees and produces core leaves, excluded by every model.

### Models and source scope

The open-ray resolvent applied to the first coordinate vector has entries \(s^j\) for \(j\ge1\), since \(\lambda s-s^2=1\) and \(\lambda>2\).
Elimination leaves a positive semidefinite form with kernel for \(H\) by \(HH^{\mathsf T}=2I\), and for \(D,W\) by \(\lambda(\lambda-s)=3\) and the column products above.
Bipartite sign reversal gives the lower spectral bound, and geometric extension of a kernel vector gives equality.
Finite truncations satisfy the bound by compression.
For three ports, retaining only the leads on the last three rows of \(D\) and \(W\) also verifies the introductory nonuniqueness observation.

The cited local computation supplies the only substantive prior input, and I found no missing source or unresolved hypothesis.
This inspection covers that computation at its use here and makes no assessment of the other conclusions of C1761 or of either research Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1774_v2.md#statement) | All hypotheses, repeated ports, three-lead distances, eventual four-lead bound and classification, and all infinite norms. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1774_v2.md#argument) | Entire proof including the fixed tripod, fourth connection, all contact exclusions, passage back to finite cores and model checks. |
| [Finding](#finding) | [C1761 decision](../../claims/Yin_C_A1761_v1.md#decision-reviewed-branching-bound) | Only the selected three-arm calculation applied to uneven arm lengths. |
| [Finding](#finding) | [C1761 equation (3)](../../claims/Yin_C_A1761_v1.md#an-extra-coordinate-of-the-image) | Direct verification of the signed tree test, squared norm and individual tip losses. |
