---
author: Yin
---

# One three-transverse cyclic word family has a unique return

This fixed continuation treats one actual word family beyond the accepted two-transverse separation theorem.
It does not replace the remaining all-family return or genuine-adjoint coefficient questions.

## Statement

In the actual Gardam group with the seven-triangle presentation, the following equality has exactly one integer solution:
\[
       bc^na^2=c^iac^j\quad(n,i,j\in\mathbb Z)
       \quad\Longleftrightarrow\quad(n,i,j)=(0,-1,0).            \tag{1}
\]
The forward classification uses the actual projectively faithful model of C108 and the complete original-group normal forms of C105 v2.
It does not rely on treating a characteristic-two scalar linear relation as a complex group-ring relation.
The converse is the actual triangle relation \(ba=c^{-1}\), multiplied by \(a\).

## Argument

### Splitting and the target valuation constraints

Work over \(\mathbb F_{64}(x)\), with \(x^3=s\), \(\omega^2+\omega+1=0\), and \(d_i=1+\omega^ix\), \(i=0,1,2\).
Diagonalizing the splitting matrix of \(X\) as in the explicit calculation for C374 gives
\[
 Q=M(c)=\operatorname{diag}(d_0,d_1,d_2),\qquad
 L_\alpha=M(X+\alpha)
       =\operatorname{diag}(\omega^ix)+C_\alpha,
\]
where
\[
 (C_\alpha)_{ij}
       =\alpha+\alpha^4\omega^{i-j}+\alpha^2\omega^{2(i-j)}.
\]
This formula follows from the eigenvectors \((1,\omega^{-j},\omega^{-2j})^{\mathsf T}\) after the change of basis \(\operatorname{diag}(x^2,x,1)\) in the C108 splitting.
Here \(a\) has constant \(\alpha=\theta^4\), of trace zero, and \(b\) has constant \(\beta=\theta^3\), of trace one.
All their off-diagonal Fourier constants are nonzero: a zero constant would, by comparison on the basis \(1,\omega\) over \(\mathbb F_8\), force its parameter into \(\mathbb F_2\).

For \(n\ge0\), put
\[
                    M_n=L_\beta Q^nL_\alpha^2.
\]
A proposed equality in (1) gives
\[
       M_n=(1+s)^h Q^iL_\alpha Q^j,
                      \qquad3h+i+j=n+2.                         \tag{2}
\]
Indeed reduced norms of both sides force the scalar cube to be the indicated power of \(1+s\), and unique factorization in \(\mathbb F_2(s)\) makes the scalar precisely \((1+s)^h\), with integer \(h\).

At the zero place of \(d_k\), define three categories of off-diagonal entries: neither row nor column is \(k\); the row is \(k\); and the column is \(k\).
Their target valuations are respectively
\[
                       h,\quad \ell=h+i,\quad r=h+j.
\]
Since the target parameter \(\alpha\) has trace zero, its \((k,k)\) entry is a unit at this place before the cyclic multipliers.
The target diagonal valuation is therefore \(h+i+j=\ell+r-h\), without an additional zero factor.
When the matrix on the left is polynomial, all these valuations are nonnegative.
In particular (2) implies
\[
                    n+2=h+\ell+r.                              \tag{3}
\]

### Every positive exponent at least three is excluded

At the place \(d_k=0\), take \(z=d_k\), so
\[
                    d_i=1+\omega^{i-k}+\omega^{i-k}z.
\]
For \(n\ge3\), the \(k\)-th diagonal channel \(d_k^n=z^n\) vanishes modulo \(z^3\).
Each other channel has a nonzero constant of order three; its coefficients through order two depend only on \(n\bmod12\), using \((1+z)^4=1+z^4\) in characteristic two.
Multiplication by the fixed polynomial matrices \(L_\beta,L_\alpha^2\) preserves this finite dependence.
Thus twelve exact second-order jet cases cover all \(n\ge3\); no bound on unobserved higher coefficients is assumed.

