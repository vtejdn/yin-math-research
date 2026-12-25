---
author: Yin
---

# Integral coefficient tests at a common power require no word hypothesis

For integral coefficients, positivity at the roots forces the analytic contraction in the common power argument to have one nonzero entry per column, in just one degree.
There is a finite test using only arithmetic and group equality.
The rank and determinant conclusions need neither an order nor a quotient separating words.
They apply even when the common power is given without either of its original roots in the group.

I obtained the classification on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [the coefficient test in C1870](Yin_C_A1870_v1.md#the-coefficient-test) with [the signed permutations of C1873](Yin_C_A1873_v1.md#statement).

## Statement

Let \(\Gamma\) be a discrete group.
Use signed permutation matrices over \(\Gamma\), the summed matrix trace \(\mathrm t\), and the logarithmic integral \(\mathcal P\) omitting zero as in [C1873](Yin_C_A1873_v1.md#statement).
Let \(Z\) be such a matrix of size \(k\) with all nonzero powers of trace zero.
For an integer \(p\ge1\) take
\[
 P(w)=I+\sum_{j=1}^{p-1} P_j w^j,\qquad P_j\in M_k(\mathbb Z\Gamma),
             \qquad [P_j,Z]=0,\qquad P_{p-j}=Z P_j^* .
\]
Let \(R\) be a unitary \(p\)-th root of \(Z\) given by Borel functional calculus.
Use the following test in the finite von Neumann algebra of the regular representation.
\[
                       P(\omega R^{-1})\ge0\qquad(\omega^p=1).       \tag{1}
\]
It is equivalent to the following finite test, independently of the chosen Borel root.

1. Compute the formal series \(I-(I-Zw^p)P(w)^{-1}\) through degree \(p\), by the constant term \(P(0)=I\).
   Denote its truncation by \(S(w)\).
2. Require exactly one nonzero entry per row and column of \(S(w)\), each of the form \(\pm g w^d\), \(g\in\Gamma,\ 1\le d\le p\).
3. Require the exact polynomial identity
\[
                        (I-S(w))P(w)=I-Z w^p .                     \tag{2}
\]

When these conditions hold, \(U=S(1)\) is a signed permutation matrix commuting with \(Z\), and has all nonzero powers of trace zero.
On every coordinate cycle of its underlying permutation there is an integer \(1\le r\le p\) such that
\[
         Z=U^r,\qquad P(1)=I+U+\cdots+U^{r-1}                       \tag{3}
\]
on the cycle.

Take a second such polynomial \(Q\) with exponent \(q\ge1\) and the same \(Z\), satisfying its test, with resulting signed permutation \(V\).
For \(T=P(1)-Q(1)\),
\[
             k^{-1}\mathrm t1_{(0,h]}(|T|)\le4\sqrt h
                     \quad(h\ge0),\qquad
             \mathcal P(T)\ge -k(2+2\log 4).                        \tag{4}
\]
The kernel projection has entries in the division closure of \(\mathbb C\Gamma\).
If \(\Gamma\) is torsion-free then
\[
           \mathcal P(T)\ge0,\qquad
           \dim_\Gamma\ker T=\#\{\text{cycles of }V U^*
                                          \text{ with return }+1\}. \tag{5}
\]
The complete Gram formula and kernel description of [C1873 (2)](Yin_C_A1873_v1.md#statement) apply.

In particular, use the two polynomial hypotheses of [C1870](Yin_C_A1870_v1.md#statement) with signed permutation arguments \(A,Y\) and integral group-ring matrix coefficients that commute with their respective arguments.
It suffices that \(A^p=Y^q=Z\) with the trace condition on \(Z\), and that the original two polynomials are positive semidefinite on the respective scalar roots of unity.
The conclusions (4) and (5) at their indicated group scopes hold for the difference of the original evaluations at \(A,Y\).
The exponent \(1/2\) in (4) is sharp.

## Argument

### Positive roots force a single term

Put \(\widehat P(w)=P(w R^{-1})\).
The adjoint symmetry required in [C1870](Yin_C_A1870_v1.md#the-coefficient-test) holds since \(R\) commutes with the coefficients and \(R^p=Z\).
Under (1) the function
\[
             \widehat S(w)=I-(1-w^p)\widehat P(w)^{-1}
\]
is an analytic contraction on the open unit disk with \(\widehat S(0)=0\), by the positive weight proof there.
This argument uses only the bounded coefficient algebra.
Write \(H_j\) for the degree \(j\) coefficient of the untruncated formal series of step 1.
Each \(H_j\) lies in \(M_k(\mathbb Z\Gamma)\) and commutes with \(Z\).
The Taylor coefficient of \(\widehat S\) at degree \(j\) is \(H_j R^{-j}\).
Integrate both contraction inequalities on the circle of radius \(0<s<1\), using norm convergence of the Taylor expansion and commutation of \(H_j\) with \(R\).
This gives
\[
       \sum_{j\ge1}s^{2j} H_j^* H_j\le I,\qquad
       \sum_{j\ge1}s^{2j} H_j H_j^*\le I.
\]
At a single coordinate and the identity group vector, letting \(s\uparrow1\) bounds the sum of squares of all integer coefficients over the whole column, across all \(j\), by one.
The second inequality gives the same for rows.
Thus at most one signed group element occurs in each row or column of the entire series.

Let \(\mathcal S\) denote that series.
The formal identity
\[
             \sum_{n\ge0}\mathcal S(w)^n=P(w)(I-Zw^p)^{-1}
\]
shows that the degree \(p\) coefficient of the sum is \(Z\), since \(P\) has degree less than \(p\).
Every term of \(\mathcal S\) has positive degree.
Thus in every column a first step must occur at some degree at most \(p\), giving exactly one signed label there.
With \(k\) rows this also fills each row once.
Therefore \(\mathcal S=S\) and its defining identity gives (2).

Conversely, steps 2 and 3 give \(\|\widehat S(w)\|\le |w|\) on the open disk with \(\widehat S(w)=S(wR^{-1})\).
Indeed the coefficient matrices of \(S\) have disjoint initial coordinate projections and disjoint final coordinate projections and commute with \(R\), so
\(\widehat S(w)^*\widehat S(w)=\sum |w|^{2j}H_j^*H_j\).
Substitution in (2) gives
\[
              \widehat P(w)/(1-w^p)=(I-\widehat S(w))^{-1}.
\]
Its real part is at least \(I/2\), by congruence with \(I-\widehat S(w)\) and contractivity.
Taking \(w=s\omega\), \(\omega^p=1\), multiplying by \(1-s^p\) and letting \(s\uparrow1\) gives (1), since \(\widehat P(\omega)\) is selfadjoint.
This works for any Borel root.

### Following a column

For the permutation \(\sigma\) of \(U\), let \(d_i\) be the degree assigned to column \(i\) of \(S(w)\).
Starting at \(i\), the nonzero term of the \(i\)-th column in \(S(w)^n\) has degree
\[
                      d_i+d_{\sigma i}+\cdots+d_{\sigma^{n-1} i},
\]
strictly increasing in \(n\), and its coefficient is the \(i\)-th column of \(U^n\).
The degree \(p\) identity above forces a unique length \(r_i\) at which this degree is \(p\).
At that length \(U^{r_i}\) and \(Z\) agree on the column.
If \(\pi\) is the permutation of \(Z\), then \(\sigma^{r_i}i=\pi i\).
Because \(S(w)\) commutes with \(Z\), \(d_{\pi i}=d_i\).
Starting instead at \(\sigma i\), the same length therefore reaches the same total degree.
Thus \(r_i\) is constant on each cycle, and \(Z\) preserves the cycle.
The terms before degree \(p\) in the formal sum give exactly \(P(w)\), so (3) follows on setting \(w=1\).
Every basis orbit of \(Z\), ignoring signs, is infinite by the [cycle calculation of C1873](Yin_C_A1873_v1.md#cycles-and-positive-small-singular-values).
By (3) this is also true for \(U\), giving its Haar law.

### Two polynomials

Equation (2) at one and commutation with \(Z\) give the identity
\[
           T=(I-Z)\big((I-U)^{-1}-(I-V)^{-1}\big)
\]
in the affiliated algebra.
Thus the distribution bound, projection and torsion-free assertions follow from [C1873](Yin_C_A1873_v1.md#statement).
For the lower bound in (4) integrate \(\min(1,4e^{-t/2})\) over \(t\ge0\), which costs \(2\log 4+2\) per coordinate.

Finally, for the asserted specialization, let \(P_0(w)\) be the original polynomial of exponent \(p\) evaluated at \(A\).
Use \(P(w)=P_0(wA)\).
Its coefficients are integral and have the displayed adjoint symmetry with \(Z\) by commutation with \(A\) and \(A^p=Z\).
At \(\omega R^{-1}\) its value is \(P_0(\omega A R^{-1})\).
The unitary \(A R^{-1}\) has \(p\)-th power identity, and its spectral projections commute with every coefficient of \(P_0\).
On each projection the evaluation is therefore positive by the original scalar root test.
The other polynomial works identically.
The [cyclic double zero of C1870](Yin_C_A1870_v1.md#difference-and-distribution) gives sharpness, since it is an integral example with zero kernel.

## Current assessment

[Selected decision](#decision-reviewed-integral-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:28 |
| status | open |
| reason | The converse without a quotient, the cycle classification and the applications of the signed permutation formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification by finite group-ring arithmetic, cycle lengths, a uniform punctured tail, rational kernel projections, and the torsion-free sign and rank formulas. |
| argument | [Argument](#argument) | Taylor coefficients under a root correction, integral contraction inequalities, and the degree of a path on each cycle. |
| dependency | [C1870](Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) | Coefficient test in a bounded operator algebra and the sharpness example. |
| dependency | [C1873](Yin_C_A1873_v1.md#decision-initial) | Signed permutation cycle laws, distribution, rationality and determinant statements. |

### Decision reviewed-integral-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:30 |
| status | proved |
| reason | I accept the finite test and the consequences for integral coefficients after checking the inverse series, every coordinate cycle and the independently established signed permutation result against the inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification by finite group-ring arithmetic, cycle lengths, a uniform punctured tail, rational kernel projections, and the torsion-free sign and rank formulas. |
| argument | [Argument](#argument) | Taylor coefficients under a root correction, integral contraction inequalities, and the degree of a path on each cycle. |
| dependency | [C1870](Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) | Coefficient test in a bounded operator algebra and the sharpness example. |
| dependency | [C1873](Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) | Signed permutation cycle laws, distribution, rationality and determinant statements. |
| review | [R1837](../audits/reviews/Yin_R_A1837_v1.md#finding) | Independent inspection of the full statement and proof, including both directions of the test without grading. |
