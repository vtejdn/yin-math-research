---
author: Yin
---

# Three external boundaries over a cyclic subgroup field

## Statement

Let \(G\) be finitely generated and torsion-free, \(H=\langle h\rangle\) with \(h\ne e\), \(U=L^0(\mathcal N(G))\), \(B=\mathbb C(h)\), and \(D=D_G\).
Start from the original finite-rank commutator equation for \(u\in U\), with arbitrary finite rank on \(h\) and total complex rank at most three on the other labels.
For each occupied external label \(g\notin H\), assume every nonzero element of both \(B+gB\) and \(B+Bg\) is an affiliated unit.
After decomposing the original operators into actual complex rank-one summands and passing to \(U\otimes_B U\), write their nonzero external pairs as \((l_i,r_i,g_i)\), as in (2) below.
If \(u\notin D\), exactly three such terms remain, and the right planes \(E_i=l_i(B+g_iB)\) and left planes \(F_i=(B+Bg_i)r_i\) each have total dimension four over \(B\), with every pair on each side complementary.
Repeated labels are allowed.

The simultaneous bases constructed in (6) below give \(f_i=d_i^{-1}n_i\in D_{\langle H,g_i\rangle}\setminus B\) whose three pairwise differences are all nonunits in \(U\), possibly zero.
Consequently recovery \(u\in D\) holds under the additional assumption, for one pair \(i,j\), that \(D_{\langle H,g_i,g_j\rangle}\) is a division ring and \(D_{\langle H,g_i\rangle}\cap D_{\langle H,g_j\rangle}=B\) inside \(U\).
These additional assumptions are not deduced from the binomial-unit hypotheses.

The explicit rational solution over \(\mathbb Z^4\) below has three bounded rank-one witnesses and realizes the four-dimensional complementary-plane configuration on both sides while belonging to \(D\).
Thus the plane configuration and the original witness assumptions alone do not contradict one another.
The coefficient-change formula (12) and its free-group instance show why combining repeated labels by arbitrary \(B\)-linear operations need not preserve the balanced boundary expression.
None of these assertions settles the unrestricted three-external-rank recovery question or the full A0003 contract.

## Argument

### Original input and the balanced tensor

Let \(G\) be a finitely generated torsion-free group, let \(H=\langle h\rangle\) with \(h\ne e\), and put
\[
 U=L^0(\mathcal N(G)),\qquad B=D_H=\mathbb C(h),\qquad
 D=D_G=\operatorname{Div}_{U}(\mathbb CG).
\]
Use the original finite-rank equation for \(u\in U\), allowing arbitrary finite witness rank on \(h\) and total complex rank at most three on all other marked labels.
For every occupied label \(g\notin H\), assume
\[
 (B+gB)\setminus\{0\}\subset U^\times,\qquad
 (B+Bg)\setminus\{0\}\subset U^\times.                 \tag{1}
\]
The two spans in (1) are respectively right and left \(B\)-spaces.
These assumptions do not assert division of \(D\).

