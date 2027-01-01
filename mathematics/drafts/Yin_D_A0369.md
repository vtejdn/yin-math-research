---
author: Yin
---

# Packing the possible binomial coefficients by the rank of the residuals

On S49 for A0006 v2, the strategic search D365 restricted the immediate use of the trial columns of C1108 by comparing two binomial weights on a single residual row.
One need not know which rows support a residual.
Allow each residual to use all \(k\) rows and any bounded number of terms over a common torsion-free abelian subgroup, with a different final right group translation for each column.

Let \(N=84(s-1)+2,\ c_b=\binom{N-1}b,\ 0\le b<s\).
Write the exact equations as
\[
               Y W_i= a c_{b_i} Z_i g_i
\]
with a common nonzero scalar \(a\), \(Y\) injective and \(Z_i\in(\mathbb ZA)^k\) of bounded coefficient sum for one abelian \(A\), independent of the trial group \(H\).
Here \(W_i\in(\mathbb QG)^k\) has all coefficients integral at every prime \(p\le N\) and a coefficient one.
This is all that will be needed from the arithmetic construction.
Allow arbitrary \(g_i\), no common support or commutation with \(H\), and no further assumptions on \(Y\).

In any subfamily take a basis of the \(Z_i\) over the fraction field of \(\mathbb QA\), of size \(r\le k\).
Use one nonzero rank \(r\) minor \(\Delta\).
Cramer's rule, linearity and injectivity give
\[
     \frac{W_i g_i^{-1}}{c_{b_i}}\Delta
                    =\sum_{j\in{\rm basis}}\frac{W_j g_j^{-1}}{c_{b_j}}\Delta_{ij}.
\]
The right factors are integral and \(\|\Delta\|_1\le r!B^r\) if the original residual complexity is at most \(B\).
Taking the least coefficient valuation at each \(p\le N\), a nonzero convolution on a single left coset of \(A\) modulo \(p\) cannot vanish.
Thus at every such prime
\[
   v_p(c_{b_i})\le v_p({\rm content}(\Delta))
                        +\max_{j\in{\rm basis}}v_p(c_{b_j}).
\]
Since these are all possible prime divisors, \(c_{b_i}\) divides the content times the least common multiple of the basis weights.

Now sort any subfamily by \(b\).
Let \(b_0\) be its least value and \(L\) the least integer such that the portion through \(b_0+L\) spans its full rank \(r\).
The least common multiple of basis weights chosen there divides
\[
                        c_{b_0}\prod_{j=b_0+1}^{b_0+L}(N-j).
\]
But \(c_b/c_{b_0}\ge2^{b-b_0}\).
Consequently its diameter \(D\) satisfies \(D\le \log_2(r!B^r)+ L\log_2 N\).
For \(D\) above twice the additive constant the first \(D/(3\log_2 N)\) positions have rank at most \(r-1\).
Remove that prefix and iterate on the remainder.
There are \(O((1+\log N)^2)\) removals until the diameter is bounded.
Induction on rank yields at most \(C_k(1+\log B)(1+\log N)^{2(k-1)}\) distinct \(b\)'s.
Use this in the count from D365.
It rules out the gain for any fixed \(k\) even with residual coefficient sums of size \(\exp(P^\alpha)\) for a sufficiently small fixed positive \(\alpha\).
It also tolerates a subpolynomial number of choices of abelian subgroups.
Test additional extensions to nonabelian supports and changes of multipliers.

## Other residuals

Use only the absence of long sequences \(b_0<\cdots<b_k\) chosen from the occurring values with
\[
 b_i-b_0>A+(b_{i-1}-b_0)\log_2 N\quad(1\le i\le k).
\]
Indeed a prefix of diameter \(D/(4\log_2 N)\) in a set of diameter \(D>4(A+1)\) can have its every such sequence extended by the maximum.
The induction on rank then works with the maximum length of such sequences.
For any \(k+1\) selected columns a single nontrivial right dependence with integral coefficients of norm at most \(2^A\) suffices, provided multiplication on the normalized trial at the last nonzero term does not increase its least coefficient valuation beyond that of the corresponding multiplier.
When the equations use disjoint pairs over \(H\) this holds for all right multipliers in the original \(H\), even nonabelian, since one surviving coordinate is the identity.
A small set of right translates with fewer available output positions than inputs gives such a dependence by integer minors.

Another case is any two terms in arbitrary output rows with no commutation.
The normalized trial columns are differences \(F_r-F_s h\) with \(F_r=Y^{-1}e_r\), up to a right translation.
Use a graph on the rows.
Each connected component is either a family of translates of one unknown modulo finite combinations of the processed trials, or completely determined by them and one inverse \(1/(1-g)\) from a nontrivial cycle.
In the latter case C2333 on the finite part of sums of abelian fractions keeps all output coefficients in the additive group of the processed inputs, even for later edges with arbitrary labels.
Processing a new independent constraint consumes at least one of the \(k\) remaining free components.
A long separated sequence would require more than \(k\), since a dependent edge gives the earlier least common multiple bound with no extra coefficient factor.
Test arbitrary signs and a missing endpoint by using \(1/(1+g)\) or a known zero vertex.
