---
author: Yin
---

# Principal trims and punctured vectors for general real factors in the repeated-color polynomial

<a id="polynomial-factors-trims-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:56 UTC a separately assigned reviewer for Yin checked the [fixed fifth version](../../claims/Yin_C_F0367_v5.md#statement).
I did not develop this general-factor construction or consult its draft, development discussion or author explanations.
I had reviewed earlier pure-power material, including the terminal theorem for that other family.
I find the stated two principal trims, adjacent loss and punctured pure-direction estimates supported for the original independent real finite-variance Wigner colors and each fixed pair of real coefficient polynomials of exact degrees at least two.
This review makes no ordinary terminal determinant finding for this enlarged family.

### The two conditional fixed-vector tests

For the left scalar equation freeze \(X\) and a complex unit vector \(f\).
Writing \(t=\|F(X)f\|\), the top component of the formal \(q\)-rectangle alternating difference of \(G(Y)F(X)f+XYf+f\) contains only \(b_q\) times the ordered path through all \(q\) disjoint rectangles.
On the final panel a length-\(q\) walk traversing all the distinct path edges must start at the opposite end and take each edge in its correct order; the symmetric reflected reverse walk ends elsewhere.
All lower terms of \(G\) and the affine term are lost in this difference.
One real component of \(F(X)f\) has norm at least \(t/\sqrt2\); starting on its largest-coordinate panel preserves a fixed fraction depending only on \(q\).
The resulting independent normalized rectangular differences give a fixed positive multiple of \(t\) except with exponential failure in \(l\), which transfers through the Cartesian product difference to the original raw draws.
For \(t\ge N^{-4D}\), \(N^{-5D}\) is below that width for large \(N\), even with a small but fixed nonzero leading coefficient.

When \(t<N^{-4D}\), \(\|G(Y)F(X)f\|\le C_{G}N^{2q-4D}=o(1)\) on the separately paid original norm guard.
For one real or imaginary component \(u\) of \(f\) of norm at least \(1/\sqrt2\), the largest \(\lfloor\theta l\rfloor\) coordinates have norm bounded below.
After freezing the remaining entries of \(Y\), its genuine rectangular contribution to \(XYu\) is
\(X_{:,J}Uu_I+X_{:,I}U^\mathsf T u_J\), with the same independent raw array \(U\) in both positions.
Projection off \(\operatorname{ran}X_{:,I}\) kills the second contribution exactly.
Zero-padding the removed \(I\) columns and then projecting costs at most \(2|I|\) ranks.
The frozen \(X\) has \(c_0l\) singular values above \(c_0\) on the exponential one-color guard, so shrinking \(\theta\) leaves a positive fraction above a fixed threshold in \(\Pi X_{:,J}\).
The raw rectangular map to \(Uu_I\) times its transpose is \(\|u_I\|^2 I_J/N\).
Consequently the composed map has order \(l\) singular values at least \(c/\sqrt N\), giving the fixed-radius lower-tail bound for any translated target via the finite-variance projection theorem.
No conditioning on a successful norm guard is used to draw the still-hidden rectangle.
For the right equation the same calculation freezes \(Y\), tests \(G(Y)f\) using \(p\) rectangles of \(X\) at large norm, and uses the surviving \(YXf\) and projection off \(\operatorname{ran}Y_{:,I}\) at small norm.
No condition that the zeros of \(F,G\) be at the origin is present.

### Punctured directions independent of the opposite color

The polynomial tested for erasure is a normalized complex \(H\), distinct from the fixed factor used in the scalar equation.
The coefficient mesh \(N^{-40D}\) costs \(o(N^{-30D})\) in operator norm on the fixed-degree polynomial full norm guard.
The rounded spectral sublevel is covered by at most \(d\) fixed mesh intervals under the earlier interpolation calculation, with rank \(O_d(l/\log^2N)\) uniformly; the constant-polynomial case gives no small sublevel.
On the complementary spectral space the normal polynomial in the frozen symmetric matrix is invertible there with norm at most \(N^{4D}\) for its inverse.
If \(\pi_{T^c}H(X)f\) is too small, applying that inverse to the residual off \(T\) puts \(f\) within \(2N^{-26D}\) of the stated sum of the sublevel space and the projected inverse image of the erased coordinate space.
This latter image, of dimension at most \(|T|\), must be included.
The space and \(T\) do not depend on the independent opposing color.
Taking unit-vector nets of mesh \(N^{-12D}\) in these complex spaces, all support choices and the two finite-dimensional coefficient and shift meshes has total entropy \(o(l)\).
The induced residual is \(O_{F,G}(N^{-12D+2d})<N^{-5D}\).
Both branches of the preceding conditional test apply to the rounded vector with its actual frozen value of \(t\); there is no need to preserve a branch label during rounding.
The resulting exponential failure absorbs these nets, and up to \(N\) fixed near-full minors can be unioned apart from the separately paid marginal norm and interval-count exceptions.
This proves the two punctured assertions for all the declared unit vectors and polynomial directions on compact nonreal shift regions.

### Horner channels and physical product initialization

