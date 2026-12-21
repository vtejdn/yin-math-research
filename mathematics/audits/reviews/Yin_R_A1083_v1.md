---
author: Yin
---

# Independent review of growth from three columns in five variables

## Finding

At 2026-12-21T18:12 UTC I found that the [argument of C1130 v1](../../claims/Yin_C_A1130_v1.md#argument) proves its full [statement](../../claims/Yin_C_A1130_v1.md#statement) in the working file with Git blob hash `16113db299d97157a9a40cf54392843386b251be`.
I reviewed the fixed candidate for Yin as a separate agent who took no part in developing or repairing the proof.
I received the objective and scope without proposer dialogue or defenses.
I formed my initial findings from the mathematics and necessary inputs before reading the assessment decisions and earlier project reviews.

The growth bound holds in every degree, and both linear annihilator bounds and the exclusion of quadratic pairs follow.
The numerical example verifies only the stated scalar tests.
It gives no zero product and leaves open the possibility of a single linear annihilator in higher degrees.
I give no Task completion verdict.

### Slopes and strict descent

With the summed trace the total slope mass is \(\dim X\) on an interval of length \(\dim A\).
C1120 gives the extreme cuts over \(D\) at every price, so their dimensions and the multiplicities of the slopes are integral.
The constant term in the complement calculation for (3) is \(\dim X-\dim A\).
Adding the maximal price-one loss \(\sum_i(1-z_i)_+\) gives exactly \(\sum_i(z_i-1)_+\).
The exchange bound of C1109 applies to these same corners and gives the first inequality of (2).
The second uses monotonicity of \(f\) and nonnegative slopes.

The twist preserves intersections, so a support of least dimension lies in every support.
Projecting onto a minimizing \(E\) in that support has nonzero image \(X'\), since zero image would permit removing \(E\).
Further projection onto any \(F\le E\) has exactly the rank obtained from \(X\) directly.
Thus the least slope of \(X'\) is at least its mean \(\nu\).
For the map from \(X\) onto \(X'\), the twist of the initial projection has the same kernel on the appended space as the appended map.
The strict lower test for \(W\) therefore gives rank greater than \(w=\dim X'\).
The map on \(W\) projects the old rows and commutes with the last swap, so the image lies in \(Y(X')\).
It follows that \(f(\nu)>1\), equivalent to \(\nu>1\).
This argument works for every indicated inclusion \(W\le Y(X)\).

### Integer increments

When \(t_N>1\), the maximizing intersection has mean \(t_N\) and every upper test is bounded by \(t_N\).
Its law is constant and its support is full.
Continuing downwards gives positive integer increments, since each step has least slope strictly above one and the nonzero support at level zero has dimension one.
At the first step the upper bounds for \(u_2\) are three and six when \(u_1=2,3\), respectively.
For \(u_1=3\) the scalar source gives the constant law, and seven would require \(15\mid3\) by C1124.
These bounds give the strict inequality (5) at \(j=1\).
For \(j\ge2\) the value of \(3(z-1)/(z+3)\) at \(z=1+8/(3j+1)\) is \(2/(j+1)\).
For \(2\le j<N\) induction gives \(1<z<1+8/(3j+1)\) for every slope at step \(j\), giving (5) by summation.

Starting with \(d_1\le2\), the strict bound gives at most one unit of increase whenever \(d_j\le j+1\), preserving that inequality at the next step.
At \(d_j\le(j+1)/2\) it gives no increase and the threshold only rises.
Thus a value below the final \(m\) must exceed \((j+1)/2\), which gives the first bound of (6) by integrality.
The remaining \(N-j\) steps give the second.

I obtained the three rows used to prove (7) by rounding the maximum in (6) up before summing, with least margins \(8u_{N-1}-(3N+1)m\) of \(3,8,12\) for \(N=2,3,4\), respectively.
In the integral comparison the interval \([0,2]\) contributes exactly \(u_0=1\).
For \(m\le(N+1)/2\) the margin from the integral is \(m(5N+7-8m)>0\).
Above that range the rising line overtakes \(y/2\) at \(2(N+2-m)\) if the crossing is in the interval.
The extra area is \((m-(N+3)/2)_+^2\).
The minimum of the resulting margin occurs at \((N+3)/2+(3N+1)/16\) on the extended quadratic branch and equals \((N-5)(7N-3)/32\).
The right endpoint sum strictly exceeds the integral there because the integrand increases immediately beyond two.
This handles \(N=5\) as well and proves the strict upper endpoint in (4).

For the minimal maximizing \(E\) in (3) with \(d>0\), removing any nonzero orthogonal summand \(H\) decreases the objective strictly.
Subtracting the intersection dimension for \(E\ominus H\) from \(\dim U_j\) therefore gives \(\operatorname{rk}(\Phi(H)U_j)>\dim H\).
The same descent and increment estimate now apply with terminal increment \(d\), independently of constancy at the top.
For the full space the terms with \(z\le1\) contribute no positive growth.
For \(d>0\) the integer increase is at most \(j+2\) for \(j\ge2\).
The scalar source bounds in dimensions one through three give the initial increase at most three, and a zero space stays zero.
Summation proves (1).

### Products

Testing against a symmetric tensor removes the final symmetrization from every column of \(L\) with the remaining letters appended.
Orthogonality gives the successive extensions of the quotient complements, with dimension three in degree one.
In the ordinary polynomial ring, choosing two coordinates to span \(L\) leaves a basis of monomials in the three remaining variables and attains the bound.
If \(GL=0\), multiplication factors through this quotient, whereas C1116 (1) gives a lower bound of degree four in \(j\) for each fixed nonzero homogeneous \(G\).
Its compatibility hypothesis holds by C1102, in every degree including zero.
Grading separates the components of a polynomial under multiplication by a linear form.
The degree-preserving reversal of C1102 exchanges the right and left spaces through the involution of \(D\).

In the quadratic calculation C1124 makes multiplication on the right by any nonzero linear form injective on \(S_2\), so neither \(F\) nor \(G\) has a nonzero linear right annihilator.
Hence \(b_3=35-5\).
The four proper dimensions in \(B_1\) give \(p_1\le5/2\), and the exceptional dimension thirteen in \(B_2\) gives \(\lfloor195/7\rfloor/13=27/13<23/11\).
Thus \(B_3\) has constant slope and \(56\le b_4\le170/3\), forcing \(b_4=56\).
The next proper ratio bound \(13/7<56/30\) makes the law of \(B_4\) constant.
The bound \(7000/73<96\) contradicts the five independent elements of \(GS_1\) in the degree-three kernel, which require \(b_5\ge126-35+5=96\).

### Numerical limitation

Clearing the positive denominator in (R) gives \(5y_i^2-y_i(y_{i-1}+y_{i+1})-3y_{i-1}y_{i+1}=E(y)_i\).
The ratio test is exact for \(h\) and strict for \(p\).
In (8) the truncation gives the four initial ones and first values \(5,4,4,5\) in the order \(r_F,r_G,b_F,b_G\) for large \(N\).
The first subtraction from \(r_F\) occurs at \(N\) and equals \(2g_0=2\).
The estimate \(g_t=O((1+t)^2(1+t/N)^2)\) gives the uniform bound relative to \(h_{N+t}\) and positivity.

For fixed \(1\le i\le8\) the three entries of \(g\) eventually equal those of \(p\).
For fixed \(i\ge9\) the polynomial formula for \(u\) works down to index eight and gives \(E(u)_i/25=4(i-3)^2-67>0\).
For diverging \(i,N\), the derivative expression for \(q\) is \(3A(1+2i/N)^2-2A(1+6i/N+6i^2/N^2)=A\).
The linear correction costs \(O(1/i)\) since \(q'/q=O(1/i)\).
The opposite second derivative terms in the two first differences cancel in the product.
The surviving difference errors after normalization are \(O(P(i)/i^4)=O(i^{-2}+N^{-2})\).
Rounding costs \(O(1/i)\) in the normalized product and at most two in the central difference, leaving positive margin since \(A=5\).

In (10) the backward and forward differences of \(h\) divided by \(h_i\) are \(4/(i+4)\) and \(4/(i+1)\).
These give the stated cross terms, including \(12/((i+1)(i+4))\).
At fixed \(t\ge-1\) the limiting central difference is \(\min(t+2,10)>0\).
For diverging \(t,N\), the leading coefficient after clearing the two denominators is \(k(k-1)-6k+12\).
Annihilation of \(h\) removes the possible cubic term for \(k=4\) as well.
Consequently the shifted terms of degrees three and four contribute \(O(1/N)\) in total, the linear and constant terms contribute \(O((i+N)/i^2)\), and \(Ai^2\) contributes \(2A+o(1)\).
This absorbs the rounding error, with the remaining quadratic term nonnegative.
Equality occurs only in the two unperturbed full segments.

For \(b_F\), a bounded perturbation at the first shifted indices costs \(O(i^3)\).
When \(t,N\) both diverge, the cross term pairing cubic and quartic has zero degree-five coefficient because \(6\cdot3\cdot4=4(6+12)\).
The two highest coefficients of the shifted \(P\) tend to zero, and its constant coefficient is \(O(N)\) with \(N\le i\).
The full cross term is therefore \(o(i^4)\).
Equation (9) gives \(E(P)_t=O(P(t))\), and \(P(t)=O(i^4/N^2)\).
Rounding also costs \(o(i^4)\), preserving the leading \(i^4/12\) of \(E(p)_i\).
These cases exhaust any subsequence of violations as \(N\) tends to infinity.

Monotonicity of \(f\) bounds every successive ratio by the corresponding ratio for \(h\), so each quotient by \(h_i\) decreases weakly to its limit.
Applying this also to the shifted complements gives both sphere inequalities.
The limits \(120/N^2\) and \(1-240/N^2\) for \(G,F\) meet the respective lower bounds for large \(N\).
The first kernel exceeds the proposed image by \(g_i>0\).
For the reverse inequality the ranges of fixed \(j\), diverging \(j\le10N\) and \(j>10N\) give respectively \(u_j\le p_j\), growth \(O(j^2)\) against the cubic, and a ratio at most \((10/9)^4+o(1)<2\).
The leading coefficient of \(b_F\) is \(2A/N^2>0\) for each such \(N\).

### Inputs and sources

I checked the cited arguments and their selected decisions against [R1060](Yin_R_A1060_v1.md#finding), [R1066](Yin_R_A1066_v1.md#finding), [R1071](Yin_R_A1071_v1.md#finding), [R1074](Yin_R_A1074_v1.md#finding), [R1077](Yin_R_A1077_v1.md#finding) and [R1069](Yin_R_A1069_v1.md#finding) at the uses below.
Restoring the initial selectors and omitting the later assessment additions in memory reproduced the six reviewed hashes.
I reused the unchanged coverage, including the Anantharaman–Popa draft evidence for [tracial quotients](../literature/AP18/readme.md#tracial-ultraproducts) and [affiliated operations](../literature/AP18/readme.md#central-spectral-variables).
I checked C430 and [R372](Yin_R_A0372_v1.md#graded-rank-tests) only for the additional tests on graded Betti numbers and spans of kernel multiples.
The four numerical sequences specify no such maps or resolutions.
I found the source evidence adequate for these uses without a new audit of external proofs or a novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1130_v1.md#statement) | All degrees and permitted spaces, sharpness, both annihilator bounds, quadratic pairs and the three groups of numerical tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1130_v1.md#argument) | Whole proof through (1)–(10) and (R), including strict descent, integral estimates, quotient applications, all index regimes and limitations. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Extension of unitary twists, tensor transport, initial projections and reversal to the conjugate representation. |
| [Finding](#finding) | [C1109](../../claims/Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Summed traces, cuts and complement identity, exchange estimate, symmetric extensions and projected supports. |
| [Finding](#finding) | [C1116](../../claims/Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Compatibility and the lower bound (1) for nonzero homogeneous forms in all degrees. |
| [Finding](#finding) | [C1120](../../claims/Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of both extreme cuts, integer multiplicities and endpoint tests over the division ring. |
| [Finding](#finding) | [C1124](../../claims/Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) | Exclusion of seven for three initial columns, proper subspace estimates, quadratic times linear injectivity and the scope of the exactness comparison. |
| [Finding](#finding) | [C1112](../../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Homogeneous degree normalization and the two bounds in (1) used as scalar tests. |
| [Finding](#finding) | [C430](../../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Distinction from graded Betti and kernel multiple tests in the specified matrix models. |
