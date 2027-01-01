---
author: Yin
---

# Periodic automorphisms and the scaled Gram identity

## Finding

On 2027-01-01T19:46 UTC an isolated agent for Yin independently checked the full statement and argument of C2948 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs and the task contract without earlier findings, development discussion or author defenses.
The review covers the new deductions and the applicability of the cited results, taking those results as inputs.

**Mathematical conclusion.**
The argument establishes (4) and all the stated product exclusions under their respective hypotheses.
The stabilizer criterion supplies the point condition C2947 (2) only.
Torsion-freeness of \(D\) remains a separate hypothesis.
The ambient quotient \(\Gamma\) need not be torsion-free.
The estimate \(o(1/t)\) does not imply integrability, so this finding resolves neither torsion-free lower-bound question of A0006 v2.

### Periods and stabilizers

The composition in (1) lies above the diagonal at zero and below it just to the left of one by its derivative there.
At an interior fixed point the two geometric sums multiply to one.
The alphabet generates both factors since varying \(i\) gives a generator by \(s_{ij}s_{i+1,j}^{-1}\), or varying \(j\) gives one by \(s_{ij}^{-1}s_{i,j+1}\), and at least one variation exists.
The other generator follows using the block with both indices one.
The abelianization is finite.
All reductions and weights refer to \(C_p*C_q\) itself, so smaller periods in the action introduce no extra cancellation in this calculation.

