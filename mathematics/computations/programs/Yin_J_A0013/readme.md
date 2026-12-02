---
author: Yin
---

# Centralizer twists detecting mixed words in the congruence double

## Question and scope

This group supplies the sharp finite witness in [C376](../../../claims/Yin_C_A0376_v1.md#the-exact-fifth-degree-witness).
The first target is the nonidentity word \([[a_1,a_2],[a_1^2,a_2]]\) in the actual double \(\Gamma(3)*_{\langle I+3E_{12}\rangle}\Gamma(3)\).
It searches specified integral centralizer twists of finite symmetric-power representations and checks any successful certificate exactly.
A finite unsuccessful search is not a classification of all twists or all representations.

## Files

- [probe.py](probe.py) constructs a full rational basis of the centralizer of the symmetric-power edge matrix, samples the explicitly bounded integral combinations, filters modulo 101, and checks a successful word value over the rational numbers.
- [inputs/word_w1.json](inputs/word_w1.json) retains the selected degree-five twist, the reduced word, and the complete sparse word-minus-identity matrix.
- [verify.py](verify.py) reconstructs the selected symmetric-power matrices and twist directly from monomial substitutions, without importing the search program or rerunning a search.
  It evaluates both the nested group commutator and its reduced spelling over the integers and compares the entire matrix.

The selected twist is \(T=I+3U\), where \(U=z\partial_y\) on monomials of \(z\)-degree zero and \(U=0\) on the other monomials.
It has \(U^2=0\) and commutes with the edge matrix.
Thus \(T^{-1}=I-3U\), and the selected verification uses integers throughout.
The rational and modular computations are separate checks of this one ordinary characteristic-zero matrix identity; they make no characteristic-transfer assertion for group algebras.

## Reproduction

Use Python 3 with its standard library and assertions enabled.
From the repository root, verify the retained input independently of all ignored outputs:

    python -B mathematics/computations/programs/Yin_J_A0013/verify.py

The replaceable report is written to mathematics/computations/outputs/Yin_J_A0013/verification_standalone.json.
The verifier has a cooperative 120-second limit.
Its separate implementation is by the proof developer, not an independent mathematical review.

To repeat the successful bounded search:

    python -B mathematics/computations/programs/Yin_J_A0013/probe.py search --degrees 5 --seconds 120 --random 128

The output defaults to mathematics/computations/outputs/Yin_J_A0013/search.json.
The code derives that location from its actual containing J directory.
The trial order is the zero combination, each centralizer basis vector, each pair sum, and then 128 dense combinations with coefficients in \(\{-2,-1,0,1,2\}\), using seed 193374 plus the degree.
The search stops at its first exact certificate or at the cooperative time limit, which is at most 120 seconds.
The selected success is basis vector 10, with zero-based centralizer indices, so none of the degree-five pair or dense trials is needed for this result.

The earlier finite filters can be reproduced separately with --degrees 2 or --degrees 3 and the same remaining parameters.
They do not supply the all-parameter lower-degree exclusion, whose filtration proof belongs to the mathematical argument.
The explicit --output option permits separate replaceable reports when desired.

## Results and limits

On the basis ordered by decreasing \(x\)-exponent and then decreasing \(y\)-exponent, the degree-five representation has dimension 21.
The centralizer basis has dimension 91.
After twelve tested twists, including the zero combination, the selected word-minus-identity matrix has exactly the following nonzero entries, with zero-based indices:

| Row | Column | Entry | Input and output monomials |
| --- | --- | --- | --- |
| 0 | 16 | -459165024 | \(y^4z\mapsto x^5\) |
| 0 | 17 | 57395628 | \(y^3z^2\mapsto x^5\) |
| 0 | 18 | 12754584 | \(y^2z^3\mapsto x^5\) |

The full rational calculation and every entry's reduction modulo 101 agree.
The separate integer verifier checks the complete displayed matrix, both inverses, edge commutation and congruence to the identity modulo three.
The degree-two and degree-three filters tested 234 and 594 twists respectively; all those modular word values were the identity and no trial was skipped for a singular twist modulo 101.
No degree-four filter was run: the subsequent complete filtration argument excludes every twist in degrees at most four.
No degree above five was run.

The centralizer construction uses the chains for \(N=x\partial_y\) at fixed \(z\)-degree.
For source and target chain lengths \(s,t\), sending the factorial-scaled source top vector to target positions \(0\le q<\min(s,t)\) and commuting with \(N\) gives all \(\min(s,t)\) homomorphisms.
Converting to the integral monomial basis and dividing each map's common factor gives the primitive integral matrices used by the search.
The number of basis vectors is \(\sum_{j=1}^{k+1}j^2\).
Their span is the full rational centralizer, but the executed coefficient samples are finite; no universal conclusion follows from their unsuccessful values alone.

The [accepted argument separating all free-subgroup words](../../../claims/Yin_C_A0376_v1.md#statement) uses a direct coefficient argument and diagonal twists, not this finite search.
Neither conclusion proves faithfulness of one representation of the double or separates all of its mixed words.

The [independent complete review](../../../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness) checks the general proof, complete native certificate and all 441 matrix positions, without rerunning the historical search.
