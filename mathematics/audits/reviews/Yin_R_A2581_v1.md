---
author: Yin
---
# Energy and support of columns detecting a growing mean loss

## Finding

At 2026-12-30T20:12 UTC I independently checked the full statement and argument of C2602 v1, including (10) and the two versions of (3).
I found no mathematical gap at the stated scope.
I worked as an isolated agent outside proof development, with the fixed mathematical text, the indicated inputs, the original contract and the applicable rules.
I received no development discussion, author defense or prior verdict on this proof.

### The two energies

For one column and zero kernel, C2559 gives the lower bound \(2\log c-2\mathcal P(F)/N\) with the energy scaled by \(c^{-2}\).
The ratio \((1+E)/(1+E/c^2)\le c^2\) gives the claimed lower bound even for an infinite supremum.
Both energies dominate the squared coefficient norm of the output since the scalar group trace is a state.
Integrality therefore gives \(\|Fz\|_p^p\le E\), and Jensen's inequality followed by \(1+M^2E^{2/p}\le M^2(1+E)^{2/p}\) gives (4).

C1114 has actual involutions from the extra dihedral factors in its scalar construction, which persist under the final embedding.
Its injective scalar \(x^*x\) has divergent negative logarithm.
C2601 at \(K=1\) preserves the divergence and injectivity on a free product with a finite rank free group, preserving finite presentation and torsion here.
For the conditional assertion, restriction to the support subgroup and the second assertion of C461 give an injective Gram witness, possibly on a different torsion-free group.
Identity padding, the direct cyclic factor when needed and the free product in C2601 preserve torsion-freeness.
In both cases the operator is fixed as \(p\) varies.
The increasing truncated supremum tends to infinity since every column has finite energy.
For fixed \(p<2\) its ratio to \(\log R\) has upper limit at most \(2w\) by (4), and the zero column gives the lower bound zero.
Only now need one let \(p\) increase to two.

### The weighted estimate

The off-diagonal entries of \(W^*\mathbf1_{[0,u]}(|X|)W\) have trace zero because the binary words are distinct.
Conjugating next by \(C/\sqrt K\) averages the diagonal traces, giving \(\mu\) at every site by right translation.
The reduced path argument of C2601 applies to five free letters per input, independently of their coefficients.
The normalized projection of the receiving vector onto the high spectral space has squared mass \(\mu\) off that site.
The contribution there to the dual norm raised to \(q\) is at most
\[
  4(\lambda/4)^q+\lambda(d/4)^q\le \lambda^2/4+9\lambda/16 .
\]
Removing the parent at the site leaves either four light edges or three light edges and one heavy edge.
The weight on the latter gives precisely \(d^q\lambda^{1-q}\).
For light arrivals the ratio of \(3+2\lambda\) to this term is at most \(\lambda\), since \(q\ge2\) and \(d\ge2\).
Using \(d\le2+\lambda\), the sum of the \(p\)-th powers of the parent coefficients over the four light child outputs at a heavy incoming edge is at least \(\lambda 2^{2-p}(1-4\lambda)\).
At the root or a light incoming edge the heavy output alone contributes at least \(2^{2-p}(1-2\lambda)\).
The common factor \(2^{2-p}(1-4\lambda)\) exceeds \(1+w\) throughout the indicated range by \(2-p=2pw\) and \(\lambda=w/128\).
Each nonroot child occurs once, so the triangle inequality loses at most one weighted input norm.
The remaining factor is at least \(w/3\), and removal of the weight retains at least \(\lambda^{1/p}\ge\lambda\), proving (5).

### Realization and losses

After division on the left by the first free letter, the other four letters form part of a free basis.
C2567 bounds the norm of the \(n\)-th power of their sum by \((n+1)2^n\), giving convergence of the inverse series for each \(d>2\).
The height sending these four letters to one splits by any of them, so C513 applies with invertible constant \(d\) and gives the lower logarithm bound.
Distinct conjugating words in \(F_3\) leave nontrivial intervening binary words between consecutive distinct conjugates.
Thus the embedding in the fixed free product is faithful.
Parts 1 and 3 of C561 give the required overgroup before the generating list is chosen.
Summation over right cosets extends (5) to arbitrary locations there.

For the unit interval indicator, the error in C1222 bounds the list mass above \(s/L\) beyond the first interval by \(O(L^{1-\eta}/s)\).
The missing length on that interval at fixed level \(\theta<1\) is \(O(L^{-\eta}/(1-\theta))\).
These bounds include the closed singular thresholds in (6).
The positive logarithm is at most \(M\log3=o(DL)\), and \(M/K=O(J_0L^{-\eta}\log^2 L)=o(1)\) for fixed \(J_0\).

