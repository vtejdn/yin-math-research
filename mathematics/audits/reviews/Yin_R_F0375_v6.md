---
author: Yin
---

# Principal trims for a full rectangular list of ordered two-color words

<a id="ordered-array-trims-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T20:09 UTC a separately assigned reviewer for Yin checked the [fixed ordered-array version](../../claims/Yin_C_F0367_v6.md#statement).
I independently reviewed the preceding factorizable-polynomial trim but took no part in this new degree-selection, affine rectangle or incoming-column construction.
I did not consult its working draft or author development discussion.
I find the two retained scalar limits, their moving nonreal and local planar modes, their adjacent loss and the punctured pure polynomial bounds supported for every fixed real array with \(c_{pq}\ne0\) under the stated original real Wigner laws.
No condition on the numerical rank of the whole coefficient array is needed.
The statement concerns these trims, without an ordinary all-factor determinant or Brown limit.

### Fixed-vector test with all lower words present

On the left the adjoint groups as \(f+\sum_{b=0}^q Y^b B_b(X) f+XYf\).
Fixing \(X,f\) fixes each leading vector before any \(Y\)-rectangle draw.
For the largest \(j\ge2\) above its threshold, every \(e>j\) has contribution at most \(N^{2e-A_e}\) on the polynomial norm guard; \(A_e-A_j\ge4d+10>2e\).
These discarded terms are thus \(o(N^{-A_j})\).
The \(j\) consecutive true independent rectangles and their reflected transposes isolate on the terminal panel the unique forward path through all \(j\) edges.
All lower powers and the reversed affine term vanish in the alternating difference of the shortened polynomial.
The original transfer uses the \(2^j\)-point independent product resampling before any future norm conditioning.
It gives exponential cost for width a fixed fraction of the actual leading norm, hence covers the \(N^{-D}\) residual and the omitted upper terms on the separate original norm guard.

With no such \(j\), choose the larger real component \(g\) of \(f\) and put \(h=B_1(X)g\), real by the coefficient and input assumptions.
The \(\lfloor\theta l\rfloor\) largest coordinates of \(g\) have a fixed positive norm.
The single \(Y_{JI}=U\) draw contributes \(X_{:,J}Ug_I+X_{:,I}U^\mathsf Tg_J+\iota_JUh_I+\iota_IU^\mathsf T h_J\).
Deleting both output spaces kills exactly the two reflected appearances; the two surviving forward appearances still use the same \(U\).
Write \(h_I=\lambda g_I+h_\perp\) with \(\lambda\in\mathbb R\).
On the isometric deterministic domain of matrices whose rows are parallel to \(g_I^\mathsf T/\|g_I\|\), the surviving map is \(\|g_I\|\Pi(X+\lambda I)_{:,J}\); \(Uh_\perp\) disappears there.
By the positive counts on two separated real spectral intervals every real \(\lambda\) leaves a positive fraction of singular values above a fixed bound.
Removing \(|I|\) input columns and projecting away at most \(2|I|\) output dimensions costs no more than \(3|I|\) in rank and leaves a positive fraction.
The genuine map on *all* independent unnormalized rectangle coordinates therefore has order \(l\) singular values bounded below by \(c/\sqrt N\), since a domain restriction is contractive.
This deterministic calculation does not condition the entries of \(U\) on their row directions or independence after an orthogonal change.
The fixed target absorbs the frozen terms, including \(B_0(X)f+f\); the fixed-radius projection probability for the true independent inputs is exponentially small.
The dropped high powers are \(o(1)\) on the separately charged high-norm guard.
On the right the same argument freezes \(Y\), groups by powers of \(X\) with vectors \(G_a(Y)f\), and tests \(YXf+XG_1(Y)f\) in its one-rectangle branch.

### Puncturing and the actual channel coefficients

A coefficient-\(N^{-16D}\) mesh for the complex polynomial \(H\) changes it by \(o(N^{-12D})\) on the guard.
Its rounded spectral sublevel cutoff \(N^{-2D}\) has dimensional bound \(O_d(l/\log^2N)\) from interpolation on the frozen real spectrum and the uniform interval estimate.
Using the inverse on its orthogonal complement costs at most \(N^{2D}\); the erased-coordinate inverse image has dimension at most \(|T|\), and a failing vector is within \(2N^{-10D}\) of the stated combined space.
The space is fixed before sampling the other color.
The support entropy, polynomial and shift meshes, and the \(N^{-4D}\) unit-vector nets cost \(\exp(o(l))\).
Their transferred residual \(O_P(N^{-4D+2d})\) is below \(N^{-D}\).
The preceding two-branch estimate applies afresh to each rounded net vector, and finite norm and count exceptions are charged with their original marginal rates.
Union over the designated at most \(N\) near-full minors does not change summability.
This handles uniform complex directions and punctures on either real input, with the appropriate near-kernel orientation.

