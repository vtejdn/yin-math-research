---
author: Yin
---

# Injectivity on each component of a graphical presentation

<a id="gru15-u001"></a>
## Closed paths and the two small cancellation conditions

On 16 December 2026 UTC we checked the [arXiv v2 original](../../../literature/pdf/Gru15--arxiv-v2.pdf#page=3), Definitions 1.1–1.3, the implication preceding [Lemma 2.3 and the lemma itself](../../../literature/pdf/Gru15--arxiv-v2.pdf#page=7), and [Lemma 4.1 with its proof on pp. 25–26](../../../literature/pdf/Gru15--arxiv-v2.pdf#page=25).
The manuscript is the 24 July 2014 revision of arXiv:1210.0178, published in the 2015 volume.
It was first examined at the provisional local filename `Gru14--arxiv-v2.pdf` during the checks of C732.
The publication-year filename above refers to the same bytes, with SHA-256 `dfe8d24f33dd0809a4c6ca8618dad241db6d1b1ac10b45250cd6b6041c791565`.
Restoring that provisional basename in the two initial C732 texts gives the original review inputs.

For a possibly disconnected graph \(\Gamma\) over an alphabet \(S\), the presentation takes the quotient of the free group on \(S\) by the normal closure of the labels of all closed paths in all components.
Paths are read by right multiplication, with inverse letters when traversed backwards.
A piece admits two distinct label-preserving maps into this whole graph.
An essential piece requires two maps distinct even up to labelled graph automorphism.
Thus \(C(n)\) implies \(Gr(n)\).
For a reduced labelling the strict length bound \(C'(1/6)\) on pieces in simple circuits implies \(C(7)\) by Lemma 2.3, and hence \(Gr(6)\).

Lemma 4.1 gives injectivity of the labelled map from each connected component to the Cayley graph of the group of the full presentation, once one starting image is chosen.
The proof chooses a path between identified vertices with least filling area.
A face agreeing essentially with the boundary lift would decrease that area, so the resulting arcs must be pieces.
After suppressing degree-two vertices the diagram would violate the curvature bound in the paper.
We accept the embedding theorem as a published input at this scope and did not independently verify every earlier diagram result.

In [C732 v2](../../../claims/Yin_C_A0732_v2.md#separating-two-values-at-one-vertex) the split graph projects locally injectively to the unsplit one, and an oriented edge has only one lift.
A piece in a simple circuit has reduced label, so both label-preserving paths are immersed.
The binary colouring separates these paths even when they lie in different components.
The two split vertices whose images are compared lie in the same component by connectivity of both colours through an unsplit vertex.
No injection across different components or torsion-freeness of this label group is used in that argument.