Start with a decomposition of the original finite-rank operators into their actual complex rank-one summands.
The [denominator calculation](../claims/Yin_C_A0189_v1.md#endpoint-spaces) gives a complex tensor identity before passing to \(U\otimes_B U\).
Every term labelled by \(h\) disappears on balancing.
Thus
\[
 \delta_Bu:=u\otimes_B1-1\otimes_Bu
       =\sum_{i=1}^{k}\partial_{g_i}(l_i,r_i),\qquad
 \partial_g(l,r):=lg\otimes_Br-l\otimes_Bgr,\quad k\le3, \tag{2}
\]
with \(l_i,r_i\ne0\) after discarding zero terms and \(g_i\notin H\).
The \(g_i\) may repeat.
The notation \(\partial_g(l,r)\) denotes this expression on a specified pair; it is not asserted to define a map on \(U\otimes_B U\).
All deductions below start from the original solution, rather than assuming an arbitrary balanced model lifts to it.

If \(u\in B\), the desired conclusion already holds.
For \(u\notin B\), the vectors \(1,u\) are independent both in the right \(B\)-space \(U_B\) and in the left \(B\)-space \({}_BU\).
Consequently \(\delta_Bu\) has tensor rank two over \(B\), with first factor space
\(W_E=1B+uB\) and second factor space \(W_F=B1+Bu\).
For example a right relation \(b_0+u b_1=0\) with \(b_1\ne0\) would give \(u=-b_0b_1^{-1}\in B\).
The left argument is identical with the order reversed.

Define
\[
 E_i=l_i(B+g_iB),\qquad F_i=(B+Bg_i)r_i,\qquad
 a=\dim_B\Big(\sum_iE_i\Big)_B,\quad
 b=\dim_B{}_B\Big(\sum_iF_i\Big).                     \tag{3}
\]
Every \(E_i,F_i\) has dimension two on the indicated side.
Indeed \(g_i\notin B\), and if \(l_i d=0\) for nonzero \(d\in B+g_iB\), (1) gives \(l_i=0\), a contradiction.
The argument for \(F_i\) uses the left span in (1).
The fact \(g_i\notin B\) follows from the subgroup Fourier support of a bounded group unitary.

Factoring the \(2k\) signed simple tensors in (2) through \(B^{2k}\) gives
\[
                         2\ge a+b-2k.              \tag{4}
\]
This is the ordinary rank inequality for finite matrices over the field \(B\).
It applies although \(B\) is not central in \(U\): only the right \(B\)-structure of the first factor and left \(B\)-structure of the second factor enter.
Also \(W_E\subseteq\sum_iE_i\) and \(W_F\subseteq\sum_iF_i\), as seen by contracting the opposite tensor factor.

### A necessary four-dimensional configuration

Under (1), a solution with \(k\le2\) gives \(u\in D\) by [C193](../claims/Yin_C_A0193_v1.md#two-ranks-outside-the-subgroup).
For \(k=3\), the following necessary condition for a failure is proved here:
\[
 u\notin D\quad\Longrightarrow\quad
 a=b=4,\qquad E_i\cap E_j=F_i\cap F_j=\{0\}\quad(i\ne j). \tag{5}
\]
In particular each pair of planes on either side is complementary in that side's four-dimensional total space.
Statement (5) does not say that the labels are distinct.

First, if a right space containing \(1,u\) is contained in \(wD\), write \(1=wc\), \(u=wd\) with \(c,d\in D\).
Direct finiteness of the finite affiliated ring gives \(cw=1\), so \(c\in U^\times\), \(w=c^{-1}\in D\), and \(u\in D\).
The left-handed version uses a space contained in \(Dw\).

Suppose \(E_1\cap E_2\ne0\).
Choose \(w=l_1d_1=l_2d_2\ne0\) with \(d_i\in B+g_iB\).
Both \(d_i\) are units by (1), and their inverses belong to \(D\).
Hence \(E_1+E_2\subseteq wD\).
If \(E_3\) meets \(E_1+E_2\) at a nonzero vector \(l_3d_3=wc\), then
\(l_3=wc d_3^{-1}\), so all three \(E_i\) lie in \(wD\).
The preceding paragraph gives \(u\in D\).

If \(E_3\cap(E_1+E_2)=0\), quotient the first factor in (2) by \(E_1+E_2\).
The two first factors in the third term remain independent, so the resulting tensor has rank two and second factor space exactly \(F_3\).
Quotienting the first factor cannot enlarge the second factor space of \(\delta_Bu\); therefore \(F_3\subseteq W_F\).
Both spaces have left dimension two, hence \(F_3=W_F\).
Write \(1=d r_3\), \(u=n r_3\), with \(d,n\in B+Bg_3\).
The nonzero \(d\) is a unit by (1), so \(r_3=d^{-1}\) and \(u=nd^{-1}\in D\).
Both alternatives exclude an intersection \(E_1\cap E_2\) when \(u\notin D\).
The same reasoning applies to every pair.

The proof on the second factor reverses the multiplication sides.
A nonzero \(w=d_1r_1=d_2r_2\) gives \(F_1+F_2\subseteq Dw\).
Intersection with \(F_3\) gives the same conclusion for all three planes; otherwise quotienting the second factor gives \(E_3=W_E\), and a left fraction recovers \(u\).
Thus the \(F_i\) are also pairwise disjoint when \(u\notin D\).

Pairwise disjoint two-dimensional planes force \(a,b\ge4\).
Equation (4), with \(k=3\), gives \(a+b\le8\), proving (5).
This is a necessary reduction under the nonmembership assumption, not a contradiction.

### The remaining differences of two subgroup fractions

Assume \(u\notin D\), so (5) applies.
Choose a right \(B\)-basis \(w_3,z_3\) of \(E_3\) and project it onto the complementary summands \(E_1,E_2\):
\[
              w_3=w_1+w_2,\qquad z_3=z_1+z_2.
\]
Both projections are isomorphisms on \(E_3\), because \(E_3\) is disjoint from each summand.
Therefore \(w_i,z_i\) are a right \(B\)-basis of \(E_i\) for all three indices.
Write
\[
 w_i=l_i d_i,\qquad z_i=l_i n_i,\qquad
 d_i,n_i\in B+g_iB,\qquad f_i=d_i^{-1}n_i.             \tag{6}
\]
The \(d_i\) are nonzero units by (1), the pairs \(d_i,n_i\) are right \(B\)-independent, and
\[
 f_i\in D_{\langle H,g_i\rangle}\setminus B,\qquad
 E_i=w_i(B+f_iB),\qquad z_i=w_if_i.
\]
For this subgroup membership, invertibility of an element affiliated to \(\mathcal N(K)\), \(K=\langle H,g_i\rangle\), is the same in \(U_K\) and \(U_G\).
The subgroup embedding preserves its kernel and adjoint-kernel projections and their traces, so vanishing of both projections is unchanged.
Thus the inverses of \(d_i\) used in (6) belong to the indicated subgroup division closure.
The two basis equations give
\[
                w_1(f_1-f_3)+w_2(f_2-f_3)=0.        \tag{7}
\]
If any one of the three differences \(f_i-f_j\) is an affiliated unit, its inverse belongs to \(D\), and (7), or its rearrangement using \(w_3=w_1+w_2\), places all three planes in one \(wD\).
This would give \(u\in D\).
Hence every difference in this particular simultaneous basis construction is a nonunit:
\[
                            f_i-f_j\notin U^\times
                            \quad(i<j).             \tag{8}
\]
A difference in (8) may be zero.
Unlike the scalar-coefficient argument in C189, no distinct four-site polynomial or pair-subgroup finite-abelianization conclusion has been established here.

One conditional recovery consequence is available.
If, for some pair of occupied indices \(i,j\),
\[
 D_{\langle H,g_i,g_j\rangle}\text{ is a division ring},\qquad
 D_{\langle H,g_i\rangle}\cap D_{\langle H,g_j\rangle}=B
 \quad\text{inside }U,                               \tag{9}
\]
then the corresponding \(f_i,f_j\) are distinct by (6), and their difference is a unit by the first condition in (9), contradicting (8).
Thus (9) is a sufficient extra hypothesis for the three-term recovery.
Neither part of (9) follows here from the individual binomial assumptions (1).

### An actual abelian group realizes the remaining plane configuration

Take \(G=\mathbb Z^4=\langle h,x,y,z\rangle\), with the four independent commuting generators and \(H=\langle h\rangle\).
Set
\[
 d=x+y-2z,\qquad
 l_1=(y-z)d^{-1},\qquad
 l_2=(z-x)d^{-1},\qquad l_3=l_1+l_2=(y-x)d^{-1}.
\]
The nonzero group-ring element \(d\) is an affiliated unit: at fixed \(y,z\in\mathbb T\), its zero equation has at most one value of the independent Haar variable \(x\).
Thus all the displayed fractions belong to \(D\).

Put
\[
 e_1=l_1x,\quad e_2=l_1,\quad e_3=l_2y,\quad e_4=l_2,
 \qquad u=e_1-e_3=\frac{2xy-z(x+y)}{x+y-2z}.
\]
Then
\[
                   e_2-e_4=1,\qquad
                   e_1+e_3=z(e_2+e_4).              \tag{10}
\]
Already in the complex algebraic tensor product \(U\otimes_{\mathbb C}U\), expansion gives
\[
 \delta u
   =2\Psi_x(l_1\otimes l_1)
      +2\Psi_y(l_2\otimes l_2)-\Psi_z(l_3\otimes l_3), \tag{11}
\]
where \(\Psi_g(l\otimes r)=lg\otimes r-l\otimes gr\).
Indeed the right side is
\[
 (e_1-e_3)\otimes(e_2-e_4)
       -(e_2-e_4)\otimes(e_1-e_3),
\]
which equals \(\delta u\) by (10).

This yields actual bounded finite-rank witnesses, not only a balanced tensor model.
Choose
\[
 s=t=d^*d(1+d^*d)^{-1},\qquad a=su,\qquad b=ut,
 \qquad r_1=2l_1,\quad r_2=2l_2,\quad r_3=-l_3.
\]
All \(a,b,sl_i,r_it\) are bounded, since
\(s/d=d^*/(1+d^*d)\) and their remaining numerators are finite Laurent polynomials.
The positive contraction \(s=t\) is injective and therefore an affiliated unit.
With \(\Theta(v\otimes w)\xi=v\tau(w\xi)\), set
\(T_i=-\Theta(sl_i\otimes r_it)\).
Each \(T_i\) has complex rank one, and (11) gives
\[
        \sum_{i=1}^3[\rho_{g_i},T_i]=sP_eb-aP_et,
        \qquad (g_1,g_2,g_3)=(x,y,z).
\]
No witness on \(h\) is needed.

After balancing over \(B=\mathbb C(h)\), the first factor planes are
\[
 E_1=\operatorname{span}_B\{e_1,e_2\},\quad
 E_2=\operatorname{span}_B\{e_3,e_4\},\quad
 E_3=\operatorname{span}_B\{e_1+e_3,e_2+e_4\}.
\]
The second factor planes are the same planes, since the algebra is commutative and the factors \(2,-1\) do not change their spans.
The four \(e_j\) are independent over \(B\).
Multiply a proposed relation by \(d\); the coefficients of the distinct monomials \(xz,yz,x,y\), in that order, force the four coefficients to vanish.
The independent group variables remain algebraically independent over \(\mathbb C(h)\), so this coefficient comparison is valid.
Consequently both total endpoint-space dimensions in (3) equal four, and all three planes on either side are pairwise complementary.

Condition (1) also holds.
For a nonzero \(b_0(h)+g b_1(h)\), \(g=x,y,z\), a common denominator in \(h\) reduces to Laurent polynomials.
Where \(b_1(h)\ne0\), the zero equation specifies at most one value of the independent Haar variable \(g\).
The remaining exceptional \(h\)-values have measure zero, and the case \(b_1=0\) is immediate.
Left and right binomials coincide in this group.

Here \(u\notin B\), by the coefficient of \(xy\) after multiplication by \(d\), but \(u\in D\) by its displayed fraction.
The example therefore realizes all the dimension and plane-incidence data in (5) within an actual torsion-free group.
It disproves the assertion that (1), the original finite-rank equation and this plane configuration are inconsistent.
It does not disprove a conclusion using the additional assumption \(u\notin D\), and it is not a counterexample to A0003.

### Repeated labels and a failed change of coefficients

Repeated labels must remain in the three-term problem.
If their original tensors combine to lower complex rank, the original finite-rank decomposition reduces and the two-term theorem may apply.
An apparent lower tensor rank after balancing over \(B\) is not by itself such a reduction.

For \(c\in B\), direct expansion shows that replacing two equal-label pairs
\[
             (l_1,r_1),(l_2,r_2)
       \quad\text{by}\quad
             (l_1+l_2c,r_1),(l_2,r_2-cr_1)
\]
changes their sum of balanced boundaries by
\[
          l_2[c,g]\otimes_B r_1
             -l_2\otimes_B[c,g]r_1.                 \tag{12}
\]
Thus a \(B\)-linear recombination need not preserve (2), even though it preserves the sum \(l_1\otimes_Br_1+l_2\otimes_Br_2\).
Equation (12) also explains why \(\partial_g\) was not defined as a map on the balanced tensor product.
A central scalar recombination, or one with \([c,g]=0\), has zero error.
The error can be nonzero in the actual group setting: take \(G=F(h,g)\), \(c=h\), and \(l_2=r_1=1\).
Then (12) is \(\delta_B(hg-gh)\), which has rank two because the nonzero bounded group-ring element \(hg-gh\) has Fourier support outside \(H\), and hence is not in \(B\).
This example invalidates the unrestricted coefficient change, not the desired rationality assertion.

There is a second limitation in copying C189's same-label argument.
The scalar argument uses an eigenvector of an invertible two-by-two complex matrix.
Over \(B=\mathbb C(h)\), the matrix
\[
                        \begin{pmatrix}0&h\\1&0\end{pmatrix}
\]
has no eigenvalue in \(B\), since \(X^2-h\) is irreducible there.
The order of a square at \(h=0\) is even, whereas the order of \(h\) is one.
This abstract matrix is only a counterexample to the required eigenvector principle; no realization by original group witnesses is asserted.
Even an available \(B\)-eigenvector would not remove the commutator error (12) without an additional argument.

### Remaining research question and retention boundary

The reduction (5) and the simultaneous fractional differences (6)--(8) are the completed bounded derivation.
The actual abelian example shows that a further argument must use more than the rank inequality and pairwise incidence.
The next structural question is whether the individual binomial-unit hypotheses force an admissible simultaneous basis with at least one unit difference, or give another common-denominator construction.
Coincident fractions in (8), repeated original labels, and the commutator error (12) are explicit unresolved cases.
The stronger subgroup hypotheses (9) are a conditional result, not a consequence of torsion-freeness.

The abelian example and the coefficient-change obstruction are useful failed-mechanism evidence worth retaining with the reduction.
The unrestricted recovery question remains open.


## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:45 |
| status | open |
| reason | The fixed necessary reduction and conditional recovery are awaiting separate proof inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Original witness hypotheses, complementary planes, simultaneous differences and their precise limitations. |
| argument | [Argument](#argument) | Reduction, conditional recovery, actual abelian example and coefficient-change obstruction. |

### Decision reviewed-three-boundaries

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:51 |
| status | proved |
| reason | Independent review verifies the necessary four-dimensional reduction, conditional recovery, actual example and coefficient-change obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The entire conditional result and its stated limitations. |
| argument | [Argument](#argument) | The complete derivations, example and repeated-label obstruction. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0251_v1.md#three-external-boundaries) | Exact statement, entire argument and necessary dependency interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-three-boundaries)
