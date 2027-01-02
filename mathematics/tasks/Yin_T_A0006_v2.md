---
author: Yin
---
# Lower bounds and determinant-class finiteness for omitted-zero logarithmic group-ring determinants

## Contract

### Upgraded lower-bound questions

Let \(G\) be a discrete group, let \(\lambda_G\) be its left regular representation on \(\ell^2(G)\), and equip \(\mathcal N(G)=\lambda_G(G)''\) with its group trace \(\tau_G(T)=\langle\delta_e,T\delta_e\rangle\).
For each integer \(k\ge 1\) and each square integral group-ring matrix \(B=\sum_{g\in G}B_g g\in M_k(\mathbb ZG)\) acting by entrywise left convolution \(\lambda_G(B):\ell^2(G)^k\to\ell^2(G)^k\), retain the unnormalized omitted-zero logarithmic Fuglede--Kadison determinant
\[
 \mathcal P_G(B):=\int_{(0,\infty)}\log t\,d\operatorname{Tr}_G\mathbf 1_{[0,t]}\bigl(|\lambda_G(B)|\bigr)\in[-\infty,\infty),
 \qquad
 \det_{\mathcal N(G)}^{(1)}(B):=\exp\bigl(\mathcal P_G(B)\bigr)\in[0,\infty),
\]
where \(\operatorname{Tr}_G:=\operatorname{Tr}_k\otimes\tau_G\) (\(\operatorname{Tr}_k(I_k)=k\)), \(\mathcal P_G(0):=0\), and \(\|B\|_{\ell^1}:=\sum_{g\in G}\sum_{i,j=1}^k |(B_g)_{ij}|\).