In (7) the last doubling variable equals \(\xi/K\) at zero auxiliary error, so elimination retains the full coefficient \(d\).
With summed trace, bounded multiplicativity gives
\[
 \mathcal P(F_0)=\mathcal P(A)+\mathcal P(V)+\tfrac12 K\log K+mK\log2 .
\]
The elementary shears have zero logarithm by sign conjugation to their inverses.
All extra costs are \(O(K\log K)=o(DL)\).
In commuting variables the conjugates have one common monomial, giving absolute coefficient \(2^{mK}K^{K/2}(6+1/K)^K\) as in (1).
The fresh copies separate the generator rows and columns, and the copy and addition chains use each variable at most twice after definition.
Their pivots are signed units or letters, so the expanded determinant is a single Laurent monomial and polynomiality forces nonnegative exponents.
Only \(O(K)\) terms need words of length \(O(m+1)\), giving \(N\asymp K(m+1)\) including the original positions.

The doubling errors sum with geometric weights and the tensor errors grow by at most two per step, yielding (8).
Each original coordinate or expansion error enters only boundedly many chains of length \(O(m+1)\) and each output combines boundedly many chains.
The resulting row and column bounds control the coefficient norms uniformly in \(p\).
Combining the two factors \(K^2\) in (8) with (5) and absorbing \((m+1)^4\) into \(O(K^2)\) gives (9).

### Finite tests and scope

The estimates \(h\asymp J_0\log L\) and \(\log K\asymp\log L\) have comparison constants independent of fixed \(J_0\) for sufficiently large \(L\).
Thus (6) at \(s=h/16\) permits the stated \(C_6\) before \(J_0\) is enlarged to absorb the polynomial factor in (9).
Both choices of \(w\) eventually satisfy \(128/K\le w\le1/8\).
With \(M=e^{h/8}\), (4) forces \(\log(1+E)\ge3h/(8w)\).
Jensen also gives the residual ratio at most \(e^{-h/2}\), and at most \(3s(z)\) output sites give \(\log(3s(z))\ge3h/(8w)\).
Since \(N\le L^B\) for some fixed \(B>0\), any \(0<\delta<\eta/(2B)\) absorbs the fixed factors and the additive one in (2).

At \(s=L/4\) the choice \(w=C_7\sqrt a\) gives a multiplier at most \(e^{L/3}\).
The residual hypothesis then forces \(\log(3s(z))\ge L/(6w)\), proving (10) since \(\sqrt a=O((\log L)/\sqrt L)\), without integrality.
The positive spectral mass at \(s=3L/4\) gives a lifted vector with residual ratio at most \(7\sqrt K e^{-3L/4}<e^{-L/2}\), so finite approximation works.
These growing orders leave fixed-complexity divergence unresolved, and the torsion-free part of (3) remains conditional.

The direct sources suffice for these uses.
I checked their indicated mathematical interfaces and the finite-tracial multiplicativity argument in FK52 U001, with the trace rescaled by matrix order.
This review does not re-audit the original literature, the complete proofs underlying the input Claims, background comparisons or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2602 statement](../../claims/Yin_C_A2602_v1.md#statement) | All quantifiers, both energies, (1)–(3) and the prescribed depth assertion. |
| [Finding](#finding) | [C2602 argument](../../claims/Yin_C_A2602_v1.md#argument) | Whole proof through (10), existence, conditional assertion and scope. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction between individual and uniform questions. |
| [Finding](#finding) | [C2559](../../claims/Yin_C_A2559_v1.md#statement) | Injective one-column lower bound for both energies. |
| [Finding](#finding) | [C2601 forest](../../claims/Yin_C_A2601_v1.md#equal-diagonal-measures-and-the-forest) | Logarithm, injectivity, equal diagonals and incidence structure. |
| [Finding](#finding) | [C2601 estimates](../../claims/Yin_C_A2601_v1.md#two-lower-bounds) | Pairing and lower bounds for fixed exponents below two. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Injective scalar Gram element with infinite negative logarithm. |
| [Finding](#finding) | [C1114 scalar construction](../../claims/Yin_C_A1114_v1.md#from-a-matrix-to-one-element) | Involutions retained through the finitely presented embedding. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Contrapositive of the unconditional injective Gram reduction. |
| [Finding](#finding) | [C2567](../../claims/Yin_C_A2567_v1.md#a-genuine-small-negative-part) | Fixed word length convolution estimate. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Height inequality with constant term \(d\). |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) | Fixed group, sparse pencils, size and step function error. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#statement) | Embedding, torsion, linear representations and finite presentation. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded invertible products with summed trace. |
