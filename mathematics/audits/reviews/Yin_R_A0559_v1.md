---
author: Yin
---

# Independent review of weighted projective incidence identities over composite moduli

## Finding

At 2026-12-14T13:25 UTC I independently reviewed for Yin the entire [C609 v1 candidate](../../claims/Yin_C_A0609_v1.md#decision-initial) dated 2026-12-14T13:23 UTC.
Its unfiltered Git blob hash was `791eaedd5707980de72aa128fb2bd337877008c2`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the A0006 contract, C605 and the original source passages before consulting R554 on C605 and R508 for format.

The argument establishes (1)–(5) in full, including the converse in (1), the componentwise alternatives for (2) and the application to signed cancellations under the stated coverage conditions.
I found no unresolved dependency for these assertions.

### The ordinary points and the extras

Fix a component modulo \(l^a\) with some nonzero weight.
Inverse symmetry transfers a minimum valuation \(b<a\) to an ordinary point \(x\).
Two distinct plain lines through \(x\) give the entry of valuation \(b\), and every sum has valuation at least \(b\).
If the minimum factor valuations are \(s,t\), a row and a column attaining those minima can be paired, so \(\min(a,s+t)=b\).
Consequently \(s+t=b\), and dividing the factors separately leaves precisions \(a-s,a-t\), both at least \(a-b\).
Cancelling \(l^b\) in the congruence gives precisely the product identity modulo \(l^{a-b}\).
The all-zero component requires no division.

Selecting one plain occurrence of each line on each side gives the same unit in every off-diagonal entry on the pencil through \(x\) after division.
Even for \(Q=2\), two rows admit a third line as common comparison column, and the same holds with the roles reversed.
For \(y\ne x\), the two other lines through \(y\) used in the proof exist for this same reason.
Their entries against \(xy\) and each other give \(c_y(c_y-c_x)=0\).
At least one factor is a unit since their difference is a unit, so \(c_y\) is zero or \(c_x\).
Pairing a plain line off \(x\) with the pencil makes its weight constant.
If \(y\ne x\) carries \(c_x\), this gives the same weight everywhere off \(xy\), and joining any such point to each point of \(xy\) other than \(x\) finishes the propagation.

With ordinary support \(\{x\}\), its partner is necessarily an extra \(e\), and injectivity leaves no other extra of nonzero weight.
Testing against plain lines through \(x\) determines the two factors even for types carrying extras.
For a pair of types both containing \(e\) the resulting product counts only the possible contribution from \(x\).
Subtracting this product from the intersection sum leaves the unit \(c_x\), contradicting equality.
Coverage on both sides is essential to this test.

In the full-support case a plain line through \(x\) paired with itself gives \(Qc_x=0\).
Testing against plain lines now fixes every factor on each side, including repeated occurrences.
Thus each extra intersection size annihilates \(c_x\) as well.
Restoring \(l^b\), using Bézout's identity and combining the components gives (1).
Conversely the divisibility in (1) kills each correction to the single ordinary intersection weight, giving the asserted outer product.
The constant generating the unit ideal is a unit, which gives \(n\mid d\).

### The two lists and the root

I checked Mghirbi and Douglas, [arXiv:2611.04599v1](https://arxiv.org/abs/2611.04599v1), internal version 1.0.3, pp. 18–20, 24–26 and 30.
In Definition 6.2 the proportion with extras in each line class on either colour of the first side is \((2p-1)(Q+1)/(p(Q^2+Q+1))<1\).
Each \(p\)-subset occurs and the second side has both possibilities, giving \(d=\gcd(Q,p)=p\).
Definition 6.2 pairs each extra with a distinct ordinary point.
For Definition 7.1, Lemma 7.5 explicitly pairs the extras to distinct affine ordinary points.
Proposition 7.6 gives positive multiplicities for all non-root types for sufficiently large replication and adds exactly one root on the first side.
Indeed the uniform multiplicities are \(Q+1\) and \(p^2Q^2-(p+1)(Q+1)>0\) for \(Q=p^5\), with fixed corrections before adding the root.
The complement sizes and intersections give \(\gcd(Q,p^2,p^2-p)=p\).
These checks use the stated pairing and counts alone, without the colour-balance or random-graph existence arguments.

Restricting each product to non-root rows and columns therefore gives constants killed by \(p\).
The root meets each block in \(p^2\) extras and itself in \(p^2+p+1\), so its only correction to the constant first matrix is \(\lambda\) at \((r,r)\).
In each prime-power component the minor using the root and one other row and column in the first outer product yields \(\lambda(\lambda-u)=0\).
If \(\lambda\) is a unit then the component is exactly modulo \(p\), \(\lambda=u\), and the non-root row and column force (3).
Otherwise \(\lambda-u\) is a unit, giving \(\lambda=0\).
Both root factors are then units and the remaining factors of the first product vanish.
A non-root row of the second product gives \(\lambda'=0\), and the root row forces \(\gamma=0\).
Substitution gives both converses, and the Chinese remainder theorem permits independent choices.

### Signed products and the norm restriction

On complete immersed components, reversing a common step preserves the group label and the weight and reverses the sign.
The involution on triples has no fixed points, so this gives cancellation even in characteristic two.
At the root the exceptional term contributes \(+u\) at the identity, which explains the negative sign on the right column used to obtain \(u\).
The second calculation uses the same left column and allows different inverse-symmetric weights.

Every \(\gamma_j\) vanishes modulo \(n_0\), including when \(n_0=1\) where this is vacuous.
Divisibility persists on summing over any sublist, collecting equal labels and changing the integral lift since \(n_0\mid n\).
A nonzero lift has a coefficient of absolute value at least \(n_0\).
With \(q=n\) in C605, \(n_0\le\|Z\|_{\ell^1}\le(1+m)S\) gives the claimed necessary logarithmic condition.
Combining coprime moduli entrywise requires the same lists and a shared left column within each pair of equations.
Positive global multiplicities alone give no such coverage of an individual component.
The argument leaves open constructions using other lists, edge-dependent weights or additional group equalities.
This review makes no completion judgment on A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0609_v1.md#decision-initial) | The open decision of 2026-12-14T13:23 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0609_v1.md#statement) | All quantifiers and conclusions in (1)–(5), including both applications and the limits on component coverage. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0609_v1.md#argument) | Whole proof from valuation reduction and the pencil argument through the two lists, root alternatives, norm bound and signed products. |
| [Finding](#finding) | [MD26, Definition 6.2](../../literature/pdf/MD26.pdf#page=19) | Pages 19–20, including Lemma 6.3, the involution, full line classes and extra intersection sizes. |
| [Finding](#finding) | [MD26, Definition 7.1](../../literature/pdf/MD26.pdf#page=24) | Pages 24–26, Lemmas 7.2 and 7.5 and Proposition 7.6 for the block counts, matching, positive multiplicities and unique root. |
| [Finding](#finding) | [MD26, Lemma 6.1](../../literature/pdf/MD26.pdf#page=18) | Pages 18–19, common steps, sign reversal and the integral identity in part (a). |
| [Finding](#finding) | [MD26, Proposition 7.11](../../literature/pdf/MD26.pdf#page=30) | The exceptional term and signs of both products on the selected components. |
| [Finding](#finding) | [C605, common row](../../claims/Yin_C_A0605_v1.md#a-common-row) | The modulus product, nonzero integral lift and size condition in (1)–(3), also covered by [R554](Yin_R_A0554_v1.md#finding). |
| [Finding](#finding) | [C605, signed cancellations](../../claims/Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits) | Complete components, simultaneous right multiplication, inverse labels and the root sign. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Integral coefficient norm and the scope of the logarithmic lower-bound question. |
