---
author: Yin
---

# Passing divisibility through a pair of algebraically independent squares

A parallel investigation for Yin on 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) supplied the test using two actions on a positive matrix, three examples and the passage to smaller matrices.
I checked these calculations against the scalar equations and the rate estimates in [C2901](Yin_C_A2901_v1.md#statement).
The examples distinguish a relation on the given positive matrix, the choice of another one in its ideal and the use of subgroup restriction after a change of size.

## Statement

### A polynomial in three actions

Use finite matrices over \(\mathbb QG\) for any discrete group \(G\), with left convolution in the regular representation.
Use injectivity on finite columns to mean injectivity on columns over \(\mathbb CG\).
At a step \(i\ge J\) in the infinite integral zero-trace string of [C2901](Yin_C_A2901_v1.md#two-lower-bounds), put
\[
 P=X_{i-1}/c=(I-T_i)^*(I-T_i),\qquad X=X_i=I-T_i^2,\qquad
 N=T_i-T_i^* .
\]
Here \(P,X\) are commuting positive matrices of size \(k\).
Fix a denominator prime \(p\) of \(0<c<1\), put \(d=v_p(1/c)>0\) and use the minimum coefficient valuation.
Suppose \(D\) is a positive finite-column injective rational matrix commuting with \(P\), with
\[
          \liminf_m m^{-1}v_p(D X_{i-1}^m)\ \ge r .
\]
Write \(L_B,R_B\) for left and right multiplication by \(B\).
Suppose \(F\in\mathbb Q[u,s,t]\) satisfies
\[
     (L_X-R_X)F(L_P,L_X,R_X)D=0,\qquad
                   g=F(P,X,X)\ \text{injective on finite columns}.       \tag{1}
\]
With \(H=F(L_P,L_X,R_X)D,\ Y=H^*H,\ V=YNY,\ D'=V^*V\), the matrix \(D'\) is positive, commutes with \(X\) and is injective on finite columns, with
\[
                    \liminf_m m^{-1}v_p(D' X^m)\ge r+d .                 \tag{2}
\]
One may replace the first factor in (1) by any positive integer power.
The same choice works simultaneously for the rate bounds given at all denominator primes.
Starting with \(D=I\) at any step \(i\ge J\), a run of \(\ell\ge1\) such transfers has \(\ell d\le\log_p(1+K^2)\), with \(K\) the common absolute coefficient sum bound for the \(T_i\).

### Changes of the positive matrix

One may first replace \(D\) by any positive finite-column injective member of the two-sided ideal \(\mathcal I=\mathcal A D\mathcal A\), allowing finite sums, where \(\mathcal A\) is the centralizer of \(P\) in \(M_k(\mathbb QG)\).
Some such replacement admits (1) if and only if a member of \(\mathcal I\) commuting with \(X\) is injective on finite columns.
One may also restrict coefficients to any subgroup supporting \(P\).

More generally, suppose \(C_j\) are finitely many rectangular matrices of height \(k\), injective on finite columns, such that the \(C_j^*\) have no common nonzero finite kernel vector.
Suppose \(P C_j=C_j P_j\) for selfadjoint matrices \(P_j\) over \(\mathbb QH_j\), \(H_j\le G\).
Let \(E_j\) retain only coefficients in \(H_j\).
An allowed replacement preserving the same rate bound is
\[
                 \widetilde D=\sum_j C_j E_j(C_j^* D C_j) C_j^* .         \tag{3}
\]

### Tests of the hypotheses on a single link

There exist pairs \(T_-,T\) over torsion-free groups with **rational** coefficients, zero traces and
\[
     1-T_-^2=cP,\qquad P=(1-T)^*(1-T)>0,\qquad X=1-T^2>0,
\]
in which \(P,X\) are algebraically independent and commute.
Both skew differences are injective on finite columns.
Set \(D=(T_--T_-^*)^*(T_--T_-^*)\).

1. Over \(\mathbb Z^2\), \(D\) need not commute with \(X\) even though (1) holds for a suitable \(F\).
2. Over \(\mathbb Z^3\), no nonzero polynomial in \(L_P,L_X,R_X\) need kill \(D\), while a positive finite-column injective member of \(\mathcal I\) commutes with \(X\).
3. Over \(\mathbb Z\times F_2\), every member of \(\mathcal I\) commuting with \(X\) can have a common nonzero finite kernel vector, while (3) gives a finite-column injective member of \(\mathcal A\) commuting with \(X\).

In the last two examples the support of \(P\) generates the entire group.
These are tests of (1) and the permitted changes alone.
They lack the long integral history and do not supply a string realizing (2) repeatedly.
The torsion-free questions remain open.

## Argument

### Passing the rate to the next square

By [C2901 (4)](Yin_C_A2901_v1.md#fixed-operators-and-rates), \(N\) is injective on finite columns, \(NX=XN\), and \(N X^{2m}=P^m N P^m\) by the exchange of the two Gram matrices.
The three actions in (1) commute.
Consider a positive power of \(L_X-R_X\) in (1).
If this power kills \(H=F(L_P,L_X,R_X)D\), then \(e^{\mathrm i a X}H e^{-\mathrm i a X}\) is polynomial in the real variable \(a\) by the power series for conjugation, where the symbol in the exponent multiplying \(a\) is the imaginary unit.
Its norm is constant, so the first commutator vanishes.

Under (1), \(H\) commutes with \(P,X\) and satisfies
\[
        \liminf_m m^{-1}v_p(H P^m)\ \ge r+d .
\]
This follows term by term since every right multiplier \(X^b\) commutes with \(P\), all coefficients are fixed and \(P^m=c^{-m}X_{i-1}^m\).

The matrix \(H\) remains injective on finite columns.
Subtracting the specialization \(t=s\) in \(F\) gives
\[
                         H=gD+[X,J]
\]
for a finite rational matrix \(J\).
Let \(\pi\) be the Hilbert space kernel projection of \(H\) in the matrix group von Neumann algebra.
It commutes with the two selfadjoint matrices \(P,X\), hence with \(g\).
For the faithful summed regular trace,
\[
  0=\mathrm t(\pi g H\pi)
   =\mathrm t(\pi g^2 D\pi)
   =\mathrm t\big((D^{1/2}g\pi)^*(D^{1/2}g\pi)\big).
\]
Cyclicity kills the commutator since \(\pi g\) commutes with \(X\).
The last equality uses cyclicity and \(g\pi=\pi g\).
Thus \(Dg\pi=0\).
For a finite column \(v\) killed by \(H\), the column \(gv\) is finite and \(Dgv=0\), whence first \(gv=0\) and then \(v=0\).
This use of the complex regular trace requires no positivity in a completion at \(p\).

Put \(Y=H^*H,\ V=YNY,\ D'=V^*V\).
All three commute with \(X\) and are injective on finite columns.
Here \(Y\) has the same kernel as \(H\) and \(V\) is skew-adjoint.
The identity
\[
                V X^{2m}=(Y P^m)N(P^m Y)
\]
gives the rate \(r+d\) per power of \(X\), since \(Y\) commutes with \(P\) and \(Y P^m=H^*(H P^m)\).
Odd powers follow by multiplying by \(X\).
Left multiplication by \(V^*\) gives the same lower estimate for \(D' X^m\).
Thus \(D'\) is again positive with exactly the hypotheses needed to ask (1) at the next link.

Start at any position \(i\ge J\) with \(D=1\) and \(r=0\).
After \(\ell\) successful transfers the rate is at least \(\ell d\).
At that last position the rational matrix \(D'\) has a fixed common denominator \(q\), possibly depending on the whole interval.
Every \(qD' X^m\) is integral and nonzero by injectivity.
A nonzero coefficient has absolute value at least \(p^{v_p(qD'X^m)}\) and at most \(q\|D'\|\|X\|^m\).
Consequently
\[
                   \ell d\le \log_p(1+K^2)
\]
for the uniform total coefficient bound \(K\) because \(\|I-T_i^2\|\le1+K^2\).
There is no degree or height cost for the polynomials in (1), since \(m\) tends to infinity at a fixed interval first.

### Two-sided multiplication and restriction

For any \(A,B\in\mathcal A\), one has \((A D B)P^m=A(D P^m)B\).
Taking finite sums preserves the rate bound.
In particular finite sums of \(B_j^*D B_j\) with \(B_j\in\mathcal A\) and no common nonzero finite kernel vector are eligible, by positivity.
If an eligible member of \(\mathcal I\) admits (1), its \(H\) stays in \(\mathcal I\), since \(X,P\in\mathcal A\), and is injective on finite columns and commutes with \(X\).
Conversely take the absolute square of the commuting member and \(F=1\).

Coefficient restriction is compression to the subgroup Hilbert space.
It preserves positivity and injectivity on finite columns of a positive matrix by its quadratic form there, then by decomposition into right cosets on \(G\).
It also preserves commutation with \(P\) and the rate since left and right multiplication by \(P^m\) commute with the restriction when \(P\) is over the subgroup.
For (3), \(C_j^* D C_j\) commutes with \(P_j\) by the intertwining identity and its adjoint.
Restriction preserves this commutation, positivity and finite-column injectivity, and the condition on the adjoints gives finite-column injectivity of the positive sum.
The new matrix commutes with \(P\) and
\[
           \widetilde D P^m
              =\sum_j C_j E_j(C_j^* D P^m C_j) C_j^* .
\]
Thus the full lower rate survives with only fixed coefficient losses.

### The two abelian groups

We give the calculations for the single links.
Use scalar symbols for the corresponding scalar matrices.
In the following examples \(a,b\) denote Laurent polynomials local to the construction.
For commuting free labels we evaluate on the torus, where group monomials are the usual characters.
Indeed the group basis maps to the orthonormal Fourier basis and a Laurent convolution becomes multiplication by the evaluated polynomial.
Identities on the whole torus recover the coefficients, and pointwise uniform positive bounds give the same bounds on the regular Hilbert space.

Use the group ring of a free abelian group with labels \(x,y\), and either put \(z=y^{-1}\) or take a third independent label \(z\).
Put \(a=(6+x+x^{-1})/8\), so \(1/2\le a\le1\) on the torus.
For \(w=y,z\), write
\[
 f=(1+w)/4,\qquad
 U=3\begin{pmatrix}1&f\\ f^*&1+f^*f\end{pmatrix},\qquad S=6+3f^*f .
\]
Then \(\det U=9,\ \operatorname{Tr}U=S\le 27/4\).
Its first diagonal entry and determinant are positive, so it is positive definite with least eigenvalue at least \(9/(27/4)>1\), and \(U^{-1}\) is Laurent polynomial.

After repeating \(U\) in equal diagonal blocks, one can take a normal finite rational matrix \(J\) commuting with \(U\) such that \(J^*J=U^2-1\).
Here is an explicit existence argument.
The identity \(U^2-SU+9=0\) gives
\[
          U^2-1=2(U-S/4)^2+(8-S)(8+S)/8.
\]
Both \(8-S=5/4+3|1-w|^2/16\) and \(8+S=14+3|1+w|^2/16\) are sums of squared absolute values of rational Laurent polynomials, with \(|b|^2=b^*b\).
Indeed \(5/4=1+(1/2)^2,\ 14=9+4+1,\ 3/16=3(1/4)^2\) and \(1/8=2(1/4)^2\).
Consequently this is a sum of squares \(b_j^*b_j\) in the commutative star algebra generated by \(U,w\).
Starting with \(J=b_1\), for each further summand replace \(J\) by
\[
                       \begin{pmatrix}J&-b_j^*\\ b_j&J^*\end{pmatrix}
\]
where \(b_j,U\) are repeated as needed.
Direct multiplication gives the repeated partial sum for both products with the adjoint, since the entries in the block construction commute with all the repeated \(b_j,b_j^*\).
Use the same construction at \(y,z\).

With \(s_0=aU^{-1}\), take
\[
 A_w=\begin{pmatrix}s_0&-J(2-s_0)\\J^*s_0&2-s_0\end{pmatrix},
 \qquad T_w=1-A_w .
\]
The two block columns of \(A_w\) are orthogonal and the off-diagonal entries in \(2A_w-A_w^2\) vanish.
Both diagonal entries of the latter matrix are \(s_0(2-s_0)(1+J^*J)=a(2U-a)\) in block form.
Hence
\[
 \begin{split}
   P_w=A_w^*A_w&=\operatorname{diag}\big(a^2,(2U-a)^2\big),\\
   X_w=1-T_w^2&=\operatorname{diag}(M_w,M_w),\qquad M_w=a(2U-a).
 \end{split}
\]
The ordinary matrix trace of \(T_w\) is zero.
The upper right block of \(T_w-T_w^*\) is \(2J\), the lower left is \(-2J^*\), and the diagonal blocks vanish, so the skew difference is invertible on the Hilbert space.
Both \(P_w\) and \(X_w\) are positive definite.

Take the direct sum in \(w=y,z\) and call the matrices \(T,P,X\).
On the sum of the first blocks of \(P_y,P_z\), put \(B=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)\) with identity entries of the appropriate size, and take \(B=1\) elsewhere.
This matrix and its inverse commute with \(P\).
Repeat \(T,P,X\) twice and use the predecessor
\[
        T_-=\begin{pmatrix}0&(1-cP)B^{-1}\\ B&0\end{pmatrix},
                        \qquad c=1/2,
\]
where the displayed \(P\) in the block is before repetition.
It has zero trace and \(1-T_-^2=c\,\operatorname{diag}(P,P)>0\).
Thus the pair satisfies the scalar link exactly.
Write \(N_-=T_--T_-^*\) and \(D=N_-^*N_-\).
The upper right block \(C\) of \(N_-\) is \((1-cP)B^{-1}-B^*\).
On the two mixed blocks, with \(b=a^2,\ h=1-cb\), it is
\[
                 \begin{pmatrix}h-1&-h\\-1&h-1\end{pmatrix}.
\]
Its determinant \((h-1)^2-h\) is a nonzero Laurent polynomial.
Elsewhere \(C=-cP\).
Thus \(N_-\) is injective on finite columns, by the adjugate over the Laurent domain.
The off-diagonal entry between the mixed blocks of \(CC^*\) is \(1-h^2\), as it is for \(C^*C\).
All other blocks of \(D\) commute with \(X\) apart from this pair and its transpose in each copy.
In particular \(D\) commutes with \(P\) but not with \(X\), since \(M_y\ne M_z\).

The pair \(P,X\) is algebraically independent in both models.
Already on the first \(y\) block its simultaneous eigenvalues include
\[
                   \big(b,\ a(2u_y-a)\big)
\]
where \(u_y\) is the larger eigenvalue of \(U(y)\) before repetition.
It varies on an interval with \(S(y)\) away from the repeated eigenvalue, independently of \(a\).
Thus varying \(u_y\) at fixed \(a\) and then varying \(a\) forces any polynomial vanishing there to vanish identically.

### Dependent labels

Take \(z=y^{-1}\).
The two trace parameters \(S(y),S(z)\) are identical, so the two matrices \(U(y),U(z)\) have the same eigenvalue pair, say \(u,v\) with \(uv=9\).
On the mixed blocks use
\[
                     F(u_0,s,t)=(s+u_0)(t+u_0)-36u_0 .
\]
For left and right eigenvalues of \(M_y,M_z\), either the eigenvalues coincide or the product after adding \(b\) to each is \(4a^2uv=36b\).
Decomposing the mixed block between these eigenspaces proves the first equation of (1) pointwise on the torus and thus as a Laurent identity.
All remaining diagonal blocks already commute with \(X\).
On both kinds of blocks \(F(P,X,X)=4P(U^2-9)\), which is injective on finite columns since \(U\) has eigenvalue \(3\) only when \(S=6\).
This verifies the transfer test on a noncommuting observation with independent Gram variables.

### Independent labels

Now take \(x,y,z\) independent.
For a relation \(R(L_P,L_X,R_X)D=0\) project the mixed block from a larger-eigenvalue space of \(U(z)\) to the corresponding space of \(U(y)\).
Its value is
\[
            (1-h^2)\,R\big(b,a(2u_y-a),a(2u_z-a)\big)\,\pi_y\pi_z ,
\]
where \(\pi_y,\pi_z\) are the respective spectral projections under the common block identification.
Near any common value \(y=z\) where \(S>6\) and \(S\) varies with nonzero derivative in the circle parameter, the projection product is nonzero by continuity and \(1-h^2>0\).
Varying \(y,z\) independently there and then \(x\) gives \(R=0\).
Taking \(R=(s-t)F\) rules out (1) on the displayed \(D\).
The support of \(P\) generates the entire group, since \(a^2\) uses \(x\) and the first diagonal entry of \((2U-a)^2\) before repetition is \((6-a)^2+36f^*f\) and uses \(w\).
Restriction to that subgroup therefore changes nothing.

This failure is specific to the incoming matrix.
The allowed sum of compressions by the separate coordinate projections onto the \(y,z\) summands removes the mixed entries, giving a positive finite-column injective matrix commuting with \(P,X\).
Then \(F=1\) works.
This sum belongs to \(\mathcal I\) since both coordinate projections commute with \(P\).

### Excluding the entire ideal in a nonabelian example

Take the torsion-free group \(\mathbb Z_x\times F(y,z)\), with \(y,z\) free generators.
Use the same direct sum of \(T_y,T_z\) as above, but change the predecessor and take \(c=1/4\).
The calculations for each summand only used the commuting pair \(x,w\), so positivity and the algebraic independence conclusion persist by right cosets.
Here \(b=a^2\) as above.
As in the independent-label test the support of \(P\) generates the entire group.

Separate the first blocks of \(P_y,P_z\), called the low part, from their second blocks, called the high part.
On the low part \(P=b=a^2\le1\).
On the high part \(P\ge(8/3-1)^2>1\).
Every member of \(\mathcal A\) therefore preserves this splitting by the spectral projections of \(P\).

Repeat all matrices as necessary to realize a normal matrix \(R\) in the \(x\) variable alone with \(R^*R=1-b/4\) on the low part.
This follows from the same doubling construction, since
\[
 1-b/4=(2-a)(2+a)/4,\qquad
 2-a=1+|1-x|^2/8,\qquad 2+a=5/2+|1+x|^2/8.
\]
Use two further copies on which \(B=\left(\begin{smallmatrix}1&1-z\\0&1\end{smallmatrix}\right)\), commuting with the repeated \(R\).
On one last doubling take
\[
  T_-^{\rm low}=\begin{pmatrix}0& R B^{-1}\\ B R^*&0\end{pmatrix},
  \qquad
  T_-^{\rm high}=\begin{pmatrix}0&1-cP_{\rm high}\\1&0\end{pmatrix}.
\]
As before the high block in this formula uses \(P_{\rm high}\) just before the last doubling.
The trace is zero and \(1-T_-^2=cP\) with all repetitions understood.
On the low part the skew difference has upper right corner
\[
                R(B^{-1}-B^*)=R\begin{pmatrix}0&-(1-z)\\-(1-z^{-1})&0\end{pmatrix}.
\]
It and its adjoint are injective on finite columns since \(R^*R=RR^*\ge3/4\) and a finite vector invariant under translation by \(z\) vanishes.
The high part has upper right corner \(-cP_{\rm high}\).
Thus \(D=N_-^*N_-\) is positive and injective on finite columns, but its entire low part vanishes under the homomorphism \(z\mapsto 1\) fixing \(x,y\).
The same vanishing holds for the low part of every element of \(\mathcal I\) by the splitting.

Suppose \(H\in\mathcal I\) commutes with \(X\).
On the low part, commuting with \(X=a(2U-a)\) implies commuting with the block sum \(U\) since \(a\) is central and invertible on the regular Hilbert space.
It follows that \(H\) there commutes with \(U+9U^{-1}\), which on each \(w\) block is the scalar \(S(w)=6+3(2+w+w^{-1})/16\).
Thus each entry \(l\) from a \(v\) block to a \(w\) block satisfies
\[
                  (w+w^{-1})l=l(v+v^{-1}),\qquad v,w\in\{y,z\}.
\]
For \(v\ne w\) this forces \(l=0\), and for \(v=w=y\) it forces support in \(\langle x,y\rangle\).
To see this, fix the power of \(x\) and decompose the free-group support into double cosets of \(\langle w\rangle,\langle v\rangle\).
For a representative \(g\) all words \(w^i g v^j\) are distinct unless \(g v^n g^{-1}=w^m\) for nonzero \(m,n\).
Abelianization excludes that equality for distinct generators.
For the same generator, remove its powers at both ends of \(g\).
A nonempty remainder leaves letters of the other generator in the reduced conjugate, so only the subgroup itself is exceptional.
On every nonexceptional double coset, identifying those words with monomials \(s^it^j\) makes the equation multiplication by \(s+s^{-1}-t-t^{-1}\) in a Laurent domain, forcing zero.

Consequently the low \(y\)-to-\(y\) block of \(H\) is unchanged by killing \(z\), so must be zero.
There is no low \(y\)-to-\(z\) block and no low-to-high block.
Every finite column on the low \(y\) part is killed.
This rules out a commuting finite-column injective member of the entire ideal, even allowing coefficient restriction to subgroups supporting \(P\).
The argument uses the homomorphism only on finite group matrices, without extending it to a reduced operator algebra.

This example also shows what the full string would have to change for this argument to be useful.
The displayed matrices have rational coefficients and only one scalar Gram relation between two zero-trace matrices.
The group admits many quotient tests, and these matrices do not satisfy the late integral augmentation condition of [C2531 (3)](Yin_C_A2531_v1.md#quotients-without-signs).
For example \(X\) is nonzero at augmentation.
No impossibility for a genuine string follows from the failure in this model.

### Recovery after passing to smaller matrices

In the free-group model use the inclusions of the low and high coordinate spaces and the subgroups \(\langle x\rangle\) and \(G\), respectively.
On the low part the formula for the skew difference gives
\[
                 D_{\rm low}=(1-b/4)(2-z-z^{-1})
\]
times the identity, since \(R,R^*\) commute with the \(z\) entries and the two products of \(B^{-1}-B^*\) with its adjoint give the same diagonal matrix.
Restriction leaves \(2(1-b/4)\) there.
The high part is \(c^2 P_{\rm high}^2\) and is unchanged.
The resulting \(\widetilde D\) commutes with \(X\) and is injective on finite columns.
In particular it lies outside the obstructed ideal.
This shows directly why passing to smaller matrices before restricting coefficients can change the transfer question even when applying the restriction to the full matrix did nothing.

The question for an actual late step is whether an eligible replacement or a polynomial satisfying (1) is forced by the integral history.
These examples test what can be deduced without that history.
The polynomial and trace calculations use the two actions on the finite matrices themselves, as well as positivity on the complex regular Hilbert space.
They require no trace on a positive-characteristic quotient.

## Current assessment

[Selected decision](#decision-reviewed-two-actions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer through a three-variable relation, permitted changes in the centralizer or by rectangular intertwiners, and the three single-link rational examples. |
| argument | [Argument](#argument) | Kernel projection trace, simultaneous rate estimate, compression and restriction, Laurent polynomial models, the whole ideal obstruction and its removal after changing size. |
| dependency | [C2901](Yin_C_A2901_v1.md#decision-reviewed-independent-neighbors) | Scalar string assumptions, product and exchange, injectivity on finite columns and coefficient valuations. |
| dependency | [C2531](Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) | The augmentation restriction when comparing the rational examples with the infinite integral setting. |

### Decision reviewed-two-actions

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:18 |
| status | proved |
| reason | The independent review verifies the kernel calculation, preservation of the rate under changes of matrix and all three models. The last distinguishes the whole centralizer ideal from restriction after changing size. The examples concern rational single links only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer through a three-variable relation, permitted changes in the centralizer or by rectangular intertwiners, and the three single-link rational examples. |
| argument | [Argument](#argument) | Kernel projection trace, simultaneous rate estimate, compression and restriction, Laurent polynomial models, the whole ideal obstruction and its removal after changing size. |
| dependency | [C2901](Yin_C_A2901_v1.md#decision-reviewed-independent-neighbors) | Scalar string assumptions, product and exchange, injectivity on finite columns and coefficient valuations. |
| dependency | [C2531](Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) | The augmentation restriction when comparing the rational examples with the infinite integral setting. |
| review | [R2892](../audits/reviews/Yin_R_A2892_v1.md#finding) | Independent review of the transfer, all allowed changes and the three examples, including finite-column injectivity and the ideal obstruction over the nonabelian group. |
