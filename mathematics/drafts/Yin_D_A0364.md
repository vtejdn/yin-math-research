---
author: Yin
---

# Which elements can enter the kernel tests in two nested HNN constructions?

On S49 for A0006 v2, try the full group of C2619 instead of requiring inputs over the base in C2791.
Both lists have a projection onto the free address group, even when the data are arbitrary and have torsion.
By C1583 with C1584 at \((0,1)\), at each projection we only need tests on bounded words in the kernel.
Descending twice gives a computable common radius in the original marking for all terminal tests.
If the resulting short words generate a locally indicable group, C1436 and C1271 give all the ranks and logarithms needed for the entire expression.

Write \(D\) for the data, \(H\le D\) for a subgroup fixed by each stable letter, \(F\) free and \(C_e\le F\).
Write \(\rho_e:C_e\to C_D(H)\) for the homomorphism in \(t_e c t_e^{-1}=\rho_e(c)c\).
With a representative \(r\) of each left coset \(f C_e\) and \(f=rc\), the conjugate of \(t_e\) by \(f\) equals
\[
                        \rho_e(c)^{-1}s_{e,r},\qquad s_{e,r}=r t_e r^{-1}.
\]
Thus the full kernel is \(D*_H(H\times\mathbb F(s_{e,r}))\).
For a free factor of additional letters outside the list group take their distinct conjugates by every \(f\), as a further free factor in this kernel.
Prove this by the action of \(F\) on the proposed kernel and reciprocal maps.
Use a direct product with any independent auxiliary group inside the list group before taking this last free product.

In C2619 the outer quotient removes the free letters \(a,b\), including arbitrary shifts \(a^m\).
A word of length \(u\) in the allowed marks uses at most \(u\) copies of \(b^{\pm1}\), after splitting a bounded number of pieces per mark.
Choose coset representatives minimizing that count.
An occurrence of the outer stable letter then gives a word in at most \(2u\) inner instructions followed by a free letter, since the nontrivial reduced products of the conjugates of \(b\) have exactly their reduced number of \(b\)'s.
The extra free letters for moving the comparison are harmless.
Each inner instruction is a bounded word of the first list, the infinite cyclic \(z\) and the rotating group \(K\), with no separate occurrence of the original data.
Apply the inner quotient on this kernel, killing the additional free factor.
For inner length at most \(v\), all the prefixes in the first free group can be chosen as coset representatives if \(d>v\), since a nonidentity word in the first associated subgroup has length at least \(2d+1\).
Thus the short words in the second kernel use only the factors \(K\), the fixed \(z\), and free letters.
Lifting back through the lamp and clock subgroups preserves local indicability.
This would rule out every bounded rational substitution on these marks preserving the loss, independently of the final residual, exact input guards, coset spread, rank hypothesis on the data or norm of the relative inverses.
Check that actual powers \((Va)^m\), extra comparisons, and all signs are covered.
Also test replacing the length bound at the first list by a bound on the number of short prefixes that fall in a single coset, to admit direct access to a few data.
