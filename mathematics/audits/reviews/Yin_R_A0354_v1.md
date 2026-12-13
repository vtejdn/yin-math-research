---
author: Yin
---

# Independent review of block ranks and the division closure

## Comparison of block ranks

At 2026-12-13T00:19 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T00:16](../../claims/Yin_C_A0412_v1.md#decision-comparison-of-block-ranks).
I received the fixed work, the research objective and the review assignment in a separate context.
I took no part in development or repair and read no draft, development discussion or defense.
I reconstructed the argument and reported my initial findings before consulting the earlier reviews of its inputs.

The [whole argument](../../claims/Yin_C_A0412_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0412_v1.md#statement), including the square witnesses, the single dominating block alternative, (2)–(5) and the application to complete deletion.
I found no unresolved mathematical dependency at this scope.

### Normalization, spanning and simultaneous attainment

I checked [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) and the applicable parts of its [independent review](Yin_R_A0341_v4.md#regular-graph-filtrations).
The [finite equations](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) for a relative inverse require the output to belong to the image of the adjoint and the residual to be killed by the adjoint.
Consequently one group-ring system with auxiliary variables represents the range module of each regular-closure projection.
On multiplying all coordinates by any central \(e_i\), every lift of a cut output gives a cut lift with the same output.
The kernel of the output map consists precisely of the cut auxiliary solutions with all output coordinates zero.
Polar decomposition therefore gives the difference in C399 (8) on each cut with the same two matrices, allowing an empty auxiliary part.
At the identity cut this identifies the projection trace group with \(\Lambda(G)\).
Discreteness and faithfulness split the regular module into at most \(d(G)\) minimal right ideals by successively taking a smallest nonzero projection below the remainder.

For a central idempotent \(e\) and its range projection \(p\), one has \(ep=p\) and \(pe=e\) on affiliated modules.
Since \(p\in R_G\), commutation gives \(p=e\), and commuting with the group puts it in \(Z(M_G)\).
Inside each simple block the matrix units identify the elementary right ideals, and their direct sum is the block.
Thus each has normalized dimension \(1/n_i\), even if the chosen matrix units do not preserve adjoints.
Diagonal reduction over \(L_i\) gives the asserted ranks with the sum of diagonal traces on matrices.
Applied to \(e_i\), the cut difference formula above expresses the \(i\)-th coordinate vector in the span of group-ring ranks, since nullity is input size times \(r(1)\) minus rank.

For (6), if \(E\) is the initial projection of \(A\), the identities \(AE=A\) and \(A^{[-1]}A=E\) give both kernel inclusions for \(AV\) and \(EV\).
In block \(i\) the image of \(E\) has division-ring dimension \(n_i r_i(A)\), so \(k n_i\) columns can attain the smaller of these two dimensions there.
The finite product combines the choices, and polar decomposition preserves the supports and gives a bounded partial isometry with range in \(E\).
For its initial projection \(P\) and \(F_l:=\pi_{\ker(EV_l)}\), the projection dimension formula gives
\[
  0\le \operatorname{tr}(e_iP)-\operatorname{tr}(e_i(I_k-F_l))
       \le \operatorname{tr}\big(e_i(P\wedge F_l)\big)
       \le \|V_0-EV_l\|_2^2 .
\]
The last inequality follows by restriction to the intersection where the difference acts isometrically.
The first difference is a multiple of \(\tau(e_i)/n_i\).
The minimum of these finitely many positive gaps is positive, so entrywise \(L^2\) approximation gives one polynomial matrix attaining every target.
This includes zero ranks and equality with \(k\) for arbitrary discrete groups under the denominator hypothesis.
Taking adjoints gives the row assertion.
Only bounded entries are approximated.

### From inequalities to actual inverses

The [Schur recursion](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) and its [independent check](Yin_R_A0038_v1.md#whole-argument-finding) apply with constant coefficients.
Each entry of \(D_G\) uses finitely many actual inverse gates, and block sums assemble the entries.
At a new inverse gate the preceding denominator and its Schur complement are both units, making the new border a unit.
On every nonzero central cut the rank of the denominator is its size.
Thus any comparison with total coefficient zero extends by elimination, including on cuts outside \(D_G\).
Condition 1 gives 2 directly.
Under 2 each \(e_i\) tests the two weights coordinatewise, forcing equality by their equal totals.
The square border for \(1-e_i\) preserves the nullity on each cut, giving exactly the claimed witnesses.

If a strict minimum at \(i\) is impossible, no positive vector in all the remaining coordinates can be obtained from a finite nonnegative combination of the differences.
Indeed strict inequalities survive rational approximation, and integer multiples are realized by direct sums.
Adding negative coordinate directions and closing the cone still excludes the all-ones vector, since a sufficiently close finite approximation remains strictly positive after discarding those directions.
The nearest point calculation gives \(w\cdot c=0\) by testing \(0,2c\).
The negative generators then force \(w\ge0\), and the differences yield \(w\cdot v(X)\le0\) for every \(X\).
Since \(w\ne0\), normalization gives a convex combination of the other ranks bounded by \(r_i\), contradicting 3.
This proves 4 and explains why failure yields one block dominating a fixed mixture simultaneously for all matrices.
For \(s=1\) condition 4 is vacuous in its comparisons and the sole block identity is already available.

For \(s>1\), copying by a common multiple of the \(n_i\) and applying (6) truncates each witness to a constant rank with a unit deficit at just its specified block.
Summing all except the \(i\)-th gives the common rank \(a\ge0\) and an excess of one at \(i\).
If \(a>0\), the \(a\)-row compression \(B:=VA\) has full row rank on every block, so \(BB^*\) is an affiliated unit.
For a positive affiliated unit its first scalar compression has zero kernel, since a kernel vector in the affiliated module is killed by the positive square root on that coordinate.
Triangular congruence leaves a positive unit in the complementary corner, proving inversion by scalar pivots in \(D_G\) as in [C132](../../claims/Yin_C_A0132_v1.md#argument).
This argument requires neither bounded inverse nor countability.
The initial projection \(P\) of \(B\) lies under that of \(A\) by kernel inclusion.
Hence \(A(I-P)\) has initial projection equal to their difference, also for \(a=0\) with \(P=0\).
Two applications of (6) now retain the unit excess alone in a scalar in \(D_G\).
Each \(t_jt_j^*\) has support \(e_j\) by faithfulness, so their sum is invertible and multiplying its inverse by the \(i\)-th term recovers \(e_i\).

Given 2, \(q:=n_i\) makes \(p:=q r_i(x)\) integral.
For \(p>0\) the \(p\)-column compression has the same left support as \(A\) by inclusion and trace, and initial projection \(e_i I_p\) by full rank on that cut.
Adding \((1-e_i)I_p\) to its Gram matrix therefore gives an affiliated unit and the displayed support formula.
Blocks with \(p=0\) contribute zero.
Taking diagonal entries and summing recovers the left support, and using \(x^*\) recovers the kernel projection by complementation.
The relative inverse formula then closes \(D_G\) under relative inversion, giving 1.

### Fourier coefficients and the finite-index conclusion

Every finite subgroup order divides \(d:=d(G)\) by its averaging projection.
For a finitely generated subgroup of \(\Delta\), the index \(k\) of the center is finite by intersecting the generator centralizers.
The determinant over the center in [L71](../../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) kills commutators and raises central elements to the \(k\)-th power.
Each element of the derived subgroup has central \(k\)-th power and hence trivial \(k^2\)-th power.
For torsion generators the determinant image is finite abelian, forcing every central element to have finite order.
The finite coset rewriting generates the center by finitely many elements, so it and the subgroup are finite.
This proves closure of \(T\) under products, normality by conjugation and finiteness since any \(d+1\) distinct elements would generate too large a finite group.
It also gives the abelian quotient \(\Delta/T\).

Square summability and constancy on conjugacy classes put every central projection under consideration in \(Z(M_\Delta)\), by subgroup expectation.
The projections in \(R_G\cap Z(M_\Delta)\) form a Boolean algebra, and any disjoint nonzero family has size at most \(d\) by the trace gap.
A family of maximum size partitions the identity into atoms.
Conjugating the amplification by the fiberwise unitary in the proof gives the twist on left translations and preserves the affiliated operations and relative inverses.
Matrix regularity therefore puts the twisted entries in \(R_G\).
For \(\pi\) trivial on \(T\), simultaneous diagonalization on \(\Delta\) gives character twists of \(M_\Delta\).
Each is an automorphism there and maps this finite Boolean algebra injectively into itself, hence permutes the atoms.
The argument requires no invariance of \(Z(M_G)\) under these character twists.
The exponent \(d!\) fixes every atom, forcing \(\chi(g)^{d!}=1\) at each nonzero coefficient for every character occurring in the restriction.

For \(y\notin TK\) the finite direct sum distinguishes \(y\) from every element of \(T\), so \(\sigma(yt)\ne I\) for every \(t\in T\).
The trivial coordinate of \(w\) fixes any phase, and the basis coordinates then force the identity whenever the matrix coefficient has modulus one.
Thus the two finite sums of powers in the proof tend respectively to \(\lvert T\cap\ker\sigma\rvert>0\) and zero.
For some finite tensor degree the two vectors differ, and normality makes the fixed space invariant, yielding a representation trivial on \(T\) detecting \(y\).
The converse inclusion is immediate, so \(g^{d!}\in TK\).
Its image modulo \(K\) has order dividing \(\lvert T\rvert\), proving (2).

The detection hypothesis applies also to the indicated power of any infinite-order element of \(\Delta\).
It therefore forces support in \(T\), giving (3), including the residual finiteness and vacuous detection cases.
For torsion-free \(G\) under this hypothesis only one block remains, and a minimal ideal realizes the reciprocal of its size, so the trace group identifies that size with \(d\).
If instead \(G\) is torsion-free with \(d<\infty\) and \(D_G\ne R_G\), a nonscalar central projection supplies \(g\ne1\), and \(h:=g^{d!}\) has infinite order and lies in \(K\).
Its centralizer has finite index.
The displayed transition elements multiply by cancellation of the intermediate representative, and the identity coset realizes the given subgroup representation on restriction.
Hence \(h\) is invisible even there, and [C399 (4)](../../claims/Yin_C_A0399_v4.md#the-two-operations) transfers failure without a normality restriction.

### Normal subgroups and amenable quotients

With \(d(H)<\infty\), failure for \(H\) gives a nonzero difference of probability weights nonnegative on all the subgroup ranks.
Spanning gives one strictly positive test.
All permutation translates are nonnegative on that test, so their average is nonzero.
The average is constant on each orbit, and invariance of the group trace gives equal block weights there.
This proves (7) with a nonzero coefficient vector of sum zero and central orbit projections in \(M_G\).

I checked the [compression](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) and [lifting](../../claims/Yin_C_A0134_v1.md#lifting-kernel-columns) against [their earlier review](Yin_R_A0166_v1.md#coamenable-subgroups) and checked the additional scope directly.
Normality and orbit invariance make each cut the same diagonal projection in every coset.
Right translation gives the same diagonal trace in each copy for global range and kernel projections on that cut.
The restricted range lies in the global range after closure and is supported on \(SF\), yielding the upper bound in (8).
The restricted kernel embeds into the global kernel on \(F\), giving the lower bound by subtracting from \(n|F|\) after normalization.
For each fixed finite support set the [Følner condition](../literature/Bar19/Yin_U001.md#amenability-and-finite-support-conventions) suffices to squeeze all the finitely many normalized ranks simultaneously.
No countable exhaustion is needed.
After passing (7) to \(G\), the Schur comparison applies by zero total weight.
Under \(D_G=R_G\) the orbit projections belong to \(D_G\) by actual subgroup inclusion, forcing each coefficient nonnegative, a contradiction.
This direction uses no bound on \(d(G)\).

Conversely \(d(G)<\infty\) implies \(d(H)\mid d(G)\) by trace-preserving inclusion.
When \(D_H=R_H\), the bounded columns of the window kernel projection lift into \(D_G\), and separation by the trace vector gives \(YV=0\).
Their right \(H\)-translates span the window kernel after closure, so compression bounds the trace of the global range projection of \(V\) from below by the normalized window nullity.
This lower bound tends to the global nullity.
Both projections belong to matrices over \(R_G\), so a difference smaller than \(1/d(G)\) must vanish by discreteness, inclusion and faithfulness.
At that window \(VV^*\) and \(Y^*Y\) have complementary supports, giving the stated rational formula by positive inversion.
This includes the zero and injective cases.
The [bordered kernel argument](../../ledger/Yin_L_A0074_v1.md#one-diagonal-coefficient-of-a-bordered-pencil) used by [C132](../../claims/Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation) and [reviewed there](Yin_R_A0166_v1.md#maximal-rank-fibers) uses only finite expressions.
For a Schur border the auxiliary coordinates are \(-Q^{-1}C\) times the scalar input on its kernel, so the same graph calculation applies with \(k:=Q^{-1}C\).
The kernel projection compression \(h\) gives the idempotent \(h(1+k^*k)\) with the desired range, whose orthogonal projection is recovered by the scalar formula in L74.
This verifies the extension to arbitrary group cardinalities in (5).

### Source coverage and limits

I checked the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) against [C131](../../claims/Yin_C_A0131_v1.md#statement) and the [later independent check](Yin_R_A0172_v2.md#whole-finding) of its equivalence.
The original C131 decision selected self-review.
The [JZ19 journal source record](../literature/JZ19/Yin_U001.md#epic-rank-linearization) supplies Propositions 6.1 and 4.2 for epicity of the generated regular closure and its dominion in \(U_G\).
They give the balanced tensor equalizer for \(R_G\).
Generator differences telescope for words, including inverses, and clearing the two outer legs including the same \(u\) gives bounded fractions.
The finite-rank identification sends these differences to commutators, with the negative tuple giving \(sP_e b-aP_e t\).
Conversely the two \(L^2\) legs of each finite-rank tensor embed in the affiliated ring and the outer units cancel after balancing.
Thus the existential equation detects \(R_G\) for each affiliated \(u\), including unbounded \(u\), on each finite generating marking.
Complete deletion for the group is therefore equivalent to equality of closures.

For source completeness I checked the [JZ19 regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [C239's approximation](../../claims/Yin_C_A0239_v1.md#the-exact-original-infimum) and the [twist used in C204](../../claims/Yin_C_A0204_v1.md#the-bound-using-individual-column-widths).
The explicit conjugation also appears in [C200](../../claims/Yin_C_A0200_v1.md#the-degree-one-pencil-from-two-reflections) in dimension two.
C412 gives the finite-dimensional calculation and proves simultaneous attainment directly.
I checked the [KLS17 journal record](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup), Definitions 1.9, 1.2 and 2.2, and its inspection of [LS12 Theorem 2.7](../literature/KLS17/Yin_U001.md#recovering-the-specified-blocks-without-the-density-detour), journal pp. 319–321.
The [center-valued lattice](../literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture) and [central-idempotent extension](../literature/KLS17/Yin_U001.md#actual-division-closure-and-central-idempotent-extension) are comparisons only.
No implication from the unresolved G-theory branch or identification of the extended closure with the division closure is required.
I found the recorded source uses adequate at this scope, reusing the inspected source records and the usual finite von Neumann algebra foundations without a fresh audit of the original papers.
This finding leaves open whether distinct weights can satisfy (1), whether every torsion-free group has finite denominator and whether the size in (4) must be one.
It makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Comparison of block ranks](#comparison-of-block-ranks) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Statement](../../claims/Yin_C_A0412_v1.md#statement) | All four conditions, the alternative and square witnesses, (2)–(5) with their separate hypotheses and the A0003 application. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Argument](../../claims/Yin_C_A0412_v1.md#argument) | Whole proof including (6)–(8), separation, both projection recoveries, finite-dimensional representations, both transfers, sources and limitations. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Rank groups](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Dimension difference on central cuts, semisimplicity, subgroup inclusions and finite-index equivalence. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Schur recursion](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant-coefficient rectangular realization and actual inverse gates. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Positive pivots](../../claims/Yin_C_A0132_v1.md#argument) | Inversion over the division closure of a positive matrix invertible over the affiliated ring. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Kernel criterion](../../claims/Yin_C_A0132_v1.md#consequences-for-the-unrestricted-equation) | Recovery from group-ring kernels by finite borders, including arbitrary cardinalities. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Coset windows](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices) | Both bounds, cut normalization and finite supports. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Lifted columns](../../claims/Yin_C_A0134_v1.md#lifting-kernel-columns) | Right translates, separation and the lower bound for the lifted range. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Regular-closure membership and equality of closures for complete deletion on every finite marking. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Scope of deletion with existential witnesses for each affiliated input only. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Polynomial columns](../../claims/Yin_C_A0239_v1.md#the-exact-original-infimum) | Approximation mechanism and the additional finite rank gaps. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Center and torsion](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup) | Finite conjugacy and finite normal subgroup distinction under bounded subgroup orders. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Finite-index center](../../ledger/Yin_L_A0071_v1.md#central-fourier-coefficients-and-finite-index) | Determinant at the center and on the derived subgroup. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Unitary twists](../../claims/Yin_C_A0204_v1.md#the-bound-using-individual-column-widths) | Regular representation twisted by genuine unitary representations. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Lattice](../literature/KLS17/Yin_U001.md#the-permitted-trace-lattice-and-the-conjecture) | Comparison with Definition 1.2 over the complex numbers. |
| [Comparison of block ranks](#comparison-of-block-ranks) | [Extended closure](../literature/KLS17/Yin_U001.md#recovering-the-specified-blocks-without-the-density-detour) | The distinct closure in LS12 Theorem 2.7. |