The [completed v1 negative resolution](Yin_T_A0006_v1.md#decision-negative-resolution) ([C462](../claims/Yin_C_A0462_v1.md#statement), independently reviewed in [R404](../audits/reviews/Yin_R_A0404_v1.md#c462-and-a0006-completion-finding)) disproves \(\mathcal P_G(B)\ge 0\) and establishes that even on a single fixed finitely generated group \(G_D\) and fixed matrix size \(n=2d+1\),
\[
 \inf_{B\in M_n(\mathbb Z[G_D])}\mathcal P_{G_D}(B)=-\infty.
\]
Thus no matrix-independent constant lower bound \(\mathcal P_G(B)\ge -C(G,k)>-\infty\) can hold across \(M_k(\mathbb ZG)\).
This upgraded contract asks whether \(\mathcal P_G(B)\) admits a finite lower bound or can diverge to \(-\infty\) (or grow unboundedly below on bounded-complexity families) at the two remaining natural levels, tracked both for all discrete groups and for the torsion-free class central to the Atiyah conjectures:

1. **Individual lower bound (\(L^2\)-determinant class finiteness).**
   Determine whether every discrete group \(G\) (and, specifically, every torsion-free discrete group \(G\)), every \(k\ge 1\), and every \(B\in M_k(\mathbb ZG)\) satisfy
   \[
    \mathcal P_G(B)>-\infty
    \qquad\bigl(\text{equivalently }\det_{\mathcal N(G)}^{(1)}(B)>0\bigr).
    \tag{1}
   \]
2. **Complexity-controlled and template-uniform lower bounds.**
   Determine whether \(\mathcal P_G(B)\) admits an explicit finite lower bound depending only on matrix size and coefficient complexity,
   \[
    \mathcal P_G(B)\ge -F\bigl(k,\|B\|_{\ell^1}\bigr)>-\infty
    \qquad\bigl(\text{or }-F(G,k,\|B\|_{\ell^1})>-\infty\text{ for fixed }G\bigr),
    \tag{2}
   \]
   such as a logarithmic bound \(-C_k\log(\|B\|_{\ell^1}+1)\) matching the [C462](../claims/Yin_C_A0462_v1.md#statement) eq. (5) witness rate, and in particular whether every fixed formal integral word-matrix template \(Y\in M_k(\mathbb ZF_r)\) enjoys a uniform lower bound \(\inf_G\mathcal P_G(Y(G))>-\infty\) across all \(r\)-marked discrete groups (or across all \(r\)-marked torsion-free groups), including the bounded-\(\ell^1\)-norm conjugacy-orbit triple \(M_i=A_0+bA_1+s^{-i}bs^iA_2\) of [C413](../claims/Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) eq. (5).

### Reduction to finitely generated groups and completion criteria

Right-coset decomposition of \(\ell^2(G)\) preserves \(\mathcal P_G(B)\) upon passing to the finitely generated support subgroup \(H=\langle\bigcup_{i,j}\operatorname{supp}(B_{ij})\rangle\le G\), so both questions (1) and (2) reduce to finitely generated discrete groups.

Completion of this upgraded Task requires resolving the lower-bound hierarchy with complete proofs or fully audited counterexamples and an independent full-chain review covering the exact contract:
- Either prove individual determinant-class finiteness (1) across all discrete groups (or prove (1) for torsion-free groups while exhibiting an audited divergence \(\mathcal P_G(B)=-\infty\) with torsion) and decide symmetrically — by universal proof or explicit counterexample sequence — whether complexity-controlled and template-uniform lower bounds (2) in \((k,\|B\|_{\ell^1})\) hold or fail;
- Or exhibit an explicit discrete group \(G\), an integer \(k\ge 1\), and a matrix \(B\in M_k(\mathbb ZG)\) with \(\mathcal P_G(B)=-\infty\) (\(\det_{\mathcal N(G)}^{(1)}(B)=0\)), which simultaneously refutes both (1) and (2) for that group class, and determine whether such divergence can occur on a torsion-free group.
Partial resolutions establishing (2) for restricted group classes, sharpening the optimal growth rate of \(F(k,\|B\|_{\ell^1})\) beyond \(\log(\|B\|_{\ell^1}+1)\), or separating fixed-template lower bounds from varying-support \(\|B\|_{\ell^1}\)-bounds count as substantive progress without closing the full contract prematurely.

## Individual divergence on general groups

[C1108](../claims/Yin_C_A1108_v1.md#decision-reviewed-divergence) gives an injective positive integral Gram matrix on a finitely generated group with \(\mathcal P_G=-\infty\).
This disproves (1) and (2) on the unrestricted class, even with one fixed template.
The construction first gives finite injective matrices on finitely presented torsion-free groups.
The negative logarithmic integral grows faster than the size of the signed addition circuit times any fixed power of its logarithm.
The power saving uses [integer division after convolution](../claims/Yin_C_A1107_v1.md#decision-reviewed-convolution) and [signed incidences](../claims/Yin_C_A1110_v1.md#decision-reviewed-recovery).
See [R1064](../audits/reviews/Yin_R_A1064_v1.md#finding) and [R1065](../audits/reviews/Yin_R_A1065_v1.md#finding).

[C1114](../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) gives one \(x\in\mathbb Z\Gamma\) in a finitely presented group such that \(x^*x\) is injective and its spectral mass on \((0,e^{-t}]\) is at least \(a\,t^{-1+10^{-10}}\) for some \(a>0\) and every sufficiently large \(t\).
The measure is equivalent to Lebesgue measure on its spectral interval.
Every finite subgroup is elementary abelian of exponent dividing two.
The supporting finitely generated subgroup has decidable word problem.
The [review](../audits/reviews/Yin_R_A1068_v1.md#finding) also covers the corresponding tail for a matrix on a finitely generated torsion-free group conditional on failure of complex strong Atiyah.

[C3017](../claims/Yin_C_A3017_v1.md#decision-reviewed-moving-term) uses a finite group of characters to put all varying occurrences of one group element in a single entry, with a known change of the logarithm.
If a fixed element implements inversion on the family it can also put the variation in one term of a scalar.
In [C3018](../claims/Yin_C_A3018_v1.md#decision-reviewed-prescribed-divergence) the variable is \(s^j x s^{-j}\) with \(s,x\) freely generating, on one finitely presented group whose finite subgroups are elementary abelian of exponent dividing two.
All evaluations are injective.
The indices with \(\mathcal P=-\infty\) can be any prescribed computably enumerable set of positive integers.
Off that set every inverse moment is finite and \(\mathcal P\ge0\).
The supporting subgroup has decidable word problem.
One scalar varies in a single term, and one square matrix varies in a single signed term with at most three terms per row and per column.
A separate positive scalar uses one varying involution.

[C3019](../claims/Yin_C_A3019_v1.md#decision-reviewed-log-correction) computes the correction to the logarithm in the finite circuit construction from the word problem and the finite data.
The correction is uniformly bounded.
The same template thus gives a computable sequence of **finite** logarithms tending to minus infinity.
[C3020](../claims/Yin_C_A3020_v1.md#decision-reviewed-value-range) gives the full range of \(\mathcal P\) over groups with decidable word problem and finite generating sets.
It consists exactly of limits of computable nonincreasing rational sequences, allowing \(-\infty\).
Injective scalar squares on one finitely presented group with decidable word problem already give that range, using [Wagner, Theorem A](../literature/pdf/Wag24--arxiv-v2.pdf#page=1).
For uniform approximations on varying inputs the word tests must be available uniformly.

On a single sequence of conjugates \(s^e x s^{-e}\) the **nonpositive** part of the range is attained separately by each of three fixed templates.
One gives scalar squares, one varies only a single term of a scalar, and one varies a single entry of a matrix with at most three signed terms per row and per column.
For each family the set of indices giving a finite logarithm is \(\Sigma^0_2\)-complete.
The same families admit a separate finitely presented ambient group retaining only order two as a nontrivial torsion order.
No simultaneous ambient assertion is used.

For torsion-free groups the passage to one matrix holds if complex strong Atiyah fails.
Thus individual determinant class throughout that class implies [A0001](Yin_T_A0001_v1.md#contract).
Individual determinant class on the finitely presented torsion-free universal group implies [A0004](Yin_T_A0004_v2.md#contract).
Neither implication decides the torsion-free questions when the corresponding integrality assertion holds.

[C3021](../claims/Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) obtains the two endpoint masses in the rank-failure construction using only bounded inverses.
Adding a residual for each use of the contraction gives a norm comparison with the rounded system.
[C3022](../claims/Yin_C_A3022_v1.md#decision-reviewed-return-bounds) separates one marked site per period by comparing three free shifts with the same permutation.
The power read on that event has a bounded-inverse formula, with bounds allowed to depend on the period.
[C3023](../claims/Yin_C_A3023_v1.md#decision-reviewed-invertible-size) then transfers each boundedly invertible circuit of cost \(N=2k+3s\) to one integral Gram template, with a bounded inverse at each evaluation and spectral mass at least \(b_A(u)/(C N^{1+\varepsilon})\) up to the threshold \(C u^2\).
It allows order two, or works without torsion under failure of complex strong Atiyah.

[C3024](../claims/Yin_C_A3024_v1.md#decision-reviewed-invertible-orbit) obtains one fixed square matrix with one changing entry \(-s^j x s^{-j}\) and at most three signed terms per row and per column.
All its evaluations are boundedly invertible, yet for every total computable \(g:\mathbb N_0\to\mathbb N_0\) infinitely many satisfy \(\mathcal P(M_j)<-g(j)\).
The group can be finitely presented with all torsion of order dividing two.
In the torsion-free case even the existence of a finite lower bound on each such orbit implies complex strong Atiyah.
The implication holds separately for finitely generated and finitely presented groups.

[C3027](../claims/Yin_C_A3027_v1.md#decision-reviewed-interval) gives an interval of positive logarithms using one changing term in a scalar of augmentation one.
Its inverse has absolute coefficient sum at most one.
Any countable list from the interval occurs on a single torsion-free solvable group of derived length at most four.
The proof counts four crossings between sites for any return affected by a new commutator relation.

[C3028](../claims/Yin_C_A3028_v1.md#decision-reviewed-all-finite-logarithms) gives **every finite real** as \(\mathcal P\) of a boundedly invertible integral matrix on a finitely generated torsion-free group.
Requiring decidable word problem gives exactly the computable reals.
Any sequence \(t_e\) is possible on one two-generator torsion-free group with no nontrivial finite-dimensional linear representations, retaining decidability for uniformly computable sequences.
One can use pencils in the two generators with at most three terms per row and column and size
\[
             O\big(1+\max(t_e,0)+\max(-t_e,0)^{1-\gamma}+\log(e+2)\big)
\]
for a fixed \(\gamma>0\).
The fixed finitely presented torsion-free group \(V_*\) also realizes all computable reals, without an assertion of decidability there.
These results use varying sizes.

[C3032](../claims/Yin_C_A3032_v1.md#decision-reviewed-uniform-lists) characterizes the sets of finite values realizable on groups with uniformly decidable word problems using a finite logarithmic moment of some order above one for each input.
They are exactly the subsets of uniformly computable sequences.
For any prescribed such list of groups there are computable real values in every open interval forcing infinite moments of all orders above one on every representation on that list.
One can include the group of C3020, where these values occur on injective scalar squares.
The logarithmic integral over the positive spectrum near zero can be forced to decay slower than a prescribed uniform family of rates on every such representation.

[C3029](../claims/Yin_C_A3029_v1.md#decision-reviewed-weighted-intervals) uses a positive contraction with two endpoint masses to select a sum of regularized logarithmic losses on finite intervals.
It includes the costs at all intermediate values of the contraction, with an additive error uniform in the subsets, regularization and lower spectral bound of the positive input.
The test includes the kernel at zero.
The matrices in the following uses are injective.

Allow torsion of order dividing two, or require torsion-free groups and assume failure of complex strong Atiyah on torsion-free groups.
[C3030](../claims/Yin_C_A3030_v1.md#decision-reviewed-one-entry-precision) uses one changing entry \(-s^e x s^{-e}\) to approximate any sequence in \((-\infty,0]\) within a prescribed absolute error, with the size fixed before the choice of targets.
[C3031](../claims/Yin_C_A3031_v1.md#decision-reviewed-two-entries) gives exact values with the same conjugate in two entries and at most three signed terms per row and column.
One finitely generated group works for the entire prescribed sequence.
The finite values are attained with bounded inverses, and one may intersperse any set of indices with logarithm \(-\infty\) and the tail bound of C1114.
With torsion allowed there are also exact versions using one changing entry or one term of a scalar.
For a fixed finitely presented group the corresponding lists give density, assuming failure already on a finitely presented group in the torsion-free case.
The Task remains active.

## A Brown radius criterion for both levels

For \(B\) of size \(k\) and coefficient sum at most \(b\), [C2922](../claims/Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) uses integral matrices \(T_m\) of size \(k^2+1\) on \(G\wr\mathbb Z\).
For \(B\ne0\) and integers \(m\ge b^4+b^2\) it proves
\[
  \operatorname{supp}\mu_{T_m}\subseteq\{|z|\le m\}
  \quad\Longleftrightarrow\quad
  m\ge \exp\big(\mathrm t\log(I+B^*B)-2\mathcal P_G(B)\big).
\]
Here \(\mu_{T_m}\) is the Brown measure.
Every positive power trace agrees with that of a positive matrix bounded by \(mI\), even in the case of excess radius.
In a second integral family only one integer coefficient changes, and the test is eventual exclusion of the open segment \((-1,0)\) from the Brown support.
Both equivalences hold with kernels and preserve torsion-freeness.
The individual problem asks for some allowed threshold for each input.
The uniform problem requires a common one at fixed \(k,b\), with explicit bounds transferable in both directions.
A scalar in the regular closure has Brown probability concentrated at zero exactly at individual divergence.
It remains to establish eventual containment or exhibit failure for the integral tests on torsion-free groups.

For both this matrix and its independent-copy version, [C2923](../claims/Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) gives a finite-power criterion with \(p_n=1/\log(n+2)\).
The individual assertion is equivalent to existence of an allowed \(m\) with
\[
             \mathrm t|m^{-n} T_m^n|^{p_n}\le C(k,b,m)(n+2)^4
                                            \qquad(n\ge1).
\]
The same criterion with a common \(m\) tests the uniform assertion.
Any polynomial bound implies \(E(B)\le m\) in C2922.
With \(m<E(B)\) these moments grow at least as \(\exp(cn/\log(n+2))\) eventually for a constant \(c>0\) depending on the input and \(m\).
In the independent-copy version a fixed positive exponent \(p\) in the exponential growth test for every row order requires a finite negative moment of order \(2p\).
The torsion-free scalar of [C1849](../claims/Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) at zero drift has logarithm zero and fails every such fixed-order test.

[C2924](../claims/Yin_C_A2924_v1.md#decision-reviewed-windows) gives a sharp condition for increasing these orders in the independent construction with all row permutations.
For a family already satisfying the lower bound, a common order larger than \(1/\log n\) by a factor tending to infinity in the class there exists precisely when
\[
 t\sup_B \mathrm t \mathbf 1_{(0,e^{-t}]}(B^*B)\longrightarrow0.
\]
Every single input of finite omitted logarithm admits such a factor.
The same existence criterion holds for the original construction, though the admissible orders can differ by a factor of \(k\).

[C2925](../claims/Yin_C_A2925_v1.md#decision-reviewed-single-column) detects the exact threshold at the same \(m\) by a polynomial bound for the powers at moment order \(1/\sqrt n\).
It also suffices to approximate \(n+2\) direct copies of \(m^{-n}T_m^n\) by a single column times a single row over the dyadic group ring.
The least coefficient Hilbert error divided by \(\sqrt{n+2}\) has positive logarithm
\[
          n\log^+(\rho(T_m)/m)+o(n).
\]
At \(E(B)\le m\) the positive logarithm is at most \(C(k,b,m)\sqrt{n\log(n+2)}\).
This gives a finite column test without requiring a rank calculation, but leaves the existence of the columns on torsion-free inputs open.

[C2926](../claims/Yin_C_A2926_v1.md#decision-reviewed-integer-vector) gives a prescribed integer vector in an extension by a free infinite cyclic factor.
Let \(W_j\) be the sum of the squares \(a^*a\) of the entries of \(T_m^j\).
Form \(S_0=k^2+1,\ S_n=m^2 v S_{n-1}v^{-1}+W_n\) with the free generator \(v\).
The Rayleigh quotient \(R_n\) on the vector in C2926 (2) uses only finite coefficient calculations given word equality.
For both \(Q_n=R_n\) and \(Q_n=\min\sigma(S_n)\) in the regular representation,
\[
   \left|\frac{1}{2n}\log(Q_n/m^{2n})-\log^+(\rho(T_m)/m)\right|
                  \le C(k,b,m)\sqrt{\log(n+2)/n}.
\]
Thus zero liminf on the left before subtracting the radius term tests containment at the same \(m\).
This does not prove that the required common \(m\) exists for all bounded-complexity torsion-free inputs.

For \(d_n=\exp(cn+o(n))\) copies with \(c>0\), [C2932](../claims/Yin_C_A2932_v1.md#decision-reviewed-exponential-copies) determines the exponential rates of the retained singular threshold and the remaining coefficient error in the independent construction.
The two tests using only the last power or all powers up to it have the same limit for the positive rates as \(c\downarrow0\), with error at most \(C(k,b,m)\sqrt c\) for \(c\le1\).
At fixed \(c\) the error rates before taking positive parts can have opposite signs even on the integers.
For the zero drift lamp, every \(c>0\) gives a positive error rate in both tests despite the finite logarithm.

[C2935](../claims/Yin_C_A2935_v1.md#decision-reviewed-single-median) adds one scalar coordinate to the independent construction, giving size \(k^2+2\).
For \(q\ge1\) take just power \(q^2+1\), shift degree \(q\), and the entry from the new coordinate to the previous last coordinate.
After removing the shift on the left this is a positive integral scalar of spectral median \(w_q\).
For any choice of medians and fixed \(m\ge b^4+b^2\),
\[
         \frac{\log w_q-(q^2-q)\log m}{q}
                     \longrightarrow \mathrm t\log(I+B^*B)-2\mathcal P_G(B).
\]
Thus an upper bound on this sequence, individually or uniformly, is equivalent to the corresponding assertion of the contract.
The uniform error of order \(\log(2q)/\sqrt q\) applies up to the regularization in C2935 (1).

[C3012](../claims/Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) uses a partial augmentation of that entry after preparing the input.
For \(q=2^r\) let \(F_{i,q}\) be the Euclidean norm of the collected coefficients after division by \(m^{q^2-q}\), with row \(i\) taken first.
Then
\[
           \mathcal P_G(B)>-\infty
                \quad\Longleftrightarrow\quad
           \sum_{r\ge1}\frac{r}{2^r}
                         \sum_i F_{i,2^r}^{\,2/2^r}<\infty .
\]
A common bound on the whole sum tests the uniform question, with explicit transfers both ways.

[C3013](../claims/Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) needs just one extra column and one central variable in the prescribed enlargement.
It permits common integral changes of basis from the prepared zero input for every row, length and parameter, including all right translates outside the central direction and any prescribed bounded interval in that direction.
The coefficient budget is independent of the interval but the central exponents grow.
[C3014](../claims/Yin_C_A3014_v1.md#decision-reviewed-adelic-coefficients) uses [OpenAI, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6) on the ordinary site tensors.
All geometric and finite-place values can agree while the series converges for one input and diverges for another on the same group with torsion.
At infinity, for bounded placement diameters and fixed positive scale, the local value divided by the scale can replace the unnormalized log norm before centering in each summand, with a multiplicative error tending uniformly to one.
The product inequality gives a lower bound on the expected value at infinity.
Pairing the two copies in the group basis gives a separate exact series in the valuations of the resulting integers.

[C3015](../claims/Yin_C_A3015_v1.md#decision-reviewed-single-coordinate) instead takes the coefficient at the identity of one copy at just the first site, augments the other sites and sums over first rows.
Write \(N+q+1\) for the power, \(q\) for the degree, \(p=q-1\), \(h=k+1\) and \(\mu=m/(h^2(h+1))\).
For \(q=2^r\) a single positive integer divided by an explicit numerical factor gives \(R_{N,q}\).
At \(N=q^2-q\), at \(\lfloor\lambda p\rfloor\) for fixed \(\lambda>\mu\) and at \(\lfloor\mu p\rfloor\), respectively, the three series
\[
                        \sum_{r\ge1} r q^{-\alpha} R_{N,q},
                   \qquad \alpha=1,\ 1/2,\ 1/4 ,
\]
each test the two bounds.
Below \((\mu-\epsilon)p\) for fixed \(\epsilon>0\), the ratios stay bounded even for a divergent input.
[C3016](../claims/Yin_C_A3016_v1.md#decision-reviewed-recovery) recovers the prepared spectral law exactly from the integers at \(N=p\) for all positive integers \(p\), using one fixed entry of the odd powers of an integral matrix of size \(h^2+6\).
Agreement of the first \(l\) integers gives exponentially small error in \(l\) for all normalized observations below that threshold.
[C3018](../claims/Yin_C_A3018_v1.md#precision-of-the-integer-observations) has computable observations with exact agreement for every \(N\le j\) at the \(j\)-th choice of the variable and at zero.
For its positive scalar even at all \(N\le 2^j\) and every \(q\ge2\) the ratios differ by at most \(8\,2^{-j/2}/\sqrt m\).
Nevertheless no algorithm need halt exactly on the finite cases, even with access to the word problem of the supporting subgroup.

[C2927](../claims/Yin_C_A2927_v1.md#decision-reviewed-scalar-comparison) gives two scalar inputs of one template with opposite answers at every allowed \(m\).
The rings generated by the entries of the pencils and their adjoints match in every matrix norm and regular rank.
Their modules of finite integral vectors are isomorphic, and every primitive polynomial in either evaluation of \(T_m\) has unit Smith factors on every finite column restriction.
The divergent scalar generates torsion in its support subgroup.
Thus these comparisons leave out information needed for the real norm bound.

In [C2928](../claims/Yin_C_A2928_v1.md#decision-reviewed-free-translation) the fraction of input labels with matching left and right actions can approach one at size two, with growing coefficient bound.
Before adjoining the free translation, the specified mixed matrix norms agree.
After adjoining it, the paired integral modules, integer regular ranks, formal determinant integrality and the unit Smith factors of the vector tests persist.
The two Rayleigh quotients then have exponentially different growth.
The example still omits some individual translations, including the involution on the divergent side.

## Four generators with free proper subsets

[C2929](../claims/Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) embeds any finitely generated group by prescribed positive words on four generators, with all proper subsets generating freely.
It preserves torsion-freeness and gives the original matrix laws on inclusion.
For any prescribed \(N\) one can require the free ranks and nonnegative omitted logarithms of all integral word matrices with word length \(l\) and smaller size \(r\) satisfying \(4l(r+1)<N\).
The positive words carrying the original inputs grow with \(N\), so this range does not by itself control the encoded matrices.

[C2930](../claims/Yin_C_A2930_v1.md#decision-reviewed-cubic-template) gives one computable matrix template for each input size and coefficient bound, after fixing a minimum girth and a computable nonnegative integer function \(f(m)=o(m)\).
The matrix of size \(m\) is the biadjacency of a simple cubic bipartite graph with connected regular cover, using only the four positive letters and the identity.
Every proper subset generates freely.
At \(l(r+1)\le f(m)\), all shorter tests as above have their free ranks, all their free singular atom masses and the nonnegative sign for integral coefficients.
Every finite column restriction of the template and its adjoint has an integer left inverse.
Even with these requirements, the individual and uniform assertions on torsion-free groups are equivalent to the respective assertions for the full templates, with explicit bound transfer.
The equivalences survive restriction to injective evaluations.
A divergent injective evaluation with torsion satisfies the same local tests.

[C2953](../claims/Yin_C_A2953_v1.md#decision-reviewed-square-selections) takes any two distinct translates of the template or of its adjoint in the constructed group.
The stack has a square selection of rows with nonnegative full logarithm and a power bound for the spectral mass near zero uniform in the translates and the evaluation.
If \(Z\) denotes either orientation and \(M=(Z^*Z+\pi_{\ker Z})^{1/2}\), the positive log tails of \(MsM^{-1}\) and \(Z^\dagger\) differ in integral by at most \(m\log18\) for each nonidentity \(s\), even with infinite loss.
These tests alone still allow both original problems on the templates.

[C2954](../claims/Yin_C_A2954_v1.md#decision-reviewed-circle-block) gives another block for the final edge replacement, with size at most exponential in the prescribed girth.
A single perfect matching carries the variable.
The determinant and the cofactor at the deleted edge stay nonzero both as polynomials in every prime characteristic and at each point of the complex unit circle.
This gives bounded inverses for the block and its specified inverse entry at every unitary.

[C2956](../claims/Yin_C_A2956_v1.md#decision-reviewed-pair-gaps) uses this block and two consecutive equations on each new path to obtain \(Z^*Z+s^{-1}Z^*Zs\ge\delta_g I\) in both orientations for every nonidentity \(s\) in the constructed group.
The bound depends only on the prescribed girth.
Each pair also has a square selection whose spectral mass below \(t\), divided by the matrix size, is between two positive multiples of \(t\) for \(0<t\le1\).
The selection and its adjoint have integral left inverses on all finite column restrictions.

[C2957](../claims/Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) retains the full reductions of C2930 with these uniform gaps and selection tests.
After adjoining identity coordinates, the first template keeps individual singular values comparable by factors depending only on the chosen parameters, so it preserves the nullity and bounded invertibility.
The second tests just injective inputs and has bounded left inverses on every coefficient space \(\ell^p\) below two in both orientations.
On arbitrary finite sets of individual columns all normalized inverse moments of the restricted Gram matrices are bounded, even for products of fixed length with translations between factors.
These moment bounds may depend on the input.
Allowing torsion, a single evaluation still has infinite loss.

For any prescribed \(M\ge2\), [C3046](../claims/Yin_C_A3046_v1.md#decision-reviewed-translate-sums) and [C3047](../claims/Yin_C_A3047_v1.md#decision-reviewed-cubic-paths) retain both reductions on simple cubic covers with
\[
        \sum_{i=1}^m\|Zs_i\xi_i\|^2
               \ge c_g M^{-7}\sum_{i=1}^m\|\xi_i\|^2
                      \qquad\left(\sum_i\xi_i=0,\quad m\le M\right)
\]
for every list of distinct translates in the evaluation group and for both orientations \(Z\).
Two cyclic coset partitions give a forest and the sums at its vertices control the individual vectors.
Chains of invertible blocks can reduce the fraction of singular values below a fixed threshold without changing this bound.

[C2958](../claims/Yin_C_A2958_v1.md#decision-reviewed-all-elements) fixes a finitely presented torsion-free group before prescribing any decreasing nonnegative integrable function.
At growing sizes there are boundedly invertible cubic biadjacencies \(Y\) with both uniform gaps and the integral finite-column tests.
After rescaling, the positive and negative logarithms of singular values of \(YsY^{-1}\) both approach the prescribed list in \(L^1\), uniformly over all \(s\ne e\).
The same holds with \(Y^*\) in place of \(Y\).
For a nonzero list the loss per column and the limiting error of C2951 grow at least as a positive power of the size.
One can also take girth at least logarithmic in the size with bounds using that girth.

[C2931](../claims/Yin_C_A2931_v1.md#decision-reviewed-proper-actions) gives one signed template for two groups on the same alphabet, with nonnegative logarithm on the torsion-free side and divergent logarithm on the side with an involution.
For every proper subset of the letters there is an integral isomorphism on finite vectors and a separate unitary intertwining the full matrices, their adjoints, the layer projections and the right translations from that subset.
Both maps can depend on the subset.
All mixed matrix norms, ranks and singular atom masses agree in these comparisons.
No single bijection intertwines the right actions of all letters, and every linear surjection on finite complex vectors intertwining even just the matrix and the layer projections from the first side to the second is unbounded.

## Relative volume at the output

[C2933](../claims/Yin_C_A2933_v1.md#decision-reviewed-output-volume) recovers the truncated log loss on any upper interval of the singular law from a finite input array, its image and an independent output test.
One may use two dyadic orthogonal words, with the input columns selected from the first and the output columns from the second.
The prescribed selection size for \(d\) direct copies uses only the first \(d\) powers of the Gram matrix.
The squared sines of the angles between the images and the paired output columns must have sum \(O_k(\log d)\), with the explicit budget of C2933 (4).
The best normalized log volume loss then tends to \(r\log(2b)-\mathcal P_G(T)\) for any nonzero input \(T\) of trace rank \(r\) and coefficient sum \(b\), including singular inputs.
Thus existence of bounded costs recovers both original questions.

[C2934](../claims/Yin_C_A2934_v1.md#decision-reviewed-tree-volumes) places the adjacency of a free group on two generators on a separate factor, preserving the original questions.
On these products an output test missing only a fraction \(\delta\) of the range requires exponentially many individual translated columns in \(1/\delta\) per unit of tested range.
With arbitrary integral combinations at bounded rank per unit, both absolute log volumes per unit diverge at least as \(\log(1/\delta)\).
This leaves the difference of the two log volumes to control.

[C2951](../claims/Yin_C_A2951_v1.md#decision-reviewed-relative-index) compares a sum of two Gram matrices to its first summand, both in the regular trace and on two finite input spaces.
The spaces are transported at one element of a fixed torsion-free group, using a finite approximate action on the column indices.
Small normalized rank errors follow if the total log index of the lattice sums per column is \(o(\log(1/\epsilon))\) as the normalized Hilbert–Schmidt errors tend to zero through positive values \(\epsilon\).
Under this rank condition, the difference between the two relative volumes converges to the omitted logarithmic loss per column plus the log volume of an averaged Gram matrix with the kernels filled.
A block shear keeps that last term bounded in terms of the original budgets and makes bounds on the difference equivalent to the two original assertions.

[C2952](../claims/Yin_C_A2952_v1.md#decision-reviewed-separate-selections) uses separate input spaces with a permutation action of the auxiliary free group in C2919.
They recover all joint moments and all finite sums of Gram matrices in log volume at fixed precision, while meeting the output subspace test.
For every nonzero input a finite set of relative volumes already prevents adding vanishing mean squared sines for paired individual columns.
The obstruction is uniform over the precisions when the log volume of the mean stays bounded below.

[C2959](../claims/Yin_C_A2959_v1.md#decision-reviewed-minimum-index) computes the least index of a full lattice in the sum of its images under commuting orthogonals \(M_i\) including the identity.
It is the least common denominator of the coefficients of \(\det(\sum_i z_i M_i)\), with infinite value for a nonrational polynomial.
For several lists with a common rational form, a mixed trace condition tests when a single lattice attains all those denominators, even without commutativity.
The separate minima for two reflections can be one while the product of indices on any common lattice is arbitrarily large.

[C2960](../claims/Yin_C_A2960_v1.md#decision-reviewed-tensor-width) applies this minimum to binary choices of matrix products across tensor factors.
The index per dimension and factor controls a normalized Rademacher width of the multiplication error ranks times the logarithm of the inverse metric error.
For identical orthogonals the optimal leading coefficient is two if any allowed path has odd weight and one if all weights are even.
Both coefficients are attained to leading order by plane rotations.

[C2961](../claims/Yin_C_A2961_v1.md#decision-reviewed-shared-paths) allows all binary path families containing the zero path, arbitrary real probability weights on the family and arbitrary full lattices on the entire tensor product.
Column counts, table assignments and spectral precisions can vary between positions.
If the normalized log indices are of smaller order than the log precision of multiplication, the real comparison error still converges to the full difference of C2951.
The individual lattice indices can be large.
For finite loss the ordinary gain after averaging vanishes, and for infinite loss the error diverges.

[C2962](../claims/Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) subtracts the cost of the two constant paths from the cost of all binary paths on the integer tensor lattice.
At any fixed tensor order this difference can be arbitrarily small for all words of any prescribed bounded length in dyadic approximations to direct sums of a given finite list of orthogonals.
The approximation holds in operator norm by concentrating each generator's denominator in a cyclic group.
With different rational choices at the tensor positions one can even make the sum lattices equal using disjoint denominator primes.

## A fixed pair of generators and finite matrix tests

[C2963](../claims/Yin_C_A2963_v1.md#decision-reviewed-all-scales) controls all concave costs of squared distances to the identity for a finite list generating a subgroup with finite abelianization killed by every tracial matrix ultraproduct representation.
The estimate uses the same costs of the relators of a fixed presentation.
It gives a comparison of the log singular values of rectangular word matrices at every positive shift.

[C2964](../claims/Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) supplies one finitely presented torsion-free group on two generators in which these estimates hold for the generators themselves.
There is also a rank bound for arbitrary invertible pairs over every field of each fixed characteristic.
The regular actions of both generators differ from the identity by injective operators.
For every fixed integral matrix of words, the infimum of the omitted logarithm on all torsion-free groups is the infimum over arbitrary markings in this one group.
Individual finiteness on arbitrary torsion-free groups can be tested on its torsion-free quotients.

[C2965 v2](../claims/Yin_C_A2965_v2.md#decision-reviewed-power-tests) needs just one positive matrix of size \(2k\) with identity augmentation for each size \(k\) and coefficient bound \(c\).
Use the same two generators and add one relation \(z=s^j\) for each positive odd \(j\), with fixed words \(z,s\).
The uniform question on all torsion-free groups reduces to the injective evaluations on this sequence, even allowing an eventual bound at each budget.
Their regular laws can be obtained inside the original group by varying just the power in a fixed expression.
The finite matrix comparison uses only the original relators and is uniform in the exponent.
For individual finiteness the sequence suffices for finitely presented groups, while the result for arbitrary torsion-free groups uses the marked limits.
The proof of uniformity uses a single divergent witness from failure of integer ranks only in the finitely presented case.

## The effect of subtracting the constant tensor paths

[C2966](../claims/Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) subtracts the two constant paths from the full binary cube in both the lattice cost and the ordinary log volume.
With direct copies the index difference can tend to zero while retaining the ordinary comparison at any fixed spectral precision.
Let \(q\) be the least positive power of the distinguished label forced to approach the identity by the finite multiplication tests in normalized Hilbert–Schmidt norm, or \(\infty\) if no such power exists.
For \(q=1\) every comparison retains the full limiting error of C2951.
Adding the tests of C2964 can ensure this case, and the value for the original table in C2951 remains open.

For \(q\ne1\), [C2967](../claims/Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) matches the scalar gain to within \((\log(4/3))/4\) asymptotically even with vanishing difference of log indices.
The error can tend to zero for even or infinite order, and for all \(q\ne1\) after adding one scalar block of the original size.
[C2968](../claims/Yin_C_A2968_v1.md#decision-reviewed-sharp-orders) gives the optimal worst error at each prescribed spectral ratio.
Without that ratio bound it is unbounded at order one and equals \(-\frac12\log\cos(\pi/(2q))\) at each finite odd order greater than one.
Integral scalars on one group per table suffice for sharpness, with torsion-freeness preserved.
These comparisons alone do not control the original regular logarithm.

For simultaneous weights, [C2972](../claims/Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) gives arbitrarily accurate approximation at infinite order.
The multiplicative Horn theorem gives the required relative singular values.
One tuple at each spectral precision then covers all probability distributions on binary paths at every tensor order for the real comparison, with the index difference small up to any prescribed finite order.
[C2973](../claims/Yin_C_A2973_v1.md#decision-reviewed-all-weights) identifies the worst real error among these mixtures at each order with the worst single weight.
At finite order greater than one, [C2974](../claims/Yin_C_A2974_v1.md#decision-reviewed-moving-weights) gives worst error of logarithmic order in the norm or coefficient budget.
Two weights approaching opposite endpoints and powers of a single integral scalar with nonnegative logarithm suffice for the lower bound.
This leaves the determinant questions open even when the error is bounded uniformly in size and spectral precision.

For several translates, [C2998](../claims/Yin_C_A2998_v1.md#decision-reviewed-tensor-order) recovers the joint moments after normalizing by the arithmetic mean, up to simultaneous reversal.
For real parts through degree \(D\ge4\), one tensor order \(N\ge D-2\) suffices when using all distributions on the paths.
The number of rational tests for prescribed accuracy can be bounded independently of that order.
[C2999](../claims/Yin_C_A2999_v1.md#decision-reviewed-two-position) writes a mixed comparison with two tensor positions as a weighted sum of squared differences of all word moments.
Three integral triples have identical spectra for every scalar linear combination, but a fixed distribution with probabilities \(1/27\) on the diagonal and \(4/27\) elsewhere separates their comparisons.

[C3000](../claims/Yin_C_A3000_v1.md#decision-reviewed-three-translates) gives a ten-dimensional integral shear with integral inverse and zero logarithm on one finitely presented torsion-free group.
Use the three conjugations of its Gram matrix by the powers \(0,2,3\) of one infinite-order element.
Each pair admits the binary approximation at every fixed regularization.
For all sufficiently large tensor orders, a bounded number of strictly positive rational distributions force a fixed positive error for every common triple of ordinary positive definite matrices, even with no lattice conditions.
This persists under the stated constant-path subtractions and high-precision regularization.
It obstructs vanishing simultaneous error and gives no divergence of the original logarithm.

[C3001](../claims/Yin_C_A3001_v1.md#decision-reviewed-fourth-table) uses the fourth moments of real linear combinations of a finite projection list and their complements to enforce multiplication on three vertices.
Two copies suffice to recover a common corner even with extra summands on which at most one variable is nonzero.
[C3002](../claims/Yin_C_A3002_v1.md#decision-reviewed-cyclic-shear) realizes the obstruction for ordinary weighted means of a longer list of conjugates by consecutive powers of one shift.
The inputs are six-dimensional integral shears with integral inverses and zero logarithm on one finitely presented torsion-free group.
One signed comparison of a fixed finite set of rational weights near uniform separates the regular volumes from every ordinary tuple by a positive constant.
The gap holds for all sufficiently late terms of the sequence, but its size is not computed.
The weights can also be organized into two product distributions without correlations between tensor positions.

[C3003](../claims/Yin_C_A3003_v1.md#decision-reviewed-positive-scalar) obtains a signed separation at a positive integral scalar on a fixed interval of a variable cycle.
[C3004](../claims/Yin_C_A3004_v1.md#decision-reviewed-amplified-error) shows that the best uniform error of the ordinary log volumes on a finite family of weights adds exactly on product tests.
The ordinary matrices at the product labels may be completely unrelated.
On a fixed finitely presented torsion-free group with one fixed shift there are positive integral scalars \(Y_d\) of norm \(R^d\) and coefficient sum \(C^d\), where \(C\ge R\ge2\) are fixed.
For a list of \(m^d\) powers the best error is exactly \(\alpha d\) for the stated product tests, with fixed \(m\ge3,\ \alpha>0\).
The order of growth remains logarithmic in the coefficient sum after regularization and the specified constant-path subtractions.
The number of powers grows and the original inputs satisfy \(\mathcal P_G(Y_d)\ge d\log 2\).

[C3005](../claims/Yin_C_A3005_v1.md#decision-reviewed-worst-pair) bounds the simultaneous error at every weight by the largest deficit of an equal pair from half the log of the common upper spectral bound.
[C3006 v2](../claims/Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) uses a single dyadic assignment and identity columns with exact transport for all the powers at once.
The exponents must be distinct modulo the order seen by the finite table, or just distinct at infinite order.
The same comparison holds for products of such weights and for different regularization precisions at different letters through any prescribed finite precision.
For the cubic templates the bound is \(\tfrac12\log20\) plus an arbitrarily small error when all relative powers belong to the group of evaluation.
[R2999](../audits/reviews/Yin_R_A2999_v1.md#the-group-in-the-cubic-application) excludes extending this last assertion of v1 to arbitrary new shifts in an overgroup.
Only the specified differences of binary lattice indices are made small.
The bounds are available on a template with infinite loss when torsion is allowed.

[C3007](../claims/Yin_C_A3007_v1.md#decision-reviewed-operator-weights) compares the volume of a sum with positive operator weights to the sum of the separate volumes obtained by keeping just one letter at a time and replacing the others by the identity.
Use positive invertible contractions and weights summing to the identity.
For fixed letter count \(m\), bounded extra loss over a family at all these weights is equivalent to a lower bound for the volume of the block diagonal compressed to vectors of coordinate sum zero.
It suffices to test the \(m\) numerical coordinate projections compressed to that hyperplane.

[C3008](../claims/Yin_C_A3008_v1.md#decision-reviewed-correlations) bounds the extra loss by the integral of half the negative logarithm on the lowest one trace unit of this compression, of total mass \(m-1\).
For a list of powers with distinct residues as in C3006 v2 it gives a single dyadic table and choice of columns for all path distributions at every tensor order, allowing arbitrary correlations.
Use the compression of the lower envelope divided by \(R\).
The error per position is at most the indicated integral plus \((2m)^{-1}\log(m^m/m!)\) and an arbitrarily small tolerance.
The factorial term can be omitted for consecutive powers starting at zero at infinite table order.
Only the real comparison holds for all orders.

On the cubic families, [C3047](../claims/Yin_C_A3047_v1.md#decision-reviewed-cubic-paths) gives a bound per position depending only on the girth when no pair of table words is forced to agree.
It works for all positive operator weights with invertible sum and all correlated paths through any prescribed finite list of spectral precisions.
The size cost depends on the maximum number of translates.
On the same inputs, forcing just one pair to agree by extra table tests can recover the full normalized loss in the limiting pair comparison.

[C3009](../claims/Yin_C_A3009_v1.md#decision-reviewed-weight-dimension) gives the leading loss at small overlaps for weights of each size.
[C3010](../claims/Yin_C_A3010_v1.md#decision-reviewed-integral-enlargement) puts any original \(k\)-square matrix \(B\) on a corner of trace fraction \(1/r\) of an integral \(rk\)-square matrix.
It preserves the nullity and changes the logarithm by \((k-\nu)\log r+(r-1)k\log c\) for the stated scale \(c\) and original nullity \(\nu\).
For \(m=o(\sqrt r)\) distinct translates anywhere in the enlarged group, the supremum of the excess loss with ordinary weights of sizes at most \(d\) is asymptotic to \(\min(m,d+1)/(4r^2)\).
The same formula with numerator \(m\) holds without a dimension bound.
This leaves both torsion-free lower bounds to be proved or disproved even on the enlarged inputs.

[C3011](../claims/Yin_C_A3011_v1.md#decision-reviewed-word-tests) compares all correlated tensor path volumes for \(r\ge16m^4\) on that enlargement.
If no pair of the specified words is forced to agree in approximate assignments of the finite multiplication table, one can make the error \(O(m/r^2)\) per position, simultaneously at every order and through any prescribed finite spectral precision.
Multiplying by \(r\) still gives a vanishing bound.
After a fixed direct product before the enlargement, adding finitely many tests on the same inputs and list can force two words to agree.
The limiting error in a single pair gain then recovers \(-\mathcal P_G(B)/k\) after multiplication by \(r\), up to a bounded term at fixed parameters.

## Starting results and structural equivalences

1. **Completed `v1` baseline and logarithmic \(\ell^1\)-norm calibration ([C462](../claims/Yin_C_A0462_v1.md#decision-proved), [Ope26a/Yin_U001](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001), [Ope26b/Yin_U001](../audits/literature/Ope26b/Yin_U001.md#ope26b-u001), [R404](../audits/reviews/Yin_R_A0404_v1.md#c462-and-a0006-completion-finding)).**
   The witness matrices \(A_m\in M_{2d+1}(\mathbb Z[G_D])\) (\(m\ge 1\)) satisfy \(\mathcal P_{G_D}(A_m)=-m k_0\theta\log 2\to -\infty\), refuting \(\mathcal P_G(B)\ge 0\) and every matrix-independent lower bound \(\mathcal P_G(B)\ge -C(G,k)\).
   However, every \(A_m\) is invertible in \(M_{2d+1}(\mathbb Q[G_D])\), hence satisfies \(\mathcal P_{G_D}(A_m)>-\infty\) individually, and its canonical reduced lifts obey two-sided logarithmic scaling
   \[
    -\theta\log\bigl(\|A_m\|_{\ell^1}+1\bigr)
    <\mathcal P_{G_D}(A_m)
    \le -c_1\log\bigl(\|A_m\|_{\ell^1}+1\bigr).
   \]
   Thus any candidate lower bound \(-F(k,\|B\|_{\ell^1})\) in (2) across general discrete groups must grow at least as fast as \(c\log(\|B\|_{\ell^1}+1)\) as \(\|B\|_{\ell^1}\to\infty\) (and conditionally on `MD26`, the same holds on the finitely presented torsion-free universal group \(U\) at \(k=2\) via [C434](../claims/Yin_C_A0434_v1.md#statement)).
2. **Unconditional reduction of singular matrices to injective positive integral Gram matrices ([C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), reviewed in [R403](../audits/reviews/Yin_R_A0403_v1.md#uniform-nullities)).**
   Both in the class of all discrete groups and in the class of all torsion-free discrete groups (without assuming any Atiyah failure or rank jump), individual determinant-class finiteness \(\mathcal P_G(B)>-\infty\) for **every** square integral matrix \(B\) throughout the class is equivalent to strict positivity \(\det_{\mathcal N(G)}(T)>0\) (\(\mathcal P_G(T)>-\infty\)) for **every injective positive integral Gram matrix** \(T=W^*W\) throughout that class.
3. **Promotion from individual finiteness (1) to template-uniform lower bounds and Atiyah consequences ([C448](../claims/Yin_C_A0448_v1.md#statement), [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), [C447](../claims/Yin_C_A0447_v1.md#statement)).**
   In the class of all finitely generated discrete groups allowing torsion (unconditionally, using the order-two averaging projection), individual determinant-class finiteness (1) already forces absence of marked-space nullity jumps and uniform template lower bounds \(\inf_Q\mathcal P_Q(Y(Q))>-\infty\) for fixed word templates; contrapositively, any marked-space nullity jump anywhere in the unrestricted class automatically produces an injective positive integral Gram matrix \(T(J)\) of determinant zero (\(\mathcal P_J(T(J))=-\infty\), [C461](../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) eq. (1)).
   In the torsion-free class, individual determinant-class finiteness (1) on groups of word-problem degree \(0'\) combined with the finitely presented torsion-free strong Atiyah conjecture \(\mathsf A_{\mathrm{fp}}\) ([Yin_T_A0004](Yin_T_A0004_v1.md#contract)) already suffices to establish the full torsion-free strong Atiyah conjecture \(\mathsf A\) ([Yin_T_A0001](Yin_T_A0001_v1.md#contract)) without requiring the refuted \(\mathcal P_G(B)\ge 0\) inequality ([C448](../claims/Yin_C_A0448_v1.md#statement)).

## Changing the integer coefficients at fixed support

Fix the matrix shape and an upper bound on the number of nonzero entry and group label pairs.
[C1271](../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) gives a computable logarithmic lower bound in the coefficient norm on all groups with a locally indicable subgroup of prescribed bounded index.
It controls complex specializations by finitely many polynomial values and bounds the average loss over the embeddings of a number field in terms of height.
For a family of groups with integral rational ranks, a faster loss with a bounded number of occupied positions passes to injective square matrices on nontrivial finitely generated subgroups with finite abelianization.
The proof gives no estimate uniform in the number of positions.
See [R1222](../audits/reviews/Yin_R_A1222_v1.md#finding).

## When the size of the multiplier can be ignored

In a congruence \(MV=Y\bmod q\), assume appending \(Y\) to \(V\) increases regular rank.
For each output row, bound the number of times two left terms or two right terms meet at the same product.
Also bound the number of six-cycles through each edge on at least one of the two incidence graphs.
At fixed intermediate width [C1273](../claims/Yin_C_A1273_v1.md#decision-reviewed-two-incidence-graphs) then bounds \(q\) by a computable power of \(2+\|V\|_{\ell^1}+\|Y\|_\infty\), independently of the size and coefficients of \(M\).
The estimate limits the gain from one factor \(1/q\).
It does not control the sum of an unbounded number of losses.
See [R1224](../audits/reviews/Yin_R_A1224_v1.md#finding).

For the paired steps of [C605](../claims/Yin_C_A0605_v1.md#application-to-signed-cancellations-and-limits), allow the weight to vary over all the outgoing edges at each left vertex.
Under the balanced incidence hypotheses of [C1276](../claims/Yin_C_A1276_v1.md#decision-reviewed-vertex-weights), fix an integral right target of height \(H\) nonzero on a fixed positive fraction of the right vertices.
For each \(\epsilon>0\) and all sufficiently large alphabet sizes \(m\), outside left vertices of probability at most \(\epsilon\), the possible additive orders at each vertex divide a common integer of size \(O_\epsilon(H\sqrt m)\) for that vertex across all moduli.
On the same two lists with \(m\) letters, even varying the right coefficients among units gives a polynomial bound in \(m\) on the least common multiple if at least a fixed positive fraction of left vertices use units at each modulus.
[R1227](../audits/reviews/Yin_R_A1227_v1.md#finding) checks the conditional application, including one common exceptional pair.
This leaves open the case of very unequal frequencies and changes of the lists.

## Cyclic polynomials at high prime powers

For the fixed-size congruences of [C642](../claims/Yin_C_A0642_v1.md#raising-the-precision), even the projection equation on the kernel of the right factor can require many terms.
[C1297](../claims/Yin_C_A1297_v1.md#decision-reviewed-prefix-count) gives a fixed lift on the original group where the integral residual at precision \(p^a\) needs \(\Omega(a/\log(2+a))\) gates even allowing arbitrary cyclic polynomials with integer coefficients.
This remains true in any overgroup extending the indicated homomorphism.
For a different lift [C1298](../claims/Yin_C_A1298_v1.md#decision-reviewed-two-abelian-factors) excludes a bounded number of translated products of two abelian subgroups covering a residual diagonal with bounded coefficients, in arbitrary overgroups.
It also excludes such covers for every multiplier row without a coefficient bound.
See [R1248](../audits/reviews/Yin_R_A1248_v1.md#finding) and [R1249](../audits/reviews/Yin_R_A1249_v1.md#finding).
These choices leave open the compression cost for the best lift.

## A test using denominators

[C1272](../claims/Yin_C_A1272_v1.md#decision-reviewed-congruence-test) gives an arithmetic way to disprove uniformity.
For example it would suffice to find, at fixed size and with a bounded number of occupied positions on torsion-free groups, rational eigenvalues of integral matrices with unbounded denominators and eigenspaces of dimension bounded below by a positive constant.
The integer coefficients can be arbitrarily large.
More generally, compare two ranks at congruent tuples in (2)–(3) there.
For a fixed positive rank gap only the coefficients on the higher rank side enter the bound on the least common multiple of the moduli.
A violation forces a rank jump and unbounded loss on a fixed integral template on free products of pairs.
[R1223](../audits/reviews/Yin_R_A1223_v1.md#finding) checks this implication.
The test gives no instance of such a violation.

## Growth at a jump of matrix rank

Assume the integrated distance bound of [C1193](../claims/Yin_C_A1193_v1.md#decision-reviewed-ray-test) on all torsion-free marked groups over the rational numbers.
A failure of the uniform logarithmic bounds would then force a rank jump and a valuation by logarithmic means modulo bounded sequences.
[C1277](../claims/Yin_C_A1277_v1.md#decision-reviewed-central-values) and [C1278](../claims/Yin_C_A1278_v1.md#decision-reviewed-orbit-field) locate the possible faster growth relative to any coamenable commensurated subgroup \(H\) of the marked limit.
If the approximants are ICC and the displacement closure of \(H\) has finite index, the absolute logarithmic mean of each nonzero expression is bounded up to an additive constant along the ultrafilter by one on \(H\).
In general a finite direct power of \(H\) suffices under the same integrated distance hypothesis.
The subgroup words are evaluated at the moving markings.
These comparisons neither establish the integrated distance bound nor produce a jump.
See [R1228](../audits/reviews/Yin_R_A1228_v1.md#finding) for the central field and [R1229](../audits/reviews/Yin_R_A1229_v1.md#finding) for the nonnormal case.

### Relations on the diagonal

Under the same integrated distance assumption, [C1280 (3)](../claims/Yin_C_A1280_v1.md#decision-reviewed-diagonal-relations) tests a loss of rank at **every** positive order that occurs for a relation.
Use the minimum of the orders at the given marking and at the subgroup generated by pairing it with the limit marking.
On the square the diagonal of the relation cannot be generated by relations in the separate coordinates of at least that order, even modulo terms of strictly higher order.
If the orders on the square have a least finite positive member, then \(\operatorname{Tor}_1^{D\otimes_{\mathbb Q}D}(D_2,D_2)\ne0\), where \(D,D_2\) are the rational division closures of the limiting group and its direct square.
The obstruction uses [C1279](../claims/Yin_C_A1279_v1.md#decision-reviewed-shared-quotient), which rules out a nonzero common singular law with integrable positive logarithm for all nonempty partial sums at arbitrarily large sizes.
The operators may be unbounded and need not commute.
See [R1230](../audits/reviews/Yin_R_A1230_v1.md#finding) and [R1231](../audits/reviews/Yin_R_A1231_v1.md#finding).
Neither the least order nor vanishing of this Tor group is known here.

[C1290](../claims/Yin_C_A1290_v1.md#decision-reviewed-coordinate-pairs) allows all other coordinates in the outside coefficients of an expansion.
A class at a fixed positive order gives at least \(\binom n2\) independent classes on \(n\) copies, even over the full division ring on one side at a time.
On \(G^{(\mathbb Z)}\), where \(G\) is the marked limit, no fixed interval length suffices to generate the relations at that order.
The [review](../audits/reviews/Yin_R_A1241_v1.md#finding) checks the persistence of the two-position obstruction in the presence of the other coordinates.

In fact [C1301](../claims/Yin_C_A1301_v1.md#decision-reviewed-all-diagonals) gives \(2^n-1\) independent classes, one for every nonempty subset.
Even with arbitrary outside multipliers, each full diagonal needs relations involving all the selected positions at once if only that order and higher ones are used.
Thus no bound on the number of positions suffices on the direct sum, even allowing arbitrary permutations.
The proof uses [simultaneous embeddings of tracial ultraproducts](../claims/Yin_C_A1299_v1.md#decision-reviewed-simultaneous-inclusions) and a [bound for functions of bounded degree on subsets](../claims/Yin_C_A1300_v1.md#decision-reviewed-subset-differences).
See [R1250](../audits/reviews/Yin_R_A1250_v1.md#finding), [R1251](../audits/reviews/Yin_R_A1251_v1.md#finding) and [R1252](../audits/reviews/Yin_R_A1252_v1.md#finding).

As a result, under the same integrated distance assumption and failure of the uniform bounds, [C1291](../claims/Yin_C_A1291_v1.md#decision-reviewed-wreath-radical) forces a failure of finite generation on a single finitely generated torsion-free group \(W=G\wr\mathbb Z\).
The universal localization of \(\mathbb QW\) at matrices invertible over the actual rational division closure \(D_W\) has a radical that is not finitely generated as a two-sided ideal.
No least order is needed.
If there is a least finite order on the base radical, \(\operatorname{Tor}_1^{\mathbb QW}(D_W,D_W)\) cannot be generated by finitely many elements as a \(D_W\)-bimodule either.
[R1242](../audits/reviews/Yin_R_A1242_v1.md#finding) checks both arguments.
The finite generation needed to exclude this alternative is still open.

### What can be detected without dispersion bounds

The higher diagonal injection holds at any scale on which the rescaled relations are tight in singular law, modulo those tending to zero in measure.
[C1302](../claims/Yin_C_A1302_v1.md#decision-reviewed-conditional-normalization) excludes cancellation of unbounded summands from subalgebras orthogonal off a common part.
[C1303](../claims/Yin_C_A1303_v1.md#decision-reviewed-diagonal-expectations) applies this to the simultaneous diagonals.
Neither requires any moment of the summands.

If the image of the localization at the limit is a division ring, [C1304](../claims/Yin_C_A1304_v1.md#decision-reviewed-tight-scale) gives an alternative at a rank loss.
Either a nonzero class is detected at some such scale, or a single polynomial matrix on the approximant times the paired group has positive mass on arbitrarily many singular intervals tending to zero with gaps diverging on the logarithmic axis.
The masses can decrease with the interval index.
For rational coefficients the matrix can be integral.
These tests leave open an unbounded negative logarithmic moment carried by a vanishing amount of trace without rank loss.
See [R1253](../audits/reviews/Yin_R_A1253_v1.md#finding), [R1254](../audits/reviews/Yin_R_A1254_v1.md#finding) and [R1255](../audits/reviews/Yin_R_A1255_v1.md#finding).

### Testing finite generation at a finitely presented limit

For a fixed finitely presented group \(Q\) acting transitively on an infinite set \(\Omega\), take
\[
                       W=(G\times G)^{(\Omega)}\rtimes Q .
\]
The action in [C1306](../claims/Yin_C_A1306_v1.md#decision-reviewed-permutational-test) has finitely many orbits on pairs and gives a finitely presented torsion-free \(W\) for each finitely presented torsion-free \(G\).
Under the integrated distance bound on the rational torsion-free family, failure of a fixed template bound along torsion-free approximants converging to such a \(G\) forces the localization radical at \(W\) to require infinitely many generators as a two-sided ideal.
Here [C1305](../claims/Yin_C_A1305_v1.md#decision-reviewed-free-contraction) descends generation modulo squares to the base, allowing all conjugates by the larger group.
Even without the distance bound, a rank loss and finite generation force separated singular intervals on some fixed product of the approximants and the limit when all finite powers of the limit have the division property.
See [R1256](../audits/reviews/Yin_R_A1256_v1.md#finding) and [R1257](../audits/reviews/Yin_R_A1257_v1.md#finding).

## Subtracting terms that separate off one coordinate

Let \(x=B^\dagger\) and repeat each group element in all \(h\ge2\) coordinates.
In each entry of \(\Delta_h x\) subtract at most \(r\) products of an arbitrary affiliated operator on one coordinate and one on the remaining coordinates.
Even if the subtractions vary with the group and truncation height, a uniform bound on the resulting truncated positive logarithmic integral implies the same bound for \(x\), up to a fixed factor and additive constant.
This [estimate for generalized inverses](../claims/Yin_C_A1309_v2.md#decision-reviewed-diagonal-stability) uses only the fixed lists of coefficients and sizes, with no rank condition.
Indeed a tight scaled diagonal approximable by \(r\) such terms in measure must come from an operator approximable by \(r\) Fourier terms.
The finite coefficient maps of \(B\) and the projection off its kernel exclude that approximation at a diverging quantile of \(B^\dagger\).

If \(x\) is uniformly tight, [C1308](../claims/Yin_C_A1308_v1.md#decision-reviewed-slice-tails) shows that the residual retains at least the full leading logarithmic loss when that loss diverges.
Both assertions apply also when the mass causing divergence tends to zero.
They give no such residual with controlled integral.
See [R1259](../audits/reviews/Yin_R_A1259_v1.md#finding) and [R1261](../audits/reviews/Yin_R_A1261_v1.md#finding).

## The singular loss in a smallest failure

If either bound fails, [C1311](../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) gives a minimal matrix for that failure.
After normalizing a spanning tree and restricting to the group generated by the labels, no proper subgroup can carry the loss on even one column of \(B^\dagger\).
One can subtract a different left translate of an arbitrary affiliated coefficient on the subgroup in every entry and still detect the loss.
With the [common-algebra correction of C1310 v2](../claims/Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) this also rules out cancellation by subgroups in an ambient group whose pairwise intersections with each other and the given group are the same proper subgroup.

Write \(N_T(s)\) for the trace above \(e^s\) of \(|T|\).
For any row or column \(T\) of \(X=B^\dagger\), [C1312](../claims/Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) gives a uniform bound on
\[
                        \int_0^\infty |N_T(s)-N_X(s)|\,ds .
\]
Thus the integral of the excess of \(N_X\) over one is bounded.
Under integral ranks \(B\) is square invertible, eventually in a sequence.
The same comparison holds for every entry of \(X\) and for every fixed nonconstant rational weighting of a row of \(B\) applied to the corresponding column of \(X\).
The remaining mass below one unit of trace can still have divergent integral.
See [R1263](../audits/reviews/Yin_R_A1263_v1.md#finding), [R1264](../audits/reviews/Yin_R_A1264_v1.md#finding) and [R1265](../audits/reviews/Yin_R_A1265_v1.md#finding).

Under integral ranks, [C2946](../claims/Yin_C_A2946_v1.md#decision-reviewed-reversed-ratios) characterizes the cost of the reversed ratios by comparing two conditional quantiles of \(|B|\) on a logarithmic scale.
Without a cutoff the comparison uses the integral of the distance of the center-valued small spectral count to the nearest of zero and one.
For a fixed minimal failure, if the reversed costs of an inverse entry at every generator are simultaneously negligible along a sequence of cutoffs, some tracial state supported on the amenable radical gives \(B\) nullity at least one.
This is impossible for a group with trivial amenable radical.
[C2949](../claims/Yin_C_A2949_v1.md#decision-reviewed-conditional-row-split) gives a separate estimate without integral ranks.
If after one deletion the remaining labels fail to generate modulo the subgroup of finite conjugacy classes, split the deleted row or column into its \(m\) occupied cosets as there.
The conditional count above \(1-1/m\) has integrable excess, so the two quantiles detect at least \(1/(m-1)\) of the truncated loss up to bounded additive error.
Under integral ranks, the supremum of the reversed costs over all group elements for each inverse entry detects at least \(1/m\) of that loss up to bounded error.
[C2950](../claims/Yin_C_A2950_v1.md#decision-reviewed-separated-row) uses just the prescribed generators for every entry under integral ranks and its separation condition (1) at a single row.
For instance one can use a common marked quotient with trivial amenable radical when the other rows use only kernel labels and the chosen row uses at least two distinct images.
This test also works for changing groups with the same marked data, without any determinant bound on the kernels.

## The signed Brownian integral

[C885](../claims/Yin_C_A0885_v1.md#decision-reviewed-positive-time) bounds the signed integral after any fixed positive time uniformly in the initial marks and regularization for a fixed pencil.
[C907](../claims/Yin_C_A0907_v1.md#decision-reviewed-short-time) characterizes uniform smallness at zero and calibrates the fixed integral losses and the transcendental lamplighter pencil.
[L118](../ledger/Yin_L_A0118_v1.md) distinguishes the kernel term, the positive singular values and the arithmetic input still needed at zero.
These results do not give an unconditional bound for integral matrices at the original endpoint.

## The coefficient field in a free product

[L155](../ledger/Yin_L_A0155_v1.md#a-free-letter-in-the-analytic-and-algebraic-questions) identifies individual integral determinant class on a free product of at least two nontrivial groups with determinant class at each factor over the compositum of their minimal rank fields.
There is no torsion or integrality assumption.
[L156](../ledger/Yin_L_A0156_v1.md) gives the separate equivalence of integral and complex rank continuity on any class closed under binary free products.

[C1274](../claims/Yin_C_A1274_v1.md#decision-reviewed-free-cuts) and [C1275](../claims/Yin_C_A1275_v1.md#decision-reviewed-uniform-products) treat changing factors.
For a family of marked groups let \(K\) be the compositum of the minimal rank fields of all its marked limits, including the members themselves.
Suppose each fixed word matrix over \(K\) has only finitely many ranks on the family, as happens under a common denominator for complex ranks.
Then uniform integral bounds on every fixed list of independently chosen free factors with their separate markings are equivalent to uniform bounds over \(K\) on individual members.
The implication to the individual members needs no rank condition.
When these fields are algebraic, integral tests suffice on the members.
The same comparisons hold for uniform integrability of negative logarithms and power bounds on the positive singular mass near zero.
The [first review](../audits/reviews/Yin_R_A1225_v1.md#finding) checks the continuous remainder and power estimates on the individual blocks.
The [second review](../audits/reviews/Yin_R_A1226_v1.md#finding) checks the uniform criterion and the single-graph comparison with finitely many vertex tests without a rank condition.
The lengths of mixed words in the separate markings are fixed in the uniform test.

## A common central subgroup of arbitrary size

[C1284](../claims/Yin_C_A1284_v1.md#decision-reviewed-central-small-spectrum) compares the positive small singular mass of each fixed integral matrix in a central amalgam with a power and the small singular masses of finitely many matrices over the individual vertices with the indicated central coefficients.
For instance suppose that the elements of finite conjugacy class of a group are central and rational matrix ranks have a common denominator.
Taking free products of copies of the group over its center then preserves individual determinant class in both directions.
No change of coefficient field is required in this example.
The proof uses [free rows with varying scalar representations](../claims/Yin_C_A1283_v1.md#decision-reviewed-uniform-representations) and the [estimate at a moving scale](../claims/Yin_C_A1282_v1.md#decision-reviewed-moving-scales).
See [R1232](../audits/reviews/Yin_R_A1232_v1.md#finding), [R1233](../audits/reviews/Yin_R_A1233_v1.md#finding) and [R1234](../audits/reviews/Yin_R_A1234_v1.md#finding).

[C1285](../claims/Yin_C_A1285_v1.md#decision-reviewed-commuting-copies) instead uses commuting copies of the vertices with the given central subgroup identified throughout.
For fixed input words the comparison is uniform over the groups and identifications, even at almost every character before integration.
It applies when the common rank denominators on these products have subexponential growth along a subsequence in the number of copies, with no bound common to the family.
It transfers uniform negative logarithmic moments, their uniform integrability and power bounds.
If the vertices and their quotients by the identified subgroup are torsion-free, failure of this denominator condition would itself imply a divergent matrix on some torsion-free group by C1114.
The [review](../audits/reviews/Yin_R_A1236_v1.md#finding) includes the role of the two scalar fields and the return to fixed integral templates.
Lower bounds on the commuting products are still needed to obtain lower bounds this way.

### Conditioning on central characters

For any group and any finitely generated free abelian central subgroup, [C2916](../claims/Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) gives \(\mathcal P_G(B)\ge0\) if the conditional spectral law of \(B^*B\) has finite support on a set of positive Haar measure.
The number of points then agrees almost everywhere, and the weights are rational constants on the roots of each irreducible factor over the Laurent field.
For torsion-free groups this also gives integer rank and a power bound for the mass of small positive singular values, with exponent allowed to depend on the input.
If the finite support hypothesis fails, the conditional supports are infinite almost everywhere, with geometric mean of their transfinite diameters at least one and of their ordinary diameters at least four.
These inequalities alone do not control the mass near zero.
For finite conditional Brown laws of a nonnormal input, the comparison for an integral matrix polynomial requires equality of the regular and integrated ranks.

For torsion-free \(G\), [C2917 (5)](../claims/Yin_C_A2917_v1.md#decision-reviewed-projected-powers) gives
\[
             \mathcal P_G(B)\ge -A(k)\log(2+\|B\|_{\ell^1})
\]
when the geometric mean of the conditional spectral diameters of \(B^*B\) is at most \(4+\eta(k)\).
The number of columns \(k\) determines the computable constants \(A(k)\) and \(\eta(k)>0\).
The estimate allows moving intervals and kernels.
The proof counts new cosets in successive powers up to a computable time.
For a general normal subgroup satisfying the division hypothesis on preimages of finite subgroups of the quotient, the same finite growth test transfers the loss to integral matrices on such preimages.
An amenable kernel gives a logarithmic bound under that hypothesis.

## A bound counting just the edge traversals

Assume the original determinant sign at the vertices of a graph of groups, with torsion-free abelian edge groups.
If every element with finite conjugacy orbit under each nontrivial incidence image commutes with it, and the subgroup of elements of finite conjugacy class in its centralizer is torsion-free, [C1287](../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) gives
\[
  \mathcal P_G\left(B_0+\sum_\alpha A_\alpha w_\alpha\right)
           \ \ge\ -(\log 2)\sum_\alpha s_\alpha\operatorname{rank}_{\mathbb Q}A_\alpha .
\]
Here \(B_0\) is any integral matrix over the base vertex, \(A_\alpha\) are integer matrices and \(w_\alpha\) are loops based there with \(s_\alpha\) edge traversals.
In particular central or isolated incidences in torsion-free vertices suffice.
The [height calculation](../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) gives common minimizing subspaces for metrics over the edges.
It uses the integral of the logarithm of the Euclidean norm of a primitive exterior vector, without any visibility requirement in sofic quotients.
See [R1237](../audits/reviews/Yin_R_A1237_v1.md#finding) and [R1238](../audits/reviews/Yin_R_A1238_v1.md#finding).

In the [finitely presented torsion-free examples of C1288](../claims/Yin_C_A1288_v1.md#decision-reviewed-invisible-edges), every sofic quotient kills every edge group.
The bound is uniform even in the two nonzero exponents in \(t c^r t^{-1}=c^s\) at the specified vertex and word \(c\).
These groups also have integral complex ranks, by the [reviewed argument](../audits/reviews/Yin_R_A1239_v1.md#finding).
These estimates establish individual determinant class also for algebraic coefficients.
They leave open the sign on mixed matrices and a uniform bound when the number of traversals grows.

[C1289](../claims/Yin_C_A1289_v1.md#decision-reviewed-index-cost) extends the bound when the incidence hypotheses hold on subgroups of finite indices \(q_0,q_1\) at the two ends of each edge.
Replace the cost \(\log 2\) of each traversal by \(\log 2+\tfrac12\log(q_0q_1)\), with the same coefficient rank.
By [R1240](../audits/reviews/Yin_R_A1240_v1.md#finding), for a finitely generated abelian edge in a torsion-free vertex it suffices to bound just the finite orbit sizes for conjugation by the edge image.

## Nonabelian edges and graph products

The [free sum comparison of C1292](../claims/Yin_C_A1292_v1.md#decision-reviewed-change-of-inputs) permits separate embeddings of the two algebras in a common one that agree on the base.
It compares the logarithm with that of a stack in the second realization after a single change of inputs commuting with the base.
At integral ranks, with the indicated commutant test, at most \(n(n+1)/2\) terms with free group coefficients suffice to preserve the nullity on \(n\) inputs.
[R1243](../audits/reviews/Yin_R_A1243_v1.md#finding) checks the selection and comparison.

Call integral ranks on all matrices over the given coefficient field the division property.
[C1293](../claims/Yin_C_A1293_v1.md#decision-reviewed-centralizer-edges) transfers the division property and determinant class from a group with compatible embeddings of the vertices, when the edge images are detected by the stated commutation test.
The edge groups need not be abelian.
With the finite orbit condition there are uniform loss estimates using bounded lists of additional group elements at fixed traversal lengths, as checked in [R1244](../audits/reviews/Yin_R_A1244_v1.md#finding).

For a graph product on a finite graph, [C1294](../claims/Yin_C_A1294_v1.md#decision-reviewed-graph-products) shows that the two properties on the direct product suffice when every nonidentity element of each vertex group has infinite automorphism orbit.
This includes ICC vertex groups.
For arbitrary groups one can assume the two properties on all finite direct products with repetitions.
In the rational and complex cases uniform lower bounds at fixed size and bounded coefficient sum transfer to bounded numbers of vertex letters.
The [review](../audits/reviews/Yin_R_A1245_v1.md#finding) checks in particular where repeated copies are needed.

If the compatible embeddings are into one group satisfying the determinant sign, [C1295](../claims/Yin_C_A1295_v1.md#decision-reviewed-compatible-heights) instead gives the cost \(\log 2\) per traversal and coefficient rank under its orbit and permutation condition.
This includes the centralizer test in C1293.
No rank lattice is needed there.
For example it applies to \(Y\times(*_i J_i)\) when \(Y\) times each finite direct product of the \(J_i\) with repetitions satisfies the sign.
[R1246](../audits/reviews/Yin_R_A1246_v1.md#finding) checks why only the minimizing projection has to pass between the two realizations.

[C1296](../claims/Yin_C_A1296_v1.md#decision-reviewed-mixed-logarithms) allows iteration of the determinant class and division transfers while keeping one additional direct factor fixed.
For countably many countable input groups, one two-generated overgroup of their repeated restricted product has both properties exactly when all their mixed finite products with repetitions have both.
This remains true after multiplying every test by the same arbitrary group.
The overgroup can be finitely presented if the original restricted product has a countably generated recursive presentation.
[R1247](../audits/reviews/Yin_R_A1247_v1.md#finding) covers the construction and the individual, simultaneous comparison.

## Homomorphisms faithful on the vertices

For any homomorphism of a graph group injective on each vertex, the [comparison of C1313](../claims/Yin_C_A1313_v1.md#decision-reviewed-vertex-comparison) gives
\[
  \operatorname{rk} B\ge\operatorname{rk}\rho B,\qquad
  \operatorname{rk} B=\operatorname{rk}\rho B
     \ \Longrightarrow\
  \mathcal P(B)\ge\mathcal P(\rho B)-(\log 2)\sum_\alpha s_\alpha r_\alpha .
\]
Here \(s_\alpha\) counts the edge traversals in a loop and \(r_\alpha\) is the rank of its coefficient matrix.
The constant is sharp already on the circle.
A net of such maps eventually separating every finite set gives rank convergence.
With a common rank denominator on the targets, one sufficiently late image with finite logarithm for each matrix suffices for determinant class.
This applies in particular to decreasing families of edge groups.

For compatible vertex embeddings into a common group, [C1314](../claims/Yin_C_A1314_v1.md#decision-reviewed-finite-quotients) adds finite quotient tests to the centralizer criterion for transfer of integral ranks and determinant class.
The quantitative version retains the quotient size bound.
For individual finiteness [C1315](../claims/Yin_C_A1315_v1.md#decision-reviewed-simultaneous-edges) allows intersections of arbitrarily many finite-index subgroups, and also pairs of homomorphisms agreeing at an edge under the stated mixed product assumptions.
With complex integral ranks, [C1316](../claims/Yin_C_A1316_v1.md#decision-reviewed-orbit-quotients) allows arbitrary subgroup tests in images built by successive finite and locally indicable quotients and directed unions, including elementary amenable images.
No product assumption on these images is needed, and the logarithmic assertion can still use rational coefficients.
The vertex compatibility and both incidence intersections remain essential to the argument.
See [R1266](../audits/reviews/Yin_R_A1266_v1.md#finding), [R1267](../audits/reviews/Yin_R_A1267_v1.md#finding), [R1268](../audits/reviews/Yin_R_A1268_v1.md#finding) and [R1269](../audits/reviews/Yin_R_A1269_v1.md#finding).

## A spectral test without a common realization

For free projections over any tracial von Neumann subalgebra, with traces adding to one, [C1317](../claims/Yin_C_A1317_v1.md#decision-reviewed-two-tails) gives a power bound at zero for the sum from two strict dimension inequalities at a fixed positive singular threshold.
They test a projection over the base of trace at most one half against the given projections and their complements.
If the inequalities hold with errors depending on the threshold, the logarithmic moments of the errors pass to the sum.

For \(J_1 *_H J_2\), take \(g\in J_1\setminus H\) with \(H\cap g H g^{-1}=\{e\}\) and \(g^{-1}\notin H g H\).
For any \(h\in J_2\setminus H\) and \(b_0\in\mathcal N(H)\) with bounded norm, [C1318](../claims/Yin_C_A1318_v1.md#decision-reviewed-amalgam-tails) gives
\[
             \tau\mathbf1_{[0,t]}(|g+h+b_0-z|)\le C t^\gamma
\]
uniformly on bounded sets of \(z\in\mathbb C\), with \(\gamma>0\).
No determinant or rank assumption is needed on the two vertices.
For more cosets on the second side one sufficient additional condition is injectivity of the difference of the two copies of that side's element in the double over \(H\).
The general bound then uses the two columns of exterior coefficients over \(H\) and requires both to be injective.
It transfers each positive logarithmic moment, and gives a power when both columns are bounded below.
See [R1270](../audits/reviews/Yin_R_A1270_v1.md#finding) and [R1271](../audits/reviews/Yin_R_A1271_v1.md#finding).

## Reversible operations and a single moving column

After adding two free letters, [C1319](../claims/Yin_C_A1319_v1.md#decision-reviewed-reversible-orbit) computes the determinant by three reversible operations on the columns.
For a corrected matrix \(F=(A\,;\,\pi_{\ker A})\) and width \(n\ge2\), the infimum of \(\|F U\|\) over all such words \(U\) is \(\exp(\mathcal P_G(A)/n)\).
If it vanishes, one infinite word satisfies \(\|F U_j\|\to0\) along all its prefixes \(U_j\), necessarily subexponentially in the number of scaling steps.
With \(\|U_j\|\le L\) at each prefix, the best norm across a marked family for a fixed integral template is
\[
                            L^{-D/(n-D)+o(1)} ,
\]
where \(D\) is the largest possible loss of rank in the sense of [C1320](../claims/Yin_C_A1320_v1.md#decision-reviewed-contraction-rate).
Thus the zero exponent still permits decay with continuous ranks.

On a torsion-free group [C1321](../claims/Yin_C_A1321_v1.md#decision-reviewed-correlation-descent) gives a different procedure in which the sum of squares of coefficients never increases.
In [C1322](../claims/Yin_C_A1322_v1.md#decision-reviewed-single-column) each trial moves just one column \(x\).
For a translate \(w\) of a fixed column or a nonidentity translate of \(x\), subtract a fraction \(0<\lambda\le1/2\) of the projection of \(x\) on \(w\).
Write \(\rho\) for the normalized inner product before the move.
Individual failure is equivalent to an infinite path with \(\sum\lambda\rho^2=\infty\).
Failure of a fixed-template lower bound is equivalent to unbounded such sums on finite paths over the family.
The fixed columns account for the kernel by group ring arithmetic.
[C1323](../claims/Yin_C_A1323_v1.md#decision-reviewed-binomial-products) gives an equivalent integer test using products of \(M\pm g\) and an exact formula at a cap on the squared coefficient norm.
None of these tests gives an upper bound on the accumulated cost for general torsion-free groups.
See [R1272](../audits/reviews/Yin_R_A1272_v1.md#finding), [R1273](../audits/reviews/Yin_R_A1273_v1.md#finding), [R1274](../audits/reviews/Yin_R_A1274_v1.md#finding), [R1275](../audits/reviews/Yin_R_A1275_v1.md#finding) and [R1276](../audits/reviews/Yin_R_A1276_v1.md#finding).

## Products in division rings and the role of the trace

Take an abstract division ring \(D\) with involution in which one plus any finite sum of hermitian squares is nonzero.
For a unit \(x\) let \(\lambda_D(x)\) be the supremum of \(m/r\) over finite identities
\[
          (x^*x)^r=2^m\prod_i\left(1+\sum_j u_{ij}^*u_{ij}\right)
                             \prod_l[a_l,b_l],
          \qquad m\in\mathbb Z,\quad r\ge1 .
\]
Here \(r\) is integral, the auxiliary entries range freely in \(D\) with commutators of units, and the factors in each product are ordered.
[C1324](../claims/Yin_C_A1324_v1.md#decision-reviewed-ordered-classes) and [C1325](../claims/Yin_C_A1325_v1.md#decision-reviewed-division-products) give two algebraic criteria.

* Individual finiteness over all torsion-free groups is equivalent to the following embedding property.
  Every countable torsion-free group with two conjugacy classes embeds as a group of unitaries in some such \(D\) with \(\lambda_D(x)<+\infty\) for each nonzero \(x\) in the division ring generated by the group.
* For uniform bounds on each integral template over torsion-free groups, take one countable such group containing the universal group in C413.
  The equivalent requirement is one embedding in which the upper bound is uniform for all defined nonzero evaluations of each fixed scalar rational expression at group elements, with rational constants and involution allowed.

The criteria give all the regular rational ranks and recover the exact logarithm on full matrices in the generated ring.
[C1326](../claims/Yin_C_A1326_v1.md#decision-reviewed-regularizations) uses the Promislow subgroup to exclude any augmentation term in the regularized logarithms under just the exclusion of a positive \(m\) at \(x=1\).
This gives an upper rank comparison only.
The existence of the required embeddings is unresolved.
See [R1277](../audits/reviews/Yin_R_A1277_v1.md#finding), [R1278](../audits/reviews/Yin_R_A1278_v1.md#finding) and [R1279](../audits/reviews/Yin_R_A1279_v1.md#finding).

[C1327](../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) gives the two sharp bounds for the truncated logarithmic loss of a product of contractions with prescribed singular laws.
For \(XY=\tfrac12 YX\) with affiliated units, [C1328](../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) forces
\[
              I_T(X) I_T(Y)\ge cT,\qquad
                   I_T(A)=\tau\min(T,|\log |A||)
\]
for large \(T\).
The case of the actual rational regular closure would give one fixed integral matrix with truncated negative logarithm at least \(c'\sqrt T\), omitting zero.
[C1329](../claims/Yin_C_A1329_v1.md#decision-reviewed-common-division-ring) realizes complementary orders \(\phi(T),T/\phi(T)\) for any two such nondecreasing divergent functions, with the same marked division ring with involution.
[C1330](../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) realizes the relation in the rational division closure of a faithful complex free group algebra with integral ranks on all complex matrices.
Two fixed integral matrices have the prescribed orders of negative logarithmic loss.
[C1331](../claims/Yin_C_A1331_v1.md#decision-reviewed-prescribed-subgroups) even gives exact regular traces on any prescribed finite list of finitely generated infinite-index subgroups of a free group of rank 51, by changing the marking and transporting the witnesses.
These examples have nonregular trace on the full group.
They separate local trace and global integrality tests from the trace requirement in both open questions.
See [R1280](../audits/reviews/Yin_R_A1280_v1.md#finding), [R1281](../audits/reviews/Yin_R_A1281_v1.md#finding), [R1282](../audits/reviews/Yin_R_A1282_v1.md#finding), [R1283](../audits/reviews/Yin_R_A1283_v1.md#finding) and [R1284](../audits/reviews/Yin_R_A1284_v1.md#finding).

## Multiplicative and additive commutators

For a discrepancy \(A_0 B_1=\lambda B_0 A_1\) between two embedded copies of each factor, [C1333](../claims/Yin_C_A1333_v1.md#decision-reviewed-intermediate-groups) uses the two intermediate intersections and the four copies of the same subgroup.
At \(|\lambda|\ne1\) the [positive map bound of C1332](../claims/Yin_C_A1332_v1.md#decision-reviewed-positive-maps) forces the product of truncated negative logarithmic losses to be at least linear in depth for every pair of injective parts on the respective double cosets.
This applies to injective bounded factors and also under the specified bounds on subgroup columns for square-integrable factors.
For finite supports [C1334](../claims/Yin_C_A1334_v1.md#decision-reviewed-balanced-products) rules out any scalar other than a root of unity, even over \(\mathbb C\), assuming only the two finite column injections and the support conditions.
The proof exchanges adjacent pairs of labels on a rectangle without requiring a simultaneous embedding of all the copies.
See [R1285](../audits/reviews/Yin_R_A1285_v1.md#finding), [R1286](../audits/reviews/Yin_R_A1286_v1.md#finding) and [R1287](../audits/reviews/Yin_R_A1287_v1.md#finding).

For the additive relation \(AB-BA=I\) in any finite tracial algebra of affiliated operators, [C1335](../claims/Yin_C_A1335_v1.md#decision-reviewed-heisenberg-cost) gives
\[
        \tau\min(R,\log^+|A|)+\tau\min(R,\log^+|B|)
                \ge\tfrac14\log(R/\log R)-C
\]
for a tracial state and \(R\ge3\).
In the actual rational regular closure this would give a single integral matrix with divergent negative logarithm.
In an abstract division ring with the specified involution the same shift calculation gives an infinite product supremum directly.
[C1336](../claims/Yin_C_A1336_v1.md#decision-reviewed-weyl-division-ring) attains the logarithmic order on the dyadic pair of [Thom and Wang](../audits/literature/TW26/readme.md#unaudited-discovery-overview) and bounds both logarithmic tails by \(O(1/R)\) on each nonzero element of their Weyl division ring.
See [R1288](../audits/reviews/Yin_R_A1288_v1.md#finding) and [R1289](../audits/reviews/Yin_R_A1289_v1.md#finding).

There is a strict distinction between the two product tests in general tracial division rings.
[C1337](../claims/Yin_C_A1337_v1.md#decision-reviewed-free-adjoints) adjoins adjoints by one bounded similarity and controls both tails on the resulting division ring.
[C1338](../claims/Yin_C_A1338_v1.md#decision-reviewed-residue-lift) lifts the formula for ranks of stacked matrices over division rings from a common residue setting, with completeness needed only in the scalar field.
[C1339](../claims/Yin_C_A1339_v1.md#decision-reviewed-weyl-valuation) uses this to embed the Weyl pair with its adjoints into a formal deformation with a valuation.
[C1340](../claims/Yin_C_A1340_v1.md#decision-reviewed-separated-products) gives a faithful complex free group algebra with integral ranks in which the division closure excludes every positive exponent at the identity, yet a single other element has unbounded product ratios.
Each matrix has finite absolute logarithmic moments below order one off the kernel, and one injective integral matrix has loss of order \(\log R\) up to depth \(R\).
The trace is nonregular.
The separation under the full two-conjugacy-class hypotheses and both original torsion-free questions remain open.
See [R1290](../audits/reviews/Yin_R_A1290_v1.md#finding), [R1291](../audits/reviews/Yin_R_A1291_v1.md#finding), [R1292](../audits/reviews/Yin_R_A1292_v1.md#finding) and [R1293](../audits/reviews/Yin_R_A1293_v1.md#finding).

## Bounded inverses and geometric sums

When every finite set has available arbitrarily many free Haar unitaries free from it, [C1341](../claims/Yin_C_A1341_v1.md#decision-reviewed-bounded-rank) shows that the regular rank is the least normalized Sylvester matrix rank giving full rank to the matrices with bounded inverses.
On the bounded part of the actual regular closure the rank is unique.
Every ring from there to the full regular closure is simple and still has this uniqueness.
A nonregular example retains all three properties with an infinite negative logarithmic integral for one injective integral matrix.
Thus a smaller rank on the bounded part need not detect that loss.
See [R1294](../audits/reviews/Yin_R_A1294_v1.md#finding).

For a family of bounded positive injective \(A\) with common norm bound and tracial states, put
\[
  \Delta=\lim_{s\to\infty}\sup_A\tau(\log^- A-s)_+ .
\]
For \(a>0\) the inverses of sums of \(N\) free copies of \(A^{-1}\) with weights \(1,e^{-a},\ldots,e^{-a(N-1)}\) are bounded.
By [C1342](../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) the largest atom at zero in a limiting law with \(N\to\infty\) and varying input is exactly \(\min(1,\Delta/a)\).
For a single \(A\), the inverses tend to zero in norm if the negative logarithmic integral is infinite and have an injective strong limit otherwise.
Equivalently the equation \(Y-e^{-a}UYU^*=A^{-1}\) has an affiliated solution exactly in the finite case when \(U\) is a free Haar letter.
See [R1295](../audits/reviews/Yin_R_A1295_v1.md#finding).

[C1343](../claims/Yin_C_A1343_v1.md#decision-reviewed-integer-columns) realizes the free mixing with a dyadic matrix on two extra letters.
For an integral test \(B\) pad the input size to a power of four by an identity block and call the result \(C\).
At each time take \(L_j=hP_j-U P_{j+1}\) with \(P_0=2^m I,\ P_N=0\).
Over all integral \(P_j,Q_j\) on the enlarged group, use the sum of the squared coefficient norms of \(CL_j\) and \(L_j-C^* Q_j\).
A uniform lower bound for \(\mathcal P(B)\) at fixed size and bounded coefficient sum holds exactly when some power of two \(h\ge2\) forces this sum to be at least \(h^2 4^m/2\) over the family at every length and every \(m\ge0\).
If the bound fails then the infimum of the ratio to \(h^2 4^m\) is zero for every \(h\).
This gives a finite trial for a failure at each fixed \(h\), leaving the quantifier over \(h\) and both torsion-free questions unresolved.
See [R1296](../audits/reviews/Yin_R_A1296_v1.md#finding).

## Arbitrary edge groups in a hierarchy of extensions

For a sequence of positive metrics, compare logarithms of compressed volumes modulo bounded sequences.
Even though the resulting ordered group need not be complete, [C1344](../claims/Yin_C_A1344_v1.md#decision-reviewed-ordered-volumes) gives a finite flag of maximizing subspaces whenever the possible dimensions form a finite list and the addition maps have bounded logarithmic costs.
For each measurement the weighted sum of its ranks on that flag bounds its gain in logarithmic volume from below.
[C1345 v2](../claims/Yin_C_A1345_v2.md#decision-reviewed-logarithmic-incidences) uses the flags to prove determinant class for graphs whenever the filtrations agree at the incidences and each vertex has determinant class and a rank denominator.
Neither a common ambient realization nor the determinant sign is needed.
The sequence version requires every label sequence in the designated vertex ring, including on paths of length zero.
See [R1297](../audits/reviews/Yin_R_A1297_v1.md#finding), [R1299](../audits/reviews/Yin_R_A1299_v1.md#finding) and [the obstruction to dropping this requirement](../audits/reviews/Yin_R_A1298_v1.md#a-necessary-qualification-in-the-moving-assertion).

Use complex coefficients.
Let \(\mathcal R\) be generated from locally indicable groups and finite groups by graphs of groups with arbitrary injective edge maps, directed unions of subgroups and extensions.
In an exact sequence with quotient in \(\mathcal R\) and integral ranks on the total group, [C1346](../claims/Yin_C_A1346_v1.md#decision-reviewed-logarithmic-extensions) proves that determinant class on the kernel is sufficient and necessary.
Agreement at a subgroup then holds exactly when it holds at its intersection with the normal kernel inside that kernel.
If one starts the quotient construction with locally indicable and torsion-free elementary amenable groups instead, integral ranks on the kernel suffice for both conclusions.
This includes the entire resulting class by taking the kernel trivial.
See [R1300](../audits/reviews/Yin_R_A1300_v1.md#finding).

[C1347 v2](../claims/Yin_C_A1347_v2.md#decision-reviewed-tree-products) gives individual determinant class for arbitrary graphs of virtually locally indicable groups, even with no common bound on the indices.
It also gives this for actions on finite products of trees with uniformly bounded finite tuple stabilizers, including permutations of the factors.
The [more general hypotheses](../claims/Yin_C_A1347_v2.md#statement) allow infinite stabilizers and a denominator bound varying with the vertex of the first tree.
A common multiple used to bound denominators must be positive.
See [R1302](../audits/reviews/Yin_R_A1302_v1.md#finding) and [the cyclic free product in R1301](../audits/reviews/Yin_R_A1301_v1.md#the-common-multiple-in-conclusion-3).
These results leave the individual question on general torsion-free groups open.

## Uniform bounds on products of trees

[C1351](../claims/Yin_C_A1351_v1.md#decision-reviewed-bounded-displacements) gives a uniform lower bound while the groups, trees, labels and coefficients vary.
Let \(G\) act on a product of \(l\) simplicial trees by isomorphisms and permutations of the factors, with a locally indicable subgroup of index at most \(d\) in each vertex tuple stabilizer.
Give each row and column of \(B\in M_k(\mathbb ZG)\) points \(y_a\) and \(x_b\) in the product so that every support label \(g\) at \((a,b)\) satisfies \(\operatorname{dist}(y_a,g x_b)\le D\) in the sum metric.
For at most \(u\) occupied pairs of positions and labels,
\[
                 \mathcal P_G(B)\ge -C_{l,d,k,u,D}\log(2+\|B\|_{\ell^1}).
\]
In a graph of groups with this index bound at the vertices, it suffices to bound the number of edge traversals in each based loop.
There is no bound required on the vertex letters or restriction on the injective edge homomorphisms.
The constant is existential and may depend on \(D\).
See [R1306](../audits/reviews/Yin_R_A1306_v1.md#finding).

For complex coefficients the cost includes the absolute logarithms of the nonzero values of finitely many integer polynomials in the real and imaginary parts.
[C1348](../claims/Yin_C_A1348_v1.md#decision-reviewed-uniform-rank-loci) turns such estimates into finitely many algebraic tests for rank drops.
[C1349](../claims/Yin_C_A1349_v1.md#decision-reviewed-moving-regular-ring) then transports regular rings and their subgroup rings with moving coefficients.
[C1350](../claims/Yin_C_A1350_v1.md#decision-reviewed-point-subgroups) forces the maximizing subspaces at each incidence to agree over the edge even when each coordinate has its own point.
This allows induction on the number of factors since one representative for a vertex in the first tree can move points arbitrarily far in another tree.
See [R1303](../audits/reviews/Yin_R_A1303_v1.md#finding), [R1304](../audits/reviews/Yin_R_A1304_v1.md#finding) and [R1305](../audits/reviews/Yin_R_A1305_v1.md#finding).
Both questions for arbitrary torsion-free groups remain open.

## Pairs of lifts and ordered products

Let \(K\) satisfy the integral determinant inequality and take two lifts \(g,h\) inducing the same automorphism on \(K\).
Suppose the torsion-free quotient is generated by their distinct nonidentity images and satisfies either marked hypothesis of [C1526](../claims/Yin_C_A1526_v1.md#statement).
For example, a locally indicable subgroup of index at most five suffices.
For arbitrary rectangular Gaussian integer group matrices \(A_s\) over \(K\) and \(|\alpha|,|\beta|\ge1\),
\[
                    \mathcal P_\Gamma\Big(\sum_s A_s(\alpha g+\beta h)^s\Big)\ge0 .
\]
[C1534](../claims/Yin_C_A1534_v1.md#decision-reviewed-common-action) computes the rank by cyclic substitution.
[C1542](../claims/Yin_C_A1542_v1.md#decision-reviewed-cycle-sign) proves the sign and a version with varying actions along a cycle.
The [choice of row and column parts](../claims/Yin_C_A1540_v1.md#statement) and [diagonal comparison](../claims/Yin_C_A1541_v1.md#statement) allow singular coefficients and fractional ranks.

Putting paths of lengths zero, one and two in one block with distinct successive binomials gives a different result.
For \(A+I(x+2y)+B(x+y)(x+2y)\) on a pair mapping to the standard basis of \(\mathbb Z^2\), [C1543](../claims/Yin_C_A1543_v1.md#statement) gives a sharp positive logarithmic lower bound if the integral end coefficients satisfy \(A^2=0\) or \(B^2=0\).
With \(A^3=B^3=0\), [C1545](../claims/Yin_C_A1545_v1.md#statement) shows that testing injective instances with the specified commuting determinant and entries of \(A,B\) bounded by three suffices for both torsion-free questions.
[C1546](../claims/Yin_C_A1546_v1.md#statement) realizes arbitrary scaled negative logarithm profiles with one fixed pair and bounded row and column sums, at increasing matrix sizes.
[C1549](../claims/Yin_C_A1549_v1.md#statement) gives nonnegativity when one coefficient has cube zero and square of rank at most one, assuming independent heights on the subgroup generated by \(x^{-1}y,yx^{-1}\).

## Matrices on ordered products

Suppose a torsion-free pair \(u,v\) has independent heights to \(\mathbb Z^2\) and no nonzero powers commute.
For matrices on \(u^i v^j\), [C1550](../claims/Yin_C_A1550_v1.md#statement) proves both finiteness and the integral sign whenever the smaller of the two one-variable coefficient ranks is at most two, including arbitrary two by two matrices.
[C1551](../claims/Yin_C_A1551_v1.md#statement) embeds arbitrary inputs of identity augmentation into the exponent square \([-2,2]^2\) with both coordinate restrictions equal to the identity and commuting determinant one.
By [C1552](../claims/Yin_C_A1552_v1.md#statement) it suffices to test injective matrices \(I+A D\) with that determinant, where \(A\) has entries \(0,\pm1\) and \(D\) is diagonal with entries among sixteen translates of \((u-1)(v-1)\).
For the further marked quotient onto \(\mathbb Z\wr\mathbb Z\), [C1556](../claims/Yin_C_A1556_v1.md#statement) proves the integral sign on ordered matrices of size three.
[C1557](../claims/Yin_C_A1557_v1.md#statement) preserves this quotient in the tests and removes all coefficient ranks \(\operatorname{rank} A\le3\).
[C1559](../claims/Yin_C_A1559_v1.md#statement) also gives finiteness of the integral off zero for all polynomial matrices in one such ordered matrix, including singular evaluations.
[C1563](../claims/Yin_C_A1563_v1.md#statement) proves the sign for a Gaussian integer polynomial acting injectively on the image of another polynomial.
[C1564](../claims/Yin_C_A1564_v1.md#statement) gives the uniform bound zero for all scalar Gaussian integer polynomials of that matrix, including roots cutting through a Jordan chain.
[C1568](../claims/Yin_C_A1568_v1.md#statement) proves the same bound for every rectangular Gaussian integer polynomial matrix in this one matrix, and for polynomial matrices in \(I+A D\) above through constant rank three.
The general torsion-free questions remain open.

## All polynomial matrices in one operator

For \(X\) in the logarithmic ring of a finite tracial algebra, [C1566](../claims/Yin_C_A1566_v1.md#statement) gives finiteness of the integral off zero for all Gaussian integer polynomial matrices in \(X\) exactly when it holds for scalar polynomials.
For a uniform bound without any restriction on the coefficients or degrees, [C1567](../claims/Yin_C_A1567_v1.md#statement) gives an exact two by two test.
If these matrices have a common finite lower bound, the infimum over all rectangular matrices of rank \(q\) before evaluation is \(q\) times the scalar infimum.
The [normal example](../claims/Yin_C_A1567_v1.md#scalar-tests-do-not-suffice) separates the uniform scalar and matrix bounds for general \(X\).
These tests concern a single operator and do not compare unrelated group generators.

## Cancellation in group lists

For several lists with a common input over the base of an HNN extension, [C1572](../claims/Yin_C_A1572_v1.md#statement) bounds the number of active addresses even when labels and address differences repeat.
In the integer rank case the bound is \(a(1+b)\) under either the order condition or the full scalar rank condition there.
Here \(a\) is the rank of the first stack and \(b\) is bounded by the input width.
[C1574](../claims/Yin_C_A1574_v1.md#spread-over-label-cosets) shows that the specified exponential precision on a target spread over many cosets would force a large negative logarithm on a free pencil with bounded numbers of rows, columns and letters.
[C1573](../claims/Yin_C_A1573_v1.md#statement) keeps the original coefficient entries in this selection.
The entries can still be complicated products, and the argument does not estimate an input already involving the stable letter.

## Finite tests in the kernel

Take an extension by a subgroup of an arbitrary product of free groups.
For a fixed matrix expression \(X\) and a positive rational \(\delta\), [C1582](../claims/Yin_C_A1582_v1.md#decision-reviewed-exact-kernel-tests) and [C1583](../claims/Yin_C_A1583_v1.md#decision-reviewed-finite-full-integral) give a computable list of kernel matrices \(T\) and a constant \(C\).
Use only tests whose displayed words all belong to the kernel.
If the positive rank differences for the designated pairs of used matrices are at least \(\delta\), the rank of \(X\) is given by the finite rule there and
\[
        L_+(X)+L_-(X)\le C\left(1+\sum_{T\ {\rm used}} L_-(T)\right).
\]
There is no rank hypothesis on the target and no global denominator required on the kernel.
[C1584](../claims/Yin_C_A1584_v1.md#decision-reviewed-residual-series) supplies the effective compact family, also for subgroups of products of right-angled Artin groups with a given color bound.
For integral input of bounded size and coefficient sum, a grid and a uniform lower logarithmic bound on the used tests suffice for the corresponding uniform bounds in the extension.
For a free quotient with bounded lengths in a free basis, [C1577](../claims/Yin_C_A1577_v1.md#decision-reviewed-free-coefficient-tests) gives the comparison of negative logarithms truncated at a common depth.
[C1587](../claims/Yin_C_A1587_v1.md#decision-reviewed-linear-loss) gives the comparison at every common depth throughout the families above.
If the used differences below \(\delta\) are at most \(e\), the rank error and the mass to discard from the largest absolute logarithms are both at most \(Ce\), after choosing the list and constant there.

For arbitrary locally indicable quotients [C1588](../claims/Yin_C_A1588_v1.md#decision-reviewed-fixed-logarithmic-tests) gives the comparison at every depth with fixed logarithmic tests and an additional loss controlled by one rank difference on the whole group.
Increasing only the kernel rank tests and tightening their tolerance forces this loss below any prescribed positive accuracy.
With a common denominator throughout the kernel the loss vanishes.
[C1589](../claims/Yin_C_A1589_v1.md#decision-reviewed-projection-traces) also gives the whole integral on central summands of the rank closure of the kernel where every nonzero scalar projection has relative trace at least \(\delta\).
The same constant and tests apply to the sum of those summands, independently of their weights and number.
[C1590](../claims/Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) gives the same comparisons pointwise for ranks and logarithmic integrals conditioned on any central algebra contained in the kernel von Neumann algebra.
With the full invariant center in the kernel, a uniform bound on the scalar nilpotence index of the complex regular closures suffices for transfer of both determinant assertions.

## Subgroups with finite abelianization in bounded word balls

For a finite marking and radius \(l\) take the subgroup \(P_l\) generated by all subsets of the ball whose evaluations generate subgroups with finite abelianization.
It still has finite abelianization.
At bounded scalar nilpotence [C1591](../claims/Yin_C_A1591_v1.md#decision-reviewed-central-word-ball) computes a radius for all central supports needed in a fixed expression.
[C1592](../claims/Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) gives a computable radius and a finite list on \(P_l\) controlling both clipped logarithmic integrals at every common depth.
This also applies at a fixed ordinary rank denominator over the chosen coefficients.
The estimates transfer uniform negative logarithmic moments of orders \(0<\alpha\le1\) from such subgroups.

For arbitrary marked groups [C1593](../claims/Yin_C_A1593_v1.md#decision-reviewed-one-row-radius) gives the comparison after discarding a prescribed mass, assuming approximate grid agreement on finite rank tests on \(P_l\).
The logarithmic list stays fixed, though the tests used from it can change with the radius.
A positive lower bound for the nonzero increments on a fixed list of one-row rank tests on the input group determines a radius where exact agreement on the subgroup tests gives the full integral bound.
No such uniform positive lower bound has been shown for all torsion-free markings.

[C2825](../claims/Yin_C_A2825_v1.md#statement) bounds the rank of a sum of tensors by scaling the projections at the intermediate coordinate.
For a list of \(m\) operators whose nontrivial scalar combinations have rank at least \(\delta\), the alternating tensor has rank at least \(\delta^m/m!\).
Thus [C2827](../claims/Yin_C_A2827_v1.md#statement) controls the rank error for all complex coefficients from finitely many integral tests on a direct power.
[C2829](../claims/Yin_C_A2829_v1.md#a-list-independent-of-the-complex-coefficients) uses those tests on a power of the input group to bound the possible additional cost at depth \(u\) by \(C u\alpha^{1/J}\), where \(\alpha\) is the largest tested distance to the integers.

With \(P_l=1\), every nontrivial subgroup generated by a tuple of words in the ball maps onto the integers.
For this condition, for the short kernel condition and for chains of arbitrary finite height, [C2829](../claims/Yin_C_A2829_v1.md#three-radius-conditions) gives three separate equivalences.
A guarantee of individual finiteness for every fixed integral template at some radius depending on it would imply exact integer ranks and the uniform polynomial estimate for complex parameters at possibly different radii.
The converse construction in [C2824](../claims/Yin_C_A2824_v1.md#statement) uses a projection of positive trace, however small, to read a distant conjugate.
No example of the required rank failure is known here.

[C2828](../claims/Yin_C_A2828_v1.md#quotients-and-matrix-formats) and [C2830](../claims/Yin_C_A2830_v1.md#with-no-kernel-tests) give the full integral bound with only a fixed radius in the indicated formats.
For example, one column of a two-column matrix can be arbitrary if the other has at most two terms per entry.
The group generated by all the labels need not be locally indicable.

[C2835](../claims/Yin_C_A2835_v1.md#tests-against-a-model) reduces the missing estimates to upper bounds on ranks.
Given \(P_l=1\) and a locally indicable group with the same word answers through a computable length \(l\), it suffices to show that none of a finite list of integral matrices on a direct power has larger rank than on the model.
The lower estimates follow from finitely many moments.
This yields exact ranks and bounds for both logarithms for all values of the complex parameters.

[C2836](../claims/Yin_C_A2836_v1.md#evaluation-and-comparisons) extends the subgroup tests by [almost invariant sets of cosets](../claims/Yin_C_A2831_v1.md#statement) and [covers acting on trees](../claims/Yin_C_A2832_v1.md#statement).
The four-generator limit of [C2833](../claims/Yin_C_A2833_v1.md#statement) escapes both constructions even under iteration.
Its finite levels can hide an arbitrary two-generator perfect group below a ball of radius \(2^{n-2}\), requiring at least linearly many quotient layers in \(n\) for the indicated chain test.
Nevertheless [C2837](../claims/Yin_C_A2837_v1.md#changes-in-the-recursive-groups) proves the upper rank bounds by keeping a free group at the last level.
For each fixed expression the exact ranks and the logarithmic estimates hold for words of length at most \(2^{n-2}/l\), even in arbitrary products with the depth and substitution chosen separately in each factor.

[C2838](../claims/Yin_C_A2838_v1.md#projection-through-a-graph-product) allows identifications between sites and arbitrary permutation actions.
The key is to retain the proposed image in the coefficient algebra while eliminating each layer of graph letters.
In the recursive construction [C2839](../claims/Yin_C_A2839_v1.md#a-single-test) gives a word of length at most \(16(2^{n+1}-1)\) whose survival in a quotient of the indicated cover forces projection onto the full level group.
For an arbitrary marked group [C2840](../claims/Yin_C_A2840_v1.md#the-logarithm-bound-near-the-limit) needs only a finite list of relations of the limit in addition to the short word and subgroup tests.
[C2842](../claims/Yin_C_A2842_v1.md#moving-groups) gives exact ranks in the corresponding moving corners.
[C2843](../claims/Yin_C_A2843_v1.md#the-recursive-example) puts this limit in a strictly larger class where the estimates with tests on the original kernel hold, with no restriction on the size of the kernel.

There are restrictions on strict rank increase even outside that class.
In [C2841](../claims/Yin_C_A2841_v1.md#statement) a finite kernel column that vanishes on projection can be replaced on its projected support under the indicated local subgroup hypothesis.
A persistent increase on quotients of locally indicable groups with \(P_l=1\) at growing radii therefore requires a limiting submatrix such that both it and its adjoint have a nonzero regular kernel and neither has a nonzero finite kernel column.
[C2847](../claims/Yin_C_A2847_v1.md#statement) compares with tracial evaluations under an approximation of the quotient on finite sets.
The [unitary version](../claims/Yin_C_A2848_v1.md#statement) tolerates small rank errors on the tested relators.
The two-sided estimates apply after adjoining the model, with just an upper rank bound for polynomial matrices before that step.

For arbitrary finite sets of inputs per column, [C2844](../claims/Yin_C_A2844_v1.md#statement) gives a uniform lower bound for the full logarithmic volume in terms of column volumes at augmentation.
For a fixed label list on an amenable locally indicable group, [C2845](../claims/Yin_C_A2845_v1.md#two-comparisons) bounds the drop in \(\tfrac12\tau\log(X^*X+sI)\) from augmentation by \(C_\eta+\eta\log(1/s)\) for every \(\eta>0\), \(0<s\le1\), uniformly over independent operator coefficients with norm sum at most one.
[C2846](../claims/Yin_C_A2846_v1.md#statement) propagates the estimate through graph products with permutation actions.
The possible dependence of \(C_\eta\) on \(\eta\) still prevents passing to the required lower bound at zero.

On just three labels of \(K=\mathbb Z[1/2]\rtimes\mathbb Z\) with doubling, [C2849](../claims/Yin_C_A2849_v1.md#finite-matrices) gives a drop of order at least \(\sqrt{\log(1/s)}\) even at fixed scalar augmentation and bounded coefficient norm sum.
One fixed operator tuple with identity augmentation has an injective regular evaluation with logarithmic integral minus infinity.
The dyadic denominators are unbounded.
For the normalized system with \(M=h^2,\ h=2^k\), [C2853](../claims/Yin_C_A2853_v1.md#statement) forces a clearing exponent at least \(M-O(k)\).
The selected minor costs asymptotically \(hM/2\) binary digits in a finite rational Schur realization on a sofic overgroup, with the precise support and quotient tests there for arbitrary overgroups.

The monic pencil of [C2850](../claims/Yin_C_A2850_v1.md#statement) has a finite inverse moment at every ordinary matrix triple but diverges at the regular translations \(t,xt,(txt)^{-1}\) of \(K\).
[C2851](../claims/Yin_C_A2851_v1.md#statement) handles singular constant terms in polynomial matrices without adjoints.
[C2852](../claims/Yin_C_A2852_v1.md#statement) adjoins adjoints by one bounded similarity, with the maximal ranks of a free product.
This gives [C2854](../claims/Yin_C_A2854_v1.md#statement), where the two separate coefficient algebras have finite logarithms on all complex matrices, even with both tails after affiliated relative inverses.
The tensor product still has an injective pencil with logarithm minus infinity.

Using the [finite trace prescriptions](../claims/Yin_C_A2855_v1.md#statement), [C2856](../claims/Yin_C_A2856_v1.md#statement) gives one nine-term integral element on \(\mathbb F_2\times K\) with divergence in faithful traces agreeing with the regular trace on arbitrarily large balls.
Only the trace on the free group changes.
The regular trace gives a nonnegative full logarithm.
In [C2857](../claims/Yin_C_A2857_v1.md#statement) the generated algebra can be a factor on using four free generators, with regular restrictions on any prescribed finite collection of finitely generated infinite-index subgroups.
The nine terms are then fixed for all ball radii.
The regular law on one specific cyclic subgroup suffices to prevent divergence, and the full logarithm is nonnegative in every torsion-free regular image where \(x\) survives.

### Entropy tests for the two lower bounds

[C2858](../claims/Yin_C_A2858_v1.md#finite-observations) gives the same infima using clipped observations of a rounded Gaussian field and finitely many earlier sites in an independent random order.
At precision \(a\), the estimate uses \(J_{1/a}^\circ(B)\), the half trace logarithm of \(B^*B+I/a\) on the complement of the kernel.
The correction includes \(\tfrac12\dim\ker B\cdot\log a\), with summed traces.
The error after taking the infimum over finite pasts is at most \(3n/a\) for size \(n\), uniformly in the group.
Kernel dimension can itself be recovered by a leading limit, which still requires the order of the limits specified there.

[C2859](../claims/Yin_C_A2859_v1.md#statement) gives a finite-window code with a finite-window decoder at expected conditional entropy cost up to arbitrary positive error.
On a countably infinite group a single negative logarithm of an integral matrix, including a singular one, yields a finite Bernoulli code of strictly smaller one-site entropy by [C2860](../claims/Yin_C_A2860_v1.md#statement).
A bounded residual cost suffices because powers preserve the kernel.
A divergent logarithm gives unbounded savings for the same matrix at increasing input scales.
The encoded field need not be independent.

The [one-sided Schur test](../claims/Yin_C_A2861_v1.md#statement) controls generating observations by the product of the absolute row sums of the pivot.
A finite entropy bound alone is possible even in a two-generator finitely presented torsion-free overgroup with only trivial sofic images.
For a [free probability preserving action](../claims/Yin_C_A2862_v1.md#statement), a negative measured determinant logarithm gives a strict entropy drop over that action.
On an ergodic background, [C2863](../claims/Yin_C_A2863_v1.md#statement) gives the relative minimum formula for every finite Bernoulli alphabet.
For a Bernoulli background the strict saving can also be realized without a given environment.
These implications do not decide whether the savings at one fixed integral matrix can be unbounded on a torsion-free group.

[C2872](../claims/Yin_C_A2872_v1.md#decision-reviewed-carry-information) gives a finite test even with independent uniform output residues at every modulus.
Take the sum of six independent centered uniform variables of interval length one at each input.
For an injective matrix the same field of integer parts of the output works at every precision.
The quantity to bound is how much information earlier integer parts give about the next residue after the earlier residues are supplied.
For the singular version with every finite set of output rows independent over the reals, use the bounded noise and subtract the kernel trace times the logarithm of the modulus.
After including the entropy of the next carry and the input normalization, the comparison with the regular logarithm has an explicit error tending to zero as the number of uniform summands increases.

[C2891](../claims/Yin_C_A2891_v1.md#decision-reviewed-carry-limits) separates the earlier carries one at a time.
The sum of the limiting contributions of individual pairs costs at most the conditional entropy of the carries.
The limit of the sums can exceed this sum by an arbitrarily large amount per coordinate on torsion-free groups as the matrix size grows.
In the tree construction, a nonzero contribution from distance \(l\) requires at least a constant times \(l\) earlier carries, even when all earlier residues are given.
One may discard the small priorities when measuring the difference of the two limits.
After correction for the kernel, a bound on this difference in the two original complexity parameters would yield the uniform determinant bound.

### What the arithmetic tensor comparisons measure

For the proposed use of [the height inequality on ordinary tensor powers](../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15), the two sites have geometric price equal to the logarithm of ordinary rank at unit separation.
[C2869](../claims/Yin_C_A2869_v1.md#statement) tests the proposed replacement by regular rank.
If \(R>0\) is the summed rank, \(A\) the Euclidean coefficient norm and the required rank fraction on the \(m\)-th tensor power is at most \(e^{-m\delta}\), the optimal relative error exponent tends as \(\delta\downarrow0\) to
\[
        \log A-\tfrac12\log R-\mathcal P_G(T)/R .
\]
An enlargement permits finite support and denominators at one prescribed prime.
On one fixed torsion-free group the sparse invertible pencils in [C1222](../claims/Yin_C_A1222_v1.md#consequences) violate the proposed height bound as size grows.
At one fixed \(\delta>0\), qualitative uniformity at all bounded complexities tests continuity of ranks on the marked spaces.

For the finite places [C2868](../claims/Yin_C_A2868_v1.md#statement) expresses [the integral frame formula](../claims/Yin_C_A1203_v1.md#the-rank-losses-at-the-primes) by the initial slopes of the matrix prices.
The value differences can be uniformly arbitrarily small even after division by \(\min(1,u^\alpha)\) at scale \(u>0\), for each fixed \(0\le\alpha<1\).
Every prime contribution to the slope can stay unchanged in this last step.
[C2865](../claims/Yin_C_A2865_v1.md#statement) preserves the small spectrum with its original trace mass while providing simultaneous signed lifts over every finite modulus.
Consequently the uniform residues alone leave the real prediction loss undetermined.

[C2955](../claims/Yin_C_A2955_v1.md#decision-reviewed-tree-extension) extends an arbitrary integral matrix and retains its whole singular law as a summand, with every additional singular value at least one.
For any prescribed rational \(1\le p_0<2\), the extended matrix and its adjoint have bounded left inverses on all \(\ell^p\) for \(1\le p\le p_0\), as well as row-finite integer right inverses on all configurations.
The bounds on the degree and the left inverse norms use only \(p_0\) and the maximum number of signed terms per row or column.
A variant with fixed positions and signs multiplies the original singular values by an independent variable between \(1/2\) and \(8\).

[C2870 v2](../claims/Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) uses finite words in translations, signs, permutations and a single four-coordinate reflection.
It recovers the full regular law by coefficient matrices of direct copies and gives exact infima for the omitted-zero logarithm.
Both rectangular arrays can have only unit Smith factors at every prime.
For injective tests the remaining quantity is the logarithmic volume ratio per direct copy.
The [explicit transfer](../claims/Yin_C_A2870_v2.md#transfer-to-the-torsion-free-questions) needs a common bound across the torsion-free class, uniform in the word, the denominator and the number of copies.

On one fixed finitely presented torsion-free group [C2871](../claims/Yin_C_A2871_v1.md#decision-reviewed-equal-heights) compares two integral arrays of equal height obtained from a common word.
Their finite prices agree and their archimedean prices approach each other uniformly, even after the indicated sublinear weights near zero.
The difference of initial slopes tends to minus infinity.
The convolution sizes grow in this example, so these comparisons do not give a counterexample at bounded complexity.

[C2874](../claims/Yin_C_A2874_v1.md#decision-reviewed-copied-index) uses [the determinant tensor](../literature/pdf/Ope26j.pdf#page=97) with an extra operation.
Copy the row set indexing a maximal minor to two sites and apply the price to the resulting diagonal matrix.
At scale two the centered expression for an array \(V\) with maximal minors \(w(V)\) is
\[
             \Phi_1(V)=\log\frac{\|w(V)\|_1}{\|w(V)\|_2}.
\]
It is unchanged by a change of column basis.
For the injective signed tests it suffices to bound the increase per column under convolution for **one** choice of equally many translates of each column of each orthogonal word.
In fact [the explicit formula](../claims/Yin_C_A2874_v1.md#an-explicit-calibration-at-every-scale) at any one fixed positive scale recovers the full omitted-zero logarithm by adjoining a free incidence matrix and subtracting a known term.
The error estimate is uniform in the regularization, so the kernel term can be removed before taking the limit.

[C2919](../claims/Yin_C_A2919_v1.md#decision-reviewed-three-translates) tests whether the optimal log volumes can be recovered on a common finite input subspace, retaining the whole compressed Gram matrix for each translate.
Its auxiliary integral matrix has twice the original size, with a polynomial measurement that gives zero loss on the kernel.
Write \(S_m\) for the separate supremum at precision \(m\), \(M_{m,n}\) for the joint supremum of the mean over \(n\) free translates and \(B_m\le\log 2\) for the limit at fixed \(m\) as \(n\to\infty\).
Any two translates attain their separate optima in a common limit.
For \(n\ge2\) the excess \(M_{m,n}-B_m\) lies between \(2(S_m-B_m)/n\) and \(4(S_m-B_m)/n\).
Already at three translates the deficit \(S_m-M_{m,3}\) is at least \((1-2\sqrt2/3)(S_m-B_m)/3\).
A bound on this deficit uniform in \(m\) is equivalent to the corresponding original lower bound, including the individual quantifier.

[C2875](../claims/Yin_C_A2875_v1.md#decision-reviewed-lift-counts) shows why merely counting lifts of nonzero minors in a signed inverse can lose arbitrarily much per column on every selection, even for one boundedly invertible operator.
[C2876](../claims/Yin_C_A2876_v1.md#decision-reviewed-height-and-subsets) rules out submodularity of the price difference on balanced sets and a uniform bound on the absolute dyadic height per column by choice of translates.
[C2879](../claims/Yin_C_A2879_v1.md#decision-reviewed-weighted-lifts) shows that the lower estimate by agreement of two lifts can still lose arbitrarily much per column when sampling by absolute minor size.
The signed sums in those fibers can be much smaller than the absolute sums.

[C2880](../claims/Yin_C_A2880_v1.md#decision-reviewed-single-column) dispenses with the incidence matrix and uses one column at a time.
For a nonzero column \(q\), let \(H(q)\) be the Rényi entropy of order one half of the probabilities \(|q_x|^2/\|q\|_2^2\) on its coefficients.
For every injective input \(T\) of size \(k\) the exact formula is
\[
  \sup_{d,Q}\frac1{kd}\sum_{i=1}^{kd}
     \big(H(T^{\oplus d} Qe_i)-H(Qe_i)\big)
        = 2\log K_1(T)-2\mathcal P_G(T)/k ,
\]
where \(K_1(T)\) is the largest absolute column sum and the words may use the free product extension of C2870 v2.
To see why the two extremes agree in this formula, a small prescribed component can be dispersed over many copies.
On a fraction of the columns approaching one this determines the ratio of the absolute sums to arbitrary precision while changing the Hilbert norms arbitrarily little.
[The regularized formula](../claims/Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites) handles arbitrary kernels with the same original complexity.
A uniform bound on the corrected mean remains open.

[C2881](../claims/Yin_C_A2881_v1.md#decision-reviewed-scored-bases) tests the [scored basis formula](../literature/pdf/Ope26j.pdf#page=97) on all right translates.
For every chosen order bound, finite set of primes and relative precision, two words for the same convolution can have identical patterns of nonzero minors and the same valuations and relative unit residues there.
Their scores agree for each common choice of weights and placements on lists with bases detected at those orders.
The real mean increases can still differ by arbitrarily much along the sparse family with growing matrix size.
This leaves open the use of real magnitudes or information at all primes together.

[C2885](../claims/Yin_C_A2885_v1.md#decision-reviewed-oscillation) gives the exact remaining uncertainty **at each fixed input**.
At fixed multiplicity with at least nine coordinates the supremum of differences between matched words equals the unrestricted range of the mean of any continuous concave function of the column energies.
For the cost \(x\mapsto\tfrac12\log(x+s^2)\), take the supremum also over multiplicities.
With \(\bar z=\mathrm t(T^*T)/k\) the resulting difference is
\[
           \Omega_s=\tfrac12\log(\bar z+s^2)
                      -\tfrac1{2k}\mathrm t\log(T^*T+s^2 I).
\]
Here \(s>0\), also allowing \(s=0\) for injective inputs.
Even requiring both words to approach the same maximal mean logarithmic norm ratio at the given scale preserves this difference.
Thus estimating what remains undetermined by those finite-place data already requires bounding the original loss, with the kernel term retained as in C2885 (2).

[C2886](../claims/Yin_C_A2886_v1.md#decision-reviewed-precision) permits the precision and order at two to depend on the final denominator.
If \(2^D\) is the least clearing power, the same full oscillation remains for \(h(D)=o(D)\) relative digits through orders \(j(D)\) satisfying \(\log(1+j(D))=o(\log D)\).
If signs can be chosen separately for the extra comparisons at growing orders, one may take \(j(D)+h(D)=o(D)\).
At order one, \(D+2\) relative digits at two with no sign changes on the entries determine the actual word matrix.

### Scalars with identity coefficient three

[C2866](../claims/Yin_C_A2866_v1.md#statement) characterizes signed trinomial squares in the positive injective class with identity coefficient three and other coefficients in \(\{0,\pm1\}\).
Positivity already forces the required sign for three distinct inverse pairs forming a triangle.
The full class includes examples outside the squares.
For signed trinomials [C2867](../claims/Yin_C_A2867_v1.md#statement) shows that the translation variation of adjacent resolvent differences multiplied pointwise retains the full logarithmic loss after weighting.
For the torsion-free wreath example \(1-(1-x_0)U\), [C2895](../claims/Yin_C_A2895_v1.md#decision-reviewed-wreath-products) treats signed sums of products of left and right translates of the full resolvent, all with the same later scale.
A nonzero combined quadratic form on matrices with zero row and column sums forces an absolute sum at least of order the later trace, already on shifts \(0,1,-1\).
Even the [signed total of a two by two minor](../claims/Yin_C_A2895_v1.md#an-alternating-product) has that order.
The logarithmic determinant of this example is zero.

[C2969](../claims/Yin_C_A2969_v1.md#decision-reviewed-two-traces) shows that the combined quadratic restriction vanishes exactly when the absolute sums on this example are summable with linear weights at fixed neighboring dyadic offsets.
For three real unitaries the signed totals reduce to two traces with summable residuals.
Antisymmetric forms lose both traces.
A difference between two evaluations of a symmetric form can still retain the entire logarithmic integral.

[C2970](../claims/Yin_C_A2970_v1.md#decision-reviewed-matching-gap) gives a uniform angle on the low spectral space for every ratio of two perfect matchings of the cubic templates in C2957.
[C2971](../claims/Yin_C_A2971_v1.md#decision-reviewed-conjugation-differences) uses just the differences between a resolvent and its conjugate by such a ratio.
Three consecutive scales with a common later factor make the combined quadratic polynomial zero.
Even after signed summation in scale, upper bounds on the signed total, absolute mass or translation variation are each equivalent to the corresponding original lower bounds.
The capped weights keep the contribution of the boundary bounded also for singular inputs.

For a positive injective scalar \(3-\sum_s\sigma_s s\) with \(d\) distinct nonidentity letters in inverse pairs, [C2877](../claims/Yin_C_A2877_v1.md#decision-reviewed-negative-returns) forces a relation of negative sign in the \(\sigma_s\).
Its length is at most \(8,5,4,3\) for \(d=4,6,8,\ge10\), respectively.
For two inverse pairs [C2906](../claims/Yin_C_A2906_v1.md#decision-reviewed-seven) reduces the length to seven without injectivity.
The full form on 161 words leaves [eleven alternatives at length seven](../claims/Yin_C_A2907_v1.md#decision-reviewed-seven-lists).
[C2908](../claims/Yin_C_A2908_v1.md#decision-reviewed-six) excludes all eleven, giving length at most six, or five for equal signs.
For this two-pair class the omitted-zero lower bound is \(-4-2\log(1+\sqrt2)\) except possibly on two families, even allowing kernels.
They require opposite signs, a nonamenable support subgroup with finite abelianization, no nonempty freely reduced relation through length five, and \(a^2 b a=b^2\) or \(a^2 b^2=ba\) up to interchanging or inverting the generators.
The reduction uses the [short relations](../claims/Yin_C_A2873_v1.md#decision-reviewed-two-pair-words), [normal square](../claims/Yin_C_A2878_v1.md#decision-reviewed-normal-square) and [length-six classification](../claims/Yin_C_A2904_v1.md#decision-reviewed-opposite-triangles).
Outside these exceptions the logarithm is nonnegative if no nonempty reduced relation occurs through length five.
For either exception [C2905](../claims/Yin_C_A2905_v1.md#decision-reviewed-radius-nine) forces another relation of length at most eighteen, measured in the group defined by that exception alone.
If the shortest new relation has length eighteen, at least \(48\) sites for \(a^2b^2=ba\), or \(255\) for \(a^2ba=b^2\), must coincide with other sites on the sphere of radius nine in the quotient.
These counts concern sites, with no assertion of that many independent relations.

## Subgroup expectations and Fourier coefficients

For a locally indicable quotient and a subgroup containing its kernel, [C1596](../claims/Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) computes the support of an expected range projection by a finite join.
Under a fixed bound on scalar nilpotence, [C1597](../claims/Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) gives a computable finite list of kernel tests controlling negative logarithmic integrals after repeated subgroup expectations, positive sums and Schur complements.
In particular for locally indicable groups and Gaussian integer parameters the loss is at most logarithmic in the parameter bound for a fixed construction.
[C1598](../claims/Yin_C_A1598_v1.md#decision-reviewed-computable-least-cosets) computes the least quotient coset of a bounded transform by finitely many kernel tests without taking any Fourier coefficients as input.

For arbitrary groups [C1599](../claims/Yin_C_A1599_v1.md#decision-reviewed-negative-arrows) detects the groupoid of the kernel projection using only negative Fourier pairings on the support of a positive input.
At each positive scale where the specified negative pairings fail to generate the full input groupoid, the spectral mass is controlled by one of finitely many positive matrices with fewer terms.
Both questions reduce to the integral on the scales with full generation.

For exact kernels [C1600](../claims/Yin_C_A1600_v1.md#decision-reviewed-affine-kernels) compares a signed sum of squared affine displacements with the displacements in the row circuits.
[C1602](../claims/Yin_C_A1602_v1.md#decision-reviewed-circuit-quantiles) gives constants from fixed spectral quantiles, polynomial in the coefficient height for locally indicable groups.
By [C1604](../claims/Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) uniformity over torsion-free groups is equivalent to the conjunction of integer ranks in finite presentations and marked rank continuity.
This is necessary for the uniform logarithmic assertion.

## Selection in large finite covers

[C1605](../claims/Yin_C_A1605_v1.md#decision-reviewed-relator-flows) gives a logarithmic lower bound with arbitrary invertible homogeneous blocks of integrable logarithm under a dimension hypothesis on the relator flows of one cover.
The examples include torsion-free groups for which the least index of a subgroup admitting a nonzero character grows without bound.
[C1606](../claims/Yin_C_A1606_v1.md#decision-reviewed-triangle-quotients) gives a lower bound for three homogeneous terms with pairwise differences of infinite order whose normalized degrees map to the standard pair of any triangle group with \(1/p+1/q+1/r\le1\).
In particular this gives the nonnegative full logarithm for scalar trinomials with nonzero Gaussian integer coefficients in that class.

## Measuring the time between two observations

For the torsion-free class, [C2269](../claims/Yin_C_A2269_v1.md#decision-reviewed-delay-sum) uses the [two walks of A0009](Yin_T_A0009_v4.md#decision-reviewed-marked-walks) on sparse signed matrices in two letters.
The individual problem is equivalent to finiteness of a weighted sum of delays at growing multiplicities on each test.
The uniform problem requires a common bound at each fixed size, including the first absolute cost.
Every lower estimate uses only finite observations, and both equivalences allow fixed precision at each multiplicity.

[C2272](../claims/Yin_C_A2272_v1.md#decision-reviewed-extreme-times) rules out subexponential waiting after a trigger even on cyclic integral units and puts superlinear logarithmic depth on trace one over a fixed finitely presented torsion-free group.
Both examples use growing sizes.
The [bounded tests](../claims/Yin_C_A2274_v1.md#agreement-of-the-bounded-tests-and-failure-at-growing-multiplicity) can miss divergence on groups with torsion.
The [diagonal tests](../claims/Yin_C_A2277_v1.md#decision-reviewed-diagonal-orders) can miss divergence on smaller integral rings with a changed trace.
The [regular realization](../claims/Yin_C_A2280_v1.md#decision-reviewed-angular-changes) requires infinite support.
Neither torsion-free question has been decided.
See [S110](../strategies/Yin_S_A0110.md#next-discriminating-step-and-decision-conditions) for the remaining estimate.

## Bounding the coefficient matrices by their capacity

Collect an injective integral square input as \(A=\sum_i A_i g_i\) and put
\[
           c(A)=\inf_{V>0}\frac{\det(\sum_i A_i V A_i^*)}{\det V}.
\]
For the torsion-free class, the uniform question in (2) is equivalent to asking for a finite lower bound in terms of \(c(A)\) alone on injective inputs.
An explicit bound in either direction gives one in the other by [C2541 (10)](../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions).
The individual question in (1) can be tested on injective inputs with capacity strictly above one and with \(\dim\sum_i A_i E>\dim E\) for every proper nonzero rational subspace \(E\).
At bounded capacity there are only finitely many such coefficient tuples up to two unimodular changes of basis and deletion of zeros.
The reduction uses the [gap above one](../claims/Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) and [lattice bounds for the strict blocks](../claims/Yin_C_A2541_v1.md#decision-reviewed-finite-tuples), reviewed in [R2519](../audits/reviews/Yin_R_A2519_v1.md#finding) and [R2520](../audits/reviews/Yin_R_A2520_v1.md#finding).
It leaves the relations among the group elements \(g_i\) unrestricted.
Even on each fixed group of C755, [C2542](../claims/Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) excludes a bound proportional to the number of generator applications if all scalar integer operations are free.
Both the sizes and the scalar coefficients grow in those examples.
[The stable reduction in C2551](../claims/Yin_C_A2551_v1.md#decision-reviewed-stable-order) leaves order at most \(18\log c(A)\) using integral operations before substitution of the group letters, with no bound there on the remaining coefficients or word lengths.

## Positive matrices and the determinant of their identity coefficient

For the uniform question over all torsion-free groups it also suffices to bound the logarithm on **positive injective** integral matrices \(X\) in terms of \(D(X)=\det X_e\) alone.
[C2550](../claims/Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) bounds the remaining order by \(4(D(X)-1)\), allowing the empty matrix, with a bounded additive correction and an effective bound on the remaining coefficients.
The coefficient estimate uses [C2549](../claims/Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support), which bounds the total integral coefficient sum in terms of the summed regular trace norm for all rectangular sizes.
If \(D(X)\le2\) then \(\mathcal P_G(X)\) is zero or \(\log 2\).
At three the remaining test consists of positive injective scalars with identity coefficient three and all other coefficients in \(\{0,\pm1\}\).
The independent findings are [R2528](../audits/reviews/Yin_R_A2528_v1.md#finding), [R2529](../audits/reviews/Yin_R_A2529_v1.md#finding) and [R2530](../audits/reviews/Yin_R_A2530_v1.md#finding) for the trace norm, the positive matrices and the stable reduction respectively.
Neither general torsion-free bound follows from these reductions.

## Fixed groups, subgroup expectations and a circle derivative

For every integral word matrix the infimum over all torsion-free substitutions is already its infimum on the fixed two-generator finitely presented torsion-free group of [C2590 (2)](../claims/Yin_C_A2590_v1.md#decision-reviewed-two-letters).
This transfers the uniform question.
It does not realize an individual divergent input from an infimum.

[C2711](../claims/Yin_C_A2711_v1.md#decision-reviewed-amalgam-support) gives two further equivalent questions on the torsion-free class.
Take integral rectangular matrices \(A,J\) with the same input size and a subgroup \(H\) of the ambient group.
For the individual question ask for finiteness of the negative logarithmic integral of \(E_H(J\pi_{\ker A}J^*)\), omitting zero.
For uniformity ask for a bound in terms only of dimensions and the total absolute coefficient sum of \(A,J\).
On the graph of [C2210 (2)](../claims/Yin_C_A2210_v1.md#the-integral-questions), [C2725 (3)](../claims/Yin_C_A2725_v1.md#decision-reviewed-all-nodes) recovers four times the original negative logarithmic integral from the positive logarithmic integral of twice the first divided difference of the continuous projection at \((-1,-1)\).
[The orbit formula](../claims/Yin_C_A2729_v1.md#decision-reviewed-orbit-formula) identifies a limitation of using different cuts of that same graph.

[C2622](../claims/Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) gives divergence on a torsion-free group after adding a single rapidly decreasing coefficient with infinite support to the diagonal of an integral matrix.
That coefficient is outside the contract.
Both bounds on torsion-free groups remain open.

## A cutoff below one unit of positive mass

Write \(b_X(s)=\mathrm t\mathbf1_{(0,s]}(|X|)\), with the trace summed on the matrix diagonals.
By [C2733](../claims/Yin_C_A2733_v1.md#decision-reviewed-local-low-mass), a uniform bound at fixed complexity under \(b_X(s)\le1-\eta\) for each fixed \(s>0\) and \(0<\eta<1\) would give individual finiteness on every torsion-free group.
This condition is equivalent to local boundedness at each marking among markings of the same rank for the fixed integral matrix.
Adding continuity of all integral ranks in the marked group topology gives the full qualitative uniform question.
[C2731](../claims/Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) instead uses one coordinate of a kernel projection and continuity of injectivity for positive two by two matrices formed using uniformly bounded inverses.
These criteria leave the needed bounds open and give no effective numerical bound by compactness.

## A rank loss on doubles and a test at a limiting marking

Assume complex strong Atiyah on all torsion-free groups, which is necessary for the individual assertion.
By [C2740](../claims/Yin_C_A2740_v1.md#decision-reviewed-nested-doubles), rank continuity on doubles along increasing finitely generated edge groups is equivalent to finite generation of the smallest supporting subgroup of every element of the division closure, for all fixed base groups.
If this fails, one fixed integral square has unbounded negative logarithmic integral on the doubles.
It is injective at the finite stages and has nullity one at the limit.
The construction leaves individual finiteness undecided.
By [C2749](../claims/Yin_C_A2749_v1.md#decision-reviewed-fractions-at-the-limit), at any limit of injective integral squares of a fixed template, a nonzero limiting kernel column cannot be a sum of the indicated translates of fractions, even with unbounded inverses.
[C2750](../claims/Yin_C_A2750_v1.md#decision-reviewed-coset-kernels) gives a support restriction without either the integer rank or rationality hypothesis.
For a convergent sequence of marked groups and a fixed complex word matrix injective at every finite index, no nonzero vector in the limiting kernel is supported on a finite union of left cosets of amenable subgroups.
Under these same limit hypotheses [C2753](../claims/Yin_C_A2753_v1.md#decision-reviewed-affiliated-part) excludes nonzero affiliated kernel columns made from translated regular expressions on any finite number of amenable and locally indicable subgroups, together with arbitrary affiliated coefficients on one subgroup with rank convergence.
[C2755](../claims/Yin_C_A2755_v1.md#decision-reviewed-split-overlap) excludes nonzero square summable kernel vectors supported on finite unions of left cosets of any finite number of amenable subgroups, two locally indicable subgroups and one subgroup with rank convergence.
These are restrictions on a loss of rank and leave open the logarithm of a fixed injective matrix.

## Restriction to a finite index copy

[C2756](../claims/Yin_C_A2756_v1.md#decision-reviewed-restriction-law) would give a single divergent example if the restriction of one integral matrix to a copy of index \(d\) could be transformed as there into an alternating product of \(d\) copies of the matrix and its adjoint, together with a boundedly invertible block of negative logarithm.
A negative block alone does not give the identity.
[C2757 v2](../claims/Yin_C_A2757_v2.md#decision-reviewed-height-tails) shows that in this construction an expanding free abelian quotient would already force divergence on the kernel of the quotient map.
For the direct products in [C2760](../claims/Yin_C_A2760_v1.md#decision-reviewed-phase-asymptotics) every central phase retains the cutoff asymptotics up to the order of the small spectral mass.
Setting all central labels to the identity would retain divergence on the other factor, with no change in matrix size and no increase in total absolute coefficient sum.
[C2758](../claims/Yin_C_A2758_v1.md#decision-reviewed-repeated-restriction) imposes a simultaneous condition on finite intersections of conjugates, which [C2759](../claims/Yin_C_A2759_v1.md#decision-reviewed-orbit-cycles) uses to exclude the stated noncentral translation examples.

[C2896](../claims/Yin_C_A2896_v1.md#decision-reviewed-output-divisibility) tests whether the sparse examples of [C1222](../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) themselves can come from full restriction to an index \(d\) subgroup.
For exact equality up to invertible changes over the complex group ring, \(d\) must divide the total number of outer positions, even after embeddings into a common group, the identity augmentation, the final circuit substitutions and the tree lifts.
The original free product in its given placement forces \(d=1\) for the unmodified sparse blocks.
For the prescribed lists, the pivot minor rules out bounded input size even with \(O(d)\) extra coordinates on the restricted side.
The size argument leaves open arbitrary stabilization, and retaining only part of the small singular spectrum does not give the required isomorphism.
Neither a counterexample nor a proof of the two general torsion-free bounds follows yet.

For a different final output, [C2918](../claims/Yin_C_A2918_v1.md#decision-reviewed-cycle-costs) realizes a full restriction by invertible changes over the rational group ring at index \(nD\) with \(n\) outer positions per circuit.
The changes cancel the leading prime contribution to the loss.
This can happen even with a uniform lower singular bound on the matrix before restriction.
For \(B\) of augmentation identity and \(c\) an infinite order central element with torsion-free quotient, the unpadded input is \(B-uI_k\) with \(u^D=c\) central over the original group.
Its full logarithm is \(D^{-1}\int\log|\lambda^D-z|\,d\nu(\lambda,z)\) for the joint Brown measure of \(B,c\) of mass \(k\).
This gives zero for \(D>k\) if the first marginal lies in the closed unit disk.
On injective examples the normalized concentration integral in C2918 (4) detects unbounded loss exactly.
A sparse relation among the two phases near the singularity with first exponents in \((-D/2,D/2)\) and \(O(D/\log(2D))\) terms bounds this integral uniformly for fixed \(k\).

Under the closed disk hypothesis [C2920](../claims/Yin_C_A2920_v1.md#decision-reviewed-boundary-weights) identifies all boundary atoms in the conditional laws.
They lie on finitely many primitive relations \(\lambda^r=\xi z^a\) with \(\xi\) a root of unity and have integer multiplicities on each root when the quotient by the central subgroup is torsion-free.
After removing the exact zeros of \(\lambda^D-z\), the mass within distance \(x\) is at most \(C(k)x\) on torsion-free groups.
This is a Brown measure estimate.
For \(X=B^D-cI_k\) let \(m\) be its Brown mass at zero.
If the kernel of \(X^j\) has dimension \(m\), every subsequent power has nonnegative omitted logarithm.
If two successive powers have equal kernel dimension below \(m\), the second and all later powers have omitted logarithm \(-\infty\).

Outside the disk, [C2921](../claims/Yin_C_A2921_v1.md#decision-reviewed-phase-models) gives a bounded normal operator in the group von Neumann algebra with the absolute value of a fixed integral matrix, its two marginal laws, all joint polynomial ranks, all conditional analytic moments and the mixed moments through any prescribed smaller exponent.
Its central power difference is injective with logarithm \(-\infty\).
In a fixed larger size, dyadic matrices with the prescribed absolute value have finite logarithms tending to \(-\infty\) for the corresponding differences.
Neither construction preserves the integral hypothesis.
For the phase test alone, the order \(s\log D/D\) in the normalized loss can occur with \(s+1\) terms and all conditional analytic moments, again without integrality.

## A stationary quadratic law

For the proposed symmetric law \(X^2\sim1-(1-X)^2/8\), [C2218](../claims/Yin_C_A2218_v1.md#decision-reviewed-stationary-law) would exclude a selfadjoint matrix over the complex group ring of any group if infinitely many primes obstructed the moment equations.
At a prime where \(q=-8\) has order \(3\le r\le(p-1)/2\), absence of an obstruction through degree \(p+r-1\) requires [two polynomial solutions](../claims/Yin_C_A2894_v1.md#the-two-polynomials) of the same averaging equation.
They generate the rational function field but identify three prescribed pairs of parameters.
[C2894](../claims/Yin_C_A2894_v1.md#decision-reviewed-cyclic-moments) also gives an equivalent cyclic difference test at each degree \(p^e-1\) and a single additional equation to extend it through degree \(p^e+r-1\).
Infinitely many primes satisfy the order condition.
Whether infinitely many give obstructions remains open.

Let \(D(z)=\exp(-\sum_{n\ge1}(\mathbb E X^{2n})z^n/n)\).
For every odd prime, [C2937](../claims/Yin_C_A2937_v1.md#decision-reviewed-two-disks) shows that \(D\) is algebraic over the fraction field of analytic functions on the open unit disk exactly when some positive power has integral coefficients there.
On the closed unit disk, \(D\) is transcendental over the corresponding field at every prime except possibly two and seven.
At the good primes a group realization would give only the open disk condition.
For analytic changes fixing zero at the complex place and the thirteen primes in [C2936](../claims/Yin_C_A2936_v1.md#decision-reviewed-analytic-changes), algebraicity of the pullbacks over the meromorphic fields on the open disks forces the product of the absolute derivatives at zero below \(15/140\).
For a formal change \(Z\), [C2940](../claims/Yin_C_A2940_v1.md#decision-reviewed-formal-recovery) recovers convergence and the same bounds on \(Z\) at those primes if a nonconstant rational function of \(Z\) is meromorphic and either \(F(Z)-1\) or \(-\log D(Z)\) is analytic there, with \(F(z)=\sum_{n\ge0}(\mathbb E X^{2n})z^n\).
The second condition holds for an integral expansion of any nonzero power of \(D(Z)\).
For \(Z=c\chi\) with \(c\in\mathbb Q^\times\), \(\chi\in t+t^2\mathbb Q[[t]]\), a nonzero integer \(k\) and a simultaneous integral expansion of a nonconstant rational function of \(\chi\) and either \(k F(c\chi)\) or \(D(c\chi)^k\), this excludes the large complex derivative in [CDT25, Theorem 2.0.1](../literature/pdf/CDT25--author.pdf#page=9) if the part of \(|k|\) away from these primes is at most \(3\cdot5513062036097587007546911/35\).
In particular this excludes direct use with \(k=1\), without an assumption of convergence of \(\chi\).

## A trace in a completed group ring

An infinite [zero-trace string](../claims/Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) over a torsion-free group would supply a [completed idempotent](../claims/Yin_C_A2616_v1.md#decision-reviewed-completed-kernel) at each denominator prime with nonzero trace on some infinite-order conjugacy class.
Write \(\ell\) for the valuation of that trace.
For integral coefficients in the completion, including every odd denominator prime, [C2899 v2](../claims/Yin_C_A2899_v2.md#decision-reviewed-pfaffian-loss) forces a loss of at least \(s+v_p(t)-\ell\) on the paths of any integral approximation modulo \(p^s\), for \(s>\ell\) and sufficiently large odd path length \(t\).
This loss is unbounded at fixed precision for odd \(p\).
Separate cyclic examples also require growing denominators at two.
Neither rational vanishing nor the real norm estimates in that test exclude the string.

[C2900](../claims/Yin_C_A2900_v1.md#decision-reviewed-total-length) uses the sum of all step lengths and needs only exponential decay of the coefficients together with a nonzero class sum.
It forces a loss of at least a constant times \(n\log n\) in every sufficiently large even dimension \(n\), including at two without integrality.
On at least one component, the cardinality of every [finite action that separates the prescribed moves](../claims/Yin_C_A2900_v1.md#a-complex-of-short-total-length) must have at least this much valuation.
If the centralizer modulo the chosen cyclic group is locally finite, the preimage of that component stabilizer must contain a root of the chosen element of degree at least \(p^{c_0 n\log n}\) for some \(c_0>0\).

## Successive squares in a zero-trace string

Put \(X_i=I-T_i^2\) in the same string, with \(c=a/b\) in lowest terms, \(\delta=4\) for even \(b\) and \(\delta=1\) for odd \(b\).
For a common bound \(K\) on the absolute coefficient sums, [C2901](../claims/Yin_C_A2901_v1.md#decision-reviewed-independent-neighbors) gives
\[
             4\delta b^4\le\liminf_i\|X_i\|\le c(1+K)^2.
\]
At \(c=1/8\) this requires \(K\ge724\) for integral \(K\).
Consecutive \(X_i\) commute.
If \(4\delta b^{r+3}>c(1+K)^2\), every sufficiently late block of \(r\ge1\) steps contains an algebraically independent pair.
At that same step the powers starting at the identity remain linearly independent modulo the [specified left ideal](../claims/Yin_C_A2901_v1.md#a-stronger-test-with-a-left-ideal).
The corresponding finite-string conclusion excludes relations through any degree fixed in advance, sufficiently far from both ends.
Whether independent pairs can sustain an infinite string remains open.

[C2902](../claims/Yin_C_A2902_v1.md#decision-reviewed-two-actions) tests polynomials in the two actions of the next square on a positive matrix.
Its rational examples separate testing one matrix, using its ideal in a centralizer and restricting coefficients after passing to smaller matrices.
[C2903](../claims/Yin_C_A2903_v1.md#decision-reviewed-common-column) permits a different matrix for each nonzero finite rational column.
If \(4\delta b^{r+1}>c(1+K)^2\), each sufficiently late block of \(r\) steps must have a step \(i\) and a single nonzero column \(v\) with the following simultaneous property.
For every positive rational group matrix \(W\) with the [required coefficient rates](../claims/Yin_C_A2903_v1.md#obstruction-in-a-block) and \(Wv\ne0\), the matrices \(X_i^u W X_i^w\) for \(u,w\ge0\) are linearly independent.
Such matrices \(W\) exist at that step, and \(X_{i-1},X_i\) are algebraically independent.
The witnesses may vary between blocks.

## A real square root in the recurrence for positive Gram matrices

For the specific last link in [C2532 v2](../claims/Yin_C_A2532_v2.md#statement), even one real predecessor in a torsion-free overgroup would yield failure of both lower bounds.
The three placements of the subgroup supporting the top eigenspace can differ.
[C2882](../claims/Yin_C_A2882_v1.md#decision-reviewed-euler-characteristic) uses the intersection of the finite support kernels in eight coordinates and its image at the last coordinate.
When the two modules have finite total homology dimension, a predecessor requires the Euler characteristic of this image to be even.
The test works even when the endomorphism uses labels outside that subgroup.
In one example degree zero has dimension fourteen and degree one has dimension three.
[C2883](../claims/Yin_C_A2883_v1.md#decision-reviewed-three-marked-copies) finds Euler characteristic one for every repetition pattern when the different marked copies are independent direct factors, allowing all nine to be distinct.

For freely placed image groups the finite kernel can instead be zero.
[C2884](../claims/Yin_C_A2884_v1.md#decision-reviewed-support-descent) restricts the group elements of a proposed predecessor after compression to the common Hilbert kernel.
For some such label \(g\) outside the subgroup \(D\) generated by the placements, \(D\cap gDg^{-1}\) must be nonamenable and have unbounded syllable length.
This excludes the two canonical embeddings into the free product of two copies of \(J\) with \(z=e\).

[C2887](../claims/Yin_C_A2887_v1.md#decision-reviewed-finite-rows) removes the restriction on the overgroup when the different marked embeddings give separate free factors.
It uses finite rows annihilating the **whole Hilbert kernel**.
The row modules for seven and eight coordinates are finitely generated and are identified by deletion.
Their coinvariant dimensions are equal, whereas a predecessor would make the sum odd by the first homology of the quotient of all finite rows.
Identical embeddings may be repeated.

[C2888](../claims/Yin_C_A2888_v1.md#decision-reviewed-amalgamated-rows) also excludes a tree of amalgamated placements when each edge group contains at most one whole position at each end.
For example one may identify the diagonal subgroup across all three positions, even though its projection to each position is onto.
Varying one side of an edge separates the vertex equations, and two positions outside the edge group suffice to recover finite rows.
This leaves open the case of two whole positions in an edge group, general relations among the image groups and different markings of the same image.

[C2889](../claims/Yin_C_A2889_v1.md#decision-reviewed-orbit-tests) uses the pairs of free generators in the input for arbitrary placements.
A component of the predecessor on a double coset must mix the two blocks after augmentation.
Some label in that component gives a finite orbit under all three pairs in one quotient.
In a larger quotient that retains the tensor groups, one pair at that same label must also pass a random walk test.
If its orbit there is infinite, the support of the component must have size at least a constant times \(\sqrt\ell\), where \(\ell\) is the power in the input.
An example with singleton orbits still has no predecessor.

[C2892](../claims/Yin_C_A2892_v1.md#decision-reviewed-character-restrictions) differentiates the intertwining equation on a double coset at augmentation.
In the specified construction with two independent lists of shear generators, the intersection for some outside label must retain \(2(m-1)\) independent rational character restrictions, where \(m\) is the size of the original Gram input.
This excludes the indicated amalgams and extensions by a stable letter even if the two embedded tensor groups satisfy arbitrary relations.
[C2893](../claims/Yin_C_A2893_v1.md#decision-reviewed-shear-index) further requires finite index for the same label in each quotient retaining one or more shear lists and identifying the retained lists entry by entry.
A torsion-free extension passes both earlier label tests but fails this index requirement at every outside label.
The conditions give no exclusion when the relevant quotients and character spaces are all trivial.

[C2890](../claims/Yin_C_A2890_v1.md#decision-reviewed-odd-reduction) tests the entire upper spectral interval for sufficiently large \(\ell\).
A predecessor forces a projection of trace \(15/2\) in the matrix algebra over the reduced group algebra.
The same is true on passing to a group image in which two of the three pairs retain the indicated norm bound.
After adjoining one infinite cyclic free factor, there must even be an integral skew-adjoint scalar bounded below in the regular representation.
Equivalently the enlarged reduced algebra must contain a scalar projection taken to its complement by coefficientwise conjugation.
Its trace is \(1/2\).
The enlargement preserves torsion-freeness.
[C2909](../claims/Yin_C_A2909_v1.md#decision-reviewed-conjugate-sum) tests the stable class of \(-1\) in real \(KO_1\) and the equation \([1]=x+\bar x\) in complex \(K_0\).
Both tests are necessary on the indicated countable images.
For the existence of the skew-adjoint gap over the torsion-free class, the complex equation already suffices by passing to the direct square and then adjoining a free cyclic factor.
This does not construct an exact predecessor.
For free factors with compatible real characters [C2910](../claims/Yin_C_A2910_v1.md#decision-reviewed-permuted-factors) shows that neither unit equation can be gained by adjoining the factors with an action permuting them.
Under the hypotheses of [C394 v1](../claims/Yin_C_A0394_v1.md#decision-reviewed-band-comparison), the small projection entries with free cyclic generators suffice for a scalar projection of trace \(1/2\), yet every such projection \(\pi\) in this algebra has \(\|\pi+\bar\pi-1\|=1\).
This concerns the specified entry algebra and leaves the full original group open.
[C2911](../claims/Yin_C_A2911_v1.md#decision-reviewed-band-twists) uses all the generators of the original group under the same construction hypotheses, including the sampled voltage supports.
The lifted band and its conjugate have trace germs \(D^{-1}(1+qs)^{2n+1}\) and \(D^{-1}(1-qs)^{2n+1}\), respectively.
Their two classes and the unit are linearly independent even in any overgroup admitting a group retraction.
This excludes their integral span as a source of \(x\) in \([1]=x+\bar x\), despite the matching ordinary trace for \(D/2\) copies of the band.
[C2912](../claims/Yin_C_A2912_v1.md#decision-reviewed-assembly-twists) bounds the separate degrees of the twisted trace on the ordinary assembly image using nilpotence of the cocycle classes.
For countable torsion-free groups retracting onto a direct power, it excludes even an odd multiple of a solution in the span of the assembly image, products with a single band or conjugate factor and arbitrary remaining class, and diagonal copies on at most \(n\) coordinates.
On \(2n+1\) coordinates the alternating sum in (3) passes every one of these simultaneous trace tests for the conjugate sum.
On more coordinates its own germ is constant \(1/2\).
The equality of stable classes remains open.
[C2913](../claims/Yin_C_A2913_v1.md#decision-reviewed-characteristic-two) makes absence of the integral skew-adjoint gap over torsion-free groups equivalent to solvability of every finite subsystem of (2) and additivity over \(\mathbb F_2\).
A solution assigns one to every unit class and is invariant under group embeddings and conjugation.
Its value on any ordinary assembly class is the trace modulo two, since (6) reduces that class integrally to its trace on enough diagonal copies.
When arbitrary torsion-free overgroups are allowed, killing the difference from the unit for any one of the alternating candidates is equivalent to killing it for the original single copy.
This existence problem and the compatibility equations remain open.
[C2914](../claims/Yin_C_A2914_v1.md#decision-reviewed-scalar-jump) tests the two torus conclusions of [Ope26ak, Theorem 1.1](../literature/pdf/Ope26ak.pdf#page=1).
If the embedded Bott class vanishes, a single scalar sum of integral squares has an upper spectral tail of mass at least \(\gamma\|t\|_{\mathbb T}\) beyond twice the untwisted norm whenever the two distinguished unitaries commute up to \(e^{2\pi i t}\).
The primitive detector then gives exponential central distortion and an injective integral element whose logarithmic determinant in the central fibers is continuous and fails to be differentiable at zero.
This comparison gives a positive excess over the untwisted value, with no negative divergence.

## Integral comparisons without a support bound

For a fixed \(A\in M_k(\mathbb ZH)\) take an integer \(c\ge\max(1,\|A\|_{\ell^1})\).
[C2765](../claims/Yin_C_A2765_v1.md#bounds) tests \(\operatorname{rk}(A)\log c-\mathcal P_H(A)\) by the possible gains using the difference \(1-u\) in \(H*\langle u\rangle\), where \(u\) is a new free generator.
A gain at least \(\epsilon m\) for a fixed positive \(\epsilon\) at arbitrarily large height counts \(m\) would give individual divergence.
[C2766](../claims/Yin_C_A2766_v1.md#integer-witnesses) recovers the exact loss as an increasing limit with one prescribed group site.
For size \(k\) the exact formula uses the ordinary Gram determinant of \(k\) columns.
The single-column bounds test finiteness but can lose a factor \(k\).
The tests apply to singular inputs by including a second column in the error to account for the zero spectral space.

[C2767](../claims/Yin_C_A2767_v1.md#an-obstruction-on-a-torsion-free-group) and [C2768](../claims/Yin_C_A2768_v1.md#exponential-support-per-column) restrict efforts to pay for these logarithms by finite determinants with controlled support.
The example separating the regular and finite losses has finite logarithmic integral.
[C2769](../claims/Yin_C_A2769_v1.md#two-integral-factors) gives the necessary height gains from a proposed product identity, but the Gram version with coordinate swaps is impossible for injective inputs.
Neither the required sequence of gains nor a bound on the full dyadic sum is known in the unrestricted torsion-free case.

## Transporting the small spaces

For an injective scaled Gram identity [C2771](../claims/Yin_C_A2771_v1.md#the-scaled-gram-identity) places a divergent matrix on the intersection obtained by every inverse word.
[C2773](../claims/Yin_C_A2773_v1.md#application-to-integral-squares-and-scaled-grams) and [C2774](../claims/Yin_C_A2774_v1.md#hypotheses-on-the-action) give effective bounds instead when two order inequalities hold and the action separates the indicated points and abelian classes rapidly enough.
With bounded point multiplicities, the identity would require the finite orbit in [C2776](../claims/Yin_C_A2776_v1.md#a-necessary-finite-orbit).
With cyclic stabilizers of nonidentity elements, [C2897](../claims/Yin_C_A2897_v1.md#decision-reviewed-orbit-averages) allows a virtually abelian subgroup on which no orbit energy decay is needed.
Exponential decay in the word length outside that subgroup gives \(\mathrm t\mathbf1_{[0,e^{-t}]}(P)=O(t^{-1-\epsilon})\) for some \(\epsilon>0\) under the two order inequalities.
This proves determinant class and excludes the scaled Gram identity for [the two shears on the moving lamps](../claims/Yin_C_A2897_v1.md#moving-lamps) with any torsion-free lamp group.
Under the same cyclic stabilizer hypothesis, [C2898](../claims/Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) requires a set of support labels generating a group which is not virtually abelian.
At unbounded lengths a positive fraction of the same words must carry each selected label into its own abelian coset, with bounded growth of every fixed product of the difference set relative to its size.
[C2941](../claims/Yin_C_A2941_v1.md#decision-reviewed-moving-classes) rules out the case of only one class of nontrivial finitely generated abelian subgroups with finite \(\Lambda\)-orbit, with no restriction on the commutation of roots.
In fact the two classes coming from the left and right differences in C2898 must both have infinite orbit under the full free group.
Each finite \(\Lambda\)-orbit in these triples moves through pairwise disjoint sets under iteration, with both generators acting by the same shift of sets.
After passing to a class of minimal rank in the indicated family, different classes in the sequence have representatives with pairwise trivial intersection.
[C2942](../claims/Yin_C_A2942_v1.md#decision-reviewed-two-lengths) compares two word lengths with a bounded difference and rules out the scaled Gram identity even when these classes move.
It is enough that for each fixed nonidentity element of the forward invariant intersection in C2942 (8), every fixed positive fraction of the \(2^n\) words gives at least a positive multiple of \(2^n\) distinct images, with constants allowed to depend on the element and fraction.
This holds in particular if each such stabilizer is contained in a finitely generated infinite-index subgroup of the acting free group.
Under this condition on the support group for the two order inequalities, the small spectral mass is \(o(1/t)\), which need not be integrable.
[C2943](../claims/Yin_C_A2943_v1.md#decision-reviewed-quotient-normalization) extends the test to a torsion-free quotient by an invariant normal subgroup, with finite support of \(AA^*\) required only in that quotient.
The scaled Gram identity is impossible if a finite sum of translates of the identity coset coefficient, including that coefficient, is uniformly comparable with all its positive translates.
A finite orbit of the coefficient suffices, even without a bounded inverse.
[C2944](../claims/Yin_C_A2944_v1.md#decision-reviewed-integrable-coefficient) instead uses integrability of the negative logarithm of an average of such translates under its subgroup assumption (2).
That subgroup assumption holds for any central kernel of the quotient map.
In particular, for a torsion-free group and \(AA^*\) of finite support, one may take any invariant normal subgroup of elements with finite conjugacy class, provided the quotient is torsion-free and passes the point test on the indicated intersection.
This applies regardless of the orbits of those elements under the two automorphisms.
For periodic automorphisms of orders dividing \(p,q\), [C2947](../claims/Yin_C_A2947_v1.md#decision-reviewed-comparable-probabilities) and [C2948](../claims/Yin_C_A2948_v1.md#decision-reviewed-periodic-gram) replace fixed lengths by reduced words of comparable probability in \(C_p*C_q\).
The scaled Gram identity is impossible when the invariant intersection \(D\) in C2948 is torsion-free, the point test holds there and one of the conditions on the averaged coefficient holds.
The point test follows if the stabilizer of each nonidentity point of \(D\) lies in a finitely generated infinite-index subgroup of \(C_p*C_q\).
For a trivial kernel of the quotient map the coefficient test is automatic, and for \(p=q=2\) no support or point condition is needed.

[C2975](../claims/Yin_C_A2975_v1.md#decision-reviewed-varying-cosets) controls concentration on cosets even when the subgroup of the acting group varies with cost.
[C2976](../claims/Yin_C_A2976_v1.md#decision-reviewed-nonperiodic-points) requires a point with infinite orbit and many repetitions in an auxiliary nilpotent subgroup if a large fourth moment persists on words of bounded multiplicity at the initial label.
[C2977](../claims/Yin_C_A2977_v1.md#decision-reviewed-selected-cosets) applies this to periodic automorphisms and a positive injective Gram matrix with a finite rectangular factor over a torsion-free group.
One point of infinite orbit must have a fixed positive fraction of the words giving a vanishing fraction as many images at every sufficiently large cost.
The subgroup of points with finite orbit need not be normal.
The point can be located using the ratios from selected right cosets of this subgroup, including just one singleton position for a scalar.
The auxiliary nilpotent concentration, when needed, is only along a sequence.

[C2978](../claims/Yin_C_A2978_v1.md#decision-reviewed-acting-count) counts distinct elements of an arbitrary infinite two-generator acting group at which the compression to a common low spectral space has small mean.
If this number times the trace of the projection stays bounded, the number is of order \(t\), the trace is of order \(1/t\) at threshold \(e^{-t}\), and the walk has positive entropy rate.
[C2979](../claims/Yin_C_A2979_v1.md#decision-reviewed-actual-action) obtains this condition from finite stabilizers just at the selected ratios.
This also requires a large fourth moment on a single orbit, with no period assumptions on the automorphisms.
It excludes the scaled Gram identity for left shifts on functions decaying off finite sets, even with an additional group of commuting actions.

[C2980 v2](../claims/Yin_C_A2980_v2.md#decision-reviewed-coset-count) permits infinite stabilizers.
For each stabilizer fixing a subset of ratios pointwise, compare it with a conjugate.
If their intersection has finite index in the first, the test requires equal indices in both.
[C2981 v2](../claims/Yin_C_A2981_v2.md#decision-reviewed-inverse-mass) then bounds the spectral tail of the normalized Gram matrix in terms of the singular mass of averages on one orbit.
For square product factors the scaled identity requires a polynomial lower bound on that mass at every sufficiently large cardinality.
For rectangular factors one must subtract the actual logarithmic loss of the product of their polar partial isometries from the logarithm of the scale.
That correction can account for the entire scale already on the trivial group.
[C2982](../claims/Yin_C_A2982_v1.md#decision-reviewed-permutations) gives all positive logarithmic moments after normalization for permutations of sites satisfying the index test when finitely many sites determine each relevant function up to finitely many choices.
In this setting the scaled identity for square factors is impossible.

[C2983](../claims/Yin_C_A2983_v1.md#decision-reviewed-inverse-word) compares the nonzero spectral tails in both directions and proves equality of kernel projections when a single inverse word moves all unwanted labels outside the original subgroup.
[C2984](../claims/Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) can count exact stabilizers when the periodic coefficient labels are fixed by a finite-index normal subgroup.
It suffices that none of the listed stabilizers contain a proper conjugate.
An affine example has relative indices \(2^n\) and \(3^n\).
[C2985](../claims/Yin_C_A2985_v1.md#decision-reviewed-site-tail) handles arbitrary permutations of sites in a restricted direct sum when the additional action preserves the partition by site stabilizers.
This includes all commuting automorphisms if the lamp group admits no nontrivial homomorphism to its center.
The normalized tail bound is explicit in the number of occupied sites and the other presentation parameters.

[C2986](../claims/Yin_C_A2986_v1.md#decision-reviewed-relative-formula) gives a limit of regularized logarithmic differences even when both ordinary determinants are zero.
For an integral square \(A\) whose Gram satisfies the two-generator quadratic inequality, let \(K\) be the finite-orbit subgroup and \(Y=E_K(AA^*)\).
Under either set of hypotheses of [C2987](../claims/Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) the kernel of \(Y\) agrees with that of \(AA^*\) and
\[
           2\mathcal P_G(A)=\mathcal P_K(Y)-kD,\qquad 0\le D<\infty .
\]
The cost \(D\) is the integral of a squared norm and is defined independently of the finiteness of the two individual logarithms.
The comparison preserves the matrix size, at most squares the coefficient budget, and gives an explicit bound for \(D\) in the permutation case with the additional parameters of C2985.
It does not control the number of occupied sites by the coefficient budget.

[C2988](../claims/Yin_C_A2988_v1.md#decision-reviewed-orbit-rows) selects translates of a single row at short inverse words.
With \(m\ge2\) occupied right cosets, either a noninteger rank occurs or one obtains an injective square of size \(m-1\) whose entries are group elements minus the identity.
On a torsion-free input the first alternative would give a divergent Gram matrix on some finitely generated torsion-free group by [C1396](../claims/Yin_C_A1396_v1.md#statement).
In the other alternative [C2989](../claims/Yin_C_A2989_v1.md#decision-reviewed-row-loss) bounds the loss in passing to \(K\) by the logarithm of this one square, without any bound on site supports.
For two cosets the difference has logarithm zero by torsion-freeness.
The argument gives no occurrence of a noninteger rank and leaves the logarithm of larger squares to be controlled.

[C2990](../claims/Yin_C_A2990_v1.md#decision-reviewed-rectangular-bound) obtains a computable bound independent of the number of sites for permutations with all site orbits infinite, locally indicable lamps and any commuting action of a sofic group.
The quadratic inequality is still required.
A bounded denominator on ranks allows a rectangular test with extra rows.
[C2991](../claims/Yin_C_A2991_v1.md#decision-reviewed-two-selections) shows why a particular choice can matter even for automorphisms of orders three and two.
For the same scalar input with a bounded condition number one valid selection has logarithm zero, whereas another can carry the logarithm of any prescribed injective integer input.
Testing all such first arrays is equivalent to the original torsion-free question at each of the two levels.
For uniform bounds one fixed finitely presented universal group suffices in the construction.

[C2992](../claims/Yin_C_A2992_v1.md#decision-reviewed-independent-rows) computes the exponential rate of the small spectral mass of the mean of independent tensor copies sharing a matrix index.
At thresholds tending to zero the rate is the largest kernel trace of a scalar compression of one copy.
[C2993](../claims/Yin_C_A2993_v1.md#decision-reviewed-independent-words) applies the finite estimate when \(n\) independent copies are available at inverse word length at most \(\alpha n+b\).
For three positions with pairwise ratios of infinite order the scalar mass at zero is at most \(1/3\), with a uniform estimate on nearby cuts.
This gives a bound for moments of order \(0<q<\log 3/(\alpha\log 2)\) of the negative logarithm after normalization.
In particular \(q=1\) works for three positions on one site with torsion-free lamps, all site orbits infinite and an arbitrary commuting action of \(J\).
Under the quadratic inequality, for square integral inputs and sofic \(J\) this gives a lower bound at fixed \(d,k\).

[C2994](../claims/Yin_C_A2994_v1.md#decision-reviewed-comparison-count) reduces the estimates for restrictions to a finite family of subgroups closed under conjugation, provided logarithmic tails transfer back to the actual stabilizers.
[C2995](../claims/Yin_C_A2995_v1.md#decision-reviewed-central-returns) verifies the transfer for any commuting action of the additional group on a restricted sum of lamps with torsion-free center, when the inverse letters generate the acting group as a monoid.
This includes two generators of finite order.
The proof separates the noncentral coordinates first, then distinguishes the terms in an abelian determinant by choosing new sites.
Under the quadratic inequality the relative loss in C2987 is finite, even if both original omitted logarithms diverge.
The bound still depends on the action with its two generators and a fixed finite set of sites containing the supports of the positions.
The result excludes the exact scaled identity with equal initial projections of the polar factors in this setting.

[C3025](../claims/Yin_C_A3025_v1.md#decision-reviewed-left-translates) obtains these same bounds if every translate of the tuple of sites together with the coefficient permutation coordinate has an inverse word orbit meeting the original one.
This includes subexponential growth of the inverse monoid on the orbits of the sites.
[C3026](../claims/Yin_C_A3026_v1.md#decision-reviewed-coset-distributions) instead counts possible images of one point at a time inside a coset of the subgroup fixing the required sites.
A decrease of the sum of squared marginal probabilities gives one distribution for all the central entries, and a single translation then works for all rows.
This can hold without the tuple condition even when a noncentral site has only linear growth.
Both estimates retain the fixed action and support set in the uniformity assumptions.

[C3048](../claims/Yin_C_A3048_v1.md#decision-reviewed-successor-swap) considers the exact identity \(X=e^d U V^*,\ UU^*=aX,\ VV^*=bX\) for an injective \(X\) with \(d>0\).
The stabilizer of \(X\) acts on the two orbits of successors modulo changes of square root with integrable relative logarithm.
There is an equivariant involution interchanging the successors, and a fixed point forces the polar loss \(\eta=d\).
When \(c=b a^{-1}\) fixes \(X\), changing \(aX\) by \(c^{2n}\) costs at most \(2|n|\eta\) in the trace norm of the logarithm of the absolute relative operator.

[C3049 v2](../claims/Yin_C_A3049_v2.md#decision-reviewed-even-powers) uses a finite matrix of these translates to recover the coefficient rows on distinct right cosets of the fixed subgroup of \(c\).
An integrable left inverse forces \(\eta=d\) and bounds the relative loss.
The [zero-index example](../audits/reviews/Yin_R_A3043_v1.md#the-zero-index) shows why the distance bound in v2 also retains the single generator cost \(d\).
In the last action of C3026 with \(H_+\), allow arbitrary entries on the line and entries in a common torsion-free abelian subgroup at nonpositive heights in the coset orbit.
Under the exact identity there is a uniform bound for the relative loss to \(J\) at fixed matrix sizes, position count, scale and lower bound on the coset heights.
There is no bound required on the number of sites or on the action of \(J\) commuting with the shifts.

[C3050](../claims/Yin_C_A3050_v1.md#decision-reviewed-repeated-value) treats the last three positions of C3026 with \(H_+\) using only the quadratic inequality.
More generally, allow entries from one abelian subgroup on the line and from one torsion-free abelian subgroup at arbitrary coset heights, with at most one coset part repeated among the positions.
The columns for that part can be projected out, even if they lose rank.
One minor on the complementary space survives in a Laurent determinant at every character of the line subgroup.
The normalized Gram has a stretched exponential bound on its logarithmic tail.
The relative loss to \(J\) is uniformly bounded in terms of just \(k,w,m,d\), allowing both original logarithms to be \(-\infty\).

[C3051](../claims/Yin_C_A3051_v1.md#decision-reviewed-successive-averages) uses a lower spectral estimate on the average of \(n\) successive translates of a positive contraction \(P\) under \(\rho\).
If the mass below a fixed positive level is \(O(\exp(-c n^\epsilon))\), the tail integral for \(-\log P\) with weight \((\log(e+t))^{-\alpha-1/\epsilon}\) is controlled by one plus the tail integral for the positive part of the logarithm of \(|(\rho P)^{1/2}P^{-1/2}|\) with weight \((\log(e+t))^{-\alpha}\).
Here \(P\) is injective and \(\alpha\ge0\).
The exponent is sharp on unions of finite cycles for general positive contractions.

[C3052](../claims/Yin_C_A3052_v1.md#decision-reviewed-common-cuts) gives a common sequence of truncations with vanishing trace for changes between equal singular laws.
The relative logarithms must have finite absolute tail integral with weight \(1/\log(e+t)\), while any fixed inverse logarithmic power suffices for the starting logarithms.
The resulting product rule gives \(\eta=d\) in the exact identity if this comparison holds between the two successors.
Finite cycles show that the weight on the relative change is sharp for the general assertion on pairs.

[C3053](../claims/Yin_C_A3053_v1.md#decision-reviewed-odd-period) proves \(\eta=d\) in the exact identity for arbitrary groups of lamps with a commuting action of \(J\), subject to two hypotheses.
The element \(c=b a^{-1}\) fixes \(X\), and the restriction of \(aX\) to the subgroup of finite \(c\)-orbits has odd period under \(c\).
The second condition holds whenever every finite site cycle of \(c\) is odd.
Counting ordered sets of displacements gives exponential concentration for the average over the even powers.
A single path of length \(O(n^2)\) supplies \(n\) disjoint images of the entire support for a separate bound on the normalized Gram.
For each \(0<q<1\), the negative logarithms of \(X\) and its finite-orbit restriction under \(\Gamma\) have finite moments of order \(q\) together.
In the action with \(H_+\), arbitrary line entries and arbitrary lamps at nonpositive coset heights give a uniform bound with weight \(1/(\log(e+t))^2\) after normalization.
The bound uses only \(k,w,m,d\), without an assertion of ordinary logarithmic integrability.

[C3054](../claims/Yin_C_A3054_v1.md#decision-reviewed-two-torus-cuts) compares two singular cuts at different trace levels for a sum of torus characters with arbitrary operator coefficients.
The power bound depends only on the gap between the trace levels and the number of characters.
In particular a cut of small average mass gives small conditional mass outside an exponentially small set at lower logarithmic thresholds.
[C3055](../claims/Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) uses this bound when different blocks of translated rows share all their abelian variables.
Only the copies inside each fixed block must be independent in full.
After evaluating the common variables one can trace the product of low projections over separate factors.
This retains the scalar rate threshold of C2993 when the maximum word length is bounded by a constant times the total number of rows plus an arbitrary cost at fixed block length.

[C3056](../claims/Yin_C_A3056_v1.md#decision-reviewed-scalar-test) treats arbitrary site permutations and arbitrary commuting actions of \(J\) for lamps with torsion-free center.
Under the quadratic inequality and a positive lower bound on the finite-orbit restriction, the normalized Gram has a uniform positive range of logarithmic moment orders.
For \(m\) positions on at most \(s\) sites, test the limiting small singular mass of normalized complex sums on at most \(m\) distinct elements in the \(s\)-th power of the lamp group.
Zero limiting mass gives all positive orders after normalization and uniformly bounded loss on returning to the original omitted logarithm.
For a fixed tuple, injectivity on a finite list of supports for all nonzero coefficient vectors suffices.
Positive limiting mass for a family of torsion-free lamp groups gives fractional rank on a torsion-free marked limit, hence a single divergent integral Gram matrix on a finitely generated torsion-free group by C1396.
This alternative does not decide which case holds, and the bound in the first case still uses \(s\) and a scalar spectral threshold.

[C2996](../claims/Yin_C_A2996_v1.md#decision-reviewed-across-parts) compares the lower cuts before and after removing all cross terms between parts of any partition of the positions.
It requires a distribution on short inverse words spreading the ratios across the partition, with a separate orbit estimate for all ratios.
[C2997](../claims/Yin_C_A2997_v1.md#decision-reviewed-site-growth) uses this comparison to allow varying actions without assuming that every element is an inverse word.
Keep the torsion-free lamp center and the quadratic inequality of C2995.
At \(m\) positions using at most \(s\) sites, test a site only when some ratio is noncentral there and the stabilizer has at most \(2s^2\) conjugates.
If inverse words of length at most \(n\) reach at least \(c n^\lambda\) images at each tested site with \(\lambda>8s(m-1)\) for all large \(n\), the relative loss is uniformly bounded at common growth and presentation data.
This includes an example where a different site has just \(n+1\) images and a stabilizer containing a conjugate at infinite index.

[C3057](../claims/Yin_C_A3057_v1.md#decision-reviewed-superlinear) improves this test to growth strictly faster than linear.
More precisely, the normalized cut at \(e^{-t}\) has an exponential bound in the minimum of the tested image counts at length \(\lfloor A\log t\rfloor\), capped at two to that length.
The estimate uses the second moment within a block of \(32m^2\) rows.
[C3060](../claims/Yin_C_A3060_v1.md#decision-reviewed-lines) identifies the sites where this growth hypothesis can fail.
At each tested site let the kernel of the conjugation action on the conjugate stabilizers act on its own orbit.
Its image is either virtually cyclic or supplies a uniform quadratic lower bound for inverse images.
If the latter holds at every tested site, the cut is at most \(C\exp(-c(\log t)^2)\) for \(t\ge1\) at the same parameters.
On the exceptional orbits a single finite-index normal subgroup acts by translations on finitely many copies of \(\mathbb Z\).
[C3058](../claims/Yin_C_A3058_v1.md#decision-reviewed-quotient-pairs) instead uses an equivariant torsion-free abelian quotient with torsion-free kernel.
If each quotient value occurs at most twice and the indicated ratios have infinite orbits, the short translated square has full rank and nonnegative logarithm.
This gives an explicit relative loss independent of the number of sites in the lamp examples, even without commutation in the kernel.

[C3059](../claims/Yin_C_A3059_v1.md#decision-reviewed-three-positions) gives all positive logarithmic moments after normalization for three arbitrary positions on torsion-free lamps with any commuting automorphisms by \(J\).
Under the quadratic inequality the explicit first moment gives a bounded relative loss for the original Gram at fixed matrix sizes, tuple orbit bound, scale and site count.
This leaves the logarithm on \(K\) in the formula.
For more positions, after the first restriction in C3056 one only needs the scalar kernel test up to the largest multiplicity among the central parts on sites with many conjugate stabilizers.
If all those parts are equal, the counting proof works directly on the quotient by functions on finite orbits.
Otherwise the multiplicity is at most \(m-1\).

For a product with distinct factors [C2775](../claims/Yin_C_A2775_v1.md#two-ways-of-forcing-noninjectivity) rules out the five-state choice of coordinates.

For \(X=A^*A\) write \(P=X+\pi_{\ker A}\).
Under the gap and fixed-algebra hypotheses of [C2780](../claims/Yin_C_A2780_v1.md#integral-gram-matrices), the omitted logarithm of \(A\) is bounded below by the corresponding logarithm of its stacked coset parts minus a constant times
\[
        \sum_{a\in F}\mathrm t\log\cosh\big(\log|(aP)^{1/2}P^{-1/2}|\big).
\]
Here the coset parts are translated into the subgroup before stacking.
For conjugation by generators with a spectral gap off the invariant vectors, the subgroup of finite conjugacy classes gives a nonnegative first term.
The comparison works even when the kernel is nonzero.
[C2781](../claims/Yin_C_A2781_v1.md#minimal-failures) gives a separate test on every column of the generalized inverse in a minimal failure, at every finite logarithmic height.
[C2915](../claims/Yin_C_A2915_v1.md#decision-reviewed-joint-translations) gives detection without the conjugation gap or an integral rank hypothesis.
For each fixed marking, the truncated positive logarithm of any inverse column is comparable, after adding one, to the largest such cost of its commutators with the generators and their inverses.
The comparison with the full inverse then holds for every column at a minimal failure.
For the full inverse the equivalent test uses \(P^{1/2}sP^{-1/2}\) in the notation here.
Over arbitrary varying groups one can take the supremum over all group elements \(s\) with constants depending only on size and coefficient sum.
The underlying joint estimate needs only a bounded number of translations, chosen separately at each input and cutoff in this last case.
[C2945](../claims/Yin_C_A2945_v1.md#decision-reviewed-noncentral-translations) subdivides all edges outside the spanning tree of the minimal matrix.
For this changed matrix, conjugation of every noncentral group element by the square root of the Gram matrix with its kernel projection added detects the inverse tail up to bounded area on the positive logarithmic axis.
The comparison retains all the tests of C1312 under their respective hypotheses, even in varying groups.
Two examples with growing support show why the short tests at one row and one column alone do not control this conjugation, even with both orders of the ratios bounded in the second example.
Controlling the generator costs or exhibiting a divergent integral input on a torsion-free group remains open.

For two subgroups with locally indicable subgroups of bounded index, [C2785](../claims/Yin_C_A2785_v1.md#the-same-cutoff-for-the-column-and-the-error) measures the part of an inverse column left after approximation on the subgroups, with integral multipliers of bounded format.
The test also permits a change of trial on each interval with the same multipliers and subgroups.

For a proposed finite encoding of the systems in C1108, [C2784](../claims/Yin_C_A2784_v1.md#alternative-and-constants) reduces a sufficiently accurate joint simulation of the specified short words to a rank failure or one integral matrix of bounded complexity with large loss.
There is a separate reduction for a single list read between columns on the base.
[C2789 v2](../claims/Yin_C_A2789_v2.md#a-consequence-for-a-proposed-uniform-counterexample) uses the maximum total mass of the representatives occurring under any one prefix and [C2790](../claims/Yin_C_A2790_v1.md#boundaries) allows varying intermediate dimensions under an injectivity condition.
A bound on the weights assigned separately to individual addresses does not suffice.
With complementary sums of gates and a common input, [C2791](../claims/Yin_C_A2791_v1.md#kernel-and-cost) corrects the entire pair on the base and bounds the number of addresses needed by all exact solutions under the indicated rank hypothesis.

[C2794](../claims/Yin_C_A2794_v1.md#lengths-and-quotients) uses short kernel words at the end of a fixed number of free group quotient tests.
For the groups in C2619, C2620 and C2622, [C2795](../claims/Yin_C_A2795_v1.md#uniform-estimates) gives integral ranks and uniform logarithmic bounds for each fixed rational expression on the specified marks up to a positive multiple of the first address depth.
The multiple and the necessary starting scale can depend on the expression.
With the actual infinite support inputs in the two individual examples, [C2796](../claims/Yin_C_A2796_v1.md#statement) gives divergence at every stage and a nonnegative logarithm at the locally indicable marked limit for the indicated choices.

[C3033](../claims/Yin_C_A3033_v1.md#decision-reviewed-total-length) charges only the total length of a finite set needed together in the final kernel.
The retraction at each free prefix allows an arbitrary product of stable letters to cost one for lists using disjoint sets of conjugates.
[C3034](../claims/Yin_C_A3034_v1.md#decision-reviewed-single-generator) splits each unsigned entry into \(R\) factors so that every proper subcollection of the positions generates a free group.
One generator suffices outside a locally indicable subgroup, and even an arbitrary power of that generator costs at most one.
Any additional finitely generated torsion-free group with a prescribed number of generators may be included at length exactly \(R\) off the identity.

[C3035](../claims/Yin_C_A3035_v1.md#decision-reviewed-all-scales) keeps this form of the length across all scales, with \(R=2^{j_0}\) at the initial scale.
Every fixed rational expression on marks of length at most \(c_X R\) has integral rank and the two logarithmic bounds of C3033.
The same groups have the divergent examples with one comparison or one smooth coefficient of infinite support.
The acting group may retain the original data while its action on the lamps factors through the quotient killing those data.
All these assertions about rational replacements concern restricted markings.

[C3036](../claims/Yin_C_A3036_v1.md#decision-reviewed-measure-separation) separates the repeated comparison \(p I_k\) and smooth coefficient \(D I_k\) from fixed rational expressions on marks of length \(o(R)\), even for arbitrarily varying complex parameters.
The lower limit for the trace of the singular values of the difference above any threshold tending to zero is at least \(k/2\) for the comparison.
For the smooth coefficient [C3042](../claims/Yin_C_A3042_v1.md#decision-reviewed-sharp-separation) raises the bound from \(k/4\) to \(\lceil k/2\rceil\), also for the full smooth system after subtracting the integral part.
The bounds are attained in every applicable size.

When the division closure on a normal subgroup is a division ring and the quotient is locally indicable, [C3041](../claims/Yin_C_A3041_v1.md#decision-reviewed-specialization) specializes a finite family of rational subspaces to the normal subgroup, preserving dimensions and comparing ranks for all joint tests over that subgroup.
Under determinant class there, the logarithms counting zero satisfy the same comparison up to a finite cost per occurrence of a subspace.
For a torsion-free abelian normal subgroup containing the six lamps, C3042 gives a finite integral of the negative log part on the largest \(\lceil k/2\rceil\) units of trace of the difference of a rational matrix from \(D I_k\).
In particular the scalar difference from any rational element in that extension is injective with finite logarithm.

[C3043](../claims/Yin_C_A3043_v1.md#decision-reviewed-finite-specialization) gives computable finite tests for making one such specialization.
Under the length conditions of C3035, [C3044](../claims/Yin_C_A3044_v1.md#decision-reviewed-uniform-integrals) bounds the same integral at marks of length at most a fixed fraction of \(R\).
For a fixed form with integer parameters the cost is at most logarithmic in two plus their maximum modulus.
For scalar integral Schur complements of bounded size and coefficient sum, a relative trace square norm error at most \(e^{-T}\) on any projection \(E\) implies \(T\,\mathrm t(E)\le C\) at those lengths.
Thus the growth in [C2712 (1)](../claims/Yin_C_A2712_v1.md#a-sufficient-test-for-negative-uniformity) cannot occur there.
For the full smooth system the portion beyond the largest \(\lceil k/2\rceil\) units of trace can still have infinite negative logarithmic integral.

Under the same group and length hypotheses, [C3045](../claims/Yin_C_A3045_v1.md#decision-reviewed-polynomial-action) treats \(A+B\Phi(D)C\) for rational \(A,B,C\) and a polynomial matrix with positive row degrees and invertible leading rows over the lamp field.
Rank loss is bounded using arbitrary affiliated substitutions over the lamp subgroup.
When \(B\) is one column and \(C\) one row, the rank equals the smaller of the ranks of \([A\ B]\) and the vertical stack of \(A,C\).
The estimate then controls the entire negative logarithmic integral omitting zero, with the same type of parameter cost.

[C3061](../claims/Yin_C_A3061_v1.md#decision-reviewed-amplitude) adjusts the smooth reciprocal pair while retaining its comparison, dyadic bounds and nonflatness under all the single-variable tests.
The ratio under a second reflection has no atoms and can be made as close to one as prescribed on a sequence of fixed sets.
[C3062](../claims/Yin_C_A3062_v1.md#decision-reviewed-two-entries) uses this pair in \(D=dF/F'\) with \(\mathcal P(D)=0\), retaining uniform estimates for polynomial matrices over torsion-free abelian extensions.
On a fixed torsion-free group with an abelian subgroup of index two, a fixed integral selfadjoint \(X\) of size two suffices.
For any prescribed \(p(t)\to0\) one choice of \(D\) gives injective \(X-D I_2\) with positive singular count at \(e^{-t}\) at least \(p(t)\) for all sufficiently large \(t\) and infinite negative logarithmic moments of every positive order.
Scalar differences from this \(D\) over the division closure have finite logarithms.
The coefficient \(D\) still has infinite support.

[C3063](../claims/Yin_C_A3063_v1.md#decision-reviewed-constant-arc) gives a positive coefficient \(f\) on two circles with the same commuting tests and linear bounds for the exponents in the dyadic denominators of both \(f\) and its reciprocal.
The product of \(f\) with its reflection in the first angle minus one lies between fixed positive multiples of a prescribed smooth even function \(b\) from zero to one, constant and positive on a fixed arc about zero.
The choice has the form of an analytic function plus \(b\) times another analytic function.

[C3064](../claims/Yin_C_A3064_v1.md#decision-reviewed-levels) determines up to absolute factors the minimum distance from a flat point to a specified level under log-convex derivative bounds with summable reciprocal ratios.
A single smooth function gives the upper distance estimate at every level.
The lower distance estimate uses a normalized derivative attained before that level and the cost of the preceding levels.
The same investigation gives a regular sequence contradicting the lower estimates for the interval supremum in Gai18, Theorem 3, and Gai23, Theorems 3.2 and 3.3.

[C3065](../claims/Yin_C_A3065_v1.md#decision-reviewed-variable-rank) considers bounds \(C R^j M_j\) on derivatives of total order \(j\) on any finite torus, for a log-convex weight sequence \(M\).
For each \(q>0\), a matrix with varying pointwise rank on sets of positive measure and finite negative logarithmic moment of order \(q\) exists exactly when \(\sum_{j\ge1}j^q M_{j-1}/M_j<\infty\).
When the reciprocal ratios are summable, a single scalar realizes the criterion at every order, and the exterior volumes of a closed set give the separate criterion for prescribing the set of flat maximal minors.

[C3066](../claims/Yin_C_A3066_v1.md#decision-reviewed-klein-scalar) realizes the moment criterion at every trace rank in \((1/2,1]\) on the Klein bottle group \(K=\langle s,v\mid svs^{-1}=v^{-1}\rangle\) for those summable reciprocal ratios.
The positive scalar has the form \(D-(s+s^{-1})\) with \(D\) a positive smooth unit over the abelian subgroup generated by \(s^2,v\).
Alternatively the positive singular count at \(e^{-t}\) can dominate any prescribed function tending to zero, for all sufficiently large \(t\), with one choice of \(D\) at the same rank.
The commuting estimates on \(D\) hold uniformly and the dyadic denominator exponents for both signs of the power grow at most linearly.
One can have arbitrarily slow decay with Fourier bounds \(\exp(-c_\beta N/\log^\beta(e+N))\) up to constants for every \(\beta>1\) at once.
Before imposing \(u=s^2\) on a separate central generator, the same coefficient occurs twice in a matrix with twice this spectral measure, while all scalar differences from rational elements have finite logarithms.
The quotient by the abelian subgroup changes from infinite cyclic to order two, so the scalar conclusion of C3042 need not persist.
This still uses an infinitely supported coefficient.

For the inversion action of \(\mathbb Z\) on \(\mathbb Z^h\), [C3067](../claims/Yin_C_A3067_v1.md#decision-reviewed-real-minors) treats real group coefficients with the derivative bounds above on each coset of the even subgroup.
Every matrix with a finite negative logarithmic moment of order \(q>0\) has integer rank exactly in the range \(\sum_{j\ge1} j^q M_{j-1}/M_j=\infty\), as a criterion for the whole class.
Even at constant odd rank of the coset matrix, all maximal minors must be flat on the full torus \(s^2=-1\).
A scalar supported on the infinite cyclic subgroup generated by \(s\) gives the other direction with real dyadic coefficients.

[C3068](../claims/Yin_C_A3068_v1.md#decision-reviewed-complex-rank) gives a complex dyadic example on the Klein bottle group for every weight sequence with summable reciprocal ratios.
It has constant coset rank one almost everywhere, group rank \(1/2\) and positive count comparable to \(\sqrt{x}\) at threshold \(x\) near zero.
Only the powers \(0,\pm1\) of the inverted generator occur, with infinite support in the other direction.
The example can satisfy all the strict logarithmic Fourier relaxations above, where no real example has these rank and moment properties.

[C3069](../claims/Yin_C_A3069_v1.md#decision-reviewed-finite-cosets) permits arbitrary support on one coset of a normal lattice in a torsion-free finite cyclic extension.
When the extension admits the specified invariant integer homomorphism, \(N\ge1\) terms on the remaining cosets and \(N-1\) continuous derivatives on the first force an open set of full coset rank.
This order is sharp even for an infinite cyclic group.
The homomorphism exists at squarefree index, and the two-coset test using one generator works at any index.
In the infinite cyclic quotient case a nonzero finite coefficient on one of two cosets gives a logarithmic lower bound even with an arbitrary bounded coefficient on the other.

[C3070](../claims/Yin_C_A3070_v1.md#decision-reviewed-one-input) treats a finite cyclic quotient with an invariant integer homomorphism taking the lift power to a unit modulo the index.
For \(P+b g c\) over the rational division closure, \(g\) may be a single smooth coefficient on the lattice divided by a Laurent polynomial.
If the derivative series in C3067 diverges at order \(q\) and the output has finite negative logarithmic moment at that order, the rank is integral.
When \(g\) lies outside the Laurent fraction field, the rank equals the smaller of the two augmented ranks in C3070 (2).
This gives a test for divergence at order one and does not supply the needed finiteness.

[C3071](../claims/Yin_C_A3071_v1.md#decision-reviewed-character-extensions) applies this test using the order \(n\) of the action on the lattice, even if the cyclic quotient is larger.
It covers squarefree \(n\) in particular.
If a finite term acts nontrivially on the lattice, simultaneous invertibility at all character extensions gives an open set of full rank over the original lattice under the stated differentiability hypothesis.
[C3072](../claims/Yin_C_A3072_v1.md#decision-reviewed-square-index) gives index \(n^2\) examples with a single finite term centralizing the lattice, no invertible character and regular rank \(1-(n-1)/n^2\).
They have infinite Fourier support and fail the moment hypothesis whenever the series diverges.
For a single shifting letter of even order modulo the lattice the same construction is impossible with real coefficients.

[C3073](../claims/Yin_C_A3073_v1.md#decision-reviewed-second-coset) tests approximation of C3066 on a single region with the original integral pivot and just two additional coefficient occurrences.
The transfer works even if the scalar complement is fixed under the reflection.
Existence of such approximations at the required costs remains open.

[C3074](../claims/Yin_C_A3074_v1.md#decision-reviewed-unitaries) gives two unitary tests using an entry of the relative inverse of the integral input.
On two copies interchanged by a group generator the scalar test measures the expected absolute difference of two independent logarithms up to the factor and additive constant in (2).
It detects individual finiteness.
In conjunction with continuity of marked ranks it detects uniformity.
The two by two test uses the fixed comparison value one and detects both assertions by itself.
The spectral measures in both tests are equivalent to circle measure even if the logarithmic integral diverges.

[C3075](../claims/Yin_C_A3075_v1.md#decision-reviewed-trace-column) detects both assertions with one scalar unitary \(V\) on the direct product with two infinite cyclic groups.
A single column compares all increasing concave functions of the positive relative inverse with sharp bounds.
The series of nonnegative terms \(\sum_{j\ge1}\tau(V^j)/j\) lies between \(2L_-(A)/k\) and \(2L_-(A)+k\log 2\).
For injective inputs \(1-V\) has an integral realization of order \(k+1\).
[C3076](../claims/Yin_C_A3076_v1.md#decision-reviewed-opposite-corrections) compares this series with two entropies.
The relative entropy of the circle law and the Shannon entropy of the probabilities \(n\|\widehat V_n\|_2^2\) each test both assertions.
Their sum differs from twice the series by at most twenty when finite.
Both are infinite on the unrestricted divergent example of C1114.

[C3077](../claims/Yin_C_A3077_v1.md#decision-reviewed-consecutive-powers) gives strictly decreasing normalized power traces for the finite group ring unitary of C2207.
The real cosine transform decreases at every positive frequency.
Four phases are necessary for the consecutive-power assertion in that recursion by [J25](../computations/programs/Yin_J_A0025/readme.md#results-and-limits).
[C3078](../claims/Yin_C_A3078_v1.md#decision-reviewed-finite-observations) uses the differences as probabilities, leaving the kernel contribution at infinity.
From the rational traces through stage \(m\ge18\) it gives increasing lower approximations to \(-\mathcal P_G(A)/(4k)\) for sparse inputs without a nullity oracle.
The entropy of these differences and the relative entropy of the circle law each test the two integral bounds, including on a single group.
The divergent example of C2209 still meets its arithmetic congruences and the stronger monotonicity.

[C3079](../claims/Yin_C_A3079_v1.md#decision-reviewed-profile) gives the precise integrability criterion for the error profile of monotone polynomial estimates from \(N\) Gram moments that vanish at zero.
It gives one effective sequence with the unknown-kernel order of C1755 for every power-law exponent.
The necessity concerns approximation on the whole interval.

[C3080](../claims/Yin_C_A3080_v1.md#decision-reviewed-two-points) applies OpenAI's tensor comparison at two fixed positions.
A single change of integral basis works for every positive order of the logarithmic moment.
All finite local values equal the geometric value, including at the divergent and finite inputs in the order-one comparison.
The normalized exponential of the archimedean value has a limit comparable with one plus the chosen moment.
At order one, a common bound on these expressions at bounded input complexity is equivalent to the required uniform lower bound.

[C3081](../claims/Yin_C_A3081_v1.md#decision-reviewed-least-norm) compares all the columns through a fixed scale with the columns of the identity input, using just one real linear map.
A bounded map on the whole sequence is possible exactly at a finite first inverse moment on the positive spectrum.
The reverse map is always bounded for a nonzero input.
The weighted sum in (2) tests the logarithmic moments without requiring such a bounded forward map.
Even a prescribed finite logarithmic moment permits the full limiting growth exponent \(1/2\) in examples on one finitely presented torsion-free metabelian group.

[C3082](../claims/Yin_C_A3082_v1.md#decision-reviewed-exterior-comparison) requires one real map from zero input at all choices of the integer scale parameter, using odd markers and fixed padding.
The \(n\)-th root of the optimal norm tends to \((3+\sqrt5)/2\) uniformly over all inputs at each fixed \(k,b\).
[R3077](../audits/reviews/Yin_R_A3077_v1.md#uniformity-and-logarithms) excludes uniformity over unbounded budgets.
The factor remaining after exponential normalization still detects the full logarithmic problem.

[C3083](../claims/Yin_C_A3083_v1.md#decision-reviewed-integral-shear) uses one nonconstant entry of the auxiliary column.
One integral shear, independent of the cutoff, achieves the optimal real comparison norm within fixed factors on every indicated finite coordinate space.
Its inverse has the same singular values.
The corresponding excess in the two-position archimedean formula is also optimal up to constants among all admissible unimodular comparisons.
This leaves the upper bound on the weighted sum in C3083 (4) unresolved.

[C3084](../claims/Yin_C_A3084_v1.md#decision-reviewed-consecutive-translates) measures the additional cost for the odd markers of C3082 when comparison is required on consecutive translates by the auxiliary element.
At a square root number of translates the normalized squared norm stays between positive constants depending only on the input budgets, already preventing the series test at the scalar one.
[C3085](../claims/Yin_C_A3085_v1.md#decision-initial) proposes a single solvable group with torsion for each sequence of window lengths tending to infinity, with finite logarithm and divergent enlarged test.
This candidate remains open pending independent review.
The two original torsion-free lower bounds are still unresolved.

[C3037](../claims/Yin_C_A3037_v1.md#decision-reviewed-coefficient-descent) gives injectivity of multiplication over the regular closure of a normal subgroup at finite rank denominator when the quotient is locally indicable, including for rational coefficients.
It identifies the field required in the determinant test after adjoining a free generator.
For the quotient actions of C3034 and C3035, [C3038](../claims/Yin_C_A3038_v1.md#decision-reviewed-quotient-groups) compares the whole group to the free product of the original data groups and two free generators.
At finite rational rank denominator the two groups have equivalent individual integral determinant class.
Uniform lower bounds for every fixed integral template transfer in both directions at a common finite denominator, with no restriction on the lengths of the labels.
The separate factor tests for individual finiteness use the joint field of the rank loci.

For the original induced actions, [C3039](../claims/Yin_C_A3039_v1.md#decision-reviewed-orbit-sums) and [C3040](../claims/Yin_C_A3040_v1.md#decision-reviewed-induced-actions) give a choice of the additional permutations for which the comparison group is \(\mathbb Z\wr W\), where \(W\) is the free product just described.
The rational rank denominators agree even when infinite.
Individual determinant class is equivalent at finite denominator, and the property of having a bound for every fixed template is equivalent across families at a common finite denominator.
A bound for one template can use several others.
This leaves open the transfer from \(W\) to \(\mathbb Z\wr W\).

For the direct trial columns of C1108, [C2798](../claims/Yin_C_A2798_v1.md#more-general-outputs) bounds the number of different binomial weights compatible with the specified short outputs.
[C2799](../claims/Yin_C_A2799_v1.md#output-condition-and-cost) counts the necessary input positions.
[C2801](../claims/Yin_C_A2801_v1.md#statement) instead attains
\[
                   XW=-\frac{D_0}{Q}E(\zeta-1)\operatorname{diag}(\xi_i)
\]
on the whole original input with the same power saving on signed additions.
The common weight removes the earlier counting obstruction.
[C2802](../claims/Yin_C_A2802_v1.md#the-equal-weights) tests how added positions can change the support counts for such a placement.
The resulting restrictions concern the specified dimension estimate and do not bound the full spectral mass from above.

For the equal weights, [C2807](../claims/Yin_C_A2807_v1.md#statement) estimates an integral minor on the actual coset space after removing chosen first differences.
The [original gate values](../claims/Yin_C_A2808_v1.md#group-letters-in-the-circuit) on \(W\) have internal word length at most two.
Consider a transfer with a common output difference, bounded total coefficient sum, private positions and every output row used.
When a common left division gives a matrix with finite rational inverse, any such placement by scalar combinations of the gate values uses at least a constant times \(P|J|\) sites for \(|J|\) retained inputs.
Without that division, [C2811](../claims/Yin_C_A2811_v1.md#transfer-of-the-equal-weights) gives a necessary rank in the quotient by short row relations.
For the blocks satisfying the bounded-index commutator condition in [C2813](../claims/Yin_C_A2813_v1.md#statement), even the rank drop cannot circumvent the site bound.

There is a separate obstruction to changing the basis of the whole matrix after adjoining identities.
For copies of one bounded-order matrix together with a rationally invertible auxiliary block, [C2814](../claims/Yin_C_A2814_v1.md#stable-changes-of-basis) forces the common denominator of the changes and their inverses to be divisible by the prime product \(Q\).
[C2815](../claims/Yin_C_A2815_v1.md#triangular-transformations) compares the rank drops at augmentation to the additional rank of triangular couplings.
[C2818](../claims/Yin_C_A2818_v1.md#statement) and [C2819](../claims/Yin_C_A2819_v1.md#statement) rule out this additional rank in the indicated groups, including the original data groups.
For a [choice preserving one spatial coordinate](../claims/Yin_C_A2820_v1.md#statement), [C2821](../claims/Yin_C_A2821_v1.md#bounds) also treats different bounded blocks with a rationally invertible auxiliary block at either end.
The denominator condition alone does not control the net regular logarithm of rational changes.
For a twist by a rational orthogonal representation of dimension \(D\), the logarithm of the twisted output equals \(D\mathcal P(Y)\).
With \(j\le13\) fixed spatial coordinates, all the indicated integer characters extending to the overgroup and a bounded number of output labels, [C2938](../claims/Yin_C_A2938_v1.md#decision-reviewed-twisted-changes) forces separate costs for both changes.
On each side at each table prime, at least \(c nP^{j\cdot10^{-9}-10^{-6}}\) coordinates have a denominator in the change or the corresponding inverse direction, even after the indicated rational constant basis choice.
There is also a rank distance bound of this order.
Adjoining an \(m\)-th root \(g\) of the central generator realizes the twist with \(Y=1-g\) and \(D=mn\) at this rank scale, with zero logarithm for \(Y\).
Without assuming those character extensions, [C2939](../claims/Yin_C_A2939_v1.md#decision-reviewed-prime-torsion) gives regular kernel dimension \(n/(Dt)\) after quotienting by the normal closure of a power of the distinguished generator, where \(t\) is its order in the quotient.
For each prime \(p\) dividing the reduced denominator of \(n/D\), the subgroup generated by the surviving output labels must contain a \(p\)-power order element of zero representation trace.
In particular \(D\mid n\) if killing the generator gives a torsion-free quotient.
Both torsion-free questions remain open.

## Current decision

[Selected decision](#decision-reopened-lower-bounds)

## Lifecycle and completion

### Decision reopened-lower-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-13T11:37 |
| status | active |
| authority | Yin instructed completing A0006 v1 after fixing its audited counterexample materials and upgrading A0006 to investigate whether a lower bound holds. |
| reason | With P_G(B) >= 0 and matrix-independent lower bounds inf_B P_G(B) > -infinity refuted by Yin_C_A0462_v1, the decisive open determinant questions are individual L^2-determinant class finiteness P_G(B) > -infinity and complexity-controlled lower bounds in matrix size k and the l^1-norm of B (including uniform lower bounds on bounded-norm templates). |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Contract](#contract) | Individual L^2-determinant class finiteness P_G(B) > -infinity and complexity-controlled or template-uniform lower bounds across discrete and torsion-free groups. |
| support | [Completed v1 negative resolution](Yin_T_A0006_v1.md#decision-negative-resolution) | Audited refutation of P_G(B) >= 0 on G_D with Linnik's theorem as sole external input. |
| support | [Fixed-size unbounded negativity and logarithmic norm rate](../claims/Yin_C_A0462_v1.md#decision-proved) | Refutation of matrix-independent lower bounds and two-sided logarithmic l^1-norm witness calibration. |
| support | [Injective Gram reduction and jump-to-zero-determinant promotion](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Equivalence of general determinant class with injective positive integral Gram matrices and construction of determinant-zero injective matrices from marked nullity jumps. |
| support | [Torsion-free uniform template bounds and Atiyah bridge](../claims/Yin_C_A0448_v1.md#statement) | Sufficiency of individual determinant-class finiteness at word-problem degree 0' together with A_fp for full torsion-free strong Atiyah. |
