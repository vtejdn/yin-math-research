---
author: Yin
---

# Two-sided powers in measure and a one-sided obstruction on the unit circle

Uniform control of the singular tails of all powers in both directions characterizes similarity to a unitary in the affiliated algebra.
One may even average those tails.
On the other hand a boundedly invertible operator can have spectrum and Brown measure on the unit circle while its positive powers tend to zero in measure.

## Statement

### Two-sided tests

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, write \(\mathcal U=L^0(\mathcal M)\), and let \(N_a(s)=\tau(1_{(s,\infty)}(|a|))\).
For \(a\in\mathcal U^\times\) the following are equivalent.

1. \(S a S^{-1}\) is unitary for some \(S\in\mathcal U^\times\).
2. The family of all integer powers of \(a\) is bounded in measure.
3. The following averaged condition holds.
   \[
        \lim_{s\to\infty}\liminf_{m\to\infty}
                \frac1m\sum_{k=1}^m
                     \big(N_{a^k}(s)+N_{a^{-k}}(s)\big)=0 .          \tag{1}
   \]

For boundedly invertible \(a\) with \(\tau\log|a|=0\), uniform operator norm bounds on the positive powers imply these conditions.
For \(T\in\mathcal M\), an affiliated similarity to a bounded self-adjoint element exists exactly when (1) holds for \(a=\exp(iT)\).
These statements may be applied separately to finitely many commuting elements to obtain a common similarity to unitaries, or to bounded self-adjoint elements, respectively.

### One side

In a finite tracial von Neumann algebra there exists a boundedly invertible \(W\) with spectrum the unit circle, Brown law uniform on that circle and \(\tau\log|W|=0\), such that
\[
        W^n\longrightarrow0\quad\text{in measure},\qquad
        N_{W^{-n}}(s)\longrightarrow1\qquad(s>0).                   \tag{2}
\]
In particular its positive powers are bounded in measure.
More precisely, for \(k=\lfloor\log_2 n\rfloor\) and some constant \(c>0\),
\[
        \tau\left(1_{(-\infty,-c n/k^3]}(\log|W^n|)\right)
                                     \longrightarrow1 .             \tag{3}
\]
This holds as \(n\to\infty\) through all integers.
Both \(|W^n|^{1/n}\) and \(|W^{-n}|^{1/n}\) tend to \(I\) in operator norm.
For every \(u>0\),
\[
       \tau\log(I+u|W^n|^2)\longrightarrow\infty,\qquad
                n^{-1}\tau\log(I+u|W^n|^2)\longrightarrow0 .
\]
Thus the implication from tracial measure convergence of polynomials to scalar convergence for the Brown law can fail, using \(z^n\) at \(W\).
At \(W^{-1}\) even uniform convergence of scalar polynomials to zero on the spectrum can fail to give tracial measure convergence at the operator.

## Argument

### Recovering all powers

