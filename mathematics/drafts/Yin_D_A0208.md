---
author: Yin
---

# Retaining the identity coefficient in a stack of rational lifts

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) for Yin from the proposal in [D205](Yin_D_A0205.md#a-test-for-a-lift-using-the-new-lamps).
The open point there is that the projection onto the common kernel may retain almost the entire mass in the stack.
I want to retain one fixed set of coordinates on the complement, without requiring the whole stack to be injective.

Let \(G,K\le L\), \(H=G\cap K\) and \(u\in H\) of infinite order.
Write \(D=|u+u^{-1}|^r\) for odd \(r>0\).
Suppose a bounded rational group expression after the lift is a sum
\[
                        X=\sum_{i=0}^m Q_i a_i
\]
with \(Q_i\) bounded rational matrices over \(K\), \(a_i\in G\) distinct modulo the right cosets \(Ha_i\), and \(a_0=1\).
Assume \(E_G X=C(DI+A)\) for \(C\) injective over \(H\), \(A\) integral over \(G\).
Group the coefficients of \(A\) by the same cosets.
Then \(E_H Q_i=C(DI\delta_{i0}+A_i)\).
For the stack of the row \(Q\) from D205 the common kernel projection \(p\) lies over \(H\) and is rational over the copy group under the same integer rank input.
Applying expectation and canceling \(C\) gives \(D p_0+\sum A_i p_i=0\).
Comparison on both arcs forces the identity block \(p_0\) to vanish.
Thus the column of the \(a_i\) on every original projection retains at least its original mass on \(1-p\).
Use the normalization of the column and the gap estimate in D205.
Try replacing the weighted estimate by an operator inequality through a spectral comparison of compressions.
Test small mean errors too.

For [C2571](../claims/Yin_C_A2571_v1.md#statement) put a long word in free letters in place of each ordinary group letter before writing the last auxiliary system.
Specifically extend the original group by a free product with independent free letters and split each letter into three factors, with a different free letter at each end.
Then each first conjugate of \(u\) by a new letter or inverse lies in a free group together with \(u\).
Use more factors for a prescribed larger local radius.
Each new word uses the old element only at its middle.
A short path cannot travel the length of an old letter, so products of conjugates should be free after identifying identical free words.
The group on the auxiliary labels may then be taken to be a free group times the independent lamps and shift, with the original intersection a free group times the shift.
Its amalgam of copies has integer ranks and the sign by the free group product and amenable edge results.
This would address genuinely noncommuting lifts of the input, provided the conditional mean of the lifted expression is still the target.
Check if any assumption on that mean can be removed.

## Removing the rest of the input norm

Let \(p\) be the kernel projection of the common stack and \(U=I-p\).
If \(p\) is zero on the retained coordinate and \(F\) is any affiliated column over \(G\) with that coordinate \(I\), then \(UF\) is still the identity there.
For a projection \(P\) in the original group let \(\rho\) be the range projection of \(UFP\).
It has the trace of \(P\) and lies in \(U\).
The graph argument now gives \(\rho\le UFPF^*U\) in the sense of positive forms, and the weighted comparison with the stack has no loss depending on \(\|F\|\).
Even if the stated observation involves unbounded auxiliary solves, restrict to their spectral cutoffs inside \(P\) and pass to the limit.

There is a comparison without any assumption on the mean.
Put \(W=E_H(Q^*Q)\), \(Z^2=E_G(F^*Q^*QF)=F^*W F\), \(Y=UF\).
Then \(Z\) and \(Y\) have the same kernel.
The negative logarithmic cost of \(Z\) clipped at \(h\) is at most that of \(Y\) plus one half of the cost of \(W\) clipped at \(2h\).
For a product of two injective contractions, reset singular values below \(e^{-h}\) to one in each factor.
The perturbation in rank pays for just the clipped values and the remaining ordinary logarithms add.
For general factors first restrict to support and clip large values at one by contractions.
The other direction loses at most the input width times \(\log^+\|Q\|\).
Compare \(W\) with the average \(B\) of the stacked Gram matrices using the convex minorant of the clipped logarithm on its support.
The straight line from \((0,h)\) tangent at \(e^{1-h}\) for \(h\ge1\) gives the best additive error \(1/e\) per unit trace.
For \(h\le1\) join \((0,h)\) to \((1,0)\).
This improves the constants of [C1597](../claims/Yin_C_A1597_v1.md#expectation-of-a-bounded-input) in the comparison itself.
When \(K\) is locally indicable, [C1596](../claims/Yin_C_A1596_v1.md#statement) also gives the support \(U\) by a bounded formula over \(H\).
This permits a fixed integral comparison on the original group even for rational lifts failing the mean condition.

## A cyclic or torus function with no rational formula

For locally indicable auxiliary groups we should be able to replace the modulus by every fixed bounded measurable function on a torus that is not a rational function there.
If \(x\ne0,y\) have fixed rational formulas, normalize by right multiplication with \((1+x^*x+y^*y)^{-1}\), still retaining a nonzero first entry.
On the column \(B=(x,y)^{\mathsf T}\) after this normalization apply [C1596](../claims/Yin_C_A1596_v1.md#statement) and [C1597](../claims/Yin_C_A1597_v1.md#statement) to \(W=E_{\mathbb Z^q}(B B^*)\).
The support is rational of bounded formula size on commuting monomials and the small positive spectrum obeys a uniform negative logarithmic bound.
For rank two, the row \((\varphi,1)\) has a definite component on this support.
For rank one it also does, by testing one polynomial column spanning it.
Clear the denominators of the support and choose the first column with its first entry nonzero.
The coefficients are bounded integers and the number of frequencies is bounded.
If the residual tends to zero, pass to a subsequence and separate its Fourier sets into translated finite patterns.
Distinct patterns become asymptotically orthogonal even after multiplication by the fixed bounded \(\varphi\).
Some pattern with nonzero first entry would force \(\varphi\) rational.
This gives a definite normalized trace square gap and also positive mass at a fixed scale since both entries have been normalized.
It implies a uniform exclusion even for small errors in the expected row and a small exceptional dimension for the multiplier.
The bound may depend on the fixed function.

## Fixed operators on a general subgroup

A stronger variant can replace the fixed torus by any fixed countable locally indicable subgroup \(\Delta\) and a bounded rectangular matrix \(D\) over its von Neumann algebra.
Assume there is no nonzero vector over the rational division closure of \(\Delta\) on which \(D\) has values in that same closure.
This condition persists on passing to a locally indicable overgroup by tensor injectivity in C1596 (3), writing the entries in a left vector space basis of the larger skew field over the smaller and using adjoints to put the affiliated coefficients first.

For every fixed rational formula, allow relative inverses throughout.
Such expressions are uniformly approximable in measure by group polynomials on locally indicable groups by C1597.
Use the selfadjoint dilation and \(\tfrac12((T+i\epsilon)^{-1}+(T-i\epsilon)^{-1})\) for the relative inverse.
The small positive mass is uniformly bounded by C1597, and the resolvent identity permits approximation of its argument in measure.
For uniformly bounded final values, one more bounded regularization gives approximation in trace square norm by polynomials as well.
Hence bounded evaluations and their joint moments with \(D\) pass to a limit of the groups marked by the variables and the countably many elements of \(\Delta\).
A locally indicable limit is guaranteed since nontriviality with finite abelianization for a given finite list is witnessed by finitely many word tests.
This proves a uniform trace square gap for normalized nonzero rational graph columns.
The rank remains nonzero by applying the same argument to the initial projection.
It gives both the torus statement and stability with a small exceptional dimension for the multiplier.
A divergent loss in the remaining problem must therefore involve inputs outside this conditional comparison, increasing formula size, or failure of the required graph separation.

## Separating the short conjugates

For a prescribed positive word radius \(h\) split each ordinary mark \(a\) into \(m>2h\) letters \(x_{a,i}=z_{a,i-1}^{-1}z_{a,i}\), with \(z_{a,0}=1\), \(z_{a,m}=a\) and new independent free letters at all interior positions.
Killing the old group sends every subset of these letters missing one letter per chain to a free set, by solving for each missing generator in the presentation with one product equal to one per chain.
Distinct free words \(p\) of length at most \(h\) thus have distinct projections.
In the kernel of this projection, a free product of the old group indexed by the free positions, the elements \(p u p^{-1}\) lie in conjugates of distinct factors.
Their subgroup acts on the tree with trivial edge stabilizers.
In its free product decomposition into vertex stabilizers and a free part, each given generator is conjugate into a different vertex factor.
Retraction onto each factor therefore leaves a cyclic subgroup generated by one projected element, and the free part is trivial.
This proves freeness without needing a prescribed basis or any information on the old group.
Use the tree theorem in [Diekert and Weiß, arXiv v3, Theorem 3.19](../literature/pdf/DW13--arxiv-v3.pdf#page=30).

The acute case is a finite sum of rational observations from this auxiliary subgroup followed by words \(p\), or words alternating the new letters and observations on \(u\) and the extra variables.
All prefixes through the chosen radius are controlled simultaneously.
The mean test of C2593 can be imposed after the lift by an arbitrary left multiplier over the auxiliary subgroup, with a small error allowed.
One retains the logarithmic lower bound on the original input spaces without any commutation of the lift with the integral part of the matrix.
A variant without a mean test still gives an integral comparison on the original group via C2591.
