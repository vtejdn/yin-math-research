---
author: Yin
---

# Spectral growth on the exact domain of an affine rational realization

<a id="statement"></a>
## Finite tests and a uniform bound on the eigenvalue tails

Let \(D,C,B,Q\) be affine in \(g\ge1\) selfadjoint letters, with complex coefficients and compatible sizes, and put
\[
           R=D-CQ^{-1}B,\qquad
           Q(X)=A_0\otimes I+\sum_{j=1}^g A_j\otimes X_j .
\]
The output order is \(m\ge1\) and the denominator order is \(h\ge1\).
The exact domain consists of all finite Hermitian tuples \(X\) with \(Q(X)\) invertible.
Assume it is nonempty.
Fix any size \(p\) admitting such a tuple and put
\[
     b=p((hp)^2+1),\qquad K=1+g^2h^2 b,\qquad
           d_0=K(g+1)(m+h).
\]
A missing denominator can be represented by \(Q=1,\ B=C=0\).
The [injective free denominator hypothesis](Yin_C_F0418_v6.md#generic) of [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) suffices for existence of \(p\).
The conclusions here are deterministic and apply to the given realization.

Write \(\|X\|=\max_j\|X_j\|\) using operator norms and let \(\rho\) denote spectral radius.
The function
\[
      F(T)=\sup\big(\{1\}\cup
           \{\rho(R(X)):\ X\text{ exact},\ \|X\|<T\}\big),\qquad T>0, \tag{1}
\]
is **unchanged** if the sizes in the supremum are restricted to \(1,\ldots,d_0\).
In particular precisely one of the following holds.

1. Some fixed size at most \(d_0\) admits a bounded sequence of exact tuples with spectral radii tending to infinity.
   One can take a sequence converging to a tuple with singular denominator.
2. There is a least exponent \(\gamma\ge0\) such that at every size and every exact tuple
\[
                       \rho(R(X))\le C(1+\|X\|)^\gamma .              \tag{2}
\]
   It is rational and the bound holds at the least exponent.
   Moreover \(F(T)\) is bounded above and below by positive multiples of \(T^\gamma\) for \(T\ge1\).

The two cases and, in the second case, the exponent can be determined by finite real polynomial tests with the coefficients as parameters.
A universally invertible Hermitian denominator always gives the second case.
When \(\gamma=0\) in that case, the spectra are uniformly bounded on the exact domain.

For the second case there exist \(C_1,C_2>0\) depending only on the realization and the choice of \(p\) such that, for every exact \(X\) of size \(n\) and \(u\ge1\),
\[
 \sum_{a=1}^{mn}\log^+\frac{|\lambda_a(R(X))|}{C_1 u^\gamma}
       \ \le\ C_2 \sum_{j=1}^g\sum_{l=1}^n
                              \log^+\frac{s_l(X_j)}u .                \tag{3}
\]
Count eigenvalues with algebraic multiplicity, singular values with multiplicity and use \(\log^+0=0\).
This extends the [polynomial tail bound](Yin_C_F0588_v1.md#statement) to rational evaluations, with no bound on the norm of the inverse denominator.
No value is assigned on the singular domain.

The two reductions use the same principle.
An eigenvector requires keeping finitely many vectors in the physical space.
For a change of rank \(k\) keep instead the solutions of two linear systems on the changed directions, at a **single** value of the spectral variable.
One can preserve those equations and restore invertibility with only \(O(k)\) physical dimensions.
The compressed tuple may depend on the spectral variable.
An estimate on the circular average of \(\log|f|\) for the original tuple will follow from a pointwise upper bound on a ratio.

<a id="argument"></a>
## A finite list of blocks of inverses

Write an operator on \(\mathbb C^h\otimes\mathbb C^n\) in site blocks of size \(h\) using the site basis in the second factor.
We first construct a fixed list of at most \(h^2\) matrices \(H_v\in M_h(\mathbb C)\) spanning every site block of \(Q(Z)^{-1}\) at every exact tuple \(Z\).
Each \(H_v\) is itself one site block of such an inverse at size at most \(b\), allowing **complex matrices without the Hermitian constraint** for the list.
We use these extra evaluations only in a polynomial nonvanishing argument.
The affine letters there still have precisely the coefficient matrices \(A_j\).

Choose an exact tuple \(Z^0\) of size \(p\).
Put \(J=Q(Z^0)^{-1}\) and use as letters the \(hp\)-square matrices
\[
                    L_{j,ab}=(A_j\otimes E_{ab})J,\qquad 1\le a,b\le p ,
\]
where \(E_{ab}\) are matrix units.
The span of \(J\) times words of length at most \(l\) in these matrices increases with \(l\).
As soon as two successive spans agree, right multiplication by every letter preserves the common span.
Thus length at most \((hp)^2\) suffices by the dimension of the matrix space.

Take any size-\(n\) tuple \(Z\) with invertible denominator.
Repeat it in a direct sum of \(p\) copies, of total size \(np\).
Join the direct sum of \(n\) copies of \(Z^0\) to this new tuple by a straight segment with parameter \(t\), starting at zero.
Near zero the Neumann expansion of the inverse denominator in \(p\)-site blocks has coefficients in the word span just described.
Indeed each off-diagonal or diagonal block of the increment is a linear combination of \(A_j\otimes E_{ab}\), and the starting inverse is block diagonal with block \(J\).
Every linear functional vanishing on the span therefore annihilates each such block on a neighborhood of zero.
By rationality it does so at \(t=1\), where the inverse exists.
Consequently every site block of the original inverse belongs to the span of the \(h\)-square site blocks of the finite word list.

To realize a word of length \(l\), use \(l+1\) copies of \(Z^0\) on the diagonal.
At step \(i\) of the first superdiagonal of copies, for the corresponding letter \(L_{j,ab}\) insert \(-E_{ab}\) in variable \(j\) and zero in the others.
All further blocks are zero.
The upper right block of the inverse denominator is precisely \(J\) times this word by triangular inversion.
The empty word uses \(J\) itself.
The sizes are at most \(b\), so a basis selected from the site blocks gives the asserted list.

<a id="completion"></a>
## Preserving prescribed actions under compression

Let \(X\) be exact and let \(U\subseteq E\subseteq\mathbb C^n\) be subspaces with \(E\ne0\) and \(X_j U\subseteq E\) for every \(j\).
There is a space \(E\oplus F'\) of dimension at most \(K\dim E\) on which there are exact Hermitian tuples \(X'\) satisfying
\[
      X'_j v=X_j v\quad(v\in U),\qquad
      \big\|X'_j-((\pi_E X_j|_E)\oplus0_{F'})\big\|<\eta              \tag{4}
\]
for each prescribed \(\eta>0\).
Here and below identify \(E\) with its isometric copy and write \(\pi_E\) for orthogonal projection.
The dimension can be fixed before choosing \(\eta\).

