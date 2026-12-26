---
author: Yin
---
# Finite displacements and recovery from Schur tensors

## Finding

At 2026-12-26T11:14 UTC I found the full statement and argument of [C1945 v1, initial decision of 2026-12-26T11:12 UTC](../../claims/Yin_C_A1945_v1.md#decision-initial) correct under the stated size minimality and \(n\ge2\).
I reviewed the fixed text for Yin as an isolated agent outside proof development.
I first checked the argument against the two Task contracts and the relevant mathematical passages of its inputs, without drafts, development discussions, author defenses or prior verdicts on C1945.
I then checked the seven selected dependency decisions and the coverage of their findings.
The [C131 v2 finding](Yin_R_A0165_v2.md#division-closure-criterion) is a self-review, and I independently checked the Gram inversion used here.
The independent findings on [C892](Yin_R_A0849_v1.md#finding), [C113](Yin_R_A0150_v1.md#whole-finding), [C837](Yin_R_A0791_v1.md#finding), [C157 v2](Yin_R_A0278_v1.md#direct-construction-and-exact-constructed-rank-bounds), [C910](Yin_R_A0867_v1.md#finding) and [C1899](Yin_R_A1863_v1.md#finding) cover the uses specified below.

### The quotient and the spectral estimate

At output site \(x\), displacement \(t\) selects exactly the input \(t^{-1}x\).
For a row \(u=rP\) the squared norm of evaluation at \(x\) is the \(x\)-diagonal of \(uu^*\), equal to \(\tau(uu^*)\) by right translation.
Consequently zero row evaluation is equivalent to \(rP=0\).
The orthogonal lift off this kernel costs at most \(\alpha_E^{-1}\) in each row, and summing squares proves both surjectivity of the parametrization and the stated bound on the lift.
Left multiplication by \(B_s\lambda_s\) evaluates the input rows at \(s^{-1}x\) and multiplies their operators by \(\lambda_s\) on the left.
This gives (1) with row labels \(st\), and the same diagonal calculation gives the output norm.

For each input site \(y\) the positive compression of \(D_\delta\) to \(Ey\) has ordinary trace \(|E|\mathrm t(D_\delta)\), an upper bound on its norm.
Summing over the columns of the least norm lift of a unit field gives
\(\|D_\delta ZP\|_{\rm HS}^2\le\|D_\delta Z\|_{\rm HS}^2\le |E|\mathrm t(D_\delta)\alpha_E^{-2}\).
The orthogonal part costs at most \(\delta^{-2}\|A_Ew\|_2^2\) by spectral calculus, including the endpoint \(\delta\).
Take the infimum first and then let \(\delta\) decrease to zero if \(b(E)=0\).
Normality of the finite trace removes the open spectral interval, while \(B=BQ\) gives the other implication in (2).
If a nonzero finitely supported field were killed, its operator would have a nonzero finitely supported output in \(\ker B\).
Such a vector is the value of a group-ring column at \(\delta_e\), excluded by C892 since \(1<n\).

### Fixed cardinality

In the two formal lists, traciality makes a Gram entry a Fourier coefficient of \(P_{jk}\) at \(a^{-1}b\).
After simultaneous subselection, constant differences define equivalence classes since \(a^{-1}c=(a^{-1}b)(b^{-1}c)\), and entries between classes tend to zero by square summability.
Every relation in a fixed diagonal block is an exact relation among the corresponding rows at every stage, even with repeated positions.
Thus the kernel of the block limit lies in each actual kernel.
On its orthogonal complement the positive minimum persists by finite-dimensional norm convergence, forcing eventual equality.
Applying this argument to sequences of distinct kernels or of collapsing positive eigenvalues rules out both.
In particular there are finitely many pairs of quotient spaces in Euclidean coordinates, with uniformly equivalent actual norms.
Each formal map into the \(s\)-indexed positions is fixed and descends because \(\lambda_s\) preserves zero rows.
The resulting finite list of operators gives a common lower bound for the positive \(b(E)\), hence for positive \(\gamma(E)\) by (2).
Taking the minimum over finitely many cardinalities gives the claimed uniformity.
For two sequences of tuples matching tests on a finite exhaustion of the group, any such subsequence of the first sequence forces the same constant and escaping differences in the second.
Both eventual kernel pairs then agree, so the two operators are simultaneously bounded below or simultaneously fail that condition.
This proves finite determination without an effective test for a spectral gap.

### The Schur complement and its ranks

Right cosets of \(\langle S_0\rangle\) give identical copies of the convolution operators, preserving the trace at the identity and excluding smaller fractional matrices there.
Write the fractional rank as \(k+\theta\) with \(0<\theta<1\).
Every one-column deletion has integer rank \(k\).
Discarding zero increments in that deletion preserves its closed span, so minimality forces \(n=k+1\), also for the other size by adjunction.
Selecting independent rows of the deletion gives the claimed full pivot.
For each thinner matrix \(D\) the dimension of \(\ker B\cap\overline{\operatorname{im}D}\) is the integer \(\operatorname{rk}D-\operatorname{rk}(BD)\) in \([0,1-\theta]\), hence zero.
This also applies to \(B^*\).

Each leading principal block of \(A^*A\) is an injective Gram matrix and hence invertible over the affiliated ring by equality of the two support traces.
Successive scalar Schur complements are therefore units, and scalar division closure gives their inverses inductively, yielding \(A^{-1}=(A^*A)^{-1}A^*\) over the closure.
Block elimination gives \(\operatorname{rk}x=1-a\), so the relative inverse has \(zx=q\ne0\), \(qz=z\), \(xp=0\) and \(p\ne0\).
Clearing a nonzero constant column \(u\) in \([C,u]\) gives rank one plus an integer by minimality.
If \(Lu=0\), equality of closed ranges would force the entire nonzero left kernel into \(u^\perp\otimes\mathcal H\), contradicting the thinner image test.
Thus \(Lu\) has rank one and is a unit, as is \(vR\) by adjunction.

In differentiating \(LBR=x\), the two outer terms vanish since \(BR\) and \(LB\) use only the last coordinate and the last entries of \(L,R\) are constant.
This gives (3) in the indicated order.
A nonzero linear combination of the \(zL_i\) is a nonzero \(z\) times a unit, and the same argument works for \(R_jp\) on the other side.
Thus both tensor ranks are exactly the coefficient rank, including zero coefficients.
The denominator of C157 v2 commutes with \(p\) because its defining positive terms lie in the two diagonal corners.
It clears the chosen minimal factors and is an affiliated unit, so preserves independence.
The trace pairing on bounded factors is nondegenerate by faithfulness, so \(\Theta\) gives the same ordinary rank.
The opposite maps from \(p\mathcal H\) to \(q\mathcal H\) and from \(q\mathcal H\) to \(p\mathcal H\) have independently variable inputs and orthogonal outputs, proving (4).

### External rows and the truncation bounds

If the external rows missed a direction \(u\ne0\), then \((Bu)^*\) would be a nonzero annihilator for the adjoint kernel supported in \(H\).
C910 applies to this row since its rank is one by minimality.
In that estimate the closed span of finite solutions has integer dimension at most \(n-2\) by the thinner image test and the positive kernel defect.
Its compression to \(W\) thus bounds the finite nullity by \((n-2)|W|\), giving the required doubling of output sites.
Intervals in an infinite cyclic subgroup have expansion ratio tending to one for any fixed nonempty support there, and the trivial subgroup fails doubling at its singleton.
Adjunction gives the column assertion as \(J=J^{-1}\), proving (5).

Slicing each tensor in either factor gives exactly the opposite minimal factor span.
The two spanning assertions therefore clear all entries of \(X,Y\) with the same \(c\).
The bounded column \(Y\) has \(BY=0\) and last entry \(pc\ne0\), so \(\xi\ne0\) by faithfulness.
Evaluation of the second factor at \(\lambda_y\) uses the coefficient at \(y^{-1}\) without conjugation, giving (6).
Any column annihilated by every \(X(t)\) gives a zero Fourier series and hence a zero combination of independent entries.
The \(X(t)B_g\) thus contain a finite spanning list.
Also \(qT_g=K_g\), so each required row is a limit of linear combinations of rows of \(T_g\) and belongs to their finite-dimensional span.
This proves (7) for both lists with a common finite \(D_0\).

In (8) the rank-one test has a nonzero right functional after compression because the summed diagonal of \(P\) at \(e\) is \(a>0\).
Evaluating \(\Pi_W P\) on \(\xi/\|\xi\|\) gives the other inequality.
For \(h\notin FE\) the entries at \(y=h^{-1}\) in (7) all have \(ty^{-1}=th\notin E\).
Summing the squared Cauchy–Schwarz bounds counts each selected entry at most once in its tuple.
Taking the larger fixed coefficient norm divided by \(\|\xi\|\) gives (9) with the minimum of the two errors.
Strict positivity of \(m(FE)\) follows from finite dimensionality and the finite support exclusion.
In the comparison with C1899, \((P+B^*B)B^\dagger=B^*\) by the initial and final support identities.
The primitive and target both satisfy \(T=QTP\) since \(PB^*=0\).
Simultaneous right translation and Hilbert–Schmidt limits preserve this identity, giving ratio one whenever the result is nonzero.

### Recovery without enlargement

The intersection of \(H\) with \(\langle S_0\rangle\) has infinite index by the row expansion.
Indeed a finite subgroup generated by \(S_0\) fails expansion on itself, and finitely many left cosets of an infinite cyclic subgroup give intervals whose exponents change by bounded shifts under each fixed left multiplier.
Only finitely many right cosets of the intersection and finitely many points are forbidden at each row translation.
Left multiplication preserves the kernel, and a constant input permutation transports the displacement test isometrically by conjugation.
Disjoint translated supports make the coordinate sum of each coefficient matrix its single nonzero row, giving (10).

Since the entries of \(X,Y^*\) are separately independent with orthogonal left supports \(q,p\), the combined trace map on the group ring is onto by Fourier uniqueness.
The prescribed \(h\) is nonzero and has rank one by scalar integrality.
Thus \(h\) is injective and \(h^*\) has dense range, preserving finite ranks and giving \(Yh^*\delta_e\ne0\) by faithfulness.
Multiplying the paired commutator sum by \(h,h^*\) gives exactly \(sP_e(pt)-(sp)P_e t\) with \(s=hc,\ t=ch^*\), both bounded affiliated units.
The first factors of the adjoint summands have zero identity coefficient by \(\tau(hY^*)=0\), while \(\tau(hX)=v\) realizes (10).
Both lists therefore recover the same new kernel vector from the identity row alone, proving the last estimate with \(F=\{e\}\).
The result leaves positivity for arbitrary finite sets open and imposes no such truncation estimate on arbitrary witnesses.
It supplies no completion verdict for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1945_v1.md#decision-initial) | Fixed selection of 2026-12-26T11:12 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1945_v1.md#statement) | All quantifiers, fixed cardinality, coefficient ranks, both recovery estimates and their witness restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1945_v1.md#argument) | Whole proof (1)–(10), matrix comparison and identity-row construction including the final inequality. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Size, both defects and avoidance of all thinner closed images. |
| [Finding](#finding) | [C113](../../claims/Yin_C_A0113_v1.md#decision-finite-syzygy-defect) | Integer rank increments and full square pivot in the column deletion. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column dimensions and relative inverse support identities. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Leading Gram blocks and scalar inversion for the group-ring pivot. |
| [Finding](#finding) | [C157 v2](../../claims/Yin_C_A0157_v2.md#decision-reviewed-projection-rank-cost) | Compressed primitives, common positive denominator, rank addition and paired commutator sign. |
| [Finding](#finding) | [C910](../../claims/Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion for both annihilating rows, cyclic exclusions and infinite index. |
| [Finding](#finding) | [C1899](../../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | Matrix identity (3) with the alternative clearing factor for comparison. |
| [Finding](#finding) | [C1921](../../claims/Yin_C_A1921_v1.md#limit-of-the-test) | Motivation for the displacement question and the compressed norm only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Canonical trace convention and right-coset transfer. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Equation (1) for the projection on the chosen finitely generated subgroup. |
