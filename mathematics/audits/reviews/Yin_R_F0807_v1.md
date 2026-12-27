---
author: Yin
---

# Failure of the full first matching for centered Bernoulli letters

## Finding

On 2026-12-27T19:09 UTC an isolated agent for Yin independently checked the whole [candidate of 2026-12-27T19:06](../../claims/Yin_C_F0803_v1.md#decision-sparse-indicators-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and the review instructions, with no development discussion, author defense or prior findings.
I checked the cited interfaces and the directly linked definitions used below.

**Verdict.** The proof establishes the obstruction in both versions under the prescribed omission, with the full unprojected middle forces and first axes avoiding \(F\).
I found no mathematical gap or missing substantive source for these conclusions.
The argument leaves open Brown convergence and the ordered derivative bounds themselves.

### The sample and both kernels

In the [original numerator](../../claims/Yin_C_F0663_v1.md#obstruction) the first row and column units and \(E_{22}\) remain in the noise span after the substitution.
A subspace meeting the complement of the first-coordinate hyperplane has full image span.
On that hyperplane the drift plus \(E_{22}\) is the identity and the first row units add a dimension for each nonzero subspace.
Equivalence between distinct regular levels would fix all first row and column units by a two-sided change, forcing inverse scalars and leaving the drift unchanged.
The entire middle block is therefore a single nonconstant strict type.
The real coefficient vector of \(A\) has squared norm six, so the normalized Fock creation and annihilation sum has the standard semicircle law.
There is no atom at zero and faithfulness gives injectivity, which passes to triangular \(Q(s)\).

For sufficiently large sizes the normalized Bernoulli entries have second moment \(1/n\), vanish in maximum modulus uniformly over the allowed parameter interval and have two atoms separated by more than \(2n^{-4}\).
Thus the Lindeberg condition holds and each capped summand in (1) equals \(d_n/(2n)\).
The success graph has total expected degree at most \(30d_n\) at each site, with \(\log(2+30d_n)=o(\sqrt{d_n/2})\), as required for the fixed-depth estimate.
Every actual strict upper entry is nonzero.

The three failure bounds are \(O(d_n n^{-1/2})\), \(O(d_n^2 n^{-1/2})\) and \(O(d_n n^{-3/4})\).
Independence of the crossing edge sets gives the binomial count before any conditioning, so its lower-tail error is at most \(4/\mathbb E|K|=n^{-1/4+o(1)}\).
The union bound and dyadic summability require no cross-size independence.
The determinant product can include every pattern satisfying the three combinatorial restrictions, irrespective of the lower bound on \(|K|\) that depends on \(p\).
After scaling away the crossing factors, \(u={\rm i},v=-{\rm i}\) leaves the lower block \(-2{\rm i}(\mathbf 1\mathbf 1^{\mathsf T}-I)\).
For \(a=T^{\mathsf T}x\ne0\) real, supported on \(s<n/3\) sites, the inverse of the parenthesized matrix has quadratic form at most
\[
             -\left(1-\frac{s}{n-|F|-1}\right)\|a\|^2<0 .
\]
Disjoint nonempty row supports give injectivity, so the Schur complement is invertible over \(\mathbb C\) as well.
If there are no crossing rows the lower block alone suffices.
The finite product is nonzero on some point of the allowed open rectangle, giving both parameters before sampling.
Cancellation on \(K\) and this invertibility give precisely \(\ker A=\mathbb C^K\).
Triangular substitution gives the two asserted kernels of \(Q,Q^*\), and each crossing entry of \(XE\) outside \(F\) equals \(-v/\sqrt n\).

### The simultaneous equations

The [group order](../../claims/Yin_C_F0628_v1.md#actions) is reversed in the upper triangular convention.
The [signed changes](../../claims/Yin_C_F0653_v1.md#signed) preserve that flag and the two summands.
In the original order the restored middle source is arbitrary on \(O_1\), the first source is zero and the possible last source is orthogonal to \(\ker Q\) since \(F\) was omitted.
Projecting the first equation onto \(\ker Q\) eliminates the transverse border.
The last equation then requires \(y\perp\ker Q\), and the middle equations give \(y=Q^\dagger(b_y-Bx)\) and \(Lt=\pi_{\ker Q^*}(Bx-b_y)\).
For a unit source in denominator channel two at an ordinary site, the resolvent term tends to zero at infinity and the remaining scalar is
\[
               -\frac v{\sqrt n}\mathbf 1^{\mathsf T}(L^*L)^{-1}\mathbf 1<0 .
\]
Consequently the force functional is nonzero off finitely many levels, also after the invertible channel changes.
Conditioning on the sample and integrating the Gaussian null sets over regular levels gives (13) almost surely for almost every level.

On channels two through four of the first original group, each normalized noise is strictly lower triangular in channel blocks and each drift factor is lower triangular.
Three noise factors therefore suffice for vanishing on this subspace even with auxiliary blocks and intervening drift factors.
The unbordered first output depends only on this group, and the signed summands cannot mix.
Each term of (11) hence has zero first group on the chosen column by (3), whereas the target has nonzero third component there for every mark.

For actual matching the common equation \(\alpha_xGf=0\) identifies \(\beta_x\delta\) with the full increment on the solution.
Every changed edge avoids \(F\), so the first two channels of \(\dot Q^*r\) vanish even for complex linear combinations of axes.
The same border projection applies.
It follows that \(r'_1=Et'\) and \(r'_2=-XEt'\).
The stacked condition \(R_hG\beta_x=0\) kills all physical coordinates at each primary center, a property preserved on undoing the channel changes.
One such center forces \(\mathbf 1^{\mathsf T}t'=0\), hence \(r'_2=0\) outside \(F\), even though \(t'\) itself may survive.
The marked right equation now forces \(\xi_0Y_*v\mathbf 1^{\mathsf T}t/\sqrt n=0\), and every \(Y_*\) is nonzero.
Thus the first-coordinate row vanishes on the whole simultaneous kernel, including any additional left equations, with zero supremum at every ordinary comparison site.
No bound on the number or size of the directions was used.

### Fixed subspaces and exceptional levels

For the path witness the first four and last two letters contribute nothing to \(B,C,D\).
The first denominator channel of \(B\) receives the edge from \(h\) to \(n\), with \(n\notin K\), and \(C=0\).
The chosen component of \(\mathbf 1^{\mathsf T}(L^*L)^{-1}\) remains nonzero for a small perturbation because \(L^*L\ge I\).
Thus \(b\) is a nonzero multiple of the endpoint row and the first \(n\) path powers reach one new vertex each.
The kernel of \(Q\) stays fixed throughout the nine variable letters, so the inverse used for \(Q^\dagger\) has no real singularity.
For each indicator pattern the parameter map covers a product of open intervals in those real entries.
The nonzero rational determinant cannot vanish identically on that product, and clearing denominators and multiplying over the finite pattern set gives one deterministic choice for all admissible patterns.

For each nonzero \(a\) some \(bR_n^j a\) with \(0\le j<n\) is nonzero.
The corresponding Laurent coefficient of \(b(R_n-z)^{-1}a\) proves nonvanishing outside a finite set of levels.
For each fixed finite list of nonzero site subspaces one may select such a vector in each and take the union of their exceptional sets.
Channel changes preserve the full middle space over each subspace, and a nonzero force can be rescaled into its unit ball.
This argument applies pathwise even to sample-dependent lists fixed over levels.
It gives no single exceptional set uniform over all lists and requires no such set.
The counterexample concerns enforcing full matching on these domains, leaving open other ways to control the tested contractions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0803_v1.md#statement) | Both obstructions, omission, forcing, probabilistic and coupling quantifiers. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_F0803_v1.md#argument) | Uniform probability bounds, deterministic choices, exact null spaces and (12). |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0803_v1.md#obstruction) | Full force, stable action and simultaneous homogeneous kernel at every ordinary comparison site. |
| [Finding](#finding) | [Restricted domains](../../claims/Yin_C_F0803_v1.md#ordered) | Cyclicity, simultaneous pattern choice and list-dependent level exceptions. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluations and scope of the almost sure question. |
| [Finding](#finding) | [Reproduction](../../claims/Yin_C_F0800_v1.md#matching) | Equation (11) on the actual solution stack. |
| [Finding](#finding) | [Stacked axes](../../claims/Yin_C_F0643_v1.md#matching) | Full primary extraction and marked right and left equations. |
| [Finding](#finding) | [Earlier obstruction](../../claims/Yin_C_F0663_v1.md#dynamic) | Comparison with the single-site obstruction and endpoint path witness. |
| [Finding](#finding) | [Original family](../../claims/Yin_C_F0800_v1.md#example) | Thirteen-letter realization and distinction from the spectral conclusion. |
| [Finding](#finding) | [Fock model](../../claims/Yin_C_F0740_v1.md#pencil) | Standard semicircular law for a unit real coefficient vector. |
| [Finding](#finding) | [Concentration and support](../../claims/Yin_C_F0800_v1.md#conditions) | Capped probabilities and actual support in (1) and (2). |
| [Finding](#finding) | [Graph estimate](../../claims/Yin_C_F0800_v1.md#graph) | Fixed-depth bound on the independent success indicators. |
| [Finding](#finding) | [Physical slots](../../claims/Yin_C_F0659_v1.md#slots) | Initial full unprojected force on ordinary nonreserved sites. |
| [Finding](#finding) | [Omission](../../claims/Yin_C_F0623_v1.md#certificates) | Inclusion of the deterministic initial interval containing the isolated sites. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0621_v1.md#border) | Transversality, equation order and the middle Moore–Penrose solution. |
| [Finding](#finding) | [Stable factorization](../../claims/Yin_C_F0800_v1.md#paths) | First-group restriction of the normalized actions in (3). |
| [Finding](#finding) | [Common conditions](../../claims/Yin_C_F0636_v1.md#statement) | The two common vanishing conditions and homogeneous marked response. |
| [Finding](#finding) | [Coordinate test](../../claims/Yin_C_F0635_v1.md#statement) | Zero first-coordinate supremum in (1). |
| [Finding](#finding) | [Ordered tests](../../claims/Yin_C_F0781_v1.md#statement) | Restricted site domains and limits of the implication for derivative bounds. |
| [Finding](#finding) | [Coefficient units](../../claims/Yin_C_F0663_v1.md#obstruction) | Strict expansion, nonconstancy and location of the extra numerator units. |
| [Finding](#finding) | [Three groups](../../claims/Yin_C_F0628_v1.md#actions) | Original and reversed orders and transformation of the normalized algebra. |
| [Finding](#finding) | [Signed flag](../../claims/Yin_C_F0653_v1.md#signed) | Separate summands and triangular changes within the physical flag. |