The [separate native calculation](../computations/programs/Yin_J_A0005/cyclic_three_transverse_probe.py) gives the following exact category valuations in every one of the corresponding off-diagonal entries at all three places.
Each displayed valuation is witnessed by a nonzero coefficient at order at most two.

| \(n\bmod12\) | \((h,\ell,r)\) forced by the entries |
| --- | --- |
| \(0,6\) | \((2,0,0)\) |
| \(3,9\) | \((1,0,0)\) |
| \(1,4,7,10\) | \((0,1,1)\) |
| \(2,5,8,11\) | \((0,0,0)\) |

Their sum is at most two, contradicting (3) for \(n\ge3\).
There is no invisible valuation category left in these cases, so a higher-order Frobenius cancellation cannot evade this comparison.

### Negative exponents require a different normalization

Let \(n=-m\), \(m>0\).
Clear the central denominator before using polynomial-entry valuations:
\[
 \widetilde M_m=(1+s)^m L_\beta Q^{-m}L_\alpha^2
      =L_\beta\operatorname{diag}((d_1d_2)^m,(d_2d_0)^m,(d_0d_1)^m)
                  L_\alpha^2.
\]
If the group equality holds and \(H=h+m\), its normalized target and norm count are
\[
       \widetilde M_m=(1+s)^H Q^iL_\alpha Q^j,
                         \qquad 3H+i+j=2m+2.                  \tag{4}
\]
Thus the corresponding category valuations \((H,L,R)=(H,H+i,H+j)\) must satisfy
\[
                             H+L+R=2m+2.                       \tag{5}
\]
Using the positive-exponent norm count here would be incorrect.

For \(m\ge3\), these valuations can be read uniformly without assuming periodicity of any high-order vanishing.
At \(d_k=z\), the \(k\)-th diagonal channel of the cleared matrix is \((1+z+z^2)^m\), a unit, while both other channels vanish to order at least \(m\ge3\).
In \(L_\beta\), the \((k,k)\) entry is exactly \(z\) because \(\operatorname{Tr}(\beta)=1\); its off-diagonal entries are nonzero constants.
In \(L_\alpha^2\), the \((k,k)\) entry is \((1+z)^2\), a unit.
For \(j\ne k\) its \((k,j)\) entry is a nonzero constant times \(z\), exactly.
To check the last assertion, conjugation by the diagonalized \(X\) gives
\[
 (C_{\alpha^2})_{kj}=\omega^{k-j}(C_\alpha)_{kj}.
\]
Consequently
\[
 (L_\alpha^2)_{kj}
   =(C_\alpha)_{kj}\bigl((\omega^k+\omega^j)x+\omega^{k-j}\bigr)
   =\omega^{k-j}(C_\alpha)_{kj}z.
\]
The diagonal formula follows from \(\operatorname{Tr}(\alpha^2)=0\) and cancellation of the two diagonal cross terms in characteristic two.

The surviving diagonal channel in (4) therefore gives the exact category valuations
\[
                             (H,L,R)=(1,2,0).
\]
The two discarded channels have order at least three and cannot cancel any of these leading terms.
Their sum is three, contradicting (5) for every \(m\ge3\).
The native program separately retains four negative second-order jet representatives as a check; the argument above supplies the all-\(m\) justification.

### All remaining target exponents have a proved finite range

It remains to consider \(n=-2,-1,0,1,2\).
For \(n\ge0\), put \(K_n=n+2\) and use (2).
For \(n=-m<0\), put \(K_n=2m+2\) and use the cleared polynomial matrix in (4).
Writing \(h_0\) for the corresponding central exponent, all polynomial-entry and diagonal valuations give
\[
 0\le h_0\le\lfloor K_n/2\rfloor,\qquad
 -h_0\le i\le K_n-2h_0,\qquad
 j=K_n-3h_0-i.                                                  \tag{6}
\]
This is a finite exhaustive target list derived before the normal-form comparisons.
The native program compares every target in (6) with the actual left word using the unchanged normalizer of C105 v2.
The results are

