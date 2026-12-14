---
author: Yin
---

# Independent review of Fourier support and logarithmic loss in the defining equations

## Finding

At 2026-12-14T07:24 UTC I independently reviewed for Yin the entire [C573 v1 candidate](../../claims/Yin_C_A0573_v1.md#decision-initial) dated 2026-12-14T07:20 UTC.
Its unfiltered Git blob hash was `838b673a3378ce891cfd24d9a0babf11a63bea78`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the development dialogue, author defenses or a previous finding on this candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the supporting project reviews and a format example.

The proof establishes (2)–(6), the volume variant and the stated determinant and label consequences.
The estimates are uniform as the input trace tends to zero.
For varying torsion-free evaluations the passage to one divergent matrix uses failure of complex strong Atiyah in that class.
An exact single-valued scalar graph with two distinct labels on nonzero projections supplies this hypothesis.
The argument does not construct an implementation with unbounded lower bounds or settle A0006.

### The two threshold estimates

Since \((Yp)^*Yp=p\), the trace norm of \(Yp\) is \(c\).
A contraction on \(a\) input coordinates has squared \(L^2\) norm at most \(a\) for the sum trace, giving exactly the factor \(\sqrt a\) in the Fourier pairing.
In the normalized polynomial of C56 the frequencies are differences of two indices between \(0\) and \(j-1\).
Pairing opposite frequencies gives degree at most \(j-1\) in \(s\), and \(|1-e^{i\phi}|^2=4s\) gives the bound \(1/(j^2s)\).
The polynomial equals one at zero, even for an arbitrary kernel.
Compressing the remaining low and high spectral pieces to a block preserves the upper bounds on rank and norm, respectively.
The first piece costs at most its rank by trace duality with the contraction \(Yp\), and the second costs at most its norm times \(c\).

The support inverse gives \(D_zD_z^\dagger=I-E\).
Thus at input zero one can solve for the auxiliary column exactly when \(ED_y y=0\).
Minimality implies \(Y^*(I-s(A))=0\), and (1) gives \(AY=-D_y^*ED_xP\).
The restriction of \(H^*\) to the range of \(E\) retains its entire kernel.
Every nonzero vector in the upper spectral space above \(t\) has strictly larger norm ratio than \(t\), excluding an intersection with the restricted lower space through \(t\).
Subtracting the common nullity and using polar decomposition for \(D_y^*E\) gives (7), including an atom at \(t\).
For \(e=YpY^*\le s(A)\), the trace of \(e\) against the lower positive spectral projection of \(A\) is at most \(b_H(t)\).
This proves (8) without requiring \(e\) to commute with \(A\).
For \(c>0\), vanishing of \(\operatorname{tr}(Ae)\) would give \(A^{1/2}e=0\), contradicting \(e\le s(A)\).
The matrix \(-D_y^*ED_x\) has entries in the von Neumann algebra of the marked subgroup by spectral calculus.
The positive pairing therefore detects a nonzero Fourier coefficient of \(Yp\) on that subgroup even for a marking that does not generate \(J\).

For \(B=D_z^*\) the two multipliers \(D_y^*,D_x\) cost at most \(K^2\) together.
At \(j=\lceil 2K^2/(t\delta)\rceil\) the high part costs at most \(K^4c/(j^2\delta^2)\le t^2c/4\).
The low part costs at most \(K^2 b_{D_z}(\delta)\) since adjoints have equal positive counts.
The radius including the multipliers is at most \(2wj\le 2w(2K^2+1)/(t\delta)\).
Division by \(t^2\) now gives (2).

For (9) the first block column of \(Q\) solves the original equations after dividing the other two blocks by \(\sigma,\lambda\).
The scaling increases the row Gram matrix and leaves its support fixed, so the same dimension comparison gives \(b_{D'}(t)\le b_D(t)\).
The new lift of (1) has no component in \(\ker D_z\).
The initial support \(q\) of its low part on \(p\) lies under \(p\) and has trace at most the trace of the low spectral projection by polar decomposition.
On \(p-q\) the remaining inverse has norm at most \(1/t\), giving \(2K/t\) for the lift.
The resulting column \(V\) is bounded and satisfies \(QV=V\), so \(VV^*\le\|V\|^2 Q\) proves (10).
With no auxiliary columns the same argument has \(E=I\), \(q=0\) and zero auxiliary loss.

Equation (1) gives \(CP=P\).
At \(M_0=1\), positivity and zero compression of \(I-C^*C\) imply \(C^*CP=P\), hence \(C^*P=P\).
The denominator of (10) is three and this proves (11).
At \(M_0>1\) both squared contributions beyond one in that denominator are \(1/(64M_0^2)\).
If \(b_{D_z}(t)\ge c/(32M_0^2)\), (3) already holds.
Otherwise (10) gives \(\|(I-Q_{xx})p\|_2^2\le c/(16M_0^2)\) since \(0\le I-Q_{xx}\le I\).
The trace error before multiplication by \(\sigma\) in (12) is therefore at most \(c/4\).

The largest inverse scale times \(K\) is at most \(L_0=16K^2M_0/t\).
Since \(j-1<4L_0/(t\sqrt{\sigma})\), the radius \(2w(j-1)\) is bounded by \(128wK^2M_0\sqrt{8M_0}/t^2\) for either choice.
The high spectral error is at most \(\sigma c/16\) and the low one at most \(b_D(t)\).
The remaining coefficients are \(1/3-1/16=13/48\ge1/4\) and \(11/(128M_0)\ge1/(32M_0^2)\).
The auxiliary term in (11) has coefficient \(1/3\), which can be enlarged to one on the left of (3).
Both estimates also hold for \(c=0\).

### Integration and height

Orthogonality and \(\sum_i\theta_i\le a\) give convergence of the selected projections in \(L^2\) to their sum.
Each coefficient on the ball vanishes termwise and is continuous in this norm.
Thus no disjointness is needed in (13) or (14).
In (13) an index with \(d_i>A_2\) contributes on \(t>\sqrt{A_2/d_i}\), and all smaller distances including zero give zero integral.
In (14) the radius dominates \(A_1/(t\delta)\) since \(\log(1/t)\le1/t^2\).
For \(d_i>0\) the contributing interval is nonempty exactly when \(\log(d_i/A_1)>K^2+1\).
Its logarithmic length is half the first weight in (4).
The factor \(3/4\) therefore gives \(3/8\), while \(s=K^2/t^2\) transforms the auxiliary integral into \(\tfrac12\int_{K^2}^\infty b_{D_z}(e^{-s})\,ds\).
All exchanges concern nonnegative terms and permit infinite loss.

Disjoint supports allow at most \(|\mathcal B(R)|\) short addresses.
Removing that many largest masses minimizes the remaining trace, giving the substitutions \(\log i/\log(2r+1)\) and \(\max(0,(i/C_v)^{1/s}-1)\) under the two volume bounds.
For the first substitution the respective weights differ by bounded amounts from the triple and double iterates of \(\ell\).
For the second they differ by bounded amounts from \(\ell(\ell(i))\) and \(s^{-1}\ell(i)\).
The total additive errors are uniformly bounded by summability of the traces.

For \(c>0\) a nonzero Fourier coefficient makes the height positive and trace duality bounds it by \(c\).
Counting \(ab\) entries gives (15) with \(C_1\ge\max(1,a\sqrt b,\tfrac12\log(2r+1))\).
At \(t^2=2C_1 A_2/\log N\) the error in (3) is at most \(C_1c/\sqrt N\).
Monotonicity then gives a lower bound \(\kappa c/2\) up to one for sufficiently large \(N\).
In (2) the interval \(2(K^2+1)/\log\log N\le t^2\le1\) gives \(A_1/(t\delta)\le A_1\sqrt{\log N}\) and \(K^2/t^2\le\tfrac12\log\log N\).
The error divided by \(c\) tends uniformly to zero there, so \(c/2\) remains throughout the interval.
The two logarithmic lengths give (6), for instance with \(u'_1=1/8\) and \(u'_2=\kappa/8\) after increasing the thresholds independently of \(c\).

### Determinants and applications

Direct sums add the losses and zero padding leaves positive counts unchanged.
Thus at a fixed integral evaluation divergence forces the omitted-zero determinant of the padded matrix to vanish in that group, since boundedness controls the positive logarithm.
For rational data clearing one common denominator first preserves both kernel hypotheses and (1).
For varying evaluations the right cosets give the same spectral law over the finitely generated marked subgroups.
For a fixed padded template of size \(k\) and interval scale \(c_0\), C448 (7) loses at most \((k/2)\log c_0\) because the weights sum to \(1/2\).
Taking losses at least \(4^j\) gives a divergent weighted sum with weights \(2^{-j-2}\).
C461 allows the order-two projection when torsion is permitted.
In the torsion-free case C448 requires failure of complex strong Atiyah.
For a divergent matrix with \(m\) inputs and nullity \(d\), C461 uses a supplement of nullity \(m-d\).
The \(m\) added rows then remove the full nullity and cost at most \(m\) dimensions on each lower spectral space.
The resulting Gram matrix is injective and its positive counts dominate the original ones for \(0<t\le1\).
This can change the group, and no word problem degree follows from these choices.

The coefficient bound for each \(Yp_i\) is its trace norm \(\theta_i\).
Disjoint supports and equal traces give \(N\ge n\), including when \(c_n\) shrinks.
For the exact scalar test, the image of the input coordinate on the indicated affiliated kernel is generated by its left support.
The kernel of that coordinate within the solution space consists precisely of the auxiliary kernel, giving the stated difference of nullities.
Right multiplication in (1) gives the solution on each address.
The first nonzero address lies in the image, whereas single-valuedness excludes the second since \(g_i^{-1}g_j\) has only infinite translation orbits.
Faithfulness gives dimension strictly between zero and one, so one nullity is nonintegral.
Disjoint supports preclude equal labels by the positive coefficient at each label.

In C482 the last flip commutes with \(z\) and all preceding \(Z_j\).
The controlled permutation in C570 v2 therefore commutes with \(Q\), and \((QU)^*QU=Q\).
The choices from the \(l\) sign factors give \(4^l\) distinct terms, doubled separately by \(z\) and by the last flip outside the abelian subgroup.
Thus \(\tau(Q)=1/4\), \(h(QU)=2^{-l-2}\) and \(N=2^l\), giving the asserted order for \(n=2^{2l+1}\).
The two extra group elements defining the compressions can be marked uniformly.
The graph construction of C516 for a fixed expression for \(QU\) then has \(Y=QU\) and \(C=Q\).
For compressed lists the distinct data cosets separate the supports and each label commutes with the address projections, preserving the orthogonal ranges.
On finite groups the product of positive Gram eigenvalues is the absolute value of the first nonzero characteristic coefficient in increasing degree, including the empty product.
Division of its logarithm by twice the group order gives the nonnegative sum of singular logarithms in the group trace.
The fixed norm and input size bound the positive part, giving both claimed upper bounds for \(c_n\).

I found no unresolved source or attribution issue for these uses.
I checked the scalar height directly in the published article of Ioana, Popa and Vaes.
Cyclicity identifies the two orders of the trace pairing and square summability identifies the maximum with the supremum.
I reused the project inspections below for the other source inputs, without a new audit of the original theorems.
This review covers the fixed deduction and its interfaces only, with no novelty finding or completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0573_v1.md#decision-initial) | The open decision dated 2026-12-14T07:20 UTC with its full selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0573_v1.md#statement) | Both hypotheses, all thresholds and uniformities, weighted sums, height, shrinking traces and determinant implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0573_v1.md#argument) | Whole proof of (1)–(15), the volume variant and transfer for integral and rational data. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_A0573_v1.md#applications-to-labels) | Distinct active scalar labels, exact graphs, controlled flip, compressed lists and finite groups. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Affiliated graph, support inverses and restriction preserving the whole kernel as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Interval comparison (1), integrated bound (7), weight and scale as in [R390](Yin_R_A0390_v1.md#injective-determinants). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Order-two choice and exact matching of nullity for the injective Gram matrix as in [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Binary address group, projections, diagonal labels and permutation layer as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C56](../../claims/Yin_C_A0056_v1.md#decision-nonclosed-spectral-mass) | Only the normalized polynomial identity, degree and pointwise bounds, also checked in [R92](Yin_R_A0092_v1.md#whole-argument-finding). |
| [Finding](#finding) | [C570 v2 candidate](../../claims/Yin_C_A0570_v2.md#decision-active-addresses) | Minimal output, the two nonzero addresses in (14) and the controlled flip at the selected version. |
| [Finding](#finding) | [C570 v2 assessment](../../claims/Yin_C_A0570_v2.md#decision-reviewed-active-labels) | The same three uses with the revised scalar hypothesis checked in [R515 v2](Yin_R_A0515_v2.md#finding). |
| [Finding](#finding) | [IPV13](../../literature/pdf/IPV13.pdf#page=10) | Published p. 240, (3.1), scalar height convention only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Sum trace, omitted zero, both group classes and limits of these conditional consequences. |
