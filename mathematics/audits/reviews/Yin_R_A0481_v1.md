---
author: Yin
---

# Independent review of full grading for central extensions with a permutation action on the quotient

## Finding

At 2026-12-14T01:52 UTC I independently reviewed for Yin the entire [C538 candidate](../../claims/Yin_C_A0538_v1.md#decision-initial) of 2026-12-14T01:48 UTC, unfiltered Git blob `492b1875f9aa7b55582ca8fd781f818b65cf6b87`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the proposer's dialogue, defenses or prior findings.
I formed my findings from the candidate, the questions and the mathematical inputs before consulting the supporting Claim assessments and project reviews.
The supporting files were at commit `8aafc933d457d83835b296fc3d3dfa3f7e589305`.

**Verdict.** I found no mathematical gap in (1)–(13) or the stated transfers.
Under failure of complex strong Atiyah for torsion-free groups, the construction gives full grading at trace \(s/4\), and the pairing construction gives it at \(s/16\).
The group assertions about \(E_p\) apart from the grading hold unconditionally.
The rank comparison, uniform lower bound and convergence use the additional individual determinant-class hypothesis stated in C538.
These conditional results leave the general [A0006 questions](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Sections, digits and group letters

Each \(s_i\) takes values in the preimage of its site.
The products defining \(s(x)\) are finite and reorder across distinct sites, giving \(f(x,y)=\sum_i f_i(x_i,y_i)\) even for nonabelian \(H_i\).
Associativity, applying \(\gamma\) to \(s(x)s(y)\), and applying \(\gamma\) to \(\delta(s(x))\) give the three identities in (5) with the indicated order of factors.
If the supports of \(x,y\) are disjoint and so are those of their images, both \(f\)-terms in the middle identity vanish.
This is the additivity of \(d_\gamma\) used in the proof.

Each distinct subgroup \(D=A_\delta H_i\) gets one section digit.
The lift of each nonidentity point of \(D\) can be chosen independently in a fiber of size \(|C|\), since the sections are maps of sets.
Transport (6) preserves the identity, composes by the action law on \(B\), and is inverted by transport under \(\gamma^{-1}\).
The section digits therefore form a countable family with finite alphabets on which the actor acts even at exceptional sites.
The separate site digits use \(P\), and the central digit uses \(L\).

Under the failure hypothesis the selected case of C414 (4) supplies one rational projection of trace \(1/2\) on a finitely generated torsion-free group.
The independent copies at the reserved pair give \(\tau(q)=1/4\).
In C532 the nonfree proportion in each interior weight is bounded by \((m-1)/(2m)<1/2\) for the permutation group of order \(m\), whereas the reserved pattern occupies at most half.
Thus compression from \(q\) into the free words at zero works for every required alphabet.
The shift generator \(S\) has infinite order, so equality of norms in \(\xi=(1-E)S\xi\) forces \(S\xi=\xi\) and hence \(\xi=0\).
Finiteness gives the actual affiliated inverse of \(1-(1-E)S\).
The missed trace after \(n\) trials is \(\tau(E)(1-\tau(E))^n\), and the disjoint return ranges commute with the label events.
This yields the next-label formula of C532 on the strictly positive blocks, independent of the compression chosen at zero.
Consequently all digits commute, are rational over the bits and auxiliary letters, and transform as prescribed, also under permutations moving infinitely many lines.
A singleton needs only \(q\).

The letter relations map to true commutations in \(B\) and to permutations on disjoint site digits.
The action on first labels preserves commutation, and each \(\pi_{\gamma,i}\) conjugates left multiplication to left multiplication by the transported entry.
Likewise \(L_\gamma\) conjugates central translations.
Conjugates of the auxiliary permutations are included among the free symbols, so these rules define compatible actions on the semidirect product.
The image of \(\sigma\) contains the lifts of the nonidentity site entries and all of \(C\), which suffices also when there are no nontrivial sites.
Each word of the graph product lies in a finite induced subproduct embedded by retraction.
In the vertex-link amalgam a finite cyclic subgroup fixes a vertex of the tree and hence lies in a conjugate of one factor.
Induction from infinite cyclic vertex groups excludes torsion.
Direct products, free product reduction and projection onto the acting group then give torsion-freeness of \(K\).

### Degrees, multiplication and covariance

For \(N:=\ker\sigma\), conjugation by \(k\in K\) preserves \(D_{\mathbb Q}(N)\) by normality and preservation of actual inverses.
Thus \((a k)(a' k')=a(ka'k^{-1})kk'\) and \((ak)^*=(k^{-1}a^*k)k^{-1}\) give the degree rules.
Changing a lift multiplies the coefficient on the right by a kernel element.
The digit formulas use only kernel letters.

The columns \(u_aP_0\) have common initial projection and partition \(q\) by their ranges.
Translation of their indices gives the unitary law for \(Z_c\), and \((c+a)-a=c\) gives its degree.
These operators commute with the section and site digits and the compressed site letters.
Hence (7) is a direct sum over orthogonal section projections of corner unitaries of common degree \((-a_r(x))r(x)=s_i(x)\), writing the first factor in the embedded center.
At distinct sites the first labels commute by hypothesis.
The central correction leaves site digits unchanged, so the range of \(T_xq_F\) prescribes exactly \(x_i\) at each \(i\in F\).
The ranges partition \(q\), including the empty product case.

At a good site, \(\gamma(r(x))\) has central coordinate \(L_\gamma a_r(x)+d_\gamma(x)\) relative to \(s_{\gamma i}(A_\gamma x)\).
The transformed correction in (7) has index \(-L_\gamma a_r(x)\), giving the **positive** \(d_\gamma(x)\) in (8).
This argument uses the section digit transported by \(A_\gamma\) and the site letter transported by \(P_\gamma\) exactly where the two actions agree.
No finiteness of the set of sites with nonzero \(d_\gamma\) is used.

In (9) the degree is \(f(b,x)s(bx)s(x)^{-1}=s(b)\).
Additional sites contribute their range partition, since \(f(b,x)\) ignores coordinates outside the support of \(b\).
The two-step action on the column \(x\) has central index \(f(b',x)+f(b,b'x)=f(b,b')+f(bb',x)\).
This proves the representation law with \(b'\) applied first.

For (10) the inverse translates of the supports of all exceptional images enlarge the exceptional set to a finite \(F\) with \(A_\gamma V_F\subseteq V_{\gamma F}\).
The comparison isomorphisms give equal orders, hence equality, preserved under further enlargement.
The two column families have common initial projection \(q_{\gamma F}\) and each has ranges partitioning \(q\).
The degree is the identity since \(\gamma(s(x))=d_\gamma(x)s(A_\gamma x)\).
For added sites \(W\) disjoint from \(F\), the images lie on \(\gamma W\).
Additivity from (5) and the adjoint of (8) cancel the added central indices, leaving the inner sum
\[
 \sum_{z\in V_W}T_{A_\gamma z}q_{\gamma(F\cup W)}T_{A_\gamma z}^*
       =q_{\gamma F}.
\]
Unions now give independence of \(F\).

For the first identity in (11), the input column indexed by \(x\) ends at \(A_\gamma(bx)\) on both sides.
The difference of central indices is
\[
 L_\gamma f(b,x)+d_\gamma(bx)-d_\gamma(b)-d_\gamma(x)-f(A_\gamma b,A_\gamma x)=0.
\]
For the second, enlarge the set for \(\delta\) to contain the inverse translate of one for \(\gamma\).
Outside this set the site rules compose, and on it the finite subgroup equalities compose.
The intermediate column is indexed by \(A_\delta x\), giving \(L_\gamma d_\delta(x)+d_\gamma(A_\delta x)=d_{\gamma\delta}(x)\).
The input ranges exhaust \(q\), and \(R_1=q\).

### The cover, pairings and pullbacks

In (12), \(K\) and \(\ker\rho_0\) generate their direct product, and \(q\) is fixed by \(J_0\).
Thus \(e=qe_0\) is a projection of trace \(s/4\).
The bounded coefficient \(h=U_\gamma^0 j^{-1}\) commutes with \(\mathcal N(K)\), so \(U_\gamma^0 a=\alpha_\gamma(a)U_\gamma^0\) for \(a\in\mathcal N(K)\).
Together with (11) and covariance of the \(Z_c\) this gives the semidirect product law and corner unitaries.
For every lift \(kj\) of \((c\,s(b),\gamma)\), removal on the right leaves
\[
       (Z_cV(b)k^{-1})(kR_\gamma k^{-1})h\in D_{\mathbb Q}(\ker\rho).
\]
The two kernel inclusions here preserve actual inverses by right coset replication, which works over \(\mathbb Q\) without a division ring assumption.
Projection onto \(J_0\) excludes torsion in \(J\), and the two quotient maps give surjectivity.
For a torsion-free actor the identity cover has trace one.
For \(B=W\oplus C\) the preimages commute and the canonical section gives \(d_\gamma(w)=F_\gamma w\).
Arbitrary rows are defined on finitely supported vectors.
The general argument also allows nonsplit site extensions since it never requires multiplicative sections.

For (3) the actor \(X\rtimes\Gamma\) first has trace \(s/4\) by C532.
On \(C\oplus Y\), the action of \((x,\gamma)\) sends \((c',y')\) to \((L_\gamma c'+\beta(x,\gamma y'),\gamma y')\).
Biadditivity and equivariance give the action law, and the quotient action depends only on \(\gamma\).
This produces precisely \(\beta(x,y')\) in (3) and the second factor \(1/4\).
The diagonal restriction gives \(b(x,x')\), with commutator \(b(x,x')-b(x',x)\), which can be nonzero on distinct sites.
For example one can take two cyclic sites of prime order, trivial actor and \(b(x,x')=x_1x'_2\) over the prime field.

Restriction uses the full preimage subgroup with unchanged kernel.
In the fiber product for \(\pi:G'\to G\), projection to \(J\) has kernel \(\ker\pi\), while projection to \(G'\) is onto with kernel \(\ker\rho\times\{1\}\).
This gives torsion-freeness and preserves the trace.
The displayed lift formula in C538 equals \(U_{\pi(g')}\otimes g'\) inside the product algebra, so it is independent of \(j\) and respects multiplication and adjoints.
Removal of \((j,g')\) leaves exactly the embedded kernel coefficient.

### The example

The finite sum in (13) is invariant under the shift and the determinant-one action.
Reduction modulo \(p\) retains the central coordinate, has kernel \(pM\), and gives commuting distinct site preimages and no exceptional sites.
The actor is torsion-free, hence the reduced group and its pullback have the conditional trace \(1/4\).
The two basis vectors at one site and their shifts generate the quotient module, so adjoining the center and generators of the actor suffices.
The quotient by the central subgroup is torsion-free by projection to the actor, proving the torsion assertion.
In fact the actor acts faithfully on \(M\), and the shift fixes no nonzero finitely supported vector, so the quotient has trivial center.

For a finite-index subgroup its intersection with the preimage of \(M\) has finite-index image in \(M\), hence reduction of finite codimension \(d\).
On \(m>d\) sites the intersection has dimension at least \(2m-d>m\).
The determinant form there is nondegenerate, so this subspace cannot be contained in its orthogonal complement.
Lifting two vectors with nonzero pairing gives commutator \(2b(v,w)\), which generates the center since \(p\) is odd.
Neither normality of the subgroup nor the failure hypothesis enters this argument.

### Transfers and uniformity

The bounded kernel coefficients put the Fourier supports over the prescribed fibers.
The unitaries and their inverses identify the compressed identity fiber with every compressed fiber, giving copies of the regular representation with trace factor \(t=\tau(e)\).
Zero extension adds no positive singular mass.
Thus C529 gives \(tL_-(A)\le L_-(B)\) with finite integral \(B\) on a finitely generated torsion-free group.
For a divergent input the [exact nullity supplement of C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) gives the injective Gram obstruction, possibly on a different group.
The corner inverse of a square \(a\) extends by \((a+I(1-e))^{-1}Ie\).
Hence a nonzero eigenkernel survives with positive scaled trace even for unbounded outputs.
C532 and C497 give algebraicity over \(kF_{\rm tf}\), so a transcendental eigenvalue over algebraic coefficients forces a transcendental member of \(F_{\rm tf}\) and the same obstruction under the failure hypothesis.

For scalars the rank-zero locus of \(\lambda e-ze\) is the singleton in C529.
Its defining polynomials over \(F_{\rm tf}\) have monic greatest common divisor \((z-\lambda)^a\) for some \(a\ge1\), so \(-a\lambda\in F_{\rm tf}\).
For polynomial ranks [Schur realization](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) adds a constant pivot size to the scaled rank.
Products of the covers supply all powers used in [C489](../../claims/Yin_C_A0489_v1.md#statement), with [C491 part 3](../../claims/Yin_C_A0491_v1.md#statement) on the torsion-free side.
Under individual integral determinant class on torsion-free groups this gives the algebraic rank comparison, hence the complex lattice when the algebraic lattice holds on the same bounded-torsion group.

The actor formulas are for the actor coordinates of the marked generators.
If \(h\) bounds site orders and \(c\) bounds \(|C|\), there are at most \(c^{h-1}\) section labels per digit and \(h^{|F|}\) columns in (10).
In (9) one can use only the marked support.
The size of the exceptional set alone would allow a transvection adding arbitrarily many other basis vectors to one basis vector.
The fixed bit formula and the alphabet bounds control all digit formulas, and transported group letters can be single new letters.
For the pairing, apply the bounds first to the marked \(X\)-coordinates and then to \(Y\), since the extra action affects only the center.
The diagonal subgroup can use the ambient formulas for the trace comparison.
This yields finitely many formula patterns at fixed positive trace before arbitrary pullback.
Taking the largest bound from C529 controls \(L_-\) and hence gives the lower bound for the logarithmic determinant.
Every subsequence of a converging sequence has a further subsequence of one pattern.
C529 identifies its rank limit at the original limiting marking by the graph projection and the two spectral cutoffs, even if the limit has no given cover.

### Source coverage and limits

I found no missing substantive source input.
I checked the division closure convention in the MSY23 source unit and reused the graph product and tree source checks in R474.
The earlier C529 and C532 candidates bound in R472 and R475 differ from the inspected versions only in their assessments.
The changes to C531 after R474 preserve the pullback and graph product arguments used here.
I reused those independent findings for the unchanged inputs at the scopes below, without a new audit of the original literature proofs.
C535 concerns the earlier trace construction for the permutation quotient, and C537 distinguishes the three requirements.
No assertion about full grading for arbitrary cyclic central extensions of torsion-free actors is used or proved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0538_v1.md#decision-initial) | Open proposal of 2026-12-14T01:48 UTC, including both statement targets. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0538_v1.md#statement) | All hypotheses and conclusions, including the module case, pairings, diagonal, pullbacks, transfers and marked families. |
| [Finding](#finding) | [Example](../../claims/Yin_C_A0538_v1.md#an-extension-without-a-torsion-free-subgroup-of-finite-index) | Equation (13), generation, torsion, finite-index obstruction and conditional grading. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0538_v1.md#argument) | Whole proof (4)–(13), both actions, degrees, exceptional sites, both trace factors and all quantitative and qualitative transfers. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | Selected projection in (4) under failure, with [R356](Yin_R_A0356_v1.md#fixed-word-problem). |
| [Finding](#finding) | [C532](../../claims/Yin_C_A0532_v1.md#argument) | Digits, graph product, finite sets, first cover for the pairing and eigenvalues, with [R475](Yin_R_A0475_v1.md#finding). |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#argument) | Return inverse, regular amplification, determinant and coefficient comparisons and fixed formulas, with [R472](Yin_R_A0472_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusion, traces and reflection of units, with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C531](../../claims/Yin_C_A0531_v1.md#argument) | Fiber product and vertex-link argument, with the source checks in [R474](Yin_R_A0474_v1.md#finding). |
| [Finding](#finding) | [C537](../../claims/Yin_C_A0537_v1.md#statement) | Three grading requirements and scope of the cyclic extension question. |
| [Finding](#finding) | [C535](../../claims/Yin_C_A0535_v1.md#a-finite-invariant-subspace) | Comparison with the earlier trace construction only. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#statement) | Torsion-free coefficient field, eigenvalues and conditional Gram obstruction, with [R439](Yin_R_A0439_v1.md#finding). |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Definitions 4.7 and 4.10 for actual inverses in the chosen ambient algebra. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Exact complex torsion-free failure hypothesis. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Same-group bounded-torsion lattice and its denominator. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed matrix trace, zero omission and scope of the conditional lower bounds. |
