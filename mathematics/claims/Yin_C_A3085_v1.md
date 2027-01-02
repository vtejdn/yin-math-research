---
author: Yin
---

# Every window tending to infinity can destroy the logarithmic test

For Yin on A0006 v2 along S49, I asked on 2 January 2027 UTC how far one may increase the number of translations in C3084.
Already one fixed word on solvable groups suffices to show sharpness for the unrestricted class.
The argument needs positive singular mass in a narrow band rather than just the tail estimate of C1233.

## Statement

Let \(m_r\ge1\) be any positive integers tending to infinity.
Take the optimal norms \(M_{n,m}\) and the base \(\rho\) of C3084, using powers \(0,\ldots,m-1\) also for arbitrary integer \(m\).
Consider the sum
\[
             \sum_{r\ge0}(1+r)4^r\rho^{-2\cdot4^r}
                                      M_{4^r,m_r}^2.                    \tag{1}
\]
There is an injective integral scalar Gram element \(B=x^*x\) on a finitely generated solvable group separated by its finite two-group quotients, with
\[
                        0\le\mathcal P(B)<\infty
                    \qquad\text{and (1) infinite}.
\]
The word for \(x\) and a coefficient budget are independent of the window sequence.
The group has torsion.

For bounded windows, finiteness of (1) is equivalent to finiteness of the omitted logarithm for every nonzero integral matrix on every group.
Bounds transfer uniformly at fixed budgets and a fixed window bound.
Thus for nondecreasing window sizes boundedness is the precise condition for a test valid on all inputs.
The necessity concerns unrestricted groups only.

## Argument

### Primitive characters with good initial products

Use the construction of C1233 with finite orders \(M_k\) that are powers of two at least two, to be chosen below.
At interval index \(j\ge1\) put \(M=M_{\nu_2(j)}\).
Replace the coefficient two in the cyclic operator of C1233 by a fixed positive integer \(c\), to be chosen just once.
The operator is \(T=1-c(1-b)w\).
In the cyclic representation in C1233, take \(\zeta=e^{2\pi i\alpha}\) primitive of order \(M\).
The weighted shift is then cut at one zero, and the moduli of the successive nonzero weights along that path are \(c|1-\zeta^i|\), \(1\le i<M\), possibly reversed.
The wrap phase has modulus one and the initial root merely determines the cut.

Put \(\delta=1/64\).
At least half the primitive roots satisfy
\[
             \|i\alpha\|_{\mathbb R/\mathbb Z}\ge\delta/i^2
                                   \qquad(1\le i<M).                    \tag{2}
\]
Indeed for a uniform primitive root, \(i\alpha\) is uniform on the odd residues divided by \(d=M/\gcd(i,M)\ge2\).
The probability of distance less than \(t\) from an integer is at most \(4t\), by counting positive integers strictly below \(dt\) at either end and dividing by \(d/2\).
Summing the failure probabilities gives at most \(4\delta\sum_{i\ge1}i^{-2}<1/2\).

