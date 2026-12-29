---
author: Yin
---

# Scalar pivots following the singular values of an affiliated matrix

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The estimates hold for arbitrary discrete groups.
The pivots use the same group elements for all inputs of a given shape.
In order, each pivot takes the next unit of trace in the singular distribution, with an error integrable on the whole logarithmic axis.
The total error has a leading term determined by the rank alone.
Neither logarithmic tail of the input needs to be finite.

## Statement

### The rows and the pivots

Write \(\mathcal U_G\) for the affiliated algebra of the group von Neumann algebra of \(G\).
Use the group trace summed on matrix diagonals as \(\mathrm t\).
For a matrix \(Y\) over this algebra write \(r(Y)\) for its regular rank, equal to the trace of the initial or final support projection.
Write
\[
 \mu_Y(t)=\inf\{s\ge0:\mathrm t\mathbf1_{(s,\infty)}(|Y|)\le t\},
 \qquad f_Y(t)=\log\mu_Y(t),\qquad 0<t<r(Y).
\]
Only the nonzero singular values occur.
Write \(L_\pm(Y)=\int_0^{r(Y)}(f_Y)_\pm\) with both parts nonnegative and use \(\mathcal P(Y)=L_+(Y)-L_-(Y)\) when defined.
The inverse \(Y^\dagger\) between supports is zero off the final support.

Take \(A\in M_{m,n}(\mathcal U_G)\), with \(m,n\ge1\).
Over a current group \(H\), a fresh row of length \(a\) means
\[
 (1,u_2,\ldots,u_a)\quad\text{over}\quad
              (\mathbb Z^{a-1})^{(H)}\rtimes H ,
\]
using the standard generators at the identity of the regular restricted wreath product.
Use just \(1\) without an extension for \(a=1\).
A fresh column is the adjoint of a fresh row.
Prepare up to \(\min(m,n)\) pairs in succession, each time a fresh column \(w_j\) of height \(n\), then a fresh row \(v_j\) of length \(m\) over the resulting group.
For square \(A\ge0\) one may instead take one fresh row \(v_j\) per step and use \(w_j=v_j^*\).

Set \(r=r(A),\ q=\lceil r\rceil,\ \ell_j=r-j+1,\ b_j=\min(1,\ell_j)\) for \(1\le j\le q\).
Starting at \(X_0=A\), form
\[
 \begin{split}
       Y&=X_{j-1},\qquad T_j=v_jYw_j,\qquad
       L_j=Yw_j T_j^\dagger,\qquad R_j=T_j^\dagger v_j Y,\\
       X_j&=Y-Yw_j T_j^\dagger v_j Y .
 \end{split}                                                           \tag{1}
\]
Keep the original rectangular shape throughout.
Then \(r(T_j)=b_j,\ r(X_j)=\ell_j-b_j\) and
\[
          A=L\,\operatorname{diag}(T_1,\ldots,T_q)\,R,\qquad
          L=[L_1\ \cdots\ L_q],\quad R=[R_1^*\ \cdots\ R_q^*]^* .          \tag{2}
\]
To form the pivots themselves only ordinary inverses of invertible affiliated scalars are needed.
The last pivot can have fractional rank.
In the positive version \(0\le X_j\le X_{j-1}\), \(T_j\ge0\), \(R=L^*\) and for bounded \(A\) each \(T_j\) has norm at most \(m\|A\|\).
An empty list represents zero.

### Error on the logarithmic axis

Put
\[
 h(r)=\sum_{j=1}^q b_j\log(\ell_j/b_j),\qquad
 \delta_j(t)=f_{T_j}(t)-f_A(j-1+t),\qquad 0<t<b_j .
\]
In particular \(h(n)=\log(n!)\) for integer \(n\).
The following bounds hold with the same constants for both versions.
\[
 \begin{split}
             &\int_0^{b_j}(\delta_j)_-\le 50,\\
 h(r)-49q\ &\le\sum_j\int_0^{b_j}\delta_j\le h(r),\\
 h(r)-49q\ &\le\sum_j\int_0^{b_j}|\delta_j|\le h(r)+100q .
 \end{split}                                                           \tag{3}
\]
Thus even \(I_n\) requires the leading term \(\log(n!)\) for these unscaled rows.
For any nonnegative \(1\)-Lipschitz function of the logarithm, the two integrals on each corresponding pair of intervals bound one another up to addition of the integral of \(|\delta_j|\), including infinite integrals.
In particular one can truncate either logarithmic tail at any height.
The factors obey
\[
 \begin{split}
 L_+(L)+L_+(R)&\le 160q,\\
 -h(r)/2\ \le\ \mathcal P(L),\ \mathcal P(R)&\le -h(r)/2+49q/2 .
 \end{split}                                                           \tag{4}
\]
Both factors have rank \(r\) and finite logarithmic tails.

