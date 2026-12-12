---
author: Yin
---

# One rational conjugation, the word problem and Fourier support in a cyclic extension

A hypothetical failure of [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) gives a single template for arbitrary sequences of matrix nullities.
The only parameter in the words is a power of one element.
The same construction separates approximation of nullity from deciding its vanishing relative to the word problem.
We relate that distinction to finite Fourier support and determine what a finite window of a matrix inverse can certify.

## Statement

Write \(\mathcal U_J:=L^0(\mathcal N(J))\) for the affiliated algebra in the left regular representation of a discrete group \(J\).
Use the group trace \(\tau_J\), the unnormalized matrix trace, the associated rank and kernel dimension \(\nu_J\), and the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) \(D_k(J):=\operatorname{Div}_{\mathcal U_J}(kJ)\) for \(k=\mathbb Q,\mathbb C\).
Inverses are actual affiliated inverses.
For a finitely generated marked group \(J\), \(B_J\) denotes its word problem, coded as the set of words equal to the identity.
Use \([a,b]:=aba^{-1}b^{-1}\).

### Two tests

The following are equivalent.

1. All finite rectangular complex group-ring matrices over torsion-free discrete groups have integer nullity.
2. For every finitely generated torsion-free \(J\), take \(s,y,z,d\in J\) with \(d\) central of infinite order and \([s^kys^{-k},z]=1\) for every \(k\ge0\).
   Take any unitary \(U\in D_{\mathbb Q}(J)\) commuting with \(s\) and put
   \[
        Y:=UyU^*,\qquad \Gamma:=\langle s,Y,z\rangle,\qquad
        \pi_k:=([s^kYs^{-k},z]-1)(d-1)^{-1}.                    \tag{1}
   \]
   Whenever all \(\pi_k\) are orthogonal projections, their zero indices are enumerable relative to \(B_J\).
3. For each finitely generated torsion-free \(W\), put
   \[
     G:=W\times(\mathbb Z\wr\mathbb Z),\qquad
     K:=W\times\bigoplus_{\mathbb Z}\mathbb Z .
   \]
   Here \(u\) is the translating generator, \(y\) the origin lamp and \(K\) the kernel of the \(u\)-height.
   If a unitary \(U\in D_{\mathbb Q}(W\times\langle u\rangle)\) satisfies \(UyU^*\in\mathcal N(K)\), the Fourier support of this conjugate lies in some finitely generated subgroup of \(K\).

In 2 one can simultaneously restrict to two-generator \(J\) and torsion-free solvable \(\Gamma\) of derived length at most three.
Under 1 the zero indices are uniformly decidable on the promised inputs.
In 3, integrality for \(W\) alone forces \(U\) to have just one power of \(u\).
Every example violating the support conclusion in 3 yields a failure of 2 with word problem of the ambient group Turing equivalent to \(B_W\).

### The sequence and the oracle

Assume 1 fails.
There exist a fixed finitely generated torsion-free \(H\), fixed words \(s,y,z,d\) in two letters \(b,t\), a fixed rational expression for \(U\) in those letters and one fixed square matrix \(T\) over the integral group ring of the free group on \(b,t,v\) with the following property.
For every sequence \((r_k)_{k\ge0}\) in \([0,1]\) there is **one** torsion-free group \(J\) marked by \(b,t\), containing \(H\), satisfying the promises and restrictions of 2, such that
\[
        4\tau_J(\pi_k)=\nu_J\big((T^*T)(b,t,s^k)\big)=r_k
                      \qquad(k\ge0).                            \tag{2}
\]
The kernel projections of these matrices have entries in \(D_{\mathbb Q}(J)\).
The group may vary with the sequence.

