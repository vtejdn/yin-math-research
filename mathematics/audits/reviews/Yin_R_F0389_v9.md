---
author: Yin
---

# Independent review of the two minimum image dimensions and the ordinary square pencil

<a id="image-sum"></a>
## Finding on the original finite-variance arrays

Review performed on 2026-12-01T23:09 UTC for Yin.
I had audited the preceding whole-domain tall test and the supported terminal algebra, but did not develop this adaptation of local row regularization, moving channel planes, or the constant-height long principal chain.
I used the fixed v9, the necessary fixed predecessors and the local author manuscript of Rebrova and Vershynin.
For \(r+s>q\) and a regular real scalar substitution, in each of the two stated support branches the ordinary normalized logarithm converges in probability through all dimensions and almost surely along the whole dyadic sequence under each coupling; its full almost-sure limsup equals the finite free value.
This only requires the actual fixed second moments, including on the true diagonals, without assuming stability of a boundary Dyson solution or bounded invertibility at the free evaluation.

### External theorem and passage to the Hermitian rows

I directly read the title and Theorem 1.1 on printed and PDF page 2 of the 39-page author manuscript by Elizaveta Rebrova and Roman Vershynin, *Norms of random matrices: local and global problems*, at [the local PDF](../../literature/pdf/RV18--author.pdf).
The theorem takes a square iid matrix with centered unit-variance entries and \(0<\varepsilon\le1/6\); its exceptional probability is bounded by \(7\exp(-\varepsilon m/12)\), and zeroing one \(\varepsilon m\)-by-\(\varepsilon m\) submatrix gives norm at most \(C\varepsilon^{-1/2}\log(1/\varepsilon)\sqrt m\).
I checked that statement and its applicability here, without re-auditing the source theorem's proof.
The application is to the separately variance-normalized real and imaginary parts of a *strict cross rectangle* of a contiguous binary split; their within-edge dependence costs a union bound, and a zero-variance part is identically zero.
Removing the bad row indices from the first half and the bad column indices from the second half makes the original restricted Hermitian doubling coincide with the regularized doubling on every retained physical output, for every input column.
If the next dyadic dimension \(n\) is used for padding, normalization and final restriction cost at most \(\sqrt2\); a failure for the original unpadded event is bounded by the extended failure since successful extended deletions restrict to original ones.
At level \(j\), the total rank-deletion budget is \(O_g(n\varepsilon_j)\) plus one integer rounding per rectangle and the normalized restricted norm price is \(O_g(2^{-j/2}\varepsilon_j^{-1/2}\log(1/\varepsilon_j))\) by the direct sum across parents.
With \(\varepsilon_j=c_\delta/(j+1)^2\) both accumulated budgets have the claimed bounds, taking \(c_\delta\) sufficiently small.
For \(m\ge\log^4(n+3)\) we have \(\varepsilon_jm\gtrsim_\delta\log^2 n\), so even after \(O(gn)\) rectangles and parts the failures are summable over the original sizes \(N\).
The number of rectangles ever used is \(O(n/\log^4 n)\) at the finest retained scales and above, giving the rounding budget.
Within leaves of size at most \(m_0\), the \(O(gnm_0)\) potential raw edges exceed \(\sqrt n/m_0^2\) with individual probability \(O(m_0^4/n)\); the independent mark count has expectation \(O_g(m_0^5)\).
Its probability of linear size is summable by a Bernoulli upper-tail bound, and deleting both endpoints per mark controls the restricted leaf by its symmetrically clipped version of row sum at most \(1/m_0\).
The true diagonal cutoff costs bounded expected positions and summable probability of a linear count.
The row set thereby gives a uniform bounded norm on all remaining outputs for the original Hermitian colors and, by the same Hermiticity, for the two fixed channel pencils in either direction at every compressed prefix.

### Rectangles on variable channels and both old singular spaces

