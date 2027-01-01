---
author: Yin
---

# Cubic covers with a uniform lower bound for every pair of distinct translates

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I developed this construction on 1 January 2027 UTC after the row selections of agent-S in [C2953](Yin_C_A2953_v1.md#selecting-the-rows).
Here I change the paths as well as both degree completions.
A fixed pair of consecutive equations then gives a norm bound independent of the translating element.
The square selections also have two-sided linear bounds near zero.

## Statement

### Starting graph

Let \(\Delta\) be a discrete group with free generators \(a,b\) of a free subgroup of rank two.
Suppose that, for \(t=a,b\),
\[
       t,\ s^{-1}t s\text{ freely generate whenever }
                           s\notin\langle t\rangle .                \tag{1}
\]
This holds in the actual groups of [C2929](Yin_C_A2929_v1.md#generators-in-an-amalgam) with \(b=b_1\) by [C2953](Yin_C_A2953_v1.md#commutators).
Torsion elsewhere is allowed.

Use the graph and trace conventions of [C1483](Yin_C_A1483_v1.md#graphs-and-traces).
Start with any \(n\)-square biadjacency \(A\), \(n\ge1\), on a bipartite multigraph of degrees two or three with connected regular \(\Delta\)-cover.
Every edge carries a single label in \(\Delta\), with coefficient one.
Use left convolution, the summed regular trace \(\mathrm t\), and \(\mathcal P\) for the integral of the logarithm on the positive singular values omitting the kernel.

### The changed graph

Fix an integer \(g\ge4\) and let \(l=l_g\) be the side size in [C2954](Yin_C_A2954_v1.md#statement).
There is a computable replacement \(Y\) of size \(m\) satisfying the following properties.
The new graph and its labels use only the incidence and label list, without any further equality tests.
Only \(a,b\) and the identity need to be added to the labels.

1. The graph is simple, connected, bipartite, cubic and of girth at least \(g\).
   The regular cover is connected.
   One has
   \[
        n\le m\le222(1+3l)n,\qquad
        \|Y\|\le3-\delta_g,\qquad
        Y=U(A\oplus I_{m-n})V .                                    \tag{2}
   \]
   The invertible changes \(U,V\) and their inverses have entries in \(\ell^1(\Delta)\).
   Every row and column has sum of entry norms at most \(C_g\).
   The changes and their inverses admit approximations by finite sums of group terms with error at most \(e^{-h}\) in these same row and column bounds, using at most \(C_g(1+h)^c\) terms per row and per column for \(h\ge1\), with an absolute integer \(c\).
   In particular the factorization preserves the kernel dimension and bounded invertibility.
2. If \(A,A^*\) have integral left inverses on every finite column restriction, then so do \(Y,Y^*\).
   Each restriction here keeps all the rows touched by the selected columns.
3. For each of \(Z=Y,Y^*\) and **every** \(s\ne e\) in \(\Delta\),
   \[
               Z^*Z+s^{-1}Z^*Zs\ge\delta_g I .                     \tag{3}
   \]
   The stack of \(Z,Zs\) admits a selection \(B_s\) of \(m\) rows with
   \[
   \begin{split}
           &\ker B_s=0,\qquad \mathcal P(B_s)\ge0,\\
           &C_g^{-1}u\ \le\ m^{-1}\mathrm t\mathbf1_{[0,u]}(|B_s|)
                                          \ \le C_g u
                                          \qquad(0<u\le1).          \tag{4}
   \end{split}
   \]
   Moreover \(B_s,B_s^*\) have the integral finite-column property of part 2, **without** any such hypothesis on \(A\).

The constants can be chosen effectively with \(C_g,\delta_g^{-1}\le\exp(C(l+1)^2)\) for an absolute \(C\).
In particular they do not depend on the input size or the choice of translates.
Multiplying on the right by a single group element gives the corresponding tests for any pair of distinct translates.
Neither the lower bound (3) nor the selection requires injectivity of \(A\).

## Argument

### Paths with two adjacent equations

Use an extra path at **each** edge of \(A\), of label \(\ell\).
From the old row toward the old column let the successive labels be \(d_1,\ldots,d_{25}\), each read in the operator direction from column to row.
Use \(d_1=1\) and the following pairs \((d_{2j},d_{2j+1})\) in order,
\[
 \begin{gathered}
     (1,1),(1,1),(1,\ell),(1,a),(1,a),(1,b),(1,b),(1,1),\\
                              (b,1),(b,1),(a,1),(a,1).
 \end{gathered}                                                     \tag{5}
\]
Write \(A_0\) for the resulting graph matrix.
The twelve new equations involve new column variables \(y_1,\ldots,y_{12}\) and the old endpoint \(y_{13}\), in the form
\[
                        d_{2j}y_j+d_{2j+1}y_{j+1}.
\]
The term entering the old row is \(d_1 y_1\).
Eliminating the internal variables gives the original term, since the sign is positive and \(d_1\prod_j(d_{2j}^{-1}d_{2j+1})=\ell\) in this order.
This keeps the transport too.
All internal pivots are group units and the operations and their inverses have absolutely bounded row and column sums by the fixed length and degrees, as in [C1483](Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths).
Every row in \(A_0\) has an identity incidence, including all old rows.

In particular the rows numbered \(4,5\) and \(6,7\) have coefficients \(1,a\) and \(1,b\) respectively.
For the adjoint, internal rows numbered by the former columns have successive coefficients \(d_{2j}^{-1},d_{2j-1}^{-1}\) when read back towards the old row.
Thus \(6,5\) and \(8,7\) give consecutive rows with coefficients \(1,a^{-1}\) and \(1,b^{-1}\), respectively.
Each listed consecutive pair uses three internal variables.

### The two completions

Match each internal pair of (5) with itself for the degree completion, then pair all remaining missing row incidences with missing column incidences.
The totals agree by counting edges.
For each match use the following version of [C2930's first block](Yin_C_A2930_v1.md#degree-completion-at-every-prime), with \(z=a\),
\[
         D_1(z)=
         \begin{pmatrix}
          0&0&0&1&z\\
          0&0&1&0&2\\
          0&1&1&1&0\\
          1&0&1&1&0\\
          z&2&0&0&0
         \end{pmatrix}.
\]
An entry two denotes two parallel edges carrying the identity.
Here \(\det D_1=(2+z)^2\) and its first diagonal cofactor is zero by C2930.
An identity path connects the first row and column through column four and row four.
Attach the first column to the matched row with label \(a,b\) on the first two pairs of each new path, respectively, and the identity on the other matches.
Attach the first row to the matched column by an identity.
The result \(A_1\) is cubic of size \(m_1\) with \(n\le m_1\le 6\cdot37 n\), since \(A_0\) has at most \(n+12\cdot3n\) rows and at most one deficit per row.
Every row of \(A_1\) still has an identity edge.

There are closed walks at the first two internal pairs with products \(a,b\) after choosing orientations, by the identity paths and identity matching edges.
They can be based together by an identity edge in (5).
Every vertex of \(A_1\) is at bounded distance from such a pair, with absolute bounds.
The cover is connected because the old paths give the old transports, the starting cover is connected, and all other vertices can be reached from old ones.

Now replace each edge of \(A_1\) by [the block \(D=D_0+zE\) of C2954](Yin_C_A2954_v1.md#statement), evaluated at \(z=a\).
Use its ports \(i,j\), determinant \(q\) and cofactor \(p\) as there.
Join column \(j\) to the old row with the old label and row \(i\) to the old column with an identity.
This gives \(Y\) of size \(m=m_1(1+3l)\).
All copies are disjoint.
The graph is simple and cubic, and a cycle is internal to one copy or crosses a copy between the ports, giving the girth.
A fixed path across the block changes transport along each old edge of label \(u\) to \(u a^d\), with one common integer \(d\).
The extra factors cancel in every traversal from an old row through an old column to another old row.
Thus old row-based closed walks keep their products, and the cover remains connected as in [C2930](Yin_C_A2930_v1.md#connectivity-walks-and-size).

Each vertex can now serve as the base of two walks of length at most \(R=O(l+1)\) with products conjugate by a common element to \(a,b\).
Indeed the paths within copies can be taken simple, and the earlier distance and walk bounds were absolute.
The [tree and energy estimates of C1483](Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends) give a gap from three for the selfadjoint bipartite adjacency and hence for \(\|Y\|\).
Explicitly the sum of the two squared differences on each fiber dominates \(4-2\sqrt3\) times the squared norm there.
By Cauchy–Schwarz the upper bound uses \(R\) times the sum of edge energies along the two paths.
An edge occurs for at most \(2\cdot3^{R+1}\) starting vertices and at most \(2R\) times for each start.
The resulting reciprocal gap is at most \(\exp(O(l+1))\).
The estimate on both sides of the spectrum uses the sign change on one part.

### Quantitative elimination

Write
\[
                        F=p(a)q(a)^{-1}
\]
and use it diagonally on old variables.
Both completion steps have the form
\[
              \begin{pmatrix} B&X\\ W&D'\end{pmatrix}
\]
with \(D'\) block diagonal.
The first has Schur complement \(A_0\) since its return entry is zero.
In the last, \(B=0\) and the complement is \(-A_1 F\).
The factor \(F\) occurs on the right because the only incoming attachment from the old columns is the identity.
For the adjoint one has \(-F^* A_1^*\).
The attaching matrices have row and column sums at most three in the entrywise \(\ell^1\) norms.

Here and below write \(K_g\) for computable bounds of the form \(\exp(O((l+1)^2))\) with absolute constants that may increase finitely many times.
The inverses of \(D_1,D,F\), and \(F\) itself, have row and column sums bounded by \(K_g\) in these norms.
We give details also for the stated approximation.
For the scalar polynomials \(f=2+z,p,q\), the proof of C2954 gives
\[
              2^{-7(l+1)^2}\le |f(z)|\le 3^{l+1}\qquad(|z|=1).
\]
Write \(M=3^{l+1}\).
In the formula
\[
        f^{-1}=\frac{\bar f}{M^2}
                   \sum_{j\ge0}(1-|f|^2/M^2)^j
\]
the \(j\)-th summand including the prefactor is Laurent of degree in either direction at most \((j+1)(l+1)\).
Its coefficient sum is at most \(\sqrt{2(j+1)(l+1)+1}\) times its supremum on the circle by orthogonality and Cauchy–Schwarz.
That supremum is at most \((1-\gamma)^j\) with \(\gamma=2^{-14(l+1)^2}/M^2\).
Consequently the tail from \(j=J\) costs at most \(K_g e^{-\gamma J/2}\), by summing the remaining geometric bound with the linear factor \(j+1\).
This gives a Laurent approximation of coefficient sum error \(e^{-h}\) and at most \(K_g(1+h)\) terms.
Evaluation at \(a\) does not increase these sums.
The adjugate formula now gives the asserted bounds and approximations for all the blocks, since each cofactor of the last block has coefficient sum at most \(3^l\).

Use the unit triangular eliminations with entries \(X(D')^{-1}\) and \((D')^{-1}W\), absorbing the invertible diagonal blocks and \(-F\) into the two changes in (2).
Together with (5) this uses an absolutely bounded number of products and additions, independently of the number of copies.
Both row and column sum bounds are submultiplicative.
The term counts per row and per column multiply at most under products.
Taking the individual errors at most \(e^{-h}/K_g\) with a large enough such bound, telescoping therefore proves all the claims for \(U,V\) and their inverses.
The bounds apply also to all coefficient \(\ell^p\) norms for \(1\le p\le\infty\), by the row and column sum inequality.

For part 2 use the equivalence with injection on finite vectors over every prime field by Smith normal form, and [the two polynomial eliminations in C2930](Yin_C_A2930_v1.md#two-polynomial-eliminations).
Paths (5) use only group pivots and hence preserve these injections in either orientation.
Both determinants and \(p\) remain nonzero in every prime characteristic and act injectively on finite vectors by the infinite cyclic orbits of \(a\).
These are exactly the inputs to those two eliminations with the zero return entry at the first step and the common entry at the second step.

### A lower bound on the full stack

For either \(Z\) and a vector \(x\) on its columns let
\[
                        \epsilon=\|Zx\|+\|Zsx\| .
\]
Use the old variables \(y\) on \(A_1\) or its adjoint, taken directly from \(x\).
The remaining variables are bounded in norm by \(K_g(\epsilon+\|y\|)\) using the private equations and the inverse of \(D'\).
The Schur complement equations follow by subtracting \(X(D')^{-1}\) times the private residuals from the old residuals, using the analogous formula for the adjoint.
For \(Z=Y\) we obtain
\[
                 \|A_1 F y\|+\|A_1 F s y\|\le K_g\epsilon .
\]
For \(Z=Y^*\) we remove the invertible factor \(F^*\) on the left and obtain
\[
                 \|A_1^* y\|+\|A_1^*s y\|\le K_g\epsilon .
\]
Apply the same elimination to the first completion with zero return entry.
Put \(P=F\) for the first orientation and \(P=I\) for the second.
For \(u\) the restriction of \(y\) to the variables of \(A_0\) in the chosen orientation and \(A'_0=A_0,A_0^*\), respectively, this gives
\[
       \|A'_0 P u\|+\|A'_0 P s u\|\le K_g\epsilon,\qquad
                   \|y\|\le K_g(\epsilon+\|u\|).                     \tag{6}
\]
Indeed the first completion bounds the private part of \(P y\) by its residual and the size of \(P u\), and \(P\) has bounded inverse.

If \(s\notin\langle a\rangle\), take \(t=a\) for \(Y\) and \(t=a^{-1}\) for \(Y^*\).
At the two consecutive equations of (5) with coefficients \(1,t\), remove \(P\) on the left of those equations alone since it commutes with \(t\).
Apply these equations to \(v=u\) and to \(sv\).
If \(s\in\langle a\rangle\setminus\{e\}\), take \(t=b\) or \(b^{-1}\), respectively, and use the other two consecutive equations.
Here \(s\) commutes with \(P\), so use \(v=P u\) and \(s v\).
In both cases the sum of squared residuals in those equations over all the paths is bounded by \(K_g^2\epsilon^2\).

For three successive variables \(v_1,v_2,v_3\) in any one such pair of equations, put \(L=ts-st\).
Subtract \(s\) times each equation from its translated version to bound \(L v_2,L v_3\).
Also \(L t v_3=L(v_2+t v_3)-L v_2\), with \(\|L\|\le2\).
Consequently \(\|L v_3\|^2+\|L t v_3\|^2\) is bounded by an absolute multiple of the four squared residuals added together.

By (1), \(t,s^{-1}t s\) freely generate, also when the inverse letter is used.
So do \(t,h=t^{-1}s^{-1}t s\), by replacing the second generator by its product on the left with the inverse first generator.
Then \(h,t^{-1}ht\) freely generate by reducing alternating powers in \(h,t\).
Since \(L=st(h-1)\), the tree estimate of C1483 gives
\[
            \|L v_3\|^2+\|L t v_3\|^2
                         \ge(4-2\sqrt3)\|v_3\|^2 .
\]
Thus one internal variable of \(P u\) on **every** path is controlled in summed squared norm by \(K_g^2\epsilon^2\), using \(\|P\|\le K_g\) also in the first case.
Now propagate along that path in both directions using the ordinary residuals of \(A'_0 P u\).
Each internal equation uses two unitaries, so either neighboring value costs at most the other norm plus the norm of the residual.
The number of steps is at most twelve.
This controls the internal variables and the column endpoint of each path, the old row endpoint in the adjoint.
All old variables occur and the internal equations on different paths are disjoint.
After summing, \(\|P u\|\le K_g\epsilon\).
By (6) and the earlier private bound, \(\|x\|\le K_g\epsilon\).
This gives (3) after squaring and adjusting the constant.

### Selecting rows outside the cyclic subgroup

We prove (4) and the finite-column assertion by a more specific version of the row selections in C2953.
For \(s\notin\langle a\rangle\) keep all private rows of the final blocks in \(Z\), omitting all \(m_1\) old rows.
For \(Y\) choose one block per old column.
For \(Y^*\) choose one per old row on one of the specified identity edges of \(A_1\).
In the chosen orientation each such block has private equations of the form
\[
                     D' w+e_{i'} x ,
\]
where \((D',i',j')=(D,i,j)\) or \((D^*,j,i)\), and \(x\) is the corresponding old variable.
The term \(x\) has identity label by the choice in the adjoint case.
Since \(E\) in the final block is a permutation matrix, choose the row in which the marked letter \(t=a^{\pm1}\) occurs at column \(j'\).
Include the row of \(Zs\) there and subtract \(s\) times the private row.
It gives exactly
\[
                              (ts-st)w_{j'} .
\]
This change and its inverse are shears of uniformly bounded norm, and each uses only integral entries.
Eliminating the blocks in the original orientation gives one pivot per old variable equal to \(-(ts-st)F\), and in the adjoint the factor is \(F^*\) in place of \(F\).
The full logarithm is therefore
\[
                        3m_1\,\ell(q)+m_1(\ell(p)-\ell(q))\ge0 ,       \tag{7}
\]
where \(\ell\) is the mean log modulus on the unit circle.
Indeed \(ts-st\) is a unitary times a binomial in an infinite-order element as above, so its singular law is that of \(|1-z|\) for uniform \(z\) on the circle.
Use [C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates) for the integral polynomials and the binomials and [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for triangular elimination and multiplication.
All eliminations keep the binomial in the final diagonal block, with no division by it.

For finite vectors in any prime characteristic the binomial acts injectively by its infinite orbits.
Thus in the kernel of this selection the chosen coordinates \(w_{j'}\) vanish.
Multiplying the private equations by the adjugate gives \(p x=0\) or \(p^* x=0\) on each old variable, so all vanish and then so do all private variables by the determinant.
In the adjoint of the selection, private blocks without an extra row have zero field by their adjoint determinants.
The other private fields \(u\) satisfy
\[
                      (D')^*u=-e_{j'}(ts-st)^*y ,
\]
with \(y\) the extra row variable.
At the old variable there is just one chosen block with the identity attachment, so \(u_{i'}=0\).
The adjugate now gives \(p^*(ts-st)^*y=0\) or \(p(ts-st)^*y=0\).
This forces each \(y=0\) and then all \(u=0\).

### Selecting rows for powers of the first letter

Take \(s=a^j\ne e\).
In either orientation keep the rows of \(Z\) except the \(n\) original rows of \(A\) in that orientation, which are the original columns for \(Y^*\).
For \(Y\) mark one path (5) at each original column and for \(Y^*\) one at each original row.
Use the \(b\)-edge at \(d_{13}\) in each of these paths.
The path has an internal equation with that label and the identity and the matched completion edge there has identity label.
Write \(L=bs-sb\) for the first orientation and \(L=b^{-1}s-sb^{-1}\) for the adjoint.
Both differences have the same binomial law as before by (1).

* For \(Y\) include the row of \(Ys\) at the indicated internal row of \(A_1\) and subtract \(s\) times its retained row.
  This leaves \(L\) on the outgoing port of the marked edge only, since the two other labels are identities.
  After private elimination all \(m_1\) columns of the remaining equations carry the common right factor \(F\), with an overall sign change.
  Removing it gives the retained rows of \(A_1\) and an extra equation \(L x\) for the old variable at the marked column of this internal edge.
* For \(Y^*\) take the row of \(Y^*s\) at port \(j\) in the final block of that edge and subtract \(s\) times its retained row.
  Since \(D^*\) commutes with \(s\), this leaves exactly \(L x\) on the old variable at the marked row of the edge.
  The other \(m_1-n\) old equations after elimination are the retained rows of \(A_1^*\), each multiplied on the left by \(-F^*\).
  Only these rows need the left factor removed.

Call the resulting matrix of size \(m_1\) in the appropriate orientation \(B_0\).
Its extra equations use only path variables.
Eliminating the five by five blocks gives no correction.
In the remaining ordinary equations all internal path equations are retained.
Eliminate these by their unit pivots.
The marked variable is then a signed group multiple of its original column endpoint variable, or of its original row endpoint variable in the adjoint.
Thus the last \(n\) pivots have the form \(L u\) for signed group units \(u\).
All old endpoint equations had been omitted.
This proves injectivity and gives full logarithm
\[
             3m_1\,\ell(q)+j_0(\ell(p)-\ell(q))+2k_1\log 2\ \ge0,     \tag{8}
\]
where \(j_0=m_1\) for \(Y\), \(j_0=m_1-n\) for \(Y^*\), and \(k_1\) counts the five by five blocks.
Their determinant is \((2+z)^2\).
Every step apart from the terminal pivots uses bounded invertibles.

### Finite vectors in the second selection

Fix any prime field.
First \(B_0,B_0^*\) are injective on finite vectors.
For the five by five blocks, every finite solution has zero return at the first port since the determinant acts injectively and the first cofactor is zero.
In either orientation the attachments transmit only through these ports.
This reduces both kernel tests to the path equations with the extra rows, or to the adjoint of that matrix.
The integral unit changes used to eliminate the internal variables give in either case the binomials and signed group units, or their adjoints.
They act injectively on finite vectors.
This proves the assertion for \(B_0,B_0^*\).

For completeness consider the last blocks before taking any rational factors out.
Index columns of \(A_1\) by \(c\), rows by \(r\), and its edges by \(\alpha\) from \(c(\alpha)\) to \(r(\alpha)\) with label \(u_\alpha\).
All references to the selection below are after the integral subtractions.

For \(Y\) the last private equations are
\[
           D w_\alpha=-e_i x_{c(\alpha)}.
\]
Thus \(q(w_\alpha)_j=-p x_{c(\alpha)}\).
By injectivity of \(q\) all returning values on a column agree.
The vector of returns is killed by \(B_0\), including the extra equations, so all returns are zero.
Every column occurs, so \(x=0\) by injectivity of \(p\) and then all \(w_\alpha=0\).
For the adjoint of the selection write \(X\) for the matrix from the outgoing ports to the retained and extra old equations.
The map \(X\) on the list **constant on edges of each column** is \(B_0\).
For old equation variables \(y\) the adjoint private equations give
\[
                 D^* w_\alpha=-e_j (X^*y)_\alpha .
\]
The old column equations sum the \(i\)-coordinates to zero per column.
Applying \(q^*\) gives \(-p^* B_0^*y=0\), with \(p^*\) acting separately at each coordinate.
It follows that \(y=0\) and then all private variables vanish.

For \(Y^*\) let \(R\) take just the retained rows in \(A_1^*\), and write \(J_0\) for the extra rows on old variables, so \(B_0=\binom{R A_1^*}{J_0}\).
Now
\[
              D^* w_\alpha=-e_j u_\alpha^{-1}x_{r(\alpha)}.
\]
Summing the returning \(i\)-coordinates over edges at each retained column and applying \(q^*\) gives \(-p^* R A_1^*x=0\).
Together with \(J_0x=0\) this gives \(B_0x=0\) and hence all fields vanish.
In the adjoint of this selection use \(y\) for the retained rows and \(z\) for the extras.
The private equations are \(D w_\alpha=-e_i(R^*y)_{c(\alpha)}\).
The \(j\)-coordinates agree on each column as before and are zero on omitted columns.
Write the vector of their common values as \(R^*v\).
The remaining equations are \(A_1 R^*v+J_0^*z=0\), so \(v,z=0\) by injectivity of \(B_0^*\).
The equations with \(p,q\) then give \(y=0\) and vanishing private variables.
This proves every finite-column assertion after using Smith normal form.

### Linear bounds for the selections

In (7) and (8) the selected matrix differs by left and right invertible changes from a diagonal sum of identities and \(h\) copies of the corresponding \(L=ts-st\), where \(h=m_1\) or \(h=n\), respectively.
The changes and their inverses have Hilbert norms bounded by \(K_g\).
Indeed the initial row subtractions use distinct retained rows within each selection.
Each elimination is simultaneous on disjoint blocks with uniformly bounded attachment degrees.
The extra coefficients have norm at most two, the path lengths are fixed, and the factors \(F,F^*\) and their inverses have the stated bounds.
Removing the signed group factors at the terminal pivots is unitary.
Thus only an absolute number of bounded changes in sequence is used, and no inverse of a binomial is used in the changes.

For \(0<v\le1\) the mass of \(|1-z|\le v\) on the circle is \(2\arcsin(v/2)/\pi\), between two absolute positive multiples of \(v\).
Moreover \(h/m\ge 1/(222(1+3l))\).
Use the two-sided [singular comparison of C1483](Yin_C_A1483_v1.md#matrix-comparison) with the stabilized binomials.
For a lower bound use threshold \(u/K_g\), and for an upper bound use \(K_g u\) while it is below one and otherwise the whole mass.
This proves (4) with constants of the claimed form.
All the estimates and choices admit effective bounds by the given finite constructions.

## Current assessment

[Selected decision](#decision-reviewed-pair-gaps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform gap for every pair in both orientations, a square selection with linear mass at zero, integral inverses on finite columns and bounded changes of variables for arbitrary starting covers satisfying (1). |
| argument | [Argument](#argument) | Consecutive equations on each edge, cyclic elimination with quantitative finite approximations, free commutators and selection arguments including the separate adjoint finite-vector computations. |
| dependency | [C2953](Yin_C_A2953_v1.md#decision-reviewed-square-selections) | Free pair property for the actual amalgams of C2929 and the two earlier types of row selection. |
| dependency | [C2954](Yin_C_A2954_v1.md#decision-reviewed-circle-block) | Last block, permutation of marked positions, primitive polynomials and bounds on the circle. |
| dependency | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | First polynomial block variant, transport, finite column criterion and both stages of elimination. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Path changes, adjacency energy with the regular free tree estimate and the two-sided comparison of singular laws. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular elimination and full logarithmic multiplicativity. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle integrals for the pivots. |
| support | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | The amalgams to which (1) applies. |

### Decision reviewed-pair-gaps

| Field | Value |
| --- | --- |
| date | 2027-01-01T20:54 |
| status | proved |
| reason | The two internal equations give uniform control in both orientations and the norm estimates for elimination depend only on girth. R2946 verifies the gap, the two types of square selections and their adjoint tests at every prime, including the multiplicative singular comparison without inverting a binomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform gap for every pair in both orientations, a square selection with linear mass at zero, integral inverses on finite columns and bounded changes of variables for arbitrary starting covers satisfying (1). |
| argument | [Argument](#argument) | Consecutive equations on each edge, cyclic elimination with quantitative finite approximations, free commutators and selection arguments including the separate adjoint finite-vector computations. |
| dependency | [C2953](Yin_C_A2953_v1.md#decision-reviewed-square-selections) | Free pair property for the actual amalgams of C2929 and the two earlier types of row selection. |
| dependency | [C2954](Yin_C_A2954_v1.md#decision-reviewed-circle-block) | Last block, permutation of marked positions, primitive polynomials and bounds on the circle. |
| dependency | [C2930](Yin_C_A2930_v1.md#decision-reviewed-cubic-template) | First polynomial block variant, transport, finite column criterion and both stages of elimination. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Path changes, adjacency energy with the regular free tree estimate and the two-sided comparison of singular laws. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular elimination and full logarithmic multiplicativity. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle integrals for the pivots. |
| support | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | The amalgams to which (1) applies. |
| review | [R2946](../audits/reviews/Yin_R_A2946_v1.md#finding) | Independent review of the entire statement and argument, all graph and analytic estimates, the two orientations and integral inverses on finite columns. |