For any oracle \(X\) computing \(B_H\), the sequences realized in (2) with \(B_J\) Turing equivalent to \(X\) are exactly those for which one \(X\)-algorithm on \(k,N\) approximates \(r_k\) within \(2^{-N}\).
There is a choice with \(B_J\) Turing equivalent to \(B_H\) and \(B_\Gamma\) Turing equivalent to the jump \(B_H'\).
Its nonzero \(r_k\) are dyadic and its zero set is the complement of \(B_H'\).

### Matrix realizations in the height test

For the data of 3 write \(U=\sum_{i\in\mathbb Z}a_i u^i\) in trace \(L^2\), \(P_i:=a_i^*a_i\), \(F:=\{i:a_i\ne0\}\).
The \(a_i\) are partial isometries whose initial projections sum orthogonally to the identity, as do their final projections.
The support conclusion of 3 is equivalent to finiteness of \(F\).
This is also equivalent to the existence of a finite family of right Laurent multipliers over \(\mathcal U_W\) with jointly dense coefficient ranges making their products with \(U\) Laurent polynomials.

Use a realization with \(B,C,D\) independent of height,
\[
 U=D+C Q(u)^{-1}B,\qquad
 Q(u):=Q_-u^{-1}+Q_0+Q_+u,\qquad L:=[-B,\ Q(u)],                \tag{3}
\]
where \(Q\) is square of size \(h\) and an affiliated unit.
The coefficients may be taken over \(\mathbb QW\).
For a realization over \(\mathbb CW\) let \(d_N\) be the \(W\)-dimension of the Hilbert kernel of \(L\) supported on heights \(0,\ldots,N-1\), with all output equations imposed.
Put \(d_0:=0,\ e_N':=d_N-d_{N-1}\), and \(\mu_i:=\tau_W(P_i)\).
For every \(N\ge1\),
\[
 \begin{split}
 N-\operatorname{rk}_W Q_- -\operatorname{rk}_W Q_+
    &\le d_N\le\sum_i(N-|i|)_+\mu_i,\\
 e_N'&\le\sum_{|i|<N}\mu_i,\qquad
 \sum_i |i|\mu_i\le\operatorname{rk}_W Q_-+\operatorname{rk}_W Q_+ .
 \end{split}                                                     \tag{4}
\]
There exists such a complex group-ring realization with \(e_N'=1\) if and only if \(F\subseteq(-N,N)\).
For finite \(F\) one realization attains both upper bounds simultaneously for every \(N\).

The affiliated operator \(M:=\sum_i iP_i\) belongs to \(D_{\mathbb C}(W)\).
It equals the [compressed derivative below](#the-compressed-derivative) and is bounded exactly for finite \(F\).
If 1 fails, a single example with torsion-free \(W\) has \(M\in D_{\mathbb Q}(W)\), \(\mu_0=3/4,\ \mu_i=2^{-i-2}\) for \(i\ge1\) and no negative indices.
A realization over \(\mathbb Q[W\times\langle u\rangle]\) attains both upper bounds in (4) for all \(N\), with
\[
             d_N=N-\tfrac12+2^{-N-1},\qquad e_N'=1-2^{-N-1}.      \tag{5}
\]
The same window dimensions are possible for a realization of \(U=1\) with redundant coordinates.
Thus the existential qualification on realizations matters.
The coefficient calculations, bounds and finite-support criteria themselves require no torsion assumption.

## Argument

### Orthogonality from the height kernel

Set \(y_i:=u^iyu^{-i}\).
The elements \(u^iyu^{-j}\) of the second factor are distinct for all ordered pairs, since the lamp position is \(i\) and the height is \(i-j\).
The coefficient of \(UyU^*\) there, as an operator over \(W\), is \(a_i a_j^*\).
Indeed finite Fourier sums for \(U\) converge in \(L^2\), their products with \(y\) and the adjoint sums converge in \(L^1\), and coefficient extraction is translation followed by the trace-preserving expectation.
The coefficients \(a_i\) themselves are bounded by the same expectation formula.
Height zero now gives \(a_i a_j^*=0\) for \(i\ne j\).

Consequently \(P_iP_j=0\) for \(i\ne j\).
The constant coefficient of \(U^*U\) gives \(\sum_iP_i=1\) strongly, since the positive partial sums converge in trace norm to the identity.
Multiplying by \(P_i\) proves \(P_i^2=P_i\).
The final projections \(R_i:=a_i a_i^*\) also sum strongly to one by \(UU^*\).
Compressing \(\sum_{j\ne i}R_j=1-R_i\) by \(R_i\) shows \(R_j R_i=0\) for \(j\ne i\), hence \(a_i^*a_j=0\).
In particular
\[
                  UyU^*=\sum_{i\in F}R_i y_i .                  \tag{6}
\]
The sum converges strongly by orthogonality and commutation with the second factor.
The scalar coefficient at \(y_i\) is \(\mu_i>0\) for each \(i\in F\).
A finite generating set in \(K\) uses only finitely many lamp positions.
Conversely for finite \(F\), the group generated by \(W\) and the indicated lamps suffices.

For \(|\lambda|=1\), let \(U_\lambda\) be the character twist \(u\mapsto\lambda u\).
This trace-preserving automorphism of the direct product algebra preserves actual inverses, and
\[
                    U^*U_\lambda=\sum_i\lambda^iP_i
                  \in D_{\mathbb C}(W\times\langle u\rangle)
                         \cap\mathcal N(W).
\]
The [constant-fiber descent](Yin_C_A0132_v1.md#argument) places it in \(D_{\mathbb C}(W)\).
Averaging with weights \(\lambda^{-r}\) over the \(q\)-th roots of unity puts \(\sum_{i\equiv r\bmod q}P_i\) in that ring for every \(q,r\).
If \(F\) contains two distinct integers, a modulus separating them gives a projection of trace strictly between zero and one.
The [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) expresses its rank as the rank of a complex group-ring matrix minus a pivot size.
Local integrality on \(W\) therefore forces one exponent.
This proves \(1\Rightarrow3\) without presuming injectivity at an earlier inverse depth over the height kernel.

For finite \(F\) the same averaging of \(U_\lambda\) itself, using a modulus separating all indices, gives \(a_i u^i\) in the complex division closure.
Multiplication by \(u^{-i}\) and constant-fiber descent give \(a_i\in D_{\mathbb C}(W)\).
This step uses complex scalars.

### Scalar multipliers and finite windows

For \(b=\sum_{\ell\in A} b_\ell u^\ell\) with \(A\) finite and \(b_\ell\in\mathcal N(W)\), suppose \(Ub\) has support in a finite set \(E\) of exponents.
Multiplication of its coefficient in degree \(i+\ell\) on the left by \(a_i^*\) gives \(P_i b_\ell\).
Thus the ranges of all \(b_\ell\) lie in the range of \(\sum_{i\in E-A}P_i\).
Conversely containment in the range of any finite sum of the \(P_i\) leaves only those indices in the product and makes \(Ub\) Laurent.
For affiliated coefficients of \(b\) and a Laurent product, take the two finite lists of coefficients \(x\) together and right multiply by \(r:=(1+\sum_x x^*x)^{-1}\).
Each \(xr\) is bounded since \(r x^*x r\le r\), and its closed range is unchanged since \(r\) is an affiliated unit.
The converse for affiliated coefficients follows by the same regularization on \(b\) and multiplication back by \(r^{-1}\).

For a finite family take the union of the finite index sets.
Jointly dense coefficient ranges force \(F\) finite.
A single multiplier invertible as an affiliated operator suffices, since any projection annihilating all its coefficients on the left annihilates it.
For finite \(F\) take the identity multiplier.
Allowing an increasing union of ranges would give no test, since finite sums of \(P_i\) already exhaust the identity.

The [linear pencil construction](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) gives (3) with \(D=0\) and constant rational \(B,C\).
Use the generators of \(W\) and \(u\) with their inverses as letters.
The diagonal, triangular and bordered blocks of that construction preserve the coefficient field and linearity in these letters.
For the bounds on \(d_N\) and the moment allow even bounded coefficients over \(\mathcal N(W)\).
A kernel vector \((x,v)\) satisfies \(Qv=Bx\).
The coordinate map to \(x\) is injective because \(Q\) has zero kernel.
Also \(Ux=Dx+Cv\), since \(Bx\) is in the actual range of \(Q\) and \(U\) is the bounded affiliated closure in (3).
Thus a vector in the window gives both \(x\) and \(Ux\) in the window.

Write \(x_\ell\in\ell^2(W)\) for its height components.
Orthogonality of the final ranges shows that \(Ux\) stays in the window precisely when
\[
             P_i x_\ell=0\quad\text{if }\ell+i\notin[0,N-1].
\]
The dimension of all allowed \(x\) is the upper bound on \(d_N\) in (4), since for each \(i\) exactly \((N-|i|)_+\) input heights remain.
Projection of the window kernel to the input preserves dimension of the closed image by polar decomposition.
There are \(N(h+1)\) input dimensions and at most \(Nh\) dimensions of equations inside the window.
The two exterior equations have ranks at most those of \(Q_-\) and \(Q_+\).
Subtraction gives the lower bound.
Now \(\sum_i\min(N,|i|)\mu_i\) is bounded by the sum of those two ranks, which gives the moment estimate by monotone convergence.

For group-ring realizations the [interval formula](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) identifies \(e_N'\) with the dimension over \(W\times\langle u\rangle\) of the closed span of the right translates of the window kernel.
Projection to \(x\) is still injective there, and every height of every projected translate lies in the range of \(\sum_{|i|<N}P_i\).
This gives the increment bound without subtracting two upper estimates.

For finite \(F\), form the signals \(a_i x\) and shift each by \(\operatorname{sign}(i)\) one step at a time through \(|i|\) steps.
Take the sum of the last signals as the output.
The state equations have unit triangular pivot and these signals stay in the window exactly for the allowed inputs above.
This gives equality in the two upper bounds, the second by subtraction.

Here and below one can remove bounded rational coefficients of height zero from (3) without changing \(d_N\).
For each occurrence of a coefficient \(\alpha L_0^{-1}\beta\) applied to a coordinate \(w\) of \(x\) or \(v\), adjoin \(L_0 f=\beta w\) and use \(\alpha f\) for the value.
The pencil \(L_0\) is a height-zero group-ring matrix invertible over \(\mathcal U_W\).
Apply any height shift **after** this substitution, so all new pivot equations are confined to the input window.
The enlarged state pivot is invertible by elimination of the \(L_0\) blocks and (3).
In the finite window the added pivots are diagonal sums of \(N\) copies of those same matrices.
Affiliated elimination over \(\mathcal U_W\) leaves exactly the previous window equations, including the two exterior equations, and the added invertible blocks.
Hence kernel dimension is unchanged even if the lift fails on some Hilbert vectors.
Using this with the finite shift chains proves sufficiency over \(\mathbb CW\) for \(e_N'=1\).
Necessity follows from (4).

### The compressed derivative

For every \(c\) on the unit circle at which \(Q(c)\) is an affiliated unit, put \(U(c):=D+CQ(c)^{-1}B\).
Then
\[
     M=-U(c)^* C Q(c)^{-1}(cQ_+-c^{-1}Q_-)Q(c)^{-1}B .          \tag{7}
\]
Indeed [fiberwise evaluation](Yin_C_A0132_v1.md#argument) gives invertibility and \(U(z)=\sum_i z^i a_i\) almost everywhere.
The series defines a strongly continuous unitary for every \(z\) on the circle, since the initial and final projections partition the identity and the norm of a tail on each vector is independent of \(z\).

Take points \(z=c\lambda\) in that conull set with \(\lambda\ne1\) tending to one.
The inverses \(Q(z)^{-1}\) converge in measure to \(Q(c)^{-1}\).
To see this, choose a spectral cut of \(|Q(c)|\) of arbitrarily small complementary trace on which the lower bound is \(2\epsilon>0\).
For nearby \(z\) the lower bound there is \(\epsilon\), so the inverse is bounded by \(1/\epsilon\) on the corresponding image projection with the same small complementary trace.
Use the identity
\[
 Q(z)^{-1}-Q(c)^{-1}=Q(z)^{-1}(Q(c)-Q(z))Q(c)^{-1}.
\]
In each product, restricting an intermediate vector \(T\xi\) to the range of \(p\) costs at most the trace of \(1-p\) in the input, by the right support of \((1-p)T\).
Thus on cuts of arbitrarily small loss the middle norm tends to zero and the inverse factors are uniformly bounded.
The same argument permits multiplication by the fixed affiliated factors below.

It follows that \(U(c)\) agrees with the continuous series even at this prescribed point.
The difference quotient \(U(c)^*(U(c\lambda)-U(c))/(\lambda-1)\) converges in measure to the right side of (7) by the inverse identity.
On each finite sum of \(P_i\) it converges in norm to \(\sum_i iP_i\) restricted to that sum, by the scalar quotients \((\lambda^i-1)/(\lambda-1)\).
These cuts exhaust one, proving (7).
For group-ring coefficients this belongs to \(D_{\mathbb C}(W)\) by [Gram elimination](Yin_C_A0132_v1.md#argument).
Its trace norm is the first moment in (4), and its operator norm is \(\sup_{i\in F}|i|\), allowing infinity.

### A rational unitary from one projection

If 1 fails, [the range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) supplies a finitely generated torsion-free \(H\) and a projection \(p\in D_{\mathbb Q}(H)\) of trace \(1/2\), even from an irrational initial nullity.
Use the restricted wreath product \(W:=H\wr\mathbb Z\), generated by an origin copy and the shift \(S\).
It is torsion-free by projection to the shift and torsion-freeness of the base.
Subgroup inclusions preserve traces and actual inverses by [right-coset replication](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

Write \(p_j:=S^{-j}p_0S^j\) for copies of \(p\), \(q_j:=1-p_j\) and \(e:=q_{-1}p_0\).
Use the [binary cell representation](Yin_C_A0177_v2.md#binary-cells-in-the-indicated-representations).
Let \(e_{n,m}\) select a start with successive runs \(1^n0^m\) before the next start, \(n,m\ge1\).
Their orthogonal sums satisfy
\[
    e_n:=\sum_{m\ge1}e_{n,m},\qquad \sum_{n\ge1}e_n=e,\qquad
    \tau(e_{n,m})=2^{-n-m-2},\qquad \tau(e_n)=2^{-n-2}.
\]
The extra two bits are the preceding zero and following one.

For an independent cyclic generator \(u\), put
\[
 B_u:=S(p_0u+q_0),\qquad Z_u:=eB_u(1-(1-e)B_u)^{-1}e,\qquad
 U_0:=1-e+Z_1^* Z_u=1-e+\sum_{n\ge1}e_n u^n .                  \tag{8}
\]
Here \(Z_1\) uses the trivial weight.
The [weighted motion formula](Yin_C_A0177_v2.md#weighted-motion-from-one-start-to-the-next) gives the inverse on finite cells and the last equality.
The motion stops just before the next start, and the unweighted adjoint returns to the original start.
All gates in (8) use only rational scalars, adjoints and actual inverses, and \(U_0\) is unitary.
By (6) it violates 3.

For (3) take \(Q=1-(1-e)B_u,\ B=e,\ C=Z_1^*eS q_0,\ D=1-e\).
Indeed \(eS p_0=S q_0p_1p_0=0\), so \(C\) has height zero and \(Q_+=-S p_0\) has rank \(1/2\).
Also \(Q_-=0\) and \(Q(1)\) is an affiliated unit by the same cell argument.
Thus (7) gives \(M=\sum_{n\ge1}n e_n\in D_{\mathbb Q}(W)\).
It has the stated distribution, with all moments finite.

Every allowed input in the window can be approximated by keeping \(1-e\) and only the cells with \(n+m\) bounded in its individual height components.
On such inputs \(Q^{-1}e\) acts by a finite sum of successive steps from the start.
Along a cell of first run length \(n\) the heights added range from zero to \(n\), so every state stays in the window whenever \(\ell+n<N\).
The approximations are therefore lifted Hilbert inputs, proving equality in the upper bound on \(d_N\).
Substitution gives
\[
     d_N=\tfrac34N+\sum_{1\le n<N}(N-n)2^{-n-2}
         =N-\tfrac12+2^{-N-1}.
\]
This proves (5) after height-zero elimination over \(\mathbb QW\).
Duplicating the state equations with the same input and subtracting the two identical outputs from each other before adding \(x\) gives \(U=1\).
The two lifts must agree by injectivity, so the window dimensions are unchanged.

### Rank approximation on promised expressions

For any finite defined rational expression over \(\mathbb QJ\), including a rectangular one, the [block recursion](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) computes a group-ring matrix \(A\) and a square affiliated-unit pivot of size \(l\) such that the rank is \(\operatorname{rk}_J A-l\).
With \(h\) columns in \(A\) choose a positive rational \(c>\|A\|^2\) by summing absolute coefficients, squaring and adding one.
Then
\[
 h-(\operatorname{Tr}_h\otimes\tau_J)((I_h-c^{-1}A^*A)^m)
                 \ \uparrow\ \operatorname{rk}_J A .
\]
This follows by spectral calculus, and every term is computed by finitely many calls to \(B_J\).
Thus nonvanishing is semidecidable uniformly on defined expressions.
For a projection and its complement the two ranks sum to the known size, so waiting until the two lower bounds leave a sufficiently short interval gives a uniform approximation.
This proves the necessity in the oracle assertion for (2).
Under 1 the two scalar ranks for \(\pi_k\) are integers by elimination, so waiting for either lower bound to exceed \(1/2\) decides vanishing.
This proves \(1\Rightarrow2\).
A one-sided rank approximation alone gives no such stopping rule for arbitrary integer matrix nullities.

### Encoding by a single conjugation

For \(A\subseteq\mathbb Z^2\) with \((0,k)\notin A\) for \(k\ge0\), use the [solvable group](Yin_C_A0177_v2.md#the-solvable-direct-factor-for-a-prescribed-set) \(L_{2,A}\).
Write \(u,s\) for the first and second translations, \(y,z\) for the origin generators and \(d\) for the infinite-order central generator.
Its base has two finitely supported integer arrays and one central integer.
The cross term on multiplying arrays is \(\sum_{i,j}a_i b_j'\mathbf1_A(i-j)\).
The simultaneous shifts preserve this form, and the base is torsion-free of nilpotency class at most two.
The extension by \(\mathbb Z^2\) is finitely generated, torsion-free and solvable of derived length at most three, with
\[
          [s^k u^i y u^{-i}s^{-k},z]=d^{\mathbf1_A(i,k)} .       \tag{9}
\]
In \(J_A:=W\times L_{2,A}\) use any \(U\) of the height test by inclusion of \(W\times\langle u\rangle\).
It commutes with \(s\) and the original commutators with \(y\) are trivial by (9).
The same orthogonality calculation as (6) gives
\[
     Y=\sum_i R_i u^i y u^{-i},\qquad
     \pi_k=\sum_i\mathbf1_A(i,k)R_i,\qquad
     \tau(\pi_k)=\sum_i\mu_i\mathbf1_A(i,k).                     \tag{10}
\]
To verify the middle equality multiply by \(d-1\) and use (9) on each summand.
The bilateral shift of \(d\) on each coset has trivial fixed space, so \(d-1\) has an affiliated inverse.
In particular the projections in (10) lie in \(D_{\mathbb Q}(J_A)\).

On each nonzero \(R_i\) the triple \(s,Y,z\) acts by the corresponding group triple \(s,u^i y u^{-i},z\) in the second factor.
That factor acts faithfully on each such summand of the tensor product.
Thus \(\Gamma\) embeds in the product of those copies of \(L_{2,A}\), proving the solvability and torsion assertions.

For any oracle \(B\), let \(B'\) consist of the indices \(k\) for which machine \(k\) with oracle \(B\) halts on input \(k\), counting steps from one.
If \(F\) is infinite, take \(B=B_W\) and let \((i,k)\in A\) exactly when \(k\ge0\) and this machine halts within \(|i|\) steps.
Membership in \(A\) is decidable relative to \(B_W\).
The finite array operations and the copy of \(W\) show \(B_{J_A}\equiv_T B_W\).
Since \(|i|\) is unbounded on \(F\), (10) gives \(\pi_k=0\) exactly for \(k\notin B_W'\).
This requires no effective listing of \(F\).

The zero indices cannot be enumerable relative to \(B_{J_A}\).
Otherwise dovetailing that enumeration with halting would decide \(B_W'\) relative to \(B_W\).
A machine using this decision on its input to loop for a positive answer and halt for a negative one contradicts the decision at its own index.
By (1) the displayed commutator words thus compute the jump with a word-problem oracle for \(\Gamma\).
Conversely, inequality of any word to one in \(\Gamma\) is semidecidable relative to \(B_{J_A}\) by rank approximation on the word minus one.
A single jump query decides it by taking the index of the search program ignoring its input.
Thus \(B_\Gamma\equiv_T B_W'\).

### Two generators preserving the central element and the word problem degree

We adapt the [two-generator embedding](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) to keep \(d\) central.
Put \(Z:=\langle d\rangle\) and take a fixed ordered generating list \(h_1,\ldots,h_m\) of \(J_A\), including \(d\).
Set
\[
 V:=J_A *_Z (Z\times F(a,b)),\qquad
 f_0:=b,\quad g_0:=a,\quad
 f_i:=a^{-i}ba^i,\quad g_i:=h_i b^{-i}ab^i\quad(1\le i\le m).
\]
The projection onto \(F(a,b)\) killing \(J_A\) maps each list to a free basis of its image subgroup.
For the first list, collecting consecutive powers at equal indices leaves nonzero intervening powers of \(a\) between powers of \(b\).
For the second use the exchanged letters.
The lists therefore freely generate in \(V\) and their subgroups meet \(Z\) trivially.
Since \(Z\) is central in \(V\), matching these bases and fixing \(Z\) defines an isomorphism of their direct products with \(Z\).
Form the HNN extension \(J\) with \(t^{-1}f_i t=g_i\) and \(t^{-1}dt=d\).

The [amalgam and HNN normal forms](Yin_C_A0377_v3.md#normal-form-source) give both embeddings.
Finite-order elements in either construction are conjugate into a vertex group since a finite cyclic action without inversions fixes a vertex of the [Bass–Serre tree](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
Indeed the hull of a finite orbit is a finite tree whose center is a vertex or an edge.
Thus \(J\) is torsion-free and \(d\) stays central.
Since \(a=t^{-1}bt\) and \(h_i=t^{-1}f_i t b^{-i}a^{-1}b^i\), \(b,t\) generate \(J\) with fixed words independent of \(A\).

The word problem of \(J_A\) decides membership in \(Z\) there.
Indeed \(J_A/Z\) has the \(W\) factor and the semidirect product of the two arrays by translations with the cross term removed.
One can decide its word problem with \(B_W\) and, for an element in \(Z\), find its exponent by testing successive signed integers using \(B_{J_A}\).
Amalgam reduction therefore decides equality in \(V\) and membership in \(Z\) with exponents.
For either HNN subgroup first project to \(F(a,b)\).
In the first case a reduced word in the image has total \(a\)-exponent zero and each run of \(b\) occurs with prefix \(a\)-exponent \(-i\) for \(0\le i\le m\).
These conditions also suffice by multiplying the corresponding powers of \(f_i\).
Exchange the letters for the second list.
Lift the recovered word in the designated basis and test the discrepancy for membership in \(Z\).
This gives the exact subgroup membership and rewriting needed to remove either kind of Britton pinch.
After finitely many removals a reduced word with a stable letter is nontrivial, and the remaining base case is decidable in \(V\).
We obtain \(B_J\equiv_T B_{J_A}\), the reverse reduction using the fixed words.

The inclusion preserves all actual inverse identities, traces and words among the rational unitaries.
Thus any infinite-support example with torsion-free \(W\) violates even the restricted test 2.
Together with (8) and the positive implications this gives both equivalences.

### Uniform sequences and a positive integral template

For (8), formula (10) gives \(4\tau(\pi_k)=\sum_{n\ge1}2^{-n}\mathbf1_A(n,k)\).
Arbitrary binary columns realize any sequence, using all ones for \(1\).
For uniform computability, ordinary choices of binary digits at dyadic thresholds can require a decision of exact equality.
We use a single modified expression covering both assertions.

The bit \(p_{-2}\) is independent of every \(e_n\), whose event uses only positions from \(-1\) through \(n\).
Put
\[
      U:=1-e+e(p_{-2}u^{-1}+q_{-2})U_0^2 .
\]
It is unitary, with coefficients \(e_np_{-2},e_nq_{-2}\) at \(2n-1,2n\), each of trace \(2^{-n-3}\), and \(1-e\) at zero.
For column \(k\) include in \(A\) the first \(j_{n,k}\in\{0,1,2\}\) of these two positions at level \(n\), taking the odd one first.
Then
\[
                 4\tau(\pi_k)=\sum_{n\ge1}j_{n,k}2^{-n-1}.
\]
Start at \(x=r_k\in[0,1]\).
At each step approximate the current \(x\) within \(1/16\) and choose \(j=0,1,2\) according as the approximation is below \(3/8\), between \(3/8\) and \(5/8\) inclusive, or above \(5/8\).
The three choices ensure respectively \(x\in[0,1/2],[1/4,3/4],[1/2,1]\).
The new remainder \(2x-j/2\) stays in \([0,1]\), so iteration gives the expansion with error at most \(2^{-N}\) after \(N\) levels.
At step \(n\) the remainder is affine in \(r_k\) with slope \(2^{n-1}\), so finite precision in the original sequence suffices uniformly.

For an \(X\)-computable sequence with \(B_H\le_T X\), include also \((-1,k)\in A\) exactly for \(k\in X\) and leave all other unused positions empty.
This does not change (10).
Now \(B_W\equiv_T B_H\) by finite lamp normal form and the origin embedding.
The array law gives \(B_{J_A}\le_T X\) and (9) at \(i=-1\) gives the reverse reduction.
For the jump example take \(X=B_H\) and select both positions at level \(n\) precisely if machine \(k\) first halts at step \(n\) with oracle \(B_H\) on input \(k\).
This gives \(r_k=2^{-n}\) there and zero for nonhalting.
The first \(N\) steps already give precision \(2^{-N}\).
The same commutator and semidecision arguments give \(B_\Gamma\equiv_T B_H'\).

Finally apply [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) to four copies of \(1-\pi_k\), treating \(s^k\) as the letter \(v\).
The bordered matrix has Schur complement \(I_4-P\), where \(P:=\operatorname{diag}(\pi_k,\ldots,\pi_k)\) has size four.
Its lower equation is \(B_0 x+L_0 w=0\) with an actual invertible pivot.
After substitution of the fixed words in \(b,t\), clear rational coefficients by one fixed positive integer to obtain \(T\).
The pivot contributes no nullity and taking the adjoint square leaves the kernel unchanged, proving (2).
In affiliated columns this kernel is the image of
\[
      Z_0:=\binom{I_4}{-L_0^{-1}B_0}P .
\]
Its right support is \(P\), so its range projection is \(Z_0(Z_0^*Z_0+I_4-P)^{-1}Z_0^*\).
The inverse exists by the support identity and has rational-closure entries by Gram elimination.
No validity of a pivot over the abstract free group is required.

## Scope, sources and next test

This project deduction develops the two tests proposed for Yin in the December 12, 2026 working draft on a rational conjugation and the word problem.
The [range theorem](Yin_C_A0248_v2.md#statement) already realizes prescribed countable sets.
Here the order of the values is specified by one varying exponent, and the degree assertions concern a promised projection formula.
No decidable word problem for the seed, uniform algorithm for checking arbitrary inverse gates or decision procedure for all integral matrices follows.

The search on 2026-12-12 UTC concerned oracle computation of kernel dimensions, embeddings, cyclic support and window stabilization.
The [public repository index](../../intake/reuse-repositories.md) and same-day Topic check supplied no further mathematical input.
The comparison with [Grabowski, arXiv:1202.1162v2, pp. 3–4](../literature/pdf/Gra15b--arxiv-v2.pdf#page=3) uses Theorem 2 on undecidability for the cube of the binary lamplighter group.
Proposition 3 assumes finite presentation, soficity, bounded orders of finite subgroups, decidable word problem and the Atiyah conjecture.
Remarks 4(2) allow a word-problem oracle.
[Löh and Uschold, arXiv:2202.03159v4, p. 2](../literature/pdf/LU23--arxiv-v4.pdf#page=2) give right-computability of integral matrix nullities in Theorem 1.1 and effective approximation with a determinant-class certificate in the square setting of Theorem 1.2.
Their [Proposition 3.10, p. 10](../literature/pdf/LU23--arxiv-v4.pdf#page=10) uses the diagonal jump.
The search on two-generator embeddings and Turing degree located [Boone and Higman, printed p. 47, remark on Theorem IV.2, part (A)](../literature/pdf/BH74.pdf#page=7).
They point out degree preservation for the Higman–Neumann–Neumann embedding.
These passages were checked for comparison and attribution only.
The rank approximation, diagonal argument and adaptation fixing \(d\) are proved here.

The [height expansion](Yin_C_A0205_v1.md#realizing-the-height-expansion-faithfully) would also give finite support under the preceding-layer injectivity assumption.
Every character twist of the height fixes the conjugate and rotates its faithful series by the same character on each monomial, by the expansion on generators and uniqueness of inverses.
Hence only the constant term over \(K\) survives.
Its finite rational expression over \(K\) uses only a finitely generated subgroup.
The orthogonality argument gives (4) and (7) for arbitrary finitely generated \(W\).
[Surjectivity of Laurent evaluation](Yin_C_A0146_v1.md#statement) and [general full-row stabilization](Yin_C_A0136_v1.md#statement) already carry the full universal integrality problem.
The [mixed pencil](Yin_C_A0353_v1.md#a-mixed-pencil-with-no-two-sided-group-ring-denominator) also illustrates the limits of clearing denominators over the group ring.

Two possible approaches remain.
An enumeration relative to \(B_J\) of sound relations among the fixed rational constants and group letters, complete even just for the vanishing commutators in (1), would suffice by enumeration of finite derivations.
The [universal localization property](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) alone gives no such completeness for actual inverses.
Alternatively it suffices to prove boundedness in (7) at one legal point of each orthogonal realization under torsion-freeness.
Taking \(H=C_2\) and its averaging projection gives unconditional failures of both tests without torsion-freeness.
Thus even all finite moments and exact attainment of both window upper bounds cannot replace a group hypothesis.
The [different example with torsion](Yin_C_A0153_v1.md#statement) concerns bounds based on the number of group labels for vanishing orders.
The universal torsion-free question remains open.

## Assessment history

### Decision powers

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:14 |
| status | open |
| reason | The equivalences, degree assertions, window estimates and exact realizations await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, one ordered template, relative computability and the precise scalar and matrix bounds. |
| argument | [Argument](#argument) | Equations (1)–(10), spectral and window calculations, group embeddings, algorithms and inverse domains. |
| dependency | [Range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | A projection of trace one half over the rationals from any complex failure. |
| dependency | [Binary cells and translations](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Cell probabilities, actual weighted inverses and the two-dimensional solvable factor. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Bordered rank and positive integral realization on the actual domain. |
| dependency | [Linear pencils](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Height-independent input and output and elimination of constant rational coefficients. |
| dependency | [Constant fibers](Yin_C_A0132_v1.md#argument) | Almost-everywhere specialization, constant descent and Gram elimination. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and affiliated inverses. |
| dependency | [Window increments](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | Global dimension generated by window kernels. |
| dependency | [Two generators](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Basis construction adapted here to preserve a central element. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN embeddings and reduced-word tests. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and actions without inversions. |

### Decision reviewed-powers

| Field | Value |
| --- | --- |
| date | 2026-12-12T20:22 |
| status | proved |
| reason | I accept the proof, with orthogonal projection in (1) understood for each individual index. Distinct indices may give the same projection. Neither universal test has yet been settled. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both tests, one ordered template, relative computability and the precise scalar and matrix bounds. |
| argument | [Argument](#argument) | Equations (1)–(10), spectral and window calculations, group embeddings, algorithms and inverse domains. |
| dependency | [Range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | A projection of trace one half over the rationals from any complex failure. |
| dependency | [Binary cells and translations](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Cell probabilities, actual weighted inverses and the two-dimensional solvable factor. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Bordered rank and positive integral realization on the actual domain. |
| dependency | [Linear pencils](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Height-independent input and output and elimination of constant rational coefficients. |
| dependency | [Constant fibers](Yin_C_A0132_v1.md#argument) | Almost-everywhere specialization, constant descent and Gram elimination. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace and affiliated inverses. |
| dependency | [Window increments](Yin_C_A0136_v1.md#interval-overlap-and-the-trace-estimate) | Global dimension generated by window kernels. |
| dependency | [Two generators](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Basis construction adapted here to preserve a central element. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN embeddings and reduced-word tests. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex stabilizers and actions without inversions. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0337_v1.md#powers) | Both equivalences and restrictions, the matrix realizations, the oracle and fixed words, and the complete dependency and source scope. |

## Current assessment

[Selected decision](#decision-reviewed-powers)
