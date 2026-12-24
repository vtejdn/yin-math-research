---
author: Yin
---

# Uniform orbit counts for boxes with arbitrary abelian labels

If \(r\) elements of a torsion-free abelian group generate a box, at most \(O_r(R^{r-1}\log(2R))\) distinct points in one automorphism orbit can lie in it.
The action, labels and relations among the labels may all vary with the radius \(R\).
The estimate saves a full power up to a logarithm even for dependent labels.

I obtained the bound on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C1791 (1)](Yin_C_A1791_v1.md#statement) bounds the count linearly for a fixed action and lattice with a constant depending on those data.
Here a projection of one orbit reduces the uniform problem to counting powers on a short arithmetic progression in the complex plane.

## Statement

Let \(\alpha\) be an automorphism of a torsion-free abelian group \(H\), and let \(x_1,\ldots,x_r\in H\), \(r\ge1\).
For \(R\ge1\) set
\[
             B_R=\left\{\sum_{i=1}^r b_i x_i:
                               b_i\in\mathbb Z,\ |b_i|\le R\right\}.
\]
For every \(v\in H\),
\[
             \#\left(\{\alpha^j v:j\in\mathbb Z\}\cap B_R\right)
                    \le C(2\lfloor R\rfloor+1)^{r-1}\log(2R)          \tag{1}
\]
with an absolute constant \(C\).
Only distinct elements are counted.
The logarithm is needed when \(r=1\), and for each \(r\ge2\) the power \(r-1\) cannot be lowered.

## Argument

### Powers on a progression

Suppose \(0\ne\lambda\in\mathbb C\) is not a root of unity.
The number of powers \(\lambda^j\), \(j\in\mathbb Z\), on
\[
                    \{a+bd:b\in\mathbb Z,\ |b|\le R\},
                          \qquad a,d\in\mathbb C,\ d\ne0,
\]
is \(O(\log(2R))\) with an absolute constant.
To prove this take the exponents of all hits \(t_1<\cdots<t_q\) and corresponding distinct progression indices \(b_i\).
Assume \(q\ge4\).
For any three hits with exponents \(u<v<w\) there is a relation
\[
              A+B\lambda^{v-u}+D\lambda^{w-u}=0,\qquad A+B+D=0,      \tag{2}
\]
with nonzero integer coefficients of moduli at most \(2R\).
Indeed the coefficients are the cyclic differences of the three progression indices.

Write \(\Delta=\min_{1\le i\le q-2}(t_{i+2}-t_i)\).
In particular \(\lambda\) is algebraic, with primitive integral minimal polynomial \(p\) of degree at most \(\Delta\).
We may reverse the order and negate all times while replacing \(\lambda\) by its reciprocal.
This does not change \(\Delta\).
We will choose an orientation for which
\[
                         t_q-t_2\le C_0\Delta\log(2R).                 \tag{3}
\]

### When one end coefficient of the minimal polynomial is not a unit

Choose the orientation in which a prime \(l\) divides the leading coefficient of \(p\).
Use the absolute value \(|a|_l=l^{-\operatorname{ord}_l a}\) on nonzero rationals and \(|0|_l=0\).
For a nonzero polynomial \(\sum a_i T^i\) over \(\mathbb Q\), mark the largest index maximizing
\[
                                |a_i|_l l^{i/(2\Delta)}.
\]
The marks add under multiplication.
Indeed at the sum of the two marks just one product term attains the product of the two maximal weights.
All terms at larger indices have smaller weight.
The assertion follows from the ultrametric inequality, which is immediate from prime divisibility after clearing denominators.

The leading index of \(p\) is not marked, since its weight is at most \(l^{-1/2}\) and primitivity supplies a coefficient of weight at least one.
Thus no nonzero polynomial multiple of \(p\) over \(\mathbb Q\) has its leading index marked.
Apply this to the polynomial of (2) for \(u=t_1,v=t_2,w=t_q\).
Its top weight is at least \((2R)^{-1}l^{(w-u)/(2\Delta)}\) and one of the other weights is at least as large.
Both other weights are at most \(l^{(v-u)/(2\Delta)}\), proving (3).

### The algebraic unit case

Suppose now that both end coefficients of \(p\) have modulus one.
There is an absolute \(c>0\) and a conjugate \(\mu\) of \(\lambda\) with
\[
                          |\log|\mu||\ge c/\Delta .
\]
Indeed use (2) for a triple of span \(\Delta\).
Isolate the term with sign opposite the other two and divide through by its coefficient and power.
All conjugates satisfy
\[
                 a\mu^k+(1-a)\mu^h=1,\qquad
                   1/2\le a<1,\quad 0<|k|,|h|\le\Delta
\]
after ordering the remaining two terms.
If all conjugate logarithmic moduli were smaller in absolute value than \(c/\Delta\), then for every conjugate
\[
           a|\mu^k-1|^2+(1-a)|\mu^h-1|^2
                         =a|\mu^k|^2+(1-a)|\mu^h|^2-1\le e^{2c}-1 .
\]
Taking \(c=1/10\) would give \(|\mu^k-1|<1\) for all conjugates.
Their differences from one after taking the \(k\)-th power have nonzero integer product.
In fact no conjugate is a root of unity, and this product is an integral symmetric polynomial in the roots of a monic integral polynomial, using the reciprocal polynomial for \(k<0\).
This contradiction proves the assertion.

Orient to have \(|\mu|\ge e^{c/\Delta}\).
For the triple \(t_1,t_2,t_q\), (2) at this conjugate gives \(|\mu|^{t_q-t_2}\le4R\), proving (3).
Finally
\[
              (q-3)\Delta\le\sum_{i=2}^{q-2}(t_{i+2}-t_i)
                                     \le 2(t_q-t_2).
\]
This completes the count of powers in both cases.

### Projection of an orbit

Embed \(H\) in \(\mathbb Q\otimes H\) and suppose \(v\ne0\).
There is a rational-linear functional \(L\) with complex values and some nonzero \(\lambda\) such that \(L(\alpha^j v)=\lambda^j\) for all \(j\in\mathbb Z\).
Indeed, in case of linear independence of the iterates take \(\lambda=1\).
Otherwise take a nonzero annihilating polynomial of least degree on \(v\).
Its constant coefficient is nonzero by invertibility, so choose any complex root \(\lambda\).
Every Laurent polynomial relation is zero at \(\lambda\) by clearing negative powers and using polynomial division.
In either case extend the functional from the span of the iterates by a basis extension.

If there is a hit, some \(L(x_i)\) is nonzero.
Fix all the coefficients in the box except \(b_i\) for such an index.
The projected points form a progression with nonzero step.
If \(|\lambda|=1\) the corresponding line meets the unit circle at most twice, giving at most two values of \(b_i\), even if some projected iterates repeat.
If \(|\lambda|\ne1\) the power count just established gives at most \(C\log(2R)\) values of \(b_i\).
Each choice specifies one group element.
Summing gives (1), which also holds for \(v=0\).

### Examples

On \(\mathbb Z[1/2]\) take multiplication by two, \(v=x_1=1\).
The number of powers in the box is \(\lfloor\log_2 R\rfloor+1\).
For \(r\ge2\) take the free abelian group with basis \(a,b\) and \(\alpha(a)=a+b,\ \alpha(b)=b\).
For integral \(R\ge2\) take \(v=x_1=a\) and \(x_i=R^{i-2}b\) for \(2\le i\le r\).
Every \(a+jb\) with \(0\le j<R^{r-1}\) lies in the box by the base \(R\) expansion.

## Current assessment

[Selected decision](#decision-reviewed-uniform-orbits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:37 |
| status | open |
| reason | The power count, uniformity of projection and examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform bound on distinct orbit points inside a box of arbitrary labels and examples forcing the power. |
| argument | [Argument](#argument) | Project the orbit to powers on arithmetic progressions. A shortest triple of hits controls all the others through the minimal polynomial or one of its conjugates. |

### Decision reviewed-uniform-orbits

| Field | Value |
| --- | --- |
| date | 2026-12-24T23:40 |
| status | proved |
| reason | I accept the proof. A shortest triple gives a uniform spacing estimate in either arithmetic case, and the final count also covers repeated projections of an orbit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A uniform bound on distinct orbit points inside a box of arbitrary labels and examples forcing the power. |
| argument | [Argument](#argument) | Project the orbit to powers on arithmetic progressions. A shortest triple of hits controls all the others through the minimal polynomial or one of its conjugates. |
| review | [R1762](../audits/reviews/Yin_R_A1762_v1.md#finding) | Independent inspection of the power estimate, projection, constants and both examples. |