### Consequences for torsion-free groups

For an integral matrix \(B\) take the positive version with \(A=B^*B\).
Then \(2L_-(B)\) and the sum of the \(L_-(T_j)\) bound one another up to addition of \(h(r)+100q\).
Thus the individual and uniform finiteness questions of [A0006](../tasks/Yin_T_A0006_v2.md#contract) on torsion-free groups are respectively equivalent to individual and uniform finiteness of the negative logarithms for these bounded positive scalar pivots.
For bounded input sizes and coefficient sums, the norms of the pivots are bounded and the formulas use a bounded number of operations with group elements, integer coefficients and ordinary scalar inversion.
For a fixed template there is a fixed list of rational formulas, stopping at its last nonzero pivot.
Each formula is tested only where its preceding pivots are invertible.
The formulas need not give elements of the integral group ring.

In a smallest failure of either kind in [the sense of C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure), the last two pivots suffice, keeping just one when \(q=1\).
More precisely all earlier negative logarithms are bounded, uniformly for the sequence problem.
When \(r\) is integral the last pivot alone suffices.
These bounds also hold under minimality by the sum of row and column counts among rectangular failures.
One can always capture the bottom unit of trace by a single scalar if a generalized inverse of the original Gram matrix is available.
Indeed for a fresh row \(v\) of length equal to the size of \(A\), put \(K=vA^\dagger v^*\) and \(b=\min(1,r)\).
Then
\[
          \int_0^b \big| f_K(t)+ f_A(r-t)\big|\,dt\le 101+\log q \quad(r>0).               \tag{5}
\]
In particular at bounded size even without minimality, finiteness or uniform boundedness of \(L_+(K)\) is equivalent to that of \(L_-(B)\).

For a complex group-ring input \(B\), nonintegral rank is equivalent to a nonzero noninvertible final scalar pivot formed from \(B^*B\).
It belongs to the division closure of the complex group ring in the affiliated algebra of the enlarged group.
This gives a test for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) using just these positive rational expressions on their respective input classes.
For finitely presented torsion-free \(G\) all the tests may be read inside a single finitely presented torsion-free overgroup universal for these countable extensions.
The sizes of the original matrices in the tests remain unrestricted.

## Argument

### Changing a logarithm by composition

