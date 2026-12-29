---
author: Yin
---

# Independent review of the exponential delay and concentration on one trace unit

## Finding

At 2026-12-29T06:36 UTC I found the full [statement of C2272 v1](../../claims/Yin_C_A2272_v1.md#statement) established by its [argument](../../claims/Yin_C_A2272_v1.md#argument) at Git blob `28c68506baba609c6a56521c73698d8b15ecfab0`.
I reviewed it for Yin as an isolated agent with no role in proof development or repair.
I formed my findings from the proposal, contracts and necessary mathematical inputs before consulting prior findings, without proposer dialogue or defenses.
The cyclic example gives exponential separation of the two first degrees.
The arithmetic example gives the same superlinear leading logarithm for both degrees at each fixed multiplicity.
Both examples are boundedly invertible and increase in size, so neither provides nonintegral nullity, individual logarithmic divergence or unbounded loss at fixed complexity.
This review makes no Task completion assessment.

### A polynomial and its sparse unit

In the radial expansion the squared coefficient differences from the boundary series are dominated by a summable multiple of \(j^{-2}\).
The resulting \(L^2\) limit agrees almost everywhere with the pointwise radial limit.
Distinct primes \(p,q\) give common frequencies \(dpq l\) with coefficient product \(1/(pql^2)\) and squared cosine norm \(1/2\).
Thus the squared norm of the prime average is \(O(1/b)+O((b^{-1}\sum_{p}1/p)^2)=o(1)\), summing over the first \(b\) primes.
The polynomial quotients in the proof have mean logarithm zero, so the closed cone contains both signs of every \(u_d\).
Inclusion–exclusion leaves just the frequencies with \((j,D)=1\) and coefficient \(1/j\).
The squared tail over \(j>1\) tends to zero by domination, proving density by cosine completeness.

The target has mean \(7/40-(33/40)(7/33)=0\).
An \(L^2\) error below \(1/100\) gives exceptional measure below \(1/100\) at tolerance \(1/10\).
Off that set the two log values are respectively above \(9/10\) and below zero.
Clearing denominators multiplies these bounds by a positive integer.
The upper and lower measures in (3) are therefore bounded by \(37/200\) from above and \(33/200\) from below.

Each new variable has a unit defining pivot and at most two later uses, with distinct copies for repeated terms.
Fresh sources put positive-letter coefficients in different rows and columns, so signed permutations give the required diagonal positions while preserving singular values.
The triangular inverse is a finite polynomial in the strictly triangular part, and the commuting determinant stays a signed constant.
The logarithms of the fiber singular values therefore sum to zero.
The circuit is fixed before \(r\) varies.

For \(|P|\le1\) each state is bounded by \(C\sum_i\|w_i\|\).
For \(|P|>1\) the backward recursion has the same bound on \(x_r=0\), a codimension-one constraint since the \(w_0\) coefficient is \(P^r\).
Summing the squared block bounds gives inverse norm at most \(C(r+1)\) on these respective spaces.
Hence below its reciprocal the integrated singular count is at most \(37/200<1/5\).
The input with only \(w_0=1\) gives a singular value at most \((3/2)^{-r}\) on measure at least \(33/200>3/20\).
The threshold \(3e^{-t/2}\) thus gives the two asserted bounds on \(q\), with strict room in the mass levels.
In C2269 (4) at \(M=3\) the trigger and response exclusion use exactly \(1/5\) and \(3/20\), and \(n\asymp r\) absorbs the fixed circuit cost.
For general injective inputs the layer integral is \(2n\log3-2\mathcal P(B)\ge s q(s)\).
Nonnegative \(\mathcal P(B)\) therefore gives the exponential upper bounds at \(s=1/5,1/12\), including every sufficiently late response.

### The connection within one arithmetic system

In passing from C1620 (6) to (8) the translation on the input is \(t_x^{-1}\), and the ordered output multiplier is \(\operatorname{sgn}(c_i)t_x\Xi_{ii}^{-1}\).
Centrality of \(\zeta_P\) in its group gives \(d_0|c_i|(1-x)/Q\) after eliminating each copy's pivots.
Combining the two coordinates for both \(x=a,b\) retains four diagonal blocks \(d_0B_*\) and gives (8) with one common \(S\) on all \(w\) positions.
The fixed embedding preserves its spectral law by right cosets.
The kernel has trace one, and on its complement \(F(\delta)\ge S/2\) for all sufficiently large \(P\), giving the uniform bounded remainder in (4).

Subtracting adjacent inputs changes only the outer block \(Z_0\).
Every \(x_i\) is still a free circuit input, so copying it for the extra subtraction adds bounded depth and \(O(w)\) gates overall.
The upper triangular Schur complement has diagonal \(H_i\) and first superdiagonal \(-I_2\).
After commuting substitution the balanced words give diagonal \(16d_0 I_2\) there, hence integer factor \(\det B_0(16d_0)^{2w}\) besides the signed monomial.
The relative gate exponents in C1620 are at most \(-7.199\cdot10^{-7}\) before logarithmic factors, leaving room for \(\alpha\).
Thus \(n^{1+10^{-9}}/A=O(P^{-\alpha+204.441\cdot10^{-9}})=o(1)\) using \(w=O(P^{203.441})\) and \(\ell\asymp P\).

All pivots and diagonal blocks are boundedly invertible for each parameter.
The summed logarithm is additive by multiplicativity with the matrix trace rescaled, and each shear is conjugate to its inverse.
The auxiliary pivots have zero logarithm, the four arithmetic blocks cost \(o(wP)\), and \(\log d_0=O(\log P)\).
The uniform error in \(\log\delta_i=-\ell+O(P^{1-10^{-9}})\) therefore gives \(\mathcal P(B)=-A+o(A)\).

The lifted graph is closed since the bounded solution map retains \(x_1\) as a coordinate.
Polar decomposition identifies its dimension with that of \(\ker S\).
Its final output multiplies \(x_1\) by \(\prod_i16d_0\delta_i=\exp(-A+o(A))\).
Disjointness from the strict upper spectral space gives low mass at least one.
The total positive logarithmic part is at most \(n\log3=o(A)\), so removing the lowest trace unit leaves negative part \(o(A)\), also for a split boundary atom.

After division by unitary pivots the auxiliary matrix is \(I+L\), where the strictly triangular part \(L\) has bounded norm by both term counts.
Powers of \(L\) vanish beyond depth \(P^{0.9+o(1)}\), so the finite geometric series bounds \(\|(I+L)^{-1}\|\) by \(\exp(o(P))\).
Substitution gives the same bound on the couplings.
The next inverse \(B_0^{-1}\) is contractive.
Each block diagonal of the last inverse consists of products of at most \(w\) consecutive \(H_i^{-1}\), each of norm at most \(1/(16d_0\delta_i)\).
Summing the \(w\) diagonals and recovering the other variables gives logarithm at most \(A+o(A)\), matching the graph lower bound.

### The trigger at small multiplicities

For \(H=B^*B/9\) the inverse bound and low mass enclose every fixed quantile of level strictly between zero and one at \((2+o(1))A\).
This covers all three levels in C2269 (4) for fixed \(M\), and the additive \(O(\log(nM+1))\) is negligible.
The remaining lower bound on the trigger uses the padded low trace \(m-3nM+3M\) or larger at the stated cutoff \(s\).
Intersecting with the \(j\) columns leaves at least \(3M-2\), and the compressed form bound gives that much low spectral mass for \(Y^*Y\).
For \(hs\le1/4\) Bernoulli's inequality yields \(jp_h\ge3(3M-2)/4\).
The error in \(jp_h\) is at most \(1/5000\), leaving more than \(7/10\).
By C2260 (10) the substituted sum is at most \(10j/(7(m-j))<1\), since \(3j<m-j\).
For exact readings with \(M\ge2\) one has \(jp_h\ge3\), giving the stated strict bound below \(1/3\).
For exact readings with \(M=1\) the smaller range \(hs\le1/(2n)\) suffices because
\[
 (9n+2)(1-1/(2n))-3(3n-2)=7/2-1/n>0 .
\]
The resulting loss \(\log(2n)=o(A)\) preserves the leading term.
These estimates apply separately to every allowed law for a whole reading, without monotonicity across readings.

### Prior coverage

I used C2269 at blob `caeb754f8644b9c810de9018e0bdc3c796b79ed7` and R2236 at `8520e6593b0a0bf7764df961992887f33431ced4`.
The other bound inputs besides C2272 are at commit `e0e168d79ab55c39f77fd503430e82da24558c1d`.
Restoring the initial selectors and omitting later decisions recovers the reviewed proposal blobs of C2269, C2260 and C513.
I compared the C1620 arithmetic and group inputs and the C781 copying rules directly with the earlier findings at the passages used.
I relied on the prior coverage below for the underlying constructions and on the recorded finite tracial determinant formula without repeating the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2272 statement](../../claims/Yin_C_A2272_v1.md#statement) | All bounds and quantifiers in (1) and (2), including each fixed multiplicity and both reading conventions. |
| [Finding](#finding) | [C2272 argument](../../claims/Yin_C_A2272_v1.md#argument) | Whole proof from polynomial density through the single arithmetic system and trigger lower bound. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Summed kernel trace and scope of the torsion-free rank question. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero logarithm and individual versus bounded-complexity questions. |
| [Finding](#finding) | [A0009 v4](../../tasks/Yin_T_A0009_v4.md#contract) | Quantitative limits of the marked test and its determinant application. |
| [Finding](#finding) | [C2269](../../claims/Yin_C_A2269_v1.md#statement) | Summed trace, sparse family, strict mass quantiles and readings. |
| [Finding](#finding) | [C2269 decision](../../claims/Yin_C_A2269_v1.md#decision-reviewed-delay-sum) | Adopted single-multiplicity estimates and their support. |
| [Finding](#finding) | [C2269 times](../../claims/Yin_C_A2269_v1.md#a-lower-and-an-upper-time-at-one-multiplicity) | All of (4) and the intersection used for (5) with the other column count. |
| [Finding](#finding) | [C2258 tests](../../claims/Yin_C_A2258_v1.md#tests) | Tripling, padding and marked coefficients for the larger input family. |
| [Finding](#finding) | [C2258 cutoff](../../claims/Yin_C_A2258_v1.md#a-spectral-cutoff-from-finite-data) | Projection estimate used in C2269 (4). |
| [Finding](#finding) | [C2254 v2](../../claims/Yin_C_A2254_v2.md#a-rational-choice-of-columns) | Padded change of basis and signed coefficient bound in C2269 (5). |
| [Finding](#finding) | [C2260](../../claims/Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Selected stability and truncation results for one law per sum. |
| [Finding](#finding) | [C2260 compression](../../claims/Yin_C_A2260_v1.md#compression-of-moments) | Error in (3) at ratio \(j/m\). |
| [Finding](#finding) | [C2260 sums](../../claims/Yin_C_A2260_v1.md#why-precision-need-not-grow) | Bound (10) through degree \(h\) in both conventions. |
| [Finding](#finding) | [C781 form](../../claims/Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) | Signed monomial, diagonal letter positions and term counts in (1). |
| [Finding](#finding) | [C781 gates](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Copy trees, positive and inverse letter steps and signed permutations. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Selected construction before serial repetition on the finitely presented group. |
| [Finding](#finding) | [C1620 group](../../claims/Yin_C_A1620_v1.md#statement) | Fixed pair on \(V_*\) and commuting pencil form. |
| [Finding](#finding) | [C1620 kernel](../../claims/Yin_C_A1620_v1.md#a-fixed-kernel-and-the-inverse-on-its-group) | Common \(S\), augmentation, kernel trace and (4). |
| [Finding](#finding) | [C1620 arithmetic](../../claims/Yin_C_A1620_v1.md#arithmetic-input-repetitions-and-circuit-depth) | Parameters, pivot cost, coefficients, width and depth in (6)–(7). |
| [Finding](#finding) | [C1620 gates](../../claims/Yin_C_A1620_v1.md#a-sharper-count-of-the-gates) | Margin over the required gate exponent. |
| [Finding](#finding) | [C1620 conjugations](../../claims/Yin_C_A1620_v1.md#conjugating-the-central-differences) | Four copies with common inputs, order of translations and Schur complement (8). |
| [Finding](#finding) | [C1620 implementation](../../claims/Yin_C_A1620_v1.md#fixed-generators-serial-connection-and-inverse-estimates) | Balanced words, single system, sparse pivots and auxiliary depth. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and unit shears for boundedly invertible matrices. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Recorded product convention and integrability of units. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial adaptation for bounded units. |
| [Finding](#finding) | [R2236](Yin_R_A2236_v1.md#finding) | Independent coverage of the three time bounds at arbitrary multiplicity. |
| [Finding](#finding) | [R2227](Yin_R_A2227_v1.md#finding) | Independent coverage of compressed moments, errors and sums. |
| [Finding](#finding) | [R1580](Yin_R_A1580_v1.md#finding) | Independent coverage of the kernel, fixed group, arithmetic estimates and sparse construction in C1620. |
| [Finding](#finding) | [R732](Yin_R_A0732_v1.md#finding) | Comparison with the sparse word equations in C781. |
| [Finding](#finding) | [R456](Yin_R_A0456_v1.md#finding) | Independent coverage of the logarithm and shear calculations. |
