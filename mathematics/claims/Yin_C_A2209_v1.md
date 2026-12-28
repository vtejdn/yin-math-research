---
author: Yin
---

# Divergent sums of positive unitary traces with the congruences on every integral function

I obtained this obstruction for Yin on 28 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
It tests the actual powers in [C2207](Yin_C_A2207_v1.md#statement) against the arithmetic conditions in [C2208](Yin_C_A2208_v1.md#the-simultaneous-tests).
A single scalar summand in a sparse matrix controls the denominators of every integral function of the unitary, even when the function is initially only measurable.

## Statement

### Four phases and the usual sum trace

There is a finitely generated group \(G\) with all nonidentity torsion elements of order two and an injective \(k\)-by-\(k\) matrix \(A\) over \(\mathbb ZG\) with at most three signed terms per row and column, including multiplicities, such that the following hold.
Use **exactly** the unitary \(U\) of [C2207](Yin_C_A2207_v1.md#four-conjugations) with the slot choice below, in size \(n=128k\) over \(\Lambda=G\times\mathbb Z^4\).
Use the regular trace summed on these \(n\) coordinates.
Then \(I-U\) is injective and
\[
  \mathrm t(U^j)>\mathrm t(U^{mj})>0\quad(j\ge1,\ m\ge2),\qquad
  \lim_{j\to\infty}\mathrm t(U^j)=0,\qquad
  \sum_{j\ge0}\mathrm t(U^{2^j})=\infty.                              \tag{1}
\]
The spectral law of \(U\) is equivalent to Haar measure on the circle.
In particular \(\mathcal P(I-U)=-\infty\) here by [C2207 (3)](Yin_C_A2207_v1.md#a-single-sequence) and the input in the proof.

With \(L=1024\), set
\[
 \mathcal D=W^*(U)\cap M_n(\mathbb Z\Lambda),\qquad
 \mathcal B=\mathbb Z[LU,LU^*].
\]
The following inclusions hold as sets, the left one denoting additive multiples.
\[
      8\mathcal B\ \subseteq\ \mathcal D\ \subseteq\ \mathcal B,
      \qquad
      W^*(U)\cap M_n(\mathbb C\Lambda)=\mathbb C[U,U^*].                \tag{2}
\]
In particular a function of \(U\) with integral entries in the group ring has an integral Laurent polynomial representative with coefficient at \(j\) divisible by \(L^{|j|}\).
Also \(4LU\) is integral by construction.
Every complex matrix over the last ring has rank \(n\) times its ordinary generic rank as a matrix of Laurent polynomials.

For **every square matrix** \(Y\) over \(\mathcal B\), summing the inner trace again on the outer diagonal, its power traces \(a_j\) are integers satisfying
\[
          a_{qj}\equiv a_j\pmod{q^{1+v_q(j)}}\qquad
                              (q\text{ prime},\ j\ge1).                \tag{3}
\]
Thus (3) holds on all of \(\mathcal D\), including for matrices formed using any integral bounded measurable functions of \(U\).
Both associated formal exponentials in [C2208 (4)](Yin_C_A2208_v1.md#the-simultaneous-tests) have integral coefficients.

### A normalized version

Take \(k=2^u\) as in the construction and use \(r\ge4\) independent circle variables, continuing the same recursion to \(r\) instead of four.
Replace \(n\) by \(2^r 8k\), \(\Lambda\) by \(G\times\mathbb Z^r\) and \(L\) by \(2^{2r+2}\).
Use \(c\) times the normalized trace on the \(n\) coordinates, where \(c\) is any positive integer satisfying
\[
                           r+v_2(c)\ge u+4.                           \tag{4}
\]
Then (1)–(3) hold, \(4LU\) is integral, \(\mathcal P(I-U)=-\infty\) and the rank multiplier is \(c\).
In particular with \(r=u+4\) even the normalized inner trace works, and all these ranks are ordinary generic ranks.
The four-phase assertion uses \(c=n\).

These examples are obstructions to using the arithmetic and rank tests within the algebra of the unitary alone.
They do not impose (3) on the original group letters or settle the torsion-free question.

## Argument

### Choice of the input and spectral variables

Use the prime two and the first marking in [C2179](Yin_C_A2179_v1.md#statement).
On its group \(G\) use the [sparse reduction of C2206](Yin_C_A2206_v1.md#reduction-and-the-restriction-to-injective-inputs) on the divergent injective Gram matrix, and pad by an identity to a strictly larger size \(k=2^u\).
This gives an injective \(A\) with \(\mathcal P(A)=-\infty\).
In the [two slot partitions](Yin_C_A2206_v1.md#two-partitions-of-the-same-coordinates) keep one final scalar entry \(1\) separate, allocating its two positive slots and three cancelling pairs all to that row and column.
The other slots can be filled independently.

Write \(v,w\) for the two isometries of that construction multiplied by \(\sqrt8\), so
\[
         p=vv^*/8,\quad q=ww^*/8,\quad w^*v=2A,\qquad X=p+q-I.
\]
Use \(R_i,R_i',Y_i\) as in [C2207](Yin_C_A2207_v1.md#four-conjugations) through \(U=R_r R_r'\).
The \(Y_i\) are the selfadjoint off-diagonal blocks starting at \(X\).
The denominator of \(R_r\) divides \(8\cdot 2^{r-1}\), proving the integral assertion for \(4LU\).
Write
\[
              F_i=2-z_i-z_i^{-1},\qquad Z=L(2I-U-U^*).
\]
The squaring identity at each step gives
\[
 \begin{aligned}
           Y_r^2&=4^{1-r}\left(\prod_{i<r}F_i\right)
                                       I_{2^{r-1}}\otimes X^2,\\
           Z&=\left(\prod_{i\le r}F_i\right)I_{2^r}\otimes(16X^2).    \tag{5}
 \end{aligned}
\]
For \(16X^2\) the sum-trace law is twice that of \(A^*A\) plus \(6k\) copies of the point \(16\), by [C2207 (6)](Yin_C_A2207_v1.md#four-conjugations).

Each \(F_i\) has absolutely continuous law equivalent to Lebesgue measure on \([0,4]\), with finite log integral by the circle calculation in [C2206](Yin_C_A2206_v1.md#turning-one-conjugation-into-a-scalar-phase).
The scalar \(16\) part therefore supplies a law equivalent to Lebesgue measure on \([0,4L]\) for \(Z\), by conditioning on all but one factor.
The remaining part lies in this interval and is absolutely continuous since \(A\) is injective.
Conjugation by \(R_r\) sends \(U\) to \(U^*\), so the two half circles have symmetric laws.
Using \(Z=2L(I-\operatorname{Re}U)\) now gives equivalence to Haar measure for \(U\).
In particular the ranks of Laurent polynomial matrices follow by the minor test off finitely many points and the spectral theorem.
The same formula (5) gives injectivity of \(I-U\) and divergence of its logarithm, since \(|I-U|^2=Z/L\).

For (1), the proof in [C2207 (8)–(9)](Yin_C_A2207_v1.md#a-product-of-two-uniforms-inside-the-four-phases) still applies after conditioning on the last \(r-4\) phases.
Each positive singular value of \(X\) is multiplied in that cosine integral by the almost surely positive number \(\prod_{i>4}\sqrt{F_i}/2^{r-4}\), where the division is after the product.
Strict decrease and positivity thus persist, and bounded convergence gives the zero limit.
The lower bound in (9) there on \(ls\le1\) gives a positive absolute contribution for every dyadic index with \(2^j s\le1\), even after this extra scaling, for \(s>0\) in the spectrum of \(|X|\).
Summing and integrating gives infinity by the divergent negative logarithm of \(|A|/4\).

### Why a finite function is Laurent

Let \(f\) be a bounded measurable function on the circle with \(f(U)\in M_n(\mathbb C\Lambda)\).
For \(-1<t<1\), define \(\alpha(t)\) to be the average of its two values at \(t\pm i\sqrt{1-t^2}\), and \(\beta(t)\) their difference in that order divided by \(2\sqrt{1-t^2}\).
Thus, putting \(C=\operatorname{Re}U\),
\[
                f(U)=\alpha(C)+\operatorname{Im}(U)\beta(C)
\]
in spectral calculus, with the product interpreted pointwise even if \(\beta\) is unbounded.
There are no endpoint atoms.

Restrict to the separate scalar slot block of size eight in the input to the recursion.
Here \(v,w\) in that block are ordinary columns of signs and ones.
Choose a unit vector orthogonal to both, so \(X^2=1\) on it.
Take any copy of this vector in the upper half at the last step.
The compression of \(f(U)\) to this vector is a Laurent polynomial in the \(z_i\).
Indeed the scalar slot block of \(U\) is independent of \(G\) and reducing, so this follows from finite group support and Fourier uniqueness.

For \(z_r=e^{i\theta}\) and \(t_0=\prod_{i<r}(F_i/4)\), the compression is
\[
           \alpha(1-t_0+t_0\cos\theta)
            +t_0\sin\theta\,\beta(1-t_0+t_0\cos\theta).                \tag{6}
\]
To see this write \(R_r\) with equal diagonal blocks \(D\) and off-diagonal blocks \(Y=Y_r\).
Then \(D^2+Y^2=I,\ DY=-YD\), and the top diagonal block of \(U\) is \(I-Y^2+z_rY^2\).
Use (5) for its real part and the compression of the imaginary part.

For almost every choice of the earlier phases, the even and odd parts in \(\theta\) of a Laurent polynomial are respectively a polynomial in \(\cos\theta\) and \(\sin\theta\) times such a polynomial, by the elementary trigonometric recursions.
Since \(t_0>0\) almost surely, (6) makes both \(\alpha,\beta\) polynomials almost everywhere on \((1-2t_0,1)\).
These intervals overlap in open intervals and exhaust \((-1,1)\) along a sequence of good choices with \(t_0\to1\).
Thus the polynomials are fixed, giving a Laurent polynomial \(f(U)=\sum_j a_j U^j\).
This proves the equality in (2), including uniqueness by the full circle law.

### Reading the divisibility from one column

Now suppose \(f(U)\) has integral group-ring entries.
Use the same scalar slot block but apply its top diagonal block to the **unnormalized** sign column \(v\) in a single copy.
This vector has entries of modulus one in that copy, and \(X^2 v=v/16\) by the overlap \(w^*v=2\).
On it \(Y^2\) therefore takes the scalar value
\[
                   y=\left(\prod_{i<r}F_i\right)/L .
\]
The two diagonal blocks of \(U^j\), evaluated respectively on the corresponding copies of this vector, give scalar multiples of that vector.
For \(j\ge0\) the upper multiples \(P_j\) satisfy
\[
 P_0=1,\quad P_1=1-y+z_r y,\quad
 P_{j+1}=(2-F_r y)P_j-P_{j-1} .
\]
This follows from \(U+U^{-1}=2I-Z/L\).
The lower multiples are obtained by inverting \(z_r\), which also changes \(P_j\) to \(P_{-j}\) for the upper block.
The top block of \(f(U)\) applied as above must have integral Laurent coefficients in the phases.
So must the lower block.

For \(j\ge1\) the degrees in \(z_r\) of \(P_j\) lie between \(-(j-1)\) and \(j\), with coefficient \(y^j\) at \(j\).
Also \(L^j P_{\pm j}\) have integral Laurent coefficients by the recurrence.
If the largest absolute exponent of \(f\) is \(m>0\), the top coefficient at \(z_r^m\) in the two scalar evaluations therefore gives \(a_m y^m\) and \(a_{-m}y^m\).
Taking degree \(m\) also in every earlier variable shows \(a_{\pm m}\in L^m\mathbb Z\).
Subtracting their contributions in the **two scalar evaluations** preserves integrality there, so induction proves the stated divisibility down to \(a_0\in\mathbb Z\).
This proves the right inclusion in (2).

For the other inclusion, all powers of \(Z\) have entries in \(\tfrac12\mathbb Z\Lambda\).
Indeed for \(T=X^2\) one has \(Tv=v(A^*A)/16\) and \(Tw=w(AA^*)/16\) by multiplying out \(T=I-p-q+pq+qp\).
In
\[
                 I-T^m=\sum_{j=0}^{m-1}T^j(p+q-pq-qp)
\]
the entries in the \(j\)-th summand have denominators dividing \(32\cdot16^j\), by the formulas for \(p,q\) and \(w^*v\).
Thus \(2\cdot16^m T^m\) is integral and (5) gives the assertion.
Now \(LU\) satisfies the quadratic equation with commuting coefficients
\[
                    (LU)^2-(2L-Z)(LU)+L^2 I=0.
\]
Every positive power is an integer polynomial in \(Z\) plus another such polynomial times \(LU\).
Since \(4LU\) is integral, multiplying by eight suffices for all powers, and likewise for the adjoint powers.
This yields \(8\mathcal B\subseteq\mathcal D\) since mixed products reduce by \(LU\cdot LU^*=L^2 I\).

### Paying for the powers of two

Write \(\tau\) for the normalized trace on the \(n\) coordinates.
We first construct a sequence of integer moments \(m_j\) by setting \(m_0=c\) and for \(j>0\)
\[
 \begin{aligned}
   m_j&=\frac c2\tau(Z^j)
        =\frac{c}{8k} f_j^{\,r}\left(B_j+3k\,16^j\right),\\
   f_j&=\binom{2j}{j},\qquad B_j=\mathrm t_G((A^*A)^j).
 \end{aligned}                                                        \tag{7}
\]
Here \(\mathrm t_G\) is the original unnormalized trace on the \(k\) coordinates.
Use (5) and the constant term of \((2-z-z^{-1})^j\) for (7).
Each \(f_j\) is even for \(j>0\) and satisfies (3) at every prime by the [torsion-free count in C2208](Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks).
The same count gives (3) for \(B_j\) at odd primes and \(2^{v_2(j)}\mid B_{2j}-B_j\).
This also holds for \(B_j+3k\,16^j\).

Thus \(m_j\) are integers satisfying (3) at odd primes, since \(8k=2^{u+3}\) and (4) pays for this denominator.
At two the difference \(f_{2j}^{\,r}-f_j^{\,r}\) is divisible by \(2^{r+v_2(j)}\) by factoring out the first difference.
The other term in the product difference has the same divisibility from \(f_j^{\,r}\) and the weaker congruence for the parenthesis.
After the factor \(c/(8k)\) this gives the full exponent in (3).

For a commuting indeterminate \(x\) let \(\Phi\) be the linear functional on \(\mathbb Z[x]\) with \(\Phi(x^j)=m_j\).
Given a square matrix over that ring, applying \(\Phi\) to the ordinary traces of its powers gives an integer sequence satisfying (3).
Indeed the [primitive cycle calculation in C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series) uses just the congruences for the moments and the integer constant value.
A primitive term \(b x^s\) contributes \(b^a m_{as}\) at repetition \(a\), including \(s=0\) where \(m_0=c\).

Apply this to the matrix
\[
                      \begin{pmatrix}2L-x&-L^2\\1&0\end{pmatrix}
\]
and write \(Q_j(x)\) for the ordinary trace of its \(j\)-th power.
The quadratic equation gives \(Q_j(Z)=(LU)^j+(LU^*)^j\) and \(Q_j(0)=2L^j\).
Conjugacy of \(U,U^*\) and (7) yield
\[
             \Phi(Q_j)=\frac c2\tau(Q_j(Z))+\frac c2 Q_j(0)
                         =c\,\tau((LU)^j)+c L^j .
\]
Subtract the integer sequence \(c L^j\), which satisfies (3).
Thus the traces of positive powers of \(LU\) satisfy (3), with the same conclusion for \(LU^*\).
For any product of the two, its powers have this property by the scalar relation \(LU\cdot LU^*=L^2 I\), including pure scalar products.
Finally apply the same primitive cycle argument allowing both variables in each entry of a matrix over \(\mathcal B\).
This proves (3) on the full ring.
The formal series assertion follows by [the divisor calculation in C2208](Yin_C_A2208_v1.md#all-matrices-and-the-two-formal-series), with [the attribution recorded there](../audits/literature/BGW21/readme.md#the-dold-congruence-and-the-exponential).

## Current assessment

[Selected decision](#decision-reviewed-integral-unitary-functions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T15:04 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Divergence and strict order of the actual unitary traces, all integral functions, estimates on the Laurent coefficients, both trace normalizations, rank and congruences. |
| argument | [Argument](#argument) | Scalar summand, finite Fourier extraction, powers of the overlap, moment calculation and companion matrix. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Prime two, first marking and divergent injective Gram matrix. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Sparsification, partitions, overlap and circle logarithm. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Four-phase unitary, off-diagonal recursion, positive kernels and bounds, logarithmic identity. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Cyclic counts with and without torsion, closure under matrix formation and formal exponential implication. |
| support | [BGW21](../audits/literature/BGW21/readme.md#the-dold-congruence-and-the-exponential) | Attribution for the formal exponential implication at the end. |

### Decision reviewed-integral-unitary-functions

| Field | Value |
| --- | --- |
| date | 2026-12-28T15:08 |
| status | proved |
| reason | The two scalar compressions determine the possible functions and the divisibility of their coefficients separately. The companion matrix then transfers the congruences to every required matrix power while the dyadic sum diverges. R2174 checked the constants and both trace normalizations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Divergence and strict order of the actual unitary traces, all integral functions, estimates on the Laurent coefficients, both trace normalizations, rank and congruences. |
| argument | [Argument](#argument) | Scalar summand, finite Fourier extraction, powers of the overlap, moment calculation and companion matrix. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Prime two, first marking and divergent injective Gram matrix. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Sparsification, partitions, overlap and circle logarithm. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Four-phase unitary, off-diagonal recursion, positive kernels and bounds, logarithmic identity. |
| dependency | [C2208](Yin_C_A2208_v1.md#decision-reviewed-prime-congruences) | Cyclic counts with and without torsion, closure under matrix formation and formal exponential implication. |
| support | [BGW21](../audits/literature/BGW21/readme.md#the-dold-congruence-and-the-exponential) | Attribution for the formal exponential implication at the end. |
| review | [R2174](../audits/reviews/Yin_R_A2174_v1.md#finding) | Independent review of the entire construction and the uses of the declared inputs in both trace conventions. |