A cyclic group has a right invariant mean by taking any weak-star cluster point of the averages over powers \(1\) through \(m\), since a fixed translation changes only a bounded number of summands.
Thus 1 and 2 are equivalent by [C873](Yin_C_A0873_v1.md#two-criteria-for-a-group).
Clearly 2 implies 3.
For \(l\ge0\), \(m>l\) and \(1\le k\le m-l\) the [rank splitting estimate](Yin_C_A0868_v1.md#common-cutoffs-and-weights) gives
\[
          N_{a^l}(s^2)\le N_{a^{l+k}}(s)+N_{a^{-k}}(s).
\]
Average over \(k\) and bound by the sum in (1) times \(m/(m-l)\) with the normalization in (1).
The same bound for \(a^{-l}\) follows by exchanging the two signs.
Taking the lower limit in \(m\) first at fixed \(l\) gives the same bound for every integer power, proving 2.

Suppose \(\|a^k\|\le C\) for \(k\ge1\) with \(C\ge1\), \(a\) boundedly invertible and \(\tau\log|a|=0\).
Then \(\tau\log|a^k|=0\) for every \(k\) by the [traced congruence identity of C874 v2](Yin_C_A0874_v2.md#the-equality-test) applied successively to the positive squares.
Thus the negative logarithmic part has integral at most \(\log C\).
By polar decomposition \(N_{a^{-k}}(s)\le\log C/\log s\) for \(s>1\).
This gives 2.

If (1) holds for \(\exp(iT)\), then the entire real group \(\exp(itT)\) is bounded in measure by splitting \(t\) into an integer and a number in \([0,1]\).
The latter factors have norm at most \(\exp(\|T\|)\).
An abelian group has a right invariant mean since each finite subset lies in an image of \(\mathbb Z^r\) for some finite \(r\), where averages over expanding boxes give invariance in the limit.
More explicitly, for any finite list of translations take the corresponding generators, push the box averages to their generated subgroup and take a weak-star cluster point.
The resulting mean on the whole group is invariant under that list.
Compactness and the finite intersection property give simultaneous invariance.
By C873 one \(S\) makes the whole real group unitary.
In measure the derivative at zero of the conjugate is \(i S T S^{-1}\) by the original norm derivative and continuity of multiplication.
Differentiating the adjoint equality with the negative-time element makes \(S T S^{-1}\) self-adjoint.
It is bounded by [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded).
Conversely an affiliated similarity to a bounded self-adjoint element transports each exponential by its convergent power series and continuity in measure, proving necessity.
For finite commuting families the combined abelian group is bounded in measure because each element is the product of at most one element of each individual group.
C873 gives the same conclusions simultaneously.

### An increasing sequence of periods

Let \(\Omega\) be the space of compatible residues modulo \(2^j\), with the probability of independent fair binary digits, and let \(R\) add one.
Each residue modulo \(2^j\) is uniform, and \(R\) preserves the probability by testing cylinder sets.
For \(j\ge8\) let \(B_j\) consist of the first \(\lfloor2^j/j^2\rfloor\) consecutive residues starting at zero modulo \(2^j\).
Its probability \(b_j\) lies between \(1/(2j^2)\) and \(1/j^2\).
Define
\[
           h_j=j^{-4}(1_{B_j}/b_j-1),\qquad
           h=\sum_{j\ge8}h_j,\qquad
           H_n=\sum_{l=0}^{n-1}h\circ R^l .
\]
The series is uniformly convergent by the bounds on \(b_j\) and \(h\) has mean zero.
Each \(h_j\) sums to zero over a full period.
In any remaining partial period the positive and negative contributions separately have magnitude at most \(2^j j^{-4}\), so
\[
       \left\|\sum_{l=0}^{n-1}h_j\circ R^l\right\|_\infty
                                      \le 2^j j^{-4}.                \tag{4}
\]
Applying (4) first to a fixed finite sum and then using the uniform tail of the series gives \(\|H_n\|_\infty/n\to0\).

Now take \(k=\lfloor\log_2 n\rfloor\) large and \(J=k+\lfloor(\log_2 k)/2\rfloor\).
The probability of meeting any \(B_j\) with \(j>J\) during the first \(n\) iterates is at most
\[
                  \sum_{j>J}(b_j+n 2^{-j})
                                  =O(J^{-1}+n 2^{-J})=o(1).
\]
This uses the consecutive residues, since translating the interval by each of \(0,-1,\ldots,1-n\) adds at most \(n-1\) residues in total.
Off this event the contribution from all \(j>J\) equals
\(-n\sum_{j>J}j^{-4}\le -n/(3(J+1)^3)\).
By (4) the earlier terms contribute at most \(O(2^J/J^4)=O(n/k^{7/2})\) in absolute value, splitting the sum at \(J/2\) and using geometric summation.
As \(J/k\to1\), this proves \(H_n\le-c n/k^3\) with probability tending to one for any fixed \(0<c<1/3\).

### The weighted shift

Take the tracial crossed product generated by \(L^\infty(\Omega)\) and a unitary \(U\) with \(U^{-1}f U=f\circ R\).
Concretely the algebraic sums of \(U^m f_m\) have trace \(\int f_0\).
Invariance under \(R\) gives cyclicity and the squared Hilbert norm \(\sum_m\|f_m\|_2^2\).
Both left and right multiplications by \(U\) and by each bounded function are bounded on the completion.
The mutual commutation and cyclicity of the right action give a faithful normal trace on the left von Neumann closure as in [C844](Yin_C_A0844_v1.md#which-germs-occur).
Multiplying the degree \(m\) summand by \(\zeta^m\), \(|\zeta|=1\), implements a trace-preserving automorphism sending \(U\) to \(\zeta U\).

Put \(W=U e^h\).
It is boundedly invertible and \(W^n=U^n e^{H_n}\) by the covariance rule.
This proves (3), \(\tau\log|W^n|=0\) and (2), using the reciprocal singular law for the inverse.
The uniform sublinear estimate on \(H_n\) proves both norm limits of the roots, using unitary conjugation for the inverse.
Thus \(W\) and \(W^{-1}\) both have spectral radius one and their spectra lie on the unit circle.
The rotation action gives the full unit circle by nonemptiness and makes the Brown laws rotation invariant.
Since Brown support is contained in the spectrum by [CDSZ20, Proposition 8.6](../audits/literature/CDSZ20/Yin_U001.md#cdsz20-u001), both laws are uniform on the circle.

The integral of \(H_n^+\) equals that of \(H_n^-\), which diverges by (3).
The function \(\log(1+u e^{2x})\) differs from \(2x^+\) by a bounded amount at fixed \(u>0\).
This proves divergence and the sublinear bound for the regularized logarithm.
Finally \(z^n\) has constant modulus one on the circle, while \(W^n\to0\) in measure.
In the opposite direction take
\(p_n(z)=\exp(-c n/(2k^3))z^n\) for \(n\ge2\).
It tends uniformly to zero on the circle, but by (3) the singular tail of \(p_n(W^{-1})\) above any fixed positive threshold tends to one.

## Current assessment

[Selected decision](#decision-reviewed-two-sided-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:32 |
| status | open |
| reason | Check the two-sided averaged criterion and the full sequence obstruction for a boundedly invertible operator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic and exponential groups in measure, simultaneous commuting families, and one weighted shift with circle spectrum and opposite singular limits. |
| argument | [Argument](#argument) | Translation of averages, the invariant mean, a sequence of nested periods, trace and spectral laws of the shift and logarithmic growth. |
| dependency | [C873](Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Groups with an invariant mean and bounded singular tails. |
| dependency | [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Product estimates for tails and convergence in measure. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#the-equality-test) | Logarithmic identity for boundedly invertible congruences. |
| dependency | [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) | Boundedness of the self-adjoint image. |
| dependency | [C844](Yin_C_A0844_v1.md#which-germs-occur) | Separation by the right action in the tracial construction. |
| dependency | [CDSZ20 U001](../audits/literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Brown support in the spectrum for a single bounded element. |

### Decision reviewed-two-sided-powers

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:36 |
| status | proved |
| reason | One lower limit of averaged two-sided tails controls every power. In the example the earlier periods have bounded total remainder while the later positive intervals are missed with probability tending to one. The resulting sublinear logarithms give opposite tail limits and norm convergence of both roots. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cyclic and exponential groups in measure, simultaneous commuting families, and one weighted shift with circle spectrum and opposite singular limits. |
| argument | [Argument](#argument) | Translation of averages, the invariant mean, a sequence of nested periods, trace and spectral laws of the shift and logarithmic growth. |
| dependency | [C873](Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Groups with an invariant mean and bounded singular tails. |
| dependency | [C868](Yin_C_A0868_v1.md#common-cutoffs-and-weights) | Product estimates for tails and convergence in measure. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#the-equality-test) | Logarithmic identity for boundedly invertible congruences. |
| dependency | [C870](Yin_C_A0870_v1.md#an-affiliated-normal-image-of-a-bounded-element-is-bounded) | Boundedness of the self-adjoint image. |
| dependency | [C844](Yin_C_A0844_v1.md#which-germs-occur) | Separation by the right action in the tracial construction. |
| dependency | [CDSZ20 U001](../audits/literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Brown support in the spectrum for a single bounded element. |
| support | [Bar17](../literature/pdf/Bar17.pdf#page=44) | Proposition 6.9 for abelian amenability, proved here by finite box averages. |
| review | [R839](../audits/reviews/Yin_R_A0839_v1.md#finding) | Independent check of the averaged criterion, both commuting cases, the odometer estimate for every length, the two full spectra and Brown laws, and the logarithmic and polynomial consequences. |
