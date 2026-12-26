---
author: Yin
---

# Rational kernels in one copy and in repeated copies

## Finding

At 2026-12-26T16:14 UTC I independently reviewed for Yin the entire statement and argument of [C1974 v1, initial decision of 2026-12-26T16:11 UTC](../../claims/Yin_C_A1974_v1.md#decision-initial), Git blob a61935f2e1bdbe97f76a47f70ae3d1abf8fdea2f.
I worked in an isolated agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the pertinent arguments of the direct dependencies, without development dialogue, drafts, defenses or prior verdicts on C1974.
I then checked the selected decisions and review scopes of those dependencies.

**The argument proves the statement.**
The first part gives an exact criterion for equality under the finite nilpotence bound.
The example attains the claimed gap for a different trace, even with the simultaneous subgroup restrictions.
The gap question for the regular trace and the general deletion question in A0003 remain open here.

### Pointwise optimization and integration

Use the quotient map \(\pi_x:R\to R/Q_x\) entrywise.
Relative inverses and support identities descend by restriction to clopen neighborhoods, so the normalized rank of \(\pi_x\) applied to a matrix is a Sylvester rank on \(R\).
In the quotient each minimal right ideal contributes \(1/d_x\) by the decomposition of the unit.
Lifting a generating projection as an element of \(R\) and applying C420 bounds \(d_x\) by \(B\).
Thus the set of attainable kernel dimensions at a fixed width is finite and contains zero.

In C1970 (1) and (5) take \(A_k=A^{\oplus k}\) and this rank.
The loss from \(ka(x)\) for \(T_Z=I-A_kZ\) is exactly \(r_x(A_k-A_kZA_k)\), whose infimum is the loss for all admissible kernels.
The global inclusion holds since \(T_Zv=0\) implies \(v=A_kZv\).
The product \(T_ZT_V\) uses the parameter \(Z+V-ZA_kV\), so its rank is bounded by both ranks at every point.
By C788 and C420 there are countably many distinct locally constant rational rank functions.
Successive products along representatives therefore approach the pointwise maximum of the nullities from below.
Each product gives one admissible global test, and the trace of every kernel projection is its integrated dimension by the clopen partitions.
Monotone convergence gives the first identity in (1), without a claim of attainment of the trace supremum.
Direct sums give superadditivity at each \(x\), and division into blocks gives convergence of \(h_k/k\) to \(h\).
Domination by \(m\) proves the second identity.

### The minimum and the compression

In C1954 the separating element for \(x\) and a compact set disjoint from \(K_x\) uses \(a\in P_x\setminus P_w\) at each point \(w\) of that set.
The sum of translates of \(aa^*\) in C420 (2) is invertible on its central support, and a finite subcover and addition give the required separator \(t\), with zero allowed for the empty set.
This step works with torsion.
It gives \(\pi_v(t)=0\) for every \(v\in K_x\).
For \(c=\min_{K_x}r_v(L)\) and \(l\) rows, adjoining \(tI_l\) therefore preserves the ranks on \(K_x\) and raises every rank below \(c\) to at least \(l\ge c\).
For the resulting matrix take enough copies \(N\) to make \(Nc\) integral.
The minimum construction in C788 removes a rational initial subprojection of rank \(Nc\) by full row compression, using zero if \(c=0\).
The remaining matrix has rank exactly the excess over \(Nc\).
Its entries vanish at a minimizing \(w\in K_x\), hence at every maximal successor \(y\) by \(P_w\subseteq P_y\).
Such a successor exists, and \(t\) vanishes there, proving (5).

For (2) the kernel inclusion gives the necessary bound at every point by subtracting nullity from \(km\).
Conversely (5) for \(A_k\oplus C\) extends the lower bound \(j\) to \(K_x\).
The extra summand \(tI_j\) on the \(C\) side then makes the bound global without increasing the cost at \(x\).
For \(j>0\), C420 (3) gives \(W\) with \(j\) independent columns everywhere, hence with zero kernel in the affiliated algebra.
Every initial collection of columns is injective, so each leading Gram block is an affiliated unit by properness of the involution and finiteness.
Eliminating the preceding block leaves a scalar unit over \(D\) with inverse in \(D\).
This verifies the C131 v2 pivot argument also for the possibly unbounded rational entries here.
Thus \(E\) is a rational projection of rank \(j\).
Projection of its image to the last coordinates has image in \(\operatorname{im} C'\) and kernel \(J\ker((I-E)J)\), globally and after applying \(\pi_x\).
The first coordinates of this kernel belong to \(\operatorname{im} A_k\).
Rank subtraction gives \(h_k(x)\ge j-r_x(C')=j-r_x(C)\), also immediate for \(j=0\).
Taking \(j=km\) yields equality in (2) with an actual minimum.

### Probabilities, equality and subgroup reduction

The constraints in (2) persist on \(\overline{Y_x}\), so integration bounds \(h_k(x)/k\) by every feasible \(\int a\,d\nu\).
For the reverse inequality put \(c=\min_{y\in Y_x}(ka(y)+r_y(C))\).
The compression with \(Nk\) copies and \(j=\lfloor Nc\rfloor\) costs \(Nr_x(C)\).
The rounding loss divided by \(N\) is less than \(1/N\), proving (6).
For a finite list, the convex hull of the displayed vectors in C1974 is compact.
If its sum with the closed nonnegative orthant missed zero, the nearest point \(u\) would satisfy \(u\cdot v\ge\|u\|^2>0\) for every vector in the hull and \(u_i\ge0\) by the coordinate rays.
There are finitely many original vectors, permitting rational approximation with positive last coordinate even if \(h(x)\) is irrational.
Clearing denominators gives a direct sum of tests and a positive \(k\) contradicting (6).
The resulting finite probabilities admit a diagonal limit on the countable clopen partitions of \(\overline{Y_x}\).
The nested interval construction preserves their consistent limiting masses, hence every constraint and the upper bound on the integral by local constancy.
This proves (3).
In C412 the Schur denominator is invertible on every central cut, so its rank contributes the same integer at every point, independently of any global denominator assumption.
It cancels against the total mass one in the probability comparison.

Now \(m-h(x)\) is the maximum mean deficit, and \(m-h_1(x)\) is the minimum matrix cost.
The cost minus the deficit is \(h(x)-h_1(x)\ge0\), so equality of integrals is precisely (4) almost everywhere.
In particular a maximum mean deficit off the rank lattice forces strict inequality at that point.
Under (7) the point masses give \(h(x)=\min_{Y_x}a=c\), and the identity test, or zero when \(c=m\), yields \(h_1(x)\ge\lfloor c\rfloor\).
Surjectivity at \(y\) realizes \(1/d_y\) by a scalar.
Uniqueness over \(P_y\) permits separation of all lower ranks from \(y\), giving this exact minimum after adjoining the separator.
Equality for every matrix would force \(1/d_y\in d_x^{-1}\mathbb Z\).

If \(d_x=1\) and (7) fails, the same uniqueness permits the separator \(b\) vanishing at the offending \(y\) and invertible wherever \(r_w(C)\le r_x(C)\).
Positive single nullity would force \(1-bZ\) to vanish at \(x\), hence at \(y\), where its value is one.
Zero limiting nullity would concentrate a minimizing probability where \(r_w(C)>r_x(C)\), violating feasibility.
This proves the converse, and countably many rank functions and row counts suffice to take one exceptional null set when \(B=1\).
For countable groups the coset copies of the smaller regular representation preserve and reflect supports and units as in C158 v2.
Each individual rational test and \(A\) use finitely many labels, giving the asserted supremum over subgroups at each width and hence also after taking the supremum of the rates over all widths.
One repeated test strictly exceeding the global single rate already gives a gap in its finitely generated subgroup, whose single rate cannot increase and whose regular closure inherits the bound.

### The free product and the three evaluations

For the stack of width \(n\), restriction to \(w\) gives the upper bound (9) in any coupling.
In the free product the two positive Gram matrices are free over \(M_n(\mathbb C)\) by entrywise centering.
The meet of the \(i\)-th kernel with \(w\) has trace \(\operatorname{Tr}w-\operatorname{rk}(L_iw)\).
Subtracting C515 (2) from \(n\) gives precisely the minimum in (9) with summed diagonal trace.
Each border in C1330 adds a fixed identity rank in every evaluation.
For one diffuse selfadjoint the largest nonzero scalar minor has only finitely many zeros, and the identically zero case has rank zero.
Induction using the same \(w\) in all evaluations therefore gives integral ranks and domination of arbitrary bounded selfadjoint substitutions.
For (10) the minimum of the weighted sum is at least the weighted sum of the minima.
This preserves the inequality under each free Haar extension, and the fixed Schur rank increments cancel through every common rational operation.

The coordinate column substitution gives \(r_x(F_j)=n_j\) since the factorization also bounds this rank above.
The two substitutions for \(W_1\) separately force full rank of \(F_1\) and \(1-F_1\) at \(x\).
In the common matrix substitution the dimension \(dn_j\ge jl\) allows the range \(I_j\otimes e\) for each partial isometry.
The same \(e\) for all \(j\) splits every polynomial matrix into \(l\) copies at \(y\) and \(d-l\) at \(z\), with normalized trace dividing by \(d\).
Thus (10) holds simultaneously.
The Cayley maps and inverses recover the selfadjoint parts of the \(F_j\) in all three evaluations.
C1330 gives faithfulness and common recovery even for repeated scalar inputs.
Its construction uses only the free adjunctions and rational operations checked above, so no equality of the three rank functions is needed.
The last free adjunction preserves faithfulness by the reduced tensor decomposition.

Each individual division closure is a division ring by integral ranks and scalar bordering.
For a nonzero matrix factored as \(UV\) over such a ring with \(U\) of full column rank and \(V\) of full row rank, put
\[
                Z=V^*(VV^*)^{-1}(U^*U)^{-1}U^* .
\]
Then \(UVZ\) and \(ZUV\) are the projections onto the images of \(U\) and \(V^*\), respectively, and \(ZUVZ=Z\).
Thus relative inverses stay in the ring, with zero handled separately.
Componentwise calculation therefore embeds the regular closure into their product and excludes nonzero scalar nilpotents.
The support of \(1-F_1\) is \((1,0,1)\), central in the represented algebra.
A feasible kernel has defining rank \(k\) at \(y\), hence at least \(\lceil\lambda k\rceil\) at \(x\).
For \(k=qd+j\) the displayed block test attains these bounds and has zero rank at \(z\), including \(j=0\) by omission.
Thus (8) holds, the gap is \(\beta_x(1-\lambda)\), and the limiting rate is attained exactly at multiples of \(d\) since \(\beta_x>0\).
Taking \(l=1\), large \(d\) and \(\beta_x\) near one gives both extremes.
The complementary projection violates (10), excluding \(p\in D\).

### The simultaneous change of marking and source scope

Centering old coefficients leaves the total word in \(a,b\) unchanged, and any scalar contribution from that free factor requires an identity word.
Freeness therefore kills the trace at every nontrivial projected word.
The basis construction in C1331 gives the uniform bound \(K\) for both signs.
An intervening word containing \(b'^{\pm1}\) consumes at most \(K\) letters at either adjacent end.
For a pure run the separating exponent has absolute value at least \(D_i+D_j-K\) for equal signs and at least \(|D_i-D_j|-K\) for opposite signs with distinct indices.
For opposite signs at the same index it is the nonzero intervening exponent by reduction.
Exterior runs retain at least \(D_i-K\) letters.
Thus each subgroup injects under the same projection, realized by the stated basis change since each replacement multiplies by a word in the fixed letters.
Precomposition preserves all images and transports the tests by the inverse automorphism.
The old generator of trace \(1/2\) still has a nonidentity preimage, so even the finite ball restrictions leave the global trace nonregular.

I checked the ten selected inputs at the uses below, including their recorded statement and argument coverage.
The selected [C131 v2 finding](Yin_R_A0165_v2.md#division-closure-criterion) is a self-review, and the Gram argument above checks the required extension independently.
The other nine selected findings have independent coverage of the cited steps.
I found no missing source input at these uses.
I used the established project results at their indicated scopes without reauditing the entire underlying literature or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1974 v1 statement](../../claims/Yin_C_A1974_v1.md#statement) | All quantifiers, (1)–(4), the division quotient criterion, countable reduction, (8), attainment and prescribed subgroup traces. |
| [Finding](#finding) | [C1974 v1 argument](../../claims/Yin_C_A1974_v1.md#argument) | Whole argument including (5)–(7), (9)–(10), all compression, limit, evaluation and marking steps. |
| [Finding](#finding) | [C1970 v1](../../claims/Yin_C_A1970_v1.md#decision-reviewed-rectangular-loss) | Equations (1) and (5) for each point rank, globally admissible tests and superadditivity. |
| [Finding](#finding) | [C788 v1](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Quotient operations, countable clopens, measures, maximal successors, uniqueness, surjectivity and propagation of a minimum. |
| [Finding](#finding) | [C420 v1](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Uniform rank denominators, central supports and simultaneous compression in either direction, including torsion. |
| [Finding](#finding) | [C1954 v1](../../claims/Yin_C_A1954_v1.md#decision-reviewed-positive-maxima) | Compact separation by an element with central supports, checking the precise ideal order and torsion scope. |
| [Finding](#finding) | [C412 v1](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Fixed Schur rank adjustment on all central cuts for the group-ring comparison. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar Gram pivots and their applicability to an injective rectangular affiliated rational matrix. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Preservation and reflection under subgroup inclusion of supports, relative inverses and ranks. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Bordering, free products, algebraic injectivity and common rational recovery through the faithful marking. |
| [Finding](#finding) | [C515 v1](../../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Nullity formula (2) for the two bounded positive Gram matrices free over the complex matrix algebra. |
| [Finding](#finding) | [C1331 v1](../../claims/Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) | Choice of the distinguished basis member and the uniform run bound for the simultaneous substitution. |
