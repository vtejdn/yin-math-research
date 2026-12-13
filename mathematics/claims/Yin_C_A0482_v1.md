---
author: Yin
---
# A fixed integral word matrix for small positive singular values of linear circuits over group rings

This project deduction was developed for Yin by the delegated researcher on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#current-question).
The aim is to vary both the matrix size and the labels in an integral group ring while retaining one word matrix of bounded coefficient norm.
We quantify the loss of trace from each set of auxiliary coordinates.
The construction uses torsion.

## Statement

For a square matrix \(A\) over the integral group ring of a discrete group \(G\), use left convolution and the sum of the group traces on the matrix diagonal.
Write
\[
 b_A(u)=\operatorname{Tr}_G\mathbf1_{(0,u]}(|A|),\qquad
 L(A)=\int_{(0,1]}-\log t\,d\operatorname{Tr}_G\mathbf1_{[0,t]}(|A|)
      =\int_0^1 b_A(u)\,\frac{du}{u}.
\]
The last equality follows by nonnegative integration.
In the [omitted-zero convention](../tasks/Yin_T_A0006_v2.md#contract), \(\mathcal P_G(A)>-\infty\) exactly when \(L(A)<\infty\).

Take \(A\in M_k(\mathbb ZG)\), \(k\ge1\).
We allow either of the following choices of \(n\).

* If the sum of absolute coefficients in each row and in each column is at most three, take \(n=k\).
* Suppose a linear circuit with \(s\) gates computes \(x\mapsto Ax\).
  Each gate adds at most two signed left translates by group elements of inputs or earlier gate values.
  It may output zero, and each of the \(k\) final outputs selects one input or gate value, with repetition allowed.
  Take \(n=2k+3s\).

Put
\[
 \begin{split}
 d&=\max(1,\lceil\log_2 n\rceil),\qquad D=2^d,\\
 m&=\left\lceil\log_2(8d^2+16d+5)\right\rceil,\qquad
 M=2^{\lceil\log_2 m\rceil},\\
 H(n)&=4D\,2^m M
    =O\big(n\log^2(2+n)\log\log(4+n)\big).
 \end{split}
\]

Write \(F_{91}\) for the free group on 91 letters.
There is one \(Y\in M_{8192}(\mathbb Z F_{91})\) with sum of absolute coefficients at most \(98304\), independent of every preceding choice, such that for each input there is a group with a marking of length 91 satisfying
\[
                         b_{Y}(2u)\ \ge\ H(n)^{-1}b_A(u)
                         \qquad(u>0).                              \tag{1}
\]
Here and below \(Y\) in a spectral formula denotes its evaluation.
The marking may contain identities or repetitions.
The construction works for singular \(A\) and allows a kernel of \(Y\) even if \(A\) is invertible.
In particular
\[
                         L(Y)\ \ge\ \frac{L(A)-k\log 2}{H(n)}.    \tag{2}
\]

It follows that across all discrete groups, individual determinant class for all integral matrices is equivalent to the existence of an absolute finite \(C\) such that
\[
                         L(A)\le C H(n)                             \tag{3}
\]
for every input above.
One may even test just the first choice of \(n\).
A violation by unbounded ratios \(L(A)/H(n)\) gives an injective positive integral Gram matrix of determinant zero over a finitely generated group.
The existence of \(C\) and any numerical bound for it remain open here.

## Argument

In outline, we first limit each row and column to three terms.
A finite group represents the resulting coordinates, and short words read prescribed group elements at these coordinates.
Permutations then cost a quadratic number of steps in the number of address bits.
We store the steps in a second finite group and read their coefficients with a shorter computation.
A third finite group and two kernel projections implement that computation with a fixed number of equations.
We count the trace at each stage using the original group trace.

### Positive singular values under elimination

Work in matrices over a finite tracial von Neumann algebra, with summed trace, also on corners without renormalizing.
For
\[
                 W=\begin{pmatrix}D_0&C_0\\ B_0&J\end{pmatrix}
\]
suppose \(J\) has closed range, \(C_0\ker J=0\) and \(\operatorname{ran} B_0\subseteq\operatorname{ran} J\).
Let \(J^\dagger\) be the inverse from \(\operatorname{ran} J\) to \((\ker J)^\perp\), extended by zero on the orthogonal complement of the range.
Set \(Z=D_0-C_0J^\dagger B_0\).
Then
\[
                       b_W(u)\ge b_Z(u).                            \tag{4}
\]
Indeed the graph of \(x\mapsto-J^\dagger B_0 x\) over the spectral subspace of \(|Z|\) for \([0,u]\), together with \(0\oplus\ker J\), has dimension \(\operatorname{Tr}\mathbf1_{[0,u]}(|Z|)+\dim\ker J\).
Projection from the graph onto its first coordinate has a bounded inverse, so polar decomposition gives equality of the two dimensions.
On the indicated sum \(W\) has output \((Zx,0)\), of norm at most \(u\) times the input norm.
The [spectral dimension comparison in C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) bounds the dimension of this sum by \(\operatorname{Tr}\mathbf1_{[0,u]}(|W|)\).
At \(u=0\) the sum is the whole kernel of \(W\), by solving the second equation.
Subtraction gives (4).

In particular we can insert into a finite system a calculation \(y=P x\) with \(P\) the projection onto the kernel of a closed-range operator \(K\).
Use the two new variables \(w,y\) with equations
\[
                  KK^*w=Kx,\qquad y=x-K^*w.                         \tag{5}
\]
Eliminate \(w\) first.
The range condition holds since \(\operatorname{ran} KK^*=\operatorname{ran}K\), and all occurrences of \(w\) outside that equation use \(K^*w\), which kills \(\ker KK^*\).
The result is the desired equation since \(x-K^*w\) belongs to \(\ker K\) and \(K^*w\) is orthogonal to that kernel.
This calculation is valid also inside a larger system with feedback through \(x,y\).
Each occurrence uses its own \(w\).
Ordinary equations computing intermediate values in order have identity pivots.
All these eliminations obey (4).

### Reduction to three terms in each row and column

For the circuit choice of \(n\), introduce variables for all gate values.
For every use of a variable, including each final output, introduce a fresh copy.
For each variable with at least one use, impose that its first copy equals it and every later copy equals the preceding copy.
Use the designated copies in the gate equations and output rows.
There are at most \(2s+k\) copies.
The \(k\) inputs and outputs, together with the gate and copy variables and their defining equations, give a square matrix of size at most \(2k+3s\).
Each row has at most three signed terms.
Each original variable occurs at most in its defining equation and the equation for its first copy.
Each copy occurs in its defining equation, its designated use and at most one subsequent copy equation.
The definitions are acyclic, so eliminating the gate and copy variables by (4) gives \(A\).

For either choice, pad the resulting matrix by an identity block to size \(D\).
Call the result \(B\).
Then \(b_B(u)\ge b_A(u)\).
View each signed term as an edge from a column to a row, with multiplicity.
Color the edges greedily with five colors, since each edge has at most two other edges at each end.
Within a color, extend the partial matching arbitrarily to a permutation and assign weight zero to each added edge.
Consequently \(B\) is the sum of five products of a permutation matrix with a diagonal matrix whose entries are zero or signed group elements.

### Reading a list of group elements by binary addresses

Here is the common group construction, adapting the [free lists in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
Let \(H\) be a group and \(K_0\le H\).
Let \(g_i\in H\) centralize \(K_0\), for all binary strings \(i\) of a fixed length \(l\).
In \(H\times F(a_0,a_1,x)\) choose the distinct positive words \(w_i\) in \(a_0,a_1\) specified by the strings and put
\[
                        c_i=w_i x w_i^{-1}.
\]
Either reading order for the bits works provided it is fixed.
The \(c_i\) freely generate a subgroup, since between successive nonzero powers of \(x\) after collecting like indices the intervening \(w_i^{-1}w_j\) is nontrivial.
Projection to the free factor shows that the \(g_i c_i\) also freely generate a subgroup.
Both subgroups commute with \(K_0\) and meet it trivially, again by this projection.
Thus there is an isomorphism between their direct products with \(K_0\), fixing \(K_0\) and taking \(c_i\) to \(g_i c_i\).
Adjoin a stable letter \(h\) implementing it, so
\[
                         h c_i h^{-1}c_i^{-1}=g_i.                  \tag{6}
\]
For finitely many lists we may use the same three free letters and adjoin one stable letter per list in succession.
All previous groups embed by the [HNN normal form](Yin_C_A0377_v3.md#normal-form-source).
When the labels include a central involution in \(K_0\), the stable letters fix the involution and (6) conjugates the free \(c_i\) to the specified products.

Throughout, subgroup inclusions preserve the trace and spectral measures of the original operators by the decomposition into right cosets.
In particular, after all constructions we may pass to the subgroup generated by the actual marking.

### Representing the coordinates and the diagonal operations

Label the \(D\) coordinates by \(i\in\mathbb F_2^d\).
Take the finite group \(K_d\) given by an elementary abelian group with basis \(z,Z_1,\ldots,Z_d\) and a semidirect action of the elementary abelian group with basis \(X_1,\ldots,X_d\).
Conjugation by \(X_j\) fixes \(z\) and takes \(Z_h\) to \(z^{\delta_{jh}}Z_h\).
These commuting involutive automorphisms define the action.
Write
\[
           p=(1-z)/2,\qquad
           p_i=p\prod_{j=1}^d \frac{1+(-1)^{i_j} Z_j}{2},
           \qquad X^i=\prod_{j=1}^d X_j^{i_j}.
\]
The orthogonal projections \(p_i\) sum to \(p\) and each has trace \(1/(2D)\) by the identity coefficient.
Conjugation by \(X^i\) takes \(p_j\) to \(p_{i+j}\).
Thus \(X^i p_0 (X^j)^{-1}\) are matrix units with unit \(p\).
On \(p\), \(X_h\) flips bit \(h\) without any extra multiplier, by multiplication of these units.
Over \(G\times K_d\) we get a copy \(\Phi\) of \(M_D(\mathcal N(G))\) in the \(p\)-corner with trace equal to the summed trace divided by \(2D\).
Indeed the factors commute and their traces multiply, and off-diagonal matrix units have trace zero.

Apply (6) to \(H=G\times K_d\) and \(K_0=K_d\).
Each list used here consists of \(g_i\) in \(G\times\langle z\rangle\), so the centralizing hypothesis holds.
The free letters and all the stable letters commute with \(K_d\).
For a letter of \(w_i\) specified by bit \(j\), use the operator
\[
                  a_0(1+Z_j)/2+a_1(1-Z_j)/2 .
\]
On \(p_i\) it acts by the requested letter.
For an inverse use the corresponding inverse letters.
Consequently the word in (6) implements the diagonal with entries \(g_i\) in \(4d+4\) factors.
Each factor has coefficient norm at most two and is a sum of at most four signed group terms divided by two.
On \(p\), the label \(z\) represents the scalar \(-1\).

Use two variables per color, starting with \((u,0)\).
First apply one list to the first variable to insert the required signed labels, taking the identity at missing edges.
Then copy the first variable into the second, apply a list of signs to the second variable and replace the pair by \((u+v,0)\), using \(u,v\) for the current values.
The signs are positive on the required edges and negative on the missing ones.
The resulting first variable is twice the desired weighted diagonal applied to the original input.
We divide by two once, at the sum over colors.

### Permutations and the number of steps

Every permutation of the \(d\)-bit strings is a product of \(2d-1\) layers, each flipping a specified bit on a selection of pairs that differ in that bit.
This is the routing property of the Beneš network.
For attribution, we inspected [Charles Leiserson, MIT 6.895, Fall 2003, Lecture 17, Section 3, Theorem 4, pp. 17-3 to 17-4](https://ocw.mit.edu/courses/6-895-theory-of-parallel-systems-sma-5509-fall-2003/283e951cf53450e9879bc1fd2cf01366_lecture17.pdf#page=3), including the alternating routing argument.
Here is the proof with the bit order explicit.

For \(d=1\) the assertion is immediate.
For larger \(d\), pair the inputs, and likewise the outputs, by the first bit.
Connect input pairs to output pairs by the requested matches.
The resulting degree-two bipartite multigraph consists of even cycles, allowing two parallel edges.
Color the edges on each cycle alternately by zero and one.
The first layer sends each input to the first bit given by its edge color.
The last layer restores the prescribed first output bit.
Within each color the remaining \(d-1\) bits require a permutation.
Apply induction simultaneously in both halves, using the same bit order \(2,3,\ldots,d,\ldots,3,2\) with the middle bit used once.
Adding the two outside layers gives the count.

For a layer with flip \(X_j\), use a sign list equal to \(-1\) on the pairs chosen to flip and \(+1\) elsewhere.
Copy the input into the second variable, apply the list to that variable, then send the pair to
\[
                        ((1+X_j)u/2+(1-X_j)v/2,\,0).
\]
On each input coordinate this keeps \(u\) or sends it to \(X_j u\), as prescribed.
These operations and the two diagonal operations give, simultaneously for five colors, lists of two-by-two matrices with
\[
                  (4d+4)+2d(4d+6)=8d^2+16d+4
\]
steps per color.
All their entries on \(p\) can be written as one half of a sum of four group elements.
Indeed each is a sum of zero, two or four signed terms divided by two, using two equal terms for an undivided group element.
Supply cancelling pairs where needed and absorb negative signs by the central \(z\).
The sum \(u+v\) used to suppress missing edges keeps this number of terms even.
Pad with identity steps up to \(T=2^m-1\), writing the matrices in time order as \(R_{t,i}\) for \(0\le t<T\), \(1\le i\le5\).
From this point \(i\) indexes colors.
For \(e=(1,0)^{\mathsf T}\), the identity on the \(p\)-corner is
\[
             \frac12\sum_{i=1}^5 e^*R_{T-1,i}\cdots R_{0,i}e
                               =\Phi(B).                            \tag{7}
\]

### Storing all steps on a cyclic orbit

Let \(H_1\) be the group just constructed, in which \(z\) remains central.
Use (6) again on \(H_1\) with \(K_0=\langle z\rangle\), fresh free letters \(a_0,a_1,x\) and length \(m\).
We specify 81 lists below, all indexed by the same \(m\)-bit strings.
Write \(h_j\) for the corresponding stable letters.
In this larger group \(z\) is still central.
This second use permits entries from \(H_1\) acting on the data coordinates, since they only need to commute with \(z\).

Take a separate direct factor \(E\rtimes\mathrm{GL}(E)\) with \(E\) elementary abelian of rank \(m\).
Denote the character projections by \(f_y\), indexing characters by \(y\in\mathbb F_2^m\).
Explicitly \(f_y=2^{-m}\sum_{\alpha\in E}(-1)^{y\cdot\alpha}\alpha\) in dual bases, so each has trace \(2^{-m}\).
The linear group acts by all linear changes of \(y\) under conjugation, since inverse transpose is a bijection of this group.
Choose \(S\) of order \(T\) acting on the nonzero \(y\)'s as a single cycle, ordered \(y_0,\ldots,y_{T-1}\).
Indeed identify the character space with the field of order \(2^m\) and multiply by a generator of its multiplicative group.
The roots of \(X^{2^m}-X\) in a splitting field form such a field by the Frobenius identity and the nonzero constant derivative.
For cyclicity we use the statement checked in [The Stacks Project, Fields, Section 9.18, Tag 09HY](https://stacks.math.columbia.edu/tag/09HY) for this finite field.
Choose also a linear map \(\sigma\) rotating the bits so that successive first bits read all bits in order and \(\sigma^m=1\).

For each of the five colors and each of the four matrix positions take four lists, with the labels just prescribed at \(y_t\).
At the zero string take \(1,z,1,z\), giving the zero entry on \(p\).
Use the last list for a sign equal to \(+1\) at \(y_0\) and \(-1\) elsewhere, represented by \(1,z\).
For a list \(j\) with group labels \(g_{j,y}\) let
\[
                        D_j=\sum_y f_y g_{j,y}.
\]
Thus on \(p\) the last list gives \(P=(1+D_{81})/2=f_{y_0}\).
Write \(Q=S^{-1}PS=f_{y_{T-1}}\) on this corner.
The other 80 lists give \(R_i=\sum_t f_{y_t} R_{t,i}\) there, each entry one half of a sum of four \(D_j\)'s.

Use the size-eleven matrix with scalar top left block and five blocks of size two,
\[
 \mathcal B=
 \begin{pmatrix}
  0 & (\tfrac12 e^* S Q R_i)_{i=1}^5\\
  (P e)_{i=1}^5 & \displaystyle\bigoplus_{i=1}^5
                                  (I-S R_i(I-Q))
 \end{pmatrix}.                                                    \tag{8}
\]
The lower left is a block column and the upper right a block row.
On \(p\), \(S R_i(I-Q)\) advances by one step, vanishing on the last state and on the zero string.
Its \(T\)-th power is zero, so the five diagonal blocks are invertible there.
Starting in \(P\), the geometric inverse accumulates the successive partial products on the successive time states.
The factor \(Q R_i\) selects the last state and applies its matrix.
The final \(S\) returns to \(P\).
All time translations commute with the data group and \(S^T=1\), so there is no remaining group multiplier.
By (7) the Schur complement equals \(-P\Phi(B)\) on \(p\), including zero on the other time states.
Thus by (4) and the two trace normalizations,
\[
                  b_{\mathcal B|_p}(u)\ge
                     \frac{b_B(u)}{2D\,2^m}.                        \tag{9}
\]
We use the original trace on the corner, and the zero block on the other time states contributes no positive singular values.

### Reading the 81 lists with a fixed number of equations

The sums in \(D_j\) still use a varying number of terms.
Let \(Z\in E\) represent the first bit, so \(Z f_y=(-1)^{y_1}f_y\).
For the fresh free letters put
\[
              C=\sigma\big(a_0(1+Z)/2+a_1(1-Z)/2\big).
\]
Then \(C^m=\sum_y f_y w_y\), with \(w_y\) the product of the selected letters in reverse reading order because of left multiplication.
Choose this order in the second use of (6).
The identity follows by rotating the \(m\) bits once around the cycle and using \(\sigma^m=1\), including for strings of shorter period.

Introduce a last independent finite group, the upper unitriangular three-by-three matrices over \(\mathbb Z/M\mathbb Z\).
Let \(U,V,\zeta\) be the elementary matrices with the additional entry one in positions \((1,2),(2,3),(1,3)\), respectively.
Then \(UV=\zeta VU\), \(\zeta\) is central, and \(U,V,\zeta\) each have order \(M\).
Work on the central projection
\[
                      \Omega=(1-\zeta^{M/2})/2
\]
of trace \(1/2\).
Put \(\Pi_j\) equal to the kernel projection of \(1-\zeta^{-j}U\).
On \(\Omega\), the \(\Pi_j\) for \(0\le j<M\) form a partition into orthogonal projections.
In fact each eigenvalue of \(\zeta\) there is a primitive \(M\)-th root since \(M\) is a power of two.
On a joint eigenspace of the commuting unitaries \(\zeta,U\), the eigenvalue of \(U\) is a unique power of that root.
The commutation relation gives \(V\Pi_j V^{-1}=\Pi_{j+1}\) with indices modulo \(M\), hence \(\operatorname{Tr}(\Omega\Pi_j)=1/(2M)\).

Set \(\Pi_*=\Pi_{m-1}\) and put on \(\Omega\)
\[
 \begin{split}
 J&=1-VC(1-\Pi_*),\\
 W&=V^{1-m}C\Pi_* J^{-1}\Pi_0 .
 \end{split}                                                       \tag{10}
\]
The operator \(VC(1-\Pi_*)\) has zero \(M\)-th power since \(C\) commutes with the last finite group and the cyclic advance is cut at \(\Pi_*\).
On \(\Pi_0\) the geometric inverse in (10) is the sum of \(V^j C^j\) for \(0\le j<m\).
Only \(j=m-1\) survives \(\Pi_*\), so \(W=\Pi_0 C^m\).
The possibly large power \(V^{1-m}\) is one group label in the marking.

Replace \(D_j\) throughout (8) by
\[
             h_j W x W^* h_j^{-1} W x^{-1} W^*.                    \tag{11}
\]
On \(\Omega\) this equals \(\Pi_0 D_j\), since \(W x W^*\) there is \(\Pi_0\sum_y f_y c_y\) and (6) applies separately at each \(y\).
After substitution the resulting matrix on \(p\Omega\) is reduced by \(\Pi_0\), and its restriction there is the original (8) on \(p\) tensored with \(\Omega\Pi_0\).
Thus the further loss in (9) is precisely the factor \(1/(2M)\) on this copy.

### The fixed word matrix and its coefficient bound

We now specify a fixed linear system for (8) after substitution.
We use its equations as rows, with every term moved to the left.
The 91 letters are
\[
       a_0,a_1,x,\ h_1,\ldots,h_{81},\
       S,\sigma,Z,\ U,\ \zeta^{1-m}U,\ V,\ V^{1-m}.                 \tag{12}
\]
The two composite labels in (12) are individual entries of the marking, including when evaluating at different \(m\).
For instance \(V^{m-1}\) is represented by the inverse of the last formal letter.
The original data letters occur only in the relations specifying the lists, so no additional data letters enter the word matrix.

Use (5) for each application of \(\Pi_0,\Pi_*\), with \(K=1-U,1-\zeta^{1-m}U\), respectively.
Both have closed range because their defining unitaries have finite order.
The following equations implement \(\eta=W\xi\) with six additional variables, counting the two variables in (5) for each projection,
\[
              r=\Pi_0\xi,\qquad a=\Pi_* t,\qquad
              t=r+VC(t-a),\qquad \eta=V^{1-m}C a.
\]
For \(\eta=W^*\xi\) use nine variables,
\[
 \begin{split}
   s_0&=C^*V^{m-1}\xi,\qquad r=\Pi_*s_0,\qquad
   a=C^*V^{-1}t,\qquad b=\Pi_*a,\\
   t&=r+a-b,\qquad \eta=\Pi_0 t .
 \end{split}
\]
After (5) the equations for \(t\) reduce to \(Jt=r\) and \(J^*t=r\), respectively.
Thus these are valid eliminations on \(p\Omega\) by (10).
Each use of (11) has two \(W\)'s, two \(W^*\)'s and four single group multiplications, each of the latter using one variable with its defining equation.
It therefore adds \(2\cdot6+2\cdot9+4=34\) variables.

Expand (8) using \(I-SR_i+SR_i Q\) for the diagonal blocks.
Compute each occurrence separately, from right to left within a product, using fresh variables.
Leave the outermost \(S\) of each product as a group coefficient in the row of (8).
There are 50 entry occurrences of \(R_i\), ten above and forty below.
There are 30 occurrences of \(Q\), ten above and twenty below, and five of \(P\) in the left column.
Each entry of \(R_i\) takes four applications of (11) and one variable for their halved sum.
Each \(P\) takes one application of (11) and one variable for the halved sum with the input.
Each \(Q\) takes the same and two further variables for the multipliers \(S,S^{-1}\).
There are \(50\cdot4+30+5=235\) applications of (11).
The size including the eleven original equations is
\[
                  11+50+30\cdot3+5+235\cdot34=8146 .
\]
Pad by identity rows and columns to size 8192.
This describes one formal matrix up to fixed ordering of labels, rows and columns, for which one may use the displayed order and increasing indices.

The coefficients of every row have denominator dividing two and total absolute sum at most six.
For (5) use \(\|K\|_{\ell^1}\le2\) and \(\|KK^*\|_{\ell^1}\le4\).
For \(t=r+VC(t-a)\) use \(\|C\|_{\ell^1}\le2\), and the other intermediate rows obey the same bound by their formulas.
In (8) the first row has ten half-weight terms.
Each other row has at most one \(P\)-term, one identity term and four further terms, all of weight one after naming the intermediate values.
Doubling the whole matrix gives the asserted integral word matrix \(Y\) with coefficient sum at most \(12\cdot8192\).
The bound applies even before any extra cancellations in an evaluation.

For the comparison discard the identity padding, then restrict the undoubled system to \(p\Omega\), which reduces every coefficient since both projections are central.
Discarding its orthogonal complement can only lower the mass on \((0,u]\).
Eliminate the auxiliary variables of (5), then the calculations in (10) and (11), and then the intermediate products of (8).
In the first elimination the free kernel variables from (5) count equally at each \([0,u]\) and at zero by (4).
All remaining intermediate eliminations have invertible pivots on the indicated corner.
After these eliminations restrict to \(\Pi_0\) as justified following (11).
This order does not require the advance \(V\) itself to preserve \(\Pi_0\).
Using (9), the trace factor \(1/(2M)\) and the final doubling gives (1).
The subgroup generated by (12) is finitely generated, with the same spectral measures.

### The logarithmic consequence

Integrating (1) for \(0<u\le1/2\) gives (2), since \(b_A(u)\le k\).
Suppose the ratios \(L(A)/H(n)\) are unbounded.
Then \(L(Y)\) is unbounded on the markings just constructed since \(k\le H(n)\).
Choose evaluations with \(L(Y)\ge4^j\) for \(j\ge0\).
The [interval construction in C448, (1) and (7)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) applies to these markings with torsion by the [order-two case of C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero).
It gives one integral matrix with infinite \(L\) since \(\sum_j 2^{-j-2}4^j=\infty\).
The scale cost in C448 is finite for this fixed template.
The [unconditional exact-nullity supplement in C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) then gives the injective Gram matrix assertion, passing to its finitely generated support subgroup if necessary.
No assumption of a jump or of a kernel-free evaluation of (8) is used.

Conversely, each integral matrix has a finite circuit by expanding its coefficients.
Even a bound only for the first choice implies individual finiteness by the reduction to three terms per row and column and (4).
This proves the equivalence.
For example one may take \(s\le k+\|A\|_{\ell^1}\) by starting each output at zero and appending one signed translate per unit of coefficient magnitude.
For a term with coefficient \(c\ne0\), start with its signed translate and use at most two further gates per remaining binary digit of \(|c|\), doubling and possibly adding the original signed translate.
One further gate appends this term to its output sum.
For [C478](Yin_C_A0478_v1.md#statement) or [C480](Yin_C_A0480_v1.md#statement) one still needs a circuit cheap enough compared with the total logarithmic loss.
A polynomial upper bound on the number of terms alone does not establish that comparison.

## Current assessment

[Selected decision](#decision-reviewed-fixed-template)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:19 |
| status | open |
| reason | The fixed system, the comparison through the kernel projections and the trace and coefficient costs await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed word matrix, positive singular values, linear circuit bound and equivalence in the class allowing torsion. |
| argument | [Argument](#argument) | Reduction to five permutations, two uses of free lists, finite time registers, elimination and logarithmic consequences. |
| dependency | [C448, dimension comparison](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality for the graph subspace in (4). |
| dependency | [HNN embedding](Yin_C_A0377_v3.md#normal-form-source) | Diekert and Weiß, arXiv v3, base group embedding for the two uses of (6), accepted at statement level. |
| dependency | [The Stacks Project, Tag 09HY](#storing-all-steps-on-a-cyclic-orbit) | Cyclicity of the multiplicative group of the finite field supplying the operator on time states, used at statement level. |
| dependency | [C448, (1)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | One integral matrix from any sequence of markings of the fixed template. |
| dependency | [C448, (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration with summable weights and a finite rescaling cost. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Application with torsion allowed and unconditional replacement of an individual divergence by an injective Gram example. |
| support | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Free lists and prescribed multipliers as motivation for (6). |
| support | [Leiserson, Lecture 17, Theorem 4](#permutations-and-the-number-of-steps) | Attribution for the Beneš permutation routing argument included here. |

### Decision reviewed-fixed-template

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:38 |
| status | proved |
| reason | The routing and the two successive time registers realize one fixed integral matrix. The trace losses give the stated circuit criterion and its converse in the class allowing torsion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed word matrix, positive singular values, linear circuit bound and equivalence in the class allowing torsion. |
| argument | [Argument](#argument) | Reduction to five permutations, two uses of free lists, finite time registers, elimination and logarithmic consequences. |
| dependency | [C448, dimension comparison](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality for the graph subspace in (4). |
| dependency | [HNN embedding](Yin_C_A0377_v3.md#normal-form-source) | Diekert and Weiß, arXiv v3, base group embedding for the two uses of (6), accepted at statement level. |
| dependency | [The Stacks Project, Tag 09HY](#storing-all-steps-on-a-cyclic-orbit) | Cyclicity of the multiplicative group of the finite field supplying the operator on time states, used at statement level. |
| dependency | [C448, (1)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | One integral matrix from any sequence of markings of the fixed template. |
| dependency | [C448, (7)](Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration with summable weights and a finite rescaling cost. |
| dependency | [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Application with torsion allowed and unconditional replacement of an individual divergence by an injective Gram example. |
| support | [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Free lists and prescribed multipliers as motivation for (6). |
| support | [Leiserson, Lecture 17, Theorem 4](#permutations-and-the-number-of-steps) | Attribution for the Beneš permutation routing argument included here. |
| review | [Independent finding R424](../audits/reviews/Yin_R_A0424_v1.md#fixed-word-matrix-finding) | Complete comparison including elimination at a singular pivot, both clock normalizations, template size, coefficient count and the two determinant-class implications. |