Substitution in the identity-pivot equations gives
\(v_i=(\sum_{k=i}^q b_kY^{k-i})f\), \(u_j=X^jG(Y)f\), \(t=Xf\).
Inserting these quantities in the root row gives precisely \(1+F(X)G(Y)+YX-wI\) with the input order preserved.
On the adjoint graph the \(u_j\) component is \(\sum_{k=j+1}^p a_k X^{k-j}g\) and the \(v_0\) component is \(F(X)g\); these follow by back substitution from \(u_{p-1}\), including the root contributions \(a_{j+1}Xg\).
For a residual pencil vector of sufficiently small inverse-power size, multiplying at most \(d+1\) bounded-polynomial-norm factors gives the stated errors, a physical-component norm at least \(N^{-3D}\), and normalized scalar residual below \(N^{-12D}\).

I recomputed the incoming raw coefficients in the selected \(X\) columns \(v_0,u_1,\ldots,u_{p-1}\) as
\(\sum_{k=j+1}^p a_k X^{k-1-j}g\) for \(0\le j<p\).
For instance the \(v_0\) column takes \(a_1g\) from the root and the \(u_1\) component from the next row.
The other incoming columns \(v_1,t\) have coefficients \(F(X)g,g\) from the independent \(Y\) draw.
The outgoing \(v_i\) rows take \(\sum_{k=i+1}^q b_k Y^{k-1-i}f\) from the true \(Y\) row, with the last equal to \(b_q f\), and \(u_1,t\) take \(G(Y)f,f\) from the same true reflected \(X\) row.
The two longer lists have triangular coefficient matrices with nonzero diagonal \(a_p,b_q\); each shorter pair is independent in coefficient space because its exact polynomial degree is positive.
All lower bounds may depend on the fixed coefficient tuples.
For each auxiliary unit direction at least one of its two independent-color coefficient groups has norm at least \(1/\sqrt2\).
Using the unpunctured portion of the just-proved test and the graph error gives the asserted lower norm on the full pertinent low frame for that one auxiliary direction.
It does not assert transversality for two separately sampled old vectors.

The unequal-volume inequality applies to \(p+2\) incoming and \(q+2\) outgoing directions by using the adjoint if their order is reversed.
It gains \(d+4\) factors per \(d+1\) new physical dimensions, so the deficit drops by three.
If few old values are small, old compression alone supplies those factors.
Otherwise the two complementary singular frames each contain at least \(\lfloor s/4\rfloor\) tested low directions, and the original stacked independent physical coordinates supply their projected floor \(cN^{-C_d}\sqrt{s/N}\) outside \(Ce^{-cs}\) per fixed auxiliary direction.
The conditional raw norm cutoff \(N^2\) costs \(O(N^{-3})\) and permits a polynomial net in the fixed-dimensional unit spheres.
The two sides use reflected versions of the same entries and the argument uses a union bound, not an independence product.
With \(b=\lfloor n/\log^3(n+3)\rfloor\) the total loss \(O(b\log N)\) is sublinear and all per-step failures summed over the chain are summable for either \(h_n\) or \(2h_n\).

At the native minor scale the fixed affine coefficient family has scalar triangular complement \(1+F(ax)G(ay)+a^2yx-w\), with highest noncommuting word coefficient \(a_p b_q a^{p+q}\) bounded away from zero on \(1/2\le a\le2\).
Thus the pivot and scalar fullness give the compact full-pencil input for the free small-singular estimate, with dimension fixed and polynomial norm bounds sufficient for the finite two-moment initialization and omitted-factor comparison.
This supplies both trimmed scalar limits at every prescribed moving nonreal sequence and the original normalization by \(N\).
Fubini followed by positive-log control and the disk \(L^2\) negative-log bound for the monic characteristic potential gives the claimed local planar \(L^1\) convergence under each coupling.
The difference of the two retained logs bounds the weighted adjacent negative value up to the \(h_n\) omitted positive logs, which cost \(O_{F,G}(h_n\log N)\) on the norm guard.
I reused the earlier fixed free and finite initialization and projected-column theorems at their selected scope and did not re-audit the external dependencies of those theorems.
No ordinary log convergence, Brown limit or microscopic lower bound for these polynomial factors follows from the present principal trims alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Two trims and punctures](../../claims/Yin_C_F0367_v5.md#statement) | All fixed real factors of the stated exact degrees, original real two-moment laws, near-full normalization and coupling quantifiers. |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Two fixed-vector tests](../../claims/Yin_C_F0367_v5.md#argument) | Highest independent-color product and residual single rectangle with its actual reflection. |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Punctured directions](../../claims/Yin_C_F0367_v5.md#punctures) | Complex polynomial mesh, spectral inverse, erased support entropy and uniform near-kernel exclusions. |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Horner realization](../../claims/Yin_C_F0367_v5.md#channels) | Both graph directions, selected genuine row/column coordinates and coefficient-basis conditioning. |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Retained products](../../claims/Yin_C_F0367_v5.md#assembly) | Three-unit deficit decrease, finite-variance initialization, pointwise and planar trims, adjacent loss. |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Previous pure-power assembly](../../claims/Yin_C_F0367_v4.md#assembly) | Applicable unequal-volume growth, special original laws and scalar passage. |
| [Whole-proof finding](#polynomial-factors-trims-whole-proof) | [Finite-variance projection](../../claims/Yin_C_F0186_v41.md#flattening) | The actual independent rectangle or stacked column and translated fixed target. |
