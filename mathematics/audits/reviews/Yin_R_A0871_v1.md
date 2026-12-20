---
author: Yin
---

# Splitting a cocycle between two unitary representations

## Finding

At 2026-12-20T09:24 UTC I independently reviewed the full statement and argument of [C914 v1 as registered at 2026-12-20T09:21 UTC](../../claims/Yin_C_A0914_v1.md#decision-initial).
I was a separate review agent for Yin and took no part in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria), [A0004](../../tasks/Yin_T_A0004_v2.md#completion-criteria) and [A0005](../../tasks/Yin_T_A0005_v1.md#completion-criteria) for scope.
I read the claim and its direct mathematical inputs before consulting the independent findings on those inputs.
I received no proposer discussion, defense or earlier review of C914.

I find the full argument valid.
The same mean works for every scale and cutoff, and for each cutoff one implementer works at all larger scales.
The moment assertion allows a separate implementer for each order.
This finding makes no Task completion judgment.

### The two actions and the triangular representation

The cocycle identity at the identity element gives \(b(e)=0\), and at \(g,g^{-1}\) gives \(b(g^{-1})=-\pi(g)^*b(g)\rho(g)^*\).
Thus \(L_s\) is multiplicative, \(L_s(g)^{-1}=L_s(g^{-1})\) and the upper right entries for \(g\) and \(g^{-1}\) have the same singular law.
The absolute value of the strictly upper triangular part is \(\operatorname{diag}(0,|b(g)|/s)\), giving the factor \(1/2\) for the normalized trace.
The [C766 cuts](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) apply in both directions after adding or subtracting the norm-one diagonal.
Indeed a bounded part of norm at most \(a\) leaves a strict tail above \(a\) of mass at most the error rank, by intersecting bounded spectral intervals above \(a\) with the error kernel and then using normality.
This proves both threshold shifts in (6), including at atoms.

For each fixed \(s>0\), condition 2 gives the uniform tail bound on the image group required by [C894](../../claims/Yin_C_A0894_v1.md#decision-reviewed-stationary-metric), regardless of its cardinality.
The column \(Si_1\) has affiliated left inverse \(i_1^*S^{-1}\), so its initial support is \(I\) and \(h=(Si_1)^*Si_1\) admits an affiliated inverse.
Invariance gives \(h\pi(g)=\pi(g)h\) and \(h b(g)/s=\pi(g)k-k\rho(g)\).
Left multiplication by \(sh^{-1}\) therefore gives (1) with the stated order and sign.
Also \(S^{-1}V=i_1h^{-1/2}\) and \(V^*Si_2=h^{-1/2}k\), giving (7).

On either specified kind of group algebra unit ball both representations are contractive.
Cutting \(T\) at \(r\) leaves a bounded difference of norm at most \(2r\) and two errors of total rank at most \(2N_T(r)\).
The converse scaling uses the uniform bound on the norms of the group elements, equal to one for the full group norm.
For countable \(\Gamma\), the pushforward to \(L_1(\Gamma)\) is symmetric and generates this countable image even when \(L_1\) has a kernel.
Independent letters push forward to independent letters.
The two bounds in (6) thus pass to expectations and lower limits at each fixed \(t>1\), and both shifted thresholds tend to infinity.
The [C895 symmetric test](../../claims/Yin_C_A0895_v1.md#a-single-walk) supplies unitarizability from (2), hence an invariant squared modulus and the same splitting.
Uniform tails give (2) for every such law.

### Dense domains

The unit of the dense subalgebra acts as identity on its norm closure.
The derivation rule forces \(b(I)=0\) and gives multiplicativity of the triangular map.
Continuity into measure follows entrywise by finite addition and corner inclusion.
This is exactly the norm case of [C896](../../claims/Yin_C_A0896_v1.md#two-completions) with target \(L^0(M_2(M))\).
Continuity of compression and the bounded diagonal maps identify the three prescribed corners on the completion.
Conjugation by the similarity sends the image of the unitary group into the unitary group of the target, so the squared modulus of the similarity gives one invariant metric for the entire image group.
Splitting applies to the upper right entry on the unitaries of \(A\).
Every self-adjoint contraction \(x\) of \(A\) is the average of \(x+i(I-x^2)^{1/2}\) and its inverse.
Thus linearity suffices on \(A\) before restriction to \(D\), with no star assumption on \(D\) or \(b\).
For the converse the same unit ball cuts followed by scaling give continuity at zero.

### One mean and the two trace conventions

For finitely many scales the direct sum tail is the average of the corresponding normalized tails, so it vanishes uniformly at infinity.
The joint metric from C894 has the [C873 normalization](../../claims/Yin_C_A0873_v1.md#a-normalized-invariant-metric).
Projection onto each coordinate is continuous in the finite sum \(L^2\) norm and takes the joint orbit onto the individual orbit.
Each metric component therefore has both required properties, fixing it uniquely as the prescribed \(H_s\).
The convex combinations have common coefficients, and each joint image point can be lifted to a group element.
The [mean description](../../claims/Yin_C_A0873_v1.md#means-and-orbits) applies to these bounded resolvents.
Pairing with each normal functional evaluates a bounded scalar function on the original group.
The resulting equations are weak-star closed on the compact space of means, so finite intersection gives (8) even over all positive real scales.

For \(A_g=L_s(g)^*L_s(g)\) both signs are uniformly tight by (6) and polar decomposition, hence tight under this mean.
In [C895 (4)](../../claims/Yin_C_A0895_v1.md#centers-for-tight-averages) the input threshold is \(4\) and the center threshold is \(16\).
The tails of \(A_g^{\pm1}\) at \(4\) are the tails of \(L_s(g)^{\pm1}\) at \(2\), since \(A_g^{-1}=L_s(g)^{-1}(L_s(g)^{-1})^*\).
Each is at most \(N_{b(g)}(s)/2\) pointwise, requiring no inversion invariance of the mean.
Thus each cut of \(S^{\pm1}\) at \(4\) costs at most \(2\eta(s)\) in normalized rank.
Replacing the factors one at a time in (7) costs at most \(2(2\eta(s)+2\eta(s))\) in summed rank, since multiplication by the rectangular corners cannot increase summed rank.
The retained product has norm at most \(4^2\), proving (9).
At positive \(s=K_\infty\) the error vanishes by the strict tail convention, giving the operator norm bound by faithfulness.

### Joining and moments

The function \(\eta\) decreases to zero by the uniform tail hypothesis.
If \(2^{-j-1}<e_i\le2^{-j}\), at most one retained value occurs in each bin from \(j\) onward, so their sum is at most \(2^{1-j}\le4e_i\).
A retained zero is terminal, including when it is the first value.
For a difference \(D_i=T'_{i+1}-T'_i\), the equality \(\pi(g)D_i=D_i\rho(g)\) gives \(\rho(g)^*D_i^*D_i\rho(g)=D_i^*D_i\).
The spectral cuts of \(|D_i|\) commute with \(\rho(g)\), so both pieces intertwine.
The sum bound from (9) gives the claimed rank of \(B_i\).

The output supports of the \(B_l\) for \(l\ge i\) have join of trace at most \(16\sum_{l\ge i}e_l\le64e_i\).
This makes the partial sums Cauchy in measure.
By [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) the limit exists, still intertwines and has the same support bound on each remainder, by continuity of multiplication by the complementary projection.
In the telescoping comparison with \(T'_i\), the earlier bounded terms cost at most \(16(r_i+2r_i)=48r_i\) since the scales at least double.
Cutting \(T'_i\) at \(16r_i\) adds at most \(8e_i\) to the discarded rank, giving \(N_T(64r_i)\le72e_i\).
The first grid point at or above \(s\) is below \(2s\), and its representative has value at most twice that grid value, also for zero.
This proves (3) for the same \(T\) throughout the required range.

For \(K<\infty\), \(N_{b(g)}(s)\le K/s^p\) gives uniform tightness.
Each finite right endpoint sum for \(\eta(t^{1/p})\) is the mean of sums bounded by \(\tau(|b(g)|^p)\) by the spectral tail integral.
Passing to the integral on bounded intervals and then increasing the endpoint bounds the integral by \(K\), with only finite sums inside the mean.
For \(K>0\), \(s_0^p=K\) and (3) give
\[
  128^{-p}\tau(|T|^p)=\int_0^\infty N_T(128t^{1/p})\,dt
     \le K+144K.
\]
Conversely integrating the two-term bound gives \(\tau(|b(g)|^p)\le 2^{p+1}\tau(|T|^p)\) for every \(p>0\), and the operator norm bound is \(2\|T\|\) when \(T\) is bounded.
Either zero hypothesis gives the zero cocycle by faithfulness.

### Source scope

I found no unresolved mathematical or source dependency at these uses.
I reused the unchanged independent coverage of [R718](Yin_R_A0718_v1.md#finding) for rank cuts, [R828](Yin_R_A0828_v1.md#finding) and [R829](Yin_R_A0829_v1.md#finding) for the resolvent centers and normalization, [R851](Yin_R_A0851_v1.md#finding) and [R852](Yin_R_A0852_v1.md#finding) for the arbitrary group and walk theorems, and [R853](Yin_R_A0853_v1.md#finding) for the norm completion.
The [C872 compression](../../claims/Yin_C_A0872_v1.md#tail-control-and-covariance) bounds the error for each input before taking the mean.
The [sequential restriction in BHL21](../literature/BHL21/Yin_U001.md#separability-in-the-applications) suffices for the center arguments.
I accepted the recorded finite trace interface of FK86, §§1.2 and 1.4–1.5, pp. 271–272, for the complete topological star algebra, including its finite matrix amplifications.
[BCS14, Theorem 4.1](../literature/BCS14/readme.md#yin) concerns the full locally measurable algebra with its natural actions and serves only as a comparison.
I did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0914_v1.md#statement) | Two arbitrary unitary representations, both group algebra norm tests, countable symmetric walks, a common mean, simultaneous tails above each cutoff, all moment orders and the dense domain equivalence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0914_v1.md#argument) | Whole proof and each named input at use, including the affiliated column, both trace conventions, finite direct sums, spectral cuts of intertwiners, convergence in measure, dyadic constants, finite lower sums and extension from a dense domain. |