Testing \(L_m^*\), let \(d=q-r<s\), with a \(d\)-plane off \(S\) and arbitrary complex \(q\)-vectors on \(S\).
For fixed \(E,S\) and a fixed input-site block \(J\), the \(\ell^2\)-normalized site components produce a convex average of the row covariances \(\sum A_i^* u u^* A_i\).
Every summand has \(s\)-th eigenvalue uniformly positive; alternatively a top eigenvector of \(\sum v_jv_j^*\) shows the averaged \(s\)-th eigenvalue is at least the one-vector bound divided by \(q\).
The \(I\)-by-\(I\) arrays determine the columns to project out, at most \(dm+q|S|\) dimensions, leaving all \(I'\)-by-\(J\) true upper or conjugate cross coordinates independent under that conditioning.
The predetermined output set and energy-removal slack leave at least \(s(m-|J|-\delta_1 m)-dm-q|S|\ge c m\) large formal complex singular values.
The \(m/N\ge1/2\) prefix ratio keeps the \(N^{-1/2}\)-normalized radius a positive constant, and the real-form restriction preserves proportional rank on every true upper support.
Independent cross-row energies, deleted before the deterministic rounding estimate but paid by a prior union over output sets, give \(O(|J|)\) Hilbert--Schmidt energy.
The centered independent real-coordinate rounding grid uses at most \(q|J|\) complex dimensions, so its entropy can be made smaller than the fixed-vector probability exponent by choosing the fixed number of blocks last.
The union over exceptional full-channel input sets can be made smaller also than the row-energy exponent by reducing its fraction after the energy parameters are fixed.
The selected \(S,R\) and current low vectors may then depend on the whole realization.
On the single \(O(N^{-3})\) norm exception's complement a polynomial \(N^{-4}\)-mesh of orthonormal frames moves an off-\(S\) input with image error \(O(N^{-2})\); full \(S\)-components are untouched.
Prefixes and this plane net cost only polynomial factors against the rectangle probabilities.
For \(L_m\) the same check uses \(q-s<r\).

For any unit direction \(e\), outside \(S\) a small physical observation has squared size \(\sum_{i\notin S}\langle v_i,K_e v_i\rangle\) with \(K_e=\sum A_j e e^* A_j^*\).
The uniform \(r\)-th eigenvalue bounds the removed component in its top \(r\)-space by \(O(b_0)\) in norm, leaving an admissible input for the \(q-r\) plane test.
On the simultaneously regularized output rows of \(L_m^*\), the removed component costs \(O(b_0)\) in image norm, contradicting the constant rectangle floor for a sufficiently low unit vector.
Interchanging the coefficient family and its adjoint proves the actual right-frame estimate.
The arbitrary small input-site exclusions in this check cover all disjoint supports consumed by the eventual early probes, without conditioning any new draw on a future successful event.

### Fixed-height trims, coefficient detection and example

The invertible real substitution gives full rank over the free field at each positive native scalar dilation, by dividing the original substitution by that dilation.
The compact semialgebraic drift family supplies a uniform free small mass \(Ct^\kappa\) and finite free log; only its free part is used here.
At fixed small \(\eta\) first take \(\beta=\eta^{\kappa/2}\), \(b=\lfloor\beta N\rfloor\), terminal cutoff \(H=\lceil\log^2(N+3)\rceil\) and \(n_0=N-4H-b\).
The original weak laws at native scale \(\sqrt{n_0/N}\to\sqrt{1-\beta}\) put fewer than \(qb\) values below \(\eta\), since \(C(2\eta)^\kappa\ll\beta\).
They give the clipped log at that scale, including upper-tail control, for all-size probability and along the dyadic targets with their actual inherited coupling of the distinct prefix sizes.
Removing \(qb+H\) or \(qb+2H\) bottom factors costs \(O(\beta(1+|\log\eta|)+\eta^\kappa)\) after normalization by \(qN\), using one common bounded bulk upper quantile and the free clipped low tail.
For each paired step the old compression either gains \(2q\) factors above \(\eta\) or the more restrictive tail still has \(d_i/2-q\) genuinely low directions.
The two true projected marginals then give volume floors \((c\sqrt{d_i/N})^q\); their common reflected raw coordinates need only a union bound.
The whole projected border has conditional expected squared norm \(O(d_i/N)\), so a cutoff \(e^{t d_i}\sqrt{d_i/N}\) and matching exponential sphere mesh preserve \(Ce^{-c d_i}\) errors for small fixed \(t\).
Summing the loss over the arithmetic progression of deficits costs \(O(b(1+|\log\eta|+\log(N/b))+H\log N)\), whose normalized limsup tends to zero as \(\eta\downarrow0\).
The same fixed clipping at the two terminal product indices supplies their upper comparison and hence the adjacent bottom loss.

For \(B_i=M^{-1}A_i\), the minimum image dimensions are still \(r,s\), since the normalizing fixed matrix acts invertibly on the output of the forward tuple and on the tested input of the adjoint tuple.
Any proper nonzero common invariant space would have dimension at least \(r\), while its invariant adjoint orthogonal complement has dimension at least \(s\), contradicting \(r+s>q\).
Burnside's theorem and simplicity give the full matrix algebra as span of nonempty words; all the reflected normalized tuples have the same irreducibility.
When the fixed real symmetric source argument or the nonstandard-letter ideal isolates each \(A_k C^* A_j\), their simultaneous vanishing forces \(C=0\) because the joint ranges span and the common kernel is zero.
In the adjoint-equivalent case one constant left multiplier Hermitianizes every coefficient and the drift, and the dimension argument and physical lower margins can be run on that transformed tuple.
The fixed-height old rank guards, \(O((H N^{1/8})^2)=o(N)\) erased sites, and the two genuine frame observations thus furnish the initial and regular targets in the actual supported space.
The terminal log price \(O(H^3\log N/N)\) vanishes and \(H N^{-1/16+o(1)}\) is dyadically summable.
After \(N\to\infty\), take a countable \(\eta\downarrow0\); free log continuity at unit dilation and the original pathwise upper bound finish both modes and the full limsup.
For the example all real symmetric matrices missing their \((1,1)\)-entry send \(e_1\) into an exactly \(q-1\)-dimensional range; on any vector with nonzero lower part the lower symmetric block spans the full lower space, and the first coupling supplies the remaining direction.
Hence \(r=s=q-1\), and exchanging the first two channels with identity on the others yields an invertible member of the coefficient span for every fixed symmetric drift after scaling.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Two minimum image dimensions](#image-sum) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Two minimum image dimensions](#image-sum) | [Exact theorem](../../claims/Yin_C_F0385_v9.md#statement) | Two original support regimes, bare second moments, prescribed drift and whole-dyadic convergence. |
| [Two minimum image dimensions](#image-sum) | [Physical row regularization](../../claims/Yin_C_F0385_v9.md#argument) | External Theorem 1.1 scope, disjoint iid rectangles, both true physical ends, small leaves and diagonals. |
| [Two minimum image dimensions](#image-sum) | [Varying channel-domain estimate](../../claims/Yin_C_F0385_v9.md#mixed-domain) | All input exceptions, output removals, plane nets, genuine supported raw coordinates and uniformity over prefixes. |
| [Two minimum image dimensions](#image-sum) | [True left and right frames](../../claims/Yin_C_F0385_v9.md#low) | Constant restricted-row norm, \(r+s>q\) margins and all input erasures. |
| [Two minimum image dimensions](#image-sum) | [Fixed-accuracy two-moment principal chain](../../claims/Yin_C_F0385_v9.md#trim) | Order of \(\eta,\beta,N\), clipping costs, projected norm net, determinant targets, ordinary probability bounds. |
| [Two minimum image dimensions](#image-sum) | [Example with a zero frame](../../claims/Yin_C_F0385_v9.md#example) | Image dimensions and an invertible real coefficient combination. |
| [Two minimum image dimensions](#image-sum) | [Whole original cross-rectangle proof](../../claims/Yin_C_F0385_v8.md#projection) | Output dimensions, complex singular transfer and true real inputs. |
| [Two minimum image dimensions](#image-sum) | [Rounding and high row costs](../../claims/Yin_C_F0385_v8.md#rounding) | Uniform Euclidean net and separate conditional row-energy event. |
| [Two minimum image dimensions](#image-sum) | [Algebraic free mass bound](../../claims/Yin_C_F0195_v2.md#argument) | Compact full free drift family at a fixed prescribed energy. |
| [Two minimum image dimensions](#image-sum) | [Projected net and terminal](../../claims/Yin_C_F0385_v1.md#trim) | Expected squared projected norm and exponential mesh. |
| [Two minimum image dimensions](#image-sum) | [Nonstandard-letter ideal](../../claims/Yin_C_F0385_v5.md#ideal) | Correct eligible old-field detection on the second original support branch. |