To prove this, use \(E\oplus F\) with \(F=E^\perp\) in the original tuple.
We may suppose the compression of the tuple to \(F\) has invertible denominator.
Here are the details for attaining this assumption.
All sufficiently large sizes admit exact Hermitian tuples.
Indeed the given exact point excludes a shrunk subspace, since a shrunk subspace tensored with the sites would force a kernel there.
The [fixed-law affine theorem](Yin_C_F0385_v17.md#statement) for auxiliary normalized GUE inputs therefore gives eventual invertibility through all sizes.
The complex upper laws exclude a sign obstruction on each noisy block, and a noiseless full scalar block is invertible.
Adjoin a direct summand of sufficiently large size with invertible denominator, including it in \(F\).
Then both the enlarged full tuple and the new dimension of \(F\) admit invertibility.
The determinant for the \(F\)-compression is a nonzero polynomial in its Hermitian coordinates.
By changing only those coordinates arbitrarily little one can therefore make it nonzero while keeping the full determinant nonzero.
The specified columns on \(U\) and the original compression to \(E\) are unchanged.

Write \(Z_j\) for the resulting \(F\)-compression, \(Y_j=\pi_E X_j|_E\) and \(B_j:F\to E,\ C_j:E\to F\) for the two off-diagonal blocks of the inputs in this splitting.
All \(B_j\) have range in \(E\ominus U\) and all \(C_j\) vanish on \(U\).
Eliminating \(Q(Z)\) from the full denominator gives the invertible Schur complement
\[
           Q(Y)-\sum_{j,l}(A_j\otimes B_j)Q(Z)^{-1}(A_l\otimes C_l)
               = Q(Y)-\sum_{j,l,v} A_j H_v A_l\otimes T_{jlv}.         \tag{5}
\]
To see this write \(Q(Z)^{-1}=\sum_v H_v\otimes Z_v\) using the site block expansion above, and \(T_{jlv}=B_j Z_v C_l\).
Each \(T_{jlv}\) acts on \(E\ominus U\), extended by zero.

Write each \(T_{jlv}\) as a sum of at most \(\dim E\) matrices \(a f\), with \(a\in E\ominus U\) a column and \(f\) a row vanishing on \(U\).
For each term use a separate copy of the witness for \(H_v\), with site indices \(\alpha,\beta\) giving that inverse block.
Use the direct sum of these copies on \(F'\).
The only couplings of this copy with \(E\) are \(a e_\alpha^*\) in the upper block of letter \(j\) and \(e_\beta f\) in the lower block of letter \(l\).
Here \(e_\alpha,e_\beta\) are the coordinate vectors of the copy.
Even for \(j=l\) one may prescribe the two blocks separately at this step.
The diagonal block on \(E\) remains \(Y\).
Eliminating all copies gives exactly (5), since the auxiliary inverse is block diagonal and each copy gives just its chosen term.
Thus the resulting complex tuple has invertible denominator, and
\[
                  \dim F'\le g^2 h^2 b\,\dim E .
\]

In the complex affine space obtained by fixing the columns on \(U\) and the corresponding adjoint rows to be those of \(Y\oplus0\), this tuple proves nonvanishing of the determinant polynomial.
All remaining entries are precisely the unrestricted square matrices on \(U^\perp\) in \(E\oplus F'\).
The Hermitian matrices there are a real form of this complex space, since a real basis of the Hermitian matrices is a complex basis of all matrices.
A nonzero complex polynomial in these basis coordinates cannot vanish on a nonempty open subset of the real coordinates, by successive univariate restriction.
Consequently invertible Hermitian completions exist arbitrarily close to \(Y\oplus0\).
This proves (4).

<a id="growth"></a>
## Reducing the spectral radius to finite dimensions

Given \(R(X)v=\lambda v,\ v\ne0\), define \(w=Q(X)^{-1}B(X)v\).
The two affine equations are
\[
                   Q(X)w=B(X)v,\qquad D(X)v-C(X)w=\lambda v.
\]
Let \(U\) span the \(m+h\) site vectors in the channel components of \(v,w\), and set \(E=U+\sum_j X_j U\).
Use (4) with these subspaces.
Both equations hold on the new space with the same components, since every occurrence of \(X_j\) acts on \(U\).
As \(Q(X')\) is invertible, \(\lambda\) is an eigenvalue of \(R(X')\).
The size is at most \(d_0\) and \(\|X'\|\le\|X\|+\eta\).
Choose \(\eta<T-\|X\|\) when \(\|X\|<T\).
This proves the assertion about (1).

If the supremum is infinite for some finite \(T\), take a sequence at one of the finitely many sizes and pass to a convergent subsequence of the tuples.
The limit must have singular denominator by continuity on the exact domain.
In particular universal invertibility excludes this case.
The existence of a size \(p\) can be used without knowing an upper bound on it in advance, since testing successively for a nonzero determinant polynomial terminates under our hypothesis.
For [finite tests in the parameters](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) take real and imaginary parts of the coefficients as additional real variables.
The remaining assertions about boundedness at finite \(T\) use [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field).
Indeed the norm ball of Hermitian inputs is given by the two strict matrix inequalities per letter, expressible by principal minors, and the eigenvalue test by the two equations with \(v\ne0\) and a nonzero denominator determinant.
Thus the assertion that (1) is finite for every \(T>0\) is a first-order assertion, using the size bound.
Its finite-valued graph in this case is semialgebraic, by the upper bound and least upper bound tests.

Here are elementary details of the exponent calculation.
On this graph at least one of the nonzero polynomials in a quantifier-free description must vanish at every point.
Otherwise all signs persist in a neighborhood, impossible for a graph.
Discard identically zero polynomials.
In a vanishing polynomial in \(T,F(T)\), after collecting monomials, the largest term in modulus is at most the number of other terms times the second largest.
Thus two distinct terms are comparable by fixed factors.
At large \(T\) their powers of \(F(T)\) must differ, since distinct powers of \(T\) alone cannot stay comparable.
Comparing these two terms puts \(F(T)\) between positive multiples of \(T^\gamma\) for one of a finite list of rational numbers.
Negative exponents are excluded eventually by \(F\ge1\).
For each possible pair the set of \(T\)'s meeting its bounds is semialgebraic, clearing rational powers with \(T>0\).
A semialgebraic subset of the real line is eventually empty or contains an entire final interval, by the finitely many roots in a polynomial sign description.
Thus one exponent works on a final interval and is unique.
Monotonicity and finiteness of \(F\) extend the comparison to all \(T\ge1\).
Substitution of \(T=1+\|X\|\) gives (2), and any bound (2) also bounds (1) by \(\max(1,C(1+T)^\gamma)\).
This proves minimality and gives finite tests, taking coefficient equalities and signs into account when some monomials vanish.

<a id="ratio"></a>
## Preserving one ratio for a change of small rank

Work in case 2.
For an exact tuple \(Y\) put
\[
        L_z(Y)=\begin{pmatrix} I-zD(Y)&-zC(Y)\\ B(Y)&Q(Y)\end{pmatrix},
      \qquad f_Y(z)=\det(I-zR(Y))=\frac{\det L_z(Y)}{\det Q(Y)} .
\]
Indeed subtracting the second block row multiplied on the left by \(-zC(Y)Q(Y)^{-1}\) from the first leaves top row
\[
           \big(I-zD(Y)+zC(Y)Q(Y)^{-1}B(Y),\,0\big)
                                   =\big(I-zR(Y),\,0\big).
\]
Thus at an exact tuple \(Y\), the inverse of \(L_z(Y)\) exists if and only if \(f_Y(z)\ne0\).
Let \(X,Y\) be exact of the same size, with \(X_j-Y_j=\Delta_j\) supported on a common site subspace \(H\) of dimension \(k\ge1\).
Thus \(\Delta_j=\pi_H^*\Delta_{j,H}\pi_H\).
Fix a single \(z\) with \(f_Y(z)\ne0\).
Use \(U\) spanned by \(H\) and all the site components of columns in
\[
       L_z(Y)^{-1}(\mathbb C^{m+h}\otimes H),
                \qquad Q(Y)^{-1}(\mathbb C^h\otimes H).
\]
Using bases in the two source spaces gives
\[
        \dim U\le (1+(m+h)^2+h^2) k,\qquad
                  E=U+\sum_j Y_j U.
\]
Use (4) on \(Y\).
Write \(Y'\) for the resulting exact tuple of size at most \(c_* k\), with \(c_*=K(g+1)(1+(m+h)^2+h^2)\).
Set \(X'=Y'+\Delta\), extending each \(\Delta_j\) by zero outside \(H\) in the new space.
In particular
\[
               \big\|X'_j-((\pi_E X_j|_E)\oplus0)\big\|<\eta.          \tag{6}
\]
When \(f_{Y'}(z)\ne0\), exactness and the same Schur identity give invertibility of \(Q(Y')\) and \(L_z(Y')\).
For a source in either of the displayed spaces before applying its inverse, the original solution has all its components in \(U\).
The actions on \(U\) are preserved, so applying the new pencil to that solution gives exactly the original source embedded in the new space.
By uniqueness the original solution in the new space equals the image of the embedded source by the new inverse.

For either affine pencil \(A=L_z\) or \(Q\), with order \(a\), write \(P_H=I_a\otimes\pi_H\).
The increment is \(P_H^* J_H P_H\) with the same \(J_H\) in the two spaces.
Hence
\[
        \frac{\det A(X)}{\det A(Y)}
              =\det(I+J_H P_H A(Y)^{-1}P_H^*)
              =\frac{\det A(X')}{\det A(Y')}.                         \tag{7}
\]
The first equality follows from \(\det(I+UV)=\det(I+VU)\), obtained by eliminating either identity diagonal block in a matrix with off-diagonal blocks \(U,-V\).
The second uses just the preserved solutions, and applies also when \(\det L_z(X)=0\).
For \(Q\) it gives exactness of \(X'\).
Hence the Schur identity for \(X'\) applies as well, even at a zero of its characteristic determinant.
Dividing (7) for \(L_z\) by (7) for \(Q\) gives
\[
                         \frac{f_X(z)}{f_Y(z)}
                              =\frac{f_{X'}(z)}{f_{Y'}(z)}.             \tag{8}
\]
We will always ensure \(f_{Y'}(z)\ne0\) by a spectral bound before using (7).

<a id="iteration"></a>
## Summing over the sizes of the input eigenvalues

Increase \(C\) in (2) to be at least one, and choose \(A=2C\,3^\gamma\).
For \(u\ge1\) set
\[
 \begin{split}
   M_X(u)&=\sum_a\log^+\frac{|\lambda_a(R(X))|}{A u^\gamma},\\
   H_X(u)&=\sum_{j,l}\log^+\frac{2s_l(X_j)}u,\qquad
   k_X(u)=\sum_j\#\{l:s_l(X_j)>u\}.
 \end{split}
\]
We prove \(M_X(u)\le C_3 H_X(u)\) by induction on the least nonnegative integer \(d\) such that \(\|X\|\le (3/2)^d u\), simultaneously for all sizes and \(u\ge1\).
The constant \(C_3\) will be fixed independently of \(d\).
If \(d=0\) the left side vanishes.

For \(d>0\), erase the eigenvalues of each Hermitian input of modulus greater than \(u\), setting them to zero in its spectral decomposition.
On the straight segment from this tuple to \(X\) choose an exact tuple \(Y\) with \(\|Y\|<5u/4\).
This is possible since the determinant on the segment is a polynomial nonzero at \(X\).
The increments are supported on the sum \(H\) of the deleted subspaces with \(1\le k=\dim H\le k_X(u)\).
On the circle \(|z|=(A u^\gamma)^{-1}\), both \(Y\) and every \(Y'\) obtained as above with \(0<\eta<u/4\) have spectral radii of their outputs at most \(A u^\gamma/2\), by their input norm bounds and (2).
Thus \(f_Y(z)\) and \(f_{Y'}(z)\) are nonzero.
Since \(Y\) and \(Y'\) are exact, the two pencils \(L_z(Y)\) and \(L_z(Y')\) are invertible, precisely the conditions used for (7)–(8).
Apply (8) separately at each \(z\) on this circle.

For the compressed tuple at the given \(z\), with physical dimension \(n'\le c_*k\),
\[
 \begin{split}
     \log|f_{Y'}(z)| &\ge -mn'\log 2,\\
     \log|f_{X'}(z)| &\le mn'\log(1+2^\gamma)+M_{X'}(2u).
 \end{split}
\]
The second inequality uses \(1+2^\gamma x\le(1+2^\gamma)\max(1,x)\) on each eigenvalue with \(x=|\lambda|/(A(2u)^\gamma)\).
By (6),
\[
       \|X'\|\le (3/2)^d u+\eta\le (3/2)^{d-1}(2u).
\]
Thus the induction hypothesis applies to \(M_{X'}(2u)\).
The singular values of a compression, padded by zeros, do not exceed the corresponding singular values of the original matrix.
This follows by compressing a best approximation of rank less than the index in question.
Adding an error of norm less than \(\eta\) raises each bound by at most \(\eta\).
In particular
\[
                H_{X'}(2u)\le H_X(2u)+g n'\eta/u
\]
since \(v\mapsto\log^+(v/u)\) on the nonnegative axis is \(1/u\)-Lipschitz.
Let \(\eta\downarrow0\) in these upper bounds, with the original \(X,Y,z\) fixed.
No limit of the compressed tuples is needed.
We obtain
\[
       \log|f_X(z)|-\log|f_Y(z)|
               \le C_4 k_X(u)+ C_3 H_X(2u),\qquad
       C_4=m c_*\log\big(2(1+2^\gamma)\big).
\]
This bound is pointwise and independent of the choices of spaces.

The [circular logarithmic average](Yin_C_F0588_v1.md#interpolation) of \(\log|f_X|\) on this circle equals \(M_X(u)\), including roots on the circle, and that of \(\log|f_Y|\) is zero.
Indeed the mean of each \(\log|1-z\lambda|\) is the positive part of \(\log(|z|\,|\lambda|)\) for nonzero \(\lambda\), with the zero eigenvalue contributing zero.
Consequently
\[
               M_X(u)\le C_4 k_X(u)+C_3 H_X(2u).
\]
Every input singular value strictly greater than \(u\) contributes \(\log 2\) to \(H_X(u)-H_X(2u)\).
All other contributions are nonnegative.
Taking \(C_3\ge C_4/\log2\) proves the induction.
Finally use \(2u\) for \(u\) to obtain (3) with \(C_1=2^\gamma A,\ C_2=C_3\).

## Current assessment

[Selected decision](#decision-domain-reviewed)

## Assessment history

### Decision domain-revised

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:21 |
| status | open |
| reason | This version corrects the sign in the pencil defining the determinant ratio. The Schur identity and both inverse conditions are given explicitly. The complete proof including the iteration awaits independent re-review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact-domain estimates](#statement) | All affine realizations with a nonempty finite exact domain, the finite bound on the test sizes, dichotomy, least exponent and eigenvalue tail estimate. |
| argument | [Inverse blocks](#argument) | Whole proof, starting with the finite span and bounded witness construction. |
| support | [Completion](#completion) | Specified actions, arbitrary norm tolerance, Hermitian completion and dimension bound. |
| support | [Spectral growth](#growth) | Eigenvector compression, nonattainment, poles on bounded sets, finite tests and least exponent. |
| support | [Ratio](#ratio) | Two resolvent systems at one point, and equality of the compressed determinant ratios. |
| support | [Iteration](#iteration) | Pointwise compression, integral comparison and summation without loss at the endpoint. |
| dependency | [injective free denominator hypothesis](Yin_C_F0418_v6.md#generic) | Existence of some exact size under the free hypothesis. |
| support | [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope for denominators and exact rational evaluations. |
| support | [polynomial tail bound](Yin_C_F0588_v1.md#statement) | Existing polynomial estimate for comparison only. |
| dependency | [fixed-law affine theorem](Yin_C_F0385_v17.md#statement) | Existence of exact tuples in every sufficiently large size from the absence of a shrunk subspace. |
| dependency | [finite tests in the parameters](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Treatment of coefficient parameters in sign tests. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order formulas over the reals with fixed parameters and their semialgebraic sets. |
| dependency | [circular logarithmic average](Yin_C_F0588_v1.md#interpolation) | Angular identity including a root on the circle. |

### Decision domain-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:30 |
| status | proved |
| reason | The corrected affine pencil has Schur complement I minus z times the stated rational output. Independent re-review verifies invertibility on the comparison circle, exact preservation of both systems and the endpoint bound by induction, resolving the prior objection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact-domain estimates](#statement) | All affine realizations with a nonempty finite exact domain, the finite bound on the test sizes, dichotomy, least exponent and eigenvalue tail estimate. |
| argument | [Inverse blocks](#argument) | Whole proof, starting with the finite span and bounded witness construction. |
| support | [Completion](#completion) | Specified actions, arbitrary norm tolerance, Hermitian completion and dimension bound. |
| support | [Spectral growth](#growth) | Eigenvector compression, nonattainment, poles on bounded sets, finite tests and least exponent. |
| support | [Ratio](#ratio) | Two resolvent systems at one point, and equality of the compressed determinant ratios. |
| support | [Iteration](#iteration) | Pointwise compression, integral comparison and summation without loss at the endpoint. |
| dependency | [injective free denominator hypothesis](Yin_C_F0418_v6.md#generic) | Existence of some exact size under the free hypothesis. |
| support | [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope for denominators and exact rational evaluations. |
| support | [polynomial tail bound](Yin_C_F0588_v1.md#statement) | Existing polynomial estimate for comparison only. |
| dependency | [fixed-law affine theorem](Yin_C_F0385_v17.md#statement) | Existence of exact tuples in every sufficiently large size from the absence of a shrunk subspace. |
| dependency | [finite tests in the parameters](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Treatment of coefficient parameters in sign tests. |
| dependency | [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order formulas over the reals with fixed parameters and their semialgebraic sets. |
| dependency | [circular logarithmic average](Yin_C_F0588_v1.md#interpolation) | Angular identity including a root on the circle. |
| review | [Independent re-review](../audits/reviews/Yin_R_F0594_v2.md#finding) | Re-review of the finite spectral test and rational tail comparison with the corrected Schur identity. |
