---
author: Yin
---

# Independent review of nullity and signed addition bounds for sparse tensor selections

## Finding

At 2026-12-29T16:23 UTC an isolated reviewing agent for Yin found the full argument of [C2380 v1](../../claims/Yin_C_A2380_v1.md#decision-initial) valid through the initial decision, Git blob `fa29ccc13ab47155091dccf1b782050cff4db526`.
The reviewer had no part in developing the proof and examined the proposal, its declared mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussions, defenses or prior findings on the proposal.
The estimates concern exact circuits for the specified constructions with fixed input and summed matrix traces.
They leave the general lower bounds in the contract open.

### Order and section logarithm

Multiplying a truncated kernel equation by the Laurent inverse forces all but the last \(d_S\) coefficients to vanish.
Conversely, an output vanishing in the first \(d_S\) places has a preimage obtained by truncating the inverse applied to it.
Thus for \(l>d_T+d_S\), the map \(S_l\) from \(\ker(T_lS_l)\) onto \(\ker T_l\) on affiliated columns has kernel \(\ker S_l\).
Translation identifies the terminal equations at all these lengths.
Dimension additivity gives the asserted order, and a shift by \(t\) adds the full matrix size, so the Laurent extension is well defined.
Conjugating a shear to its inverse kills its order.
The two kernel projections of \(A,A^*\) have equal trace by polar decomposition, hence the factor \(t^2\) contributes \(4k\) to \(H\).
The polynomial inverse of \(B\) forces the other pivot to contribute \(-4k\).
In separate normalized factors each single order is repeated with multiplicity equal to the product of the other sizes.
The upper factor preserves the selected sum and the lower factor preserves the discarded sum, including for their inverses.
The resulting weight of \(4k\) is the derivative at \(u=0\) of \(m^n f((a+u)/m)\), namely \(\rho\).
The three inverse factors each lose at most \(2n\) degrees, so \(l>6n\) suffices.

At each removal the lowest possible negative inverse coefficient maps into the constant kernel, which justifies decreasing the pole bound.
The resulting polynomial \(U\) is unitary on the circle, and its adjoint takes the tail starting at \(6n\) into nonnegative frequencies.
The range projection of multiplication by \(U\) therefore commutes with the section projection.
Since \(U\) has only nonnegative degrees, \(U_l U_l^*\) equals the compressed range projection.
Put \(P=U_l U_l^*\) and let \(Q\) project onto the closure of the range of \(F_l P\).
The triangular inverse of \(F_l\) lies in the logarithmic ring.
On affiliated columns \(F_l^{-1}Q\) takes values in \(P\), so the two diagonal inverses are the compressions of \(F_l^{-1}\) from \(Q,Q^\perp\) to \(P,P^\perp\), respectively.
The first block gives exactly the nonzero singular logarithm of \(X_l\).
The complementary block has trace dimension \(4k\rho\) and norm at most \(D^n\) by circle compression.
Subtracting its logarithm from \(2l\rho\mathcal P(A)\) proves (1), with equality for \(k=0\).
Reversal preserves both quantities.

### Exact circuits

With the initial identity in the stack \(Z\), its Gram matrix \(G\) is bounded below by the identity.
Since \(ZG^{-1}Z^*\) is a projection, appending \(uZ\) increases the trace logarithm of \(G\) by at most \(\log(1+\|u\|^2)\) for one row of trace one.
This gives \(\log 5\) per sum and \(\log 2\) per copied output under the stated trace-preserving circuit convention.
Dense range excludes a zero output and two unitary translates of one stored row by a bounded row relation.
Thus the square output Gram matrix is dominated by the stack Gram matrix before appending outputs.
Scalar regularization and finite logarithm justify the limit in (5).

The scalar circle average follows by the logarithm series inside the disk and factoring out the larger modulus outside it.
At modulus one the imaginary part near each zero gives an integrable logarithmic majorant uniform as the radius increases to one.
The nonnegative mean and uniformly bounded positive part then bound the negative integral uniformly over the spectrum.
Counting zeros with value \(-\infty\) before integration proves almost everywhere injectivity as well as (6), since \(|Y|\) accounts for two copies of the singular law of \(A\).
The evaluated left shear uses \(V(\bar z)^*\), so the full logarithm is zero and the same pivot weights give \(\rho\mathcal P(H(z))\).
Summing over \(z^h=\omega\) and averaging multiplies its circle integral by \(h\).
For \(0\le i<h\) the term of degree \(j\le 2n\) uses the input at \(i-j\ge-2n\).
Each addition of \(h\) to a negative index contributes one factor \(\omega\), exactly the wrap of the specified forward shift even when \(h<2n\).
The extension uses only copies and scalar unitaries, proving (2) with the factor \(4h\).

For \(l>6n\) the loss in (1) is at most \((l-2n)\rho(3\max(0,-\mathcal P(A))+k\log D)\), which gives the uniform bound when \(L_+(A)>0\).
Otherwise faithfulness gives \(\|A\|\le1\), and the integer squared norms on delta vectors for \(A\) and \(A^*\) force a partial signed matching.
Its disjoint pairs allow the same diagonal change of labels on the copied coordinates, leaving the shears unchanged.
For the resulting integer section of rank \(q>0\), the squared product of the nonzero singular values is the sum of squares of the \(q\)-rowed minors.
The zero matrix has logarithm zero by convention, and the empty selection has zero width and \(\rho=0\).

For (3) the two pivot logarithms of \(V(0)^*V(0)\) are \(\alpha,-\alpha\).
Projecting onto the constant column space at each position yields a square triangular matrix whose Gram logarithm is \(l\rho\alpha\), since the selected constant columns are independent.
Projection decreases the Gram matrix and appending all \(N\) rows costs at most \(N\log 2\) in its logarithmic estimate.
For nonzero \(A\), \(\alpha>0\) controls \(l\rho\) and hence the stated loss in both constructions.
For (4) faithfulness on the group ring transfers the circuit identity with signed translations to separate tensor copies of the representation.
Injectivity and finite logarithm give both inverse pivots in the logarithmic ring and a dense square output of logarithm \(2\rho\mathcal P(A')\).
Applying (5) gives the claimed factor four.
Only when \(\mathcal P(A')>0\) does this comparison bound \(\rho\) by a constant times \(s\).

### Source scope

The recorded HS07 author edition, Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 on pp. 3–7, supplies the logarithmic ring and multiplicativity on units.
The stated normalization passes to summed traces by scaling and to equivalent corners by polar partial isometries.
I accepted this input at the cited source unit's scope without reauditing the original paper.
The cited C2372 and C2375 arguments supply the required interfaces without a positive-density assumption on this use of the stack estimate.
I found no missing source input in the argument reviewed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2380_v1.md#statement) | All four inequalities or identities, quantifiers, exact circuit models and loss consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2380_v1.md#argument) | Whole proof from the additive order through the representation comparison, including boundary lengths and degenerate cases. |
| [Finding](#finding) | [C2372](../../claims/Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Polynomial and constant constructions, Laurent factorizations, inverse degrees, slopes, increasing compression and reversal. |
| [Finding](#finding) | [C2375](../../claims/Yin_C_A2375_v1.md#decision-reviewed-signed-additions) | Gram increments for sums and output copies in the stack argument for (8). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and product logarithms with the stated trace and corner adaptations. |