Use [the affiliated operations and subgroup inclusions in C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) and [the singular counts of C2423](Yin_C_A2423_v1.md#singular-counts) for contractions, interlacing under rank perturbations and closure of the finite positive logarithm under addition and multiplication.
These facts use no determinant hypothesis.
We work with maps between their support projections.
An isomorphism here means an affiliated inverse between the indicated projections.
In particular its range as a Hilbert space operator need only be dense in the indicated target.

Suppose \(H\) is an isomorphism with both logarithmic tails finite and \(F\) is any affiliated isomorphism onto its source.
Then
\[
 \int (f_{HF}-f_F)=\mathcal P(H),\qquad
 \int (f_{HF}-f_F)_\pm\le L_\pm(H) .                                    \tag{6}
\]
All integrals in (6) use the common positive rank.
The right multiplication version follows by adjoints.
When both maps have finite logarithmic tails, additivity of \(\mathcal P\) follows by [the argument of C675](Yin_C_A0675_v1.md#maps-between-subspaces) using [Haagerup and Schultz, Propositions 2.5 and 2.6](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
Polar identification puts the maps in one finite corner with its trace rescaled back after the calculation.
This uses just the stated finiteness, independently of any coefficient ring.

For general \(F\), first take \(I\le H\le cI\) on its source.
Clip the positive singular values of \(F\) into \([1/N,N]\) while preserving the polar part.
The rank of the difference tends to zero, also after composition.
The corresponding singular functions converge at continuity points by interlacing.
For every clipped map the logarithmic difference is between zero and \(\log c\) by contraction on either side of the comparison.
Dominated convergence gives (6) in this case.
For unbounded \(H\ge I\) truncate it above.
These products have increasing singular functions by contraction and converge in rank distance to \(HF\).
Monotone convergence gives the assertion.
For \(0<H\le I\) on the support, apply the expansion result to \(H^{-1}\) and \(HF\).
Finally split \(|H|\) into its two factors obtained by clipping above and below at one and use polar identification.
Adding the two signed differences proves (6), without subtracting any infinite logarithms.

It follows also that
\[
             L_+(CD)\le L_+(C)+L_+(D) .                                  \tag{7}
\]
Indeed factor \(C\) as a contraction times the expansion \(\max(1,|C|)\) on its full source.
Restrict this expansion to the final space of \(D\), with target the closure of its image.
Its singular values there are at least one and bounded above in decreasing order by those of the original expansion.
Apply (6) to this restriction when the right side is finite.

For vertical or horizontal concatenation of \(D_i\), the quantity
\[
       g(D)=\tfrac12\mathrm t\log(I+D^*D)
              =\tfrac12\mathrm t\log(I+DD^*)
\]
of the result is at most \(\sum_i g(D_i)\).
For two positive summands \(C,E\) in \(\mathrm t\log(I+C+E)\), factor out \((I+C)^{1/2}\) on both sides.
The remaining logarithm is at most \(\mathrm t\log(I+E)\) by contraction of \(E^{1/2}\) on the right by \((I+C)^{-1/2}\).
Multiplicativity applies for finite right side by the logarithmic ring property, and iteration proves the claim.
We use
\[
          L_+(D)\le g(D)\le L_+(D)+\tfrac12 r(D)\log2 .                    \tag{8}
\]

### One row

There is an absolute constant in the row hypothesis of [C2449](Yin_C_A2449_v1.md#rows-and-a-variational-bound) for every length of fresh row.
For comparison a much better constant follows from [Rapaport, Tkocz and Wu, (3) and Theorem 1](../audits/literature/RTW25/readme.md#yin), giving \(\log 2\) by the geometric mean.
Here is a separate elementary argument for \(48\), sufficient below.

Take independent Haar phases \(z_i\) and \(S=\sum a_i z_i\) with \(\sum |a_i|^2=1\).
A common extra phase converts the row starting at one to this model without affecting the absolute value.
We have \(\mathbb E\log^+|S|\le1\).
If some \(|a_i|\ge1/2\), the circle mean in C2449 gives \(\mathbb E\log |S|\ge-\log2\).
Otherwise take a first group of coefficients until its squared norm \(a\) reaches \(1/4\).
It is less than \(1/2\).
Write the two sums as \(U,V\) with squared norms of coefficients \(a,b=1-a\).
By a common phase on the first group,
\[
           \mathbb E\log|S|=\mathbb E\log\max(|U|,|V|).
\]
These integrations are legitimate even before the uniform bound, by the circle mean at any nonzero coefficient and the bounded positive parts for fixed length.
Expansion gives \(\mathbb E|V|^4\le2b^2\), since a surviving pair of positive indices has at most two matchings with the negative ones.
By Cauchy–Schwarz, \(\mathbb P(|V|\ge\sqrt{b/2})\ge1/8\).
On that event the negative logarithm of the maximum is at most \(\log\sqrt8\).
On the complement it is at most \(\log 2+\log^-|U/\sqrt a|\).
Induction using independence gives
\[
          \mathbb E\log^-|S|\le 1+\log\sqrt8+\tfrac78(\log2+24)<24.
\]
This proves the claimed hypothesis for the logarithm of the square.

Let \(Y\) have rank \(\ell>0\) and \(v\) be fresh, with \(b=\min(1,\ell)\).
By [C2449, (1) and the rank assertion](Yin_C_A2449_v1.md#ranks-and-all-truncated-negative-logarithms),
\[
 \begin{split}
       r(vY)&=b,\qquad
       F_Y(t)=\inf_{0<s\le1}\{\mathrm t\log(I+tsY^*Y)-\log s\},\\
       F_Y(t)-49&\le\mathrm t\log(I+tY^*v^*vY)\le F_Y(t) .                 \tag{9}
 \end{split}
\]
Use one block, no fixed rows, and \(\log c_d\le1\) in the notation there.
Here (9) is first used for bounded matrices.
The rank assertion extends to affiliated matrices by truncation, since rank distance cannot increase by multiplication.
One can always work over a countable group by taking the subgroup generated by the Fourier supports of countably many bounded truncations, as in [C2449 for two projections](Yin_C_A2449_v1.md#two-projections).
When a spectral projection of specified intermediate trace is required, first enlarge the current group \(H\) to \(H\times\mathbb Z\).
The extra circle from Fourier transformation splits an atom in the spectral distribution in any proportion.
The old wreath product embeds in the new one by keeping lamps on the old subgroup.
Thus the fresh row still acts with its original joint law with the old coefficients, by regular coset decomposition.
All subsequent extensions may be enlarged in the same way.

For a projection \(Q\) of trace \(\ell\), (9) gives
\[
 \tfrac12 b\log(\ell/b)-49/2
             \ \le\ \mathcal P(vQ)\ \le\ \tfrac12 b\log(\ell/b).           \tag{10}
\]
For the upper bound \(\mathrm t(vQv^*)=\ell\) by independence of the phases, and use concavity of \(\log\) on the support.
For \(\ell\le1\) the objective in (9) is minimized at \(s=1\).
For \(\ell\ge1\) use \((1+ts)^\ell\ge\ell ts\).
In both cases subtract \(b\log t\) and send \(t\) to infinity.
The regularized logarithm on the support decreases after this subtraction to twice the omitted-zero logarithm by monotone convergence from a bounded upper value.
In particular for \(\ell\le1\)
\[
                 L_+(vQ)\le \ell/2,\qquad L_-(vQ)\le25,
\]
by \(\log^+ x\le x^2/2\).

Let \(Q_1\) project onto the first \(b\) units of the final singular space of \(Y\) in decreasing singular order, splitting at a tie as above.
Then \(vQ_1\) is injective on that projection.
The singular functions of \(vQ_1Y\) are bounded above by those of \(vY\), since \(Q_1Y\) is also \(Y\) restricted on the right by its corresponding initial projection.
By (6) we get
\[
                 \int_0^b (f_{vY}-f_Y)_-\le25 .                            \tag{11}
\]
The column forms of (9)–(11) follow by adjoints.
This argument works for arbitrary singular tails.

### Rank and elimination on supports

For a single step put \(P,Q\) equal to the initial and final projections of \(Y\), and omit the index \(j\) in \(v,w,T\).
In the two successive extensions, first \(Yw\), then \(vYw\), have rank \(b\).
For \(w=v^*\) use \(T=(vY^{1/2})(vY^{1/2})^*\) instead.
Also \(Pw,\ vQ,\ Yw,\ vY\) have rank \(b\) in either version.
Thus \(Pw,Yw,T\) have the same initial projection \(E\) by inclusion and equality of traces.
Likewise \(vQ,vY,T\) have the same final projection \(D\).

Let \(P_0\) be the final support of \(Pw\) and \(Q_0\) the initial support of \(vQ\).
In the decomposition
\[
           P_0\oplus(P-P_0)\longrightarrow Q_0\oplus(Q-Q_0)
\]
the first diagonal block \(Y_{11}\) is an isomorphism between the indicated supports.
Indeed \(T=(vQ)Y_{11}(Pw)\) there and each outside map is an isomorphism on its supports.
Consequently \(Y-YwT^\dagger vY\) has only the bottom right block
\[
                      Y_{22}-Y_{21}Y_{11}^{-1}Y_{12}.
\]
It is an isomorphism between the two remaining projections by triangular elimination, since \(Y\) is one on its supports.
This uses just multiplication of block matrices over the affiliated algebra.
In particular the new rank is \(\ell-b\).
The removed term is \(L_j T R_j\) of rank \(b\), since \(vL_j=D,\ R_jw=E\).
This proves (1)–(2) and the assertions about ordinary inverses.
For \(w=v^*\) and \(Y\ge0\), the new matrix is \(Y^{1/2}(I-S)Y^{1/2}\) with \(S\) the initial projection of \(vY^{1/2}\).
This proves the positivity and norm assertions.

We keep the initial and final projections \(P_j^\circ,Q_j^\circ\) of the matrix **before** step \(j\).
The removed summands \(P_0,Q_0\) at successive steps decompose the initial and final spaces of \(A\) orthogonally.
The columns \(L_j\) on their respective \(D\)'s give a lower triangular map in this order on the target, since they land in \(Q_j^\circ\) and \(v_j L_j=D\).
Their diagonal blocks are the inverses of \(v_j Q_j^\circ\) on supports.
The rows \(R_j\) likewise give an upper triangular map to their respective \(E\)'s with diagonal blocks the inverses of \(P_j^\circ w_j\).
Hence both maps have rank \(r\).
Once their positive logarithms are finite,
\[
 \mathcal P(L)=-\sum_j\mathcal P(v_jQ_j^\circ),\qquad
 \mathcal P(R)=-\sum_j\mathcal P(P_j^\circ w_j) .                           \tag{12}
\]
Indeed the diagonal blocks have both tails finite by (10), and the triangular inverses use just these inverses, sums and products.
Factor off the diagonal and use additivity on support isomorphisms.
Each elementary shear has logarithm zero by conjugation to its inverse by a sign, as in C675.
Formula (10) now gives the last line of (4).

### Bounds for the columns and rows

We first show \(L_+(L_j),L_+(R_j)\le79\) for any step, using a local argument on its own input \(Y\).
It suffices to do this for bounded \(Y\) bounded below on its support.
Indeed clip its nonzero singular values as for (6).
All the expressions of (1) converge in rank distance.
For the generalized inverse this follows from
\[
 C^\dagger-D^\dagger=C^\dagger(D-C)D^\dagger+
        C^\dagger(I-DD^\dagger)-(I-C^\dagger C)D^\dagger .
\]
Each term has rank at most that of \(D-C\).
For the last two use \(C^\dagger=C^\dagger(C^\dagger)^*C^*\) and \(D^\dagger=D^*(D^\dagger)^*D^\dagger\).
The ranks \(b\) of the columns and rows stay fixed and the bound passes by Fatou.

First consider the version with two extensions.
The matrices \(vY\) and \(Yw\) have finite logarithms by (11) and boundedness.
Their \(\mathcal P\)'s differ by at most \(49/2\) by using (9) with identical \(F\) for \(Y\) and \(Y^*\), subtracting \(b\log t\) and taking limits.
For \(T=v(Yw)\), (9) has minimizing \(s=1\) since \(r(Yw)=b\le1\), by differentiation with respect to \(\log s\).
Thus \(\mathcal P(T)\ge\mathcal P(Yw)-49/2\).
Composition on supports gives
\[
 \mathcal P(L_j)=\mathcal P(Yw)-\mathcal P(T)\le49/2,\qquad
 \mathcal P(R_j)=\mathcal P(vY)-\mathcal P(T)\le49 .
\]
The inverse of \(L_j\) on supports is \(v\) restricted to the final space of \(Yw\).
Its squared norm for the trace inner product is \(b\) by freshness, giving \(L_-(L_j)\le b/2\).
For \(R_j^*\) the inverse is \(w^*\) restricted to the initial space of \(vY\).
The latter projection is over the subgroup generated by the old group before these two extensions and the entries of \(v\).
Under the quotient forgetting the last lamps this subgroup maps into the old group, which contains no nontrivial quotient of two distinct entries of \(w\).
Thus off-diagonal terms in the trace of \(w^*\mathbf1_{(0,\infty)}(|vY|)w\) vanish by Fourier support.
Again the trace is \(b\), proving the bounds.

For the positive version \(R_j=L_j^*\).
If \(\ell\le1\), \(L_j\) is the inverse on supports of \(vQ\), so use (10).
If \(\ell>1\), choose the unique \(\lambda>0\) such that
\[
                        \mathrm t\,Y(Y+\lambda I)^{-1}=1 .
\]
The left side decreases continuously from \(\ell\) to zero.
For \(t\ge1/\lambda\), the minimum in \(F_{Y^{1/2}}(t)\) is at \(s=1/(t\lambda)\) by its derivative in \(\log s\).
Thus (9) at \(1/\lambda\) and in the limit at infinity gives
\[
 \begin{split}
 \mathrm t\log(I+T/\lambda)&\le\mathrm t\log(I+Y/\lambda),\\
 \mathcal P(T)&\ge \log\lambda+\mathrm t\log(I+Y/\lambda)-49,\\
 \mathrm t\log(I+\lambda T^{-1})&\le49 .                                  \tag{13}
 \end{split}
\]
Here \(T\) has full rank one.
Let \(Q_1\) select the top unit of trace of \(Y\), set \(Y_2=(I-Q_1)Y\), and put \(a=\mu_Y(1)>0\).
Then
\[
 \mathrm t\,Y_2
   \le (a+\lambda)\int_1^\ell\frac{\mu_Y(x)}{\mu_Y(x)+\lambda}\,dx
   =(a+\lambda)\int_0^1\frac{\lambda}{\mu_Y(x)+\lambda}\,dx
   \le\lambda .
\]
Both \(B_2=vY_2v^*\) and \(Y_2v^*\) have trace norm at most \(\lambda\).
For \(B_2\) take the trace, and for \(Y_2v^*\) factor out \(Y_2^{1/2}\) and use Cauchy–Schwarz for the two factors, by polar identification and the trace inner product.

Write \(Z=Yv^*(T+\lambda I)^{-1}\).
We have
\[
 Q_1 Z=(v Q_1)^\dagger(T-B_2)(T+\lambda I)^{-1},\qquad
 (I-Q_1) Z=Y_2v^*(T+\lambda I)^{-1}.
\]
The second expression has \(L_+\le1\) by its trace norm.
The last two factors in the first expression give a contraction minus a matrix of trace norm at most one.
Its \(L_+\) is at most \(\log2+1\), since adding a contraction increases any singular value by at most one by the singular count comparison.
By (7) and (10) this gives \(L_+(Q_1 Z)\le25+\log2+1\).
Use (8) on the two orthogonal output blocks and then (7) and (13) on \(L_j=Z(I+\lambda T^{-1})\).
This gives \(L_+(L_j)\le25+2\log2+2+49<79\).
Applying (8) once more to the columns and rows proves the first line of (4), completing (12).

### Integrating the discrepancies

The difference \(X_{j-1}-A\) has rank at most \(j-1\).
Interlacing gives \(f_{X_{j-1}}(t)\ge f_A(j-1+t)\) on \(0<t<b_j\).
Applying (11) twice, to the column and then to the row, proves the first line of (3).
In the positive version apply (11) once to \(Y^{1/2}\) and double the logarithms.

Let \(T_\oplus\) be the diagonal matrix in (2).
By (2), (4) and (6), \(f_{T_\oplus}-f_A\) is absolutely integrable on \((0,r)\) and has integral \(-\mathcal P(L)-\mathcal P(R)\).
The pivot list in its given order is a rearrangement of \(f_{T_\oplus}\).
To justify taking its signed difference against \(f_A\), clip both functions to \([-N,N]\) before subtracting.
The signed integral stays equal for the two orderings.
In decreasing order it converges by domination.
In the given order its negative part has bounded integral by the first line of (3).
Both positive and negative parts of the clipped differences increase to their limits.
This proves absolute integrability and the identity
\[
         \sum_j\int_0^{b_j}\delta_j=-\mathcal P(L)-\mathcal P(R).
\]
Using (12) proves (3), including the absolute error by adding twice the negative part.
The assertion about Lipschitz functions follows pointwise.

For (5) apply the first step of the positive version to \(A^\dagger\).
Its log singular function is \(-f_A(r-t)\) almost everywhere.
When \(0<r\le1\), (3) suffices.
For \(r>1\) the negative part of the difference has integral at most \(50\).
To bound the signed integral first clip \(A^\dagger\) on its support as before, calling the result \(Y\), and set \(a=\mu_Y(1)\).
Use (9) on \(Y^{1/2}\) with \(s=1/(tra)\) for sufficiently large \(t\).
Subtract \(\log t\) and take the limit to obtain
\[
 \mathcal P(vYv^*)\le \log(ra)+\mathrm t\log(I+Y/(ra))
                   \le \int_0^1 f_Y(x)\,dx+\log r+1 .
\]
On the first unit use \(\log(1+\mu_Y/(ra))\le\log(\mu_Y/a)+1/r\) and on the rest use \(1/r\).
This bounds the absolute difference in integral by \(\log r+101\) for the clipped problem.
Rank convergence and Fatou prove (5).

### Applying the bounds

For \(A=B^*B\), \(f_A=2 f_B\).
Use the negative part function in (3).
At bounded size and coefficient sum \(L_+(B)\) is bounded, so the two finiteness comparisons follow.
One can test for vanishing at the next step after an invertible pivot, or stop as soon as the pivot is noninvertible, with a zero pivot omitted.
Formula (1) prior to this stopping point gives the asserted rational formulas.
For (5), the integral of the negative part on the bottom \(b\) units of \(A\) lies between \(L_-(A)/q\) and \(L_-(A)\) when \(r>0\), by monotonicity.
The case \(r=0\) contributes zero.

For minimality delete one nonempty column of \(B\), obtaining \(B'\).
The deletion strictly decreases the pair of C1311 after dropping empty rows, and also strictly decreases the sum of the two dimensions.
In the uniform problem use this argument separately on each matrix of the chosen sequence.
The bounded sizes and coefficient sums allow only finitely many smaller pairs, so \(L_-(B')\) is uniformly bounded there.
In the individual problem it is finite.
The rank drops by at most one, and \(\mu_{B'}\le\mu_B\) by restriction on the right.
Consequently the integral of the negative part for \(A\) on the first \((r-1)_+\) units is bounded by \(2L_-(B')\).
All stated earlier pivot intervals are contained there.
The first line of (3) transfers the bound to the pivots.

Finally \(r(B)=r(B^*B)\), so the assertion about fractional rank follows from \(b_q\) for \(r>0\).
Each extension preserves torsion-freeness by its abelian torsion-free kernel.
For a finitely generated recursively presented group the new presentation is again of this kind.
Introduce the finitely many lamp generators and enumerate the commutations between all translated lamp generators including translations that may coincide.
These generate exactly the restricted direct sum relations by moving all group letters to the right and collecting the lamps by site.
By [the universal embedding used in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), one finitely presented torsion-free group contains all these extensions up to embedding.
Coset decomposition preserves the singular distributions and all the affiliated calculations, giving the asserted scope for A0004.

## Current assessment

[Selected decision](#decision-reviewed-scalar-pivots)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:03 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar elimination, logarithmic error, estimates on the factors and the torsion-free tests. |
| argument | [Argument](#argument) | Relative logarithms on supports, one-row estimates, triangular decomposition and control of the two kinds of pivots. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | The rank and regularized logarithm of one Haar row on the wreath product. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Singular counts, interlacing and continuity used independently of the group hypotheses elsewhere there. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated matrix conventions and subgroup inclusions. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Polar identification and shears on support spaces. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 on the logarithmic ring in finite corners. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal embedding for recursively presented torsion-free groups only for the last application. |
| support | [C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) | The two minimality conventions. |
| support | [RTW25](../audits/literature/RTW25/readme.md#yin) | Comparison with the sharp geometric mean. The absolute bound needed here is proved directly. |

### Decision reviewed-scalar-pivots

| Field | Value |
| --- | --- |
| date | 2026-12-29T21:06 |
| status | proved |
| reason | The top spectral piece controls each decrease, and the triangular factors determine the total signed difference even when the input logarithms diverge. R2425 verifies both constructions, the shared row estimate and all applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Scalar elimination, logarithmic error, estimates on the factors and the torsion-free tests. |
| argument | [Argument](#argument) | Relative logarithms on supports, one-row estimates, triangular decomposition and control of the two kinds of pivots. |
| dependency | [C2449](Yin_C_A2449_v1.md#decision-reviewed-random-rows) | The rank and regularized logarithm of one Haar row on the wreath product. |
| dependency | [C2423](Yin_C_A2423_v1.md#singular-counts) | Singular counts, interlacing and continuity used independently of the group hypotheses elsewhere there. |
| dependency | [C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated matrix conventions and subgroup inclusions. |
| dependency | [C675](Yin_C_A0675_v1.md#maps-between-subspaces) | Polar identification and shears on support spaces. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 on the logarithmic ring in finite corners. |
| dependency | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universal embedding for recursively presented torsion-free groups only for the last application. |
| support | [C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) | The two minimality conventions. |
| support | [RTW25](../audits/literature/RTW25/readme.md#yin) | Comparison with the sharp geometric mean. The absolute bound needed here is proved directly. |
| review | [R2425](../audits/reviews/Yin_R_A2425_v1.md#finding) | Independent inspection of the full statement and proof, including both divergent tails and the input interfaces. |
