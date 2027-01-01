---
author: Yin
---

# Integral Schur realizations of the affine scalar and the normalized matrix

## Finding

At 2027-01-01T00:19 UTC an isolated agent for Yin independently checked the full statement and argument of [C2853 v1](../../claims/Yin_C_A2853_v1.md#statement).
The agent took no part in development and received the fixed mathematical texts, the two bounded determinant identities and the scope of review without prior findings, development discussion or author defenses.
The argument establishes the stated logarithm, common denominator obstruction and inequalities (4) and (5) for both choices of \(S\).
In particular the coefficient of \(\Delta\) in (5) is \(r\), even when the image of \(D\) loses rank.

### Elimination and normalization

The variables in [C2849](../../claims/Yin_C_A2849_v1.md#computing-the-difference-with-two-trees) total \(2k+2+(4h-2)+(2h-1)=6h+2k-1\).
The digit order gives translation index \(\sum_l2^{l-1}b_l\), so the reference product and the tree correction leave \(\gamma P_0+\gamma(P-P_0)=\gamma P\) on the input.
All eliminated equations have identity pivots in computation order.
The two unscaled polynomials in \(x\) have isolated circle zeros and mean logarithm zero by factoring into linear terms with roots of modulus one.
Right cosets preserve the regular spectral measures and multiplication by \(t^m\) preserves the singular distribution.
Thus \(P\) is injective with logarithm \(-R\log 2\).
The factor \(\gamma\) cancels against the augmented determinant, giving this same logarithm for \(T_1^{-1}T\) in the summed trace.
The right shear in the factorization of \(W\) is bounded and invertible with determinant one, and the triangular factor is injective by its two diagonal blocks.
The supplied triangular and product formulas therefore apply even if the full determinant of \(D\) is zero.

For a selected suffix column, \(T-T_1\) forces precisely the rows \(v_{b\beta}\) by \(r_{k+1}(1-u_b)\).
Solving the augmented equations also propagates a common multiple of the unknown \(z\) to every leaf.
Both laws have mass \(1/h\) in each residue class modulo \(h\), so \(E'\) annihilates this common vector.
The identity summand of \(X_k\) has zero entries between the chosen suffix columns and prefix rows.
For \(p=i+h(2j+b)\) one has \(1\le p\le M-h/2\) and \(p\) is not a multiple of \(h\).
Consequently \(\nu_p-\nu_{p-1}=0\) while \(\mu_p-\mu_{p-1}=2^{-R}\binom Mp\).
Multiplication by \(\gamma 2^{\lceil2m/3\rceil}r_{k+1}\) gives (3) with the stated sign and exponent.
The coefficient of \(t\) at \(i=1,j=0\) is \(-M2^{-r}\), forcing the bound \(r-2k\) even though a row difference was taken.

### Determinants and support expansion

After division by the displayed column factors, the shifted binomial ratios give precisely the polynomials of degree at most \(\ell-1\) in the argument.
At \(M-j\) the rows with index \(a>j\) vanish and the diagonal contains \(j!\prod_{u=1}^{\ell-1-j}(M+u)\).
The factorials cancel against the absolute Vandermonde, giving the asserted nonzero determinant, including the empty products for \(k=1\).
For odd \(y_j\), the identity \(\binom M{y_j}=(M/y_j)\binom{M-1}{y_j-1}\) gives valuation \(2k\) since all coefficients of \((1+z)^{M-1}\) are odd.
Dropping the denominator factors and bounding each remaining difference or \(M+u\) by \(2M\) gives \(v_2(\det H)=O(kh^2)=o(hM)\).
Also \(\lfloor m/3\rfloor-\lfloor m/32\rfloor\ge1\) for \(m\ge3\), so \(r\ge M\).
Each row sum of \(H\) is less than \(2^M\), hence \(|\det H|<2^{\ell M}\) by the row norm bound.
Thus \(J>0\) at every stage and \(J\sim hM/2\).

For (2), after clearing the error denominators, unimodular elimination leaves at most \(e\) exceptional rows.
Every complementary minor on the exact rows has denominator dividing the same \(\det E\) by the bordered determinant formula.
Each term in the row expansion therefore has valuation at least \(-v_2(\det E)-er\), which also bounds the valuation of the sum.
On the finite input set the columns over \(V_iF\) have full rank by injectivity of \(D\), so the selected rows of \(DY=C\) recover the entire restricted solution.
Each such pivot column has Euclidean norm at most \(b_i\).
The scalar selection is triangular on \(t^mF\) in increasing \(x\)-order.
For the matrix selection, identifying outputs by \(t^{-1}\) leaves the diagonal block \(-2^{-r}H\) and moves the other terms by \((a,n)\mapsto(a/2,n-1)\) or \((a+1/2,n)\).
Both moves are strictly forward in the specified order.
These determinants give (4), and translates in each common coset \(vH'\) differ by \(o(|F|)\) along left Følner sets in \(H'\).

### Quotient ranks and permutation selections

For each fixed realization the spectral measures of the two integral Gram matrices converge on a common compact interval by the word trace test.
The product of positive squared singular values is a nonzero integer, so their mass near zero away from the atom is uniformly \(O(1/|\log\varepsilon|)\) with normalization by \(N\).
Continuous cutoffs at zero then give the claimed rank convergence.
The difference of the two ranks is exactly the dimension of \(B_N(\ker D_N)\).
The rows \((D_N)_{I,*}\) indexed by the maximal pivot have kernel \(\ker D_N\).
Applying them to the difference between the two candidate solutions gives the restriction of \(D_NY_N-C_N\), of rank \(o(N)\) by approximate multiplication on the finite supports.
Hence this difference has rank \(o(N)\) after projection to the quotient by \(\ker D_N\).
Applying \(B_N\) costs at most \(e_N+o(N)\) in rank, also after differencing rows and taking submatrices.
Each selected pivot column costs at most \(\log_2 b_i\), giving the bound \(NL\) in (2).
The summed rank difference vanishes when \(\bar B\) kills \(\ker\bar D\), including the factorization \(B=ZD\).

Conjugacy to the square makes finite \(q\) odd, and the tests of the first \(q\) powers place all but \(o(N)\) sites on \(q\)-cycles.
Modulo two the scalar numerator is \((I+X)^{2M-1}(T')^m\).
On each \(q\)-cycle the zero-sum subspace complements the constants and \(I+X\) is invertible there.
For infinite order the number of cycles is \(o(N)\) by excluding all bounded lengths, with nullity at most \(2M-1\) per cycle.
An odd minor of the resulting rank gives the scalar bound.
For finite \(q>1\) the three matrix labels are distinct since either \(t=1\) or \(xt=1\) in the image would force \(x=1\).
Each good triple meets at most six others, so disjoint triples supply at least \((N-o(N))/7\) diagonal copies of the required block.

For infinite order any nontrivial kernel in \(K\) would contain a nonzero dyadic translation, either directly or by taking the commutator with \(x\).
The kernel would then contain an integer multiple of that translation equal to a nonzero power of \(x\).
Thus the finite tests on \(F\cup aF\) for each of the two shifts separate distinct elements off \(o(N)\) sites.
For a good site the two candidate sets have intersection of size at least \((1-\delta/2)|F|\) and union of size at most \((1+\delta/2)|F|\).
The first element of their union is uniform, giving the asserted simultaneous retention by a union bound and expectation.
If a common center \(v\) has coordinates \(f,g\in F\) for \(u,\sigma(a)u\), then \(\sigma(g)v=\sigma(a)\sigma(f)v=\sigma(af)v\) forces \(g=af\).
The exceptional centers affect only \(o(N)\) input sites because \(F\) is fixed.
In each class the retained off-diagonal entries therefore move forward in the same order as in (4), even if some destinations are discarded.
After the two permutation replacements the minor costs \(J\) per retained site.
Dividing (2) by \(N\), then taking \(N\to\infty\) before \(\delta\downarrow0\), gives \(L+r\Delta\ge J\).

### Scope and source limits

The bounded-size scalar consequence follows from the norm upper bound on the pivot logarithm and passage to a subsequence with the same signed occurrences in each entry.
Passing to their generated subgroups preserves the logarithms and gives marked groups as in the [contract](../../tasks/Yin_T_A0006_v2.md#contract).
With \(\Delta=0\), a translation surviving in a sofic image would force \(L\ge 2R/3\) in the scalar case or \(L\ge J/7\) in the matrix case.
These are necessary conditions for (1) and leave both torsion-free questions unresolved.
The review checked the applicable construction and logarithm in C2849 and took bounded triangular factorization and multiplicativity in finite von Neumann algebras, including zero determinants, as given.
The cited external source and its local audit were outside the assignment, so this finding makes no independent source-completeness or Task-completion certification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2853 statement](../../claims/Yin_C_A2853_v1.md#statement) | Both choices of output, summed logarithms, dyadic exponent, support expansion and all quotient bounds. |
| [Finding](#finding) | [C2853 argument](../../claims/Yin_C_A2853_v1.md#argument) | Whole argument through the consequences, with the two bounded determinant formulas supplied. |
| [Finding](#finding) | [C2849 statement](../../claims/Yin_C_A2849_v1.md#statement) | Finite matrix definitions and trace normalization used by C2853. |
| [Finding](#finding) | [C2849 argument](../../claims/Yin_C_A2849_v1.md#argument) | Binary words through Logarithms and small singular values, restricted to the group, two laws, system, normalization, injectivity and logarithms used here. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and scope of the conditional template consequence only. |