| n | Left normal form | Matching \((i,j)\) |
| ---: | --- | --- |
| \(-2\) | `cEAC` | none |
| \(-1\) | `bdbC` | none |
| \(0\) | `dF` | \((-1,0)\) |
| \(1\) | `bcaa` | none |
| \(2\) | `bccaa` | none |

At \(n=0\), the target \(c^{-1}a\) also has normal form `dF`, in agreement with the required triangle-relation control.
The positive and negative all-exponent arguments and the exhaustive finite range (6) prove (1).
The program retains every finite target and its normal form, rather than only the successful match.

### Reproduction and effect on the Laurent investigation

The separate native program uses only the pure exact field helpers from the unchanged `cyclic_laurent_probe.py` and the unchanged complete normalizer `verify.py` in the same J5 group.
Its default run uses order-two jets, twelve positive and four negative residue representatives, the five finite exceptions above, and a 120-second cooperative time cap.
The development run completed in about 0.045 seconds and retained the unique solution \((0,-1,0)\).
Its finite arithmetic is not an independent mathematical or program review.

For this specific returning three-transverse family, only the coefficient of \(c^0\) in its internal Laurent factor contributes to \(CaC\), and that contribution lands at \(c^{-1}a\).
This resolves the stated concrete word pattern with its target coordinates.
The other products \(p c^n(qr)\), with signed transverse letters \(p,q,r\), the complete genuine-adjoint coefficient cancellations, and the \(E_4\) contribution remain to be handled.
The result does not make the displayed occurrence independent of other terms and does not imply normality of \(P(c)+W\).

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:40 |
| status | open |
| reason | The all-integer unique-return theorem, separate negative-exponent normalization, finite exceptional range and native certificate await independent whole-proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact classification of every integer triple satisfying b c^n a^2=c^i a c^j: only zero, minus one, zero. |
| argument | [Argument](#argument) | Whole actual splitting and norm count, positive periodic jets, all-negative leading-order proof, derived finite exception bounds, complete word comparisons and scope limits. |
| dependency | [Accepted cyclic separation and splitting](Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Exact splitting conventions, norm and local valuation interfaces only, without assuming the new three-transverse conclusion. |
| dependency | [Exact group word decision](Yin_C_A0105_v2.md#decision-exact-balls) | Actual group presentation and complete word equality/distinctness used for every finite exceptional target. |
| dependency | [Accepted skew triangle model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective group representation, center and constants, not a complex algebra representation. |

### Decision reviewed-unique-three-transverse-return

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:51 |
| status | proved |
| reason | Independent whole-proof and native review verifies both unbounded exponent directions, the exact finite target exhaustion and the unique integer solution for the stated three-transverse word family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact classification of every integer triple satisfying b c^n a^2=c^i a c^j: only zero, minus one, zero. |
| argument | [Argument](#argument) | Whole actual splitting and norm count, positive periodic jets, all-negative leading-order proof, derived finite exception bounds, complete word comparisons and scope limits. |
| dependency | [Accepted cyclic separation and splitting](Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Exact splitting conventions, norm and local valuation interfaces only, without assuming the new three-transverse conclusion. |
| dependency | [Exact group word decision](Yin_C_A0105_v2.md#decision-exact-balls) | Actual group presentation and complete word equality/distinctness used for every finite exceptional target. |
| dependency | [Accepted skew triangle model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective group representation, center and constants, not a complex algebra representation. |
| review | [Independent complete finding](../audits/reviews/Yin_R_A0290_v1.md#whole-finding) | Entire fixed statement and argument, exact declared dependencies and all actual mathematical, native where applicable, quantifier and scope limits recorded in this finding. |

## Current assessment

[Selected decision](#decision-reviewed-unique-three-transverse-return)
