---
author: Yin
---

# Independent review of the simultaneous denominator and the two quotient maps

## Finding

At 2026-12-26T16:38 UTC I found the full statement and argument of [C1977 v1](../../claims/Yin_C_A1977_v1.md#decision-initial), fixed at 2026-12-26T16:36 UTC, correct under the stated hypotheses.
I reviewed the result for Yin in an isolated context and took no part in developing it.
I formed my judgment from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the relevant source passages, without development material or prior verdicts on C1977.
I then checked the four selected dependency decisions and their independent review coverage.
The extension to coefficients in \(D\) retains commensuration of the translated denominator labels.
The deductions about (5) from cyclic quotients use the preceding generation and degree-one hypotheses.

### The splitting and the average

The inclusion argument of C373 v3 works with \(\mathbb Q\) throughout.
For \(L\le G\), the actual subgroup inclusion preserves and reflects affiliated invertibility by the regular representation on right cosets.
Thus \(D_G\cap U_L\) is closed under inverses in \(U_L\) and contains \(\mathbb QL\), giving \(D_L\subseteq D_G\).
Every nonzero member of \(D_L\) is then invertible in \(U_G\), hence in \(U_L\), and its inverse belongs to \(D_L\).
This uses no assertion of equality with the intersection or of division for complex coefficients.

For \(K\) normal of finite index in \(H\), the finite sum of \(D_K h\) is a ring by conjugation and is direct by left clearing and Fourier orthogonality.
Right multiplication by any nonzero member is injective and left \(D_K\)-linear, hence surjective.
This division ring contains \(\mathbb QH\) and lies in \(D\), so equals \(D\).
Passing through the core gives both coset expansions for arbitrary finite index, with right clearing for the other orientation.

For normal \(K\), left translation transports simple invariant subspaces to simple ones by semilinearity over \(D_K\) and commutation with right multiplication by \(P\).
The translates of one such space span a nonzero left ideal by the expansion just checked.
Their sum is \(D\), and a translate outside any prescribed invariant subspace meets it trivially by simplicity.
Adding translates until the dimension is exhausted gives the required complement.
For general \(K\), the projection over the core commutes with the core's left action.
Its \(K\)-conjugates are therefore independent of the representatives modulo the core and all fix their common image pointwise.
Their average is still a projection, commutes with right multiplication by \(P\) and is left linear over \(D_K\) by the core expansion.
Finite dimension now gives decompositions into simple summands and the same complement argument works in a finite direct sum.

Commensuration makes both \([H:N]\) and \([H:s^{-1}Ns]\) finite for the chosen core \(N\), since \(N\) has finite index in \(H\cap sHs^{-1}\).
Left multiplication by \(s^{-1}\) transports the action on \(sD\) through \(D_N\simeq D_{s^{-1}Ns}\).
Thus the ambient direct sum admits the claimed splitting.
The translated \(a\) has nonzero identity coordinate.
If \(E\) complements \(\ker(\pi|_{\mathcal V})\) in the ambient module, then \(\pi\) maps \(E\cap\mathcal V\) bijectively onto \(\pi\mathcal V\).
This gives the section \(j\) on \(L\).
For every integer \(k\), including negative \(k\), the equality \(aP^k Q_i=\gamma^{-kd_i} b_iP^k\) keeps the entire image \(\mathcal V Q_i\) in the indicated sum because the scalar is rational.

The averages of the projections onto the chosen translates of \(L\) sum to the identity.
Pulling a projection with nonzero average back to \(L\) preserves the average by permutation of \(H/N\).
For \(r\) and \(jr\), each conjugate is left \(D_N\)-linear by normality, and the average commutes with \(H\), hence is left \(D\)-linear.
The identity component of \(hjr(h^{-1}v)\) is \(hr(h^{-1}v)\), since \(hsH=H\) with \(h\in H\) forces \(sH=H\).
Consequently \(F(1)\) has component \(c=\mathcal E(r)(1)\ne0\).
Both values at one commute with \(P\) by evaluating the maps at \(P\) using the two actions.
Left multiplication by \(c^{-1}\) normalizes the component and preserves all double coset sums, including those for the simultaneous outputs by (7).
Hence \(A\ne0\) is a unit of \(D_G\), and \(AQ_i\in D_G\) is nonzero for every \(i\).

Even with degree zero the normalized entries can lie outside the group ring.
Take \(G=\mathbb Z^2=\langle h,t\rangle\), \(H=\langle h\rangle\), \(P=1\), \(a=1-h+t\), \(b=1\), \(s_0=1\) and \(Q=a^{-1}\).
The division closures here are rational function fields by Fourier transform, since a nonzero Laurent polynomial vanishes on a Haar null set by successive one-variable integration.
Then \(B\in D\) and \(A=Ba\) force \(B=(1-h)^{-1}\) and \(A=1+Bt\) by the identity component.

### Each component

C1973 separates the finite double coset sums in \(U_H t U_H\), and both multiplications by \(P\) preserve each summand.
Thus every nonzero component \(B\) of an output is itself a unit of \(D_G\) satisfying the same relation.
For \(d_i\ne0\) put \(P_*=P^{\operatorname{sgn}(d_i)}\) and \(\delta=|d_i|\log\gamma>0\).
Then \(P_*B=e^{-\delta}BP_*\).
C1962 (2) on the standard basis gives \(\liminf I_T(P_*)I_T(B)/T\ge\delta/4\).
The ratio \(I_T(P_*)/T\) tends to zero by bounded convergence since the absolute logarithm is finite almost everywhere for an affiliated unit.
It follows by monotonicity that \(I_T(B)\to\infty\).
In C1973 (4) take both subgroups equal to \(H\), the first operator \(P_*\), the scaling partner and intertwiner both \(B\), and the right operator \(e^{-\delta}P_*\).
The resulting intersection is exactly \(H\cap tHt^{-1}\), so the exclusion of virtual abelianness applies.

### Selection and the degrees

Normality of \(H\) gives \(gDg^{-1}=D\), so products and inverses of witnesses add and negate degrees.
At each occupied group element the possible degrees form a full coset of \(\Lambda\) by division of witnesses and multiplication by witnesses at the identity.
This gives (3) and \(\ker\eta=W_0\), which contains \(H\) by choosing \(u=g^{-1}\) for \(g\in H\).

For the left \(D\)-space of simultaneous solutions, replacing \(a\) by \(aP\) sends \(b_i\) to \(\gamma^{-d_i}b_iP\).
Writing the coordinates on the left gives exactly the diagonal entries in the proof.
In a dependent coordinate \(\sum_j x_j u_j\), varying one free coordinate at a time forces \(M_j u_j=u_j M\).
Thus elimination links only conjugate entries and restricting to a class keeps every coefficient there unchanged.
Conjugacy of \(M_{i,g}\) to \(P\) is precisely \(Pu=\gamma^{-d_i}u gPg^{-1}\) for some \(u\in D^\times\).
The retained identity denominator coordinate gives \(a'\ne0\), hence every \(b'_i\ne0\).
Every occupied class must meet the denominator by the simultaneous equations and coset independence.
For a denominator label \(z\) in that class, conjugation by \(z^{-1}\) reduces the test to the identity class.
The corresponding lists lie on \(zW_0\) and \(zW_{d_i}=zt_iW_0\), since \(W_0\) is normal in \(W\).

Now \(a'\in D_{W_0}^\times\) and \(b'_it_i^{-1}\in D_{W_0}\) give the asserted support for \(Q_i\).
For \(T(X)=X(1+X^*X)^{-1/2}\), functional calculus gives \(T(lXr)=lT(X)r\) for group unitaries \(l,r\).
By C1937 the support of \(T(Q_i)\) thus lies in \(W_0t_i\) and generates the smallest supporting subgroup, so generation yields \(W=G\).
With some \(d_i=1\), the image contains \(1+\Lambda\), giving the surjection from \(G/H\).
Excluding an infinite cyclic quotient forces \(\Lambda\ne0\), and its positive generator is the order of \(\mathbb Z/\Lambda\), equal to one if every cyclic quotient is trivial.
The degree condition matters here, since the example \(G=H=\{1\}\), \(P=Q_1=1\), \(d_1=0\) gives \(\Lambda=0\).

For an ordinary fraction \(X\in U_L\), right clearing by \((1+X^*X)^{-1/2}\) separates \(cX=h\) on the left cosets of \(L\).
Cancelling the common representative in any occupied denominator coset gives integral entries over \(L\), both nonzero by invertibility of \(X\) and both injective by division of \(D_L\).
This verifies the subgroup step for \(P,Q\) and later for the kernel.
In the reversed relation \(QP=\gamma PQ\) the degree is \(-1\).
The first map kills \(H\) and equals one on the support of the bounded transform of \(Q\), while the negative of the reversed map kills \(J\) and equals one on that of \(P\).
The two internal scaling subgroups vanish, so these are integer values.
With the specified coordinate order the two supports therefore give the standard basis, and right translation by \(x^{-1},y^{-1}\) moves them into \(N\).
Finally \(xy(yx)^{-1}=w\) gives \(PQ(yx)^{-1}=p\alpha(q)w=\gamma^{-1}q\beta(p)\).
Right multiplying an ordinary fraction by a group label preserves its integral numerator and injectivity up to translation.
Applying the subgroup step to this product and multiplying back by \(yx\) in the other direction proves the equivalence in (6).

The selected decisions are proved with applicable independent findings [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1940](Yin_R_A1940_v1.md#finding), [R1929](Yin_R_A1929_v1.md#finding) and [R1904](Yin_R_A1904_v1.md#finding).
I checked their relevant scopes and the uses above without re-auditing the entire transitive chain.
The three comparisons below supply no additional premise.
This result neither constructs a nontrivial scaling pair nor resolves the determinant questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1977 v1 proposal](../../claims/Yin_C_A1977_v1.md#decision-initial) | Fixed statement, argument, four direct dependencies and three contextual uses. |
| [Finding](#finding) | [C1977 v1 statement](../../claims/Yin_C_A1977_v1.md#statement) | All hypotheses and conclusions (1)–(6), including the extended entries, both signs, coset selections, quotient hypotheses and the third fraction. |
| [Finding](#finding) | [C1977 v1 argument](../../claims/Yin_C_A1977_v1.md#argument) | Whole proof including the complement, nonzero average, (7), diagonal splitting, translation and subgroup recovery. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Affiliated inclusions, inverse reflection and the inclusion argument applied over the rationals. |
| [Finding](#finding) | [C1973 v1](../../claims/Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Separation by clearing and the intersection obstruction of (4)–(5) for one nonzero component. |
| [Finding](#finding) | [C1962 v1](../../claims/Yin_C_A1962_v1.md#decision-reviewed-log-area) | Two-direction inequality (2) for the signed choice of first operator and each nonzero component. |
| [Finding](#finding) | [C1937 v1](../../claims/Yin_C_A1937_v1.md#decision-reviewed-support-coset) | Fourier criterion for the least supporting subgroup and unitary translation of the bounded transform. |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#statement) | Context for the three ordinary fractions with rational scale, subject here to the additional hypotheses of C1977. |
| [Finding](#finding) | [C1976 v1](../../claims/Yin_C_A1976_v1.md#tests-on-an-actual-fraction) | Comparison with span bounds on a single fraction without the ambient division assumption. |
| [Finding](#finding) | [C1972 v1](../../claims/Yin_C_A1972_v1.md#statement) | Conditional limitation on ordinary fractions of higher powers, outside what (2) supplies. |
