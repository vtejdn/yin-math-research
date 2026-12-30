---
author: Yin
---

# The determinant obstruction with the free pair inside the pivot group

## Finding

At 2026-12-30T14:19 UTC an isolated agent for Yin, outside proof development, independently checked the full statement and argument of [C2556 v1](../../claims/Yin_C_A2556_v1.md#statement) in the working copy.
The initial inputs were the mathematical text, the fixed dependencies identified below, the relevant Haagerup–Knudby passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
No earlier findings, development discussion or defenses were supplied or used.
I find both estimates and the accompanying assertions proved at the stated scope.
The review checks the uses of the cited project results and takes their underlying constructions as inputs, without a new audit of all their antecedents.

### The function and its cost on the initial group

Here \(a,c\) denote a free pair as constructed by taking powers in [C2013 v1](../../claims/Yin_C_A2013_v1.md#a-perfect-direct-product-on-two-generators).
On the tree, each parent–child edge contributes at most \(3^{-1/2}|u_{\rm parent}|^2+\sqrt3|u_{\rm child}|^2\) to the adjacency form.
Summing bounds the adjacency operator above by \(2\sqrt3\), and the truncated radial vectors in [C2552 v1](../../claims/Yin_C_A2552_v1.md#a-simultaneous-subtraction-at-the-least-integer) attain this value in the limit.
Right cosets preserve the regular endpoint \(f\) after inclusion.

The spherical function attribution agrees with Haagerup and Knudby, arXiv:1304.5763v2, [p. 4, (2.4)](../../literature/pdf/HK15--arxiv-v2.pdf#page=4) and [p. 6 before Theorem 3.1](../../literature/pdf/HK15--arxiv-v2.pdf#page=6), with \(q=3\) and averaging eigenvalue \(s=\alpha/4\in[-1,1]\).
The local positivity proof suffices independently of the source proof.
There are six choices of the incoming edges at the root and three at each subsequent vertex with one edge fixed.
The resulting probabilities on connected sets of full stars are independent of the chosen root, so averaging the phase Gram matrices gives a radial positive definite function with the indicated recurrence.
Extending by zero splits Gram matrices over left cosets.
I found no missing source input in this use.

The sum of powers \(u_j\) is bounded by \((j+1)r^j\) even as the roots coalesce.
Through depth \(l=\lceil\log_3 M\rceil\) the squared sum costs \(O((1+l)^3 e^{2vl})\), and beyond it the cost is at most \(O(M(1+l)^2r^{2l})\) uniformly for \(r\) bounded away from one.
For a fixed finite orbit combination the same estimate holds up to its own constant, since two-sided translation preserves cardinality.
Pairing with \(A^{2j}\) costs at most a polynomial in \(j\) times \(s^{2jv/\log3}\|A\|_{\rm reg}^{2j}\), now with \(s\) the label count.
Taking roots and testing any higher spectral projection on the dense orbit span proves (4) without a uniformity requirement on the orbit combination.

For every finite sequence of the allowed operations, [C2553 v1, (1)–(3)](../../claims/Yin_C_A2553_v1.md#statement) applies to the positive invertible integral input.
The [removal of the identity coordinates](../../claims/Yin_C_A2553_v1.md#dropping-the-extra-coordinates) uses the constant primitive restriction from [C2550 v1, (5)](../../claims/Yin_C_A2550_v1.md#a-stronger-estimate-on-consecutive-powers), with determinant loss at least one quarter of the codimension.
In C2553 (5) the extra loss of \(j\) coordinates costs at least \(j\) in determinant by the positive integral coefficients of \(\det(A+tN)\), giving \(h\le4(\Delta-d)\) independently of stabilization.
In [the restriction to the original group](../../claims/Yin_C_A2553_v1.md#returning-to-the-original-group), separate cosets eliminate mixed terms in the squares.
Thus \(X-Z_{\mathcal H}\) remains a sum of squares with positive constant metrics after compression by \(J_1\) and evaluates positively.
The support of \(Z_{\mathcal H}\) has at most \(d^2 h\|X\|^2\) labels by integrality and Parseval, and the two factors involving \(J_1\) increase this bound by at most \(s_1^2\).
For \(W'=X^{-1/2}Z_{\mathcal H}X^{-1/2}\) one has \(0\le W'\le I\) and \(\mathrm t((W')^2)\le h\).
Consequently \(\|J_1^*Z_{\mathcal H}J_1\|_2^2\le h\|J_1^*XJ_1\|^2\) in the regular trace.
The [negative part comparison](../../claims/Yin_C_A2553_v1.md#a-positive-definite-test) and Cauchy–Schwarz on the enlarged support give (5), including vanishing when \(h=0\).
This argument evaluates the already compressed element and needs no extension of the representation to an overgroup.

### The block, integer correction and test columns

The [modulus two input of C2013](../../claims/Yin_C_A2013_v1.md#congruence-without-losing-the-two-invertible-diagonals) retains rank one under the regular invertible congruence by \(V_n\), which preserves integrality, identity augmentation and reduction modulo two.
The leading coefficient of each entry is \(4F S^0_{11} F\) in degree two, with \(F S^0_{11} F\) positive invertible.
This gives entrywise invertibility for large \(n\), and the normalized tensor has the common leading entry \(B\) with coefficient sum error \(O(n^{-1})\).
The normalized first column times the inverse normalized pivot has first entry one and all remaining entries \(1+O(n^{-1})\) in regular norm.
Its closed range exhausts the rank one range by faithfulness, giving (6) and a uniformly bounded inverse for dropping the first coordinate on its orthogonal complement.
For the fixed scalar \(1-B/c_0\), (4) gives one contraction constant below one for all small \(v\) and all the ambient groups.
The geometric sum therefore gives the claimed error in both representations with polynomially many labels, since the base support is fixed and its powers have degree \(O(\log m)\).

I checked [C2495 v1, (6)–(11)](../../claims/Yin_C_A2495_v1.md#a-large-kernel-with-an-invertible-coordinate-map) with \(r=1,\ Q=2^m,\ \delta=1/4\) and [C2552 (2)](../../claims/Yin_C_A2552_v1.md#the-stable-letter) with numerator \(1-2^m\).
The number of nonidentity terms in \(I-S\) stays between one and a fixed constant for \(n\le m\), and the cyclic identifications in the multiple HNN extension still use infinite order elements.
The least field size is comparable to \(m\), giving \(k\asymp m^{11}\log m\) and \(b\asymp k\) by the displayed sizes in C2552.
C2495 (7) permits the \(2b\) distinct copies.
The varying coefficients use the same binary digit bounds at precision \(m+1\), so taking equality in the lower bound for \(m_0\) gives a common polynomial bound and the growth in [C2552 (5)](../../claims/Yin_C_A2552_v1.md#size-of-the-least-correction).
The scaled perturbation on the kernel is \(O(m^{-1})\), preserving surjectivity of the shortened stack and giving \(J=k-k/16-2b\ge3k/4\).
The integral lift has identity augmentation and acts by \(2^{-m}\) on \(E_J\).
The gap of \(H_J\ge fG\) off this joint kernel, whose complement is nonzero, guarantees existence of the [least integer in C2550](../../claims/Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample).

The [orthogonal ranges calculation of C2554 v1](../../claims/Yin_C_A2554_v1.md#the-leading-coefficient-of-the-regular-threshold) applies to \(W_i\Pi\) since the two lists of copies are disjoint.
The symmetrized compression is off-diagonal on their initial spaces, costing at most \(\|D_1\|\|\pi_{22}\|\) with no factor two.
Here \(PM_0P=D_1\), \(\|D_1^{-1}\|\le2\) and \(\|\pi_{22}\|=1/16+O(n^{-1})\).
The connector with \(M_0\) costs at most \(2T^*T\) in absolute form.
Retaining \(2^{-m}I\) ensures strict positivity at the sufficient rounded coefficient in (7), with rounding cost \(O(m_0^{-2})\) after scaling.

The identities \(WJ_0=0\) and \(WW^*=I\) cancel \(T_0J_0\) exactly in \(TJ_1\).
The residual has norm at most \(\|T_0\|^2\|J_0\|/m_0\) in each representation.
The selected first columns act in disjoint copies, so their errors in \(S_*J_0\) take the maximum over copies.
The correction to this product costs \(O(n^8 m^{-1} n^{-8})\), giving (8).
In (9), \(WS_*J_1=I+O(e_m)\) gives the displayed off-diagonal blocks, and the other terms of \(J_1^*A_0J_1\) are bounded before division by \(m_0^2\).
The factor sixteen follows from \(I_1^*(F I_k)I_1=16F I_{2b}\), with \(\|F\|\le8\) in either representation.
No commutation with the pivot or tensor product threshold formula is required.
The negative regular direction at coefficient zero proves \(\beta_*>0\), so (7) gives polynomial coefficient sum for \(X\) and (9) gives \(\|J_1^*XJ_1\|_{\rm reg}=O(m_0^2)\).

### Quantifiers and consequences

After evaluation and division by \(m_0^2\), the form on the minimum eigenspace of the off-diagonal matrix is at most
\[
        -\sqrt3\,\|D_1\|v^2/f+O(n^{-1}+m^{-1}).
\]
The identical chains give dimension at least \(b/(m+1)\), so absorbing the error gives squared negative part norm at least a constant times \(v^4 k/m\) in the summed trace.
This excludes \(h=0\).
For \(\Delta\le k\) all support and regular norm bounds in (5) give one exponent \(u\) independent of \(v,n\) and the operations.
The factor \(m_0^4\) cancels, giving (10), and \(\Delta>k\) already suffices.

For (1) one can use \(\min(\epsilon,1/2)\) in choosing \(v\), then fix \(n\) and let \(m\) grow.
This absorbs the cubic logarithm and ensures a diverging bound even for a large requested \(\epsilon\).
For (2) taking \(n=m\) and \(v=1/\log m\) makes the error \(o(v^2)\) and the exponential cost bounded, leaving the four logarithmic powers from \(v^{-4}\) and three from (5).
The starting eigenvalue and polynomial norm give the stated logarithmic upper bound with the contract's unnormalized trace.
These obstructions concern the selected families only and settle neither torsion-free question of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2556_v1.md#statement) | Both determinant bounds, block and multiplier choices, order of quantifiers, allowed operations, size, augmentation and spectral assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2556_v1.md#argument) | Whole argument through (10), including the spherical function, compression, varying block, threshold, test columns, dependency uses and final logarithmic and scope conclusions. |