For a finitely generated subgroup \(J_0\) of infinite index containing the point stabilizer, reduction of generator loops deletes vertices, confining reduced loops to a finite set of right cosets.
Every vertex in that set admits an exit by inverse blocks since otherwise a finite nonempty invariant set would contradict transitivity on infinitely many cosets.
Finiteness and positive block probabilities thus give a common exponential bound \(A\theta^m\) with \(\theta<1\) for survival at block ends.
At the first different block of two words, the middle product is \(b^j a^{i-i'}b^{-j'}\).
It retains the middle syllable when \(i\ne i'\), and otherwise reduces to a nonidentity \(b\)-syllable.
Thus an extra whole block beyond the last \(m\) protects that inverse suffix from cancellation, including when the other word ends at the common prefix.
For \(r\ge mC\), summing over the translated prefix bands in C2947 (5) bounds the number discarded by \(e^{r+C}MA\theta^m\), with \(M\) from that estimate.
Taking \(m\) fixed for the desired fraction leaves bounded multiplicity because any other word with the same image has cost at most \((m+1)C\) after the shared prefix.
Bounded \(r\) causes no loss of uniformity.

### Restriction and propagation

In (7), the translated successor \(ws_1^{-1}X=w'X\) uses the rightmost inverse letter of \(w\).
Compression to right cosets and Cauchy–Schwarz give successive square roots with total exponent of \(e^d\) at most \(2\).
A support minimum survives every continuation since distinct cosets stay distinct under each automorphism.
The inverse letters generate the entire group as a monoid, so the surviving support lies in \(D\).
Returning to the identity retains precisely the restriction \(P\), since every intermediate intersection contains \(D\).
Projection comparison then replaces \(t\) by \(\alpha t-2d\) with fixed \(\alpha>0\), preserving the little-oh estimate.
The restricted action is by automorphisms of \(G_D\), and compression preserves (3) there.

The two possible ratio pairs have mean one and strictly negative mean logarithm, uniformly away from zero.
For \(z=t\rho(g)>1\) away from the identity, the successor mean of \(f-F_\xi\) exceeds its current value by at least \(A\delta-d>0\) whenever the latter is finite.
Finiteness there forces both successor logarithms to be finite by (3).
At a first exit, \(z\) lies between the smallest ratio and one, where \(f\le0\).
Together with \(F_\xi(1)\ge t\) this rules out a positive maximum on the finite test set.
The lower bound on \(\rho(wh)/\rho(w)\) is uniform for the finite list, so (9) holds simultaneously on the same \(Q\), with \(E_KB=Y_0\).

### The two coefficient hypotheses

Apply C2947 with both its ambient group and its tested subgroup equal to \(D\).
For a fixed cutoff, (9) bounds the error for \(Z_w^*Q\) by \(e^{T-\gamma c_0T/2}\) times the norm of \(Q\).
In the ordinary trace the identity part of \(Z_w\) vanishes under the first hypothesis.
In the conditional trace it has zero seminorm for every retained word under the second, and traciality preserves this under left and right bounded multiplication.
The other products have coset labels \(w(x)u(y)^{-1}\) and seminorm at most \(\sqrt{k}e^{2T}\).
Orthogonality between cosets and C2947 (4) inside the prescribed sets therefore give \(\|ZZ^*\|_2=o(N^{-1/2})\) in the applicable seminorm.
Pairing with \(Q\) yields \(N\mathrm tQ=o(1)\) or \(Np_\chi=o(1)\) respectively, uniformly on good characters in the latter case by the sequence argument.
Empty nonidentity support forces the corresponding trace of \(Q\) to vanish directly.

The central average in C2944 (6) has mass \(k\), and its numerical matrix trace is divided by \(h_0|J|\).
Thus a single rejected eigenvalue costs at least \(1/(h_0|J|)\) in conditional trace, giving the failure bound \(4f_0(T)\) by averaging.
All translates of \(Y_0\) lie over \(L\) by hypothesis.
Integer cutoffs and rational weights allow one common exceptional null set without a measurable choice of weights.

After deletion of at most \(N/4\) words, the \(m\ge N/2\) retained matrices admit the weights of C2944 (12) since their numerical spectra lie in \([e^{-T},1]\).
Flooring the weighted sum leaves its numerical value unchanged there.
The normalized identity parts sum to the identity there and each has numerical norm at most \(2kh_0|J|/m\).
The positive coset bound and bounded multiplicities in C2944 (13)–(14) give the squared error \(O(1/N)\) independently of \(T\).
The range of \(R_1^{1/2}Q\) is closed and has conditional trace \(p_\chi\) by polar decomposition.
The compression estimate on this range gives \(p_\chi/4\le C_1/N\), hence \(tp_\chi\le C_2T\) since \(t=c_0TN\) in the band.
For successive dyadic cutoffs \(T_j\), monotonicity gives \(T_j f_0(T_{j-1})\le4\int_{T_{j-1}/2}^{T_{j-1}}f_0(s)\,ds\).
This verifies the factor \(16\) and the limiting argument, including the passage from integers by monotonicity.
The resulting tail excludes a kernel by faithfulness.

### Products and changes of normalization

Cauchy–Schwarz gives (3) from (5).
Finiteness and polar decomposition give injective factors with the same singular laws as \(X^{1/2}\).
At threshold \(t/2\) the sum of the two strict tails in C1327 (5) equals \(2\mathrm t\mathbf1_{[0,e^{-t})}(X)/k\).
This gives the lower bound \(kd\) for the stated closed cutoff, contradicting (4).

Under (6) the invariant minimum of the orbit hull satisfies \(Y\le |I|Y_0\le c|I|M_0\) and \(M_0\le cY_0\).
Thus the coset bound controls \(X,UU^*,VV^*\) by \(R_0^2\).
Factoring \(X^{1/2}=R_0 W\) gives an injective contraction \(W\) whose adjoint is injective by finiteness, so \(X'=WW^*\) is injective.
Cosetwise dense range and injectivity preserve the support and justify cancellation in all three equations using invariance of \(R_0\).
Bimodularity gives the lower bound \(1/(c^2s_0|I|)\) for \(Y'_0\), sufficient for the first case.
For a finite orbit one can choose the identity to represent \(Y\) in the invariant average.
For the Gram equation, the phase on \(U\) and the common divisor \(\|B\|\) give exactly (5).

For trivial \(K\), compression is an injective numerical matrix.
For central \(K\) take \(A_0=L=K\).
In the torsion-free finite-conjugacy case \(K\) is abelian and the conjugacy classes used to generate \(A_0\) in C2944 have uniformly bounded sizes.
The action on them factors through \(H\), which is finitely generated and therefore admits only finitely many homomorphisms to permutation groups of those degrees.
The common kernel has finite index and fixes \(A_0\).
Restriction to \(G_D\) preserves this property.
The finite-support coefficient has finite negative logarithmic integral by the finite-index reductions and C1746 (2), with no zero atom by injectivity.
For \(p=q=2\) the image of the infinite dihedral group is virtually cyclic, so C2344 applies with normalized trace without any support test.

**Source scope.**
The cited fixed arguments supply the required interfaces.
No further external premise was identified in the new deductions.
This review does not certify the underlying proofs of C2947 or the other fixed inputs, their external sources, or completion of the task.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2948 v1 statement](../../claims/Yin_C_A2948_v1.md#statement) | All hypotheses, tail, product exclusions and specializations. |
| [Finding](#finding) | [C2948 v1 argument](../../claims/Yin_C_A2948_v1.md#argument) | Entire proof and all uses of fixed inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the lower-bound questions only. |
| [Finding](#finding) | [C2947 v1 statement](../../claims/Yin_C_A2947_v1.md#statement) | Alphabet, point condition and uniform product count (1)–(4) on \(D\). |
| [Finding](#finding) | [C2947 v1 argument](../../claims/Yin_C_A2947_v1.md#argument) | Probability sum (5), deletion and scope of the final selection. |
| [Finding](#finding) | [C2943 v1 statement](../../claims/Yin_C_A2943_v1.md#statement) | Quotient support and expectation conventions. |
| [Finding](#finding) | [C2943 v1 argument](../../claims/Yin_C_A2943_v1.md#argument) | Restrictions, coset products, invariant form, (8) and bounded factorization. |
| [Finding](#finding) | [C2944 v1 statement](../../claims/Yin_C_A2944_v1.md#statement) | Coefficient hypotheses with \(G_D\) acting by conjugation. |
| [Finding](#finding) | [C2944 v1 argument](../../claims/Yin_C_A2944_v1.md#argument) | Conditional traces, (8), (11)–(14), integration and finite-support cases. |
| [Finding](#finding) | [C1327 v1 statement](../../claims/Yin_C_A1327_v1.md#statement) | Marginal laws, strict cutoff and normalized trace in (4)–(5). |
| [Finding](#finding) | [C1327 v1 discrepancy](../../claims/Yin_C_A1327_v1.md#a-discrepancy-and-its-size) | Threshold substitution for the product bound. |
| [Finding](#finding) | [C2344 v1 statement](../../claims/Yin_C_A2344_v1.md#statement) | Virtually cyclic obstruction. |
| [Finding](#finding) | [C2344 v1 argument](../../claims/Yin_C_A2344_v1.md#argument) | Reduced syllables and stopping with boundedly many terminal values. |
| [Finding](#finding) | [C2075 v1 restriction](../../claims/Yin_C_A2075_v1.md#restricting-positive-matrices) | Compression on right cosets. |
| [Finding](#finding) | [C399 v4 coset matrices](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Spectral trace multiplier under finite index. |
| [Finding](#finding) | [C399 v4 torsion-free case](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Commutation of elements with finite conjugacy class. |
| [Finding](#finding) | [C1746 v1 statement](../../claims/Yin_C_A1746_v1.md#statement) | Positive spectral tail (2) after reduction to a finitely generated free abelian group. |