For each such root and every \(1\le l<M\), indices in \([1,l]\) with distance at most \(e^{-t}\) are separated by at least \(\sqrt{\delta/2}\,e^{t/2}\), by applying (2) to differences.
There are none for \(t>\log(l^2/\delta)\).
Integrating the count gives
\[
   \sum_{i=1}^l -\log\|i\alpha\|_{\mathbb R/\mathbb Z}
        \le \log(l^2/\delta)+2l\sqrt{2/\delta}\le C l .
\]
Since \(|1-\zeta^i|\ge4\|i\alpha\|_{\mathbb R/\mathbb Z}\), choose \(c\) a power of two greater than \(2e^C\).
Every prefix product of length \(l\) is at least \(2^l\), and the same holds for suffixes by symmetry.
The full product is \(P_M=M c^{M-1}\) as in C1233 by factoring \(z^M-1\).
The inverse of \(T\) is the finite sum of powers of the cut shift.
Every nonzero entry is a contiguous product in modulus, at most \(P_M 2^{-a-b'}\) when the omitted prefix and suffix have lengths \(a,b'\).
Each such pair occurs at most once.
The full product occurs, so \(P_M\le\|T^{-1}\|\le4P_M\) by summing absolute values.
Hence a singular value lies in \([1/(4P_M),1/P_M]\) for each of these fibers.
The primitive roots are half the roots, so the band has trace at least \(1/(4M)\) with the normalized fiber trace.

### Preserving a narrow band

Use the registers and scalarization in C1233, changing the same coefficient from two to \(c\) in the start entry \(1-c(e-Q)w\).
All orders are finite, including the convention of order two at index zero.
For an arbitrary root \(\zeta\) of order \(d\) dividing \(M\), the fiber determinant is
\(1-\eta c^M(1-\lambda^d)^{M/d}\) with \(\eta\) Haar and \(\lambda\) an \(M\)-th root.
Thus the operator is injective and its normalized logarithm averaged over the characters is between zero and \(\log(2c)\), by the same circle integral as C1233.
The norm is bounded by \(1+2c\).
The unit triangular elimination of the registers is unchanged, so on every interval the summed logarithm is this same averaged logarithm.
The positive log integrals are at most a fixed constant times the interval length, by the common norm and fixed number of registers.
This also bounds the negative log integrals since the signed logarithms are nonnegative.
The interval weights \(2^{-j-2}\) therefore give an injective operator of finite nonnegative logarithm.
The final disjoint matrix units and the fixed integer denominator \(h_0\ge1\) give the injective \(B=x^*x\) with the stated logarithm, exactly as in C1233 (5).
Only the integer multiplier changes in the finite formula, hence the word and denominator may be fixed independently of the orders.
The group is the direct product in C1233, which retains the asserted generation, solvability and separation for every choice of finite orders and contains the lamp involutions.

For fixed \(j\), the row and column operations reducing the interval register matrix to \(T\) on the start corner and identities on the other coordinates, and their inverses, have bounds independent of all the orders.
Indeed the interval inverses in the triangular system are sums of at most \(j+1\) powers of contractions, and the fixed further substitutions involve just sums, products and triangular elimination.
The off-diagonal row and column elimination in C1233 is followed by reducing the triangular pivot itself to the identity.
Thus the positive singular values in decreasing order change by factors between \(K_j^{-1}\) and \(K_j\) with some finite \(K_j\ge1\), by the invertible comparison of C2206.
The bounds may grow arbitrarily with \(j\).
In particular no control of individual eigenvectors through these operations is needed.

After multiplying by \(h_0\), squaring and using the interval weight and the factor \(2^{-l_0}\) from the scalarization with \(l_0\) registers including the original coordinate, there are constants \(C_j\ge1\) and \(d_j>0\) independent of the orders such that
\[
           \mu_{|B|}\{s:|\log_2(1/s)-2\log_2 P_M|\le C_j\}
                                      \ \ge\ d_j/M.                    \tag{3}
\]
For example one may take \(d_j=2^{-l_0-j-4}\).
The comparison follows by applying the ordered singular value estimate on the mass of the band from the preceding paragraph.
In particular \(2\log_2 P_M\) is an integer and grows at least linearly in \(M\).

### Choosing the orders

For each \(k\ge0\) use the interval \(j=2^k\).
Take an integer \(W_j\ge 2C_j+4\).
One of at most \(W_j\) dyadic bands
\([2^{-l},2^{1-l})\) meeting the interval in (3) has mass at least \(d_j/(M W_j)\).
Every such \(l\) satisfies \(l\ge M\) for sufficiently large \(M\) depending on \(j\).
Choose an integer \(H_j\ge1\) with \(H_j d_j/W_j\ge1\).
We can now choose \(M_k=M\) a power of two large enough that for every possible \(l\) just described the windows \(m_r\) are at least \(2^{H_j}\) throughout \(l\le r< l+H_j\).
This uses only \(m_r\to\infty\).
Choose \(M\) also so large that these possible ranges lie after all ranges used for earlier \(k\).
This makes the construction independent of which band ultimately carries the mass.

At \(n=4^r\) on the selected band, \(\sqrt n\,s\) lies in \([2^{r-l},2^{r-l+1})\).
Use the middle range of C3084 (1) with \(2^{H_j}\) translates, a restriction of the given constraints.
Each such summand of (1) here is at least a common positive constant times
\[
                  (1+r)d_j/(M W_j)\ge d_j/W_j .
\]
The common constant exists since the same word and coefficient budget work throughout.
The disjoint ranges therefore force divergence.

Finally for a bounded window, the optimal norm is at least the one at one translate and at most its product with the square root of the number of translates.
Indeed the input translates of the zero reference are orthogonal, and applying the single-translate estimate separately then summing the output norms gives this by Cauchy–Schwarz.
C3082 (3) now proves the positive assertion.

## Current assessment

[Selected decision](#decision-initial)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:53 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every window tending to infinity can cause divergence on one solvable group with finite logarithm. Bounded windows retain both tests. |
| argument | [Argument](#argument) | A prefix estimate for primitive characters, a two-sided band through the registers and the choice of finite orders after fixing interval lengths. |
| dependency | [C3084](Yin_C_A3084_v1.md#decision-reviewed-consecutive-translates) | Real norm on translates, the middle range of (1) and the reference action. |
| dependency | [C3082](Yin_C_A3082_v1.md#decision-reviewed-exterior-comparison) | One-translate series equivalence. |
| dependency | [C1233](Yin_C_A1233_v1.md#decision-reviewed-computable-rates) | Solvable groups with prescribed commutator orders, cyclic matrices, register comparison and the log identity (5). |
| dependency | [C1228](Yin_C_A1228_v1.md#decision-reviewed-prescribed-tails) | Interval decomposition, linearization and rational matrix units (8)–(11) used in C1233. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Positive singular comparison under bounded invertible row and column transformations. |
