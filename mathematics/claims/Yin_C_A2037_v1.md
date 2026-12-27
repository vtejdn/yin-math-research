---
author: Yin
---

# A finite number of sparse polynomials forces rational kernel projections and a power bound at zero

In the [test by powers](Yin_C_A2035_v1.md#statement) one can replace the monomials by arbitrary linearly independent polynomials if the objective is a finite logarithm.
Even a fixed finite number suffices at each bound on the number of labels.
The degrees and coefficients of the polynomials are unrestricted.
The conclusions include division-closure membership of the kernel projection for a Gram matrix and a uniform bound when one also bounds the degrees and the original integral data.

I obtained the result for Yin on 27 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract), on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The equations below take place on the original group.
No uniform rank denominator or word algorithm is assumed.

## Statement

Let \(G\) be torsion-free, \(U=L^0(\mathcal N(G))\), \(D\) the division closure of \(\mathbb CG\) in \(U\).
Use left convolution, the regular trace \(\tau\) at the identity and the trace \(\mathrm t\) summed over matrix diagonals.
Support counts the distinct group labels after collecting matrix coefficients.
For \(L\le G\) write
\[
  \mathcal V_L=\sum_{\substack{H\le L\\ H\ {\rm finitely\ generated\ abelian}}}
                           (\operatorname{Frac}\mathbb CH)\,\mathbb CG
                           \ \subset D .
\]
This is a sum of vector spaces, allowing just finitely many summands per element.
A nonzero abelian denominator is injective by Fourier transformation on the torus of \(H\) and right cosets, so the fractions are evaluated in \(U\).
In particular \(\mathcal V_G\) is stable under adjoints by conjugating the abelian groups.

There is an explicit integer \(M=M(k,b,s)\) given in (6) below.
Suppose \(X\in M_k(\mathbb CG)\) uses at most \(s\) labels, where \(k,b,s\ge1\), and
\[
    \begin{gathered}
     f_1,\ldots,f_M\in\mathbb C[t]\text{ are linearly independent},\\
        \deg f_i\le d,\qquad |\operatorname{supp}f_i(X)|\le b .
    \end{gathered}                                                    \tag{1}
\]
It is the formal polynomials that must be independent.
In particular arbitrarily many sparse polynomials of distinct degrees suffice, and so do \(M\) distinct powers with this support bound.
Put \(N=(b+1)d\).
For \(Y=X-\lambda I\), \(\lambda\in\mathbb C\), and every \(m\ge1\), there is a matrix \(C_m\) with entries in \(\mathcal V_G\) such that
\[
                       (I-C_m Y^m)Y^N=0 .                            \tag{2}
\]
In particular the images on affiliated columns stabilize at \(N\).
On the stable image \(Y\) has an inverse, extended by zero on \(\ker Y^N\), given by \(C_{N+1}Y^N\).
This is its Drazin inverse.
Both this inverse and the idempotent onto the stable image along \(\ker Y^N\) have entries in \(\mathcal V_G\).
If \(Y\) is normal these are the Moore–Penrose inverse and the orthogonal projection onto the closure of its image.

All positive powers of \(X\) are supported in a fixed union of finitely many right cosets of finitely generated abelian subgroups.
Within each such coset the required labels can be taken from a box of radius \(O(1+n)\) in subgroup coordinates for \(X^n\).
In particular the support sizes grow at most polynomially.
The subgroups, coset representatives and box constants can depend on the input.

If \(A\) is a rectangular complex group-ring matrix of width \(k\) and \(X=A^*A\) satisfies (1), then
\[
         \pi_{\ker A},\quad A^\dagger
                  \ \text{have entries in }\mathcal V_G,\qquad
         \mathrm t\,\mathbf1_{(0,t]}(|A|)\le C t^\alpha
                    \quad (0<t\le1)                                  \tag{3}
\]
for some \(C<\infty\), \(\alpha>0\).
Here \(A^\dagger\) is the relative inverse.
For integral \(A\) with total absolute coefficient sum at most \(L_0\), \(C,\alpha\) can be taken uniformly in terms of \(k,b,s,d,L_0\).
There is no bound required on the coefficients in the witnessing polynomials.
In particular the omitted-zero logarithm satisfies
\[
                           \mathcal P_G(A)\ge-C/\alpha.               \tag{4}
\]
An injective square \(X\) satisfying (1) directly also has the estimate in (3) for its own positive singular law, with the analogous uniformity and (4).

