---
author: Yin
---
# Commutators of range projections with a cut in a unitary representation

A finite group sum and the projection onto its closed range can have very different Fourier supports.
We bound the rank of the commutator of the projection with an auxiliary projection by the dimension of a single space spanned by the defects of the original labels.
For permutation representations this uses the union of the sets crossing the cut, even when both sides of the cut are infinite.
For an affine isometric action on a real Hilbert space it yields a bound in terms of the expected width of the finite support in a Gaussian direction.

For the half-rank sign example of [C1135](Yin_C_A1135_v1.md#statement), one cut gives infinite rank although all Fourier moments of the unitary of nonnegative orders below two are finite in squared modulus.
The same construction of a cut detects the infinite series of [C771](Yin_C_A0771_v1.md#an-absolutely-summable-series).
This project deduction was developed by a delegated researcher for Yin on 23 December 2026 UTC for [the amenable zero-divisor question](../tasks/Yin_T_A0002_v2.md#contract).

## Statement

### Two bounds on every central summand

Let \(G\) be a countable discrete group, \(M=\mathcal N(G)\) its group von Neumann algebra acting by left convolution, and \(\tau\) its trace at the identity \(1\).
Let \((\mathcal B,\sigma)\) be a von Neumann algebra with a faithful normal semifinite trace, \(\rho:G\rightarrow\mathcal U(\mathcal B)\) a unitary representation and \(Q\in\mathcal B\) an orthogonal projection.
Use the normal embedding and commutator
\[
  \Phi:M\longrightarrow M\bar\otimes\mathcal B,\qquad
  \Phi(g)=g\otimes\rho(g),\qquad
  \partial T=[1\otimes Q,\Phi(T)] .
\]
For a bounded operator \(Y\) write \(\operatorname{lp}(Y)\) for its closed range projection.
For a central projection \(e\in M\) put
\[
   r_e(Y)=(\tau\otimes\sigma)((e\otimes1)\operatorname{lp}(Y)).
\]
For a nonempty finite set \(S\subset G\) define
\[
 \begin{split}
   d(S)&=\sigma\left(\bigvee_{s\in S}\operatorname{lp}([Q,\rho(s)])\right),\\
   j(S)&=\min\{d(S),d(S^{-1})\}.
 \end{split}
\]
The two dimensions in this minimum concern the joint output and input spaces, respectively.
The values can be infinite.
For example, for an action on a countable set \(X\) take the permutation representation, the usual trace on \(\mathcal B(\ell^2(X))\) and \(Q\) the coordinate projection of \(D\subseteq X\).
Then
\[
                     d(S)=\left|\bigcup_{s\in S}(D\triangle sD)\right| .
\]
This is finite for every \(S\) if \(D\) is commensurated, meaning \(|D\triangle gD|<\infty\) for each \(g\in G\).

Take \(0\ne x\in\mathbb C[G]\), \(S=\operatorname{supp}x\), \(\pi=\operatorname{lp}(x)\).
For every nonzero central projection \(e\) one has
\[
 \begin{split}
    r_e(\partial\pi)
      &=2r_e((1-\Phi(\pi))\partial x)\le 2\tau(e)j(S),\\
    \sum_{g\in G}|\pi_g|^2\,\|[Q,\rho(g)]\|_{2,\sigma}^2
      &\le \tfrac12 j(S).
 \end{split}                                                       \tag{1}
\]
Here \(T_g=(T\delta_1)(g)\), \(\|Y\|_{2,\sigma}^2=\sigma(Y^*Y)\), and a zero coefficient contributes zero.

Suppose \(v\in M\) is nonzero and \(va=b\) with \(a,b\in\mathbb C[G]\) and \(a\) of dense range.
For \(A=\operatorname{supp}a,\ B=\operatorname{supp}b\) put
\[
       J=\min\{d((A\cup B)^{-1}),\,j(A)+j(B)\}.
\]
Then for every nonzero central projection \(e\),
\[
 \begin{split}
   r_e(\partial v)&=r_e(\partial b-\Phi(v)\partial a)\le\tau(e)J,\\
   \sum_{g\in G}|v_g|^2\,\|[Q,\rho(g)]\|_{2,\sigma}^2&\le\|v\|^2 J.
 \end{split}                                                       \tag{2}
\]
Both tests allow simultaneous right translation of the finite inputs, meaning \(x\) in (1) or \(a,b\) in (2).
No lower bound on singular values is required.

### Hilbert space cocycles

Let \(c:G\rightarrow V\) satisfy \(c(gh)=c(g)+U(g)c(h)\) for an orthogonal representation \(U\) on a real Hilbert space \(V\).
Take centered jointly Gaussian variables \(Z_g\) with covariance \(\langle c(g),c(h)\rangle\) at \(g,h\).
For a nonempty finite subset \(E\) put
\[
     W(E)=\frac{\mathbb E(\max_{s\in E}Z_s-\min_{s\in E}Z_s)}
                    {\mathbb E|Z|},
          \qquad Z\ \text{a standard real Gaussian}.
\]
In the respective settings of (1) and (2),
\[
 \begin{split}
     \sum_g|\pi_g|^2\|c(g)\|
       &\le\tfrac12\min\{W(S\cup\{1\}), W(S^{-1})\},\\
     \sum_g|v_g|^2\|c(g)\|&\le\|v\|^2 W((A\cup B)^{-1}).
 \end{split}                                                       \tag{3}
\]
For a real homomorphism, \(W(E)\) is the ordinary width of its values on \(E\).

### The sign example and the square-zero series

Each of the following projections \(\pi_0\) admits an action on a countable set and a commensurated subset with \(r_1(\partial\pi_0)=\infty\).

* Take the group \(H\) and \(\pi_0=(1+u)/2\) of [C1135](Yin_C_A1135_v1.md#a-sign-pair-in-a-group-with-no-algebraic-zero-divisors).
* Take the affine group in [C771](Yin_C_A0771_v1.md#the-affine-group-and-its-normal-subgroups) and \(\pi_0=\operatorname{lp}(D_\infty)\) for any of the series constructed there.

Consequently neither projection is the closed range projection of a finite scalar group sum.
Neither projection nor the sign unitary \(u\) in the first case can have a finite right denominator with dense range and finite product as in (2).

## Argument

### Joint input and output spaces

We use the [diagonal representation of C674](Yin_C_A0674_v1.md#testing-a-compression), with tensor factors reversed.
In a faithful normal representation of \(\mathcal B\) on a Hilbert space \(\mathcal K\), act by \(\rho(h)\) on the copy of \(\mathcal K\) at \(h\) in \(\ell^2(G)\bar\otimes\mathcal K\).
The resulting unitary conjugates \(g\otimes1\) to \(g\otimes\rho(g)\).
Thus \(\Phi\) is normal and faithful, lands in the stated algebra by weak closure and preserves closed range projections.
This is the absorption calculation in [C807](Yin_C_A0807_v1.md#the-field-on-the-subgroup), with the attribution there to Bekka, de la Harpe and Valette, Proposition E.2.5 and Corollary E.2.6(ii).

The trace of an initial projection equals that of the final projection on each central summand by polar decomposition.
Thus multiplication by a bounded operator does not increase \(r_e\), using image inclusion on one side and adjoints on the other.
The rank of a sum is at most the sum of ranks, by projecting the second range off the first.
These are the [central comparisons of C406](Yin_C_A0406_v1.md#finite-modules-and-central-cuts) for the product trace here.
For \(s\in G\), the adjoint of \([Q,\rho(s)]\) is \(-[Q,\rho(s^{-1})]\).
Hence \(\partial x\) has output and input projections bounded by the amplifications of the joins defining \(d(S)\) and \(d(S^{-1})\), respectively.
This gives \(r_e(\partial x)\le\tau(e)j(S)\).
For a permutation representation the identity
\[
            [Q,\rho(s)]=(\mathbf1_D-\mathbf1_{sD})\rho(s)
\]
proves the union formula.

Write \(P=\Phi(\pi)\), \(L=1\otimes Q\) and \(X=\Phi(x)\).
The off-diagonal blocks of \([L,P]\) relative to \(P\) are \((1-P)LP\) and its negative adjoint, with orthogonal initial and final spaces.
Since \(X\) has dense range in the range of \(P\),
\[
                    (1-P)\partial x=(1-P)LP X
\]
has the same closed range as \((1-P)LP\).
This gives the first line of (1), as in the [projection argument of C406](Yin_C_A0406_v1.md#the-necessity-of-the-crossing-bounds).

For (2) we have
\[
                   (\partial v)\Phi(a)=\partial b-\Phi(v)\partial a .
\]
The left side has the same closed range as \(\partial v\).
The right side has its initial projection bounded by the amplification of the join for \((A\cup B)^{-1}\).
Alternatively, sum the two rank bounds for \(\partial a,\partial b\).
These give the first line of (2).
Right multiplication of the finite inputs by a group element preserves the closed range of \(x\), the density for \(a\) and the equation \(va=b\).

For every \(T\in M\), evaluating \(\partial T\) on the copy of \(\mathcal K\) at \(1\) gives the column with entries \(T_g[Q,\rho(g)]\), by the conjugation formula.
Consequently
\[
    (\tau\otimes\sigma)((\partial T)^*\partial T)
               =\sum_g |T_g|^2\|[Q,\rho(g)]\|_{2,\sigma}^2 .
\]
Indeed the slice by \(\tau\) gives the sum of the products of the adjoint of each entry with that entry, and \(\sigma\) is normal.
The left side is at most \(\|\partial T\|^2r_1(\partial T)\) for finite rank in this trace.
We have \(\|\partial T\|\le\|T\|\) from the two off-diagonal blocks relative to \(L\).
For a projection \(\pi\), apply this to \(2\pi-1\) to obtain \(\|\partial\pi\|\le1/2\).
This proves the remaining inequalities of (1) and (2), with infinite upper bounds allowed.

### Measuring the width of the labels

We adapt the [Gaussian construction of C547](Yin_C_A0547_v1.md#asymptotically-invariant-functions-on-the-circle) and the [independent circle coordinate of C674](Yin_C_A0674_v1.md#displacement-in-unitary-representations).
Construct the variables \(Z_g\) by using independent standard real Gaussians for an orthonormal basis of the closed span of the \(c(g)\), taking the corresponding linear combinations in \(L^2\).
For \(\epsilon>0\) let \(t\) be independent and uniform modulo one and set
\[
                            Y_g=t+\epsilon Z_g\bmod 1.
\]
The law of this family is invariant under left translation of the indices.
Indeed \((Z_{hg}-Z_h)_g\) has the original Gaussian law since \(U(h)\) is orthogonal.
The shifted uniform variable \(t+\epsilon Z_h\bmod1\) is independent of the Gaussian family by conditioning.
This proves invariance and also shows \(W(hE)=W(E)\).

Use the probability space of the coordinate family \(Y\) with its shift action and the finite tracial crossed product of [C540](Yin_C_A0540_v1.md#crossing-an-event-boundary).
Take \(\rho(s)\) to be the implementing unitaries sending the coordinate at \(g\) to that at \(sg\) by conjugation, and \(Q\) the event \(Y_1\in[0,1/2)\).
Then \(d(E)\) is the probability that the half-circle indicators on \(E\cup\{1\}\) are not all equal.
The squared \(L^2\)-norm \(\|[Q,\rho(g)]\|_{2,\sigma}^2\) equals the probability of disagreement at \(1,g\), since the difference of the two event projections has square the symmetric difference.

Condition on all the Gaussians.
For a finite set \(F\) of indices let \(R=\max_{s\in F}Z_s-\min_{s\in F}Z_s\).
If \(\epsilon R<1/2\), the conditional disagreement probability on \(F\) is \(2\epsilon R\).
Indeed the two extreme offsets lie on opposite sides of a half-circle endpoint exactly on two disjoint intervals of uniform shifts of length \(\epsilon R\), up to endpoints of measure zero.
The probability is always at most \(2\epsilon R\), including the other case.
Divide by \(2\epsilon\mathbb E|Z|\) and use dominated convergence.
For \(d(E)\) this gives \(W(E\cup\{1\})\) in the limit, and for the squared norm at \(g\) it gives \(\|c(g)\|\).

Fatou's lemma in (1) and (2) now gives the indicated bounds with \(1\) included in the sets defining the widths.
For the input bounds we can first right translate \(x\) by \(s^{-1}\) for \(s\in S\), or \(a,b\) by \(s^{-1}\) for \(s\in A\cup B\).
The inverse sets then contain \(1\) and are left translates of the original inverse sets, so their widths are unchanged.
This proves (3).
For a real homomorphism take \(Z_g=c(g)Z\), giving the asserted width formula.

### A cut from a finite-index subgroup

Let \(\Gamma\) be a countable discrete group with a finite-index subgroup \(N\) and a homomorphism \(\eta:N\rightarrow\mathbb Z\).
Write \(I=\Gamma/N\), \(o=N\) and choose representatives \(r_i\) with \(r_o=1\).
On \(I\times\mathbb Z\) use the action
\[
        g(i,n)=(gi,n+\eta(r_{gi}^{-1}g r_i)).
                                                                    \tag{4}
\]
Indeed the two shifts for successive group elements add to the shift for their product by cancellation of the intermediate representative.
The subset \(D=I\times\mathbb Z_{\ge0}\) is commensurated because only finitely many coordinates in each of finitely many copies of \(\mathbb Z\) can cross its boundary.
We may restrict the action to any subgroup \(G\le\Gamma\).
For \(T\in\mathcal N(G)\) we may compute \(r_1(\partial T)\) in \(\mathcal N(\Gamma)\bar\otimes\mathcal B(\ell^2(I\times\mathbb Z))\).
Indeed the inclusion of group algebras extends to a normal trace-preserving embedding by decomposing \(\Gamma\) into right cosets of \(G\).
Its tensor amplification preserves range projections and the trace obtained by summing the group trace over the auxiliary coordinates.

For the fiber calculation suppose further that \(N\) is normal in \(\Gamma\) and free abelian of finite rank.
Use \(\Phi\) also for the twist on \(\mathcal N(\Gamma)\) given by (4), which agrees with the preceding twist on \(\mathcal N(G)\).
In the regular representation of \(\Gamma\) Fourier transform the coordinates \(r_i n\), \(n\in N\), using \(\delta_{r_i n}\mapsto e_i\omega(n)\) for \(\omega\in\widehat N\).
Each group element acts by a matrix on the \(I\) coordinates with entries monomials or zero, by the same coset formula as (4).
The canonical trace is the integral of the normalized matrix trace for Haar probability on \(\widehat N\).
This holds on each group element since the integral on each diagonal position is zero unless \(r_i^{-1}g r_i=1\), and then on the von Neumann algebra by normality.

On the representation coordinates in (4), Fourier transform the integer index by \(\delta_n\mapsto\theta^n\) on the circle.
The projection \(Q\) becomes the projection onto nonnegative Fourier powers on each copy.
Thus \(\Phi(T)\) is multiplication by a matrix function \(F_T(\omega,\theta)\) with two \(I\) indices on each side.
Indeed this holds for the group generators by (4) and passes to their von Neumann algebra by weak closure.
For \(f\in\mathcal N(N)=L^\infty(\widehat N)\) the matrix is diagonal, with entry at \((o,o)\) equal to
\[
                  f(\omega\theta^\eta),\qquad
                  (\omega\theta^\eta)(n)=\omega(n)\theta^{\eta(n)} .
                                                                    \tag{5}
\]
This follows first on \(N\) and then by normality, since translation of \(\omega\) for each fixed \(\theta\) preserves Haar measure.

If \(r_1(\partial T)<\infty\), then for almost every \(\omega\) **every entry of \(F_T(\omega,\theta)\) is rational in \(\theta\)** up to a circle null set.
To see this, the commutator acts fiberwise over \(\omega\), with range projection given fiberwise by taking the support of its product with its adjoint.
The support calculation follows by the increasing bounded functions \(s\mapsto s/(s+1/k)\) of that positive product.
The rank in question is therefore \(1/|I|\) times the integral of the ordinary ranks of the fiber commutators, by the normalized first trace and the usual auxiliary trace.
Hence these commutators have finite ordinary rank almost everywhere.
Each scalar entry has finite-rank commutator with the nonnegative Fourier projection by compression to its row and column.
The [bounded scalar criterion in the proof of C120](Yin_C_A0120_v1.md#proof-of-the-cyclic-criterion) identifies precisely such circle multipliers with bounded rational functions.
This uses the criterion before any expectation over the other variables.

### Failure for the smoothed sign example

Use \(\Gamma=P\) and \(N=\langle l,z,w\rangle\cong\mathbb Z^3\) of index four from [the construction in C1135](Yin_C_A1135_v1.md#a-phase-with-two-singular-points), with \(z=b^2,\ w=c^2,\ l=(bc)^2\).
Use \(\eta(z)=1,\ \eta(w)=\eta(l)=0\) in (4) and restrict the action to \(G=H\) of that example.
We work in \(\mathcal N(P)\) for the factorization
\[
 \begin{split}
       u &= V c v_0 V^*,\qquad V=\exp(\mathrm i\epsilon(b+b^{-1})),\\
       v_0 &=D_0/|D_0|,\qquad
       D_0(z,w)=1+\mathrm i z+w^{-1}(1-\mathrm i z).
 \end{split}                                                       \tag{6}
\]
Here \(\epsilon\) is the fixed parameter of [C1135](Yin_C_A1135_v1.md#generating-all-three-translation-directions).
We use \(z,w\) also for the values of \(\omega\) on these elements.

Suppose \(r_1(\partial\pi_0)\) were finite.
Since \(u=2\pi_0-1\), for almost every \(\omega\) the matrix function \(F_u(\omega,\theta)\) would be rational entrywise in \(\theta\).
The matrices for \(c,c^{-1},b,b^{-1}\) are Laurent polynomials in \(\theta\) by (4).
The matrices for \(V,V^*\) are exponentials of opposite Laurent polynomial matrices, by the norm-convergent exponential series on the circle.
They extend to mutually inverse holomorphic matrices on \(\mathbb C^\times\).
Removing the outside factors in (6) thus gives a meromorphic extension on \(\mathbb C^\times\) of each entry for \(v_0\), agreeing almost everywhere on the circle.
In particular (5) gives such an extension of \(v_0(z\theta,w)\).

Put \(A=1+w^{-1}\) and \(B=\mathrm i(1-w^{-1})\).
The square of this meromorphic function must equal
\[
                    \frac{A+Bz\theta}{\bar A+\bar B z^{-1}\theta^{-1}} .
                                                                    \tag{7}
\]
Indeed the equality holds almost everywhere on the circle by (6), and hence throughout \(\mathbb C^\times\) by the identity theorem for meromorphic functions.
For \(w\notin\{1,-1,\mathrm i,-\mathrm i\}\) both coefficients are nonzero and \(|A|\ne |B|\).
The numerator has a simple zero at \(-A/(Bz)\), where the denominator is \((|A|^2-|B|^2)/A\ne0\).
A meromorphic square has only even orders of zeros.
This contradicts (7) for almost every \(\omega\), proving the infinite rank.

### Failure for the absolutely summable square-zero series

Use \(\Gamma=G\) and \(N=\langle x_1,\ldots,x_7\rangle\cong\mathbb Z^7\) of index eight from [C771](Yin_C_A0771_v1.md#the-affine-group-and-its-normal-subgroups).
Take \(\eta(x_i)=\mathbf1_{\{i=1\}}\) in (4).
By [the series calculation in C771](Yin_C_A0771_v1.md#a-series-in-the-regular-representation),
\[
                  D_\infty D_\infty^*=7FF^*,\qquad
                  F(\omega)=\prod_{i=1}^7 b(\arg\omega(x_i)).
\]
The nonzero set \(E\) of the periodic function \(b\), viewed on the circle, consists up to endpoints of two disjoint arcs of length \(\pi/4\) each.
Thus \(\pi_0\) is the indicator that all seven coordinates belong to \(E\).
For a positive measure set of \(\omega\) the last six coordinates belong to \(E\), so (5) gives the function
\[
                          \mathbf1_E(\omega(x_1)\theta).
\]
It cannot be rational on the circle up to null sets since it equals zero and one on sets of positive measure.
This again proves infinite rank.
In both examples the group elements individually have finite-rank commutators in (4), so (1) and (2) give the asserted exclusions.

## Scope for the zero-divisor question

For a least-support witness \(x\) in a torsion-free amenable group, (1) applies to its range projection at every rank.
In the sign case [C1092 (4)](Yin_C_A1092_v1.md#consequences-of-least-support) gives \(u p=q\) for \(u=2\pi-1\) and the finite even and odd parts \(p,q\) of \(x\), with \(p\) of dense range.
For an odd \(t\), (2) and (3) apply in the even subgroup to \(v=t^{-1}u\), \(a=p\), \(b=t^{-1}q\).
Indeed the Fourier support of \(v\) is even and density for \(p\) passes to that subgroup by coset decomposition.
For a surjective height on the even subgroup choose \(t\) so the minima of the heights in \(A,B\) agree, adjusting the initial \(t\) by right multiplication in that subgroup.
Then (3) gives the common width bound of [C1098 (8)](Yin_C_A1098_v1.md#heights-and-the-distribution-of-the-unitary), since \(v\) is unitary.
The cocycle version does not require a nonzero real character.

[C540 (4)](Yin_C_A0540_v1.md#an-estimate-for-fourier-coefficients) already gives a first moment estimate for commensurated subsets, and [C674 (6)](Yin_C_A0674_v1.md#testing-a-compression) bounds commutator rank for auxiliary projections of finite trace.
Here the joint spaces in (1) and (2) count an overlapping defect once, with a rank bound on the entire commutator even for cuts of infinite trace.
For one cyclic height, [C403 (7)](Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) bounds the ranks of finite blocks across the origin.
[C406](Yin_C_A0406_v1.md#the-two-crossing-directions) characterizes rationality over the full coefficient von Neumann algebra in a crossed product by a free group using both directions and all central cuts.
The induced action (4) works even if the height on the finite-index subgroup does not extend to the ambient group.
The proof of (7) shows why the Fourier moments of nonnegative orders below two in [C1135 (1)](Yin_C_A1135_v1.md#a-sign-pair-in-a-group-with-no-algebraic-zero-divisors) allow the infinite rank that finite inputs exclude.

The two excluded projections came from infinite sums.
For the finite-sum model of [C771 (3)](Yin_C_A0771_v1.md#a-finite-sum-and-its-image), the diagonal representation itself fails to descend to the image algebra.
Neither calculation gives a contradiction for a genuine finite zero product in the regular representation.
For example, if every commensurated subset of a group action differs finitely from an invariant set, as in [the definition of property FW in C531](Yin_C_A0531_v1.md#property-fw-and-torsion), the qualitative finiteness test on permutation actions is automatic for every bounded group operator.
Indeed the invariant projection commutes with the twist, and the difference of the two projections has finite rank in the product trace after amplification, so its commutator also has finite rank in that trace.
A proof by this method would still have to force a violation of the quantitative inequalities or find a representation and cut with incompatible ranks for every proposed nontrivial range projection.

## Current assessment

[Selected decision](#decision-reviewed-joint-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T07:03 |
| status | open |
| reason | The joint support estimates, cocycle widths and infinite-rank calculations await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both central rank bounds, Fourier moments, Gaussian widths and the two examples. |
| argument | [Argument](#argument) | Range and denominator identities, finite and infinite cuts, probability actions and the two fiber calculations. |
| argument | [Scope](#scope-for-the-zero-divisor-question) | Application to finite sign pairs, comparison with height and commensurated-set tests and the remaining obstruction. |
| dependency | [C674](Yin_C_A0674_v1.md#decision-full-reviewed-scope) | The normal twist, rank comparison and Gaussian translation method. |
| dependency | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Polar decomposition on central summands and the range projection commutator argument. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | The trace, implementing unitaries and event projections for the probability action. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Gaussian coordinates of a real Hilbert space and countable realization. |
| dependency | [C120](Yin_C_A0120_v1.md#decision-hardy-test-on-edge-kernel) | The scalar circle multiplier criterion used on each individual matrix entry. |
| dependency | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | The ambient group, finite-index translation subgroup, formula for the unitary, support and moment range. |
| dependency | [C771](Yin_C_A0771_v1.md#decision-reviewed-two-models) | The affine group, product of the seven functions and range of the square-zero series. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The finite parity parts and the odd unitary for a least-support sign pair. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equal widths in the application to a height on the index-two subgroup. |
| support | [C807](Yin_C_A0807_v1.md#the-field-on-the-subgroup) | Attribution of the absorption identity. |
| support | [C403](Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Prior finite blocks for a cyclic height. |
| support | [C531](Yin_C_A0531_v1.md#property-fw-and-torsion) | Commensurated subsets and the definition of property FW. |

### Decision reviewed-joint-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-23T07:10 |
| status | proved |
| reason | I accept the joint bounds, Gaussian width estimate and the two exclusions by nonrational circle entries. A zero auxiliary space gives the trivial bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both central rank bounds, Fourier moments, Gaussian widths and the two examples. |
| argument | [Argument](#argument) | Range and denominator identities, finite and infinite cuts, probability actions and the two fiber calculations. |
| argument | [Scope](#scope-for-the-zero-divisor-question) | Application to finite sign pairs, comparison with height and commensurated-set tests and the remaining obstruction. |
| dependency | [C674](Yin_C_A0674_v1.md#decision-full-reviewed-scope) | The normal twist, rank comparison and Gaussian translation method. |
| dependency | [C406](Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Polar decomposition on central summands and the range projection commutator argument. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | The trace, implementing unitaries and event projections for the probability action. |
| dependency | [C547](Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Gaussian coordinates of a real Hilbert space and countable realization. |
| dependency | [C120](Yin_C_A0120_v1.md#decision-hardy-test-on-edge-kernel) | The scalar circle multiplier criterion used on each individual matrix entry. |
| dependency | [C1135](Yin_C_A1135_v1.md#decision-reviewed-sign-model) | The ambient group, finite-index translation subgroup, formula for the unitary, support and moment range. |
| dependency | [C771](Yin_C_A0771_v1.md#decision-reviewed-two-models) | The affine group, product of the seven functions and range of the square-zero series. |
| dependency | [C1092](Yin_C_A1092_v1.md#decision-reviewed-exact-products) | The finite parity parts and the odd unitary for a least-support sign pair. |
| dependency | [C1098](Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equal widths in the application to a height on the index-two subgroup. |
| support | [C807](Yin_C_A0807_v1.md#the-field-on-the-subgroup) | Attribution of the absorption identity. |
| support | [C403](Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Prior finite blocks for a cyclic height. |
| support | [C531](Yin_C_A0531_v1.md#property-fw-and-torsion) | Commensurated subsets and the definition of property FW. |
| review | [R1328](../audits/reviews/Yin_R_A1328_v1.md#finding) | Semifinite ranks, Gaussian actions, induced shifts, the two excluded projections and scope for a zero product. |
