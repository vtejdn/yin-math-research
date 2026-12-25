---
author: Yin
---

# Independent review of the linear spectral bound for noncyclic returns

## Finding

At 2026-12-25T06:39 UTC I independently checked the full statement and argument of [C1889 v1 through its initial decision](../../claims/Yin_C_A1889_v1.md#decision-initial).
I was a separate agent uninvolved in developing the proof.
I read the fixed proposal and then the invoked arguments in C1885 and C1368, without proposer discussions, defenses or prior findings on the proposal.
The three alternatives, constants, consequences and sharpness claims pass.
This finding concerns the stated comparison problem only.

### Singular values and the inverse trace

Coefficient domination gives both form bounds by absolute values and the unitary action of each label on a type.
On the low spectral subspace of \(|T|\), the form of \(Y=\operatorname{Re}T\) is at most \(h\) times the squared norm.
Projection onto the corresponding low subspace of \(Y\) is therefore injective there, and polar decomposition gives the trace inequality even when the image is not closed.
Integration against \((h+t)^{-2}\,dh\) for \(h>0\) compares the shifted inverse traces.
For \(\lambda>0\) the norm estimate gives the asserted gap and integrality gives \(\lambda^{-1}\le M^{k-1}\), hence a uniform linear bound.

In [C1885's inverse comparison](../../claims/Yin_C_A1885_v1.md#eliminating-the-other-types) the normalized nonnegative kernel has norm at most \(1-t/(H+t)\) by the absolute vector bound.
The dominated series applies to the Hermitian \(Z\) here.
The [two-site elimination](../../claims/Yin_C_A1885_v1.md#two-sites-on-a-cyclic-subgroup) only needs distinct sites and nonnegative entries of the complementary inverse.
With unequal diagonal entries the inverse of the two-site compression of \(G\) has off-diagonal entry \(-s/(x_i^2x_j^2-s^2)\le-w\).
Thus each deficit is at most \(s/(x_ix_j+s)\le1/2\), and a loop at the same site contributes zero.
Integral weights bound the number of terms by the row sum and give \(x_j\le Mx_i\) from \(w x_j^2\le(D_{ii}+t)s\) for \(t\le1\).

Connectedness propagates positivity of the minimizing vector and bounds the ratio of extreme \(x_i\) by \(M^{k-1}\).
For \(\lambda<0\) and \(0<t\le\min(1,|\lambda|/2)\), testing against this vector bounds the smallest \(x_i^2\) by \(2M/|\lambda|\).
After removing all factors of the variable from the integral characteristic polynomial, the remaining constant term has modulus at least one.
Together with the row sum bound this yields \(1/|\lambda|\le M^{k-1}\) even with zero eigenvalues, hence \(\max_i x_i^2\le2M^{3k-2}\).
Summation and monotone convergence give (1), including exclusion of a kernel.
The finite inverse integral on \((0,h]\) tends to zero and dominates \(F(h)/h\).

### Critical case and growth

For \(\lambda=0\) the same positivity argument forces a simple nullspace.
The diagonal cofactors are proportional to \(v_i^2\) and lie between \(1\) and \(H^{k-1}\) by integrality and orthogonalizing the Gram vectors, including the empty determinant at \(k=1\).
With the first entry linear, the cross term for an oriented edge is \(-\operatorname{Re}(Z_{ji,g}\langle P\delta_{(j,g)},P\delta_{u_i}\rangle)\).
The diagonal terms sum to \(\mathrm t(PD)\) by \(Bv=0\), while \(\|TP\|\le h\) gives the upper bound without commutation.
Each mean lies in the unit disk, and \(wv_iv_j\ge1\) allows the stated phase choice.
Right translations and the triangle inequality give error at most \(\sqrt{q/k}/2\) on a return of length at most \(R\).
For \(p_i\ge q/k>0\), distinct endpoints then contribute at least \(V_i(R)p_i^2/4\) to the squared column norm \(p_i\), giving (2).

Reversed paths give conjugacy and cancellation of tree paths gives symmetric generators of length at most \(2k-1\).
In [C1368](../../claims/Yin_C_A1368_v1.md#virtually-cyclic-vertices) the averaged exponent on the centralizer of the normal cyclic subgroup has finite kernel and cyclic image.
Torsion-freeness kills the kernel and excludes any element outside the centralizer since its square would lie in that kernel.
Thus a nonidentity generator here has infinite order and its cyclic subgroup has infinite index.
The coset graph supplies \(s+1\) representatives of length at most \(s\), and right multiplication by the indicated powers preserves each left coset.
This gives \(V_i(R)\ge(r+1)^2/4\ge R^2/[4(2k-1)^2]\), even for \(r=0\).
Substitution gives the factor \(128k^2(2k-1)^2H^{k-1}\) in (3).
For \(L^*L\) the threshold is the square of the singular value threshold.

### Sharpness and sources

The scalar torus symbol \(4-2\cos\theta-2\cos\phi\) has a unique quadratic zero, so its sublevel area is of order \(h\).
For integral \(n\ge2\) the Gram example has maximal diagonal \(n^2+4\), adjacent weights \(n\) and the two independent loop labels.
The geometric vector annihilates the augmented rows.
On its trace-one graph the final two rows cost at most \(8n^{2-2k}\) times the squared norm, so projection onto the closed spectral interval has trace at least one by the same injectivity argument.
This forces growth of order at least \(H^{k-1}\) in the coefficient.

I found no missing substantive source input.
The two cited arguments supply the required steps at the indicated scopes without the infinite-order hypothesis from the line estimate or the graph hypotheses from the denominator theorem.
I did not review those broader results or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1889_v1.md#statement) | All three alternatives, uniformity, return hypotheses, sharp exponents and the Gram consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1889_v1.md#argument) | Complete proof including the nonnormal comparison, constants, phase identity, growth argument and examples. |
| [Finding](#finding) | [C1885](../../claims/Yin_C_A1885_v1.md#decision-reviewed-line-bound) | Inverse domination and the two-site Schur complement with unequal diagonals. |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Cyclicity of a torsion-free virtually cyclic group. |
