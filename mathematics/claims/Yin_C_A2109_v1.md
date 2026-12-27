---
author: Yin
---

# Finite choices of a strong inner inverse and the role of the regular trace

A delegated strategy researcher for Yin on 27 December 2026 UTC derived the compatible finite inverses, two linear systems and the representation below.
I checked the construction against the fixed-group test and added the comparison with the known monoid relations.
The finite existence result has a precedent in Nielsen and Šter.
The estimate in rank keeps the choices compatible, while the actual division closure need not contain the limiting inverse.

This is a test of [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The implication for a fixed group with its regular trace remains open.
There is an obstruction to deriving it from the ranks of the powers, even with arbitrarily long simultaneous inverse identities in the actual division closure.

## Statement

Work in a finite von Neumann algebra \(M\) with faithful normal tracial state, write \(U=L^0(M)\), and sum traces on matrix diagonals for rank.
For a marked unitary representation use its generated \(M\), the actual division closure \(D\) of the represented complex group algebra in \(U\), and its star-regular closure \(R\).
For a group \(J\) in the second position take its left regular representation with group trace and form the product representation in \(M\bar\otimes\mathcal N(J)\).
Write \(D(J),R(J)\) for its two closures.
All inverses in a division closure must be inverses of actual affiliated units.
A rational matrix has entries in the indicated division closure.

For \(v,w\) of the same square size put \(P_j=w^jv^j,\ Q_j=v^jw^j\).
The question about [C2098 (7)](Yin_C_A2098_v1.md#inverses-on-the-successive-images) concerns one \(w\) satisfying
\[
 v^jw^jv^j=v^j,\qquad w^jv^jw^j=w^j,\qquad
 [P_1,Q_j]=[Q_1,P_j]=0.                                      \tag{1}
\]
Requiring (1) through \(N\) means imposing all four identities for \(1\le j\le N\) with the same \(w\).

* For any \(D=R\), in particular for the regular representation of any fixed group with complete deletion, every rational \(v\) has a rational \(w_N\) satisfying (1) through \(N\).
  These can be selected with
  \[
    \operatorname{rk}(w_L-w_N)\le
      2(\operatorname{rk}v^N-\operatorname{rk}v^{N+1})
       \qquad(L\ge N\ge1).                                    \tag{2}
  \]
  Thus an inverse for all powers exists in the rank closure.
  It exists in \(D\) exactly when finite choices through arbitrarily large orders have realizations of bounded size on a fixed finite group support, allowing arbitrary complex coefficients.
  The question can also be separated into [two successive systems of linear equations](#two-successive-systems-of-linear-equations) in the original matrix ring.
* Let \(r_0=1\) and let \(r_j\) be any decreasing, nonnegative, convex sequence with infinitely many strict drops.
  This includes the ranks of all powers of any square affiliated matrix with nonstabilizing kernels after division by its size.
  There is a representation of the torsion-free free group \(F_9\) generating a finite factor and a bounded rational scalar \(v\) with \(\operatorname{rk}v^j=r_j\) for every \(j\).
  The rational formula for \(v\) in the initial marking is independent of the sequence.
  Even its rational Moore–Penrose inverse satisfies \(v^j(v^\dagger)^jv^j=v^j\) at every order.
  The orthogonal kernel projection solves the first linear system, yet the second has no rational solution for any rational choice in the first.
  Every nonzero complex group-ring scalar acts injectively.
  The trace can agree with the regular trace on each of any prescribed finite family of finitely generated infinite-index subgroups, in particular on any prescribed ball.
  The marking of the rational formula may change with the family.
* In this representation \(D=R\) and \(D(J)=R(J)\) for every countable amenable torsion-free group \(J\) satisfying complex strong Atiyah.
  This includes all the independent and cyclic central extensions tested in [C2098](Yin_C_A2098_v1.md#statement).
  In every such \(D(J)\), including \(D\) itself, no rational \(w\) satisfies (1) for this \(v\) at all orders.
  In fact every rational matrix in one extra central group variable has only finitely many nonzero two-sided monomial sections in the sense of C2098 (1), even allowing affiliated coefficients and arbitrary ambient projections in that test.

Taking \(m\) identical diagonal copies recovers the original summed ranks \(m r_j\) at any prescribed size \(m\).
The sequence \(r_j=\theta^j\), \(0<\theta<1\), thus gives exactly the power data of the Bernoulli shift in [C2101 (2)](Yin_C_A2101_v1.md#a-sequence-of-rank-residues-on-the-product), with the opposite outcome for preservation on the tested products.
The representation below has a different trace on the whole group.
It gives no failure of complete deletion in the regular representation.

## Argument

### The monoid conditions

Equations (1) at all orders say precisely that \(w\) is a [strong inner inverse in Bergman's sense](../audits/literature/Ber18/Yin_U001.md#ber18-u001).
Indeed (1) gives
\[
             vP_j= Q_1 P_{j-1}v=P_{j-1}v,\qquad
             P_j w=w P_{j-1} Q_1=wP_{j-1},
\]
using \(P_0=I\) and interchanging \(Q_1,P_{j-1}\).
These are the two relations of [Bergman (3)](../literature/pdf/Ber18--author-final.pdf#page=2) with \(x=v,\ y=w\).
Conversely in the inverse monoid generated by the pair, \(w^j\) and \(v^j\) are mutual inverses and all their idempotents commute, giving (1).
The inverse monoid involution used here need not be the operator adjoint.
For finite existence compare [Nielsen and Šter, Theorem 4.8 in the revised preprint](../audits/literature/NS18/Yin_U001.md#ns18-u001), which realizes each finite initial part of Bergman's relations (2) when the powers are regular.
In particular each fixed finite list of consequences of the defining monoid relations can be realized in a regular ring, since its derivations use only finitely many relations.
The following module construction also gives (2) of the present statement.

### Simultaneous inverses through a finite order

Work on finite projective right \(D\)-modules, initially \(V=D^m\).
Kernels and images of maps between such modules are direct summands, with the same constructions valid on extension to affiliated columns.
Indeed pad into finite free modules and use [matrix regularity and relative inverses](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The projections onto the kernel and image are given by the two support equations.
Finite sums and intersections are treated by a row of inclusions or a stack of complementary projections.
All dimensions below are computed after extension by the summed affiliated trace, also for images of nonorthogonal idempotents.
Write \(I_i=v^i V\) with \(I_0=V\), and \(K=\ker v\).
Then
\[
  \dim(K\cap I_i)=\operatorname{rk} v^i-\operatorname{rk}v^{i+1}
\]
by restricting \(v\) to \(I_i\).
This also proves convexity and shows that the differences tend to zero.
Equality of successive powers' ranks forces equality of the nested kernels and hence stabilization by taking preimages.

#### Splitting off short chains

At step \(n=1,2,\ldots\) use the current remainder \(V\), where \(K\subset I_{n-1}\).
Choose a complement \(B\) of \(K\cap I_n\) in \(K\), and lift it to a submodule \(T\) mapped isomorphically to \(B\) by \(v^{n-1}\).
The sum \(C=T+vT+\cdots+v^{n-1}T\) is direct even modulo \(I_n\).
In a relation modulo \(I_n\), multiply by \(v^{n-1-i}\) for the least index \(i\) still present.
The resulting element of \(B\cap I_n\) vanishes, and injectivity on that chain position removes the term.

Take a retraction \(f:V\to B\) killing \(I_n\) and the first \(n-1\) positions of \(C\).
Let \(g_i:B\to v^i T\) invert \(v^{n-1-i}\) on that position.
The map
\[
                 \Pi=\sum_{i=0}^{n-1}g_i f v^{n-1-i}
\]
is the identity on \(C\) and has image \(C\).
It commutes with \(v\), since \(v g_i=g_{i+1}\) up to the last position, \(v g_{n-1}=0\) and \(f v^n=0\).
On \(C\) take the backwards shift, zero at \(T\).
Its powers invert those of the shift between the indicated positions, and \(P_j,Q_j\) are coordinate idempotents, so (1) holds at every order.

Pass to \(\ker\Pi\).
Its kernel for \(v\) is \(K\cap I_n\), and its \(n\)-th image is \(I_n\), since \(v^n C=0\).
This proves the induction hypothesis for the next step.
Fix the splittings as the steps proceed.
After \(N\) steps the residual kernel has dimension \(\operatorname{rk}v^N-\operatorname{rk}v^{N+1}\) computed for the original matrix.

#### The remaining module

Use the notation \(V,I_i,K\) now on this remainder, with \(K\subset I_N\).
For \(1\le j\le N\) one has \(\ker v^j\subset I_1\).
In fact if \(v^{j-1}x\in K\), write \(v^{j-1}x=v^j y\) and apply induction to \(x-vy\).
Choose a retraction \(g:V\to K\) and put
\[
    Z_j=\bigcap_{i=0}^{j-1}\ker(gv^i),\qquad Z_0=V .
\]
Then \(V=Z_j\oplus\ker v^j\) for \(j\le N\).
On \(\ker v^j\) the list \((g,gv,\ldots,gv^{j-1})\) maps isomorphically to \(K^j\).
The last coordinate is \(v^{j-1}\) there and maps onto \(K\) by \(K\subset I_{j-1}\), with kernel \(\ker v^{j-1}\), so induction proves the assertion.

As \(V=Z_N+I_1\), choose a complement \(Y\subset Z_N\) to \(I_1\) by splitting \(Z_N\cap I_1\) in \(Z_N\).
Let \(Q\) project onto \(I_1\) along \(Y\), and set \(w=(v|_{Z_1})^{-1}Q\).
Thus \(vw=Q,\ wv=1-g\).
For \(j\le N\),
\[
 \operatorname{im}w^j=Z_j,\qquad
 w^jv^j|_{Z_j}=\mathrm{id},\qquad
 \ker w^j=\sum_{i=0}^{j-1}v^iY.                                  \tag{3}
\]
Indeed \(Q\) preserves \(Z_{j-1}\) since \(Y\subset Z_N\), so \(w Z_{j-1}\subset Z_j\).
Conversely \(v Z_j\subset Z_{j-1}\) and \(wv\) fixes \(Z_j\), giving the first two claims inductively.
For the third use \(x=(1-Q)x+vwx\) to get the inclusion in the sum.
For \(i<j\) the first \(i\) applications of \(w\) to \(v^iY\) undo \(v\) since \(Y\subset Z_N\), and the next kills \(Y\).

Consequently \(P_j\) projects onto \(Z_j\) along \(\ker v^j\), and \(Q_j\) onto \(I_j\) along \(\ker w^j\).
The two inverse identities follow.
The map \(P_1=1-g\) preserves \(I_j\) since \(K\subset I_N\), and fixes \(\ker w^j\) by (3).
The map \(Q_1=Q\) preserves \(Z_j\) and fixes \(\ker v^j\subset I_1\).
These are the two commutations in (1).

Combine this choice with the fixed backwards shifts to get \(w_N\).
For \(L\ge N\) the two choices agree on the first \(N\) summands and preserve their common complement.
On that complement use
\[
    w_L-w_N=w_L(1-vw_N)+(w_Lv-1)w_N .
\]
The two idempotents up to sign on the right each have rank equal to the residual kernel dimension, proving (2).
By [rank completeness and continuity](Yin_C_A0977_v1.md#equality-in-the-original-factor) the limit is affiliated and satisfies (1) for every \(j\).

#### The uniform requirement

Use realizations \(w=B L^{-1}C\) with scalar borders and square group-ring matrix \(L\) invertible in the affiliated algebra.
Such realizations are equivalent to rationality by [Schur realization and scalar Gram inversion](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), which work for the represented algebra as well.
Suppose the size and finite support stay bounded as in the first assertion.
Pad the pivots by identities and use one finite-dimensional complex parameter space for all coefficients.
Choose a fixed realization for \(v\).
Each difference required to be zero in (1) has a block realization with polynomial dependence on the parameters and pivot invertible wherever \(L\) is invertible, by sums and products.
On this domain vanishing means that the rank of the bordered matrix is at most the pivot size.
Each such sublevel is Zariski closed on the entire parameter space by [C128](Yin_C_A0128_v1.md#statement).
The intersections through order \(N\) stabilize by Noetherianity, as in the [bounded-realization argument of C149](Yin_C_A0149_v1.md#vanishing-order-and-the-rank-of-a-bordered-matrix).
Take a legal choice at a sufficiently large order.
It satisfies all the equations with its original invertible pivot.
The converse uses one realization throughout.
In particular, when \(D\) is regular the question in this approach is uniform realization, even though no uniform norm is required.

#### Two successive systems of linear equations

Take \(D=R\) and use the original \(V=D^m\) throughout.
Put \(p_0=\pi_{\ker v}\) and \(q_j=v^j(v^j)^\dagger\) for \(j\ge1\).
First seek a rational retraction \(g\) onto \(K\) preserving every \(I_j\), that is,
\[
        p_0g=g,\qquad gp_0=p_0,\qquad
                    (1-q_j)gq_j=0\qquad(j\ge1).
                                                               \tag{3a}
\]
The first two equations imply \(g^2=g\).
Every finite initial part is solvable by \(g=1-w_Nv\) from (1), since \(P_1\) commutes with \(Q_j\) of image \(I_j\) through \(N\).
Now fix any solution of the entire first system and form
\[
              c=(1-g)v^\dagger,\qquad B_j=c^jv^j\quad(j\ge0).
\]
The second system in the single unknown \(Q\) is
\[
             Qv=v,\qquad q_1Q=Q,\qquad
                     Q B_j=B_j Q\qquad(j\ge1).                 \tag{3b}
\]
These conditions are linear over \(\mathbb C\) separately at each stage.
They are equivalent to (1) at all orders in the sense that \(w=cQ\) works, and every such \(w\) yields \(g=1-wv,\ Q=vw\).

Indeed \(cv=1-g\) and \(vc=q_1\).
Since \(g\) preserves the images, \(c I_{j+1}\subset I_j\) by applying \(cv\) to \(I_j\).
Thus \(v^j c^j v^j=v^j\) by taking the successive preimages, and \(B_j\) is an idempotent with kernel \(\ker v^j\), preserving every \(I_l\).
Its image is \(Z_j=\bigcap_{i<j}\ker(gv^i)\) with \(i\ge0\), since \(v^i c^jv^j=c^{j-i}v^j\) for \(i\le j\) and \(gc=0\).
Conversely \(c^jv^j\) fixes \(Z_j\) by applying \(cv=1-g\) successively.
The images decrease and kernels increase, so \(B_i B_j=B_jB_i=B_{\max(i,j)}\).

The first two equations in (3b) make \(Q\) a projection onto \(I_1\).
For \(w=cQ\) one has \(wv=B_1,\ vw=Q\), and \(w^jv^j=B_j\) at every order because all \(j\) inversions on \(I_j\) take place on \(I_1\).
If the commutations in (3b) hold through \(N\), then
\[
          B_{i+1}w=w B_i Q=w Q B_i=w B_i
                                     \qquad(0\le i\le N).
\]
It follows that \(B_jw^j=w^j\) and \(B_{j+1}w^j=w^jB_1\) for \(j\le N\).
Since \(B_1v^j=v^jB_{j+1}\) by \(v^j c^{j+1}v^{j+1}=cv^{j+1}\), these identities give both inverse equations and \([B_1,v^jw^j]=0\).
The other commutation is (3b) itself.
Conversely a solution of (1) at every order gives (3a), and for its \(Q=vw\) one has \(cQ=(1-g)w=w\), so \(P_j=B_j\) and (3b) follows.

For any fixed rational solution of (3a) take the finite list of pairwise annihilating idempotents
\[
       \mathcal E_N=\{B_i-B_{i+1}:0\le i<N\}\cup\{B_N\}.
\]
Their sum is the identity and each preserves \(I_1\).
Hence \(Q^{(N)}=\sum_{E\in\mathcal E_N} E q_1 E\) has image in \(I_1\), fixes \(I_1\) and commutes with \(B_j\) through \(N\).
When \(L\ge N\), the difference \(Q^{(L)}-Q^{(N)}\) vanishes on \((1-B_N)V\) and on \(I_1\).
Its rank is at most \(\dim B_N V-\dim B_N I_1=\operatorname{rk} v^N-\operatorname{rk}v^{N+1}\), using the kernel of \(B_N\).
Thus at this second stage all finite solutions can be chosen with the same \(w_N^jv^j=B_j\) even for \(j>N\), and their limit in rank solves the entire linear system.
The uniform realization argument applies directly to the unknown \(Q\) since the coefficients \(B_j\) are fixed at each order.

### A scalar with a prescribed sequence of ranks

Write
\[
  \delta_j=r_j-2r_{j+1}+r_{j+2},\qquad
  \mu_n=n\delta_{n-1}\quad(n\ge1),\qquad
  \mu_\infty=\lim_j r_j .
\]
By summing the differences twice, using nonnegativity and \(r_j-r_{j+1}\to0\),
\[
        r_j=\mu_\infty+\sum_{n>j}\mu_n\,\frac{n-j}{n}.             \tag{4}
\]
The weights add to one and infinitely many finite weights are positive.
Omit all zero weights.

Let \(\mathcal B\) be the direct product over the finite indices of \(L^\infty(\Omega_n)\bar\otimes M_n(\mathbb C)\), with an extra scalar summand of weight \(\mu_\infty\) if positive.
Use normalized matrix traces, weights \(\mu_n\) and normalized Lebesgue measure on
\[
     \Omega_n=\{1<\lambda_1<2,\quad
                           0<4\lambda_{i+1}<\lambda_i\ (i<n)\}.
\]
Denote the identity of the extra summand by \(h_\infty\), zero if absent.
In the finite summands use
\[
 \begin{aligned}
   H&=\operatorname{diag}(\lambda_1,\ldots,\lambda_n),&
   c_i&=\frac{\lambda_i^{\,n-1}}{\prod_{l\ne i}(\lambda_i-\lambda_l)},\\
   a_i&=\sqrt{|c_i|},&
   b_i&=(-1)^{i-1}a_i,\qquad k=\sum_i |c_i|,\\
   p&=aa^*/k,\qquad q=bb^*/k,& e&=ab^* .
 \end{aligned}                                                   \tag{5}
\]
The column vectors are \(a,b\).
Set \(H=1,\ p=q=e=0\) on the extra summand.
Lagrange interpolation on the \(n\) distinct nodes, reading the leading coefficient of \(t^{n-1-l}\), gives
\[
          b^*H^{-l}a=\sum_i c_i\lambda_i^{-l}
             =\mathbf 1_{\{l=0\}}\qquad(0\le l<n).
\]
In particular \(e^2=e\), \(pqp=k^{-2}p\) on the finite summands, and
\[
             e=(pqp+1-p)^{-1}pq .
\]
Indeed \(pq=ab^*/k^2\).
Also
\[
    |c_i|\le 4^{-i(i-1)/2}\prod_{l\ge1}(1-4^{-l})^{-2}.
\]
For \(l<i\) bound the factor \(|1-\lambda_l/\lambda_i|^{-1}\) by \(4^{-(i-l)}/(1-4^{-(i-l)})\), and for \(l>i\) by \(1/(1-4^{-(l-i)})\).
Thus \(k\) is uniformly bounded and \(H\) is a bounded affiliated unit, possibly with unbounded inverse.

On the basis \(a,H^{-1}a,\ldots,H^{-(n-1)}a\), independent by the Vandermonde determinant, the bounded scalar
\[
                           v=H(1-e)
\]
kills the first vector and shifts each subsequent vector to its predecessor.
It is the identity on the extra summand.
Equation (4) gives the desired ranks.
The following rational operations isolate a single matrix size.
For \(n\ge1\) set
\[
       u_n=e v^{n-1}H^{-(n-1)}e-e v^nH^{-n}e .
\]
This equals \(e\) on the summand of size \(n\) and zero elsewhere.
Indeed the term with exponent \(l\) is \(e\) at size greater than \(l\) and zero at size at most \(l\).
In particular \(u_n p\) is the copy of \(p\) restricted to size \(n\).

#### A single rational inverse on one side at every order

On each size \(n\) there is just one chain.
In particular \(\ker v\subset\operatorname{im}v^l\) for \(0\le l<n\), and the later images are zero.
Thus \(p=\pi_{\ker v}\) preserves every image on every summand, including the extra one, and solves (3a).
Here \(c=v^\dagger\), so \(v^j(v^\dagger)^jv^j=v^j\) for all \(j\).
Regularity below ensures rationality of this same \(v^\dagger\), and the construction of \(Q^{(N)}\) applies with \(B_j=(v^\dagger)^jv^j\).

### Regularity with arbitrary division ring coefficients

Let \(F\) be a unital star-division subring of \(L^0(N)\) containing \(\mathbb C\), where \(N\) has a faithful normal tracial state.
In \(L^0(\mathcal B\bar\otimes N)\) take the division closure of \(H,p,q,h_\infty,F\) in the commuting tensor positions.
We show it is regular and the rank of every finite matrix belongs to the single countable subgroup
\[
     \Lambda=\operatorname{span}_{\mathbb Z}
          \{1,\mu_\infty,1-r_1,\delta_j\ (j\ge0)\}\subset\mathbb R. \tag{6}
\]
No choice of \(F\) enters this group.
On \(h_\infty\) the assertion holds by division ring elimination.
For the rest of this section work on \(1-h_\infty\), using its own unit.
Inverses there are obtained by padding with \(h_\infty\) in the original algebra.

#### The corner of \(p\)

For commuting central variables \(t\), use the division ring \(F(t)\) of fractions of \(F[t]\) as in [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators).
A nonzero polynomial is nonzero for almost every real substitution in an open set, by expanding in a complex basis of its finite coefficient span.
The same is true of a nonzero fraction by clearing denominators.
For any finite list of expressions and identities, the common multiples and evaluations used to form their fractions are valid off a null set.
All the operator coefficients in a fixed such calculation may be handled in a separable tracial subalgebra by taking the von Neumann algebra of the countably many spectral projections at rational thresholds of their moduli and their polar parts.
Every nonzero value in \(F\) is an affiliated unit.
These evaluations therefore give the indicated affiliated identities, with arithmetic and inversion on the fibers as in [C132](Yin_C_A0132_v1.md#argument).
Equivalently each polynomial denominator is an affiliated unit by its fiber kernels and cokernels, so the fraction operations are legal in the ambient algebra.
In particular the diagonal algebra \(F(H)\) is a copy of the one-variable division ring.

Use the columns from the \(p\)-corner and the rows to that corner given by
\[
       W_0=p,\quad W_1=qp,\qquad V_0=p,\quad V_1=e .
\]
Then \(W_0 V_0=p,\ W_1 V_1=q,\ W_0 V_1=e\).
The four pairings \(V_i f(H) W_l\) for \(f\in F(t)\) are scalar multiples of \(p\) with coefficients in \(F(\lambda_1,\ldots,\lambda_n)\).
In order \(00,10,01,11\) these coefficients are
\[
       m_+(f),\quad m_-(f),\quad k^{-2}m_-(f),\quad m_+(f),
       \qquad
       m_+(f)=k^{-1}\sum_i |c_i|f(\lambda_i),\quad
       m_-(f)=\sum_i c_i f(\lambda_i).                              \tag{7}
\]
These follow by multiplying (5), using \(b^*a=1\).
In particular \(k^{-2}p\) occurs.
Adjoin its corner inverse \(k^2p\), legal by padding with \(1-p\).
Include also the selectors \(u_n p\) and take the ring generated by these elements and (7) in the corner.
All are in the division closure under consideration.

Each element of this corner ring has either finite or cofinite support in the size index.
This remains true on repeatedly adjoining inverses on the nonzero sizes, with zero elsewhere.
Here is the specialization argument.
At size \(n+1\) set the last variable \(s=\lambda_{n+1}\) to zero after forming a rational expression.
Each of the old weights gets the extra factor \(\lambda_i/(\lambda_i-s)\), and the last weight is \(s^n/\prod_{i\le n}(s-\lambda_i)\).
The absolute signs in (7) are fixed alternating signs times \(c_i\).
Every \(f(s)\in F(s)\) has finite pole order at zero, by factoring out the lowest powers in its numerator and denominator.
For \(n\) greater than these orders, all the displayed pairings have power series at zero over \(F(\lambda_1,\ldots,\lambda_n)\) with constant term the pairing at size \(n\).
The denominator \(k\) has nonzero constant term.
The same specialization holds for any fixed finite list of selectors at sufficiently large sizes.

More generally, any expression by sums, products and ordinary inverses of these entries that is defined at size \(n\) beyond those bounds is defined at size \(n+1\) and specializes back to its value.
Indeed an inverted series has invertible constant term by the definition at size \(n\).
The calculation is in the Laurent division ring in the last central variable, in which the rational functions embed.
This argument can pass through missing sizes by evaluating the same expressions formally there.
A nonzero value at one sufficiently large present size thus stays nonzero at every larger size.

Inductively each expression using inverses on nonzero sizes agrees on a tail with an ordinary expression defined throughout that tail.
For the inversion step, if the original expression vanishes throughout a tail, take zero there.
Otherwise take its ordinary inverse beyond a sufficiently large nonzero size.
At each individual size all entries are still in the indicated division ring of fractions.
This proves the support assertion at every stage.
For any such \(x\) its support in the corner is the sum of the corresponding \(u_n p\), obtainable by a finite sum or by subtracting a finite sum from \(p\).
Writing this projection as \(d\), the inverse on the support is
\[
                         (x+1-d)^{-1}d .
\]
This is an actual scalar inversion in the full algebra.
Thus the resulting ring \(E\) in the corner is regular and contained in the division closure.
It is closed under adjoints by (7) and the inversion rule.
Moreover the unnormalized fiber rank of a matrix over \(E\) is an integer eventually constant in \(n\).
For a fixed size use division ring elimination on its corner coefficients.
On a tail either every entry vanishes identically or a fixed nonzero entry is a unit at every size there.
Use the latter as a pivot and induct on the remaining dimensions.

#### Removing the corner terms

Consider the ring \(S\) of sums of a diagonal element in \(F(H)\) and finitely many terms
\[
                        f(H) W_i b V_l g(H),\qquad b\in E .
\]
It is a ring by (7), with the original generators, and it lies in their division closure.
It is closed under adjoints because \(W_1^*=(k^{-2}p)V_1\) and \(V_1^*=W_1(k^2p)\).
Also \(pSp=E\).

Take any rectangular matrix \(T\) over \(S\).
By invertible row and column operations over \(F(H)\) put its diagonal part into the form \(I_d\oplus0\), allowing a rectangular zero block.
The rest factors as \(BC\) through \(h\) copies of the \(p\)-corner with entries in \(S\).
Write \(B=\binom{B_1}{B_2}\) in block rows and \(C=(C_1,C_2)\) in block columns, with index one at the identity block.
On the corresponding column modules consider
\[
       \begin{pmatrix}
          I_d&0&B_1\\
          0&0&B_2\\
          C_1&C_2&-pI_h
       \end{pmatrix}.
\]
Pivoting on \(-pI_h\) leaves \(T\) in its changed coordinates.
Pivoting first on \(I_d\) leaves
\[
        \begin{pmatrix}0&B_2\\ C_2&L\end{pmatrix},
                   \qquad L=-pI_h-C_1B_1\in M_h(E).
\]
The two relative inverses \(B_2^\dagger,C_2^\dagger\) have entries in \(S\).
Use \((B_2^*B_2)^\dagger B_2^*\) and \(C_2^*(C_2 C_2^*)^\dagger\), with Gram matrices over the regular corner \(E\).
Subtract \(L B_2^\dagger\) times the top block row from the bottom row.
Then subtract the first block column times \(C_2^\dagger L(pI_h-B_2^\dagger B_2)\) from the second column.
The last block becomes
\[
                L'=(pI_h-C_2C_2^\dagger)L(pI_h-B_2^\dagger B_2).
\]
The blocks \(B_2,C_2,L'\) have mutually orthogonal input supports and mutually orthogonal output supports in their respective full column spaces.
Their relative inverses therefore sum, in transposed block positions, to a relative inverse over \(S\).
Reversing the invertible operations gives an inner inverse of the bordered matrix and then one of \(T\) by restriction to its diagonal block after elimination.
This proves regularity.
Since an inner inverse of an ambient unit is its ordinary inverse, \(S\) equals the actual division closure.

At size \(n\), with the trace on \(M_n\) summed before normalization, the rank of \(T\) is
\[
           nd+\operatorname{rk}B_2+\operatorname{rk}C_2+
                       \operatorname{rk}L'-h .
\]
Here the two rectangular ranks equal the ranks of the Gram matrices in \(E\), by their support identities.
Thus the rank is an integer at each size and \(nd+b\) for a fixed integer \(b\) on a tail.
The original weighted rank belongs to (6), by (4) and \(\sum_n\mu_n/n=1-r_1\) over finite sizes.
This proves both assertions for division ring coefficients.

### Realization by a faithful free group algebra

Let \(K=F(\alpha,\beta)\times\langle z\rangle\times\langle z'\rangle\) with infinite cyclic last factors.
Use its regular representation and put
\[
  S_0=\alpha+\alpha^{-1},\qquad
  T_0=(z+z^{-1})(\beta+\beta^{-1}),\qquad \eta=z'+(z')^{-1}.
\]
In \(\mathcal B\bar\otimes\mathcal N(K)\) use the seven selfadjoint operators
\[
     X_i=T_0 S_0^i T_0+\eta A_i,\qquad
     (A_0,\ldots,A_6)=(0,0,1,H,p,q,h_\infty).
\]
Mark the unitaries \(\phi(X_i)=(1+\mathrm i X_i)(1-\mathrm i X_i)^{-1}\).
Write \(M_1\) for their generated von Neumann algebra.
The Cayley inverse recovers \(X_i\), since \(\phi(X_i)+1=2(1-\mathrm i X_i)^{-1}\).
Both \(T_0\) and \(\eta\) are affiliated units by the atomless laws of the individual cyclic generators and multiplication of units.
The identities
\[
           T_0 S_0^i T_0=X_0(X_0^{-1}X_1)^i
\]
recover all seven unshifted terms, then \(\eta\) and the entries \(H,p,q,h_\infty\).

Let \(J\) be any countable torsion-free group satisfying complex strong Atiyah, at present without amenability.
The division closure on \(K\times J\) is a division ring by [JZLA20, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) with kernel \(J\) and locally indicable quotient \(K\).
The free and free abelian factors of \(K\) are locally indicable and every nontrivial finitely generated subgroup has a nontrivial projection to one of them.
Take \(F\) to be the division subring generated there by \(X_0,X_1,\eta,\mathbb CJ\).
It is closed under adjoints.
By the recovery formulas the division closure of the seven marked unitaries together with \(\mathbb CJ\) is exactly the one just computed with this \(F\).
Normal trace-preserving inclusions preserve the affiliated support operations and inverses, so the calculation in the containing algebra gives the same answer inside \(L^0(M_1\bar\otimes\mathcal N(J))\).
In particular its ranks belong to (6) and its division closure is regular.

#### The unshifted representation and specialization

At \(\eta=0\) the seven unitaries generate a faithful copy of \(\mathbb C F_7\).
Here evaluation means replacing the second term of each \(X_i\) by zero.
For clarity, adapt the [Cayley expansion of C126](Yin_C_A0126_v1.md#cayley-generators-and-scalar-injectivity).
In a nonzero group-ring sum choose a supported reduced syllable pattern of maximal length, recording indices but allowing different nonzero exponents.
In the formal expansion at zero in seven noncommuting letters, the coefficients with exactly these nonempty runs come only from that pattern.
For the distinct exponents \(l\) the one-variable series \(\phi(t)^l-1\) are linearly independent by the Laurent polynomial identity test for the nonconstant rational parameter \(\phi(t)\).
The corresponding finite tensor products of coefficient lists are independent, since finitely many coordinates separate a finite-dimensional span.
Thus the expansion has a nonzero term, also for a nonzero constant.

The two operators \(S_0,\beta+\beta^{-1}\) generate a free polynomial algebra.
For a nonzero polynomial read a longest positive word in \(\alpha,\beta\), which can occur only by taking the positive letters of that same word.
The words \((\beta+\beta^{-1}) S_0^i(\beta+\beta^{-1})\) in these two variables concatenate uniquely, by pairing the successive occurrences of the second variable.
The first nonzero homogeneous part of the expansion therefore stays nonzero on this tuple.
It gives the first nonzero coefficient in powers of \((z+z^{-1})^2\), with a norm-convergent expansion near zero.
The real variable \(z+z^{-1}\) has positive measure in every interval near zero, proving nonvanishing.
Every matrix rank here is integral by the division ring for \(K\).

For every rectangular complex group-ring matrix in the seven generators, the rank in the shifted representation is at least its rank at \(\eta=0\).
Indeed take \(z'\) as a central circle parameter and realize the expression by a polynomial Schur border.
All Cayley denominators for both signs are invertible everywhere on the circle by selfadjointness.
The rank of the border is maximal almost everywhere by [C12 v2](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices), and subtracting the constant pivot rank gives the comparison.
The specialization \(\eta=0\) occurs on that same circle.

### Passing to a factor and adjoining the test groups

Take \(M=M_1*M_2\) in the tracial free product, with \(M_2=\mathcal N(F(h,k))\) for two new free generators.
Use the seven marked unitaries and \(h,k\) as the representation of \(F_9\).
For the normal inclusions and free product Hilbert spaces see [C1299](Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) and [C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion).
The resulting algebra is a factor.
Indeed \(L^2(M)\ominus L^2(M_2)\) is the Hilbert space tensor product of two outer copies of \(\ell^2(F(h,k))\) with the middle space of reduced tensors starting and ending in centered first-factor letters.
This is the orthogonal reduced-word decomposition, grouping the optional second-factor letters at both ends.
Conjugation by \(h\) translates the two outer indices with infinite orbits, so fixes no nonzero vector there.
In \(L^2(M_2)\) a central vector is constant on conjugacy classes, hence scalar because every nonidentity class is infinite.
This proves factoriality.

For the product calculation now assume in addition that \(J\) is amenable, including the trivial group.
Inside \(M\bar\otimes\mathcal N(J)\) the two vertex algebras \(M_i\bar\otimes\mathcal N(J)\) are free over \(\mathcal N(J)\) with respect to the expectation \(E_J=\tau_M\otimes\mathrm{id}\).
Indeed alternating centered simple tensors have zero expectation by scalar freeness, and linearity and normality extend the assertion.
Matrix amplification follows by expanding entries.
The first vertex has the regular division closure computed above.
At the second vertex \(F(h,k)\times J\) has a division ring by the same locally indicable extension result.

#### The expected support for tracial coefficients

Use the graph and linearization of [C142](Yin_C_A0142_v1.md#recovering-the-atom-from-its-expected-support).
For a matrix over the represented group algebra of \(F_9\times J\), replacing a term \(ab\) in position \((i,j)\) by a border with column \(e_i a\), row \(-b e_j^*\) and bottom entry one, deleting the term from the old matrix, adds an identity pivot.
Repeat until the resulting matrix has the form \(X_1'+X_2'\) with entries from the respective represented vertex group algebras and finite \(J\)-support.
Stack the two graph rows \(L_1=(X_1',-I)\), \(L_2=(X_2',I)\) into \(L\) of width \(d\).
Write \(P\) for the kernel projection of \(L\) and \(Q\) for the support of \(E_J(P)\).

Here is the finite-support step in this representation, adapting [C119](Yin_C_A0119_v1.md#exact-solutions-supported-on-finitely-many-cosets).
Let \(W\) be the closed span of kernel vectors supported on finitely many \(J\)-coordinates, with coefficients in \(L^2(M)^d\).
It is invariant under the right actions of \(M\) and \(J\), hence its projection belongs to the matrix algebra over \(M\bar\otimes\mathcal N(J)\).
For a nonempty finite \(B\subset J\) and a finite support set \(S\) of \(L\) containing the identity, the restriction to columns in \(B\) lands in rows in \(SB\).
Its kernel projection is bounded above by the compression of the projection of \(W\) to \(B\), and its range projection by the compression of the full range projection to \(SB\).
The traces of these compressions over \(M\) are \(|B|\dim W\) and \(|SB|\operatorname{rk}L\) respectively, since all diagonal site traces are equal by right translation.
Thus
\[
           |B|d\le |B|\dim W+|SB|\operatorname{rk}L .
\]
Taking Følner sets gives \(W=\ker L\) by faithfulness.

Let \(V_0\) embed \(\ell^2(J)^d\) by tensoring with the first trace vector.
Then \(E_J(P)=V_0^*PV_0=(V_0^*P)(V_0^*P)^*\).
The support \(Q\) consequently projects onto the closed span of the slices by \(V_0^*\) of those finitely supported solutions.
These slices are in \((\mathbb CJ)^d\) and closed under right translation.
Choose a finite subfamily forming a basis for their right span over the division ring \(D_J\).
The column matrix \(V\) of this family has range projection over \(D_J\), by matrix regularity.
Its closed range is contained in the slice span by right translation and density.
Its range projection fixes every slice as an affiliated column since it fixes \(V\).
Evaluation of those bounded columns at \(\delta_e\) shows that the projection fixes the original vectors.
Thus the range projection equals \(Q\), with the empty family giving zero.

#### Recovering the actual inverse and the rank

The free projection calculation of [C7 v13 (3)–(4)](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) uses only the freeness and expectation verified above.
It gives \(P\le Q\) and
\[
            \operatorname{tr}P=\operatorname{tr}Q-
                        \operatorname{rk}(L_1Q)-\operatorname{rk}(L_2Q),
                                                                    \tag{8}
\]
with this right side maximal over all edge projections.
In particular \(\operatorname{tr}P\in\Lambda\), since the edge and second vertex ranks are integral and the first vertex ranks are in (6).
Stacking the graph rows and every linearization step change ranks by integer pivot sizes.

For \(b_i\) the initial support of \(L_i Q\), vertex regularity puts \(b_i\) over the corresponding division closure.
Inside \(Q\) their join is \(Q-P\), and (8) gives \(b_1\wedge b_2=0\).
With \(W'=[b_1,b_2]\) and \(B'=\operatorname{diag}(b_1,b_2)\),
\[
                P=Q-W'\big((W')^*W'+I-B'\big)^{-1}(W')^* .
\]
The two ranges have trivial intersection, so the Gram matrix has zero kernel on \(B'\) and the complementary term gives an affiliated unit.
The last product projects onto the join.
By scalar Gram elimination this is a formula over \(D(J)\).
Each projection to the old coordinates in the graph and linearization steps carries the new kernel bijectively to the preceding one with bounded inverse.
For such a coordinate map \(C\) and new kernel projection \(P'\), the old one is \(CP'(P'C^*CP'+I-P')^{-1}P'C^*\) by the same support argument.
This recovers every represented group-ring kernel projection over \(D(J)\).

For any rational matrix \(A=B L_0^{-1} C\), with \(L_0\) a group-ring pivot and constant borders, the kernel of the group-ring border with rows \((L_0,-C),(B,0)\) projects onto \(\ker A\) on affiliated columns, since the auxiliary column has to be \(L_0^{-1}C x\).
The projected range has projection over \(D(J)\) by the same Gram formula, now using injectivity on the bordered kernel on affiliated columns.
Consequently all rational matrices have their kernel projections over \(D(J)\), and for such a matrix \(A\) one recovers
\[
                  A^\dagger=(A^*A+\pi_{\ker A})^{-1}A^* .
\]
This proves \(D(J)=R(J)\) and retains the rank bound (6) by subtracting the integer rank of \(L_0\).
Taking \(J\) trivial gives both assertions on the first factor.

For a finite marking this also concerns the original two fractions and the commutator equation on the tracial \(L^2\) space with trace vector \(\Omega\).
Use the [balancing proof of C131 v1](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank), with \(P_\Omega\) the projection onto \(\mathbb C\Omega\) and \(\rho(G_j)\) right multiplication by the marked unitaries \(G_j\).
For \(s,a,b,t\) in the bounded algebra with \(s,t\) affiliated units and \(u=s^{-1}a=bt^{-1}\), the equation with finite-rank bounded \(T_j\)
\[
              \sum_j[\rho(G_j),T_j]=sP_\Omega b-aP_\Omega t
\]
implies \(u\otimes 1=1\otimes u\) over the marked algebra by applying the inverse tensor identification and clearing the two outer denominators.
Passing to the tensor product over the regular \(D(J)\) forces \(u\in D(J)\) by the [regular-ring dominion argument](Yin_C_A0131_v1.md#the-equalizer-in-the-affiliated-ring).
Conversely the [pencil construction of C131 v2](Yin_C_A0131_v2.md#constructing-the-finite-rank-operators) gives both fractions and the tuple simultaneously, with no boundedness hypothesis on \(u\).

#### Injectivity and exact restrictions of the trace

At \(J\) trivial, compare the free product with the corresponding free product where the seven old generators are unshifted.
Use the same linearization of a given group-ring matrix and the maximum in (8) over complex projections.
For every such fixed projection the first vertex rank can only increase in passing from the unshifted to the shifted representation by the specialization comparison.
The second is unchanged.
Thus the nullity cannot increase.

At the unshifted representation all matrix ranks are integral by (8), as both vertices have integral ranks.
The group algebra embeds by the algebraic free product of the two faithful copies, using the centered tensor decomposition of [C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion).
Hence each nonzero group-ring scalar there has rank one.
It follows that each still has rank one in the shifted representation.
The latter trace differs from the regular one on \(F_9\), since otherwise the generated tracial algebra would be the regular one by the trace Hilbert space identification, and its rational scalar \(v\) could not have rank strictly between zero and one.

The trace vanishes on words whose image under the projection onto \(F(h,k)\) killing the first seven letters is nonidentity.
Indeed in the expansion by centering first-factor blocks, any scalar replacement of a second-factor group word with nonzero trace requires that word to be the identity, and alternating centered terms have zero trace.
The [two-letter change of basis in C1974](Yin_C_A1974_v1.md#keeping-prescribed-subgroup-traces) now applies, using the [basis construction of C1331](Yin_C_A1331_v1.md#a-projection-injective-on-each-of-finitely-many-subgroups).
For each prescribed finite list of finitely generated infinite-index subgroups, precompose by one automorphism making the projection injective on each.
This yields the asserted regular traces on those subgroups without changing the generated algebras or the product calculations.
For a finite ball use the cyclic subgroups of its nonidentity words.

### Why none of the monomial tests can work here

Fix any allowed \(J\), including the trivial group, and use the represented \(F_9\times J\) as coefficient algebra.
For each subset \(I\) of the nonnegative integers use the independent central extension \(L_I\) of [C2090 (2)](Yin_C_A2090_v1.md#a-family-of-solvable-factors).
It is amenable and locally indicable.
Thus \(J\times L_I\) is again allowed by [JZLA20, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) with kernel \(J\).
Every rational matrix rank for every one of these products belongs to the same countable set (6).

Write \(u,y\) for the generators of \(L_I\) and \(Y=u^2 y u^{-2}\).
For a rational rectangular matrix \(A(z_0)\) on the coefficient algebra times an extra central infinite cyclic group, consider
\[
           \begin{pmatrix}
              -y A(u)&A(u)\\
              -y A(u)Y&A(u)Y
           \end{pmatrix}.                                      \tag{9}
\]
The substitution of \(u\) for the cyclic generator \(z_0\) preserves the actual inverse gates by tensor inclusion and the regular trace on the second group.
Suppose
\[
             A(z_0)e_0=z_0^j C,\qquad
             f_0 A(z_0)=z_0^j D_0,\qquad
             \operatorname{rk}(f_0 C)>0,
\]
with projections and affiliated matrices over the coefficient algebra and \(j\ge0\).
The rank of (9) increases strictly when the set \(I\) is enlarged so as to add \(j\).
Here one needs only the independent-center part of [C2098 (3)](Yin_C_A2098_v1.md#splitting-a-single-coefficient).
The following details explain its use for a represented first factor.

Cut \(e_0,f_0\) down to the initial and final supports of \(a=f_0 C=D_0 e_0\).
Then \(A(u)\) has blocks \((a u^j,b u^j)\) in the first row and \(\binom{a u^j}{c u^j}\) in the first column with constant coefficient matrices.
Clear the crossed entries by triangular elimination using \(c a^\dagger,a^\dagger b\), which commute with the entire last group.
The isolated block contributes \(\operatorname{rk}a\) to (9) plus \(\operatorname{rk}a\) if \(j\in I\), by the remaining pivot
\[
               ((u^jYu^{-j})y-y(u^jYu^{-j}))\,a u^j .
\]
The coefficient is zero or an affiliated unit by the infinite-order central commutator in C2090.

The [remainder comparison of C2098](Yin_C_A2098_v1.md#comparing-the-remainder) applies to these same triangular operations.
A Schur border for the remainder uses only finite words in \(L_I\) with coefficients in the fixed affiliated algebra and invertible blocks of constant rank.
A common right denominator makes the coefficients bounded without changing ranks.
On a finite window of the common quotient \(\mathbb Z\wr\mathbb Z\), specializing added central variables to one cannot increase rank by [C12 v2](Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices).
The compression ranks lie between \(|B|r\) and \(|SB|r\) for global rank \(r\), window \(B\) and support \(S\) containing the identity, by compression of the kernel and range as in the finite-support argument above.
Here the window coefficient algebra includes the center of \(L_I\) with its regular trace.
Taking Følner sets therefore gives nondecrease for the remainder.
All comparisons use only the last group's regular representation.

If infinitely many indices were detected, reverse \(z_0\) if necessary and index the detected nonnegative positions by the rationals in \((0,1)\) without repetition.
Take \(I\) to consist of the positions below a real cut in \((0,1)\).
Any two different cuts differ at a detected position and yield different ranks in (9).
This contradicts countability in (6).
Thus the two-sided test has finite support for every \(A\).

Finally, if any rational \(w\) satisfies (1) at all orders, use
\[
               A(z_0)=(1-P_1)(1-z_0 v/2)^{-1}(1-Q_1).
\]
The pivot is invertible almost everywhere by maximal rank at zero, using [C143](Yin_C_A0143_v1.md#full-rank-away-from-a-countable-set), so this is a rational matrix.
The [successive-image calculation of C2098](Yin_C_A2098_v1.md#inverses-on-the-successive-images) takes place on affiliated columns, also here.
In detail the idempotents \(E_j=(1-Q_1)(P_j-P_{j+1})\) and \(F_j=(1-P_1)(Q_j-Q_{j+1})\), with \(P_0=Q_0=1\), are intertwined by \(v^j\) with inverse \(w^j\) between their images.
Their common rank is \(\operatorname{rk}v^j-2\operatorname{rk}v^{j+1}+\operatorname{rk}v^{j+2}\).
On the input image of \(E_j\) and on the output rows of \(F_j\) the resolvent expression has only degree \(j\), with coefficient \(2^{-j}v^j\) on the selected input and \(2^{-j} F_j v^j\) on the selected rows.
Taking the orthogonal projections onto the images of \(E_j,F_j^*\) gives the two-sided test with that rank.
Only the support identities and (1) enter these assertions.
For the chosen \(v\) this rank is \(\delta_j\), positive infinitely often.
This is the contradiction.
In fact the same reasoning rules out any rational pair with nonstabilizing powers in these algebras.

### Consequence for the fixed-group question

For a fixed regular division closure the finite tests are automatic, and (2) gives even a common limiting inverse for all powers.
The model shows that these facts, the entire power rank sequence, scalar injectivity, factoriality and any prescribed finite family of the subgroup trace restrictions still allow every one of the tested products to have regular division closure.
In particular, replacing rationality in [C2098 (7)](Yin_C_A2098_v1.md#inverses-on-the-successive-images) by membership in the rank closure cannot be justified from these tracial hypotheses.
The obstruction concerns the whole represented algebra, including every rational test in the extra variable and even the one-sided all-order inverses above.

For a torsion-free group with its actual regular trace, a focused test is (3b) when the orthogonal kernel projection already preserves every image.
Does the projection onto \(I_1\) along a complement invariant under all the idempotents \((v^\dagger)^jv^j\) admit a rational choice in this case?
Equivalently, test whether solutions of the finite linear systems admit uniform bounds on realization size and support, allowing the choice to vary with the order.
Any proposed bound using only the preceding data fails in the representation above.
If the uniform bound holds at an actual nonstabilizing input, the fixed-group argument gives (1) for all orders inside its division closure.
Then [C2098 (4)](Yin_C_A2098_v1.md#statement) yields a product with a kernel projection entry outside the actual division closure, satisfying both fractions and the commutator equation for that same entry by [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected).
This conditional implication supplies neither such an input nor a decision on universal deletion.

## Current assessment

[Selected decision](#decision-reviewed-compatible-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:50 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence and rank control (1)–(2), uniform rational realizations and (3a)–(3b), and the factor representation with prescribed power ranks, regular products, trace restrictions and finite detection. |
| argument | [Argument](#argument) | All steps from the strong inner inverse relations to the contradiction using (9), including every change of representation, coefficient division ring and product, at the stated scopes. |
| dependency | [Ber18](../audits/literature/Ber18/Yin_U001.md#ber18-u001) | Strong inner inverse definition and the equivalent relations (3) in the final author preprint. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular module calculus, matrix regularity and relative inverses. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Completeness of the affiliated algebra for rank and continuity of operations. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Schur realizations and matrix Gram inversion. The explicit two fractions and finite-rank operators work on the represented tracial space. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels of polynomial matrices over a finite tracial algebra. |
| dependency | [C778](Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Central polynomial variables, fractions and common denominators over division rings. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Evaluation of affiliated operations on central measurable fibers. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 on extension by a locally indicable quotient with strong Atiyah kernel. |
| dependency | [C126](Yin_C_A0126_v1.md#decision-nonregular-half-kernel) | Cayley expansion method for the injectivity of the algebra in the unshifted representation, adapted here. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximal rank almost everywhere on central parameters for rectangular matrices over finite tracial algebras. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Normal embeddings and free product realization. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Free product rank transfer and injectivity by centered tensors. |
| dependency | [C142](Yin_C_A0142_v1.md#decision-free-amalgam-atoms) | Expected support and recovery of the kernel of a sum, with the tracial adaptation proved here. |
| dependency | [C119](Yin_C_A0119_v1.md#decision-coamenable-cyclic-edge) | Finite subgroup-coordinate support using amenability of the quotient, adapted to tracial coefficients. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projection formula and support of the expectation of the common kernel. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Algebraic balancing on the trace Hilbert space, regular equalizer and the final implication for the regular representation. |
| dependency | [C1974](Yin_C_A1974_v1.md#decision-reviewed-repeated-kernels) | Change of marking to retain finitely many subgroup trace restrictions. |
| dependency | [C1331](Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) | Choice of the two-generator projection injective on the prescribed subgroups. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Solvable groups with independent central coordinates and their commutators. |
| dependency | [C2098](Yin_C_A2098_v1.md#decision-reviewed-monomial-sections) | Two-sided monomial sections, splitting, remainder comparison, the successive-image test and fixed-group implication. |
| dependency | [C143](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Full rank of the central resolvent pivot away from a countable exceptional set. |
| support | [NS18](../audits/literature/NS18/Yin_U001.md#ns18-u001) | Finite power theorem for comparison. Finite choices with the rank estimate are proved here. |
| support | [C149](Yin_C_A0149_v1.md#vanishing-order-and-the-rank-of-a-bordered-matrix) | Earlier bounded realization argument. |
| support | [C2101](Yin_C_A2101_v1.md#a-sequence-of-rank-residues-on-the-product) | Bernoulli ranks for comparison. |

### Decision reviewed-compatible-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:58 |
| status | proved |
| reason | I accept the proof. Splitting short chains controls the distance between all later choices in rank. The fixed support and size requirement concerns actual inversion, and in the example specialization gives a common countable set of ranks for the tested products. Its trace on the whole group is different from the regular trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence and rank control (1)–(2), uniform rational realizations and (3a)–(3b), and the factor representation with prescribed power ranks, regular products, trace restrictions and finite detection. |
| argument | [Argument](#argument) | All steps from the strong inner inverse relations to the contradiction using (9), including every change of representation, coefficient division ring and product, at the stated scopes. |
| dependency | [Ber18](../audits/literature/Ber18/Yin_U001.md#ber18-u001) | Strong inner inverse definition and the equivalent relations (3) in the final author preprint. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular module calculus, matrix regularity and relative inverses. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Completeness of the affiliated algebra for rank and continuity of operations. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Schur realizations and matrix Gram inversion. The explicit two fractions and finite-rank operators work on the represented tracial space. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels of polynomial matrices over a finite tracial algebra. |
| dependency | [C778](Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Central polynomial variables, fractions and common denominators over division rings. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Evaluation of affiliated operations on central measurable fibers. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 on extension by a locally indicable quotient with strong Atiyah kernel. |
| dependency | [C126](Yin_C_A0126_v1.md#decision-nonregular-half-kernel) | Cayley expansion method for the injectivity of the algebra in the unshifted representation, adapted here. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximal rank almost everywhere on central parameters for rectangular matrices over finite tracial algebras. |
| dependency | [C1299](Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) | Normal embeddings and free product realization. |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Free product rank transfer and injectivity by centered tensors. |
| dependency | [C142](Yin_C_A0142_v1.md#decision-free-amalgam-atoms) | Expected support and recovery of the kernel of a sum, with the tracial adaptation proved here. |
| dependency | [C119](Yin_C_A0119_v1.md#decision-coamenable-cyclic-edge) | Finite subgroup-coordinate support using amenability of the quotient, adapted to tracial coefficients. |
| dependency | [C7 v13](Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Free projection formula and support of the expectation of the common kernel. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Algebraic balancing on the trace Hilbert space, regular equalizer and the final implication for the regular representation. |
| dependency | [C1974](Yin_C_A1974_v1.md#decision-reviewed-repeated-kernels) | Change of marking to retain finitely many subgroup trace restrictions. |
| dependency | [C1331](Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) | Choice of the two-generator projection injective on the prescribed subgroups. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Solvable groups with independent central coordinates and their commutators. |
| dependency | [C2098](Yin_C_A2098_v1.md#decision-reviewed-monomial-sections) | Two-sided monomial sections, splitting, remainder comparison, the successive-image test and fixed-group implication. |
| dependency | [C143](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Full rank of the central resolvent pivot away from a countable exceptional set. |
| support | [NS18](../audits/literature/NS18/Yin_U001.md#ns18-u001) | Finite power theorem for comparison. Finite choices with the rank estimate are proved here. |
| support | [C149](Yin_C_A0149_v1.md#vanishing-order-and-the-rank-of-a-bordered-matrix) | Earlier bounded realization argument. |
| support | [C2101](Yin_C_A2101_v1.md#a-sequence-of-rank-residues-on-the-product) | Bernoulli ranks for comparison. |
| review | [R2078](../audits/reviews/Yin_R_A2078_v1.md#finding) | Independent review through (9) including the two linear systems, fiber specializations, free products, scalar injectivity and tracial adaptation of the monomial test. |
