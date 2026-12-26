---
author: Yin
---

# Independent review of the two spans in C1976 v1

## Finding

At 2026-12-26T16:29 UTC I independently checked the full [C1976 v1 proposal](../../claims/Yin_C_A1976_v1.md#decision-initial) of 2026-12-26T16:27 UTC for Yin.
I worked in a separate agent context with no role in developing the argument.
I first assessed the fixed statement and proof, the relevant Task contract and the mathematical passages used from the six direct inputs, without development discussions, drafts or prior findings.
I then checked the selected decisions and review coverage of those inputs.
I find the statement proved, with one minor clarification concerning nonnormal subgroups below.

### Span dimension and finite relations

Right clearing preserves the annihilating rows.
For bounded entries put \(D_0=\mathbb E_K(w_0w_0^*)\), so \(\mathbb E_K((cw_0)(cw_0)^*)=cD_0c^*\).
By faithfulness \(cw_0=0\) is equivalent to \(cD_0^{1/2}=0\), hence to \(c\,s(D_0)=0\).
Taking rows of the complement of any proposed projection proves minimality of \(s(D_0)=e_K(w)\), and left clearing extends the test to affiliated rows.
This identifies the span with the projected row module.
For a map \(x\mapsto xD\) on such rows, take \(D\) supported on the domain projection on the left.
Relative inversion identifies the image with the rows on the right support of \(D\), while the kernel lies on the difference of the domain projection and the left support.
Equality of the two support traces proves additivity and the asserted splitting.

For \([K:A]=h\), each group element acting on the right in coordinates \(A g_i\) permutes blocks with right \(A\)-translations as entries.
The summed trace on group elements is \(h\) times the group trace, hence so is the normal extension, including on matrix projections.
One wording detail in the [first-row argument](../../claims/Yin_C_A1976_v1.md#dimension-of-a-left-span) matters when \(A\) is nonnormal.
A single left translation takes \(A\) to \(gA\), which need not be a coordinate coset \(A g_i\).
The translates **together** span all coordinates, since the first space contains \(\delta_e\).
The closed kernel of the right action with zero first row contains that space and is invariant under every left translation, so the claimed uniqueness holds.
Subtracting the sum with the prescribed first row now gives the expansion, and restricting the larger span gives \(r_A(w)\le h r_K(w)\).

On an abelian support piece where some coefficient survives, the two end coefficients are units after trimming and shifting, and the piece of \(v\) is nonzero by minimality.
Thus the length is positive and the companion is invertible by solving for the first coordinate using the constant coefficient on the left.
For \(A_0=Y^*\) the required pair is \(P^*,(Q^*)^{-1}\), since \(Q^*P^*=e^{-d}P^*Q^*\).
Extending the companion adjoint by the identity off its corner, the maximum of the two pointwise positive log norms for it and its inverse is finite almost everywhere.
The mass outside \([-Cn,Cn]\) is bounded by the matrix size times the measure where this maximum exceeds \(C\).
This contradicts C1973 (3) at center zero as \(C\) increases.
The annihilator thus consists exactly of rows killing \(e_K(v)\) in every entry, giving (1) and the finite-index lower bound.

For a division subring with the ambient identity the same companion calculation needs no commutativity.
For either the companion or its inverse of size \(h\), cutting all entries at \(e^u\) leaves norm at most \(h e^u\).
The strict upper tail beyond this value costs at most the sum of the discarded entry ranks.
Integration in \(u\ge0\), with the finite initial interval of length \(\log h\), bounds both upper logarithms.
This contradicts C1973 (2) since \(I_T(Q)/T\to0\) by bounded convergence.

### Realization on a finite corner

The symmetric lists have the dimensions of the lists starting at power zero by a common right shift.
Successive split inclusions and then coordinate projections give the algebraic direct sum in (7), with total trace \(S\) bounded by the supremum and first summand nonzero.
For each maximal placement the residual initial projection has zero corner with the remaining space, by polar decomposition.
Its central support is therefore orthogonal to that of every later complement, including the final one.
If \(z\) supports the latter centrally, then \(m\tau(z)\ge m-S>m(1-\tau(z_1))\).
Hence \(ze_1\ne0\) and every \(ze_i\) is placed in full.
Right multiplication by the partial isometry adjoints gives the indicated left module identifications.

Truncating a row on \(f\) to the first finitely many ranges costs at most their omitted trace.
Each of the three maps preserves the bound furnished by the scalar left support of a row difference, with the same trace in the larger group.
The graph completeness argument of C714 applies to both algebras and to finite rows, since summable successive graph distances give coincident limiting tail meets and joins and preserve zero vertical intersection.
Rank continuity of multiplication extends both inverse identities and the intertwining identity.
On the projected coordinate rows the extended maps thus give \(Y=fY\ne0\) and a corner unit \(C\) with \(YP=CY\).
Nonvanishing follows already on the retained first summand.
Taking adjoints gives (2) and C1973 applies with a positive orbit trace and some finite length with \(2s_l>t\).
Polar decomposition preserves the absolute logarithmic law under adjoint and inversion, giving the stated positive lower limit without attainment of the supremum.

### Each occupied coset and the rational conclusion

The common right action by \(Q\) gives the bijection in (3) with factors \(e^{-dj}\).
Separation after clearing both sides makes projection onto one double coset a well-defined quotient of spans.
For its stacked list, C1973 (9) applied to \(cX,D_n\) identifies the kernel with that for \(cXe\).
Distinct \(x_iL\) give \(\mathbb E_L(x_i^*x_j)=\delta_{ij}\), so \(eX^*Xe\) has trace \(\mathrm t(e)\) and norm at most \(m_s\) since \(XX^*=m_s I_n\).
Its support trace is at least \(\mathrm t(e)/m_s\).
The first entry of each block belongs to the full span, and conjugation by \(s^{-1}\) takes these entries to \(v_sP^j\) and \(L\) to \(L_s\), preserving the trace.
Thus \(\mathrm t(e)\ge r_{L_s}(v_s,P;n)\), giving (4) in either direction.
Equality of \(Kuh_1,Kuh_2\) means \(h_1h_2^{-1}\in H\cap u^{-1}Ku\).
Finite-index expansion thus uses at most the stated \(N\) representatives in total.
In (5) each denominator label satisfies \(H_0\le H\cap u^{-1}Ku\), and intersecting \(sL_s s^{-1}\) with \(sH_0s^{-1}\) retains finite index.
Virtual abelianness there would pass up to \(L_s\), contradicting the linear lower bound.
The argument needs only the indicated direction of finite index, separately at each label.
For \(K=u_0Hu_0^{-1}\), this is exactly finite index in \(H\) of its intersection with \((u_0^{-1}u)^{-1}H(u_0^{-1}u)\).

Under (6) subgroup inclusion preserves inverses and the closures are stable under adjoints.
Taking adjoints turns a left independent sublist into a right independent one, whose extension to a right basis shows that tensoring preserves its independence in the tensor product.
Injectivity then gives independence in \(U_H\), and taking adjoints back gives equality of the two span dimensions since a maximal independent sublist already spans.
The first \(\lfloor m_sN\rfloor+1\) entries yield a recurrence of positive degree at most \(m_sN\) with invertible end coefficients.
C513 applies to the actual division closure on \(L_s\) if it is locally indicable, giving integrable upper logarithms also for inverses and hence the preceding contradiction.
For rational coefficients the division closure lies in the regular closure.
In C516 (1) both thresholds at \(e^{-u}\) and \(e^u\), respectively, are at most \(e^{-u}\).
Integration for \(0<u<T\) bounds \(I_T(B)\) by the truncated omitted-zero negative logarithm of the direct sum, unchanged by zero padding.
This proves divergence and the replacement in the product estimate.

The cited decisions and their independent findings cover the direct uses below.
I found no missing substantive source for these steps and did not repeat reviews of the inputs' underlying literature.
The result gives conditional obstructions for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
It neither establishes (6) in general nor supplies an unconditional torsion-free example.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1976 v1 proposal](../../claims/Yin_C_A1976_v1.md#decision-initial) | Fixed selection of 2026-12-26T16:27 UTC and its six direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1976_v1.md#statement) | All hypotheses and conclusions (1)–(6), including the unital division subring case, individual labels, and the truncated rational bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1976_v1.md#argument) | Whole proof, including restriction to nonnormal subgroups, the split union (7), central cut, rank extension, both coset directions and the rational recurrence. |
| [Finding](#finding) | [C1973](../../claims/Yin_C_A1973_v1.md#decision-reviewed-each-double-coset) | Both corner inequalities for the adjoint pair, pointwise exclusion, separated components and test (9), covered by [R1940](Yin_R_A1940_v1.md#finding). |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated support modules and relative inversion, dualized to rows, covered by [R340](Yin_R_A0340_v1.md#whole-finding). |
| [Finding](#finding) | [C1900](../../claims/Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | Finite quotient block recovery in [R1864](Yin_R_A1864_v1.md#finding), with the nonnormal right action checked here. |
| [Finding](#finding) | [C714](../../claims/Yin_C_A0714_v1.md#decision-reviewed-scalar-parameters) | Rank completeness by graphs in [R665](Yin_R_A0665_v1.md#finding), independent of determinant hypotheses. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Part 2 for the division closure on a locally indicable group, including inverse elements, covered by [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both fixed integral tests in (1) with zero omitted, covered by [R459](Yin_R_A0459_v1.md#finding). |
