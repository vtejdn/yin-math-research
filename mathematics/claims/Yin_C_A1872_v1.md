---
author: Yin
---

# Retaining all returning letters and calculating the cost of the kernel

When the word test for two polynomials at a common power permits returns in a subgroup, the entire rank defect can come from the terms retained in that subgroup.
There is an exact formula for the logarithmic integral omitting the kernel.
Its correction is nonnegative and at most the kernel dimension times \(\log 2\).
The positive small singular values before and after the reduction have the same finite logarithmic moment orders, uniformly even when the polynomial degrees vary.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1870](Yin_C_A1870_v1.md#statement) and [the radial formula of C1865](Yin_C_A1865_v1.md#statement).

## Statement

Use [C1870](Yin_C_A1870_v1.md#statement) through (2), including the normalized trace, the positivity on roots of unity and the notation
\[
  Z=A^p=Y^q,\quad T=P(A)-Q(Y),\quad
  U=U(A),\quad V=V(Y),\quad W=V U^*,\qquad
  \mathcal S=\{y^j a^{-i}: i\in I_U,\ j\in I_V\}.
\]
Here \(I_U,I_V\) are the sets of Taylor indices before evaluation.
Let \(H\le\Lambda\) have trivial intersection with \(\langle z\rangle\).
Suppose any nonempty word with letters from \(\mathcal S\) whose product belongs to \(H\) uses only letters in \(H\).
Write \(E\) for the trace preserving expectation onto the matrix algebra over the group von Neumann algebra of the preimage of \(H\).
Set
\[
             B=E(W),\qquad e=1_{\{0\}}(|I-B|),\qquad
             J=I-U,\qquad C=eJJ^* e .
\]
For a bounded matrix \(X\) write \(\mathcal P(X)\) for its logarithmic integral on strictly positive singular values in the normalized trace, \(F_X(h)=\tau1_{[0,h]}(|X|)\) and \(F_X^+(h)=F_X(h)-F_X(0)\).
Then
\[
 \begin{split}
      E(W^n)&=B^n\quad(n\ge1),\qquad
      1_{\{0\}}(|I-W|)=e,\qquad F_T(0)=\tau e,\\
      \mathcal P(T)&=\mathcal P(I-B)+\tau_e\log C,\qquad
                     0\le\tau_e\log C\le(\tau e)\log 2 .             \tag{1}
 \end{split}
\]
The trace on the corner \(e\) is the restriction, with correction zero for the zero corner.
The logarithmic identity allows \(-\infty\).

Quantitatively for \(0<h\le1\),
\[
 \begin{split}
 F_{I-W}^+(h)&\le 4 F_{I-B}^+(2\sqrt h)+4\sqrt h,
   & F_{I-B}^+(h)&\le 2 F_{I-W}^+(2\sqrt h),\\
 F_T^+(h)&\le \sqrt h/2+F_{I-W}^+(4\sqrt h),
   & F_{I-W}^+(h)&\le h^{1/3}+ F_T^+(2h^{1/3}).                     \tag{2}
 \end{split}
\]
Consequently in any family satisfying the hypotheses, uniform boundedness of the moments of any fixed positive order of the negative logarithmic depths, omitting zero, is equivalent for \(T,I-W,I-B\).
The same holds for uniform integrability of each such power.

Here is one way to check the word hypothesis.
Suppose \(\langle a,y\rangle\) acts nontrivially by increasing bijections on a totally ordered set and \(d=\max I_U<\infty\), \(l=\min I_V\) satisfy \(pl\ge qd\).
There is a point whose stabilizer in \(\langle a,y\rangle\) works as \(H\).
When \(pl>qd\) one can take \(B=0\) with this choice.
When \(pl=qd\) one has either \(B=0\) or
\[
                        B= V_l Y^l (U_d A^d)^* ,                   \tag{3}
\]
where the subscripts denote Taylor coefficients.
In the latter case \(y^l a^{-d}\) acts trivially on the chosen orbit.

## Argument

### Expectation of the powers

The expectation \(E\) keeps precisely the coefficients over the indicated preimage.
Indeed compressing the regular representation to the subgroup gives this map, whose bounded output commutes with the right subgroup action.
This description gives positivity, contractivity, the bimodule property and trace preservation.
In trace square norm it is an orthogonal projection by the Fourier coefficients.
The homogeneous expansions in [C1870](Yin_C_A1870_v1.md#difference-and-distribution) at radius \(r<1\) converge absolutely in norm.
For \(W_r=V(rY)U(rA)^*\) they give \(E(W_r^n)=E(W_r)^n\) since precisely the products of retained terms are retained.
The factors are contractions converging in trace square norm to the indicated unitaries.
Thus the first identity in (1) follows by telescoping.

A contraction acts as the identity on its fixed subspace and reduces it, by equality in the norm inequality there.
The averages of its positive powers converge strongly to the fixed projection, since telescoping gives convergence to zero on the range of identity minus the contraction, dense in the orthogonal complement.
Thus \(W,B\) have fixed projections with equal trace, using the bounded averages and normality.
Since \(\tau(e(I-W)^*(I-W)e)=2\operatorname{Re}\tau(e(I-B)e)=0\), these projections coincide.
On the complement of \(e\) both contractions still have the same traces of powers.
They have vanishing positive logarithms of powers, so the trace series and radial limit in [C1865 (2)](Yin_C_A1865_v1.md#statement) give
\[
                    \mathcal P(I-W)=\mathcal P(I-B).
\]
Here normalize the complementary corner if nonzero, then multiply back by its trace.
[C1870 (2)](Yin_C_A1870_v1.md#statement) proves the asserted nullity for \(T\).

### The correction on the fixed space

Write \(D=I-Z\).
Both \(U\) and \(V\) have Haar distribution by their positive expansions with zero constant terms and the infinite orders of \(a,y\), using the same trace square limits.
In fact
\[
                  \tau(e U^n)=\tau(e Z^n)=0\qquad (n\ge1)
\]
since \(e\) belongs to the subgroup algebra of the preimage of \(H\), and no positive power of \(a\) belongs to \(H\), by taking \(p\)-th powers.
Thus the spectral measures of \(U,Z\) under \(X\mapsto\tau(eX)\) are Haar measures of mass \(\tau e\).
In particular
\[
               \tau(e\log|D|)=0,\quad
               \tau(e\log(JJ^*))=0,\quad
               \tau C=2\tau e.                                     \tag{4}
\]
Compression gives \(\tau_e\log C\ge\tau(e\log(JJ^*))\).
Indeed for a strictly positive invertible \(X\) one has \((eXe)^{-1}\le e X^{-1}e\) on the corner, by taking the supremum of \(2\operatorname{Re}\langle \xi,\eta\rangle-\langle X\eta,\eta\rangle\) first over corner vectors and then over all vectors \(\eta\) for fixed \(\xi\) in the corner.
Use this for the positive translates of \(X\) in the integral formula for the logarithm, obtained by integrating \((1+t)^{-1}-(x+t)^{-1}\) over \(t>0\).
Take \(X=JJ^*+\epsilon I\) and pass to decreasing limits.
Together with scalar Jensen in the corner and (4), this proves both bounds on the correction.

The following computation explains why precisely this compression occurs.
By [C1870 (5)](Yin_C_A1870_v1.md#difference-and-distribution),
\[
          T=L(I-W)R,\qquad L=J^{-1},\qquad R=U Q(Y).
\]
Here \(\ell(L)=\ell(R)=0\), by the Haar law and C1870.
All operators in this factorization commute with \(Z\), and so does \(e\) by the fixed projection identity.
Work on a cut \(|D|\ge s>0\), restricting the trace without renormalization and suppressing the cut.
Both \(L,R\) are boundedly invertible there, since \(J=D P(A)^{-1}\).
Also \(C\) is invertible on the cut in the corner of \(e\).
We have
\[
             L^*J^* e=e,\qquad R J^* e=-D e,                        \tag{5}
\]
using \(U^* e=V^* e\) and \(Q(Y)(I-V^*)=-D V^*\).
Let \(S\) be the polar unitary of \(J^*\) on the first input space \(e\), extended to a unitary on the cut, so \(S e=J^* e C^{-1/2}\).
Indeed if \(f\) projects onto \(J^* e\) applied to the space, the other part of the unitary can be taken from the polar decomposition of \((I-f)J^*(I-e)\), invertible between the complementary spaces by invertibility of \(J^*\).
With respect to \(e,I-e\), (5) makes \(S^* L\) lower triangular and \(R S\) upper triangular, with first diagonal blocks \(C^{-1/2}\) and \(-D e C^{-1/2}\), respectively.
The matrix \(S^* T S\) is zero on the first block and on the second it is the product of the other diagonal blocks around the restriction of \(I-W\).
Using [triangular determinants and multiplicativity](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) therefore gives, on this cut,
\[
  \mathcal P(T)=\mathcal P(I-W)+\ell(L)+\ell(R)
                          +\tau_e\log C-\tau(e\log |D|).
\]
Here the full logarithms of \(L,R\) are their values on the cut, which need not vanish separately there.
Zero corners have zero contribution.
The cuts exhaust the identity, the correction terms are integrable by (4) and the bounds already proved, and \(L,R\) and their inverses have integrable positive logarithms.
For the two omitted integrals the positive parts are bounded and the negative parts increase in integral as the cuts expand.
Passing to the limit proves (1).

### Quantitative comparisons

For the first line of (2) work on \(I-e\) with the restricted trace, still writing \(W,B,I\).
For \(r=1-h\) the real part of \((I-rW)^{-1}\) is positive and is at least \(1/(2h)\) on \(|I-W|\le h\), by the scalar formula for a unitary.
The trace of the resolvent equals that of \((I-rB)^{-1}\) by power expansion.
The latter inverse has norm at most \(1/h\), and its singular mass above \(1/\sqrt h\) is at most \(F_{I-B}^+(2\sqrt h)\) in the original notation.
Indeed subtraction of \(hB\) changes singular values by at most \(h\) and inversion reciprocates them.
Bounding the trace by the trace norm gives the first inequality, even with coefficients two.
For the second, let \(p_0\) be the spectral projection of \(|I-B|\) up to \(h\) in this corner.
The bimodule property gives
\[
        \tau(p_0 |I-W|^2)=2\operatorname{Re}\tau(p_0(I-B))
                         \le 2h\,\tau p_0 .
\]
Thus at most half the trace of \(p_0\) can be on \(|I-W|>2\sqrt h\), proving the bound.

For the third comparison use [C1870 (2)](Yin_C_A1870_v1.md#statement) with \(s=\sqrt h\), subtracting the equal nullities.
For the last use \(T=L(I-W)R\), where \(L=J^{-1}\) and \(R=U D (I-V)^{-1}\).
By the two Haar laws, cutting these factors at singular thresholds \(1/s\) and \(2/s\), respectively, costs total rank at most \(s\).
The product after cutting has singular values at most \(2/s^2\) times those of \(I-W\), and differs from \(T\) by rank at most \(s\), by the [singular comparisons of C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values).
Set \(s=h^{1/3}\) and subtract equal nullities again to finish (2).
At \(h=e^{-t}\), each comparison is an exponentially decreasing error plus a constant times a tail at a positive linear rescaling of \(t\) with fixed offset.
Integrating the tails against \(\rho t^{\rho-1}\) for each \(\rho>0\) gives the moment assertions, since uniform decay of the integrals over \(t\ge M\) as \(M\to\infty\) is equivalent to uniform integrability of the \(\rho\)-th powers by comparison at \(M/2\).

### The order test

Choose an orbit on which \(z\) moves every point strictly to the right, reversing the order if necessary.
It exists since a finite order increasing bijection is the identity and \(z\) is central in the generated subgroup.
Both \(a,y\) then move each point strictly right.
If \(y^l v>a^d v\) at some point \(v\), all the letters in \(\mathcal S\) move \(a^d v\) strictly right, so its stabilizer gives \(B=0\).
Otherwise \(y^l\le a^d\) throughout the orbit, giving
\[
                        z^{pl}=y^{lpq}\le a^{dpq}=z^{qd}.
\]
Thus \(pl=qd\) and \(y^l=a^d\) throughout this orbit, since any strict pointwise inequality would persist at that point under iteration.
All letters move a chosen point weakly right, and only the pair \(j=l,i=d\) fixes it.
A product fixes this point exactly when every factor fixes it by monotonicity.
The stabilizer has trivial intersection with \(\langle z\rangle\), and taking the trace square limit of the single retained term gives (3).

## Current assessment

[Selected decision](#decision-reviewed-return-subgroup)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:22 |
| status | open |
| reason | The correction on the fixed space, the two directions of tail transfer and the order test await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction to the returning terms, rank equality, an exact bounded kernel correction, uniform transfer of logarithmic moments and an order test. |
| argument | [Argument](#argument) | Expectations of powers, two triangular factors on spectral cuts, a fixed space compression and singular value comparisons. |
| dependency | [C1870](Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) | Evaluations, factorization, nullity and comparison on cuts. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Boundary logarithm of contractions via power traces. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular and multiplicative determinant formula. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular values under rank perturbation and contraction. |

### Decision reviewed-return-subgroup

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:25 |
| status | proved |
| reason | I accept the transfer with its correction after checking the fixed projections, the two diagonal factors on each cut, the punctured tail bounds and the equality case of the order test against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction to the returning terms, rank equality, an exact bounded kernel correction, uniform transfer of logarithmic moments and an order test. |
| argument | [Argument](#argument) | Expectations of powers, two triangular factors on spectral cuts, a fixed space compression and singular value comparisons. |
| dependency | [C1870](Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) | Evaluations, factorization, nullity and comparison on cuts. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Boundary logarithm of contractions via power traces. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular and multiplicative determinant formula. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular values under rank perturbation and contraction. |
| review | [R1835](../audits/reviews/Yin_R_A1835_v1.md#finding) | Independent inspection of the full statement, both directions of the tail comparison and the proof of the correction. |
