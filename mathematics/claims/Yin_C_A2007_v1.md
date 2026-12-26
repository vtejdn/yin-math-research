---
author: Yin
---

# Uniform covering numbers of solution projections and exceptions for moving labels

A rank test with two coordinates in [C2002](Yin_C_A2002_v1.md#a-finite-bound-for-polynomial-systems) can use arbitrary distinct group elements on a torsion-free group.
There is a uniform bound on the number of exceptions, even when the parameters in the system vary separately at every element.
A delegated researcher for Yin on 26 December 2026 UTC developed the two-coordinate proof, using nearly diagonal changes of bases of scalar evaluations.
I checked the selection and found that it also bounds the covering numbers of **all** the solution projections in trace Hilbert space, independently of the tracial algebra and the coefficients.
This strengthens the compactness in [C973](Yin_C_A0973_v1.md#statement) for these systems.
It gives a test for any number of labels in any discrete group by excluding a uniformly bounded set of pairwise quotients.

The estimates concern [A0001](../tasks/Yin_T_A0001_v1.md#contract) on [S99](../strategies/Yin_S_A0099.md#route) and the marked test of [A0003](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#route).
They do not require a separate tensor factor for the varying labels.

## Statement

### Projected solution spaces

Use a finite von Neumann algebra \(\mathcal M\) with faithful normal tracial state \(\tau\), \(U=L^0(\mathcal M)\), and let \(\mathrm t\) sum the traces on matrix diagonals.
Use rank \(\operatorname{rk}\) given by this trace of either support.
Fix \(b\ge n\ge1\), \(s\ge0\), \(\ell\ge1\) and \(0<\epsilon<1\).
Let \(K(p)\) have \(b\) rows, any finite number of columns and entries polynomial of total degree at most \(\ell\) in \(p\in\mathbb C^s\), with coefficients in \(U\).
Define the projection \(P(p)\in M_n(\mathcal M)\) by
\[
  U^{1\times n}P(p)=
   \{w\in U^{1\times n}:\exists w'\in U^{1\times(b-n)},\quad
                  (w,w')K(p)=0\}.
\]
All dimensions below are on affiliated modules as in [C837](../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), using adjoints to pass to rows.
Indeed, for a matrix \(X\) with relative inverse \(X^\dagger\), its row image is the row module of \(X^\dagger X\) and its row kernel is the row module of \(I-XX^\dagger\).
The two support projections have equal trace, giving rank plus nullity equal to the input dimension.
The same subtraction holds on a submodule represented by a projection by first restricting the map to that projection.

Write \(\|A\|_2^2=\mathrm t(A^*A)\).
For each \(0<\epsilon<1\) there is a bound \(C(b,s,\ell,\epsilon)\) on the number of trace Hilbert space balls of radius \(\epsilon\) needed to cover
\[
                        \{P(p):p\in\mathbb C^s\}.
\]
The centers may be taken from this set.
The bound does not use \(n\), the number of columns of \(K\), the tracial algebra, its generators, or any estimates on norms or inverses.
The same is true for the projection onto the solution space or graph of a fixed template as in C973, with the bound allowed to depend on that template.
This assertion uses a single evaluation of the letters while varying all scalar coefficients.

In the regular representation of an arbitrary discrete group \(G\), for each such \(K\) there is a finite set \(F\subset G\), of size bounded in terms of \(b,s,\ell,\epsilon\) alone, such that for every \(p\),
\[
 \operatorname{rk}(P(p)v)\ge\mathrm t(P(p))/n-\epsilon
 \quad\text{if}\quad v=(g_i)_{i=1}^n,\qquad
                   g_i g_j^{-1}\notin F\quad(i\ne j).
\]
Here \(v\) is a column.
In particular for \(n=2\) no torsion assumption is necessary for a bound on the number of exceptions below.

### An explicit count for two coordinates

When \(n=2\) and \(\mathcal M\) is the group von Neumann algebra of a torsion-free discrete group \(G\) with its regular trace, call \(g\in G\) exceptional if some \(p\) satisfies
\[
       \operatorname{rk}\left(P(p)\binom{1}{g}\right)
                 <\mathrm t(P(p))/2-\epsilon .                     \tag{1}
\]
The following bound allows the witnesses \(p\) to vary arbitrarily with \(g\).
For constant systems one may use \(\ell=1\), and for \(\epsilon\ge1\) no element can satisfy (1).
Take \(\eta=\epsilon/2\) and the least positive integer \(m\) with
\[
   (1+\eta/b)^m>D=\binom{m\ell+s}{s}.
\]
Such an \(m\) exists by polynomial growth.
Put
\[
    \delta=\eta^2/(32D^2),\qquad q=\delta/16,\qquad
    c=2+\lceil64/q\rceil^2,\qquad L=2D+3.
\]
Write \(R_k(t;r)\) for a finite Ramsey number guaranteeing \(t\) homogeneous indices under any coloring of \(k\)-subsets by at most \(r\) colors.
Use [the finite coloring argument in C1918](../claims/Yin_C_A1918_v1.md#counting-at-one-point), with [Ramsey, Section I, Theorem B](../audits/literature/Ram30/readme.md#yin) for attribution.
Set
\[
 \begin{split}
   N_D&=\max\big(\{L\}\cup
       \{R_{h+2}(L;c^{h-1}):2\le h\le D\}\big),\\
   N_{j-1}&=R_j\big(N_j;(D+1)^{m+1}\big)
                                \qquad(j=D,D-1,\ldots,1).
 \end{split}
\]
Then the number of exceptional group elements is at most
\[
                    (1+\lfloor b/\eta\rfloor)^2(N_0-1).            \tag{2}
\]
The same argument works for a family of unitaries in a finite von Neumann algebra with a faithful normal tracial state if \(u^*v\) is Haar for every two different members \(u,v\).

We use the same integer recursion to give a covering bound, changing only the choice of \(\eta\) as specified in the proof.
The [power criterion](#simultaneous-tests-of-the-pairwise-quotients) and the [consequence for the right translates](#right-translates-for-a-fixed-input) below are also part of the statement.

## Argument

### Selection of scalar bases

Take an ordered list of at least \(N_D\) vectors in \(\mathbb C^h\), \(1\le h\le D\), with every \(h\) of them independent.
We will select \(2h\) indices in the order
\[
                  a_1<b_1<a_2<b_2<\cdots<a_h<b_h
\]
such that the two basis matrices \(A,B\), formed with the indicated \(a\)-columns and \(b\)-columns respectively, satisfy the following.
There are invertible scalar diagonal matrices \(S,T\) such that
\[
       W=SA^{-1}BT,\qquad W_{ii}=1,\qquad
       |W_{ji}|\le\sqrt{2\delta}=\eta/(4D)\quad(j\ne i).             \tag{3}
\]
For \(h=1\) divide by the single nonzero entry.
Assume \(h\ge2\).

#### Five points on the projective line

For four ordered distinct points of the complex projective line, numbered in their order, use
\[
       r(1,2,3,4)=\frac{[12][34]}{[13][24]},
\]
where the brackets are two-column determinants of representatives.
This is invariant under invertible changes of coordinates and rescaling of representatives.
Color \(r\) according to the regions \(|r|<q\), \(|r|>4\), and a partition of the remaining annulus into sets of diameter less than \(q/4\).
The \(c\) colors suffice by dividing each side of the square \([-4,4]^2\) into \(\lceil64/q\rceil\) intervals.

If the five ordered four-point subsets of a five-point list have the same color, that color must be \(|r|<q\).
Indeed, send the first and last points to \(\infty,0\), and write the middle three as \(z_2,z_3,z_4\).
Then
\[
 \begin{aligned}
    x&=r(1,2,3,5)=z_3/z_2,\qquad y=r(1,3,4,5)=z_4/z_3,\\
    r(1,2,4,5)&=xy,\qquad
    u=r(1,2,3,4)=\frac{x(1-y)}{1-xy},\qquad
    v=r(2,3,4,5)=(1-u)y .
 \end{aligned}
\]
If \(|x|,|y|>4\), then \(|u|\le(1+1/4)/(1-1/16)<4\).
In a common annular cell, \(|1-y|=|x-xy|/|x|<1/4\) and \(|u|=|y-v|/|y|<1/4\), contradicting \(|y-u|<q/4\).

#### From consecutive positions to arbitrary positions

For each ordered \((h+2)\)-subset, color it by \(h-1\) entries.
For entry \(j\), quotient \(\mathbb C^h\) by the span of the \(h-2\) vectors outside positions \(j,j+1,j+2,j+3\) in that subset.
The remaining four give distinct projective points in the two-dimensional quotient by the independence assumption.
Use the color of their cross-ratio.
Pass to \(L\) homogeneous indices.
For each \(j\) fix \(j-1\) indices at the beginning and \(h-j-1\) at the end of this list.
At least five indices remain between them.
Keeping the outside vectors fixed and choosing any four of these five gives the same color at position \(j\), in the same quotient.
The five-point argument proves \(|r|<q\) at every consecutive quadruple of every \((h+2)\)-subset of the retained list.

In fact for every four positions of such a subset, quotienting by the other \(h-2\) vectors gives
\[
                              |r|<\delta .                           \tag{4}
\]
To see this, write \(F\) for the \(h\)-by-\((h+2)\) matrix on the subset, and take a two-row matrix \(Z\) whose rows are transposes of a basis of \(\ker F\).
Every two columns of \(Z\) are independent since projection of \(\ker F\) onto those two coordinates is an isomorphism by independence of the other \(h\) columns of \(F\).
The absolute value of each two-column minor of \(Z\) is proportional to the absolute value of the complementary maximal minor of \(F\), with one common factor.
Indeed after reducing \(F\) to \([I_h\ X]\) one can take \(Z=[-X^{\mathrm t}\ I_2]\).
The assertion follows by expansion along the identity columns, and basis changes multiply each set of minors by a common factor.

For any four positions, the two-column determinants in the quotient are proportional in absolute value to the maximal minors obtained by adjoining the \(h-2\) outside columns to each pair.
Passing to \(Z\) exchanges each such pair with its complementary pair in the four positions.
This preserves the modulus of the cross-ratio.
Thus a single list of \(h+2\) projective points, the columns of \(Z\), has \(|r|<q\) on every consecutive quadruple.

Send the first point to infinity and denote the others by \(z_2,\ldots,z_{h+2}\).
Set \(d_i=|z_i-z_{i+1}|\) for \(2\le i\le h+1\).
We have \(d_3<q(d_2+d_3)\) from the first quadruple, and for \(4\le i\le h+1\),
\[
 d_{i-2}d_i<q(d_{i-2}+d_{i-1})(d_{i-1}+d_i).
\]
Since \(q<1/16\), induction gives \(d_i<4q d_{i-1}\) for all \(i\ge3\).
Indeed the induction step gives \(d_i<q(1+4q)(d_{i-1}+d_i)\).
For \(2\le i<j\le h+2\), the sum of the distances beyond the first step is at most \(d_i/3\).
Thus
\[
           2d_i/3\le |z_i-z_j|\le4d_i/3.
\]
For \(i<j<k<l\) the resulting bound on the modulus of the cross-ratio is \(4d_k/d_j<16q=\delta\), with the first distance ratio replaced by one if \(i=1\).
This proves (4).

#### Rescaling the transition matrix

Take any \(2h\) retained indices in alternating order as above.
Write \(C=A^{-1}B\), with all entries nonzero by independence and Cramer's rule.
Set \(M_{ji}=C_{ji}/C_{ii}\).
We claim
\[
 \begin{aligned}
    |M_{ji}M_{ij}|&\le2\delta &&(i<j),\\
    |M_{ji}|&\le2|M_{ki}M_{jk}| &&(i<k<j\ \text{or}\ j<k<i).
 \end{aligned}                                                       \tag{5}
\]
For the first inequality quotient by the span of all \(a\)-columns except \(a_i,a_j\).
Cramer's rule identifies \(|M_{ji}M_{ij}|\) with
\[
   \left|\frac{[a_i b_i][a_j b_j]}{[a_i b_j][b_i a_j]}\right|
                         =\left|\frac{r}{1-r}\right|,
\]
where \(r\) is taken in order \(a_i,b_i,a_j,b_j\).
Here and below we use \([13][24]-[12][34]=[14][23]\), by direct expansion.
For the second inequality quotient by all \(a\)-columns except \(a_j,a_k\).
Now
\[
 \left|\frac{M_{ji}}{M_{ki}M_{jk}}\right|
   =\left|\frac{C_{ji}C_{kk}}{C_{ki}C_{jk}}\right|
   =\left|\frac{[a_k b_i][a_j b_k]}{[a_j b_i][a_k b_k]}\right|.
\]
For \(i<k<j\) use the order \(b_i,a_k,b_k,a_j\) to obtain \(|r/(1-r)|\).
For \(j<k<i\) use the order \(a_j,a_k,b_k,b_i\) to obtain \(|1/(1-r)|\).
Each quotient uses four positions among the indicated \(h+2\) columns, so (4) proves (5).

Choose a positive diagonal matrix \(H\) recursively so that \(W=H^{-1}MH\) has \(|W_{i,i+1}|=|W_{i+1,i}|\), taking
\[
         H_{i+1,i+1}/H_{ii}=\sqrt{|M_{i+1,i}/M_{i,i+1}|}.
\]
Both inequalities in (5) persist under this conjugation.
The neighboring entries have modulus at most \(\sqrt{2\delta}\), and iterating the second inequality gives a bound \(2^{|i-j|-1}(\sqrt{2\delta})^{|i-j|}\) for every off-diagonal entry.
Since \(2\sqrt{2\delta}<1\), this proves (3) with \(S=H^{-1}\) and \(T=\operatorname{diag}(C_{ii}^{-1})H\).

### The evaluation map with noncommuting labels

Attach distinct group elements \(g_i\) to the indices, and set
\[
         D_a=\operatorname{diag}(g_{a_j}),\qquad
         D_b=\operatorname{diag}(g_{b_j}).
\]
We bound the nullity of the map on pairs of affiliated rows of length \(h\) given by
\[
     (u,v)\longmapsto
          (uA+vAD_a,\ uB+vBD_b).                                    \tag{6}
\]
Use the variables \(uA,vA\) and subtract the first output times \(C\) from the second.
The first output determines \(uA\) uniquely once \(vA\) is fixed.
Thus the nullity equals that of right multiplication by \(CD_b-D_aC\).
Multiplying on the left and right by \(S,T\) preserves the rank, and the scalar diagonal matrices commute with \(D_a,D_b\).
We obtain
\[
          E=WD_b-D_aW,\qquad
          E_{ji}=W_{ji}(g_{b_i}-g_{a_j}).
\]
By (3), writing \(E_0=D_b-D_a\), one has
\[
             \|E-E_0\|\le 2h\sqrt{2\delta}\le\eta/2.
\]
Indeed the norm of the matrix of operators is bounded by the norm of the scalar matrix of their norms, hence by \(h\) times the largest entry norm.

For each \(i\), \(g_{a_i}^{-1}g_{b_i}\) has infinite order, so its nonzero integral powers have trace zero and its law is Haar.
Consequently
\[
   \tau\left(\mathbf1_{[0,\eta)}(|g_{b_i}-g_{a_i}|)\right)
         =\frac{2}{\pi}\arcsin(\eta/2)\le\eta/2
\]
by circle length and convexity of \(\arcsin\) on \([0,1]\).
On the range of \(\mathbf1_{[\eta,\infty)}(|E_0|)\), left multiplication by \(E\) on Hilbert space columns is bounded below by \(\eta/2\).
This gives rank at least \(h-\eta h/2\) by polar decomposition of the restriction.
The two supports have equal trace, so the nullity of (6) on affiliated rows is at most \(\eta h/2\).
This estimate uses no injectivity assertion for a general element of \(\mathbb C G\).

### Interpolation for two coordinates

Suppose there were more than (2) exceptions, and take a finite list exceeding (2).
For each index choose \(p_i\) witnessing (1).
As in [C2002 (7)–(8)](../claims/Yin_C_A2002_v1.md#interpolating-on-a-finite-set), let \(a(p)\) be the dimension of the full row kernel and \(a_0(p)\) that of its part with first two entries zero.
Thus \(\mathrm t(P(p))=a(p)-a_0(p)\).
Grouping by the two integer parts after division by \(\eta\) leaves at least \(N_0\) indices in one class, with
\[
    A_0\le a(p_i)<A_0+\eta,\qquad B_0\le a_0(p_i)<B_0+\eta .
\]
For \(j=1,\ldots,D\) successively color the \(j\)-subsets by the vector of dimensions of scalar polynomials of degree at most \(d\) restricted to their \(p_i\)'s, for \(d=0,\ell,\ldots,m\ell\).
There are at most \((D+1)^{m+1}\) colors at each step.
The choice of \(N_0\) leaves \(N_D\) indices homogeneous for all these sizes.

On the retained list denote the restricted polynomial space of degree at most \(d\) by \(H_d\), its dimension by \(h_d\).
Since \(h_0=1\) and \(h_{m\ell}\le D\), some \(d\) among \(0,\ell,\ldots,(m-1)\ell\) satisfies \(h_{d+\ell}\le(1+\eta/b)h_d\).
Write \(h=h_d\).
Some \(h\) evaluations are independent, so by homogeneity every \(h\) of them are.
This includes the case of repeated parameter values when \(h=1\).
In a basis \(f_1,\ldots,f_h\) of \(H_d\), use the columns \((f_j(p_i))_{j=1}^h\) and select the \(2h\) indices given by (3).

Use the full retained list to impose \(f(p_i)K(p_i)=0\) on rows \(f\) of length \(b\) over \(H_d\otimes_{\mathbb C}U\).
Let \(V\) be the image of the solution module on the first two entries.
The products are determined by \(h_{d+\ell}\) evaluations, each imposing conditions of rank at most \(b-A_0\).
The solution module with first two entries zero has dimension at most \((B_0+\eta)h\) by injective evaluation on any \(h\) indices.
Thus
\[
      \dim_U V\ge bh-(b-A_0)h_{d+\ell}-(B_0+\eta)h
                  \ge(A_0-B_0-2\eta)h .
\]
In the chosen basis the map \(w\mapsto(w(p_i)\binom{1}{g_i})_i\) at the \(2h\) selected indices is (6), up to output order.
On \(V\) each output has rank at most \(\operatorname{rk}(P(p_i)\binom{1}{g_i})\) because \(w(p_i)=w(p_i)P(p_i)\).
By (1) the sum of these ranks is strictly less than
\[
      (A_0+\eta-B_0-2\epsilon)h=(A_0-B_0-3\eta)h .
\]
Adding the nullity bound \(\eta h/2\) for (6) contradicts the preceding lower bound on \(\dim_U V\).
This proves (2).

The estimate excludes arbitrarily many movable labels only for a common polynomial system with bounded \(b,s,\ell\) and a fixed positive gap in (1).
It leaves open whether a least fractional group-ring matrix forces such a family, and does not settle the integrality question in A0001.

### Bounding the number of balls

Take now arbitrary \(1\le n\le b\), and reset
\[
                        \eta=\epsilon^2/(16b).
\]
Use the right side of (2) with this \(\eta\), recomputing \(m,D,\delta,q,c,L\) and the Ramsey numbers, as \(C(b,s,\ell,\epsilon)\).
Suppose we can select more points than this bound whose projections have pairwise distances at least \(\epsilon\).
Use the same binning with \(a_0\) measured on the kernel part with **all first \(n\)** entries zero.
Use the same finite colorings, choice of \(d,h\), and the \(2h\) evaluations with matrices \(A,B,S,T,W\) from (3).
The identical argument on polynomial rows gives, for the solution module projected to the first \(n\) entries,
\[
                 \dim_U V\ge (A_0-B_0-2\eta)h.
\]
Write \(P_A=\operatorname{diag}_j P(p_{a_j})\), \(P_B=\operatorname{diag}_j P(p_{b_j})\).
Use row arrays with blocks of size \(n\), and amplify the scalar matrices of size \(h\) by the identity of size \(n\).
Evaluation on the \(a\)-indices is injective on \(V\), and multiplying those values on the right by \(A^{-1}B\) gives the values at the \(b\)-indices.
After right multiplication of the first evaluation by \(S^{-1}\), let its image have projection \(Q\).
Such images have projections in the matrix algebra since we are taking images of kernels on finite affiliated rows.
Since diagonal scalar rescalings preserve the separate block spaces, we have
\[
       Q\le P_A,\qquad Q W(I-P_B)=0,\qquad
       \mathrm t(Q)=\dim_U V,\qquad
       \mathrm t(P_A),\mathrm t(P_B)\le(A_0+\eta-B_0)h.
\]
In operator norm \(\|I-W\|\le h\eta/(4D)\le\eta/4\).
Consequently
\[
 \begin{split}
       \|P_A-P_B\|_2^2
       &=\mathrm t(P_A)+\mathrm t(P_B)-2\mathrm t(P_A P_B)\\
       &\le6\eta h+2\|Q(I-P_B)\|_2^2\\
       &\le6\eta h+2\mathrm t(Q)(\eta/4)^2
                  <h\epsilon^2 .
 \end{split}
\]
Here \(\mathrm t(P_A P_B)\ge\mathrm t(QP_B)\) by positivity after compression, and \(\mathrm t(Q)\le b h\).
The left side sums the squared distances at the \(h\) selected pairs, a contradiction.
Greedily choosing points outside previously chosen open balls therefore gives the covering bound.

The template assertion uses [the graph proof in C837](../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), also with [affiliated letters as in C973](../claims/Yin_C_A0973_v1.md#projections-of-polynomial-systems).
One introduces finitely many intermediate variables and restricts a kernel to the desired coordinates.
Passing to rows uses adjoints, and all conjugated scalar coefficients can be treated as separate parameters.
To keep centers within any smaller family, apply the same separated-list argument directly to that family.

### Simultaneous tests of the pairwise quotients

In the group case take a net of projections \(P_\alpha\) of radius \(\epsilon/(2b)\).
Let \(F\) be the union of the identity and the Fourier sites where **any** entry of any net projection has coefficient of modulus at least \(\epsilon/(2b)\).
Each projection contributes at most \(4b^3/\epsilon^2\) sites by Parseval, since its squared trace Hilbert norm is at most \(b\).
For a projection in the family, each entry thus has every coefficient outside \(F\) of modulus less than \(\epsilon/b\).
Whenever the quotients in the statement avoid \(F\),
\[
 \begin{split}
    \|P(p)v\|_2^2
        &=\sum_{i,j}\tau(P(p)_{ij}g_j g_i^{-1})\\
        &\ge\mathrm t(P(p))-n(n-1)\epsilon/b .
 \end{split}
\]
Since \(\|P(p)v\|^2\le n\), division by \(n\) gives the rank estimate.
For \(n=2\), \(v=(1,g)^{\mathrm t}\), this leaves at most \(2|F|\) exceptions without requiring torsion-freeness.

For clarity, for torsion-free \(G\) a uniform bound on the number of exceptional \(g\) for the column \((1,g,\ldots,g^{n-1})^{\mathrm t}\) follows if the power maps of exponents \(1,\ldots,n-1\) have uniformly bounded fibers, allowing the bound to depend on those fiber bounds.
An exact criterion on a fixed group at fixed \(n\ge2\) for **finiteness** of the exceptional sets in every such polynomial test at every positive gap is finiteness of every such fiber.
Sufficiency follows by taking inverse images of \(F\) for all differences of powers.
For necessity if \(g^j=w\) on an infinite set, \(1\le j<n\), take the constant projection of trace one onto the row module spanned by the row with entries \(-w,1\) at positions \(1,j+1\) and zero elsewhere.
It annihilates each of the indicated columns, so any gap below \(1/n\) works.
It is of the required form with \(K\) the complementary projection.
In the torsion-free group with multiplication
\[
          (a,b)(d,e)=(a+(-1)^b d,b+e)
                         \quad(a,b,d,e\in\mathbb Z),
\]
all elements \((a,1)\) have the same square.
Associativity follows from the sign action, and projection to the second coordinate and then its kernel verifies torsion-freeness.
Thus an extension of the two-coordinate count to those power columns for all torsion-free groups is false already at three coordinates.

### Right translates for a fixed input

Let \(G\) be any infinite finitely generated group.
Fix a marking, an input \(u\in U\), and for each \(j\ge1\) a sequence of distinct elements \(g_{j,1},g_{j,2},\ldots\) in \(G\).
Require \(g_{j,i}g_{j,k}^{-1}\) to leave finite subsets as \(j\to\infty\) for every fixed \(i\ne k\).
Such arrays always exist.
Exhaust the group by increasing finite symmetric sets and choose the elements of sequence \(j\) successively avoiding the current finite set of forbidden quotients with all earlier elements of that sequence.

Use [C2002 (1)](Yin_C_A2002_v1.md#two-choices-of-translates) with the adjoint range required to be
\[
                       \operatorname{span}_{\mathbb C}
                        \{c g_{j,i}^{-1}:1\le i\le r\},
\]
where \(c\) is the common positive denominator, \(r\) is the ordinary rank of the projected commutator sum and the other two requirements are unchanged.
Then the minimum rank tends to \(r_*(u)\) of C2002, including infinity.
In particular the test by bounded ranks on an infinite subsequence works even on infinite torsion groups.

Indeed construction from local uniqueness in [C2000](Yin_C_A2000_v1.md#recovering-all-the-local-relations-at-once) uses only scalar independence of the second factors \(g_{j,i}c\), by distinctness and right cancellation of \(c\).
The tensor calculation there and the [fixed-input gap of C2002 (10)](Yin_C_A2002_v1.md#the-rank-gap-for-a-fixed-input) apply without using an infinite-order element.
The gap uses only the [local uniqueness criterion of C137](Yin_C_A0137_v1.md#statement) for the given marking and the rank sublevels of C128 used in C2002.
For \(0<r<r_*(u)\) the relation matrix after dropping the first row thus has left kernel projection \(P\) of trace at least a fixed \(\delta>0\), and \(P(g_{j,i})_{i=1}^r=0\) on any successful test of rank \(r\).
Apply the pairwise quotient bound with \(\epsilon<\min(1,\delta/r)\) to the same fixed-size relation template.
All quotients eventually avoid the finite set, so this is impossible for all sufficiently large \(j\).
As in C2002, zero rank requires a scalar and the finite union over ranks up to each fixed bound proves convergence.

## Current assessment

[Selected decision](#decision-reviewed-uniform-cover)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:04 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform Hilbert space covering bound, finite exclusions for arbitrary labels, direct two-coordinate estimate, power criterion and test for arbitrary escaping translates. |
| argument | [Argument](#argument) | Entire proof including (1)–(6), the scalar basis and count, rank estimate, uniform metric control, Fourier bounds and both rationality implications. |
| dependency | [C2002](Yin_C_A2002_v1.md#decision-reviewed-power-translates) | Finite interpolation on scalar evaluations, the fixed-input rank gap (10), and the passage to the rank minimum. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated rows, dimensions, supports and the templates for regular expressions. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Solution and graph templates on arbitrary affiliated letters. |
| dependency | [C1918](Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | The finite homogeneous subset principle used in both selections. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Tensor identification, construction of the witnesses and the relation projection test. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Local uniqueness on the fixed marking without a torsion condition. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and maxima used for the fixed input in C2002. |
| support | [Ram30](../audits/literature/Ram30/readme.md#yin) | Attribution for finite Ramsey selection as proved in C1918. |

### Decision reviewed-uniform-cover

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:08 |
| status | proved |
| reason | I accept the proof. Only the direct estimate (2) uses the Haar quotient hypothesis. The covering argument and the test by escaping tuples apply without it. The infinite square fiber shows that in three coordinates distinct bases alone need not suffice for their power columns. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform Hilbert space covering bound, finite exclusions for arbitrary labels, direct two-coordinate estimate, power criterion and test for arbitrary escaping translates. |
| argument | [Argument](#argument) | Entire proof including (1)–(6), the scalar basis and count, rank estimate, uniform metric control, Fourier bounds and both rationality implications. |
| dependency | [C2002](Yin_C_A2002_v1.md#decision-reviewed-power-translates) | Finite interpolation on scalar evaluations, the fixed-input rank gap (10), and the passage to the rank minimum. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated rows, dimensions, supports and the templates for regular expressions. |
| dependency | [C973](Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Solution and graph templates on arbitrary affiliated letters. |
| dependency | [C1918](Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | The finite homogeneous subset principle used in both selections. |
| dependency | [C2000](Yin_C_A2000_v1.md#decision-reviewed-two-ranges) | Tensor identification, construction of the witnesses and the relation projection test. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Local uniqueness on the fixed marking without a torsion condition. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels and maxima used for the fixed input in C2002. |
| support | [Ram30](../audits/literature/Ram30/readme.md#yin) | Attribution for finite Ramsey selection as proved in C1918. |
| review | [R1974](../audits/reviews/Yin_R_A1974_v1.md#finding) | Independent verification of the full statement and argument including the finite count, all covering estimates, the power criterion and the last membership equivalence. |
