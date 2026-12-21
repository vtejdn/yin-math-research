---
author: Yin
---
# Overlap at the endpoint in Proposition 9

<a id="mms04-u001"></a>
## Test on a geodesic

On 21 December 2026 UTC the delegate checking strong bolicity for Yin found an incompatibility in [MMS04, Proposition 9](../../../literature/pdf/MMS04.pdf#page=8).
I checked the example against the [graph conventions on p. 6](../../../literature/pdf/MMS04.pdf#page=6) and parts (i)–(iii) and (vi) in the [author-hosted copy](readme.md#yin).
This is a check of those assertions as printed there.
I did not compare the publisher's pagination or check the subsequent applications in the paper.

Take the graph to be a line.
For the chosen positive integer \(\delta\), put \(a,b,b'\) in order at distances \(10\delta\) from each successive vertex in this triple.
In particular \(d(a,b')=20\delta\).
The products in part (vi) are
\[
           (a|b')_b=0,\qquad (a|b)_{b'}=10\delta .
\]
By (iii) the probability \(\bar f(b,a)\) is concentrated at \(a\).
By (ii) the support of \(\bar f(b',a)\) is within \(8\delta\) of \(b\), since the indicated geodesic starts at \(b'\).
The supports are disjoint, so (i) gives distance two in \(\ell^1\).
Part (vi) would bound it by \(2\lambda'\) with \(\lambda'<1\).

Thus the four conditions cannot all hold on this graph.
The short-distance rule is explicitly mentioned as a modification in part (b) of the proof.
[MY02, Proposition 2(3)](../../../literature/pdf/MY02.pdf#page=4) only requires support near \(a\) at short distances.
The example does not test the version with that weaker requirement or the case when both endpoint distances exceed \(10\delta\).
