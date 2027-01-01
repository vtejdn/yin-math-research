---
author: Yin
---

# Independent review of the common column obstruction in C2903

## Finding

At 2027-01-01T10:20 UTC I independently checked the full [statement](../../claims/Yin_C_A2903_v1.md#statement) and [argument](../../claims/Yin_C_A2903_v1.md#argument) of C2903 v1 for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed mathematical texts listed below, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the applicable rules, without prior findings, assessments or development discussion.
I find the one-step transfer, the dependent-pair assertion, the capacity bound and all three assertions about a single common column proved on the stated inputs.

### Detection and filtering

On a finite rational cyclic space a family separating rational columns has a finite subfamily with trivial common kernel there, since each choice detecting a remaining vector reduces the kernel dimension.
The stacked images of a rational basis have a nonsingular rational minor.
Its fixed inverse recovers \(A^m v\) from \(A^m Dv\) for the finitely many chosen \(D\), preserving all the lower rates.
Conversely the rational basis columns in (5) are independent over the reals by a finite minor, so the scalar Gram matrix is positive definite.
The identity \(BM=M^{\mathsf T}B\) gives \(MB^{-1}=B^{-1}M^{\mathsf T}\), which makes \(UB^{-1}U^*\) commute with \(A\).
Its kernel is that of \(U^*\), and the identity coefficient of \(U^*v\) suffices for the stated detection.
The rational spectral projections used on a finite cyclic space exist by squarefreeness of the minimal polynomial and agree there with the Hilbert space projections because the space reduces the selfadjoint operator.

In the filtering argument, \(L_X-R_X\) is bounded selfadjoint on the trace Hilbert space, so all its positive powers have the same kernel.
For exponent zero the relation already gives \(H=0\).
Each term of \(H\) and its adjoint has fixed multipliers commuting with \(P\) to the left of \(W=W^*\), which suffices for the rates of \(P^mH\) and \(P^mH^*\).
Thus \(HH^*\) belongs to \(\mathscr D\), and a column killed by that family lies in the range of the projection \(\pi\) onto \(\ker H^*\).
Taking adjoints places the specialization on the right in \(H^*=Wg+[X,J_0]\).
Since \(\pi\) and \(g\) each commute with \(X\), cyclicity gives
\[
 \mathrm t(\pi g[X,J_0]\pi)=\mathrm t((\pi gX-X\pi g)J_0)=0.
\]
Consequently \(H^*\pi=0\) implies \(\|W^{1/2}g\pi\|_2^2=0\), hence \(Wg\pi=0\) by faithfulness.
This proves (3) without interchanging \(g\) and \(\pi\) or moving \(P\) through \(W\).

### Recovery and transfer

For a bivariate relation, evaluating the quotient by the maximal power of \(z-t\) at \(t=z\) gives a nonzero \(h\) in (6).
The common kernel of \(\mathscr D\) is \(X\)-invariant, giving (6) for every shift.
If \(h\) were a nonzero constant this would already contradict \(Wv\ne0\).
Removing all multiplicities in \(B\) of the irreducible factors of \(h(t)\) gives both \(Uh(X)^l=0\) for sufficiently large \(l\) and coprimality of \(B_0,h(t)\) over \(\mathbb Q(z)\).
Monic division in \(t\) and specialization away from denominator zeros justify that coprimality.
In the cleared polynomial combination giving a nonzero \(r(z)\), the terms involving \(h(t)\) vanish on \(v\) by (6).
If every \(UX^a v\) vanished, the other terms would vanish as well, forcing \(r(X)Wv=0\).
Thus in the nonalgebraic case \(X^aU^*UX^av\) has strictly positive pairing with \(v\) for some \(a\), is killed by \(h(X)^l\) by adjunction and inherits the rates from \(U^*\).
In the algebraic case \(Wv\) itself has these required properties of algebraicity, rates and positive pairing.

Projecting the constructed vector onto \(\ker h_0(X)\) preserves its pairing with \(v\) in that kernel by orthogonality and its \(P\)-rates by commutation.
If \(D\in\mathscr D\) already detects \(v\), then \(Dv\) lies in the same kernel and \(\langle Dv,v\rangle>0\) by positivity.
Since \(N^*=-N\) is injective on finite columns and commutes with \(X\), this supplies \(u,w\) in the same kernel with \(\langle u,Nw\rangle\ne0\).
In (7) the exchange \(Q^mN=NP^m\) puts one factor of rate at least \(s_p\) on each side.
The minimum valuation bound for the scalar product is independent of the growing support size.
The resulting nonzero functional on \(\mathbb Q[z]/(h_0)\) gives a nonsingular product pairing, since multiplication by any nonzero field element is surjective.
Inverting its fixed matrix recovers the even power remainders with rates at least \(2s_p\) per \(m\), and multiplication by \(z\) gives the odd ones with the same lower rates per \(m\).
Dividing by the actual exponent and decomposing the finite cyclic spaces proves the asserted \(X\)-rates on all algebraic columns.

Formula (5) now detects any column pairing nontrivially with an algebraic one.
On the orthogonal complement among rational columns, failure of detection by \(\mathscr D\) would contradict the recovery argument.
After choosing \(D_2\), the column \(ND_2v\) stays nonzero and in this complement because \(D_2^*N^*\) preserves algebraic columns.
This justifies the second choice \(D_1\).
For \(V=D_1ND_2\), the outside factors of \(D_1P^mNP^mD_2\) have the required rates by adjunction and the definition of \(\mathscr D\).
The extra fixed \(X\) for odd powers costs no rate, so \(V^*V\) gives the claimed positive detector.

### Dependence, capacity and the common witness

In \(q(P)A(P,X)=0\), the coefficients of \(A(y,z)\) in powers of \(z\) have no common nonconstant factor in \(y\).
A common root of \(A(y,z),A(y,t)\) in \(y\) would be algebraic over \(\mathbb Q(z)\), leaving \(t\) transcendental and forcing all those coefficients to vanish there.
This proves the required elimination, including the unit case when \(A\) is constant in \(y\).
With \(q(P)v\ne0\), positivity gives detection by \(q(P)Dq(P)\), and commutation with \(P\) makes the second eliminated factor act by right multiplication by \(A(P,X)\).
If \(A(P,X)v\ne0\), its square detects \(v\) and its columns are killed by \(q(P)\).
In the remaining case elimination of \(y\) between \(q\) and \(A\) makes \(v\) algebraic for \(X\) as well as \(P\).
The incoming family then gives the \(P\)-rates for \(vv^*\), which detects \(v\) and satisfies a relation in the left action alone.

If the matrices \(A^mD\) are independent for one member \(D\), the minor proof of [C2901 (6)](../../claims/Yin_C_A2901_v1.md#from-divisibility-to-an-interval-length) applies with \(L=I,\ R_0=D\).
It uses only integrality after clearing fixed denominators, the rates, independence and the operator norm bound on each transformed coefficient, all available for the general \(A\) here.
Otherwise the irreducible factors must range over an infinite set, since a finite product \(f\) containing all of them would give \(Df(A)=0\) for every detector and thus \(f(A)=0\), contradicting infinite spectrum.
Compression to the finite coordinate support of each cyclic basis preserves the cyclic space and has integral characteristic polynomial.
The monic factors are integral by additivity of minimum coefficient valuations, and all their roots occur on those selfadjoint restrictions.

For a fixed finite product \(f\), recovery by a minor on each irreducible cyclic space and the rational inverse of the remainder map give the rates for \(U^m\).
The binomial expansion of \((U\otimes I-I\otimes U)^m\) retains the rates uniformly over the split exponents.
Exactly \(n(n-1)\) eigenvalues are nonzero for \(m\ge1\), counted with multiplicity.
Their product \(\pm\Delta^m\) is a homogeneous integral characteristic coefficient of degree \(n(n-1)\).
Taking \(m\) to infinity first yields \(v_p(\Delta)\ge n(n-1)s_p\), with no uniformity in \(f\) needed.
The monic triangular change of Vandermonde columns preserves the determinant, and the factorial and bounded residual powers contribute \(O(n\log n)\) to the upper bound for \(\log\Delta\).
Dividing by \(n(n-1)\) and letting \(n\) tend to infinity proves the capacity bound for every monic test polynomial.

The initial rates include zero at \(j=J-1\).
Scaling by \(1/c\) adds exactly \(d_p\) at each step, and \(\prod_{p\mid b}p^{e_p}=\delta\), giving (1).
The strict block inequality contradicts the upper bound for all sufficiently large \(j\).
At the first failed step the incoming family still detects every nonzero column, so the pair is independent and there is a single nonzero rational column in the common kernel of the entire failed family.
Incoming detectors supply eligible \(W\) acting nontrivially on it.
The common kernel excludes any bivariate relation for each such \(W\), implies (3) since \(\mathscr D\subseteq\mathcal B\), and excludes simultaneous algebraicity by the \(vv^*\) argument.
In the scalar domain case \(Wg(P,X)v\ne0\) for every nonzero specialization polynomial by independence and the absence of zero divisors.
Each complex dependence would give a rational one on its finite list of rational coefficient vectors.

### Sources and limits

I checked the [string assumptions and upper bound](../../claims/Yin_C_A2901_v1.md#two-lower-bounds), [operator identities, finite-column injectivity, infinite spectrum and initial rates](../../claims/Yin_C_A2901_v1.md#fixed-operators-and-rates) and the minor calculation in C2901 v1 at their uses.
I took the upstream string results cited there as given inputs and did not re-audit their earlier dependencies.
The [single-matrix calculation](../../claims/Yin_C_A2902_v1.md#passing-the-rate-to-the-next-square), [trace Hilbert space actions](../../claims/Yin_C_A0985_v1.md#integration-of-the-level-bound) and [conditional expectation setting](../../claims/Yin_C_A0848_v1.md#statement) support the indicated comparisons.
The proof supplies its own kernel calculation and uses no preservation of coefficient rates by conditional expectation.
I found no missing mathematical citation affecting this scope.
This review covers neither the search history nor independent certification of the comparison examples.
The conclusion is necessary for an infinite string and leaves its existence and the lower-bound questions in the contract unresolved by this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2903 v1 statement](../../claims/Yin_C_A2903_v1.md#statement) | All assumptions, simultaneous rates, transfer, dependence criterion, block bound and common-column conclusions, including the scalar domain case. |
| [Finding](#finding) | [C2903 v1 argument](../../claims/Yin_C_A2903_v1.md#argument) | Entire proof and application of the specified inputs, including finite cyclic spaces and the infinite family capacity estimate. |
| [Finding](#finding) | [C2901 v1 string](../../claims/Yin_C_A2901_v1.md#two-lower-bounds) | String parameters, Chebyshev constant and upper bound used in the block contradiction. |
| [Finding](#finding) | [C2901 v1 operators](../../claims/Yin_C_A2901_v1.md#fixed-operators-and-rates) | Applicability of the spectral and injectivity inputs, exchange identities and initial rate estimates at the stated indices. |
| [Finding](#finding) | [C2901 v1 minor estimate](../../claims/Yin_C_A2901_v1.md#from-divisibility-to-an-interval-length) | Applicability of the determinant argument to an integral selfadjoint matrix when the matrices \(A^mD\) are independent for a single detector \(D\). |
