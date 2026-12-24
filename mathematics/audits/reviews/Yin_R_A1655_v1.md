---
author: Yin
---

# Scalar Schur pivots and the logarithmic spectrum

## Finding

At 2026-12-24T15:02 UTC I independently checked the full statement and argument of [C1695 at its initial decision](../../claims/Yin_C_A1695_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I read the fixed submission and its mathematical prerequisites in isolation, without proposer discussions, defenses or prior findings on the submission.
The proof passes for every nonzero bounded positive input in the stated setting.

### Corners and scalar laws

Conjugation preserves the normalized law, and the coordinate algebra is free from the conjugated input by C1693.
The normalized trace on one coordinate is precisely the group trace.
With \(p=r/m,\ a=j/m,\ c=1/m\), the strict inequality \(a<p\) holds through \(j=d\).
C1694 gives the leading inverse for \(j>0\), support mass \(\min(1,r-j)\) and a pivot gap for \(j+1<r\).
At integer rank the last mass is one, with no gap required there.
For \(0<r\le1\) one has \(d=0\), and the only pivot uses no inverse.
The joint freeness follows from the separate pivot assertion in C1693.
For its dyadic rational choice of basis and a rational group ring input, all entries before elimination lie in the rational group ring of the extension.
The single inverse in the Schur formula acts on a strictly positive leading block, whose successive scalar pivots inherit its lower bound by the minimum formula in C1687.

Putting \(u=(j+v)/m\) in the real transform gives \(x_{s_j}(v)/x_H(u)=u(1-v)/((1-u)v)\), with \(0<u<p\) and \(0<v<1\).
Even a fractional last mass gives a nonempty open interval for recovery in C1694.

### Logarithmic integrals and coupling

At spectral value \(t>0\), the perturbed logarithm exceeds \(\log x\) with probability \(t/(t+x)\).
The normalized tail parameter for \(H\) is therefore \(w/m\) in summed trace, while each pivot uses \(v=w-j\).
Boundedness controls the positive parts of the original logarithms, and integrable mean-zero noise preserves their extended integrals.
The correction in (4) is integrable with integral \(-m h(r/m)+\sum_j h(\alpha_j)=h(\alpha)-m h(r/m)\).
This argument adds a finite correction even when both logarithmic integrals are minus infinity.

For the two threshold events of masses \(b,c\) in a space of mass \(a\), opposite end segments attain the lower bound \((b+c-a)_+\) on the intersection, including for atomic marginals.
Integrating in the threshold in both orders of the variables gives the claimed cost bound by nonnegative integration.
At \(s=z-1\ge0\) the cost dominates the indicator of error exceeding \(z\), and for \(z<1\) the mass bound suffices.
The two rearrangement errors and two logit terms thus give prefactor \(4er+4m<16m\) at exponent \(-z/4\).
Restriction preserves this absolute bound on each interval of mass \(\alpha_j\).
The negative part is Lipschitz, so the error has finite moments of every positive order also after taking negative parts.
The earlier pivots have bounded logarithms, leaving precisely the claimed equivalence with the last pivot.

### Inputs and scope

I verified the cited interfaces against the fixed arguments.
The initial dependency on C1694 and its proved decision below use the same statement and argument.
The logistic comparison with C1649 supplies no premise, and the threshold estimate is derived directly.
I found no missing proof input or unresolved source use in this submission.
This finding covers C1695 and the indicated uses of its prerequisites, without reassessing the entire prerequisite chain or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1695_v1.md#statement) | All pivot laws, freeness, recovery, logarithmic correction, coupling, moment equivalence and dyadic rationality. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1695_v1.md#argument) | Full argument including the trace conversion, endpoint cases, extended integrals, rearrangement and tail constants. |
| [Finding](#finding) | [C1687](../../claims/Yin_C_A1687_v1.md#decision-reviewed-block-pivots) | Scalar elimination and the inherited lower bound for a positive invertible leading block. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Simultaneous matrix and pivot freeness and the dyadic rational construction. |
| [Finding](#finding) | [C1694 as submitted](../../claims/Yin_C_A1694_v1.md#decision-initial) | Real transform, free Schur complement, bounded inverses, rank and recovery. |
| [Finding](#finding) | [C1694 as proved](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | The same fixed statement and proof at the invoked parameters. |
