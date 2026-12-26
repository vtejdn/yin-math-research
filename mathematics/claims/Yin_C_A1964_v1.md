---
author: Yin
---

# Finite rank after summing commutators forces finite-dimensional coefficient functions

Start with the complete Schur tensors of a smallest noninteger rank matrix, if one exists.
One can multiply every nonzero scalar coefficient independently by a bounded function of the relative position.
For the witnesses constructed below on a product with a free group, finite ordinary rank of the **sum** of commutators is equivalent to each of those functions being a matrix coefficient of a finite-dimensional unitary representation.
In particular it already implies finite ordinary rank of every primitive.
Without the restriction to nonzero positions there is still an exclusion for functions vanishing at infinity.
This addresses the possibility of cancellation left open in [C1945](Yin_C_A1945_v1.md#the-cost-of-truncating-the-full-tensors).

On 26 December 2026 UTC a delegated researcher for Yin developed the two lists, independent translates on a free factor, the exclusion for functions vanishing at infinity and the argument with a single absolutely summable multiplier on the original group.
I checked the construction and replaced the free group multipliers by ones representing arbitrary finite sums.
I added the recovery of the finite-dimensional functions and the support minimum used for it.
The research concerns [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#route) and the paired witnesses in [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

Suppose a finitely generated torsion-free group \(G\) has a group-ring matrix of noninteger rank.
Take one of least sum of its sizes at the canonical trace, with matrix traces summed on the diagonal.
Subject to that minimum, minimize the total number of nonzero complex coefficients, counting different matrix positions separately.
After one common left translation of its rows the matrix is \(B=\sum_{g\in S} B_g\lambda_g\), with \(e\notin S\).
We construct the two lists \(X,Y\) below and a bounded invertible multiplier \(h\).
Write
\[
 X_h=hX,\qquad Y_h=Yh^*,\qquad
 K_g^A(\alpha,\beta)=X_h(\alpha) A_g(\alpha\beta^{-1})Y_h(\beta^{-1}),
 \qquad
 R_A=\sum_{g\in S}[\rho_g,K_g^A].                                      \tag{1}
\]
Here \(\rho_g\delta_\beta=\delta_{\beta g}\) and \(\lambda_g\delta_\beta=\delta_{g\beta}\).
The lists evaluated at group elements denote Fourier coefficients, and \(A_g\) are bounded functions with values in \(M_n(\mathbb C)\) on the acting group.
Each \(K_g^A\) is Hilbert–Schmidt by square summability of the two lists.
Allow a second independent family \(C\) and put
\[
                       R(A,C)=R_A-R_C^* .
\]
This covers independent changes in the reversed terms since
\(-[\rho_g,K_g^C]^*=[\rho_{g^{-1}},(K_g^C)^*]\).
For the ordinary paired tuple with a common scalar multiplier \(f(\alpha\beta^{-1})\), take \(A_g(d)=f(d)B_g\) and \(C_g(d)=\overline{f(d^{-1})} B_g\).

* On \(\Gamma=G\times F\), for a finitely generated free group \(F\), a **single** \(h\) in the bounded part of the actual star-regular closure of \(\mathbb C\Gamma\) gives
  \[
       A_g,C_g\in c_0(\Gamma,M_n(\mathbb C)),\qquad
       \operatorname{rank}_{\mathbb C} R(A,C)<\infty
                    \quad\Longrightarrow\quad A=C=0.                  \tag{2}
  \]
  The entries of \(B\) and its full kernel are extended from \(G\), with unchanged trace.
  Minimality is used only on \(G\).
  More precisely, for this same \(h\) impose the following support condition **instead of** vanishing at infinity.
  Each entry of \(A_g,C_g\) at a zero position of \(B_g\) vanishes identically.
  For all bounded functions on the remaining positions, the following are equivalent.

  1. \(R(A,C)\) has finite ordinary rank.
  2. Each scalar function occurring in \(A,C\) is a coefficient of a finite-dimensional unitary representation of \(\Gamma\).
  3. Every \(K_g^A,K_g^C\) has finite ordinary rank.

  In 2 the dimension needed for any one function is at most \(2n^3(1+|S|)^3\operatorname{rank}_{\mathbb C} R(A,C)\) if the rank is finite, allowing dimension zero for the zero function.
  In particular this applies to a common scalar function, and does not require the two families to be paired.
* On \(G\) itself, fix a finite set \(E\subset G\) and an integer \(m\ge1\).
  There is an \(h\in\mathbb CG\), arbitrarily close to the identity in the sum of absolute coefficients, such that every nonzero pair supported in \(E\) gives ordinary rank at least \(m\).
  The same holds for any prescribed compact family of nonzero pairs in the supremum norm on \(c_0\), with factors still in the original star-regular closure.
  If one allows \(h\) in \(\ell^1(G)\), a single invertible \(h\) gives (2) on \(G\) itself, even for infinite supports.

In each construction the constant choice \(A_g=B_g\) gives the nonzero rank-one boundary \(R_B\), and \(R(B,B)\) gives the paired boundary.
Thus even subtracting the original boundary or adding any finite-rank correction cannot restore finite rank in (2) for a nonzero family.
The statement concerns these particular witnesses.
It gives no positive lower bound on the Hilbert–Schmidt error.

## Argument

### The full kernel and the two lists

Let \(M=\mathcal N(G)\) and use affiliated products in \(L^0(M)\).
By [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) the original matrix \(B^0\) is square of size \(n\), with full kernel projection \(P\) of trace \(0<a<1\).
Take the pivot and Schur data of [C1945](Yin_C_A1945_v1.md#the-individual-ranks-in-the-scalar-construction),
\[
 B^0=\begin{pmatrix}D&b\\r&d\end{pmatrix},
 \qquad L=(-rD^{-1},1),\qquad U=\binom{-D^{-1}b}{1},
 \qquad x=d-rD^{-1}b,\qquad z=x^\dagger,\quad q=zx,\quad p=1-q .
\]
For \(n=1\) take \(x=B^0\) and \(L=U=1\).
In both cases \(\tau(p)=a\) by block elimination.
Set
\[
 c=\left(1+\sum_i (zL_i)(zL_i)^*+\sum_i(U_i p)^* U_i p\right)^{-1},
 \qquad X^0=czL,\qquad Y=Upc .
\]
The two sums are supported on \(q,p\), respectively.
Thus \(c\) commutes with both projections and is positive and injective.
Multiplication on both sides of the expression for \(c^{-1}\) by \(c\) bounds all \(X_i^0(X_i^0)^*\) and \(Y_i^*Y_i\) by \(c\).
This choice of the inverse as in [C1057](Yin_C_A1057_v1.md#polynomial-systems-with-coefficients-in-the-actual-closure) keeps the entries in the bounded part of the star-regular closure.
Also \(qX^0=X^0,\ Yp=Y,\ B^0Y=0\).
The last entry \(pc\) has right support \(p\), so the range projection of \(Y\) has trace \(a\).
It is therefore exactly \(P\).
The entries of \(Y\) are independent over \(\mathbb C\), since a constant row killing them kills \(P\), excluded by [C912 (1)](Yin_C_A0912_v1.md#a-single-family-of-translates) at one site.

The entries of \(X^0\) are linearly independent over \(\mathbb C\) by the unit calculation for \(L\) in C1945, or by \(z\ne0\) at size one.
Choose \(\ell\in G\) and set
\[
 B=\lambda_\ell B^0,\qquad S=\ell\,\operatorname{supp}B^0,\qquad
 X=X^0\lambda_{\ell^{-1}} .
\]
Take \(\ell\) so that \(e\notin S\) and
\[
 \operatorname{span}\{X_i\}_i\ \cap\
 \operatorname{span}\{X_j\lambda_g:j\le n,\ g\in S\}=0 .              \tag{3}
\]
Indeed the second space is fixed, generated by \(X_j^0\lambda_s\) for the original labels \(s\).
The first list has fixed positive definite Gram matrix and its projections onto the second space tend to zero as \(\ell\) leaves finite sets, by weak convergence of translates of square summable vectors.
The group is infinite since the trivial group has integer ranks.

The new Schur scalar is \(\lambda_\ell x\), its relative inverse is \(z\lambda_{\ell^{-1}}\), and its left and right lists before clearing are \(\lambda_\ell L\lambda_{\ell^{-1}}\) and \(U\).
Thus the direct tensor calculation in [C157 v2](Yin_C_A0157_v2.md#a-direct-normalized-identity-from-the-rational-scalar) and C1945 gives
\[
                  R_B=(hcq)P_e(pc h^*) ,                             \tag{4}
\]
where \(P_e\) is the site projection onto \(\mathbb C\delta_e\).
Indeed the two factors in each primitive are those of \(X B_g\) paired with \(Y\) over the column index, and \(h,h^*\) commute with right translations.
The outside factors in (4) are nonzero and have product zero.
For an invertible \(h\) the paired version uses the same left and right denominators \(hc,ch^*\) with numerators \(hcp,pc h^*\).
Thus \(R(B,B)\) equals \(hc P_e pc h^*-hcp P_e ch^*\), as required for the displayed equation in the Task.
After adjoining extra generators use zero primitives at unused labels.

### What vanishing for independent translates would imply

For matrices \(A_g(d)\) on \(G\), define
\[
 \begin{split}
 \Phi_A(t,y;x,v)=\sum_{g\in S}\big(
 &X(xg^{-1}) A_g(tg^{-1}y^{-1})Y(v)\\
 &-X(x) A_g(tg^{-1}y^{-1})Y(g^{-1}v)\big).
 \end{split}                                                         \tag{5}
\]
Suppose this is zero for every \(t,y,x,v\in G\).
Using (3) on the variable \(x\) and independence of the \(X_i\), then using the full range projection of \(Y\), gives
\[
 \sum_g A_g(tg^{-1}y^{-1})\lambda_g Y=0,
 \qquad
 \sum_g A_g(tg^{-1}y^{-1})\lambda_g P=0
                           \qquad(t,y\in G).                          \tag{6}
\]

For \(A_g(d)=f(d)B_g\) the last equation at \(t=e\), read at the output site \(y^{-1}\), gives \(B M_f P=0\), where \(M_f\) acts by scalar site multiplication on each coordinate.
The actual relative inverse gives \((I-P)M_fP=0\).
For \(f\in\ell^2(G)\) the squared Hilbert–Schmidt norm of this corner equals
\[
 \frac12\sum_g\|P_g\|_{\rm HS}^2\sum_x |f(x)-f(gx)|^2 ,
\]
by equality of the two off-diagonal squared norms for a normal Hilbert–Schmidt multiplier and the entries of its commutator with \(P\).
This is the complementary diagonal compression of [C1893 (1)](Yin_C_A1893_v1.md#statement), with scalar injectivity also following from [C935 (3)](Yin_C_A0935_v1.md#a-torsion-free-group).
Some nonidentity \(P_g\) is nonzero by the noninteger trace.
Its infinite order forces \(f=0\).
Passing from the finite equations to this complementary corner would fail for a proper subprojection in place of the full kernel.

For arbitrary \(A_g\in c_0(G,M_n(\mathbb C))\), (6) also forces \(A=0\).
Let \(J\) be the normal subgroup of elements with finite conjugacy class.
It is abelian by torsion-freeness and the [finite conjugacy argument in C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection), which shows that commutators in each finitely generated subgroup of \(J\) have finite order.
Fix \(g_0\in S,\ d\in G\) and set \(y=d^{-1}t g_0^{-1}\).
Then the arguments in (6) are \(t g^{-1}g_0 t^{-1}d\).

Choose \(t\) along a sequence so that all conjugates of the finitely many \(g^{-1}g_0\notin J\) escape every finite set simultaneously.
For this, in the direct sum of the permutation representations on their infinite conjugacy classes, take the tuple of the indicated point masses.
The least norm point of its closed convex orbit hull is invariant, hence zero, since there is no nonzero invariant square summable vector on an infinite transitive set.
Testing convex combinations against the tuple of indicators of a fixed finite set gives a translate avoiding that set in every component.
Exhaust \(G\) by finite sets.
The same avoidance can exclude any finite set of choices of \(t\) by also including the corresponding images of one point mass, and if the list is empty one may take any escaping sequence.

Pass to a subsequence so that the other conjugates are constant.
In the limit (6) gives \(\sum_{g\in S\cap g_0 J}D_g\lambda_g P=0\) with \(D_{g_0}=A_{g_0}(d)\).
Each adjoint row relation is supported on the right coset \(Jg_0^{-1}\).
By [C912 (1)](Yin_C_A0912_v1.md#a-single-family-of-translates) the projected coordinate vectors there are independent on every finite set, including when \(n=1\).
All \(D_g\) vanish, proving the assertion.

### Recovering all entries on the original support

For coordinate rows and columns write \(X_i,Y_j\) for the corresponding operators.
Let \(\mathcal E\) be the span of \(X_i,X_i\lambda_g\) and \(\mathcal V\) the span of \(Y_j,\lambda_gY_j\), \(g\in S\).
Fix a basis in each space.
Denote their respective dimensions by \(r,s\), both at most \(n(1+|S|)\).
In \(\mathcal E\otimes_{\mathbb C}\mathcal V\) consider the tensors
\[
           D_{gij}=X_i\lambda_g\otimes Y_j-X_i\otimes\lambda_g Y_j .
\]
I claim that those indexed by \((B_g)_{ij}\ne0\) are independent.

Indeed, write a relation with coefficients \((T_g)_{ij}\) zero outside those positions and put \(T=\sum_g T_g\lambda_g\).
By (3) the two parts of the sum vanish separately, so independence of the two lists \(X,Y\) gives
\[
                       X T=0,\qquad T Y=0,\qquad T P=0 .
\]
For each row \(i\), its entries in \(T\) are a common scalar multiple of the corresponding row of \(B\).
Otherwise there are two different ratios on that row.
Subtracting the respective multiples of the row of \(B\) gives two rows annihilating \(P\), both with strictly fewer coefficients, whose difference is a nonzero multiple of the original row.
The other \(n-1\) rows of \(B\) have rank \(n-1\) by minimality, since this rank is integral and at least \(n-a-1>n-2\).
They have a common kernel of trace one.
The original row acts nontrivially on that kernel, so at least one of the two shorter rows does too.
Replacing the original row with it yields rank strictly between \(n-1\) and \(n\), since the new matrix still kills \(P\).
This contradicts the support minimum, which is unchanged by the row translation or by permutations used for the pivot.

Thus \(T=\operatorname{diag}(b_i)B\) for scalars \(b_i\).
Every affiliated row annihilating the first \(n-1\) columns of \(B\) is its own last entry times \(\lambda_\ell L\lambda_{\ell^{-1}}\), by the invertible pivot.
This holds also for \(n=1\).
Both \(X\) and \(X\operatorname{diag}(b_i)\) annihilate those columns, so the latter equals \(b_n X\).
But \(X B=(0,\ldots,0,cq)\) and \(X T=0\).
Thus \(b_n=0\), and \(X_i\ne0\) forces every \(b_i=0\), proving independence.

### Two arbitrary multipliers in the coefficients of a single operator

Take \(\Gamma=G\times F\), with a free group on the following finite alphabet.
Use a letter \(j\) as separator, another as terminal letter, a letter for each element of a fixed finite symmetric generating list of \(G\), and eight initial letters specifying a choice of one of two sums and a coefficient in \(\{1,-1,\mathrm i,-\mathrm i\}\).
All symbols are distinct, using separate positive letters even for mutually inverse group elements.
Elements of \(G\) and \(F\) are identified with their copies in \(\Gamma\).
Group operators and projections from \(G\) act on every \(F\)-coordinate with unchanged trace, and \(\Gamma\) is torsion-free.

A block is one initial letter, any positive word on the generating list, then the terminal letter.
A concatenation \(z\) of blocks specifies \(H(z),K(z)\in\mathbb Z[\mathrm i]G\) by adding in the designated sum the product of the indicated group elements times the designated coefficient.
All pairs of such finite sums occur.
Use the empty word for two zero sums if needed.
For a small positive rational \(\delta\), define
\[
        h=1+\sum_{u,z}
             \delta^{|u|+1+|z|}\lambda_{u j z}
                            \big(H(z)q+K(z)p\big),                    \tag{7}
\]
where \(u\) ranges over reduced words not ending in \(j^{-1}\), including the empty word, and \(z\) over concatenations as above.
The displayed words are reduced and the last occurrence of \(j\) gives a unique cut.
The norms of the two sums in each coefficient are at most \(|z|\), so absolute convergence and \(\|h-1\|<1\) follow for small \(\delta\) from the exponential bound on word counts.

To check membership in the star-regular closure, the sum of \(\delta^{|u|}\lambda_u\) is rational by a finite matrix recording the last letter.
For example, index by the letters and inverses, take the row of \(\delta\lambda_b\) at \(b\), the matrix with entry \(\delta\lambda_b\) at \((a,b)\) when \(b\ne a^{-1}\) and zero otherwise, and the column indicating \(b\ne j^{-1}\).
Sandwich the inverse of the identity minus this matrix between the row and column, and add one.
All such inverses here are in the division closure entrywise, by ordinary block elimination with pivots close to the identity for small \(\delta\).
Indeed the matrices have value the identity at zero before elimination, and there are only finitely many pivots.

Let \(D_0\) be the sum of \(\delta^{|z|}\lambda_z\) on single blocks, and \(D_H,D_K\) the corresponding sums weighted on the right by \(H(z),K(z)\), respectively.
These too are rational.
For the middle word use the geometric series on the sum of \(\delta\lambda_b\) over generating letters, or of \(\delta\lambda_b\lambda_{g_b}\) when recording the image \(g_b\) in \(G\).
Use the selected initial letters with their scalar coefficients for the weighted sums, and all initial letters with coefficient one for \(D_0\).
Since \(G,F\) commute in the product, the series over all concatenations weighted by \(H(z)\) is
\((1-D_0)^{-1} D_H (1-D_0)^{-1}\), by marking one contributing block.
Likewise for \(K\).
Multiplying the prefix sum by \(\delta\lambda_j\) and these two series with their respective final projections gives \(h-1\).
This proves the assertion, including bounded invertibility of \(h\) in the actual closure.

### The rank of the matrix of tensor coefficients

Use \(t,y\in G\) and \(w,v\in F\).
Write
\[
       \mathcal D_A((t,w),(y,v))=
          \sum_{g,i,j} (A_g(tg^{-1}y^{-1},wv^{-1}))_{ij}\,D_{gij} .
\]
Let \(R(A,C)\) for (7) have ordinary rank at most \(k\).
Then **every scalar coordinate** of \(\mathcal D_A\) in the tensor basis gives a matrix of rank at most \(2rsk\), meaning that bound on all finite submatrices.
The same is true of \(\mathcal D_C\).

To prove this fix any two finite lists of rows and columns.
Choose a positive letter other than \(j\) and append a long power of it, followed by \(jz\), on the right of every \(w,v\).
Choose the power longer than all the original words, so the new \(j\) is never cancelled and (7) applies with the prescribed \(z\) at every new site.
All \(wv^{-1}\) are unchanged.
Divide each row and column by \(\delta\) to the length of its new reduced free word.
These operations give a submatrix of rank at most \(k\) after rescaling, with entries
\[
           M_{H,K}(A)((t,w),(y,v))
                      -\overline{M_{H,K}(C)((y,v),(t,w))},
\]
where \(H=H(z), K=K(z)\) and \(M_{H,K}(A)\) applies the functionals
\[
          U\longmapsto (HU)(t),\qquad V\longmapsto (V K^*)(y^{-1})
\]
to the two factors of \(\mathcal D_A\).
In fact \(qX=X,\ pX=0,\ Yp=Y,\ Yq=0\), and each commutator in (1) samples the same displacement in both its entries.
Replacing \(H\) by \(\mathrm i H\) separates the two terms by linear combination, so \(M_{H,K}(A)\) has rank at most \(2k\).
This bound holds for every \(H,K\in\mathbb CG\), by clearing rational denominators in both multipliers and then using continuity of all minors.

Choose \(r\) multipliers \(H_l\) such that at every indicated row the first \(r\) functionals form a basis of \(\mathcal E^*\).
For each fixed site \(t\), the map \(H\mapsto[U\mapsto(HU)(t)]\) is onto this dual, since testing all group letters reads every Fourier coefficient.
Choose a finite-dimensional space of multipliers large enough for surjectivity at each of the finitely many sites.
The finitely many determinants for the choice of a basis are nonzero polynomials on tuples from that space, so their product is not identically zero.
Choose \(s\) multipliers \(K_m\) for the columns in the same way, using \(K_m^*\) as variable.

The block matrix of all \(M_{H_l,K_m}(A)\) has rank at most \(2rsk\) by adding the individual block ranks.
Group the rows by their original sites and the columns likewise.
At each site apply the inverse change of coordinates for its basis of functionals.
This gives the block matrix of \(\mathcal D_A\) in the original bases with the same rank bound.
Each scalar coordinate matrix is a submatrix.
The claim for \(\mathcal D_C\) follows from \(R(C,A)=-R(A,C)^*\).

### From ordinary rank to finite-dimensional representations

Under the support condition, independence of the corresponding \(D_{gij}\) allows each coefficient to be selected by a linear functional on \(\mathcal E\otimes\mathcal V\).
Such a functional is a sum of at most \(\min(r,s)\) products of functionals.
Each product compresses the block matrix on its two sides, so the scalar kernel
\[
                        f(tg^{-1}y^{-1},wv^{-1})
\]
has rank at most \(2rs\min(r,s)k\) for the corresponding function \(f\) in \(A\) or \(C\).
Permuting the rows gives the same bound on \([f(\alpha\beta^{-1})]_{\alpha,\beta\in\Gamma}\).
Thus the space of right translates of \(f\) has at most this dimension, since linear independence on any finite list of functions can be tested on a finite set.

Right translations \(T_b f(x)=f(xb)\) act on this finite-dimensional space by isometries of the supremum norm.
There is an invariant inner product.
Indeed the matrices of the translations and their inverses are uniformly bounded in Euclidean norm by equivalence of norms.
The closed convex hull of \(T_b^*T_b\) is compact and uniformly positive.
Congruence by the translations preserves this hull and determinant, since all integral powers of a translation are bounded and hence its determinant has modulus one.
The unique maximizer of the logarithm of determinant gives the desired form.
Strict concavity follows by conjugating one endpoint of a segment to the identity and diagonalizing the other, then using strict concavity of the scalar logarithm.
Evaluation at the identity now realizes \(f\) as a coefficient of a finite-dimensional unitary representation.

Conversely, any such function at \(\alpha\beta^{-1}\) is a finite sum of products of bounded functions of \(\alpha\) and of \(\beta\).
Multiplying the two square summable lists in (1) by those bounded factors gives finite-rank primitives.
Finite rank of the primitives implies finite rank of their commutator sum.
This proves all three implications and the dimension estimate.

### Vanishing at infinity without the support condition

Suppose \(A_g,C_g\) all vanish at infinity on the product.
Fix \(t,y\) and a scalar coordinate of \(\mathcal D_A\).
Its matrix on \(F\) is of the form \(b(wv^{-1})\) for \(b\in c_0(F)\).
Finite rank forces \(b=0\).
Indeed if \(b(w_0)\ne0\), take rows \(w_0 j^{Nl}\), columns \(j^{Nl}\) on any number of indices \(l\) and let \(N\) tend to infinity.
The matrices tend to the nonzero scalar diagonal, contradicting a fixed rank bound.
Thus \(\mathcal D_A\) vanishes identically.
For each fixed \(D=wv^{-1}\) evaluate its factors at \(x,v'\in G\) by Fourier coefficients.
The resulting zero expression is (5) with \(A_g(d)\) replaced by \(A_g(d,D)\).
These functions lie in \(c_0(G,M_n(\mathbb C))\), so the argument following (6) gives \(A=0\).
The same reasoning gives \(C=0\), proving (2).

### A single absolutely summable multiplier on the original group

Temporarily use independent \(h,k\in\mathbb CG\) on the left and right.
Write \(R^{h,k}(A,C)\) for the sum formed using the entries
\[
 (hX)(\alpha)A_g(\alpha\beta^{-1})(Yk^*)(\beta^{-1})
 \quad\text{and}\quad
 (hY^*)(\alpha)C_g(\beta\alpha^{-1})^*(X^*k^*)(\beta^{-1})
\]
with commutators at \(g\) and \(g^{-1}\), respectively.
The sum is linear in \(h\) and conjugate linear in \(k\).
At \(k=h\) it is \(R(A,C)\).

Fix \(g_0\in S,\ d\in G\) and a matrix entry \(i,l\).
Take an escaping sequence of sites \(t\) as in the conjugacy avoidance proof, with \(y=d^{-1}t g_0^{-1}\).
Thus \(y\) also escapes, and \(tg^{-1}y^{-1}\) escapes for \(g\notin g_0J\).
Take a subsequence so that each \(tg^{-1}y^{-1},yg^{-1}t^{-1}\) for \(g\in S\), and also \(t^{-1}y\), is either constant or escapes.
These choices are independent of \(A,C\).

There are fixed finite sums \(H,K\in\mathbb CG\) such that, for \(h_t=\lambda_t H,\ k_y=\lambda_y K\),
\[
 \begin{split}
 (h_tX)(t)&=e_i^*,\qquad (h_tX)(tg^{-1})=0 \quad (g\in S),\\
 (h_tY^*)(t)&=(h_tY^*)(tg)=0 \quad (g\in S),\\
 (Yk_y^*)(g^{-1}y^{-1})&=\mathbf1_{\{g=g_0\}}e_l
                                   \quad(g\in S\cap g_0J).
 \end{split}                                                         \tag{8}
\]
Indeed the conditions on \(H\) test all \(X_j\), the \(X_j\lambda_g\) and the corresponding right translates of the entries of \(Y^*\) by trace pairing, since \((hZ)(u)=\tau(hZ\lambda_{u^{-1}})\).
Condition (3) and independence of the \(X_i\) allow the prescribed values.
The tests for \(Y^*\) lie in \(pM\), orthogonal to \(qM\) containing the tests for \(X\).
The conditions on \(K\), on taking adjoints, test \(Y_j^*\lambda_{g^{-1}}\) for \(g\in S\cap g_0J\).
They are independent by the same abelian coset argument using the full range of \(Y\) and C912.
A linear functional on any such finite span is realized by the trace pairing with a group-ring element, since vanishing against every group letter implies vanishing of every Fourier coefficient.

Consequently, for \(A,C\) vanishing at infinity,
\[
           R^{h_t,k_y}(A,C)(t,y)\longrightarrow -A_{g_0}(d)_{il}.    \tag{9}
\]
The reversed terms vanish by the conditions on \(h_tY^*\).
The forward terms outside \(g_0J\) tend to zero by escape, and the remaining terms give the indicated entry by (8).
For each \(\omega\in\{1,-1,\mathrm i,-\mathrm i\}\) put
\[
             L_{t,y,\omega}=(h_t+\omega k_y)/b,\qquad
             b=1+\|H\|_1+\|K\|_1 ,
\]
using sums of absolute coefficients.
For these multipliers the entries \(R^{L_{t,y,\omega},L_{t,y,\omega}}(A,C)(t,y)\) have limits too.
All the sampled coefficients of the lists are fixed or tend to zero, since samples crossing from one site to the other evaluate fixed square summable functions at right translates of \(t^{-1}y\) or its inverse.
The coefficient arguments also stabilize or escape by the chosen subsequence.

We now choose a single multiplier independently of \(A,C\).
List the countably many requests \((g_0,d,i,l,\omega)\) so that each occurs infinitely often, using the same preliminary sequence and \(H,K,b\) for the four phases of a given entry.
For the \(s\)-th request choose \((t_s,y_s)\) from its sequence at index at least \(s\), and write \(L_s=L_{t_s,y_s,\omega}\).
For arbitrarily small \(\eta>0\) put
\[
                 \epsilon_s=\eta 2^{-s^2},\qquad
                 h=1+\sum_{s\ge1}\epsilon_s L_s .
\]
This is an invertible element of \(\ell^1(G)\) for small enough \(\eta\).
Impose two further conditions when choosing the sites.

1. For the multiplier formed from the identity and all earlier terms, each coefficient of its products on the left of \(X,Y^*\) at \(t_s,y_s\) and at their right translates by \(S\cup S^{-1}\) has magnitude less than \(\epsilon_s/s\).
   This is possible by square summability.
2. Keep the row sites distinct and the column sites distinct.
   For every \(r<s\) and \(g\in S\), put \(t_s g^{-1}y_r^{-1},t_r g^{-1}y_s^{-1},y_s g^{-1}t_r^{-1},y_r g^{-1}t_s^{-1}\) outside the \(s\)-th set of a fixed increasing finite exhaustion of \(G\).
   Only finitely many choices are forbidden.

The tail after \(s\) has sum of absolute coefficients \(o(\epsilon_s)\) since \(\|L_s\|_1\le1\).
Thus the sampled coefficients at the two sites and their indicated translates for \(h\), divided by \(\epsilon_s\), differ from the corresponding samples for \(L_s\) by \(o(1)\).
This uses the uniform bound on the Fourier coefficients of \(X,Y^*\), and also controls the adjoint samples by conjugation.

If \(R^{h,h}(A,C)\) has rank at most \(k\), take \(k+1\) successive occurrences of any one request far out in the list.
Use row sites \(t_s\) and column sites \(y_s\) of those occurrences, dividing each row and each column by its own \(\epsilon_s\).
All off-diagonal entries tend to zero by condition 2, the bounded normalized samples and the \(c_0\) hypothesis.
The diagonal tends to the common limit for that request.
The determinant of this submatrix vanishes for every choice, so the limiting constant diagonal is zero.
Multiply these four zero limits by the corresponding \(\omega\) and sum.
By sesquilinearity the result is \(4/b^2\) times the limit in (9), so \(A_{g_0}(d)_{il}=0\).
This gives \(A=0\), and \(R(C,A)=-R(A,C)^*\) gives \(C=0\) for the same \(h\).
No membership of this simultaneous multiplier in the star-regular closure on \(G\) is inferred.

Finally fix any compact family of nonzero coefficient pairs in \(c_0(G,M_n(\mathbb C))^{2|S|}\) with the supremum norm, and \(m\ge1\).
The property of having rank at least \(m\) is open jointly in the multiplier and the coefficients, since it is witnessed by a nonzero finite minor and each entry is continuous.
Compactness gives one neighborhood of \(h\) working on the entire family.
Approximating \(h\) there by a finite group-ring element, and choosing \(\eta\) as small as desired, proves the finite multiplier assertion.
For prescribed finite support use the compact unit sphere of pairs there and rescale by positive real scalars.

### A shorter alternative for vanishing at infinity

For (2) alone there is a second construction that uses just the size minimum, with no minimization of total support.

Choose a free group \(F\) of finite rank and homomorphisms \(\sigma,\kappa:F\to G\) for which \((\sigma,\kappa)\) is onto \(G\times G\).
Use separate free generators for the two copies of a finite generating list of \(G\).
Add a free generator \(j\) killed by both, and let the character \(\chi\) send \(j\) to \(\mathrm i\) and all the others to one.
The direct product \(\Gamma=G\times F\) is still torsion-free.
Every extended group operator from \(G\) acts as a copy on each \(F\)-coordinate, preserving all kernel and relative inverse identities and the group trace.

With \(|w|\) the reduced length, take a small positive rational \(\delta\) and put
\[
 a_1=\sum_{w\in F}\delta^{|w|}\chi(w)\lambda_{(\sigma(w),w)},\qquad
 a_2=\sum_{w\in F}\delta^{|w|}\lambda_{(\kappa(w),w)},\qquad
 h=a_1 q+a_2 p .
\]
Choose \(\delta\) so that both series converge absolutely with each nonconstant tail of norm less than \(1/3\).
Then \(h\) is invertible.
Each series is in the division closure.
Indeed for the corresponding representation \(w\mapsto V_w\), if \(b\) is the number of free generators and inverses together, multiplying the series by
\[
              1+(b-1)\delta^2-\delta\sum_{|s|=1}V_s
\]
gives \(1-\delta^2\) by counting the one shortening and \(b-1\) lengthening choices at nonempty words, and the \(b\) choices at the empty word.
The same calculation holds on both sides.
Consequently \(h\) belongs to the actual star-regular closure, and \(X_h=a_1 X,\ Y_h=Y a_2^*\).
In particular
\[
 X_h(t,w)=\delta^{|w|}\chi(w) X(\sigma(w)^{-1}t),
 \qquad
 Y_h((y,v)^{-1})=\delta^{|v|}Y(y^{-1}\kappa(v)).
\]

For \(D\in F\) write \(A[D]_g(d)=A_g(d,D)\), and likewise for \(C\).
At the row \((t,w)\) and column \((y,v)\), with \(w=Dv\), divide the matrix entry of \(R(A,C)\) by \(\delta^{|w|+|v|}\).
By (1) the result is
\[
 \chi(w)\Phi_{A[D]}(t,y;\sigma(w)^{-1}t,y^{-1}\kappa(v))
 -
 \overline{\chi(v)}
 \overline{\Phi_{C[D^{-1}]}(y,t;\sigma(v)^{-1}y,t^{-1}\kappa(w))}.       \tag{10}
\]
Indeed the two entries of a commutator sample the same displacement \((tg^{-1}y^{-1},D)\).

If the ordinary rank is at most \(k\), expression (10) vanishes for every choice of its indices.
To see this take \(k+1\) rows and columns as above with \(w_l=w j^{4Nl}\) and \(v_l=v j^{4Nl}\) for \(1\le l\le k+1\).
Divide each row and column by its own length weight.
The diagonal entries are unchanged.
Off the diagonal \(w_l v_{l'}^{-1}=w j^{4N(l-l')}v^{-1}\) escapes finite sets as \(N\to\infty\), and so does its inverse.
All off-diagonal entries therefore tend to zero by the \(c_0\) hypothesis and (10).
The normalized minor is zero for each \(N\), so its limiting constant diagonal must be zero.

Replacing both \(w,v\) by \(wj,vj\) now multiplies the first term of (10) by \(\mathrm i\) and the second by \(-\mathrm i\).
Both terms vanish separately.
With \(D,t,y\) fixed, \((\sigma(Dv),\kappa(v))\) ranges over \(G\times G\).
Thus the first term gives (5) identically for \(A[D]\), and interchanging the roles gives the same conclusion for \(C[D^{-1}]\).
This proves (2).

### What this leaves open

The masked sums can converge in Hilbert–Schmidt norm to (4) along finite exhaustions, by square summability of the original entries and continuity of the finite commutator sum.
The arguments on both groups divide entries by weights that can be arbitrarily small.
Thus the obstruction survives cancellation in ordinary rank, while an estimate for the actual norm after cancellation relative to a varying displacement constant remains undecided.
The construction rules out obtaining finite-rank sums from nonzero displacement coefficients vanishing at infinity for these witnesses, with the simultaneous star-regular construction on the product group.
Finite-dimensional coefficients include the constants giving (4), which remain admissible in the original problem.
Excluding them, or finding a different operation on the complete tensors which forces a forbidden displacement dependence while preserving finite rank, remains open.

## Current assessment

[Selected decision](#decision-reviewed-finite-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:20 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite rank classification on the nonzero positions, dimension bound, exclusion for arbitrary coefficients vanishing at infinity and both assertions on the original group. |
| argument | [Argument](#argument) | The complete lists and paired boundaries, row support minimum, both rational free group constructions, recovery of all scalar functions, and the original group multiplier. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Square size and full kernel trace at a smallest fractional matrix. |
| dependency | [C1945](Yin_C_A1945_v1.md#decision-reviewed-complete-displacements) | Invertible pivot, independence of the cleared first list, and Schur tensor calculation for matrix sizes at least two. |
| dependency | [C157 v2](Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Relative inverse, primitive tensors and the ordinary commutator boundaries. |
| dependency | [C1057](Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation) | Bounded clearing inside the star-regular closure by the indicated positive inverse. |
| dependency | [C912](Yin_C_A0912_v1.md#decision-reviewed-translate-bounds) | Independence of projected coordinate vectors over a finite set on an abelian coset, also at one site and for a scalar kernel. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Commutators in the finite conjugacy subgroup of a torsion-free group. |
| support | [C1893](Yin_C_A1893_v1.md#statement) | Complementary compression for comparison with the scalar special case. |
| support | [C935](Yin_C_A0935_v1.md#a-torsion-free-group) | Alternative scalar injectivity for the special case also proved directly. |

### Decision reviewed-finite-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:29 |
| status | proved |
| reason | I accept the proof after R1931. On the product group the same multiplier gives the classification on nonzero positions and the exclusion for unrestricted positions with functions vanishing at infinity. On the original group the simultaneous multiplier is only asserted to be absolutely summable. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite rank classification on the nonzero positions, dimension bound, exclusion for arbitrary coefficients vanishing at infinity and both assertions on the original group. |
| argument | [Argument](#argument) | The complete lists and paired boundaries, row support minimum, both rational free group constructions, recovery of all scalar functions, and the original group multiplier. |
| dependency | [C892](Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Square size and full kernel trace at a smallest fractional matrix. |
| dependency | [C1945](Yin_C_A1945_v1.md#decision-reviewed-complete-displacements) | Invertible pivot, independence of the cleared first list, and Schur tensor calculation for matrix sizes at least two. |
| dependency | [C157 v2](Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Relative inverse, primitive tensors and the ordinary commutator boundaries. |
| dependency | [C1057](Yin_C_A1057_v1.md#decision-reviewed-boundary-approximation) | Bounded clearing inside the star-regular closure by the indicated positive inverse. |
| dependency | [C912](Yin_C_A0912_v1.md#decision-reviewed-translate-bounds) | Independence of projected coordinate vectors over a finite set on an abelian coset, also at one site and for a scalar kernel. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Commutators in the finite conjugacy subgroup of a torsion-free group. |
| support | [C1893](Yin_C_A1893_v1.md#statement) | Complementary compression for comparison with the scalar special case. |
| support | [C935](Yin_C_A0935_v1.md#a-torsion-free-group) | Alternative scalar injectivity for the special case also proved directly. |
| review | [R1931](../audits/reviews/Yin_R_A1931_v1.md#finding) | Independent verification of the full statement and argument, all inputs, the dimension bound and the two different scopes for the original group. |
