---
author: Yin
---
# Yin's inspection of the rational matrix multiplication exponent

<a id="dlsw26-u001"></a>
## Exact rank over the rationals

On 21 December 2026 UTC the main research agent for Yin inspected [arXiv v1](readme.md#yin), the definitions in Section 2 and the proof leading to [Theorem 6.3, p. 19](../../../literature/pdf/DLSW26.pdf#page=19).
The ground field in the theorem is arbitrary.
I accept the theorem for \(\mathbb Q\).
I checked the following argument for that case, including the passage from degeneration to asymptotic exact rank.
I did not inspect the original OpenAI proof separately, the estimates specific to small finite fields, the claims about parameters outside the needed range or the historical account.

For the matrix multiplication tensor \(M_d=\langle d,d,d\rangle\), write \(R\) for the least number of simple tensors in an exact sum over the field.
In [Section 2, pp. 4–7](../../../literature/pdf/DLSW26.pdf#page=4), the exponent is
\[
  \omega=\log_2\inf_{j\ge1} R(M_2^{\otimes j})^{1/j}.
\]
The bound is \(\omega\le9/4\).
The three tensor coordinates encode the two input entries and the dual output entry in a trilinear contraction.
The last pair of indices can be transposed back to ordinary output order.
The tensor power of \(M_2\) is \(M_{2^j}\) after grouping the indices.
Consequently, for each rational \(\beta>9/4\) a fixed power of two \(b\ge2\) has an exact bilinear formula of length less than \(b^\beta\) with rational coefficients.
This conclusion gives no small upper bound for the size or height of such a fixed formula.

### Check of the proof for this field

* A degeneration has rational function coefficients in a parameter.
  After clearing denominators the lowest term has the required tensor coefficient.
  In the \(j\)-th tensor power the corresponding coefficient is a sum of only \(O((1+j)^2)\) restrictions by collecting one degree on each of three legs.
  This proves asymptotic rank monotonicity in Lemma 2.2.
  Padding gives asymptotic rank \(d^\omega\) for \(M_d\).
  In [Lemma 2.7, p. 8](../../../literature/pdf/DLSW26.pdf#page=8), \(c\) copies have asymptotic rank \(c d^\omega\).
  For \(c>1\) take \(k=\lceil\log_c R(M_{2^j})\rceil\).
  The \(k\)-th power of the sum restricts to \(M_{2^j d^k}\), giving the missing lower bound since \(k/j\rightarrow\omega\log_c2\).
* For \(\tau=\omega/3\), [Definition 4.3 and Lemmas 4.6–4.7](../../../literature/pdf/DLSW26.pdf#page=11) take the supremum of
  \((a b^\omega/(c d^\omega))^{1/(6N)}\) over degenerations from \(c\) copies of \(M_d\) times \(N\) powers of the sixfold symmetrization of \(T\) to \(a\) copies of \(M_b\).
  This value \(V(T)\) is bounded by the asymptotic rank by the preceding calculation and submultiplicativity.
  Taking common powers gives supermultiplicativity, while restricting the supremum to multiples of a given power gives the reverse inequality needed for exact powers.
  Tensoring with a diagonal of size \(l\) multiplies the value by \(l\).
  Tensoring with \(\langle i,j,k\rangle\) multiplies it by \((ijk)^\tau\), since the six permutations give \(M_{(ijk)^2}\).
  In both equalities the upper bound follows by absorbing the factor into the auxiliary input, the lower by carrying it to the output.
* For blocks \(T_h\) sharing the first leg only, [Lemma 3.4, pp. 9–10](../../../literature/pdf/DLSW26.pdf#page=9) tensors their sum with polynomial multiplication of lengths \(m,r\).
  This has rank \(m+r-1\) by interpolation over \(\mathbb Q\).
  The three weights add to \((i-h)^2\), leaving separate copies of the shared space and the factor \(\langle1,1,r\rangle\).
  For the \(N\)-th power, keep all \(Q\) words of a single type using the separate legs.
  Choose \(m=r=Q\) in the separation before permuting legs inside individual blocks.
  This order avoids making incompatible changes of basis on the shared space.
  The factor \(Q\) from the resulting direct sum cancels the input cost up to a factor of two, leaving \(Q^\tau\).
  Taking roots and optimizing the limiting multinomial entropy as in [Lemmas 4.10–4.12](../../../literature/pdf/DLSW26.pdf#page=14) gives superadditivity of \(V^{1/\tau}\) on these sums.
* For polynomial multiplication of lengths \(a,b\), denote \(V^{1/\tau}\) by \(P(a,b)\).
  The [two degenerations, pp. 15–18](../../../literature/pdf/DLSW26.pdf#page=15) use multiplication by \(x-y\) and evaluation on \(x=y\) for a filtration, then three intervals with the middle input and output reversed.
  The first maps commute with multiplication in \(x\) and respect the degree boxes.
  In the second, the middle output index \(k=i+j-1\) becomes \(r=a+b+c-k\) while the middle input becomes \(i+r-1\), so the first leg is unchanged in the transposed block.
  These give discrete concavity in \(b\) and \(P(a,4a-1)\ge3P(a,a)\).
  With symmetry, the two secants used in [(6.2), p. 19](../../../literature/pdf/DLSW26.pdf#page=19) give successive diagonal growth at least
  \((3a+1)(3a+2)/(3a(3a-1))\ge(1+1/a)^{4/3}\).
  Thus \(2a-1\ge P(a,a)^\tau\ge a^{4\omega/9}\) for all \(a\).
  The first bound also follows directly by rational interpolation, and the last exponent forces the asserted upper bound.