For a finitely generated \(G\), a sufficient condition for the unrestricted equation of A0003 to imply \(u\in D\) on a given solution is that the compatible square system \(Lx=\beta,\ yL=\gamma,\ u=\gamma x=y\beta\) obtained from it in [C2031 (3)](Yin_C_A2031_v1.md#the-value-of-the-two-dimensions) satisfy (1) for \(X=L^*L\), in its own size.
In fact
\[
                               u=\gamma L^\dagger\beta
                                     \ \in\mathcal V_G.              \tag{5}
\]
This is a restriction on the relation system.
It does not settle complete deletion or force integer rank of a rational projection.

## Argument

### How many tests suffice

The following deliberately large bound uses only pigeonhole choices.
Set
\[
 \begin{split}
   F_0&=b^b,\qquad C_0=(F_0+1)^{b F_0}\,
           2^{\,\left(b(s+1)^2 F_0^2\right)^2},\\
   M_{-1}&=1,\qquad M_a=C_0(b+1)^{b^2+1}
                    \max\{M_{a-1},bk^2+1\}\quad(0\le a\le b),\\
                      M&=M_b .
 \end{split}                                                          \tag{6}
\]
Write \(f_j(X)=\sum_{i=1}^b g_{i,j} M_{i,j}\) for scalar labels \(g_{i,j}\in G\) and numerical matrices \(M_{i,j}\), padding by zeros with identity label if needed.
Fix \(\lambda\) and regard the same expressions as evaluations of \(f_j(t+\lambda)\) at \(Y\).
Translation of the variable preserves independence and degree.

Use the action on a finite family from [C2034 (6)](Yin_C_A2034_v1.md#intertwiners-indexed-by-a-group-action).
Thus on a left \(G\)-set \(\Omega\) let \(B=(B_p)\) have finite support \(F\) with group-ring matrix entries of size \(k\), and suppose
\[
             X_\Omega B=B X,\qquad (Z_\Omega B)_p
                     =\sum_g g Z_g B_{g^{-1}p}\quad
                    \left(Z=\sum_g gZ_g\right).
\]
Since this action respects products and commutes with right multiplication, \((f_j(X))_\Omega B=B f_j(X)\).

Start with a singleton and \(B=I\).
At a step with a subset \(J\) of the indices and a row \(p\), call a position \(i\) available if \(g_{i,j}^{-1}p\in F\) for some \(j\in J\).
With at most \(a\) available positions take \(|J|\ge M_a\).
The step below replaces this call by finitely many calls with at most \(a-1\) available positions, each with at least \(M_{a-1}\) indices.
There is no further call when \(a=0\).
At depth \(l\) the family has at most \(b^l\) rows and each matrix uses at most \(b^l\) labels, since the new rows are sums of at most \(b\) single translates of the old rows after numerical multiplication.
Thus both counts are at most \(F_0\) at every call.
A zero target row needs no step.
Along the argument the shift \(\lambda\) is kept fixed.

### Extracting a finite sublist

Choose a sublist on which for each \(r\in F\) and \(i\) the value \(g_{i,j}^{-1}r\) is either the same member \(q(i,r)\) of \(F\) or always outside \(F\).
This uses at most \((F_0+1)^{bF_0}\) colors.
Denote by \(I_r\) the positions of the first kind.
Also make constant the truth of every equality
\[
                           xg_{i,j}t=yg_{l,j}u                       \tag{7}
\]
where \(x,y\) are in \(\{1\}\cup\operatorname{supp}X\) and \(t,u\) in the union of the supports of \(B_r,B_r X\) for \(r\in F\).
There are at most \(b(s+1)^2 F_0^2\) expressions on each side.
Both selections leave at least \(|J|/C_0\) indices.

For any current sublist \(K\) let \(A_i(K)\) be generated by \(g_{i,j}g_{i,h}^{-1}\) for \(j,h\in K\).
Whenever a pair of these groups fails to commute elementwise but commutes after restriction to a sublist of size at least \(|K|/(b+1)\), make that restriction.
Include the pair of a group with itself.
A positive commutation test persists through every later restriction, so there are at most \(b^2\) steps.
Write \(J'\) for the final sublist.
It has at least \((b+1)\max\{M_{a-1},bk^2+1\}\) indices.

Fix \(j_0\in J'\) and \(c_i=(g_{i,j}g_{i,j_0}^{-1})_{j\in J'}\).
On \(\Omega\times G^{J'}\), with simultaneous conjugation in the added coordinate, form for each \(j\in J'\)
\[
       D^{(j)}_{r,c}=\sum_{\substack{i\in I_r\\c_i=c}}
                            g_{i,j} M_{i,j} B_{q(i,r)}
                 \quad(r\in F),
              \qquad D^{(j)}_{r,c}=0\quad(r\notin F).
\]
Summing in \(c\) gives \(B_r f_j(X)\).
These families satisfy the same intertwining identity as \(B\).
Indeed in \(X_\Omega(B f_j(X))=(B f_j(X))X\) all terms of the same label have the same added coordinate.
For two such terms take (7) at each index and multiply on the right by the inverse of the matching labels at \(j_0\).
This gives \(x c_i x^{-1}=y c_l y^{-1}\), using the identity for the outside label on the right side, as in [C2034 (9)–(10)](Yin_C_A2034_v1.md#an-additional-coordinate).
The argument uses only the evaluated polynomial matrices and their intertwining.

At \(p\) put \(L=\langle A_i(J'):i\in I_p\rangle\).
Retain exactly those \(i\in I_p\) for which \(A_i(J')\) commutes elementwise with all \(A_l(J')\) for \(l\in I_p\), including itself.
Their groups generate a finitely generated abelian subgroup \(H\le Z(L)\).
We keep this centrality through the recursion, as in [C2035 (11)](Yin_C_A2035_v1.md#keeping-the-directions-inside-the-previous-subgroup).

For a nonretained \(i\) choose a violating \(l\in I_p\).
For any fixed tuple \(c\), the fiber \(g_{l,j}^{-1} c_i g_{l,j}=c\) in \(J'\) has size less than \(|J'|/(b+1)\).
Otherwise all differences for \(l\) on this fiber commute with every coordinate of \(c_i\), hence with the differences for \(i\) on the fiber, contrary to the stopping rule.
Discard the at most \(b\) fibers for which \(c\) is among the \(c_h\).
This leaves at least \(M_{a-1}\) indices.
For **each** child row \(D^{(j)}_{p,c_i}\) we can use this remaining list, independently of the index \(j\) defining the family.
Then \(l\) is unavailable, since all its preimages of \((p,c_i)\) have second component outside the support of the new family.
Every position still available belongs to \(I_p\), by projection to the old coordinate.
Thus the number of available positions decreases and the subgroup generated from these positions at any child step lies in \(L\).
Coincident \(c_i\) have identical commutation tests, so whole entries of the new family are either retained or passed to children.

### The equation at each step

Modulo the sum \(U_j\) of the nonretained entries of \(D^{(j)}\) at \(p\), we have
\[
       B_p f_j(X)-U_j
                 =\sum_{i\text{ retained}}
          (g_{i,j}g_{i,j_0}^{-1})\,g_{i,j_0}M_{i,j}B_{q(i,p)} .
\]
Expanding the numerical matrices in \(k^2\) ordinary matrix units gives at most \(bk^2\) fixed matrices with left coefficients in \(\mathbb CH\).
Because \(H\) is torsion-free abelian, there is a nontrivial relation on these coefficient rows over its fraction field, using at most \(bk^2+1\) indices.
Clear its denominators to get coefficients \(a_j\in\mathbb CH\), not all zero.
Even when no positions are retained one can use one row with coefficient one.
Independence of the formal polynomials over \(\mathbb C\) persists over the fraction field by a nonzero scalar minor, so
\[
 \begin{split}
        \sum_{\ell=r}^u h_\ell t^\ell
           &=\sum_j a_j f_j(t+\lambda),\qquad h_r,h_u\ne0,\quad
                                    0\le r\le u\le d,\\
        \sum_{\ell=r}^u h_\ell B_p Y^\ell&=\sum_j a_j U_j .
 \end{split}                                                         \tag{8}
\]
Every coefficient on the left acts by left multiplication, regardless of commutation with \(B_p\) or \(Y\).
At a leaf the right side is zero.
We use (8) from the leaves upwards.

We prove at a call with parameter \(a\), for each \(m\ge1\),
\[
          B_p=C_m Y^m+E_m,\quad E_m Y^{(a+1)d}=0,\qquad
                                  C_m\in M_k(\mathcal V_L).           \tag{9}
\]
The space \(\mathcal V_L\) is closed under left multiplication by \(\operatorname{Frac}\mathbb CH\).
Indeed \(H\) together with any abelian subgroup of \(L\) generates an abelian subgroup, and only finitely many labels of any fraction are needed.
It is also closed under right multiplication by group-ring elements.
By the child bound and induction, the right side of (8) has the form in (9) with vanishing exponent \(ad\), since each child subgroup lies inside \(L\).
For \(a=0\) the right side is zero.

Put \(W=B_pY^r\) and multiply (8) by \(h_r^{-1}\) on the left.
This gives
\[
                W=Z+\sum_{j=1}^{u-r} c_j W Y^j,\qquad
                          c_j=-h_r^{-1}h_{r+j}.
\]
Here \(Z=h_r^{-1}\sum_j a_j U_j\) has the child form for every requested power.
Substitute the equation repeatedly, to depth \(m+r\).
Any remaining term involving \(W\) has right exponent at least \(m+r\).
For terms involving \(Z\) use the child form at \(m+r\).
This writes \(W=C_m Y^{m+r}+E'\) with \(E'Y^{ad}=0\), since all terms on the right involve only further powers of \(Y\) on that side.
Hence \((B_p-C_m Y^m)Y^{r+ad}=0\).
This proves (9), including the case \(r=u\).
At the initial row it gives (2).

### Images and inverses

Write \(F_j=\operatorname{im}Y^j\) for the right modules of affiliated columns.
Equation (2) for \(m=1\) makes \(Y\) injective on \(F_N\).
Thus \(F_{N+1}=F_N\) since the two modules are nested and have the same finite dimension by polar decomposition.
All subsequent images equal \(F_N\).
The column module is the direct sum \(F_N\oplus\ker Y^N\).
Indeed \(Y\) is bijective on \(F_N\), so any vector has the same \(Y^N\)-image as some vector in \(F_N\), and their difference belongs to the kernel.
On this decomposition \(C_N Y^N\) equals the identity on the first summand by (2) and zero on the second.
Similarly \(C_{N+1}Y^N\) is zero on the kernel and is the inverse of \(Y\) on \(F_N\), by applying (2) to preimages under \(Y\) in \(F_N\).
Their entries are in \(\mathcal V_G\) by the right group-ring multiplications.
For normal \(Y\) the two modules are orthogonal with the usual initial and kernel projections by spectral calculus.
For an injective \(X\) take \(\lambda=0\), so \(C_1=X^{-1}\).

Apply this to \(X=A^*A,\ \lambda=0\).
Its kernel is the kernel of \(A\), and \(A^\dagger=X^\dagger A^*\) by polar decomposition.
This proves the membership assertions of (3).
For (5), \(L L^\dagger\beta=\beta\) and \(\gamma=yL\) give the identity directly.
The group-ring multipliers preserve \(\mathcal V_G\) by conjugating the abelian subgroups on left translation.
The [original commutator test](Yin_C_A0137_v1.md#single-vector-vanishing-and-equation-1) supplies the compatibility via C2031.

### Where the powers are supported

Take \(\lambda=0\) in (8) and use the highest nonzero coefficient instead.
For each step write \(v_n=B_p X^n\).
We prove that its support is covered by finitely many sets
\[
          \{h s:h\in K,\ \|h\|_K\le C(1+n)\},                       \tag{10}
\]
where \(K\le L\) is finitely generated abelian, \(\|h\|_K\) is the maximum absolute exponent in a chosen free basis, and \(s\in G\) is fixed in each set.
In (10) the letter \(s\) denotes a coset representative.
The induction supplies such a cover for every \(U_j X^n\), with groups in \(L\).
Enlarge each subgroup \(K\) in these covers by \(H\), still abelian by centrality.
The intrinsic coordinates of the old elements still grow at most linearly, since the maps between free abelian groups are given by fixed integer matrices.
Include the finitely many labels of \(v_0,\ldots,v_{u-1}\) in such covers, now with subgroup \(H\).

Right multiply (8) by \(X^n\) and solve for \(h_u v_{n+u}\) in terms of earlier \(v_{n+\ell}\) and the \(U_j X^n\).
Unrolling, with denominators cleared, shows that \(h_u^{n+1} v_n\) satisfies (10) with all \(K\) containing \(H\).
Indeed each step decreases the index by at least one, or stops on an input from a child or the initial list.
The left multipliers are products of at most \(n+1\) fixed group polynomials in \(\mathbb CH\), including the spare powers of \(h_u\) when a branch stops early.
Their supports have \(H\)-coordinates \(O(1+n)\).
This reasoning includes \(u=0\), when there are no earlier terms.

We give details on division since the groups \(K\) can be different.
On any right coset of \(H\) the output labels of \(h_u^{n+1}v_n\) have pairwise quotients lying in an \(H\)-box of radius \(O(1+n)\), uniformly over these cosets.
Within a single set in (10) this follows by restriction from \(K\) to \(H\).
For a pair of the fixed cosets \(K_i s_i,K_j s_j\) with an output in the same \(H\)-coset, their intersection is nonempty since both \(K_i,K_j\) contain \(H\).
Fix a point \(t\) of this intersection, independent of \(n\).
An output in the common \(H\)-coset belongs to both fixed cosets, so after right translation by \(t^{-1}\) it lies in \(K_i\cap K_j\).
Its bound in the original coordinates gives a linear bound in this intersection.
Indeed a subgroup of a finitely generated free abelian group is free of finite rank, and the inclusion in basis coordinates has a rational left inverse on its image by a nonzero minor.
Applying the same argument to the quotient of the two translated labels in \(H\) proves the stated uniform bound, since there are finitely many pairs.

Multiplication by \(h_u^{n+1}\) on each \(H\)-coset is injective.
On a nonzero output coset choose one output label as origin there.
In its \(H\)-coordinates each output entry is now a Laurent polynomial with degrees between \(-C'(1+n)\) and \(C'(1+n)\) in every variable.
The divisor \(h_u^{n+1}\) has the same kind of bound.
For a nonzero product, the extreme degrees add in each variable over the domain in the remaining variables.
Thus the quotient, already a Laurent polynomial by definition of \(v_n\), has the same type of bound.
Since the chosen origin lies in a box (10), this proves (10) for \(v_n\) with enlarged constants.
The initial call proves the assertion for \(X^n\), by counting points in the finitely many boxes.

### Uniform bounds on the abelian fractions

We first verify the uniformity of the algebraic data when \(X\) is integral of bounded total coefficient sum and \(\lambda=0\).
The degrees in (1) are at most \(d\).
We may take the \(f_j\) integral with bounded coefficient sizes.
In fact keeping the support of each evaluation inside its original support imposes homogeneous integer linear equations on the \(d+1\) coefficients.
Use the coefficients of \(I,X,\ldots,X^d\), whose absolute values and number of possible labels are bounded by the data, by expansion of the products.
Thus the systems have rational bases with uniformly bounded denominators and numerators, by ordinary minors.
One can select one vector in each basis with the chosen vectors independent together.
A nonzero minor for the original choices is multilinear in the respective vectors, so some choice from the bases gives a nonzero minor.
Clearing the denominators preserves independence and can only reduce the original supports.

All subsequent numerical matrices and the coefficients of the lifted families now have uniformly bounded total sums since they are obtained by boundedly many finite products and additions.
The denominators for the relations in (8) can be avoided by using minors directly.
For a coefficient array of rank \(w\) over the fraction field, take \(w\) independent rows and \(w\) columns giving a nonzero minor, together with one further row.
Use the alternating signed \(w\)-row minors on these columns for the relation, which holds on the other columns by the rank.
At rank zero take one unit coefficient.
These minors lie in \(\mathbb ZH\) with bounded coefficient sums by the determinant expansion.
In (9) for \(m\le N+1\) at the root, all recursion depths and requested exponents are bounded in terms of (6) and \(d\), since each child request adds at most \(d\).
The construction uses only finite branching of bounded size and the central scalar divisors in (8).
Consequently the required entries are sums of a bounded number of terms
\[
                    a^{-1}b_0,\qquad
                  0\ne a\in\mathbb ZH',\quad b_0\in\mathbb ZG,        \tag{11}
\]
with both total coefficient sums bounded and \(H'\) finitely generated abelian.
Indeed multiply denominators along any branch, since each earlier denominator commutes with the later subgroup coefficients.
All further group-ring factors on the right can be absorbed in \(b_0\).
For \(X=A^*A\) the coefficient sum is at most \(L_0^2\), and the additional \(A^*\) in \(A^\dagger\) costs at most \(L_0\).
If \(A\) has arbitrarily many rows, at most \(L_0\) are nonzero and the others give zero columns of the relative inverse.
For complex data the same argument gives a finite list of complex fractions for the given matrix, with bounds depending on that list.

Here is an elementary estimate for one denominator, independent of the subgroup coordinates of its labels.
For a Laurent polynomial \(f\) with at most \(l\) distinct monomials on a finite-dimensional torus, at least one coefficient of modulus at least one, Haar probability satisfies
\[
           \mu\{|f|\le t\}\le C_l t^{\alpha_l}\quad(t>0),
                    \qquad\alpha_l=1/(2^l-1).
\]
For \(l=1\) take \(C_1=1\).
Otherwise put \(E=\{|f|\le t\}\), \(v=\mu(E)>0\), treating a single term separately.
Choose a character \(\chi\) at a coefficient of modulus at least one and a different occupied character \(\psi\).
The probability of \(|\chi(h)-\psi(h)|<v/2\) is at most \(v/2\) since their quotient has uniform circle law, by a nonzero exponent and one-coordinate integration.
The chord formula gives this estimate directly.
The mean overlap of \(E\) with \(h^{-1}E\) is \(v^2\) by Fubini.
The excluded \(h\) cost at most \(v^2/2\).
Thus for some other \(h\) the overlap is at least \(v^2/2\).
On it \(f(hx)-\psi(h)f(x)\) has modulus at most \(2t\).
It has lost the \(\psi\) term and retains a coefficient of modulus at least \(v/2\).
Induction gives \(v^2/2\le C_{l-1}(4t/v)^{\alpha_{l-1}}\), proving the estimate.
This proof gives positive constants for complex coefficients as well after rescaling.

Fourier transformation and right cosets give the same estimate at zero for \(|a|\) in (11).
Cut each \(a^{-1}\) to \(|a|\ge t\).
For bounded data the resulting matrix of fractions has norm at most \(C'/t\), and its difference from the original has rank at most \(C'' t^\alpha\) for \(0<t\le1\), by subadditivity over the finitely many terms and matrix entries.
Thus the singular space strictly above \(C'/t\) has trace at most \(C'' t^\alpha\), since it meets the kernel of that difference trivially.
One can use bounded spectral intervals first and pass to the increasing limit.
Polar decomposition identifies the positive singular values of a relative inverse with the reciprocals of those of the original matrix, with the same summed trace.
This proves (3), adjusting constants and taking a factor of two to include the endpoint, and the same proof applies to an actual inverse of \(X\).
Integrating the low mass against \(dt/t\) from zero to one gives (4).

The uniformity obtained here depends on the degree bound.
The argument gives neither a general sign for (4) nor a reason for every original template to satisfy (1).

## Current assessment

[Selected decision](#decision-reviewed-finite-polynomial-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:29 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite polynomial criterion, rational inverse and projection formulas (1)–(5), uniform power tail and determinant bound, and the original commutator consequence. |
| argument | [Argument](#argument) | Finite choice of the sublists, action on the lifted rows, the recurrence modulo powers, the coefficient estimates and the proof of all applications. |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | The finite-support intertwining identity and separation by a new coordinate, redone for polynomials and a finite list. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Use of the central subgroup of retained directions inside each previous subgroup, adapted here to a finite test. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Passage from a rank two boundary to a compatible square system (3). |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Interpretation of the original equation and the rationality conclusion via affiliated systems. |

### Decision reviewed-finite-polynomial-test

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:36 |
| status | proved |
| reason | I accept the finite criterion and all quantitative and rationality consequences after R2004. The uniform bound includes a degree cutoff. The existence of such polynomial tests is an additional condition on the original matrices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite polynomial criterion, rational inverse and projection formulas (1)–(5), uniform power tail and determinant bound, and the original commutator consequence. |
| argument | [Argument](#argument) | Finite choice of the sublists, action on the lifted rows, the recurrence modulo powers, the coefficient estimates and the proof of all applications. |
| dependency | [C2034](Yin_C_A2034_v1.md#decision-reviewed-unrestricted-gaps) | The finite-support intertwining identity and separation by a new coordinate, redone for polynomials and a finite list. |
| dependency | [C2035](Yin_C_A2035_v1.md#decision-reviewed-support-dichotomy) | Use of the central subgroup of retained directions inside each previous subgroup, adapted here to a finite test. |
| dependency | [C2031](Yin_C_A2031_v1.md#decision-reviewed-adjoint-lines) | Passage from a rank two boundary to a compatible square system (3). |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Interpretation of the original equation and the rationality conclusion via affiliated systems. |
| review | [R2004](../audits/reviews/Yin_R_A2004_v1.md#finding) | Independent verification of the full statement and argument, all direct dependencies and the scope of uniformity. |
