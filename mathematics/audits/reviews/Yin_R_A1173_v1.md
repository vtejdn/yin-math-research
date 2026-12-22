---
author: Yin
---
# Independent review of prescribed logarithmic depths in sparse invertible pencils

## Finding

At 2026-12-22T04:13 UTC I found that the [argument of C1222 v1](../../claims/Yin_C_A1222_v1.md#argument) establishes its [full statement](../../claims/Yin_C_A1222_v1.md#statement) at Git blob `892f6d1bcdbf52e786fe0b6c56348188b254b420`.
Each of the two groups works for all the functions and all sufficiently large real scales, with any fixed finite generating list.
The finite presentation and the decidable word problem are separate choices.
The unbounded losses involve growing matrices and leave individual determinant class on torsion-free groups undecided.
This finding makes no Task completion judgment.

I reviewed the proposal for Yin as a separate agent with no role in its development or repair.
I received the fixed input, scope and instructions without proposer dialogue, defenses or prior verdicts.
I formed my findings from the statement, argument and necessary mathematics before consulting the assessment and the earlier reviews of the inputs.

### Arithmetic and the invertible output

I checked C1108 (2), (7)–(13) and the final repetitions against [R1065](Yin_R_A1065_v1.md#finding), using that finding also for the circuit costs and central extension.
The construction covers every sufficiently large multiple of \(2000\) in the exponent.
The copies have one central letter and the same binomial coefficients, though the edge labels can vary.
Thus \(-(\zeta-1)D/Q\) gives (5) with \(\min |C_{ii}|\ge1\) and \(\log\|C\|\le N\log2=O(P^{1-\alpha})\).
The prime count gives \(\ell\asymp P\).
For the main pivots the logarithmic cost divided by \(n\) is \(O(P^{1+20\alpha-10^{-6}})\).
The extra positions contribute \(O(P^{10}/s^{21})\) per outer coordinate in C1108 notation, and the common multiplier contributes \(O(P^{0.1}\log P)\).
Each fits (6), including after doubling the pivots.
The signed circuit uses [at most two translates per gate](../../claims/Yin_C_A0482_v1.md#statement), including after sharing the outer inputs and summing the translated outputs with \(O(n)\) extra gates.

Each inverse diagonal label cancels on the left because it commutes with the central letter in its own copy.
The multiplier on the Schur complement is \(D_0\) since the pivot inverse removes one factor.
The two letters central in their respective factors generate a free group of rank two by free product reduction.
In the adjacency form the root costs \(4/\sqrt3\) and every other vertex costs \(\sqrt3+3/\sqrt3\).
Hence both the sum of differences in (7) and its adjoint have real part at least \(2-\sqrt3\).
The lower bounds give closed and dense range, and the upper norm bound is four.
All singular values of \(H\) therefore lie between \((2-\sqrt3)/Q\) and \(4D_0\|C\|/Q\), giving both estimates in (8) with summed trace \(n\).

### Serial composition and the sparse matrices

After eliminating \(y_i\), the next equation reads \(Hx_{i-1}-x_i=0\) when \(i<r\).
The last row consequently gives \(H^r x_0\), including at \(r=1\).
Permutations, the pivots \(-I\) and unit shears have logarithm zero.
The normalized product and corner formulas of FK52 and HS07 give (9) after multiplication by the ambient size, since each diagonal block then carries its own summed trace.
All inverses here are bounded for each finite construction.

Solving the auxiliary rows gives a bounded right-module graph with the identity on the original input coordinate.
Projection back is an isomorphism there, so polar decomposition preserves dimension \(n\).
The norm of the graph input dominates that of \(x_0\), while the output has only the last component.
The graph projects injectively into the spectral space up to the claimed threshold since the strict reverse inequality holds on its orthogonal complement.
This also checks the closed endpoint even in the presence of an atom.
Each circuit or word expansion preserves this argument by retaining the inputs and making the defining rows zero.
The binary trees cost at most a constant times the number of uses, bounded by twice the gate count plus the number of outputs.
Distinct leaves handle two uses of the same term without doubling a scalar entry.

In [C560 at \(t=2\)](Yin_R_A0505_v1.md#positive-spectral-mass-and-the-error) the kernel of \(S\) has summed trace one, so the small subspace contributes its full mass after squaring the threshold.
On the other summand invertibility near parameter zero follows from invertibility of \(A_r\), and (5) there bounds the operator below away from zero.
The logarithmic error is \(O(k_r\log(2k_r))\), absorbed in (10) since \(n\) is polynomial in \(P\).
In C560 (4) each row and column has bounded absolute coefficient sum through each fixed product, using the corresponding bounds for \(A_r,A_r^*\) and the fixed \(2\times2\) factors.
Hence \(O(k_r)\) terms suffice even after expansion of integral coefficients.

### A single group for all the scales

The uniform word algorithm in [C1114](Yin_R_A1068_v1.md#the-finite-inputs) applies directly to the triangle presentations of C1108.
Its finite grid test in the quotient and the unique central exponent suffice without the weaker searched estimates later in that section.
For the fixed lift of the \((2,3,7)\) triangle group, the faithful quotient matrices and their inverses have entries in a finite extension of a rational function field in finitely many variables.
The finitely many coordinates and multiplication constants in a fixed basis suffice for exact equality tests.
When the projected word is trivial the enumeration of a central power terminates and the exponent is unique.
The free product and direct product tests thus work on every finite input.

The labels required at scale \(P\) come from the circuit and outer diagonal, independently of \(r\).
The geometric spacing and the polynomial count at each scale keep their cumulative indices polynomial in \(P\).
Including a further generator at every stage exhausts the original marking effectively.
In [C774's code](Yin_R_A0726_v1.md#the-two-counts) every reduced word uses only finitely many indices, so the same free reduction works on the countable list.
Successive distinct conjugators leave a nonempty reduced word between the \(c\)-powers.
The accumulated prefixes recover exactly the indices, including the empty prefix, and the final prefix must be trivial.
Comparing the recovered lift in the base also tests words with trivial free projection.
Both lists therefore admit membership and rewriting, and every pinch removes two stable letters.
The HNN normal form embeds the base and the tree action puts torsion in a conjugate of the base.
The relation for \(g_i\) gives a balanced word of length \(O(1+\log i)\) and permits recursive substitution for the original generators.

I checked the embeddings and word tests in C561 against [R506](Yin_R_A0506_v1.md#finding).
The projected free lists remain injective and allow recovery of the original edge word for the equality test.
The conjugate matrices for \(j,j^2\) have nested centralizers of equal dimension over every field, killing both commutators and then both generators by the third and fourth relations.
Finite subgroups conjugate into the input.
Applying this construction directly preserves decidability, while passing through Chiodo's universal torsion-free group gives the fixed finitely presented \(V_*\).
In either case substitution of four fixed words in the chosen marking preserves zero exponent vectors, and right cosets preserve the regular laws.

I checked the [sparse construction of C781](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) directly at the current v1 and compared it with [R732](Yin_R_A0732_v1.md#sparsity-and-the-determinant).
Every positive step puts its letter on a fresh source copy and every negative step on a fresh output.
Thus the letter positions form a matching even across adjacent opposite steps.
Each variable has at most one defining row and two subsequent uses.
The commuting auxiliary determinant has one positive variable factor per inverse step and otherwise only signs.
The remaining matrix is the identity by balance and augmentation.
Over the group the auxiliary pivots are signed unitaries, giving the same determinant logarithm and bounded invertibility.
Each term costs \(O(\log P)\) positions, proving (11).

### Full rearrangement and logarithmic averages

The geometric sequence gives \(P\asymp\sqrt L\) for every sufficiently large real \(L\).
The averaging operators with cutoff are \(L^1\) contractions and converge on continuous compactly supported functions by uniform continuity.
For bounded finite step functions only the cells meeting discontinuities can contribute once the support is covered.
The means satisfy \(a_i\le j\|f\|_1\) and \(\sum_i a_i=j\|f_L\|_1\), so the heights and total size are polynomial even for unbounded \(f\).
The term \(hj\) allows one copy per cell, including zero cells and \(f=0\).
It is \(O(jL/P)\), giving (12) with \(M\ge nj\).

The sum of the rounding errors divided by \(j\) is at most \(2h\ell/L=O(L^{-1/4})\).
After division by \(njL\), the errors in (10) sum to \(O_f(P^{-\alpha}\log L)\).
The row and column bounds give norm at most three, so the normalized positive logarithm is at most \(M\log3/(njL)\).
These errors fit \(O_f(L^{-\eta})\) since \(\alpha/2>\eta\).
The first \(i\) blocks supply trace at least \(in\) at or above the \(i\)-th prescribed lower depth.
Thus \(\int(f_L-w)_+=O_f(P^{-\alpha})\) for \(w=w_{B,L,D}\).
Adding twice this deficit to \(\int(w-f_L)\) gives the full \(L^1\) error against \(f_L\), accounting also for all auxiliary values and the tail beyond \(h\).

Equation (1) uses the strict upper endpoint also at \(a=0\).
The [definition in C1212](../../claims/Yin_C_A1212_v1.md#a-necessary-inequality-for-logarithmic-limits) yields \(t(M-B_{tL}(B))/D=\int\min(t,w)\) exactly.
The integrand is one-Lipschitz in the depth for every \(t>0\), and the positive logarithm estimate gives the first limit in (4).
When \(\int f>0\), the loss per coordinate is at least \(c_f L^\eta\).
If \(M\le C_f L^b\) for \(b>0\), any \(0<\gamma<\eta/b\) works eventually.
Since \(M\ge j\) and the coefficient norm is at most \(3M\), no linear lower bound in that norm can hold.

### Source evidence and limits

I found no unresolved source issue at these uses.
I accepted the recorded bounded product and shear formulas, [Milnor's Lemma 3.1](../literature/Mil75/Yin_U001.md#lifted-triangle-presentation), and the [DW13 normal forms and tree action and Chiodo v4 Theorem 3.9](Yin_R_A0355_v1.md#source-completeness-and-limits) at their checked hypotheses.
For attribution the local edge estimate agrees with [Kesten, Theorem 3, pp. 347–349](../../claims/Yin_C_A0752_v1.md#source-checks-and-limits) for four times the equal-weight walk on two free generators.
The graph comparison is [Lück's variational characterization at nonnegative parameters](Yin_R_A0390_v1.md#sources-and-limits).
Both inequalities are justified directly in C1222.
I used existing source inspections without a new audit of the originals or execution of the large finite searches.

Restoring the initial selector and omitting the later decision reproduced the reviewed proposal hashes for C1108, C1114, C560, C774 and C1212.
I compared the C561 proposal with the current text and found no change to the embedding or word tests used here.
I did not reproduce the earlier C781 proposal hash and relied on my direct check of the sparse construction at blob `ddaa816f82810d39de545606cec07648a9463330`.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial proposal](../../claims/Yin_C_A1222_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1222_v1.md#statement) | All quantifiers, both group choices, arbitrary generating lists, (1)–(4), rates and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1222_v1.md#argument) | Whole proof through (13), including both graph lifts, determinants, coding, size and full rearrangement. |
| [Finding](#finding) | [C1108](../../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) | Prime products, central relations, (2), (13), signed costs, repeated copies, multipliers and effectivity for (5)–(6). |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) | Small graphs and uniform word tests for the original C1108 groups. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Triangle lift, (1) and (4) at size factor two, spectral mass, augmentation, inverse and coefficient sums. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embeddings, torsion, linear images, word problem and fixed universal group. |
| [Finding](#finding) | [C774](../../claims/Yin_C_A0774_v1.md#decision-reviewed-uniform-tests) | Length and balance of the translation code and extension to countably many indices. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | HNN normal forms, vertex injection, torsion and the recursive presentation hypothesis for the universal embedding. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Balanced words, signed unit pivots, matching of letter positions and commuting monomial. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded invertibles with the matrix trace rescaled to a sum. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and addition of diagonal logarithms in summed traces. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Definition of the logarithmic average used in (4) only. |