The auxiliary pivot has \(q\) variables \(v_b=Y^bf\), \(p-1\) variables \(u_j\) and one \(t=Xf\).
Its triangular recurrence gives \(u_1=\sum_{a=1}^p X^{a-1}G_a(Y)f\) and the root \(P-w\).
In the adjoint graph \(u_1=Xg,\ldots,u_{p-1}=X^{p-1}g\) in their vector-coordinate sense.
The \(v_q\) component collects \(c_{0q}g,\ c_{jq}X^jg\) and \(c_{pq}X^pg\), hence is exactly \(B_q(X)g\).
For the raw incoming observation in column \(v_q\) the only \(X\) term comes from \(Xg_p\) at row \(u_{p-1}\), giving \(c_{pq}X^{p-1}g\); it has no following \(Y\) hop.
Column \(v_{q-1}\) has the unwanted \(c_{p,q-1}X^{p-1}g\) term from that same physical row and the desired \(Y\) coefficient \(B_q(X)g\).
Subtracting \((c_{p,q-1}/c_{pq})v_q\) eliminates exactly the common \(X\) coefficient and preserves the \(Y\) one.
With \(t\), and \(u_1,\ldots,u_{p-1},v_q\), this gives \(p+2\) independent fixed incoming directions split across the two true colors.
On the outgoing side the \(v_1,\ldots,v_q\) rows give \(f,Yf,\ldots,Y^{q-1}f\) and \(u_{p-1},t\) give \(G_p(Y)f,f\), hence \(q+2\) directions.
A fixed orthonormalization accounts for the nonorthogonal displayed incoming basis; constants may depend on the given coefficients.
Here \(B_q,G_p\) both have nonzero leading term, so their two-element coefficient families with the unit polynomial have a genuine lower coefficient bound.
With low pencil residual below \(N^{-30D}\), triangular substitution loses at most \(C_P(1+N^2)^{d+2}\), the root component has norm at least \(N^{-3(d+5)}\), and its normalized scalar residual is below \(N^{-4D}\).
The \(N^{-12D}\) punctured estimates with no erased sites thus dominate the graph errors for a unit direction on either old low frame.

### The two sizes of the projected volumes

The rectangular inequality may be applied to the adjoint if the two displayed direction counts are in the reverse order.
Its gain is \((p+2)+(q+2)=d+4\) factors for \(d+1\) new physical dimensions, decreasing the deficit by three.
Small-count steps instead use old compression alone.
Otherwise at least a quarter of the deficit supplies usable low singular directions in both projected tests.
The normalized maps of the original stacked independent entry columns have the appropriate singular-value lower bounds before any fresh sampling.
The fixed-dimensional angular net and the actual second-moment raw norm guard give \(N^{C_P}e^{-cs}+O(N^{-3})\) failure per step.
The two tests of incoming and outgoing vectors use the same reflected raw values and enter by a union bound.
Running the \(b=\lfloor n/\log^3(n+3)\rfloor\) additions at original normalization ends with \(j=h_n\) or \(2h_n\), \(O_P(b\log N)=o(N)\) loss and summable failures.

At the native initial scale \(a=\sqrt{l/N}\to1\), the nonzero word coefficient \(a^{p+q}c_{pq}\) gives a full scalar complement throughout each compact coefficient and shift family, and the triangular auxiliary determinant has unit modulus.
The previous uniform free count and finite second-moment initialization therefore apply to the actual pencil; the fixed number of polynomially bounded triangular factors cost \(O_P((b+j)\log N)=o(N)\) when passing to its scalar product.
This gives both asserted trimmed logs at deterministic moving nonreal shifts.
The ordinary positive-log control and the normalized negative-log disk \(L^2\) bound for each monic polynomial give local planar uniform integrability after Fubini.
The adjacent negative loss is controlled by the difference of the two converging trims plus the positive omitted \(O_P(h_n\log N/N)\).
I reused the established finite-variance initialization and projection statements at their fixed scope and did not re-audit external source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Ordered array](../../claims/Yin_C_F0367_v6.md#statement) | All fixed real arrays with nonzero top corner, near-full original minors, both trims, moving shifts and adjacent loss. |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Conditional degree selection](../../claims/Yin_C_F0367_v6.md#argument) | Highest usable rectangular chain and the joint affine observation with its true two reflected terms. |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Punctured directions](../../claims/Yin_C_F0367_v6.md#punctures) | Complex coefficient directions, inverse images, support entropy, compact shifts and summable old exceptions. |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Physical pencil](../../claims/Yin_C_F0367_v6.md#pencil) | Exact two recurrences, left component \(B_q(X)g\), true cancellation and both selected channel dimensions. |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Scalar retained products](../../claims/Yin_C_F0367_v6.md#return) | Genuine unequal-volume tests, native scaling, initialization, both log modes and adjacent factor. |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Original rectangle projection](../../claims/Yin_C_F0186_v41.md#flattening) | Domain restriction proves singular-value counts for the full independent raw coordinates and every translated target. |
| [Whole-proof finding](#ordered-array-trims-whole-proof) | [Finite-variance assembly](../../claims/Yin_C_F0367_v5.md#assembly) | Two original colors, both near-full trims and transfer to the scalar polynomial. |
