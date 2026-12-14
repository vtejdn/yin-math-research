---
author: Yin
---

# Independent review of coset bounds for rank increases, inverse errors and small singular values

## Finding

At 2026-12-14T09:20 UTC I independently reviewed for Yin the entire [C584 v1 candidate](../../claims/Yin_C_A0584_v1.md#decision-initial) dated 2026-12-14T09:14 UTC.
The unfiltered Git blob was `16edcd967e467f3595facc61820433680403c76d`.
I worked in a separate agent context and took no part in the proof development.
I received the locator, hash, review scope and recording instructions without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the source units before consulting the supporting project reviews and R508 as a format example.
I then compared the source passages below with the actual uses.

The argument establishes (1)–(7) with the stated hypotheses and quantifiers.
The implications for the bordered matrix and the circuit are necessary conditions.
They leave open whether the bordered condition follows from \(D(G)\), whether a circuit attains the divergent ratio and whether the lower bounds in A0006 hold.

### The determinant and the coset coordinates

The matrix in (1) kills \(F\oplus J^\perp\) since \(V,Z\) vanish on \(F\) and \(V^*\) vanishes on \(J^\perp\).
In output order \(J,E,D\) the first row uses only the input \(D\), and the row at \(E\) receives nothing from \(J\) since \(V^*J\subseteq D\).
On \(E\) the middle diagonal is the Gram operator of \(Y/q\) restricted to \(E\), which is injective by the definition of \(F\).
Injectivity of the diagonal maps and of their adjoints gives exactly the claimed kernel and dense range on its complement.
The polar isometry of \(V\) and its adjoint identify \(D\) and \(J\) in the two opposite directions by left unitaries between the support spaces.
Applying the triangular formula to the invariant final blocks adds logarithms with the inherited traces.
The two outer terms coincide by polar decomposition and the middle term is \(2\mathcal P_G(Y|_E)-2\delta\log q\).
Boundedness excludes positive infinity, so (1) also holds when one of the logarithms is \(-\infty\).
Zero blocks contribute zero, including when the whole complement is zero.

At row \(Hx\) the column \(Hxg=Hy\) contributes the label \(xgy^{-1}\).
The column and this label recover \(g\) uniquely, and the intermediate representative cancels in a product.
This proves the congruence and preservation of row lengths even with collisions of cosets, provided all the product columns and the extra columns of \(Y\) are included.
The \(H\)-trace of a diagonal block of a projection \(\Pi\) is \(\langle\delta_{x^{-1}},\Pi_{ii}\delta_{x^{-1}}\rangle=\tau(\Pi_{ii})\) by right translation.
The range of the adjoint of the selected rows of \(V\) is contained in \(D\) and supported on the selected \(U_v\).
Its range projection is therefore dominated by the compression of the projection onto \(D\), giving the weighted bound on \(r'\).
The other bound follows from the number of selected rows.

The kernel of the selected rows contains \(\ker V\) after restoring all zero columns.
Since \(\ker(YP)=D\oplus F\), the projection \(R\) has trace \(\delta\).
Continuity of \(Q_T\) puts the range of \(Q_TRQ_T\) in the closure of \(Q_TY\ker V\).
The compressed projection is a positive contraction, so its trace gives the lower bound (8) on the rank increase.
For \(q>L_Y\) multiply this lower bound by the positive logarithm and apply (1) over \(H\) and \(r'\le K\).
For \(q\le L_Y\) the left side of (2) is nonpositive.
These arguments also cover empty selections.
For the common union one has \(|U_v|\le u\), and \(r\le d\) gives the claimed growth since \(\log(q/L_Y)\ge N/2-O(\log N)\).

### Row lengths and powers of a prime

Passing from \(H\) to a bi-orderable subgroup of finite index splits every selected coset into the same number of smaller cosets.
The preimage of a union of translates is the union of the translated preimages since every label acts bijectively.
Thus both terms in the minimum and the other counts scale by the index, with \(\delta_i,\rho_v\) still computed over \(G\).

In the sofic case the column action \(x\mapsto xg^{-1}\) respects multiplication.
Transposition with inversion of labels gives the right row action, and inversion of the regular basis gives the same conversion for the limiting rank.
For fixed words and modulus, coincidences of distinct labels and failures of the required identities cost \(o(N)\) rows by the finite ball condition.
Removing those rows of \(Y'\) changes the normalized rank of the stack by \(o(1)\).
The selected basis of the first rows spans even the unselected first rows over \(\mathbb Q\) after restriction to the chosen columns.
Subtracting their prescribed integral combinations from the added rows therefore preserves the determinant while forcing divisibility by \(q^{h_N}\).
The original row lengths give the upper bound since the \(o(N)\) exceptional first rows have a common bound independent of \(N\).
The two normalized complex ranks converge with no factor for the number of row types.

For a bi-order, reducing all first rows over \(R_p\) preserves the module they generate.
The \(r'\) selected rows are \(D_1J\) with \(D_1\) invertible over the series division ring by independence.
Thus replacing them by \(J\) on the chosen columns removes a factor of nonnegative valuation from \(c(W)\).
Each added row can now be cleared modulo \(q\) over \(R_p\).
Factoring the central \(q\) from each cleared row and applying C517 to the remaining invertible matrix gives the full \(h'v_p(q)\) lower bound, including \(r'=0\).
The original \(c(W)\) is a nonzero integer, so these bounds combine over all primes dividing \(q\).
C551 applies to the original full integral square matrix in the same order.
The spectral measure of \(WW^*\) in each output coordinate has mass one, no atom at zero and mean equal to the squared coefficient length of that row.
Concavity after regularization gives (9), with the factor \(1/2\) converting the Gram logarithm to the singular logarithm.
For \(q>l_Y\) the multiplier \(\log(q/l_Y)\) is positive, so (8) again gives (2) with the row lengths.
For \(q\le l_Y\) the inequality is automatic.

For (3) the rank increase for \(X^*,I_n\) is \(\dim_G\ker X^*=\nu\) since the two supports of a square operator have equal trace.
Each of the \(n\) selected sets is contained in \(T\operatorname{supp}B_e^*\).
For (4) the adjoint of \(V'\) is injective by restriction of \(X\) and the absence of omitted occupied columns.
The relations follow in the required order from \(XC_e=0\) modulo \(p^e\).
A fixed surviving label gives \(|T|\) distinct occupied columns modulo \(p\), and a basis chosen from actual rows must cover them with at most \(s\) columns per row.
Over the ordered series the inverse of a full minor modulo \(p\) lifts on its well-ordered supports.
The two errors lie in the ideal generated by \(p\), whose \(e\)-th power vanishes modulo \(p^e\).
Correcting on both sides gives the claimed identity block, so integral series row additions on the full square minor of \(V'\) allow extraction of \(p^{el}\) as in (9).

In the finite models the same fixed label reaches \(|T|N-o(N)\) columns after discarding bad rows, hence \(l_N\ge (|T|N-o(N))/s\).
At most \(kN-k_N=o(N)\) distinguished rows are missing from any maximal minor.
The inverse row operations are integral, so expansion by multilinearity transfers the divisibility back to every original minor of this order.
The upper bound uses a nonzero original minor before any row additions.
Dividing its logarithm by \(N\) proves (4) at each fixed \(e\).
Telescoping on both sides of \(Y_0\) gives the two errors \(F^e\) and \((I_n-Y_0X)^e\).
The latter reduces to the same nonzero idempotent for every \(e\), fixing the row and \(s\).
If \(l_{X^*}=1\), the respective positive left sides already exclude the hypotheses.
Otherwise division by \(|T|\log l_{X^*}\) gives uniform linear growth for the indicated counts.

### The bordered test

C469 gives injectivity of \(A\) under \(D(G)\) since its reduction has the identity as a left inverse.
Thus projection of \(\ker V\) onto the last coordinate is injective and has dense image by equality of the two trace dimensions.
Since \(D_eA=I_n-(I_n-A)^e\), the row \((BD_e,-1)\) gives the required residue \((0,W_e)\).
Reduction to \(W_1\ne0\) shows \(m\ge1\), and a basis of translates covers at least \(|T|\) labels.
An \(h\)-minor invertible modulo \(p\) remains invertible modulo \(p^e\), giving at least \(q^h\) distinct classes.

The coordinate vectors ensure that the greedy choices continue to dimension \(m\) with \(\lambda_i\le1\).
A nonzero box difference whose last nonzero orthogonal coordinate is \(j\) lies outside the first \(j-1\) directions and has norm strictly below \(\sqrt{j/m}\lambda_j\) by the half-open side lengths.
This excludes coincidences both within and between translates modulo \(\mathbb Z^m\).
The resulting volume bound is (10).

Each \(qv_j\) is integral and its residue lies in the additive span of the \(gW_e\).
Hence (1) applies to all \(i\) rows together.
Density of the last coordinate gives the rank increase \(h'=\operatorname{rk}_G D\).
The adjoints of the \(i\) independent coefficient vectors remain independent over \(\mathbb C\) and lie in the range of \(D^*\) on the \(m\) coordinates \(U^{-1}\).
The compression of its range projection fixes them and has trace \(mh'\), so \(h'\ge i/m>0\).
For the last coordinate map \(J_E\) on \(E\), \(J_EJ_E^*\le I\) gives \(\|DJ_E\|_2^2=\operatorname{Tr}_G(DJ_EJ_E^*D^*)\le\operatorname{Tr}_G(DD^*)=\sum_{j\le i}\lambda_j^2\).
Concavity on mass \(h'\) now gives the bound \(h'\log(\sqrt m\,\lambda_i)\) on the restricted logarithm.
Since \(\mathcal P_G(V)\ge0\), replacing \(1/h'\) by \(m/i\) gives the stated harmonic sum and (5).
For a singleton \(h=1\), and if \(m<e\) the right side is at most a fixed multiple of \(m\log(2+e)\).
This also gives the stated rate when combined with the immediate case \(m\ge e\).

### Logarithmic compression and circuits

The selected columns have finitely many occupied output cosets and give an integral matrix over \(H\).
The projection onto its kernel is supported in \(P\) and dominated by the full kernel projection, giving \(\nu_P\le w(k-r)\).
The minimizing lift in (12) maps under \(D\) into the range of \(P\), orthogonal to every permissible variation.
Using the lift \(\xi\) itself and inverting gives the inverse compression inequality on \(P\).
Integration for \(D=K_0^{-1}+sI\) gives (11) in the stated direction by norm convergence on the compact positive spectral interval.

For \(\xi\) in the range of \(P\) with \((I-P)A^*A\xi=0\), \(A\xi\) is orthogonal to every \(A(I-P)\eta\), so every lift costs at least \(\|A\xi\|^2\) in (12).
Intersecting the upper spectral space of \(A_P^*A_P\) with that kernel costs at most \(\beta\).
The strict inequality above \(x\) then makes projection to the upper spectral space of \(S\) injective, including when \(x\) is an atom.
Inserting \(Q+(I-Q)\) gives the claimed bound on \(\beta\) by subadditivity and equality of adjoint ranks.
Integration from \(u^2\) to \(M_0^2\) costs \(2\beta\log(M_0/u)\).
For \(u\le1\), the sign of \(\log u\) gives \(\nu_P\log u\ge w(k-r)\log u\).
This cancels the exact kernel contribution from the full logarithm, whose compression has \(w\) copies of the diagonal trace in each coordinate.
Thus (6) holds, also for rank zero.
For \(u>1\) the mass bound suffices.
Taking the infimum at fixed \(u\) before monotone convergence avoids any uniform assumption on the approaching coset sets.

The copy equations of C482 give \(k\le2t+3s\) and at most three terms at each row and column, hence norm at most three by Cauchy–Schwarz.
The graph used to eliminate the auxiliary coordinates exhausts the kernel at zero, preserving the lower comparison for positive mass through \(u\).
This mass contributes at least \(\alpha t\log(3/u)\) in (6), and \(r\le k\) gives (7).
For C485, \(B_N\le-q^{-1}I_t\) and its common eigenspace at \(-1/q\) has trace at least \(t-2t/N\).
Right cosets preserve both assertions on passage to an overgroup.
The central binomial lower estimate and dyadic upper estimate give \(N/2\le\log q\le4N\log 2\) for the stated large even \(N\).
Since \(L(B_N)\le t\log q\) and \(H(2t+3s)\ge2t+3s\), divergence forces \(N\) to tend to infinity and \(s=o(tN)\).
Taking \(c=1/2\) and \(\alpha=1-2/N\) gives the bound uniformly over the choices of cosets.

### Source coverage and limits

I checked the statement and short proof of [Haagerup and Schultz, Proposition 2.24, author edition, pp. 22–23](../../literature/pdf/HS07--author.pdf#page=22) and accept its bounded specialization.
Multiplying the normalized corner logarithms by their trace weights and restoring the total support trace gives the summed formula even at zero determinant.
I checked and accept [Jaikin-Zapirain, journal edition, §1.3 and Theorem 1.3, pp. 469–470](../../literature/pdf/JZ19.pdf#page=6) for the lifted integral matrices on finitely generated sofic subgroups.
Only characteristic-zero rank convergence is used.
The finite residue computations need no modular rank convergence theorem.
I used the existing source evidence and the checks in [R527](Yin_R_A0527_v1.md#sources-and-limits) for the scope of the corrections in JZ19.

I checked [Hansen and Pedersen, arXiv v1, Theorem 2.1(ii), p. 3](../../literature/pdf/HP03--arxiv-v1.pdf#page=3) for attribution.
The unital column with entries \(P,I-P\) and inputs \(K_0^{-1},I\) gives (11) in the first corner for \(-\log\).
The candidate supplies the resolvent proof on the full space.
The determinant estimate obtained by orthogonalizing rows is [Hadamard's inequality in Meckes, 27 April 2019, p. 58, immediately before Theorem 6.14](../../literature/pdf/Mec19.pdf#page=58) applied to a transpose.
The volume step of (10) is the contrapositive of [Blichfeldt's principle in Vaughan, Chapter 3, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) for the box and the lattice \(\mathcal C+\mathbb Z^m\) of covolume \(1/|\mathcal C|\).
I checked these two statements for attribution to the elementary calculations given locally.
I found no unresolved source or applicability issue.
I used the supporting findings below for their unchanged mathematical inputs and did not repeat full audits of the cited works, assess priority or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0584_v1.md#decision-initial) | Open decision of 2026-12-14T09:14 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0584_v1.md#statement) | All of (1)–(7), both norm choices, both rank cases, all subgroup and coset choices, growth rates and the circuit consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0584_v1.md#argument) | Whole argument including (8)–(12), modular divisibility, compression, packing, zero masses, limits and uniformity. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Proposition 2.24, bounded triangular operators on the support with inherited corner traces. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 1.3, right action, word lifts and normalization of the complex ranks in (2) and (4). |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#decision-reviewed-ordered-reduction) | Ordered series, rank identification, integral row reduction and valuations in (1) and (2) there as checked in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C551](../../claims/Yin_C_A0551_v1.md#decision-reviewed-all-biorders) | Lower determinant comparison for the original full square minor in (9) and (4) as in [R494](Yin_R_A0494_v1.md#finding). |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Part 3 for the square pivot under the single group bound as in [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit definition, sparse reduction, elimination with kernel subtraction and size function as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding). |
| [Finding](#finding) | [C485](../../claims/Yin_C_A0485_v1.md#decision-reviewed-necessary-cancellations) | Common kernel, prime product and logarithmic loss on overgroups as in [R427](Yin_R_A0427_v1.md#finding). |
| [Finding](#finding) | [C530](../../claims/Yin_C_A0530_v1.md#twisting-a-sparse-system) | Size implication for divergent ratios and comparison with the two tests as in [R473](Yin_R_A0473_v1.md#finding). |
| [Finding](#finding) | [C564](../../claims/Yin_C_A0564_v1.md#decision-reviewed-modular-products) | Setting of the modular rank question and cycle comparison as in [R509](Yin_R_A0509_v1.md#finding). |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Bordered hypothesis, finite model orientation and geometric lift as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [C39 v3](../../claims/Yin_C_A0039_v3.md#independent-translates-and-amenable-cosets) | Basis support count for translates as in [R70 v3](Yin_R_A0070_v3.md#whole-finding). |
| [Finding](#finding) | [C473](../../claims/Yin_C_A0473_v1.md#a-bound-on-the-number-of-denominators) | Packing of coefficient representatives as in [R414](Yin_R_A0414_v1.md#finding), with the variable side lengths checked here. |
| [Finding](#finding) | [HP03](../literature/HP03/Yin_U001.md#hp03-u001) | Attribution of (11) to Theorem 2.1(ii) and the independent local compression calculation. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, summed trace and limits of the necessary conditions. |
