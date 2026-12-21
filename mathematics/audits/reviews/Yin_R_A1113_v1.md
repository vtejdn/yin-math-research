---
author: Yin
---

# Independent review of torsion forced by a nonintegral rank in five variables

## Finding

At 2026-12-21T21:27 UTC I found the full [statement](../../claims/Yin_C_A1161_v1.md#statement) and [argument](../../claims/Yin_C_A1161_v1.md#argument) of C1161 v1 supported, including the congruence for every fixed power in (9).
I reviewed the working file with Git blob identifier 50a577948042821b3172db51b36f94b07760f9c7 as an isolated agent for Yin with no role in developing the proof.
I formed my findings from the statement, argument, declared inputs and relevant mathematical and source passages before consulting the assessments and prior project reviews.
The estimates give necessary conditions for nonintegral rank and leave the existence of a zero product open.
This review covers no Task completion decision.

### Restriction and the two weighted bounds

The spaces \(U_{n,k}\) are right \(D\)-spaces since \(D S_k\subseteq S_k\), and their increasing union stabilizes inside the finite-dimensional \(M_n\).
In particular \(p_n\) exists even when \(T_n=0\).
The substitution of \(tR\) intertwines the coefficient actions by the unitary twists of C1102.
The symmetric powers on both sides of each section are invertible almost surely.
Thus extension from \(D\) and this change of bases preserve the cokernel dimensions \(b_n\).
The change of bases in C1159 uses no restriction to its projective representation class.
Conditionally on the unit row \(u\), the row \((u,0)R\) is standard complex Gaussian.
Its uniform direction gives the trace-preserving equivariant pullback, and its invariant length is invertible in the affiliated algebra.
This gives the same rank for the restriction \(X_0\).
The relative inverses of C837 split images and kernels on the finite projective components.
In particular the image of \(s\) in degree \(n\) has dimension \(b_{n-1}-a_{n-1}\), giving (4) by taking three differences and using the integer \(\Delta^4 b_{n+1}\).

The real Betti tables for projective resolutions in C1159 apply over the finite tracial crossed product with four central variables.
The pure lists begin at zero with total mass \(q\), and a second degree \(L+1\) escapes in the prefix limit of C426.
The section rank bounds identify the free mass as \(q-\alpha\) by the normalized Hilbert limit, without any lattice hypothesis on \(H\).
For (6), the initial segment contributes a fixed harmonic sum and the interval \([m,a)\) contributes at most \(C_m(1+\log a)/a\).
On \([a,b)\) with \(b<2a\), the weighted sum of the factor \(b/(b-a)\) in the bound for \(B_2\) is at most \(b/a\).
For \(b\ge2a\) both \(b-m,b-a\) are at least \(b/2\), and likewise for \(c\) when present.
For \(h=3\) one has \(B_3\le4ma/b^2\), and for \(h=4\) the bound \(3c^2\) on the cubic divided difference gives \(|B_3-B_4|\le C_m a/b^2\).
Thus the weighted sum on this interval is bounded by \(C_m(a/b^2)(1+\log(b/a))\).
The final interval contributes at most \((c-b)B_4/b\le C_m\).
The alternating sum vanishes after the last degree, also for the shorter lists.
This uniform bound permits integration of the absolute errors, and shifting the weights by one costs at most a factor of two.

Reducing a preimage of \(sz\) modulo \(s\) gives the surjection from \(K_{n+1}\) to \(J_n\) because multiplication by \(s\) is injective on the ambient free module.
The lift independent of \(s\) respects \(P\), so the surjection descends to generators.
The split constant kernel contributes dimension at most \(p\) in generator degree \(m\).
On the complement, reduction modulo \(P_+\) identifies the kernel generators through degree \(L\) with the second Betti entries, since the extra relations start at \(L+1\).
For \(d_2\le L\) the two later factors in \(B_2\) are each at most \(d_2+1\) and \(d_1=m\).
Hence \(B_2/d_2\) is bounded in terms of \(m\), giving the asserted uniform bound for the partial sums with weight \(1/(n+1)\) in (5).

### The dual variables and kernels of powers

The pairing \(C\) is invariant and commutes with the coefficients through division.
Its powers therefore act by right module maps in the dual variables.
The left basis result of C1116 makes comparison of coefficients with \(M_n\) on the left valid even though the individual letters need only act complex linearly.
Under the action on frames, \(R^{-1}\mathbf f_5\) transforms by \(\rho_V\), as required on the dual of the variable space \(V^*\).
Right unitary invariance gives a uniform direction, and the invariant radial factor is common to each homogeneous degree.
The two substitutions are compatible since the scalar functions commute with each other and their pairing is \(s\).

In a \(D\)-basis of the input, elimination extends each homogeneous section kernel to the affiliated group algebra.
The range of the support projection of the contraction in C1112 (2) lies in the span of evaluations of that kernel by the relative inverse identity.
The projection has trace at least the trace of the contraction.
The trace deficit tends to zero and the equivariant pullback preserves it.
Thus a map killing all such evaluations on \(\ker s^d\) has image dimension bounded by arbitrarily small deficits.
Its image splits, so trace faithfulness makes it zero.
This justifies both applications to inclusions in projection summands.

In the formal parameter identity the coefficient of \(z^a\) after truncated binomial multiplication is \(Z(v)x(w_0)^{a+d}\).
The two complex vectors vary independently, and all multinomial coefficients are nonzero.
Thus each coefficient kills \(S_{a+d}\), putting the evaluated kernel in the extension of \(T_n\).
Conversely the expansion of \(s^d\) in the substituted letters kills \(U_{n,d}\) and centrality extends this to all right coefficients.
These checks give the bounds on \(\kappa\), including equality at stabilization and the zero kernel for \(d=0\).
Differentiation in the commuting parameters gives the factor \(d+1\) since the \(x_i\) commute with each other.
Multiplication by the entries of \(R^{-1}\) on the right then gives the inclusion for \(t_i\) on \(s^d\ker s^{d+1}\), which is precisely \(J^{(d)}_{n+d}\).
No differentiation of a coefficient twist is used.

The dimensions of these successive images telescope from \(\kappa(n,k)\) to \(t_n\), giving (8) since \(\kappa(n,k)\ge\dim_D U_{n,k}\).
For fixed \(j\), the difference between \(a_{n+j}\) and the image dimension is bounded by the contributions from generators in degrees \(n+1,\ldots,n+j\).
Their weighted sums converge by (5), also after fixed translations and differences.
Summing over \(j<d\) and subtracting the translated integer fourth differences of \(b\) gives the distance estimate (9).

### Growing intervals and linear forms

The trace of the product of the two projections bounds the intersection dimension by positivity after compression.
Tracing the last letter of the symmetric projection sums \((\beta_i+1)/(j+1)\) to \((j+4)/(j+1)\).
This gives the claimed growth estimate for every factor generated in one degree.
For \(v_j\) it bounds \(v_{2k}\) by eight times the average over \(k\le j<2k\).
Using (8) for that average and for later positive increments gives (10).
In the quotient filtration all lower generators have already been removed at step \(i\), leaving precisely \(e_{n+i}\) in its first degree.
Counting the initial jump and the positive increments bounds the variation by twice the final free growth bound for each factor, giving (11).
At least \(L/4\) third differences in (12) use only first differences in the specified half interval, each with total absolute multiplicity at most four.

With \(L=Bp_n\) the remainder term in (12) is bounded by \(CL/B^2\).
Absorbing this term gives (13).
Each interval discarded against one of length \(l\) has length at least \(l\), and at scale \(2^j l\) the possible starting points number at most \(4\cdot 2^j l\).
The geometric sum of inverse cubes is therefore bounded by a constant times \(l^{-2}\), which (13) bounds by a constant times the sum of errors on the selected interval.
The selected intervals are disjoint, the intervals longer than \(A\) contribute at most \(A^{-2}\) in the dyadic block and the enlarged blocks have bounded overlap.
This proves (1), and the two upper bounds on \(p_n\) give (2), including \(l_n=0\).
Failure at any \(k\le K\) implies \(p_n\le K\), giving the simultaneous exceptional set bound.

Faithful evaluation gives \(0<\alpha\le1\) for a nonzero scalar, so both kernel tests of C1112 are equivalent to nonintegrality.
For (3), \(B\notin FD\) gives right independence.
A last nonzero multiple in degree \(j\ge545\) survives in the top Koszul homology because each letter kills it and there is no incoming term.
Its total degree \(j+5\ge550\) exceeds the bound \(549\) in C1138.
This argument works separately for each \(B\) and needs no uniform choice of preimages.

### Source coverage

I found the source evidence adequate for these uses.
I checked the cited project arguments and the applicable independent findings [R1060](Yin_R_A1060_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding), [R1069](Yin_R_A1069_v1.md#finding), [R1071](Yin_R_A1071_v1.md#finding), [R1111](Yin_R_A1111_v1.md#finding), [R368](Yin_R_A0368_v1.md#twisted-polynomials) and [R1091](Yin_R_A1091_v1.md#finding) at the scopes below.
I reused the recorded inspections of [AP18, §7.2](../literature/AP18/readme.md#central-spectral-variables), [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [ES09, Theorems 6.2 and 6.4 and Propositions 6.8–6.9](../literature/ES09/Yin_U001.md#es09-u001).
The scalar cohomology test needs only a finite window, and the recorded misprint in the proof of Theorem 6.2 does not enter it.
I did not re-audit the original source proofs or the unrelated conclusions of the input claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1161_v1.md#statement) | All matrix hypotheses, (1)–(2), simultaneous exceptional degrees, scalar annihilators and the intersection (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1161_v1.md#argument) | Whole proof through (13), including dual evaluation, differentiation, fixed powers, variation, summation and the linear case. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Unitary twists through division and the simultaneous polynomial product for the representation and its dual. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverse splittings, projection summands and trace dimensions of finite maps. |
| [Finding](#finding) | [C1112](../../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Faithful evaluation, the two kernel criteria and approximation of kernel projections by homogeneous sections. |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Scalar monomials as left and right bases for the compatible dual action. |
| [Finding](#finding) | [C1159](../../claims/Yin_C_A1159_v1.md#decision-reviewed-projective-sections) | Gaussian frames, equivariant sphere ranks, finite projective resolutions and real pure tables in four central variables. |
| [Finding](#finding) | [C426](../../claims/Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Prefix limits for pure lists, escaping degrees and representation (2) with the free mass. |
| [Finding](#finding) | [C1138](../../claims/Yin_C_A1138_v1.md#decision-reviewed-two-forms) | Right independent linear forms, generator bound in all homological degrees and the top Koszul interpretation. |
