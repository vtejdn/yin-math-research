---
author: Yin
---

# Half the conditional mass at the least root and the repeated Gram test

## Finding

At 2026-12-28T11:54 UTC I found the full [initial proposal of C2190 v1](../../claims/Yin_C_A2190_v1.md#decision-initial) valid under its stated hypotheses.
I reviewed it for Yin as an isolated agent with no role in developing the proof.
I read the fixed statement and argument, then the relevant statements and arguments of the three declared inputs, without development dialogue, author defenses or prior review conclusions.

**Conditional laws.**
The zero Schur complement gives the kernel vector with final coordinate one.
In \(E(D^*D)\) the coefficients flank the powers of \(Y\), so bimodularity gives the scalar Hankel form evaluated at \(C\) even when \(Y\) and \(C\) do not commute.
Faithfulness and left multiplication by powers of \(Y\) give the entire recurrence with coefficients on the right.
The continuous functional calculus then gives positive unital scalar evaluations at every point of \(S\).
The zero integral of \(P(x,\cdot)^2\) and invertibility of the smaller Hankel matrix force exactly \(m\) atoms.
Simplicity and the invertible Vandermonde system give local analytic roots and weights, with a uniform positive lower bound for the weights by compactness.
Normality permits the interval tests, including their specified endpoints.

**Spectral cuts.**
On each low cut \(Z\), the sign symmetry preserves the law of the cut and exchanges the two idempotents of the involution.
The resulting range projections have equal trace by bounded approximation of the cut and passage to support projections.
Their ranges are complementary even for a nonnormal \(T\), so both traces are \(\tau(Z)/2\).
On the positive range the bound \(1-\sqrt{1-s}\le s\) for \(0\le s<1\) gives the upper estimate used in the compression argument.
On the negative range the corresponding factor is at least one.
The inverse comparison uses \(C^2\le(1+\|T\|)^2(I-T)^*(I-T)\) and retains the least atom with weight at least \(\eta\).
The two bounds along positive points tending to zero force order two and positive leading coefficient, giving the increasing germ and localizing every sufficiently small \(Z_t\).

Faithfulness applied to the two complementary compressions gives \(Q_t\le Z_t\) and excludes spectral mass in \((t,\gamma)\) on \(Z_t\).
Inside \(Z_t\), the projections \(Q_t\) and \(Z_t-Q_t\) have zero intersection with the negative and positive ranges respectively, by the strict bounds \(t<a\) and \(bu_t^2<\gamma\).
Each thus has trace at most \(\tau(Z_t)/2\), since projection onto the orthogonal complement of the disjoint range is injective there and preserves dimension by polar decomposition.
Their sum forces equality, excluding \(m=1\).
Every such cut has positive trace, and \(C\) has no mass at zero.
If the analytic germ of \(w-1/2\) were nonzero, this difference would have a strict sign on all sufficiently small punctured cuts, contradicting the trace equality.

**Global alternatives.**
The divided difference at a simple root recovers its mass after division by \(P_z\).
The minimal polynomial of the germ of \(\phi\) therefore divides \(P\) and \(2N-P_z\) over \(\mathbb R(x)\).
For all but finitely many \(x\in S\), every root of this factor is simple and has mass \(1/2\).
There are infinitely many available parameters, and for \(m>2\) positivity of all other masses precludes a factor of degree at least two.
Monicity excludes poles of the rational root, so the two identities continue through the exceptional spectral points.
For \(m=2\) the rational identity for the sum of the roots fixes the weights even at isolated points.
For the interpolation operator, bimodularity evaluates the square of the indicator in \(E(U^*U)\), and \(YU-Uf(C)=D\,P_z(C,f(C))^{-1}\) with the inverse bounded by simplicity and compactness.
This gives all three assertions for \(2U-I\).

**Repeated steps.**
The Gram bounds and the spectral conclusions of C2074 and C2181 apply at every interior position of an infinite string, with the matrix trace normalized by the fixed size.
The character on the support group of \(T_j\) already gives the required tracial symmetry by right coset decomposition.
The higher degree exclusion leaves two equally weighted points with every conditional power rational, exactly the tail forbidden by C2181.
For unbounded finite runs, each fixed position eventually lies away from the terminal end.
Stabilization of marked equalities and subgroup membership fixes the deleted moments, and testing finite vectors preserves the variance lower bound.
The commuting Hankel identities persist coefficientwise.
The bounded degree argument of C2182 applies to the resulting finite word patterns without its common sign assumption.
For a fixed witness with \(UP_0+VQ=1\), the commuting identities give \(U(C)M_0+V(C)\) as a two-sided inverse of \(Q(C)\).
Thus no pole or drop in Hankel rank obstructs the limiting contradiction.

**Sources and limits.**
The declared project inputs cover the uses checked here.
I found no further substantive external theorem required by the argument beyond ordinary background facts.
This review covers the interfaces below, without a separate audit of upstream proofs, external sources or Task completion.
The result leaves general higher degree conditional laws and unrestricted Gram strings open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2190_v1.md#statement) | All single-step assertions, the tail exclusion and the uniform bound on runs. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2190_v1.md#argument) | Entire proof including the nonnormal cuts, global alternatives, intertwining and marked limit. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Gram bounds, signs, infinite-string conclusions and extraction. |
| [Finding](#finding) | [C2181](../../claims/Yin_C_A2181_v1.md#decision-reviewed-conditional-laws) | Spectral accumulation, low branch comparison and exclusion of equal-weight tails. |
| [Finding](#finding) | [C2182](../../claims/Yin_C_A2182_v1.md#decision-reviewed-three-moments) | Passage of bounded degree rational identities via marked patterns and coprimality. |
