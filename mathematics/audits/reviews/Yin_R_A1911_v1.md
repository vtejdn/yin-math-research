---
author: Yin
---
# Independent review of the two translations with prescribed cyclic laws

## Finding

At 2026-12-26T11:08 UTC I completed the independent mathematical review for Yin of [C1944 v1, initial decision of 2026-12-26T11:05 UTC](../../claims/Yin_C_A1944_v1.md#decision-initial).
I worked in isolation, with no role in developing the proof and no prior finding on this Claim or discussion of its development supplied to me.
I first checked the complete statement and argument against the two Task contracts and the cited mathematical passages.
Only after forming my judgment did I check the selected decisions and review coverage of C1935 and C12.

I find both constructions valid, including the constants uniform in the list and the function \(\psi\), the estimate on the whole low spectral space and the exclusion of the canonical trace.
The orthogonal ranges are those of \(P,Q_0\) in the coordinates of C1935 (6).
The original coordinate vectors \(u,v\) in the singular fiber have nonzero inner product.

### The singular fiber and the spectral estimate

The strict inequality gives \(B\ne0\) and \(-A/(2B)\in(-1,1)\), leaving room for a nonreal \(r\) of modulus less than one.
The matrix with columns \(u,v\) is invertible, so \(c,d\) are independent, and their squared norm difference is \(A+2B\operatorname{Re}r=0\).
Thus both prescribed transports extend to unitaries and give an exact solution of (1).
The first equation embeds the kernel into the first coordinate in each fiber.
The kernel in each four-dimensional fiber has dimension one or two, hence trace \(1/2\) or one under the normalized fiber trace and unnormalized outer trace.

Multiplication by \(\operatorname{diag}(g,h)\) preserves the squared norm of \(Z^*\xi\).
On \(E_t=\mathbf1_{[0,t]}(|Z^*|)\mathcal H^2\), each residual therefore has norm at most \(t\|\xi\|\).
For either coefficient pair \((s_i,t_i)=(e_1,e_2),(a,b)\), the absolute difference of the squared norms of \(s_i^*\xi,t_i^*\xi\) is at most \((\|s_i\|+\|t_i\|)t\|\xi\|^2\), by unitarity and the difference of squares.
This controls the compression of each \(D_i=s_i s_i^*-t_i t_i^*\) in operator norm.
The two columns of \(R\) in [C1935 (6)](../../claims/Yin_C_A1935_v1.md#two-columns) may be taken as \((1,z)^{\mathsf T}\) for the two distinct points on the unit circle with \(\operatorname{Re}z=-A/(2B)\).
The matrices \(R^*D_iR\) are hollow and real-linearly independent since \(R\) is invertible and only \(D_2\) has nonzero off-diagonal entry.
Their upper entries give an invertible real system for the real and imaginary parts of \(P^*Q_0\), where \((P,Q_0)^{\mathsf T}=R^{-1}|_{E_t}\).
Thus \(\|P^*Q_0\|=O(t)\) on all of \(E_t\), giving orthogonal ranges at zero.
This argument requires neither minimality nor a regular representation.

### Simultaneous density bounds

The two edges cannot share both endpoints, since then \(a,b\) lie on distinct coordinate axes and \(B=0\).
For distinct endpoint lines the prescribed unit vectors have inner product with imaginary part equal to a nonzero real determinant times \(\operatorname{Im}r\).
In dimension two their overlap therefore has modulus strictly between zero and one even after replacing either or both vectors by perpendicular unit vectors.
At a shared endpoint the path orientation and cyclic reduction force equal signs, so each extreme trace product has matching types there.
Every reduced cyclic reading has a transition between distinct lines, since following the edges throughout would give a closed walk in a forest without reversal.
There is exactly one way to attain each extreme degree \(p,-q\).
Its coefficient has modulus less than one and at least \(\kappa^{p+q}\) for a fixed positive \(\kappa<1\), by finiteness of the possible overlaps.

A constant eigenvalue would force the trace to have only degrees \(0,p-q\), with unit modulus constant term when \(p\ne q\).
This contradicts the extremes for mixed signs and the strict constant coefficient bound for one sign.
The discriminant has distinct extreme degrees \(2p,-2q\), since the determinant degree lies strictly between them.
Cyclic conjugation preserves the spectrum, and the scalar perturbation multiplies each word by a constant phase.
Hence every nonidentity word is excluded from acting identically on the arc, even for words outside the list.

For mixed signs the coefficient of degree \(2p\) in \(P_w\) is \(p(p-(p-q))=pq\) times the square of the top trace coefficient.
On the simple spectrum the eigenphase derivatives sum to \(p-q\), so the factorization of \(P_w\) gives \(|P_w|\le4L|\theta_j'|\) for either \(j\), using the product derivative bound \(L\) for the other branch.
For a positive word \(-\mathrm i w'(\theta)w(\theta)^*\) is a sum of conjugated rank-one projections.
For length at least two, cyclic rotation and conjugation give two terms projecting onto the perpendiculars of the distinct joining lines.
If \(s',t'\) are unit vectors on these perpendiculars, the sum of those terms has smallest eigenvalue \(1-|\langle s',t'\rangle|>0\).
There are only finitely many such pairs.
For one letter a zero derivative would put an eigenvector on both prescribed lines, and a repeated eigenvalue would make the unitary scalar.
Compactness gives the same type of uniform lower bound, with inversion preserving absolute derivatives.

After clearing negative powers the degrees are at most \(2L\), and the number of roots with multiplicity is \(O(L3^L)\).
The deleted arcs have total length \(O(L3^L e^{-C_2L})\), uniformly smaller than \(2\pi\) for large enough \(C_2\).
The retained arc of length \(\kappa\delta/8\) stays at least \(\delta=e^{-C_2L}\) from every root.
Factoring the polynomials gives the stated lower bound \(\kappa^{2L}\delta^{2L}\), and \(\kappa\delta\) for the degree-one cleared trace of \(g\).
The trace variation is smaller than the latter bound, so its arc mean is nonzero.
Each eigenphase varies by less than one turn and its derivative is bounded away from zero.
The reciprocal of the product of arc length and minimum absolute derivative, times \(2\pi\), bounds the density relative to Haar measure by \(\exp(C_3L^2)\).
Taking shortest periods, rotations and inverses loses no required law because conjugation preserves the law and nonzero powers preserve Haar measure.
Adding \(g,h\) also handles the empty list.

### Injective perturbations

Elimination gives \(y=gx\) and then (2).
The law of \(g\) on the arc has no atom at a possible root of \(a_1+a_2z\), and the constant case has \(a_1\ne0\).
Thus the leading determinant coefficient \(\det(h(a_1+a_2g))\) is nonzero almost everywhere.
Fubini allows a good phase in each prescribed positive interval.
The normalized test vector has residual \(|e^{\mathrm i\epsilon_j}-1|\|d\|/\sqrt2<e^{-T_j}\), giving trace at least \(1/2\) below that threshold in the block.
The weighted integral dominates \(\frac12\sum_j2^{-j}T_j=\infty\) by nonnegativity, independently of \(\psi\).
For \(T_{j-1}\le T\le T_j\) the tail has low spectral trace at least \(2^{-j}\), while \(\psi(T)\le2^{1-j}\), including \(j=1\).
The mixture preserves the density bound and the mean of \(g\), and every summand is injective.

### Correcting one law at a time

Cyclic reduction ensures the partial permutations have no slot conflict, including for a loop or two parallel edges.
Matching the remaining slots joins only vertices at depth \(L\).
The matrix units in the stated order read paths from left to right, and each generator matrix has one unitary entry in every row and column.
The cycle phase is initially Haar because every edge occurs once with exponent \(1\) or \(-1\).
Weighting by \(f(S)\) therefore preserves total mass.

For a reduced periodic reading of period \(\ell=|v_0|\le L\), every excursion off the cycle and back uses a matching edge, hence has length at least \(2L+1\).
Its free labels form a reduced word since distinct edges have distinct labels.
At a junction after deleting cycle edges, cancellation of \(\ell\) pairs would identify a rotation of \(v_0\) with an inverse rotation.
The corresponding reflection of the indices either fixes a letter or interchanges neighbors, both impossible under cyclic reduction.
Starting at an excursion boundary, each new block thus loses at most \(\ell-1\) initial letters and retains a suffix longer than \(\ell\) for the next junction.
The product cannot reduce to the identity.
A path avoiding all cycle edges is already reduced in the free labels.
These paths have zero regular trace for every positive power, with no bound on the number of periods.

A path confined to the cycle has constant direction.
Its repeated reading has least period both \(\ell\) and \(|w|\) by the shortest-block choice, forcing the same representative.
The reflection argument excludes reverse readings and minimal period gives one starting vertex.
The sole nonzero possible contribution is therefore the stated \(N_w^{-1}\int s^n f(s)\,dm(s)\) for \(w\).
Adjoints and uniqueness of Fourier coefficients of finite circle measures give (3), including the probability normalization at moment zero.

The phase rotation gives the four distinct exponents \(0,1,2,3\) in (2).
Removing the lowest nonzero power leaves \(P(0)\) a nonzero multiple of a unitary, even when some scalar coefficients vanish.
For every initial phase tuple the bounded polynomial \(\zeta\mapsto P(\zeta-1)\) thus satisfies [C12 (9)](../../claims/Yin_C_A0012_v1.md#one-variable-specialization-with-an-affiliated-constant-inverse) at \(1\).
In this bounded case its companion matrix has only countably many eigenvalues because any finite collection of distinct eigenspaces is algebraically direct and the bounded sum map equates their total trace with the trace of their join by polar decomposition.
The Schur complement of the lower bidiagonal block of the companion pencil is \(P(0)^{-1}P(z)\), so only countably many rotations can fail.
The kernel trace is measurable by the resolvent limit, allowing integration first over rotations.
Invariance of the original product law gives zero kernel trace before weighting, and absolute continuity gives the same conclusion after weighting.
Faithfulness and the first equation now give injectivity of \(Z^*\).

### Weights, regular trace and source scope

The product of \(|\mathcal V|\), the largest graph size and the common density bound is at most \(\exp(O_{a,b}(L^2))\), since there are at most \(4\cdot3^{j-1}\) distinct reduced words of each length \(j\ge1\) and each cycle vertex adds at most \(4\sum_{j=0}^{L-1}3^j\) tree vertices.
One may take the integer part of a nonintegral length bound throughout the construction.
Choosing \(C_4\) sufficiently large gives \(\eta N_w\|\rho_w-1\|_\infty/\beta\le1/2\) simultaneously.
Each \(f_w\) integrates to one and its correction cancels exactly \(\eta(\rho_w-1)\).
All weights are positive and sum to one, so the trace is faithful and normal.
The singular alternative retains kernel trace in \([\eta/2,\eta]\), and the injective alternative retains the divergent integral and at least \(\eta\psi(T)/2\) through \(e^{-T}\).
The factor \(1/2\) is absorbed by adding \(\log 2\) to \(C_4\) since \(L\ge1\).

Abstract freeness already holds on the arc part.
The mean trace of \(g\) there is unchanged under conjugation by powers of \(h\).
By Cauchy–Schwarz the \(L^2(\tau)\) norm of the average of \(n\) distinct such conjugates is bounded below by \(\sqrt\eta\) times the absolute value of this nonzero mean, contradicting the regular value \(n^{-1/2}\) for large \(n\).
Thus the two models test finite cyclic data and leave the canonical trace requirements of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) unresolved.

For source coverage I verified that [R1902](Yin_R_A1902_v1.md#finding) includes the compression calculation and [R38](Yin_R_A0038_v1.md#whole-argument-finding) includes the one-variable companion argument at the selected versions.
The separate attribution issue for extreme ranks in C1935 has no bearing on (6).
[L25](../../ledger/Yin_L_A0025_v1.md#a-two-dimensional-kernel-model) supplies the earlier three-law example for comparison only.
I found no missing substantive source input for the present argument.
This review covers the two cited interfaces and makes no fresh assessment of unrelated parts of the dependencies or their original literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1944_v1.md#decision-initial) | Fixed proposal of 2026-12-26T11:05 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1944_v1.md#statement) | All independent real pairs at strict crossing, all finite lists, both alternatives, uniform estimates including (Q), residuals and transformed component ranges. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1944_v1.md#argument) | Whole proof including the arc estimates, injective perturbations, every power in the cycle construction, injectivity of the correcting blocks, mixture and noncanonical trace. |
| [Finding](#finding) | [C1935](../../claims/Yin_C_A1935_v1.md#decision-reviewed-form-constraints) | Derivation of (6) on the entire low spectral space from the two residuals, unitarity and strict crossing. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | One-variable specialization (9) with bounded coefficients and invertible translated base value for each tuple of phases. |
| [Finding](#finding) | [L25](../../ledger/Yin_L_A0025_v1.md#a-two-dimensional-kernel-model) | Antecedent two-dimensional model and correction of three relative laws, used solely for comparison. |
