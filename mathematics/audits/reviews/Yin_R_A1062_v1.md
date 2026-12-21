---
author: Yin
---

# Independent review of rank transfer and products of linear forms in dimension six

## Finding

At 2026-12-21T15:12 UTC I independently inspected the [statement](../../claims/Yin_C_A1105_v1.md#statement) and [argument](../../claims/Yin_C_A1105_v1.md#argument) for Yin at Git blob `f159aee15d6c4b4cd755bff72fe60286e5507890`.
I was a separate reviewing agent with no part in developing or repairing the proof.
I received the fixed input, scope and human objective without development dialogue or author defenses.
I formed my first findings from the mathematics and necessary inputs before consulting assessment conclusions or earlier project reviews.

I find the transfer in arbitrary dimension and the nonvanishing assertions through dimension six proved, including the filtered actions and nonsplit group extensions.
The product assertion concerns two degree-one factors.
This review gives no Task completion verdict.

### Transfer to all projections

The supremum \(b\) is finite since \(\lambda h-w\le\lambda\).
The desired estimate already holds for \(b=0\) or \(\lambda=c\).
Otherwise a cut within \(\delta<b\) of the supremum has \(ch\le w<\lambda h\).
Consequently \(l(0)=0,\ l(h)=w\), and \(w-\lambda(h-t)-\delta\le\lambda t-b\).
Every further ultrapower is among the algebras defining \(b\), so the lower bound \(l(\tau E)-\delta\) applies there too.

I checked the [corner variation in C1102](../../claims/Yin_C_A1102_v1.md#varying-the-left-multiplier) with this error.
The absolute part of \(\Phi(p)F\) is invertible on \(q\) in the affiliated algebra, so removing it preserves the ranks of the cuts by \(E\le p\).
For fixed \(p\), failure of a uniform spectral threshold would give a projection \(E\le p\) in one further ultrapower for which every continuous test into \([0,1]\) vanishing near zero has trace on \(f_0^*\Phi(E)f_0\) bounded by \(l(\tau E)-\delta-\eta\).
Increasing such tests to the support indicator violates the rank bound.
Integrating the shifted spectral tails on an interval of length \(2\|H_a\|\) costs \(2(\delta+\eta)\|H_a\|\).
The decreasing quantile on \((0,h)\) has the same closed tails as \(H_a\), including at atoms.
Its pairing with \(l'\) absorbs the term \(-w\|H_a\|\) since \(\int_0^h l'=w\), with no normalization of either corner trace.

The trace pairing gives \(0\le T(P(a_i))\le rp\), and the first variation in the chosen direction is \(-\tau(T(P(a_i))^2)\).
The second derivative bound \(2r^2w\) and the length bound \(\|H_{a_n}\|_2\le ns\sqrt{X_n}\) therefore give the stated inequality for \(X_n\).
Absorbing half of \(X_n\) doubles the error.
Taking \(n\) to infinity first removes the cut constant for this one projection, leaving \(4r\delta\) after \(s,\eta\) tend to zero.
The two slopes give \(\int_0^h(l')^2=(c+\lambda)w-c\lambda h\).
Comparison with the assumed lower bound yields \(c(b-\delta)<B+4r\delta\), proving (1) without an attained supremum.
At \(p=1\) the same quantile calculation uses only the prescribed continuous piecewise linear bound with endpoints zero and one, giving (3).

### Partner spaces and their dimensions

The [twists in C1102](../../claims/Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) preserve invertibility over \(D\) by elimination and scale traces on all the tracial quotients.
Reversal interchanges the two conjugate vectors and transports the adjointed coefficient by their tensor twist, which commutes with exchange.
This preserves each sign.
The initial support of \(\Phi_{\bar V}(1-q_X)X^\#\) lies under \(1-p\), giving the complementary estimate in (4) and both conversions of slope bounds.

Elimination over \(D\) identifies the two affiliated kernels with the spans of the corresponding partner bases.
Writing \(E=\Phi(1-q_X)\), the dimension of a kernel inside \(E\) equals its total dimension less the rank of its projection onto \(1-E\).
That projected rank dominates the rank of the indicated single partner there.
Twisting \(X(1-q_X)=\Phi(1-p)X(1-q_X)\) puts the two restricted images in squares of dimensions \(21\) and \(15\) cut by \(1-p\).
These facts give (5) with the stated signs, also for zero kernels.

The [exchange identities](../../claims/Yin_C_A1102_v1.md#the-exchange-of-the-two-positions) give mass \(6w\), first moment \(w\) and second moment \(\tau(T(P(a))^2)\).
The identity coefficient gives the first moment, and exchanging the two matrix factors at \(g,g^{-1}\) gives \(\left|\operatorname{Tr}(P(a)_g\rho(g)^*)\right|^2\) in the second.
These bounded trace identities pass to each tracial quotient.
Corner invertibility preserves \(q\), so the twice twisted column has initial support \(\Phi(q)\).
Its products with partners have the asserted ranks, preserved by the adjoint polar isometry on their images.
At \(p=1\) the entire basis of each space retains its rank.
Removing the specified scalar masses leaves first moment \((1+x-y)w\) on mass \((6-x-y)w\), proving (6) by Cauchy–Schwarz without splitting projections.

The pair comparison gives \(c_F\ge2/5\), hence \(M_F(1)\le4\).
The bounds \(17/4\) and \(9/2\) for the respective mass choices \((2,0)\) and \((1,3)\) force \(i=1,\ j\le2\).
If \(G^\#\) has no positive partner, the exterior bound and reversal give \(c_G\ge2/5\), hence \(c_F\ge3/4\).
For \(j=0\) the two slopes \(3/4,5/2\) give \(11/8<9/5\).
For \(j>0\) the lower bound \(L(2/5,1/6)=138/163>3/4\) forces \(M_F(1)<9/4\), again impossible.
The passage to \(c_F\) here and below is valid since \(1-c_Fh/w\to0\) even for shrinking cuts.
Applying the exclusion to the reversed pair proves that both first factors have positive partners.

### The two strict comparisons

For \(t=1/6,1/4\) I obtain \(L(1/6,t)=26/51,38/67\) and respective first derivatives in \(x\) of \(400/289,6084/4489\).
Convexity and \(x\ge1/6\) allow the smaller slope \(4/3\), also by approximation from below at total mass six.
Thus (1) applies with \(\lambda=c+d(a-s)\) and \(B=db\), giving (7).

In the symmetric cut of \(G^\#\) at \(e=1-\operatorname{rp}(\Phi(q)G)\), substitution of \(u_{G^\#}(e)\le1-w\) gives \(21u_G(q)\ge(35w-5)/6\).
The corresponding cut on \(F\) gives \(35u_F(p)\ge126h-96\).
Together with (7) these yield exactly (8).
After exclusion of \(j=2\), the estimate \(c_F>1/2\) gives \(u_{F^\#}(e)\ge2\tau(e)-1\).
If \(H^\#\) has a negative partner, its unique positive line contains \(F^\#\), so substitution in (5) leaves \(4(1-u_{H^\#}(p))\le15(1-h)\).
Otherwise the symmetric cut gives \(6(1-u_{H^\#}(p))\le21(1-h)\).
Both conversions give \(c_H>1/4\).
Now the exterior bounds on \(G^\#\) and \(F\) yield \(15u_G(q)\ge6w-1\) and \(23u_F(p)\ge60h-40\), giving (9) with (7).

I recomputed all intersections and squared slope integrals by exact rational arithmetic.
The consecutive intersections in (8) are \(255/364,\ 551157/614432,\ 79/84\), and those in (9) are \(67/133,\ 1042453/1139962,\ 25/26\).
In each case both the slopes and the intersections increase, so all four lines occur in order.
Summing the squared slopes times the four interval lengths gives \(620936/208845<3=L(1,2)\) and \(2877314/1317555<9/4=L(1,1)\).
Thus (3) contradicts (6) in both cases.

### Smaller dimensions, applications and sources

I checked the smaller dimensions in [C1102](../../claims/Yin_C_A1102_v1.md#iterating-the-comparison) and [C1104](../../claims/Yin_C_A1104_v1.md#the-second-moment-on-the-full-projection).
Dimension zero is vacuous, alternation excludes dimension one and \(1+4/(r-1)\le r-2\) fails for \(2\le r\le4\).
In dimension five the full moment excludes two independent positive partners, and the remaining integrals \(3/2\) and \(55/24\) are strictly below \(2\) and \(7/3\).
I checked the selected decisions against [R1060](Yin_R_A1060_v1.md#finding) and [R1061](Yin_R_A1061_v1.md#finding).
Removing only the later assessment additions and restoring the initial selectors in memory reproduces both reviewed Git hashes.

Distinct highest blocks permit only one order in the mixed component, with invertible diagonal twist for a nonzero leading coefficient.
For equal blocks the scalar twist preserves the nonzero first column and the unitary result applies.
On group coefficients one can make the scalar change already in \(\mathbb C Q\).
I checked [C425 (9)–(10)](../../claims/Yin_C_A0425_v1.md#the-first-moment-on-the-kernel-of-a-group-quotient) directly.
The augmentation quotient detects each first-order class, conjugation acts on the second letter and the section factor contributes only its constant one.
Three zero constant terms kill the entire expansion through degree two, excluding \(xy\in I^3\).

I find the source evidence adequate.
I reused the [source checks in R1060](Yin_R_A1060_v1.md#sources-and-limits) and the Anantharaman–Popa draft records for [tracial quotients](../literature/AP18/readme.md#tracial-ultraproducts) and [affiliated operations](../literature/AP18/readme.md#central-spectral-variables).
Proposition 5.4.1 allows nonfactors, and Proposition 7.2.3 and Theorem 7.2.8 supply the polar data and closed operations.
The proof uses neither projection lifting nor the disputed [commutation remark](../literature/AP18/Yin_U003.md#polar-commutation).
For the augmentation identification I reused [R367](Yin_R_A0367_v1.md#higher-degrees-and-source-scope) on Milne, version 4.03, Chapter II, Lemma 2.6, alongside the local complex calculation.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1105_v1.md#statement) | All quantifiers of the transfer, products through dimension six, filtered actions and the group quotient. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1105_v1.md#argument) | Whole argument through (9), including the limiting inequalities, both partner spaces, all cases and both applications. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, reversal, partial trace, exchange identities, uniform cuts, logarithmic variation, pair comparison and filtration. |
| [Finding](#finding) | [C1104](../../claims/Yin_C_A1104_v1.md#decision-reviewed-exterior-cut) | Smaller dimensions, extremal masses, exterior cuts, full second moment, filtered actions and nonsplit expansion. |
