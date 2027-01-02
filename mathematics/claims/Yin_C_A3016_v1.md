---
author: Yin
---

# Exact recovery below the critical length with a bounded normalization

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested on 2 January 2027 UTC the length range where [C3015](Yin_C_A3015_v1.md#the-scale-at-every-length) gives a bounded observation.
One integer at each length still determines all the singular moments of the prepared input.
The normalization can make the effect of every moment beyond a moving threshold exponentially small.

## Statement

### A single fixed matrix

Keep the notation and hypotheses of C3015, in particular \(h=k+1\), \(D=X_B X_B^*\) and the permitted integer \(m\).
Use \(M_{N,q}(B;m)\) and \(R_{N,q}\) there.
For \(p\ge1\) set
\[
                        b_p=M_{p,p+1}(B;m),\qquad b_0=h .
\]
This choice has \(N=q-1\), strictly below the critical length \(\mu(q-1)\) since \(\mu=m/(h^2(h+1))>1\).
The following hold.

* All \(b_p\) are the same fixed entry, at the group identity, of successive odd powers \(Q^{2p+1}\) of one integral matrix \(Q\) of size \(h^2+6\) over \(J\times\mathbb Z\).
  The matrix and an upper bound for its absolute coefficient sum are constructible from the template, with a bound depending only on \(k,b,m\), independently of the central exponents.
* For every \(l\ge1\) the integers \(b_1,\ldots,b_l\) recover the summed moments \(\mathrm t D^{2j-1}\), \(1\le j\le l\), by a triangular integral calculation with diagonal signs.
  The whole sequence thus determines the regular spectral law of \(D\), including the mass at zero.
  Both original logarithmic lower bounds can be tested on these sequences using the transformations of C3013.
* At every finite-dimensional group representation over any field, the matrix \(Q\) evaluates identically to the matrix constructed from \(B=0\) in the same group with the same parameters.

### Precision below the critical length

Suppose two inputs with the same \(k,b,m\) give the same first \(l\) integers, allowing \(l=0\).
For \(0<\epsilon<\mu\) one has
\[
     \sup_{\substack{q\ge2,\ N\ge0\\ N\le(\mu-\epsilon)(q-1)}}
              |R_{N,q}-R'_{N,q}|\ \le\ C \exp(-c l),                 \tag{1}
\]
with positive constants computable from \(h,m,\epsilon\) for rational \(\epsilon\).
All observations with \(N\le l\) agree exactly, even outside the range of (1).
One may specify each integer \(b_p\) by its valuations at all rational primes, since \(b_p>0\).

## Argument

### Triangular recovery

Put
\[
      U_j=\mathrm t\big(D(mI-D^2)^{j-1}\big),\quad
      F(t)=h+\sum_{j\ge1}U_j t^j,\quad
      K(t)=B_1(t)/(1-mt)
\]
with \(A,B_1\) as in [C3015 (2)](Yin_C_A3015_v1.md#a-single-positive-integer).
All coefficients are integers.
For \(p\ge1\),
\[
                     b_p=[t^p]\,A(t)^p K(t) F(t).
\]
Since \(A(0)=K(0)=1\), this gives \(U_p\) after subtraction of a known integer involving only \(h,m\) and the preceding \(U_j\).
Expanding the polynomial against \(D\) gives
\[
                U_p=\sum_{j=1}^p \binom{p-1}{j-1}
                           m^{p-j}(-1)^{j-1}\mathrm t D^{2j-1}.
\]
This gives the second triangular calculation and proves agreement at all \(N\le l\) by C3015 (2).

The pushforward by \(x\mapsto x^2\) of \(x\,d\mu_D(x)\) on \([0,\sqrt m]\) has all its moments specified.
These determine it by polynomial approximation on a compact interval.
Use the positive square root to pull it back, divide away from zero by \(x\) on intervals bounded away from zero and use total mass \(h\) to find the mass at zero.
This gives the asserted recovery.
The [one-column comparison in C3013](Yin_C_A3013_v1.md#a-single-central-variable) suffices to transfer the lower bounds and divergence.
Exact recovery of \(\mathcal P_G(B)\) without its bounded correction is not needed.

### Extracting the diagonal with one central shift

Let \(w\) generate the new central infinite cyclic group.
Use the group-ring series
\[
           F_0(t)=h+t\sum_{i=1}^{h} e_i^* D(I-t(mI-D^2))^{-1}e_i .
\]
Taking the identity coefficient in \(J\) gives \(F(t)\).
Over \(\mathbb Z[J\times\langle w\rangle]\) consider the formal series
\[
                  S(x)= F_0(xw)\,B_1(xw)\,
                           \frac1{1-mxw}\,\frac1{1-xw^{-1}A(xw)} .   \tag{2}
\]
Expanding the last factor as a geometric series gives a term with \(x^p w^{-p}\) for each \(p\ge0\), multiplied by \(A(xw)^p\).
For a constant \(w\)-coefficient exactly \(p\) additional powers of \(xw\) must occur.
Hence \([x^{2p}]\) at the group identity is \(b_p\), and every odd coefficient at the identity vanishes.

Here are explicit integral matrices realizing (2).
For each factor use the form
\[
                            d+x R(I-xE)^{-1}C
\]
with a scalar \(d\), a row \(R\), a square matrix \(E\) and a column \(C\).
All scalar entries may belong to the group ring.

1. For \(F_0(xw)\) use \(d=h\), \(h\) diagonal blocks \(E_i=w(mI-D^2)\), row blocks \(w e_i^*D\) and column blocks \(e_i\).
   The size is \(h^2\).
2. For \(B_1(xw)\) use size one with \(d=1,\ E=(m-h^2-1)w,\ R=(h-1)w,\ C=1\).
3. For the third factor use size one with \(d=1,\ E=R=mw,\ C=1\).
4. Write \(a=m-h^2-h,\ c=m-h^2\).
   The final factor equals
   \[
        \frac{1-cxw}{1-(cw+w^{-1})x+a x^2}.
   \]
   Take
   \[
        d=1,\quad E=\begin{pmatrix}cw+w^{-1}&-a\\1&0\end{pmatrix},
               \quad R=(w^{-1},-a),\qquad C=\binom10 .
   \]
   Indeed \((I-xE)^{-1}C\) is the column \((1,x)^{\mathsf T}\) divided by that denominator.

Multiply two such expressions in order by using
\[
       d=d_1d_2,\qquad
       R=(R_1,d_1R_2),\qquad
       E=\begin{pmatrix}E_1&C_1 R_2\\0&E_2\end{pmatrix},\qquad
       C=\binom{C_1 d_2}{C_2}.
\]
The two diagonal terms give the two single series contributions and the off-diagonal block gives their product by triangular inversion.
No commutation of group-ring entries is needed for this rule.
For the resulting data of size \(h^2+4\) take
\[
                   Q=\begin{pmatrix}0&R&d\\0&E&C\\0&0&0\end{pmatrix}.
\]
The entry in the first row and final column is \(d\) at power one and \(RE^{n-1}C\) at power \(n+1\) for \(n\ge1\).
This gives the required identity at every odd power.
All bounds on the sum of absolute coefficients follow algorithmically by counting each group letter with cost one and bounding each matrix sum and product by addition and multiplication of these costs.
The diagonal use of a central power has the same cost for every exponent.
Every representation in the question kills \(v\) by [C2964 (2)](Yin_C_A2964_v1.md#a-single-presentation), so the formula for \(Q\), including the use of \(X_B^*\) in \(D\), gives the same answer as for \(B=0\).
The argument uses no compatibility between such representations and adjoints, since both \(1-v\) and \(1-v^{-1}\) go to zero.

### How little the late moments affect a normalized observation

Recall the conditional variable \(J_0=N-S\) of [C3015 (5)](Yin_C_A3015_v1.md#an-exact-conditional-expectation), with \(S\) conditioned to be at most \(N\).
Its law depends only on the numerical parameters.
For all \(N\le(\mu-\epsilon)(q-1)\) there exist \(a>1\) and \(C_1<\infty\), computable at the indicated parameters, such that
\[
                        \Pr(J_0\ge j)\le C_1 a^{-j}\quad(j\ge0).
\]
Use the [coefficient ratio argument of C3015](Yin_C_A3015_v1.md#estimating-the-unused-length) with \(\mu/2\) in its last range replaced by \(\mu-\epsilon\).
Explicitly let \(\alpha=1-(h^2+h)/m,\ \beta=1-h^2/m\).
Choose rational \(a>1\) with
\[
        (\mu-\epsilon)(a-\alpha-\beta+\alpha\beta/a)<\beta-\alpha .
\]
This holds strictly at one, so such a choice exists.
For \(p=q-1\) the margin in the induction for the consecutive coefficients of \(((1-\alpha t)/(1-\beta t))^p\) up to \(N\) is at least
\[
     p\big(\beta-\alpha-(\mu-\epsilon)(a-\alpha-\beta+\alpha\beta/a)\big)-a .
\]
It is positive above a computable threshold.
Thus the probabilities for \(S\) increase by a factor at least \(a\) at each such step, by the same convolution argument.
Summing up to \(N-j\) and shifting by \(j\) gives the result.
Below that threshold \(N\) itself is bounded and one increases \(C_1\) accordingly.

By expanding the geometric sum \(f_{J_0}\) in C3015 (5),
\[
                R_{N,q}=h+\sum_{j=1}^N \Pr(J_0\ge j)\,m^{-j}U_j .
\]
The two inputs agree in the first \(l\) terms.
Each \(m^{-j}U_j\) belongs to \([0,h/\sqrt m]\) by \(0\le D\le\sqrt m I\).
Summing the geometric bound for the rest gives (1).
The recovery from prime valuations when used follows by unique factorization of positive integers.

## Current assessment

[Selected decision](#decision-reviewed-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the prepared law from a single sequence of positive integers, realization by an integral matrix of fixed size and the uniform precision estimate below the critical length. |
| argument | [Argument](#argument) | Two triangular systems, a central diagonal extraction with four explicit linear realizations and a uniform bound for the unused length by the recurrence of C3015. |
| dependency | [C3015](Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) | The exact coefficient series, the conditional residual and the recurrence for consecutive probabilities. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column inputs and determinant comparisons. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | All field representations of finite dimension kill the chosen infinite-order element. |

### Decision reviewed-recovery

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:53 |
| status | proved |
| reason | Both triangular systems have invertible integer diagonals. The new cyclic coordinate selects exactly that diagonal in the odd powers, and the coefficient recurrence controls all the remaining normalized terms in the stated range. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the prepared law from a single sequence of positive integers, realization by an integral matrix of fixed size and the uniform precision estimate below the critical length. |
| argument | [Argument](#argument) | Two triangular systems, a central diagonal extraction with four explicit linear realizations and a uniform bound for the unused length by the recurrence of C3015. |
| dependency | [C3015](Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) | The exact coefficient series, the conditional residual and the recurrence for consecutive probabilities. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column inputs and determinant comparisons. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | All field representations of finite dimension kill the chosen infinite-order element. |
| review | [R3010](../audits/reviews/Yin_R_A3010_v1.md#finding) | Independent review of recovery including the zero mass, the matrix construction, the field representations and the exponential estimate. |
