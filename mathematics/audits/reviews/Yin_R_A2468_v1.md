---
author: Yin
---

# Exact low spectra and the tests for actual and limiting nullities

## Finding

At 2026-12-30T00:48 UTC I independently reviewed the whole [initial proposal of C2495 v1](../../claims/Yin_C_A2495_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed proposal and checked its cited mathematical inputs without development discussion, author defenses or prior review findings.
The statement follows in full at the declared dependency interfaces.

### Prime powers and coefficient bounds

The pivot factorization in C2013 at modulus two gives (6) by taking the all-first tensor coordinate.
The inverse coordinate map on the kernel is the graph map in the proof.
The pivot lower bound controls the nonzero spectrum by passing to the product in the opposite order.
Fixed norms raised to \(\log_2 d\) remain polynomial since \(d<8/\delta\).
In particular the number of nonidentity terms in \(I_d-S\) is polynomial by integrality, and each nonidentity label generates an infinite cyclic subgroup in the torsion-free product.

C2484 gives infinite order for the other cyclic generator, so each HNN step has isomorphic associated subgroups and preserves the earlier embeddings and torsion-freeness by C413.
There are only finitely many such steps with one relation each.
The resulting finitely presented group embeds in \(U\), with regular norms and traces preserved by decomposition into right cosets.
Rounding the field size costs a factor at most \(p\).
The widths in C2484 and the bound \(q_p^{11}\) on each label set therefore give polynomial sizes and support counts even after repetition and conjugation.
Truncation on the two outside indices keeps exactly \(t\) diagonal copies of the central difference.
The cofactor is a unit at its own prime, and the bound \(\lceil t/n_p\rceil\le 2t/n_p\) gives (7) with the stated choice of \(q_p\).

For right digit \(j\) the block column is \(m-1-j\).
After the shift by \(s\), the inverse contributes from column \(m-1-j-s\) exactly when this is at least the left index \(i\).
Its coefficient is then \(p^{i+j+s-m}\), so all omitted terms in the digit product are integral, including the boundary \(i+j+s=m\).
Replacing any integer by its residue also changes the divided product only by integral terms.
Multiplication by \(M\) leaves precisely the required cofactor at each prime, proving (8).
The three added terms in (9) are \(W D(x)R\), \(L D(x)V\) and \(W D(x)P V\), all integral.
Digits cost at most \(p-1\) apiece and inverse entries have absolute value at most one.
This keeps the bounds uniform even for large prime exponents and arbitrary signed numerators.

### The nested projections and the lifted matrices

The rescaled stack on \(K\) differs from its coordinate isomorphism by an operator of norm at most a polynomial divided by \(m_0\).
Composing the error with the inverse coordinate map permits norm at most \(1/2\) with polynomial \(m_0\).
Zero extension then gives right inverses bounded by the same polynomial for every shortened stack.
The range has trace \(n-j\), so subtracting from \(\mathrm t(\pi_K)=n\) gives trace \(j\), including \(E_0=0\).
Only rows of \(W_3\) are deleted, and \((k-J)/k=(1+2b/t)/d\le(1+\delta/16)/d<\delta\), with \(J\ge2\).

For \(v_K=\pi_Kv\), the correction inside \(K\) costs at most the right inverse norm times \(\|\mathcal L_jv\|+\|\mathcal L_j\|\|v-v_K\|\).
The gap of (6) controls the last distance.
The positive lower bound of the augmentation-zero scalar \(F\) in the first copy of \(D\) therefore gives the uniform gap of (10) after squaring.
This justifies continuous functional calculus in the reduced algebra.
Each deleted row contributes one copy of \(F\) on a single coordinate, of rank one.

The two conditions \(E_jL=0\) and \(RE_j=0\) kill the digit term on both sides.
The augmentation correction vanishes there too, and \(\varepsilon(S_*)=I_k\) ensures exact cancellation at augmentation.
The denominator \(2rQ\) allows the halving before adding the adjoint.
Summing the constant part of the bound for \(Y(x)\) costs at most \(s(A)+\|C\|_{\ell^1}\) times a polynomial.
With the same \(m_1\) for every \(j\), the lower estimate on the complement is at least \(r\Lambda+(r-1)\|C\|_{\ell^1}\).
Thus (11) gives the claimed cost, reduction, positivity under the stated assumptions and differences of rank \(h\).
All projections were fixed before choosing \(G,h,A,C,\Lambda\).

The real part estimate gives a singular value lower bound on the reducing complement, with the upper endpoint in (3) excluded.
The product trace gives the factor \(j\) on the other summand.
At \(z=0\) the complementary measure has mass \(h(k-j)\) and support in \([1,\|B_j\|_{\ell^1}]\).
Its logarithmic integral obeys (4), preserving divergence for \(j\ge1\).
For [A0006](../../tasks/Yin_T_A0006_v2.md#contract), the Gram matrix doubles the omitted-zero logarithm even with kernel and has coefficient sum at most \(\|X\|_{\ell^1}^2\).
At \(j=1\) the additive error is uniformly bounded at fixed size, coefficient bound and \(r\), and the same product group works for every input over a fixed group.

### Tests at fixed \(N\)

C413 supplies one bounded triple in each failure implication, with the same summed trace and a fixed positive scaling of the Gram spectrum.
Universality applies to any hypothetical finitely presented counterexample to [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and to \(U\times U\).
C1359 v2 gives the further embedding into \(P(U)\) and the triviality of all indicated images, so augmentation suffices for the image assertion.
The power of two in \(Q\) gives \(\log M=O(N+\log N)\) and \(P_*\le N\).
The padding has \(O(N)\) terms and gives a positive low mass fraction at least \((4N-1)/(4N+1)\).
The size and polynomial bound are consequently uniform in the triple index and the requested mass.

Multiplying a dense set in \([0,1]\) by \(J\) and restricting to \([0,1]\) preserves density there.
For a prescribed limiting mass \(\theta\), the choice \(\theta/J\) works even at the endpoints since \(J\ge2\).
At fixed \(N\) the padding atom stays positive and the complementary measures have fixed mass on a common compact interval above zero.
Taking a further convergent subsequence leaves the limiting mass at zero equal to \(J(\theta/J)=\theta\).
Under A0004 the integral nullities of the original triple have upper limit at most \(\theta/J<1\), hence eventually vanish.
For \(\theta>0\) the eventual logarithmic upper bound is a constant independent of \(\eta\) plus \((\theta/2)\log\eta\) for each \(0<\eta<1\), which proves the asserted divergence.

Conversely A0004 gives actual integrality on \(P(U)\).
For [A0001](../../tasks/Yin_T_A0001_v1.md#contract), the fixed coefficient bound gives finitely many integral arrays up to naming the labels.
After diagonal selection the eventually trivial words form a normal subgroup closed under taking roots.
The resulting torsion-free quotient realizes all limiting moments since each moment uses only finitely many words.
The common compact spectral bound determines the measure from these moments, so its atom at zero is an actual kernel trace in the scope of A0001.

### Sources and limits

The cited fixed results supply the substantive inputs at the stated scopes.
C2494 is a comparison for the squarefree case.
I found no missing substantive source at these interfaces.
I did not re-audit the underlying proofs or their external sources, and the review establishes no Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2495_v1.md#statement) | All parameters, (1)–(5), determinant reductions, actual and limiting tests and conditional divergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2495_v1.md#argument) | Whole proof, including (6)–(11), uniform costs and gaps, and both directions of the tests. |
| [Finding](#finding) | [C2013](../../claims/Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | Pivot, tensor bounds and the scalar in the finitely presented group. |
| [Finding](#finding) | [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Prime power factors, widths, supports and order of the central element. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN embeddings, torsion, universality and both fixed triple conclusions. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | Containment, finite presentation, torsion-freeness and trivial images of the fixed quotient. |
| [Finding](#finding) | [C2494](../../claims/Yin_C_A2494_v1.md#decision-reviewed-common-grid) | Comparison only with the earlier common space for a squarefree denominator. |
