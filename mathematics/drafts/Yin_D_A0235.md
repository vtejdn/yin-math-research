---
author: Yin
---

# Reversing the height in a long sequence of instructions

On 30 December 2026 UTC I continued the test of D234 for A0006 v2 on S49.
The first coefficient in that test uses the nonnegative direction in C513 (2).
For the opposite direction one has to separate the image on which the homogeneous step \(X=S D\) is invertible.
The exclusion below permits the instructions themselves to contain large negative powers of the time shift, including multiples of the whole length.
It imposes no commutation with the data.

Use \(G=J\rtimes\langle S\rangle\) with \(S\) of infinite order.
For finite Laurent polynomials use coefficients in the logarithmic ring of the degree zero subgroup.
Consider an external \(k\)-square block \(A\) of top degree \(h\) with injective top coefficient \(a\), blocks \(L,R\) of top degrees at most \(l,b\), and
\[
          T=\begin{pmatrix}A&L\\R&I-X+F\end{pmatrix},
                \qquad X=S D,\quad D\in M_r(\mathscr L_J).
\]
Suppose \(X^t,X^{t+1}\) have equal rank, \(t\ge1\).
Assume \(h\ge l+b+t\) and \(\deg F\le-t\).
For \(p\) the final support of \(X^t\) and \(q=I-p\), \(p\) belongs to the kernel algebra, \(Xp\) is invertible between \(p\) and \(p\) as an affiliated map and \(N=qXq\) satisfies \(N^t=0\).
The polar part \(v\) of \(Xp\) has degree one.
Put \(W=q+N+\cdots+N^{t-1}\), using the identity \(q\) in the \(q\) corner.
The multiplier \(p+W\) has logarithm zero by C513 (2) for it and its polynomial inverse.
Shift the first block row and column to normalize the top degrees of \(A,L\) to \(0,\le0\), leaving \(R\) of degree at most \(-t\).
Multiply the \(q\)-row by \(W\) and remove the \(q\)-column in the other rows up to terms from \(F\).
The \(p\)-row uses \(pXq\) times the new \(q\)-row and the external row uses \(-Lq\) times that row.
Finally multiply the \(p\)-column on the right by \(v^*\).
At degree zero only the \(p\)-row may have off-diagonal entries.
The diagonal blocks are the shifted \(a,-Xp v^*,q\).
All remaining terms have negative degree.
Thus by reversal of C513 (2) the original square is injective with
\[
                           \ell(T)\ge\ell(a)+\mathcal P(Xp).
\]
Injectivity when one cost is infinite follows by the interval rank argument of D234.
The two degree inequalities are sharp separately on a nilpotent shift of length \(t\), closing the external loop at degree \(t-1\) or the internal one by feedback of degree \(1-t\).

If \(t=r\) does not give equality, one of the first \(r+1\) powers has noninteger rank.
When \(D\) comes from an integral system with invertible pivot, all the tests are then over the kernel by removing the powers of \(S\).
With equality the term \(\mathcal P(Xp)=\mathcal P(Dp)\) costs a single bounded-complexity kernel test via C516 (1).
If all powers have nonnegative omitted logarithm, the term is nonnegative by taking the limit of their logarithms divided by the exponent.

I compared the interval test C509, the height argument C513, C1437, C1440 under its kernel rank assumption and C1587 for finite rank and logarithmic tests.
I checked the local literature and public ACME directory and searched for leading coefficients of twisted group determinants, delay systems and multiplicative cocycles.
The specific constant, degree range and arbitrary coupling above follow directly from the homogeneous decomposition.
The upper and lower height tests can fail together when the instructions have short negative time exponents as well as a positive leading part.
The widths of the kernel tests can exceed the original order.
