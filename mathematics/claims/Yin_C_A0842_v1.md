---
author: Yin
---

# Exactness and the limits of Fox elimination for the dyadic Baumslag–Solitar group

A delegated researcher for Yin developed these arguments on 20 December 2026 UTC for [A0009](../tasks/Yin_T_A0009_v1.md#contract) and [S52](../strategies/Yin_S_A0052.md#route).
The two generator variations and the commutator sum belong to adjoint complexes.
Eliminating a component has different meanings in them and depends on the operator ideal.

## Statement

Let \(G=\mathrm{BS}(1,2)=\langle b,t\mid tbt^{-1}=b^2\rangle\) with root generator \(b\) and stable letter \(t\), and use right multiplication on \(H=\ell^2(G)\).
In the [logarithmic coordinates (1)–(4)](#the-two-maps), write \(J(x,y)=0\) for the tangent equation, \(d\) for the inner column, \(d^*(X,Y)\) for the commutator sum and \(J^*\) for the Fox gauge column.
The following hold simultaneously in this group.

1. The [bounded gauge estimate](#bounded-fox-gap) (6) holds for every indicated periodic Lipschitz function and the indicated tail perturbations.
   It gives infinitely many independent obstructions modulo compacts among homogeneous cycles.
   The [rank-one example](#one-rank-one-output-with-both-obstructions) has both a positive gauge distance and no exact bounded stable-only solution.
   For an output supported by a unit vector on the stable line the latter solvability is equivalent to essential boundedness of its Fourier transform.
2. There is a [tangent with zero stable variation](#fixed-stable-letter) whose root is not an inner root modulo compacts and whose pair is at distance at least \(1/3\) from all inner pairs modulo compacts.
   For tangents modulo finite rank the root alone can always be approximated in essential seminorm by inner roots.
   The example requires logarithmic growth of the primitive norm, as in (11).
3. The [Hilbert–Schmidt tangent lift](#hilbert-schmidt-lift) from the stable component is a closed densely defined unbounded operator.
   For trace-class stable components the test (14) with the square summability condition is necessary and sufficient.
   The [rank-one examples](#rank-one-stable-variations-with-zero-orbit-sums) distinguish the orbit sums, Hilbert–Schmidt solvability and finite-rank solvability.
4. On arbitrary finite-rank pairs both complexes are [exact in degree one](#finite-rank-exactness) with unique primitives.
   The cyclic tensor tests (17)–(19) characterize finite-rank lifting and gauge elimination, with no uniform bound on the rank loss.
   The [Hilbert–Schmidt closures](#normal-operator) and exact inverse moment test are (20)–(21).
   On [affiliated columns](#the-affiliated-comparison) the stable tangent lift and root gauge elimination are always uniquely solvable for the respective prescribed components.
5. The [compact examples](#compact-inputs-and-exact-elimination-modulo-finite-rank) include a homogeneous cycle in every Schatten class of exponent greater than two which is a norm limit of finite-rank gauges but does not permit exact bounded gauge elimination even with trace-class residual.
   It can be added to a lift of a rank-one projection with the same obstruction, for which there is no bounded stable-only realization of the output.

## Argument

### The two maps

Put \(G=\langle b,t\mid tbt^{-1}=b^2\rangle\), \(H=\ell^2(G)\), and let \(\rho_g\delta_h=\delta_{hg}\) as in [C131 v4](Yin_C_A0131_v4.md#statement).
Let \(\lambda_g\delta_h=\delta_{gh}\), \(\Omega=\delta_e\), and \(P_\Omega=\Omega\Omega^*\).
Use \(\mathcal F(H)\) for bounded finite-rank operators and \(\mathcal K(H)\) for compact operators.
For \(0<p<\infty\), \(\mathcal S_p(H)\) consists of the compact operators with singular values in \(\ell^p\), with the corresponding norm or quasi-norm.
Write
\[
 U=\rho_{b^{-1}},\quad V=\rho_{t^{-1}},\quad
 A=\operatorname{Ad}_U,\quad B=\operatorname{Ad}_V.
\]
Thus \(VUV^{-1}=U^2\) and \(BAB^{-1}=A^2\).
Use the complex-linear upper triangular derivations considered in [L110 v6, Proposition 2](../ledger/Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification) with logarithmic coordinates \(D(U)=xU,\ D(V)=yV\).
For an operator ideal, only the upper right entry is required to lie in the ideal, with both diagonal representations in \(\mathcal B(H)\).
Differentiating \(VUV^{-1}U^{-2}\) gives the tangent equation \(J(x,y)=0\), where
\[
 dK=((A-I)K,(B-I)K),\qquad
 J=(B-I-A,\ I-A^2).
 \tag{1}
\]
Indeed the contributions are \(y,Bx,-A^2y,-(I+A)x\), respectively.
The column \(d\) comes from the inner derivation \(D(a)=aK-Ka\), so \(Jd=0\) on all the operator spaces below.
The adjoints on \(\mathcal S_2(H)\), also the transposes for the bilinear pairing \(\operatorname{Tr}(xy)\) with one factor of finite rank, have the following formulas on all bounded operators.
Here \(\operatorname{Tr}\) is the usual trace on \(\mathcal B(H)\).
\[
 P=B^{-1}-I-A^{-1},\qquad Q=I-A^{-2},\qquad
 J^*K=(PK,QK),\qquad
 d^*(X,Y)=(A^{-1}-I)X+(B^{-1}-I)Y.
 \tag{2}
\]
In particular
\[
 d^*(X,Y)=[\rho_b,XU]+[\rho_t,YV],\qquad
 (PK)U=\rho_t(KU^2)\rho_{t^{-1}}-\rho_b(KU^2)-(KU^2)\rho_b .
 \tag{3}
\]
The second equality uses \(V^{-1}U^2V=U\).
Thus the first component of a Fox gauge changes the root coefficient by exactly the expression in S52, with the invertible change of variable \(K\mapsto KU^2\).
The second component is essential for preserving \(d^*\), since \(d^*J^*=0\).
In particular eliminating the root coefficient of \((X,Y)\) by a bounded Fox gauge modulo finite rank means finding \(K\in\mathcal B(H)\) such that \(X-PK\in\mathcal F(H)\), with \(Y-QK\) the remaining coefficient.
Here \(I\) denotes the identity map on the coefficient space.

All finite sums of gauges from Laurent polynomial relations in this marking factor through (2).
Indeed in the Laurent group presentation the kernel of evaluation is the two-sided ideal generated by \(r=tbt^{-1}b^{-2}-1\).
The group representation used here is faithful on the group algebra by its action on \(\delta_e\), and using inverses identifies this presentation with that of the opposite algebra.
It is still faithful modulo finite rank, since any nonzero group-ring element has infinitely many translates of its finite support that are pairwise disjoint, giving infinitely many orthogonal nonzero images of basis vectors.
At the given representation, differentiating \(\sum_i a_i r c_i\) gives \(\sum_i a_i(U,V)J(x,y)c_i(U,V)\), since the terms containing the value of \(r\) vanish.
Transposing under the trace gives \(J^*\) applied to a sum of left and right translates of the test operator.
For the original variables \(D(\rho_b)=-U^{-1}x,\ D(\rho_t)=-V^{-1}y\), so pairing against \(XU,YV\) changes the common sign only.
The transpose identities extend to bounded gauge parameters by testing against finite-rank variations.
All these maps preserve the finite-rank ideal \(\mathcal F(H)\), so (1) and (2) also make sense in the algebraic quotient \(\mathcal B(H)/\mathcal F(H)\).

Identify \(G\) with \(D_0\rtimes\mathbb Z\), \(D_0=\mathbb Z[1/2]\), via
\[
 (a,n)(c,m)=(a+2^nc,n+m),\qquad b=(1,0),\quad t=(0,1).
\]
Indeed the inverse map sends \((p/2^j,n)\) to \(t^{-j}b^pt^jt^n\) for \(j\ge0\).
The defining relation makes this independent of \(j\), the first factors multiply by addition upon taking a common denominator, and conjugation by \(t\) doubles that coordinate.
The unitary \(\delta_g\mapsto\delta_{g^{-1}}\) turns \(U,V\) into left translations by \(b,t\).
Use these coordinates henceforth.
On the diagonal entries of an operator the two inverse conjugations act by
\[
 (A^{-1}h)(a,n)=h(a+1,n),\qquad
 (B^{-1}h)(a,n)=h(2a,n+1).
 \tag{4}
\]
The diagonal map is contractive in operator norm and sends compact operators to \(c_0(G)\) because the coordinate vectors converge weakly to zero at infinity.

<a id="bounded-fox-gap"></a>
### A positive distance from all bounded Fox gauges

For any Lipschitz function \(f:\mathbb R/2\mathbb Z\rightarrow\mathbb C\), consider the scalar function
\[
 k(a,n)=2^nf(2^{-n}a).
\]
We apply finite differences pointwise to this possibly unbounded function.
The two diagonal operators \(X_f,Y_f\) with respective entries \(Pk,Qk\) are bounded, since
\[
 (Pk)(a,n)=k(a,n)-k(a+1,n),\qquad
 (Qk)(a,n)=k(a,n)-k(a+2,n)
 \tag{5}
\]
by \(k(2a,n+1)=2k(a,n)\).
Their norms are at most \(\operatorname{Lip}(f)\) and \(2\operatorname{Lip}(f)\).
The pointwise identity \(d^*(X_f,Y_f)=0\) follows from (2) and (4).

For every bounded \(S\) whose diagonal tends to zero as \(a\rightarrow+\infty\) at each fixed \(n\), we have
\[
 \operatorname{dist}_{\|\cdot\|}
 \bigl(X_f+S,\ P\mathcal B(H)+\mathcal K(H)\bigr)
 \ \ge\ \tfrac12\sup_{u,v\in\mathbb R}|f(u)-f(v)|.
 \tag{6}
\]
Thus even operator-norm approximation in the quotient by compacts fails for nonconstant \(f\).
Taking \(S=0\) gives a linear injection of the Lipschitz functions modulo constants into the obstruction space
\(\mathcal B(H)/\overline{P\mathcal B(H)+\mathcal K(H)}^{\|\cdot\|}\) by first coordinates of actual homogeneous cycles.

To prove (6), fix \(K\in\mathcal B(H)\), \(C\in\mathcal K(H)\), and put \(E=X_f+S-PK-C\).
Write \(h,e\) for the diagonals of \(K,E\), respectively, and \(w=\operatorname{diag}(C-S)\).
For \(Z=Q(k-h)\), equations (2) and (5) give
\[
 (B^{-1}-I)Z=(I-A^{-1})P(k-h)=(I-A^{-1})(e+w).
 \tag{7}
\]
Choose dyadic \(u<v\) and an integer \(N\ge1\) such that \(L=(v-u)2^{N-1}\) is a positive integer.
For \(s=2m+u+2^{1-N}j\), \(0\le j<L,\ 0\le m<M\), sum (7) along \((2^is,i)\), \(0\le i<N\).
The left side telescopes to \(Z(2^Ns,N)-Z(s,0)\).
At level \(N\) the sum over \(j\) telescopes in the difference \(Q\), with step \(2\) in the first coordinate, giving
\[
 \sum_{j=0}^{L-1} Z(2^Ns,N)
 =2^N(f(u)-f(v))-h(2^N(2m+u),N)+h(2^N(2m+v),N).
\]
At level zero the sum over \(m\) telescopes for each fixed \(j\) and has modulus at most \(2\|k(\cdot,0)-h(\cdot,0)\|_\infty\).
At level \(i\) the shift \(a\mapsto a+1\) displaces the \(j\) index by \(2^{N-1-i}\).
Hence the sum of the \(e\) differences for that level and fixed \(m\) has modulus at most \(2\cdot 2^{N-1-i}\|E\|\), by cancellation on the overlapping parts of the two integer intervals.
The same bound holds when they are disjoint because each interval then has length at most \(2^{N-1-i}\).
For fixed \(N\), all the \(w\) contributions converge to zero as \(m\rightarrow\infty\), by the assumed positive-tail condition.
Summing, dividing by \(M\), and letting \(M\rightarrow\infty\) gives
\[
 2^N|f(u)-f(v)|\le 2\|K\|+2(2^N-1)\|E\|.
\]
Now let \(N\rightarrow\infty\) with \(u,v,K,C\) fixed, and use continuity and dyadic density.
This proves (6) without any uniform bound on the primitives in a putative approximating family.

### One rank-one output with both obstructions

Take \(f(s)=\operatorname{dist}(s,2\mathbb Z)\) so the lower bound in (6) is \(1/2\).
Let \(H_t=\ell^2(\langle t\rangle)\), let \(\xi\in H_t\) be a unit vector, and put \(R=\xi\xi^*\).
Choose \(\xi\) with Fourier transform \(\widehat\xi\in L^2(\mathbb T)\setminus L^\infty(\mathbb T)\) in the basis \(\delta_{t^n}\mapsto z^n\) with normalized Haar measure, for instance a normalized multiple of \(|1-z|^{-1/4}\).
The series
\[
 S=-\sum_{j=0}^{\infty} A^{-j}R
\]
converges strongly to the negative of a projection since the ranges lie on the disjoint sets \(b^{-j}\langle t\rangle\).
Its diagonal vanishes for \(a>0\), and \((A^{-1}-I)S=R\).
Thus
\[
 d^*(X_f+S,Y_f)=R,\qquad
 \operatorname{dist}_{\|\cdot\|}(X_f+S,P\mathcal B(H)+\mathcal K(H))\ge\tfrac12 .
 \tag{8}
\]
Both generator contributions are present, since at \((0,0)\) the two values of \(Pk\) at consecutive points are \(-1,1\), giving \((A^{-1}-I)Pk=2\) there.

Even if one permits arbitrary changes of the pair that preserve the output exactly, no bounded stable-letter coefficient alone can produce \(R\).
Indeed \(R=(B^{-1}-I)T\) would give
\[
 \left\|\sum_{j=0}^{N-1}B^{-j}R\right\|\le 2\|T\|\qquad(N\ge1).
 \tag{9}
\]
Such a bound forces \(\widehat\xi\in L^\infty\).
To see this, the sum is the product of the synthesis operator with columns \(V^{-j}\xi\) and its adjoint.
The norm bound therefore gives
\(\|p\,\widehat\xi\|_2^2\le2\|T\|\|p\|_2^2\) first for polynomials in \(\bar z\) and then for all Laurent polynomials by multiplication by a monomial of modulus one.
Approximate the indicator of any measurable set in \(L^2\) by Laurent polynomials and take an almost everywhere convergent subsequence.
Fatou's inequality yields the same bound on indicators, proving the assertion.
Conversely, an essentially bounded Fourier transform gives the uniform bound on positive partial sums by the same synthesis estimate.
Their strong limit exists by monotone convergence of bounded positive operators, and its negative solves the equation.
Thus the obstruction to the single-letter representation of these \(R\) is exact.
It also excludes convergence against all finite-rank tests by a family \((B^{-1}-I)T_\eta\) with uniformly bounded \(\|T_\eta\|\), since the estimate (9) passes to weak operator limits for each fixed \(N\).

The two conclusions in (8) and (9) are logically distinct.
For \(S\) alone, removing the finite-rank summand \(-R\) changes its boundary from \(R\) to \(A^{-1}R\), whose \(V^{-j}\)-translates have orthogonal ranges because they are supported on the distinct lines \(a=-2^{-j}\).
That modified output has a bounded stable-letter solution.
A lone pole test would therefore leave open the effect of finite-rank changes and of the coupled Fox relation.
The positive distance (6) supplies the missing obstruction for the pair (8).
It says nothing about eliminating by arbitrary homogeneous cycles modulo finite rank, where the class of any pair with finite-rank output is itself a cycle.
Nor does a single scalar pairing with \(R\) determine equality of the outputs.

<a id="fixed-stable-letter"></a>
### A tangent with fixed stable letter

Now consider the tangent equation \(J(x,y)=0\).
A nonzero \(x\) with \(y=0\) can be produced just by taking \(d\) of the projection onto \(H_t\).
Its first coordinate is the difference of projections onto the orthogonal subspaces \(UH_t\) and \(H_t\), so survives modulo compacts.
This first test gives an inner tangent only.

For a stronger example define \(\ell(s)\), \(s\in D_0\), to be the least number of signed powers \(2^j\), \(j\in\mathbb Z\), summing to \(s\), allowing the empty sum.
Then \(\ell(2s)=\ell(s)\) and \(|\ell(s+2^j)-\ell(s)|\le1\).
We will use
\[
 q_N=1+4+\cdots+4^{N-1},\qquad \ell(q_N)=N .
 \tag{10}
\]
In a shortest expression there cannot be two terms of the same absolute value, since equal signs allow a carry and opposite signs cancel.
In an expression of this form for an integer there cannot be a negative exponent, since the least exponent would be detected in the reduced denominator.
Thus
\(\ell(2r+1)=1+\min\{\ell(r),\ell(r+1)\}\) for integers \(r\), by examining the sign of the unit term and using the converse construction.
Consequently \(\ell(4r+1)=1+\ell(r)\), since \(\ell(2r+1)\ge\ell(r)\).
This proves (10).

Set \(p(a,n)=\ell(2^{-n}a)\).
The diagonal differences
\[
 x=(A-I)p,\qquad y=(B-I)p=0
\]
define bounded operators with \(\|x\|=1\).
The identity \(J(x,0)=0\) holds pointwise.
No bounded \(K\) satisfies \(x=(A-I)K\) modulo compacts.
Indeed, for \(E_b=x-(A-I)K-C_b\) with \(C_b\) compact, sum the diagonal entries from \(a=1\) to \(q_N\) at level \(n\).
The \(p\) difference has modulus \(N\) by (10), and the \(K\) endpoints contribute at most \(2\|K\|\).
Taking \(n\rightarrow+\infty\) for each fixed \(N\) removes all the compact terms and yields
\[
 N\le 2\|K\|+q_N\|E_b\|.
 \tag{11}
\]
In particular even if changes of the stable component are unrestricted, the root cannot be eliminated exactly by an inner tangent in \(\mathcal B(H)/\mathcal F(H)\).

If both components are tested, let \(E_t=-(B-I)K-C_t\) for compact \(C_t\).
Starting at \((0,n)\), take one left \(b\) step and then repeat two left \(t^{-1}\) steps and one left \(b\) step \(N-1\) times.
The coordinate \(2^{-n}a\), with \(n\) the current level, is fixed under \(t^{-1}\) and increases at the successive \(b\) steps by \(2^{-n_{\rm start}}4^j\), \(0\le j<N\).
The change of \(p\) is therefore \(N\).
On each \(b\) step use the first difference evaluated at the end of the edge with a minus sign, and on each \(t^{-1}\) step use the second difference at its start.
Summation and the same limit in the starting level give
\[
 N\le 2\|K\|+(3N-2)\max\{\|E_b\|,\|E_t\|\}.
\]
Thus this tangent is at distance at least \(1/3\) from all inner tangents modulo compact pairs in the maximum norm, even though its stable component vanishes.

There is a complementary approximation statement if one ignores how much the stable component changes.
In \(\mathcal B(H)/\mathcal F(H)\) use the seminorm \(\|\cdot\|_{\rm ess}\) from the quotient by compacts, and let bars denote classes modulo finite rank.
A tangent \((\bar x,\bar y)\) has associated cocycle \(c(g)=D(g)g^{-1}\), satisfying \(c(uv)=c(u)+\operatorname{Ad}_u c(v)\).
For \(q=2^N\), use \(b^q=t^Nbt^{-N}\) and the isometry of unitary conjugations to obtain
\[
 \left\|\sum_{i=0}^{q-1}A^i\bar x\right\|_{\rm ess}
 \le \|\bar x\|_{\rm ess}+2N\|\bar y\|_{\rm ess}.
\]
With \(\bar K_q=-q^{-1}\sum_{m=0}^{q-1}c(b^m)\) this gives
\[
 \|\bar x-(A-I)\bar K_q\|_{\rm ess}
 \le q^{-1}(\|\bar x\|_{\rm ess}+2N\|\bar y\|_{\rm ess}),
\]
by telescoping \(c(b^m)=\sum_{i=0}^{m-1}A^i\bar x\).
The same estimates hold in operator norm for exact bounded tangents.
For the example above, \(\|K_{2^N}\|\le N\) by decomposing each \(m<2^N\) into at most \(N\) powers of two and using \(y=0\).
Together with (11), this gives logarithmic growth of the least norm needed for root errors at most \(\varepsilon\) as \(\varepsilon\downarrow0\).
For the lower bound choose \(N=\lfloor\log_4(1/\varepsilon)\rfloor\) in (11), so \(q_N\varepsilon\le1\).
The coupled lower bound prevents interpreting this approximation as one that keeps the stable component fixed.

<a id="hilbert-schmidt-lift"></a>
### The Hilbert–Schmidt tangent as a closed graph

On \(\mathcal S_2(H)\) the conjugations act in the matrix entries indexed by \((g,gh)\) as the same left regular translation for every \(h\in G\).
For a matrix \(z\) put \(z_h(g)=\langle\delta_g,z\delta_{gh}\rangle\), with inner product linear in the second variable.
In each such orbit a tangent \((x_h,y_h)\) has a scalar primitive \(k_h\), possibly unbounded, satisfying
\[
 x_h=(A-I)k_h,\qquad y_h=(B-I)k_h .
 \tag{12}
\]
Here \(A,B\) denote the left regular actions on functions.
Indeed the exact cocycle \(c(g)=D(\lambda_g)\lambda_g^{-1}\) projects to a cocycle \(c_h\) in that orbit, and \(k_h(g)=c_h(g^{-1})(e)\) satisfies
\(k_h(u^{-1}g)=k_h(g)+c_h(u)(g)\).
This proves (12) and determines \(k_h\) up to an additive constant.

Suppose \(y\) is trace class, in particular allowing any finite-rank \(y\).
Then \(y_h\in\ell^1(G)\) for every \(h\), with norm at most \(\|y\|_{\mathcal S_1}\) by rank-one decomposition and Cauchy–Schwarz.
Write \(k_n(s)=k_h(2^ns,n)\) and \(y_n(s)=y_h(2^ns,n)\), suppressing \(h\).
Equation (12) becomes
\[
 y_n(s)=k_{n-1}(s)-k_n(s),\qquad
 x_h(2^ns,n)=k_n(s-2^{-n})-k_n(s).
 \tag{13}
\]
There are pointwise limits \(g_\pm\) of \(k_n\) as \(n\rightarrow\pm\infty\), with
\(\|k_n-g_\pm\|_{\ell^1(D_0)}\rightarrow0\) at the corresponding ends by the summable tails of \(y_n\).
The limits themselves need not belong to \(\ell^1\).

If \(x\) is Hilbert–Schmidt, the norm in \(\ell^2(D_0)\) of the second difference in (13) tends to zero at both ends.
With \(T_r g(s)=g(s-r)\), this implies
\(\|(T_{2^{-n}}-I)g_-\|_2\rightarrow0\) as \(n\rightarrow-\infty\).
For every \(r\in D_0\), \((T_r-I)g_-\in\ell^2(D_0)\), since \(r\) is an integer multiple of one of the steps in (13) and \(k_n-g_-\) is summable for every fixed \(n\).
Translating that fixed difference by \(2^{-n}\) makes it converge pointwise to zero as \(n\rightarrow-\infty\), while its distance in \(\ell^2\) from the original difference is at most \(2\|(T_{2^{-n}}-I)g_-\|_2\).
Every fixed difference therefore vanishes, and \(g_-\) is constant.
Now \(g_+-g_-\in\ell^1(D_0)\), and as \(n\rightarrow+\infty\) the steps \(2^{-n}\) again escape every finite subset of the discrete group \(D_0\).
For \(v\in\ell^2(D_0)\), \(\|(T_{2^{-n}}-I)v\|_2^2\rightarrow2\|v\|_2^2\) by approximating \(v\) by finitely supported functions.
Applying this to \(g_+-g_-\) gives \(g_+=g_-\).

Consequently for a prescribed trace-class \(y\) the following is an exact test.
Require
\[
 \sum_{n\in\mathbb Z} y_h(2^ns,n)=0
 \quad(h\in G,\ s\in D_0),\qquad
 k_n(s)=-\sum_{j\le n}y_h(2^js,j).
 \tag{14}
\]
Require also that the array \(k_n(s-2^{-n})-k_n(s)\) over all \(h,n,s\) be square summable.
The preceding argument proves necessity after subtracting the constant in each orbit.
For sufficiency this array gives a Hilbert–Schmidt \(x\), and (12) proves \(J(x,y)=0\) entry by entry.
Uniqueness follows by applying the same argument to the difference with \(y=0\).
For \(y\) of finite matrix support, the sums vanishing already imply finite support of the array, because only finitely many \(h,s\) occur in (14) and each corresponding primitive vanishes outside a finite interval of levels.
For \(y=P_\Omega\) one sum is \(1\), so no Hilbert–Schmidt lift exists.

The entire Hilbert–Schmidt tangent is the graph of a closed, densely defined operator \(y\mapsto x\).
Indeed uniqueness for \(y=0\) makes it a graph, boundedness of \(J\) makes it closed, and its domain contains \((B-I)\mathcal S_2(H)\) by (1).
That range is dense because \(B^{-1}\) has no fixed vectors, each orbit of \(t\) being infinite.
The graph operator is unbounded even on inner tangents from rank-one primitives.
For \(\zeta_N=N^{-1/2}\sum_{j=0}^{N-1}\delta_{t^j}\), put \(K_N=\zeta_N\zeta_N^*\).
Then
\[
 \|(A-I)K_N\|_2^2=2,\qquad
 \|(B-I)K_N\|_2^2=2-2(1-1/N)^2 ,
\]
using orthogonality of \(H_t\) and \(UH_t\), and the overlap of the two consecutive stable-letter intervals.
For operators the subscript \(2\) denotes the Hilbert–Schmidt norm.

### Rank-one stable variations with zero orbit sums

For \(y=\xi\eta^*\) supported on \(H_t\times H_t\), the sums in (14) are exactly the correlations \(\sum_n\xi_n\overline{\eta_{n+j}}\) on \(h=t^j,\ s=0\), and zero elsewhere.
The correlations vanish whenever \(\widehat\xi\) and \(\widehat\eta\) have disjoint essential supports up to null sets, by Fourier orthogonality.
If an \(x\) exists, (14) gives a primitive supported on \(H_t\times H_t\), and its negative is the restriction of \(x\) to this block since the \(A\)-translate is supported on the disjoint block \(UH_t\times UH_t\).
Thus the primitive itself must be Hilbert–Schmidt, and \(x\) is finite rank exactly when this primitive is.
Under Fourier transformation the equation \(y=(B-I)K\) on this block forces its kernel to be
\[
 K(z,w)=\frac{\widehat\xi(z)\overline{\widehat\eta(w)}}{z\bar w-1}
 \quad\text{for almost every }(z,w)\in\mathbb T^2.
 \tag{15}
\]
Conversely a square-integrable kernel (15) gives \(x=(A-I)K\).
This is a test of the coupled tangent with one prescribed component, complementary to the single-coordinate commutator calculation in [L96, Proposition 3](../ledger/Yin_L_A0096_v1.md).

For indicators of two positive-length arcs separated by a positive distance, (15) is square integrable and has infinite rank.
Indeed if its rank were \(r\), almost all sections \(K(\cdot,w)\) would lie in one \(r\)-dimensional subspace by a finite-rank expansion.
Choosing \(r+1\) distinct such \(w\) in the second arc would give a linear dependence among \(1/(z\bar w-1)\) on the first arc.
Clearing denominators gives a polynomial vanishing on a set of positive measure, and evaluating it at each of the distinct poles forces all coefficients to vanish.
Thus a rank-one stable component has a Hilbert–Schmidt lift and no finite-rank lift.
For indicators of adjacent arcs \(0<\arg z<\delta\) and \(-\delta<\arg w<0\), \(0<\delta<\pi\), (15) fails to be square integrable, since the squared modulus dominates \((u+v)^{-2}\) for \(z=e^{iu},w=e^{-iv}\) and small positive \(u,v\).
Its integral over the square diverges, while the orbit sums still vanish.

<a id="finite-rank-exactness"></a>
### Exactness for arbitrary finite-rank pairs

Write \(\mathcal F=\mathcal F(H)\).
On this ideal both complexes are exact at the middle term, with unique primitives.
More precisely
\[
 \ker(J|_{\mathcal F^2})=d\mathcal F,\qquad
 \ker(d^*|_{\mathcal F^2})=J^*\mathcal F.
 \tag{16}
\]
The following proof works for arbitrary vectors in the finite-rank decompositions.

For \(W\in\{U,U^2,V\}\), put \(C_W=\operatorname{Ad}_W\), \(\Lambda=\mathbb C[z,z^{-1}]\) and \(L=\mathbb C(z)\).
Let \(H_W\) denote \(H\) as a \(\Lambda\)-module with \(z\) acting by \(W\), and let \(H'_W\) denote the conjugate space \(\overline H\) with \(z\) acting by \(\overline W^{-1}\).
The next direct calculation uses the cyclic balancing of [C131 v1](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) and the whole-space flatness argument of [C370 v4](Yin_C_A0370_v4.md#reflecting-injectivity-to-the-whole-hilbert-tensor).
Under \(\xi\otimes\bar\eta\mapsto \xi\eta^*\) one obtains
\[
 \mathcal F/(C_W-I)\mathcal F
 \ \cong\ H_W\otimes_\Lambda H'_W
 \ \hookrightarrow\
 (L\otimes_\Lambda H_W)\otimes_L(L\otimes_\Lambda H'_W).
 \tag{17}
\]
Indeed the relations \(W\xi\otimes\overline{W\eta}=\xi\otimes\bar\eta\) are exactly balancing for \(z\) upon changing the second variable.
Balancing then holds for all Laurent polynomials by iteration and linearity.
Each module is torsion-free since \(W\) is a direct sum of bilateral shifts, on each of which every nonzero Laurent polynomial acts injectively by Fourier transformation.
The same reasoning applies to \(\overline W^{-1}\).
Thus each module injects into its localization and is flat over the principal ideal domain \(\Lambda\), being a directed union of finitely generated free submodules.
Tensoring the two injections successively, using also flatness of the localizations, yields (17).
The last tensor product can be taken over \(L\) since any nonzero Laurent polynomial acts invertibly on both localized factors and its inverse therefore balances too.
Let \(\pi_W\) denote the resulting map from \(\mathcal F\) to the last space.

For \(W=U^r\), \(r=1,2\), the action \(B=V\otimes\overline V\) in (17) induces a semilinear endomorphism with scalar action \(\sigma(z)=z^2\).
In fact \(VW=W^2V\) and \(\overline V\overline W^{-1}=\overline W^{-2}\overline V\).
On a localized first factor \(V(\xi/p)=(V\xi)/\sigma(p)\) and likewise on the second factor.
These formulas are well-defined since \(\sigma\) is injective, and the same scalar action on both factors preserves the balancing relations.

We claim that this endomorphism has no nonzero vector \(w\) satisfying \(Bw=\lambda w\) for any \(\lambda\in\mathbb C^\times\).
Write such a vector as a sum of the least possible number \(m\) of simple tensors over \(L\).
The \(m\) first factors and the \(m\) second factors are each linearly independent over \(L\), since a dependence shortens the sum.
The span of the first factors is intrinsic, being the image of contraction against the algebraic dual of the second space.
The transformed expression for \(Bw=\lambda w\) still has the least possible length \(m\), so its first factors span this same space.
Consequently \(V\) preserves a nonzero finite-dimensional \(L\)-subspace of the first localization.
Clearing a denominator gives a nonzero \(\xi\in H\) in the subspace, and a dependence among \(V^j\xi\), \(0\le j\le m\), would imply
\[
 \sum_{j=0}^m p_j(U^r)V^j\xi=0
 \qquad(p_j\in\Lambda,\ \text{some }p_j\ne0)
 \tag{18}
\]
by clearing the finitely many denominators and using injectivity into the localization.

To rule out (18), first factor out the lowest power of \(V\) on the right so the constant coefficient is nonzero.
Consider the [cyclic window estimate in L110 v6, Proposition 5(2)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings) with kernel group \(D_0\), one row and one column, and exponent span \(d\).
Every diagonal block of the lower triangular compression to \(l>d\) consecutive levels starting at zero is a conjugate of the same nonzero Laurent polynomial in \(b^r\).
Each is injective on \(\ell^2(D_0)\) by the bilateral shift argument.
Successive substitution gives zero kernel on that compression.
The estimate bounds the group nullity by \(d/l\), which tends to zero.
Faithfulness of the group trace proves injectivity.
For clarity, the particular bound needed here follows also by compressing the full kernel projection to those \(l\) levels.
Its image satisfies the last \(l-d\) rows of the triangular system because those rows involve only these levels.
The resulting kernel has \(D_0\)-dimension at most \(d\), since projection onto the first \(d\) levels is injective there by the same substitution.
The compressed positive contraction has trace \(l\) times the group nullity by right translation of the trace vector, giving the stated bound.
This proves the claim without requiring surjectivity of \(\sigma\).

Now \(J(x,y)=0\) implies \(\pi_U(Bx)=2\pi_U(x)\).
The claim gives \(\pi_U(x)=0\), so \(x=(A-I)K\) with \(K\in\mathcal F\).
Subtract \(dK\) and apply injectivity of \(I-A^2\) on \(\mathcal S_2\) to the remaining second component.
For the dual equation, \(d^*(X,Y)=0\) implies
\[
 (I-B)Y=(I-A^{-2})BX
\]
after multiplication by \(B\).
Thus \(\pi_{U^2}(BY)=\pi_{U^2}(Y)\), and the claim gives \(\pi_{U^2}(Y)=0\).
The images of \(I-A^{-2}\) and \(A^2-I\) on \(\mathcal F\) coincide, so \(Y=QK\) for some \(K\in\mathcal F\).
Subtract \(J^*K\) and use injectivity of \(A^{-1}-I\) on \(\mathcal S_2\).
All these injectivities follow from the infinite translation orbits of the matrix entries, and the same fact gives uniqueness of the primitives.
This proves (16).

It follows that a finite-rank stable variation \(y\) has a finite-rank tangent lift exactly when \(\pi_V(y)=0\), and its root component is then unique.
Every nonzero rank-one \(y\) fails the test, since its image in (17) is a simple tensor of two nonzero vectors over a field.
For a finite-rank pair \((X,Y)\), exact elimination of \(X\) by a finite-rank Fox gauge is equivalent to
\[
 \pi_V(d^*(X,Y))=0 .
 \tag{19}
\]
Indeed this says precisely that the output equals \((B^{-1}-I)T\) for some finite-rank \(T\), and applying (16) to \((X,Y-T)\) gives the gauge.
Necessity follows from \(d^*J^*=0\).
For instance, \((P_\Omega,0)\) has output \(A^{-1}P_\Omega-P_\Omega\) supported on two distinct \(t\)-orbits of diagonal entries.
The sum over either orbit is nonzero, excluding even a Hilbert–Schmidt stable-only solution, since a telescoping difference of an \(\ell^2\) sequence with summable difference has zero sum on \(\mathbb Z\).

There is no uniform bound on the rank loss in the finite-rank tangent lift.
Take \(K_N=\sum_{j=0}^{N-1}B^jP_\Omega\), a projection of rank \(N\).
Then \(y=(B-I)K_N\) has rank two whereas \(x=(A-I)K_N\) has rank \(2N\) because its two projection ranges are orthogonal.
This also gives unbounded norm ratios \(\|x\|_{\mathcal S_p}/\|y\|_{\mathcal S_p}=N^{1/p}\) for every \(0<p<\infty\).

<a id="normal-operator"></a>
### The normal operator on Hilbert–Schmidt cycles

On \(\mathcal S_2(H)\) one has
\[
 \ker J=\overline{d\mathcal F}^{\,\mathcal S_2},\qquad
 \ker d^*=\overline{J^*\mathcal F}^{\,\mathcal S_2}.
 \tag{20}
\]
Indeed the two columns \(d,J^*\) are injective with orthogonal ranges.
On each orbit \((g,gh)\) their concatenation is a square injective matrix in the finite von Neumann algebra \(M_2(\mathcal N(G))\).
Its polar isometry has initial projection \(I_2\), so its final projection also has full trace and equals \(I_2\).
Thus the closures of the two ranges span the whole pair space on every orbit.
Density of \(\mathcal F\) gives (20).
In particular the finite-rank homogeneous cycles are dense among Hilbert–Schmidt cycles, even though (16) need not persist with the same exact ranges after changing ideals.

Write \(N=JJ^*\) and let \(J^*=W_0N^{1/2}\) be the polar decomposition.
By (20), \(W_0\) is a unitary from \(\mathcal S_2\) onto \(\ker d^*\).
For \(Z\in\ker d^*\) let \(\mu_Z\) be the spectral measure of \(N\) at \(W_0^*Z\).
Then
\[
 \begin{aligned}
 Z=J^*K\ \text{with }K\in\mathcal S_2
 &\ \Longleftrightarrow\quad
 \int_{(0,\|N\|]}\lambda^{-1}\,d\mu_Z(\lambda)<\infty,\\
 \|K\|_2^2&=\int_{(0,\|N\|]}\lambda^{-1}\,d\mu_Z(\lambda)
 \quad\text{when such }K\text{ exists}.
 \end{aligned}
 \tag{21}
\]
This follows by applying \(N^{-1/2}\) to \(W_0^*Z\), since \(N\) is injective.
Always \(J^*(N+\varepsilon I)^{-1}JZ\rightarrow Z\) in Hilbert–Schmidt norm as \(\varepsilon\downarrow0\), by the multipliers \(\lambda/(\lambda+\varepsilon)\).
The squared norms of the primitives \((N+\varepsilon I)^{-1}JZ\) increase to the integral in (21) by the multipliers \(\lambda/(\lambda+\varepsilon)^2\).
This gives a spectral metric for the lift on its domain.

The integral condition is genuinely restrictive.
In coordinates \((2^ns,n)\) take finite-rank diagonal \(K_{l,M}\) with entries
\[
 k_n(s)=\mathbf 1_{\{-l\le n\le1\}}\,2^{n-1}v_M(s),\qquad
 v_M(j/2)=\frac{(-1)^j}{\sqrt{2M+1}}\quad(-M\le j\le M),
\]
and \(v_M=0\) elsewhere.
Then \(\|K_{l,M}\|_2\ge1\), while
\[
 (Pk)_n(s)=k_{n+1}(s)-k_n(s)-k_n(s+2^{-n}),\qquad
 (Qk)_n(s)=k_n(s)-k_n(s+2^{1-n}).
\]
For every fixed integer shift the translates of \(v_M\) approach \(v_M\) in \(\ell^2\) as \(M\rightarrow\infty\), while the half-unit translate approaches \(-v_M\), by cancellation away from the endpoints.
Thus at fixed \(l\) all the displayed differences tend to zero in \(\ell^2\) except \((Pk)_{-l-1}=2^{-l-1}v_M\).
This gives
\[
 \lim_{l\rightarrow\infty}\lim_{M\rightarrow\infty}\|J^*K_{l,M}\|_2=0.
\]
Hence \(J^*\) is injective with nonclosed range, since a bounded bijection onto a closed range has a bounded inverse.
In particular (21) fails for some cycles even though all cycles are limits of finite-rank gauges.
Any equivalent Hilbert norm on the coefficient and pair spaces preserves the failure of closed range.

### Compact inputs and exact elimination modulo finite rank

The norm gap (6) vanishes automatically for compact root coefficients, since the finite-rank operators are norm dense in the compact operators.
There is nevertheless a single pair in every \(\mathcal S_p(H)^2\), \(p>2\), for which exact elimination by any bounded Fox gauge modulo finite rank is impossible and whose rank-one output has no bounded stable-only representative.
We give both parts of the construction.

#### A compact lift of the rank-one output

Use
\[
 \xi=c\sum_{j\ge0}(j+1)^{-3/4}\delta_{t^j},\qquad \|\xi\|=1,\quad c>0,\qquad
 R=\xi\xi^*,\qquad R_g=\lambda_g R\lambda_g^* .
\]
For \(\zeta_N=N^{-1/2}\sum_{l=0}^{N-1}\delta_{t^l}\),
\[
 \left\langle \zeta_N,\sum_{j=0}^{N-1}B^{-j}R\,\zeta_N\right\rangle
 =\frac{c^2}{N}\sum_{j=0}^{N-1}\left(\sum_{l=0}^{N-1}(j+l+1)^{-3/4}\right)^2
 \ge 2^{-3/2}c^2\sqrt N.
 \tag{22}
\]
Hence (9) is impossible.

For each \(n\ge0,\ 0\le a<2^n\) an integer, assign weight \(2^{-n}\) to the left \(t\) edge from \((a,n)\) to \((2a,n+1)\), and \(2^{-n-1}\) to the left \(b\) edge from that destination to \((2a+1,n+1)\).
Let \(Y_0\) be the sum of the \(t\) weights times \(R_g\) at their destinations \(g\), and \(X_0\) the corresponding \(b\) sum.
Only nonnegative integer horizontal coordinates \(a'\) occur.
Each gives a separate orthogonal block \(\ell^2(\{(a',j):j\in\mathbb Z\})\), since \(R_{(a',n')}\) is supported on that block.
At fixed \(a'\), only levels \(n'\ge1\) with \(2^{n'}>a'\) occur, with weights at most \(2^{1-n'}\).
Thus the block trace norms are \(O((1+a')^{-1})\) by summing a geometric tail.
The sums define positive operators in every \(\mathcal S_p\), \(p>1\), by summing the \(p\)-th powers of those bounds over blocks.
The corresponding finite-level sums converge in each such norm by the same bounds and convergence on each block.

The boundary \(d^*\) counts each weight positively at its source and negatively at its destination by covariance of \(R_g\).
At level \(n'\ge1\) an even vertex receives \(2^{1-n'}\) and sends out \(2^{-n'}\) twice.
An odd vertex receives and sends out \(2^{-n'}\).
The root sends out one unit.
Consequently \(d^*(X_0,Y_0)=R\).
For instance, truncating at level \(n'\) leaves terminal weights \(2^{-n'}\) on the \(2^{n'}\) mutually orthogonal horizontal blocks, so their sum tends to zero in operator norm.
Both diagonals vanish outside \(0\le 2^{-n}a<1\) because \(\xi\) uses only nonnegative \(t\) powers.
This flow extends the diagonal test in [L96, Proposition 4](../ledger/Yin_L_A0096_v1.md) to a vector with the divergent sums (22).

Already this pair forbids compact gauges eliminating the first component modulo finite rank.
In fact the resulting boundary would give \(R=(A^{-1}-I)F+(B^{-1}-I)T\) with \(F\) finite rank and \(T\) compact.
The second term would be trace class.
Its diagonal is absolutely summable and the sum along each \(t\)-orbit vanishes by telescoping the diagonal of \(T\), which tends to zero at both ends.
The first term also has trace zero by cyclicity, contradicting \(\operatorname{Tr}(R)=1\).

<a id="compact-cycles"></a>
#### Cycles excluding every bounded gauge

For \(N=1,2,\ldots\), put \(M=2^N\) and choose an even integer \(u_N>4\) with the intervals \([u_N-4,u_N+2M+6]\) pairwise disjoint, for instance \(u_N=2^{N+5}\).
Let \(f_N\) equal the triangular function \(f(s)=\operatorname{dist}(s,2\mathbb Z)\) on \([u_N,u_N+2M+2]\), and zero elsewhere.
It is still \(1\)-Lipschitz.
Form the finitely supported diagonal \(K^{(N)}\) by
\[
 k_n(s)=K^{(N)}(2^ns,n)
 =2^n(-1)^j f_N(s)
 \quad\text{for }s=j2^{-N},\ j\in\mathbb Z,\ 0\le n\le N,
 \tag{23}
\]
with zero entries otherwise.
For \(0\le n<N\), the sign is unchanged by the shift \(2^{-n}\), so \((Pk)_n\) has modulus at most one by the difference formula (5).
At \(n=N\) the sign flips and \(k_{N+1}=0\), so the terms \(-k_N(s)-k_N(s+2^{-N})\) again have modulus at most one in sum.
At \(n=-1\) only \(k_0\) contributes.
For \(Q\), the shift \(2^{1-n}\) preserves the sign at every level \(0\le n\le N\) of (23), giving a bound of two.
All these differences are supported within the enlarged intervals just chosen, at \(O((N+2)4^N)\) entries per box.

Define
\[
 (X_c,Y_c)=\sum_{N\ge1} N^2 2^{-N}J^*K^{(N)},\qquad
 (X,Y)=(X_0+X_c,Y_0+Y_c).
 \tag{24}
\]
Disjoint support and \(\sum_N (N+2)4^N(N^2 2^{-N})^p<\infty\) for \(p>2\) give convergence in every such Schatten norm.
Thus \(d^*(X_c,Y_c)=0\), \(d^*(X,Y)=R\), and the homogeneous correction is even an operator-norm limit of finite-rank Fox gauges.

Suppose \(X=PK+F\) for some bounded operator \(K\) and finite-rank \(F\).
For this argument write \(h,w\) for their diagonals.
In particular \(\|w\|_1\le\|F\|_{\mathcal S_1}\).
On the grid used below, \(Z=\operatorname{diag}(Y_c)-Qh\) obeys
\[
 (B^{-1}-I)Z=(I-A^{-1})w.
\]
Indeed \(d^*(X_c,Y_c)=0\) and the diagonal of \(X_0\) vanishes at all points used and their forward \(b\)-neighbors.
In the \(N\)-th box take
\[
 s=u_N+2m+2^{1-N}j,\qquad 0\le m<M,\quad 0\le j<2^{N-1}.
\]
As in (7), sum along \((2^is,i)\), \(0\le i<N\), and then over \(j,m\).
The absolute value of the entire right side is at most \(2\|w\|_1\), since all grid points are distinct and so are their forward \(b\)-neighbors.
At level \(N\), summing \(Qk\) over \(j\) in (23) gives \(-2^N\) for each \(m\), since each \(s\) has even index on the finer grid and the triangular function changes from \(0\) to \(1\).
At level zero \(Qk\) vanishes on the grid by periodicity, since the extra period in the definition of \(f_N\) contains the forward shift of the last tested period.
The \(Qh\) sums telescope over \(j\) at the top and over \(m\) at the bottom, as in (7).
We obtain
\[
 M N^2
 \le 2(M+2^{N-1})\|K\|+2\|w\|_1.
\]
This is impossible for \(M=2^N\) as \(N\rightarrow\infty\).
The same proof excludes trace-class residuals.
It applies also to \((X_c,Y_c)\) alone.
In particular exact bounded elimination modulo finite rank can fail for a compact homogeneous cycle that is approximable by finite-rank Fox gauges.
The estimate uses \(p>2\) for summability of these boxes and gives no converse at \(p=2\).

### The affiliated comparison

Let \(\mathcal M=\mathcal N(G)\) and \(\mathcal W=L^0(\mathcal M\bar\otimes\mathcal M^{\mathrm{op}})\) with the product trace on the underlying finite von Neumann algebra.
In the tracial Hilbert space of this tensor product identify the matrix unit \(\delta_g\delta_h^*\) with \(g\otimes(h^{-1})^{\mathrm{op}}\).
This identification is unitary by the two orthonormal bases.
The conjugations \(A,B\) now act by left multiplication by \(b\otimes(b^{-1})^{\mathrm{op}}\) and \(t\otimes(t^{-1})^{\mathrm{op}}\), respectively.
The same formulas act on \(\mathcal W\).
The differences \(A-I,A^2-I,B-I\) are invertible there, since each corresponding unitary has infinite translation orbits and hence no fixed vector, as in the affiliated calculation of [L110 v6, Proposition 4(4)](../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-wstar-versus-rational-generation).
Also
\[
 (B-I-A)(A-I)=(A^2-I)(B-I)
\]
makes \(B-I-A\) and its adjoint \(P\) invertible in this ring.
Thus every affiliated stable component \(y\) has exactly one tangent lift,
\(x=(A-I)(B-I)^{-1}y\), and every affiliated pair admits exact Fox elimination of \(X\) using \(P^{-1}X\).
The Hilbert–Schmidt comparison asks whether the calculated affiliated vector lies in the given Hilbert space.

## Current assessment

[Selected decision](#decision-reviewed-fox-complexes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:05 |
| status | open |
| reason | Exact middle terms, norm obstructions, tensor tests, all example estimates and the affiliated comparison await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–5, including both operator complexes and all stated ideal and approximation regimes. |
| argument | [Argument](#argument) | The group coordinates, dyadic estimates, orbit primitives, tensor localization and semilinear argument, polar decomposition, compact cycles and affiliated inverses. |
| support | [C131 v4](Yin_C_A0131_v4.md#statement) | Right multiplication and finite-rank convention, with the [cyclic balancing in v1](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank). |
| support | [C370 v4](Yin_C_A0370_v4.md#reflecting-injectivity-to-the-whole-hilbert-tensor) | Whole-space tensor localization method, proved here over the Laurent ring. |
| support | [L110 v6](../ledger/Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification) | Tangent interpretation, height and affiliated comparisons. The needed calculations are given directly. |
| support | [L96](../ledger/Yin_L_A0096_v1.md) | Single-letter pole and diagonal commutator comparisons. |

### Decision reviewed-fox-complexes

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:12 |
| status | proved |
| reason | The semilinear tensor argument proves exactness for every finite-rank pair. The orbit and spectral tests distinguish Hilbert–Schmidt closures, and the dyadic estimates witness the exact and approximate bounded obstructions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–5, including both operator complexes and all stated ideal and approximation regimes. |
| argument | [Argument](#argument) | The group coordinates, dyadic estimates, orbit primitives, tensor localization and semilinear argument, polar decomposition, compact cycles and affiliated inverses. |
| support | [C131 v4](Yin_C_A0131_v4.md#statement) | Right multiplication and finite-rank convention, with the [cyclic balancing in v1](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank). |
| support | [C370 v4](Yin_C_A0370_v4.md#reflecting-injectivity-to-the-whole-hilbert-tensor) | Whole-space tensor localization method, proved here over the Laurent ring. |
| support | [L110 v6](../ledger/Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification) | Tangent interpretation, height and affiliated comparisons. The needed calculations are given directly. |
| support | [L96](../ledger/Yin_L_A0096_v1.md) | Single-letter pole and diagonal commutator comparisons. |
| review | [R796](../audits/reviews/Yin_R_A0796_v1.md#finding) | Full independent check of both complexes, all five parts, formulas (1)–(24) and the affiliated comparison. |
