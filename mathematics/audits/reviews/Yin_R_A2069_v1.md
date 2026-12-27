---
author: Yin
---

# Independent review of the height restrictions for signed Gram strings

## Finding

At 2026-12-27T16:08 UTC I found that the [argument of C2100 v1](../../claims/Yin_C_A2100_v1.md#argument) establishes its [entire statement](../../claims/Yin_C_A2100_v1.md#statement) under the hypotheses of the [initial decision](../../claims/Yin_C_A2100_v1.md#decision-initial) dated 2026-12-27T16:05 UTC.
The SHA-256 digest of the inspected file was `b0f8fb159dd0b24b739ad51de78275b9529888934113f0e290c6dcd45a146118`.
The depth sum needs no rank assumption.
The rank lattice gives one active coset reaching infinitely many odd levels, and the additional bound (1e) gives every sufficiently late sign for each active coset.
The existence of the strings and both torsion-free questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) remain open in this argument.

I carried out the review for Yin as an isolated agent with no role in developing or repairing the proof.
I received the fixed proposal and scope without development discussion, an author defense or a prior review verdict on C2100.
I formed my findings from the proposal, the relevant contract and the mathematics used in the proof before checking the selected decisions and review coverage of its four direct dependencies.

### Restriction and the two limits

C2074 supplies fixed \(a,d,L,k\), uniformly bounded supports, injectivity and the two uniform singular mass bounds on every infinite tail.
In C2075 the character on the support group restricts onto both signs on \(H_i\).
The identity coset in the Gram decomposition gives the second inequality of (2), and the sign twist preserves both order constants.
Applying \(E_{L_i}\) to \(P_{i+1}\le\gamma B_{i+1}\) fixes the right side since \(H_{i+1}\le L_i\).
The labels of \(C_i^2\) are even, giving the asserted inclusion for \(L_i\).
In (7) the upper bound follows by applying the two form bounds on \(E_{H_i}C_i^2\) to \(A_i'v\) and \(A_iv\), respectively.
The opposite bound costs at most the number of occupied cosets of \(C_i\) by C2075 (2).
The retained coefficients are identical for \(H_i\) and \(L_i\), so taking operator square roots gives uniform comparison of \(Z_i,C_i,P_{i+1}\).

For rows, the adjoint identification turns multiplication by \(B_i\) into the same positive injective operator on columns.
The image from \(\mathcal E_{n-b_i}\) lies after closure in \(\mathcal E_n\cap M_n(\mathcal R_i)\) and retains its dimension, bounding the loss by \(2kb_i\).
The two product orders give \(\|C_i v\|\le L\min(\|A_i v\|,\|A_i'v\|)\).
Conversely applying the two row bounds to \(A_i'v,A_iv\) and adding proves (4).
Thus membership in \(\mathcal J_i\) is exactly domination by a multiple of \(C_i^2\).

Restriction to \(h^{-1}(d_i\mathbb Z)\) removes all cross terms between different residues.
On one residue the product of the two signs at indices \(m,m'\) is \((-1)^{m'-m}\), precisely the twist on the Gram coefficient.
This bijection respects the height intervals and left \(N\)-dimensions.
For a vector in both closed spans at \(m\), approximate separately from \(\mathcal R_i'\) for multiplication by \(F\) and from \(\mathcal R_i\) for multiplication by \(F'\).
The two limits belong to \(M_{m+b}(\mathcal J_i)\) and add to the vector.
The codimension inequality at fixed \(n\), followed first by \(m\to\infty\), gives \(w_{i+1}\le w(\mathcal J_i)\le2w_i\).
The drops of \(2^{-i}w_i\) equal \(2^{-i-1}\Delta_i\), and \(2d_i\mid d_{i+1}\) since each later sign factors through the corresponding nonzero height image.
This proves summability in (5).

For (6), the \(d_i\) translates have distinct residues.
Each translate preserves trace under the induced conjugation on \(N\), and the two bounds on the shifted interval give equal limiting losses.
Their orthogonal sum \(S\) lies in \(\mathcal E_n\cap M_m(\mathcal R_{i+1})\) for sufficiently large \(n,m\).
Projecting this inclusion off \(M_m(\mathcal J_i)\) bounds the loss of \(S\) by the difference of the two losses of \(\mathcal E_n\) because the two spanning spaces are nested.
The limits in the stated order therefore give
\[
 d_i\lim_m d_N(V_Y,M_m(\mathcal J_i))
 \le w(\mathcal J_i)-w_{i+1}\le\Delta_i .
\]
This does not require intersections to commute with closure of an increasing union.

### The deleted projections

Using (7) in the row test and restricting the Gram to \(L_i\) splits \(\mathcal J_i\) by left cosets, including inside the height intervals.
For the map followed by projection off the span, the inputs on \(nN_i\) have outputs on \(nL_i\).
These output cosets are distinct for distinct input cosets since \(N\cap L_i=N_i\).
The diagonal at the identity of the initial support projection thus computes both the full \(N\)-rank and the \(N_i\)-rank on the identity component.

There are only finitely many height coordinates in the interval over \(N_i\).
The trace of the part of \(\widetilde M_m\) lost by taking a finite list and then a positive spectral cutoff can therefore be made arbitrarily small.
For the resulting \(e\), the rank of \((I-e)T_Y\) increases by at most that loss.
On its kernel the indicated inverse through \(T_Z\) is bounded by \(\eta^{-1/2}\) by polar decomposition.
The maps commute with left translations, so their values on \(\delta_e\) give the right convolution coefficients.
Equivalently, on each basis vector these maps convolve on the right, and their products with bounded left convolutions agree in either order by the absolutely convergent coefficient pairing of two square summable rows.
This identifies the right multipliers in the commutant and gives the order \(\pi Y=\sum_s a_s Z_s\) in (8).
Each row of \(Y_x\) meets the test by the sum of its coset Grams and \(D_i^2\le d^2I\).
The meet of the \(k\) projections costs at most the sum of their complementary traces, giving (9) by (4).

### Small spaces and doubling

The comparisons in (7) shift the logarithmic threshold for \(|A_{i+1}|\) to \(t/2+O(1)\).
The low and strict upper spectral spaces at the compared thresholds have zero intersection, which suffices for the trace inequalities even at atoms.
If \(\dim_{L_i}V_i(t)<c_1/t\) for all sufficiently large \(t\), telescoping down to the zero kernel at \(t,(3/2)t,\ldots\) would give at most \(3c_1/t\) for the full tail.
Thus \(3c_1<c\) works uniformly.

For zero-extended \(v\), the compression of \(C_i^2\) gives the norm equality in (11).
The lower window endpoint and (7) give \(\|Y^{(i)}v\|\gtrsim e^{-3t/4}\|v\|\).
Consequently \(\|C_iv\|/\|y\|\lesssim e^{-t/4}\) for nonzero \(v\).
Using \(A_{i+1}^*y=C_iv\) in the adjoint product of \(C_{i+1}\) gives exponent \(1/8\) for \(A_{i+2}\).
Successive square roots give exactly \(\beta_r\) in (12), with a common constant.
In (13) each of at most \(s_0\) coordinates costs \(k\) times the trace in (9).

If \(\delta>0\), the lower norm bound makes the image of \(E\) closed of dimension \(\delta\).
On it the complements of the large spectral subspaces of the compressed double coset projections have zero common intersection, since on such an intersection the sum would be at most half its lower bound.
This gives a subspace of dimension at least \(\delta/s_0\) on which the projected norm for one double coset is at least \(e^{-\sigma_r t}/\sqrt{2s_0}\) times the original norm.
The projection commutes with \(B_{i+r}\) and \(Q\).
Comparison on both sides costs at most \(\gamma\) on the \(A_{i+r}\)-norm, and \(\beta_r-\sigma_r=\sigma_r\), \(1/4-\sigma_r\ge1/8\), giving (14).

On \(L_i\cap x^{-1}H_{i+r}x\), compatibility kills the kernel of the height in the conjugated homomorphism.
The ratio on a generator of the height image gives (15), with zero allowed also for trivial image.
The resulting phase changes by the required left sign and a scalar right character, so the conjugate projections still commute with right \(L_i\)-translations and have unchanged diagonal traces.
On each occupied coset the phase is constant under the transported \(N_i\)-translations, giving commutation with \(Q\).
The two identities for \(w\) give
\[
 (1-\gamma\alpha_m)(\|u\|+\|u'\|)\le L\|w\|.
\]
For \(\gamma\alpha_m\le 1/2\) the sum is therefore direct and closed, and the two product orders and \(aP_{l+1}\le C_l\) give the stated iteration.
At \(p=\lfloor\log_2(t/R_r)\rfloor\) the accumulated error in the \(Q\)-estimate is polynomial in \(t\) times \(O_i(e^{-t/8})\).
Thus \(Q\) is injective there and \(t\delta\le 2s_0R_r\dim_{L_i}Q\).
For \(\delta=0\) the bound already holds.
Taking the nonpositive space gives (1b) with the claimed summable constants.

### Active cosets and the depth sum

On the retained space at the times in (10), the compatible contribution is strictly less in modulus than half the total by \(\langle y,D_i^{-1}y\rangle\ge\|y\|^2/d\).
The complementary spectral spaces for the at most \(s_0\) remaining tests have zero common intersection.
One positive space thus has dimension at least \(c_1/(2s_0t)\), and a fixed coset recurs on an unbounded sequence.
Injectivity forces both blocks there to be nonzero.
The conjugation test and the pairing are invariant under a change of representative.
Since the coset is outside \(H\), its nonzero \(W_x\) permits the specific representative in \(\operatorname{supp}T_{i+1}\) required by (1).
Normality of \(N\) under all late labels would contradict this, and the argument uses only the tail starting at any chosen \(H_j\).
The example with \(szs^{-1}=z^2\) prevents a height extension, while the word \(s^izs^{-i}\) gives exactly the stated displacement bound.

The common constant in (14) permits \(R_r=R2^r\) since \(\sigma_rR_r=R/4\).
At a fixed \(i\) with finite \(m_i\), any error \(\eta>0\) in (9) is allowed before choosing large \(t\).
If \(2s_0^2R2^{m_i}k^2(\Delta_i/d_i+\eta)<c_1/2\), the preceding selection gives an incompatible active coset at this very depth.
Letting \(\eta\) decrease to zero therefore gives \(2^{-m_i}\lesssim\Delta_i/d_i\), including the infinite case by convention.

### The two additional hypotheses

At fixed \(i\), translating residues shifts both ends of each interval by a bounded amount, so the double limit per residue equals \(w_i/d_i\).
Within a finite interval, each closed span and its closed sum with a coordinate space has dimension the bounded supremum of finite rational ranks over \(N\).
The rank lattice contains these suprema, their differences and the finite limits.
As \(d_{i+1}/d_i\) is integral, \(\Delta_i/d_i\) belongs to this same lattice and vanishes eventually by (5).

The refining partition of finitely many occupied cosets stabilizes.
On a part with eventually trivial restrictions, the sign on the overlap factors through a subgroup of \(\mathbb Z\) and extends to a circle character of \(\mathbb Z\) by taking a root.
The phase is well defined by the equality of representatives in (15) and still commutes with \(Q\).
At each new level the smaller double coset contains all occupied coordinates of the part, and taking sums and multiplying by phases introduces no new coordinates.
Thus the doubling estimate applies to those parts collectively.
With \(\Delta_i=0\) an arbitrarily small projection error at this fixed depth leaves an active coset outside them, proving (1d).
Its infinitely many odd levels detect nonzero height at every prescribed earlier depth.

For (1f), the same lattice makes the loss for a given row zero at a finite interval and the spanning dimension maximal already for a finite list.
Using right coset coordinates, right multiplication on rows is carried by adjunction to left multiplication by a rational matrix over \(N_i\).
Subgroup inclusion preserves ranks and spectral laws.
The list is fixed before \(t\) varies.
The omitted positive spectrum of \(T_ZT_Z^*\) below \(e^{-t/8}\) costs \(O_i(1/t)\) by (1e) for singular values through \(e^{-t/16}\), and the inverse costs at most \(e^{t/16}\).
This gives (16) and bounds the retained row norm relative to \(\|y\|\) by \(O_i(e^{-3t/16})\).

For any active coset, (1a) gives \(\|Y_xv\|\ge a\|y\|/(2s_0d)\).
The global \(q_t\) preserves the coset and its complement, so \(\|q_ty\|\ge\|Y_xv\|-\|\pi_x(t)Y_xv\|\) gives a positive lower bound relative to \(\|y\|\) on \(U_t\).
By (2) and (11) the norm ratio off \(r_t\) is \(O(e^{-t/16})\), so \(q_tr_t\) retains a positive lower bound there.
The trace of the compression of \(r_tq_tr_t\) to the occupied coordinates dominates a positive constant times \(\dim_{L_i} U_t\).
Each diagonal block has trace \(\mathrm t(r_tq_t)\) by right translation and traciality.
The Fourier supports intersect in \(J_*\), so (17) and \(\|q_t\|_2^2=O_i(1/t)\) give \(\|E_{J_*}r_t\|_2^2\gtrsim_i1/t\).

At each fixed \(l\) the propagation estimate gives \(\|(I-X_l)r_t\|_2=o_l(t^{-1/2})\) because \(\mathrm t(r_t)=O_i(1/t)\).
The uniform coefficient sum supplies a lower bound independent of \(l\) for the scaled square mass of one \(g^{-1}J_*\).
On the common diagonal subsequence each finite maximum preserves that bound.
Distinct selected cosets are disjoint, hence only finitely many occur.
Inverting gives \(J_*g\) with representatives in \(H_{i+2}\).
After the last finite occurrences each selected coset recurs, and \(g_lg_{l'}^{-1}\in J_*\cap H_l\) is odd since \(l'>l\).
This gives all sufficiently late signs, with the threshold allowed to depend on \(i,x\).
If (1e) fails, the decreasing positive singular tail of one fixed rational matrix cannot be integrable, since integration on \([t/2,t]\) would force \(o(1/t)\).
Clearing denominators and squaring preserve divergence on positive singular values, with zero still omitted.

### Source coverage

I found no unresolved source or applicability issue at these uses.
I checked the four selected arguments against the independent findings below at the indicated scopes.
The end loss in C2094 (12) is a comparison for the height action, since every retained odd label has height of magnitude at least \(d_l\gtrsim2^l\).
The proof here calculates its own row losses and verifies the Fourier argument for \(r_t\) directly.
I used the existing coverage of the underlying results without a new audit of the earlier constructions or original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2100_v1.md#decision-initial) | Fixed proposal of 2026-12-27T16:05 UTC and all four declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2100_v1.md#statement) | All assumptions, quantifiers and conclusions (1)–(1f), normality, change of starting subgroup, displacement example and omitted-zero consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2100_v1.md#argument) | Whole proof (2)–(17), both limits, row projections, transfer, doubling, selection, summability, rank lattice and Fourier extraction. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed infinite Gram string, fixed data, injectivity and uniform upper and lower bounds on logarithmic tails. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Descent, surjective signs, coset Gram formula, both order bounds, restricted square estimate and spectral mass of the restricted forms. |
| [Finding](#finding) | [C2094](../../claims/Yin_C_A2094_v1.md#decision-reviewed-measurable-cuts) | Dimension convention and direct sum estimate used in doubling, with (12) for comparison only. |
| [Finding](#finding) | [C2076](../../claims/Yin_C_A2076_v1.md#decision-reviewed-conjugate-intersections) | Argument at (8) from concentrated Fourier mass to recurring cosets and every late sign, checked here for the new projections. |
| [Finding](#finding) | [R2041](Yin_R_A2041_v1.md#finding) | Independent coverage of the infinite limit, injectivity and uniform spectral estimates of C2074. |
| [Finding](#finding) | [R2042](Yin_R_A2042_v1.md#finding) | Independent coverage of C2075 on the subgroup chain, restriction estimates and uniform spectral bounds. |
| [Finding](#finding) | [R2062](Yin_R_A2062_v1.md#finding) | Independent coverage of the trace and direct sum calculations and the comparison in C2094 (12). |
| [Finding](#finding) | [R2043](Yin_R_A2043_v1.md#finding) | Independent coverage of the diagonal selection and coset orientation in C2076. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted-zero convention and limits of the conditional result. |
