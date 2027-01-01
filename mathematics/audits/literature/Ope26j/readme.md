# Arithmetic tensor geometry

## Unaudited discovery overview

The [OpenAI preprint of 9 December 2026](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) at commit `a2bbc6fd` is the edition used here.
The release directory uses 11 December and the title page uses 9 December.
The [local PDF](../../../literature/pdf/Ope26j.pdf#page=1) and its [searchable contents](../../../literature/contents/Ope26j.md) use the same page numbers at the inspected passages.

I read the opening planar comparison through [Theorem 1.1 and (1.1)](../../../literature/pdf/Ope26j.pdf#page=2) on pp. 2–3.
The target is a product of shared indices.
The bound separates a dyadic denominator, divisibility by a high power of two in one additive error, and a small Frobenius norm in the other.
The two relative losses must sum to less than one.
The introduction connects the common values on products of diagonals to modular comparison and compression of wires.

## Yin

A group convolution would require a representation by the stipulated shared indices, with the errors measured in the same format.

I also inspected the determinant tensor at the start of [Appendix B, p. 97](../../../literature/pdf/Ope26j.pdf#page=97).
With one color, each input contributes a membership bit, and the coefficient at the selected set is its ordered determinant.
[C2874 (1)](../../../claims/Yin_C_A2874_v1.md#price-of-a-copied-index) groups and copies that index before applying the archimedean formula.
This uses the construction before fixing multiplicities and does not invoke the scored limit of Theorem B.1.

For [C2881](../../../claims/Yin_C_A2881_v1.md#consequences-for-real-costs) I read [Theorem B.1 on p. 97](../../../literature/pdf/Ope26j.pdf#page=97).
The expression on the right of (B.1) depends only on the indexed bases when the scores and placements agree.
This comparison uses neither the proof of the limit nor its error estimate.
