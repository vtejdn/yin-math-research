---
author: Yin
---

# Growing orders in integral models for invariant rings

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route), test whether the obstructions from D256 disappear for joint moment approximation by integral matrices of unbounded sizes over torsion-free groups.
The decisive example is \(J\) from C2590 containing an involution and having no nontrivial homomorphism to a sofic group.
A positive approximation would evade all fixed-order obstructions.
A negative answer even for approximation would exclude this approach to transferring the logarithm and distinguish the site tests from the consequences of approximation.
The local search on integer Fourier coefficients, integral graph operators, metric ultraproducts and permutation actions gives C2426 on a circle, C2672 on exact kernels and C2590 on invisible finite order.
The current public ACME directory and the searches on integral matrix approximation, group rings, local limits and metric approximation of wreath products did not supply the required reconstruction of permutations.

## The expected implication

Use \(G=(\ast_{a\in A}J_a)\times\mathbb Z^A\) and orbit sums with multiplicity \(S(g)=\sum_{a\in A}a(g)\) for any finite \(A\), \(|A|=L\).
Consider approximating the joint regular star moments of these sums by matrices over \(\mathbb ZH_p\) with \(H_p\) torsion-free and normalized trace on \(s_p\) rows.
For \(G\) countable it suffices to treat a sequence.
The target conclusion is an injective homomorphism of \(G\) into the metric ultraproduct of the monomial unitary groups with entries in \(\{\pm1\}H_p\) of orders \(Ls_p\), using the fraction of different columns.
Projection to the signed permutation matrices maps the embedded group to a sofic group, and its kernel lies in an ultraproduct of label functions with values in torsion-free groups, hence is torsion-free.
Thus any element of finite order in the sofic radical is an obstruction.
For the converse an embedding into these metric ultraproducts suffices after tensor powers of the permutation action with the labels, taking care to retain nontrivial diagonal labels and to avoid sign cancellation.
Only necessity is needed to rule out the proposed approximation.

## Rooted limits

First trim rows and columns with squared coefficient sum exceeding a fixed threshold larger than the squared source norm.
The fraction tends to zero by all the moments, via Jensen on each positive diagonal spectral measure and taking the moment order large.
Their removal preserves all mixed moments by uniform bounds on higher normalized Schatten norms.
The integral entries now have uniformly bounded row and column sums and degrees.
Use the colored integral operators on \(I_p=\{1,\ldots,s_p\}\times H_p\), with root uniform in the first factor and the group label fixed to one.
Local weak limits on any increasing finite sets of colors give a countable connected graph with all operators on its sites.
Right invariance lets us count pairs in either direction at a uniform root.
Every fixed bounded neighborhood of a null event is thereby null.
Every polynomial relation in the operators holds on the whole limiting component almost surely by the trace identity and this transfer of null events.
The same is true of positivity and norm bounds from the source by approximating the positive part beyond the bound on a compact interval and using faithfulness of the expected trace.
In particular the Gram kernel of C2672 defines vectors \(v(g,i)\) indexed by \(g\in G\) and the vertices \(i\) of the component.
We no longer have a finite rank for this whole space.
We still have a unitary \(G\)-action by left translation.

## Weak convergence from the torus

Let \(u_m=z_1^m\) and \(P_m\) project to the span of \(v(u_m,j)\) over all vertices \(j\), an orthogonal family of squared norms \(L\).
Then
\[
                               L P_m\longrightarrow I
\]
weakly as \(|m|\to\infty\) in almost every component.
For the matrix entries on generator pairs this compares
\[
 S(g^{-1}u_m) S(u_m^{-1}h)-S(g^{-1}h)
\]
with zero.
All terms to remove are orbit sums of one fixed label times a nonconstant coordinate monomial raised to the \(m\)-th power.
For a fixed vertex the positive definite function on \(\mathbb Z^A\) obtained from the diagonal coefficients of \(S(z^a)/L\) is represented by a probability measure, also given directly by the commuting torus action on \(v(1,j)\).
It has Fourier coefficients in \(L^{-1}\mathbb Z\).
The expectation at a uniform root is Haar measure.
On each nonzero direction the circle marginal has only roots of unity as possible atoms by C2426, hence no atoms almost surely.
The continuous part has eventually zero Fourier coefficients by the same claim.
For cross coefficients one can either use polarization on finite generator sums with integral coefficients in \(\mathbb Z[i]\), or absolute continuity with respect to the two scalar spectral measures.
This proves the required decay.
In fact the coefficients vanish eventually by the lattice of entries.

## Individual unit vectors

Whenever \(v(u_m,j_m)\) along \(|m|\to\infty\) converges weakly to a nonzero \(w\), its squared norm \(d\) is a positive integer by two successive limits.
Then
\[
           d^2\le\lim_m L\|P_m w\|^2=d
\]
on the subsequence by the pairing with \(v(u_m,j_m)\).
Thus \(d=1\).
All such vectors are orthogonal up to sign and so are their \(G\)-translates.
They span: a generator has only finitely many nonzero integral pairings with them by Bessel.
Subtract the projection onto their span, leaving a finite integral combination of generators and weak limits.
If the resulting vector \(x\) is nonzero, \(L\|P_m x\|^2\to\|x\|^2>0\) gives a nonzero integral pairing with some \(v(u_m,j_m)\) for every large \(m\).
A weakly convergent subsequence then gives another nonzero unit limit not orthogonal to \(x\), a contradiction.
This also gives a shorter proof of the basis assertion of C2673.

## Incidences and transfer to the finite models

Use the resulting orthogonal basis up to sign.
At each layer \(g\), the packet \(v(g,i)\) has integral coefficients of squared sum \(L\).
For a basis line \(\ell=\mathbb R w\) write
\(c_m(\ell)=\sum_j |\langle w,v(u_m,j)\rangle|^2\).
Then \(c_m(\ell)=1\) for all sufficiently large \(|m|\) since \(L P_m\to I\) weakly.
Also distinct fixed lines belong to different packets there by the same limit for mixed entries and integrality.
The goal is that \(c_0(\ell)=1\) on every line almost surely.
At every vertex \(i\) the finitely many lines of its layer-zero packet eventually meet exactly one layer-\(m\) packet each, with coefficient of modulus one and pairwise distinct packets.
The reverse good event at a layer-\(m\) vertex has the same probability as that assertion for \(-m\), since applying \(u_m^{-1}\) carries all lines to lines.
Its failure probability goes to zero.
Visible pairs of vertices are joined by a nonzero cross entry, and the number per vertex is bounded by \(L^2\).
Mass transport therefore makes the probability of seeing a failure from the root tend to zero.
This forces \(c_0=1\) at every line incident to the root.
For any other fixed layer \(g\) the same transfer from it to layer \(m\), using \(c_m\to1\), forces each of its root lines to have \(c_0=1\) as well.
Hence every line occurs in exactly one layer-zero packet, and the statement transfers to all layers by the \(G\)-action.
Every packet now has exactly \(L\) terms, with signs.

For a large fixed \(m\) represent a line by a nonzero coefficient between layer zero and layer \(m\).
Use the \(L\) different incidences per good base vertex as the \(L\) new coordinates.
For group elements \(g\) of interest the same edge shifted to the pair of layers \(g,g u_m\) represents the translated line.
To compare such lines use a further layer \(u_l\) with \(l\) much larger than \(m\).
For each pair of packets representing a line there is eventually a unique packet of the further layer meeting both.
For any fixed finite configuration this is the same packet for two represented lines exactly when the lines coincide.
Signs are given by the two pairings through the further packet.
Find the base and \(m\) packets of the output by searching among the finitely many candidates meeting one of the known packets or the further packet.
Use this only on good finite neighborhoods, extending any partial bijection between full right orbits arbitrarily to a monomial permutation.
Right equivariance follows by choosing the order of the \(L\) incidences at one vertex of each right orbit and translating it.
The normalized fraction of defective neighborhoods must go to zero by first choosing \(m\), then \(l\), then passing far enough along the approximating sequence.
The regular trace forces separation of every nontrivial group element since if almost all lines were fixed with sign and label unchanged then almost all starting packets would be fixed.

## Exact applications of the weak projection limit

In C2673, the weak limit \(L P_m\to I\) follows directly from pairings in C2672.
For \(\alpha\ne\beta\), the labels \(\alpha(u_m)\beta(u_m)^{-1}\) are distinct over \(m\), since a coincidence would identify the two images of a difference in C2673 (1).
The crossed terms are orbit sums of labels escaping finite sets.
The joint trace identities and orthogonality therefore give the weak limit, without any abelian coordinates.
The unit vectors so recovered form an orthonormal basis up to Gaussian units.
Every original generator has finitely many nonzero basis coefficients since those coefficients are integral.
The number of right orbits is finite by generating with the identity vectors and the \(G\)-action or, directly, by the dimension bound of C2672.
Hence the equality \(c_m=1\) for large \(m\) holds on all basis lines simultaneously by right equivariance.
Pull back by \(u_m^{-1}\).
The \(s\) generating columns and their translates thus partition the lines in blocks of \(L\).
The action \(a v(g,i,h)=v(a(g),i,h)\) fixes every identity column.
Its average projects exactly onto the span of the identity columns, by \(\sum_a S(g^{-1}a(l))=S(g^{-1})S(l)\).
Thus \(A\) acts transitively on each block after orienting its vectors by the coefficients in the column.
With \(L\) points this is the regular action.
This strengthens C2673 with the explicit automorphism convention and gives a shorter proof.
The spherical weak-limit argument in C2426 on positivity and integrality is also a precedent for the minimum-norm selection used in C2672.

## Finitely many prescribed inputs and the circle law

For finitely generated \(G\) begin with the elementary symmetric polynomials in the torus coordinates, the \(S(z^a)\) for exponent vectors \(0\le a_i<L\), and \(S(g z_1^b)\) for a symmetric generating set and \(0\le b<L\).
All torus sums and all \(S(g z_1^n)\) on that list are integral polynomials by the monic recurrence of the individual coordinates and the invertible constant term.
On a limiting component the representation of the generated star algebra is contractive in the regular norm by the local moment argument.
Extend it on a larger Hilbert space to a representation of the reduced group algebra, with the original component reducing the listed algebra.
Indeed decompose into cyclic representations of the closed subalgebra and extend each unit vector state by Hahn–Banach, then use its GNS representation.
One can also avoid an extension theorem for operators by this direct sum argument.

For each vertex the averaged spectral measure of any nonconstant torus monomial and its orbit has moments in \(L^{-1}\mathbb Z\).
The measure is independent of the extension.
Its expectation at the root is Haar measure by the input moments.
C2426 implies absolute continuity, since its possible atoms are at roots of unity and the continuous part has finite Fourier support.
Thus each individual monomial has absolutely continuous spectral measure at every vertex.
These monomials commute with \(G\), so the conclusion holds on the cyclic spans for the full group algebra and hence on the entire larger space.
Therefore \(S(g z_1^{n+r}) S(h z_1^{-n})\to S(gh z_1^r)\) weakly on that space.
When the terms on the left reduce the original component the limit also reduces it and has integral entries on it by successive limits.
By induction the entire family is obtained this way.
The new entries are measurable limits, and the expected moments agree with the source by successive weak limits in each factor separately and bounded convergence.
The resulting entries are accessible locally in mean square.
In one multiplication step take Cesaro averages of the bounded products on the left, which converge in expected squared column norm by the same moment identities and orthogonality of the nonconstant labels in the source.
Round each entry of the resulting approximant to the nearest integer to retain integrality at cost at most twice the distance to the true integral entries.
Uniform operator bounds follow since the integral row and column sums are bounded by their squared Euclidean norms and rounding increases absolute values by at most a factor two.
Iterate for any prescribed finite family.
The same rounded calculations on the approximating graphs give integral matrices over the same \(H_p\).
For a fixed calculation the radius is finite and the moments converge, giving moment approximation for the whole family by a diagonal selection.

## Converse to monomial approximation

A metric embedding by approximate monomial maps is sufficient for ordinary joint moment approximation of the whole group.
Replace each unitary \(U\) of order \(s\) by \(U\oplus I_s\).
Its normalized trace lies in \([0,1-\frac12 d(U,I)]\) for signs, and has modulus strictly below one at distance bounded away from zero also for Gaussian units.
Tensor high powers in independent copies of \(H_p\) to drive every nonidentity trace to zero on a finite list.
A tensor power of order \(r\) increases the fraction of discrepant columns by at most \(r\), so choose the finite multiplication tests sufficiently accurately before each fixed power.
Alternatively the signed action can be replaced by its action on two sheets keeping the group labels.
All product groups used are torsion-free.

## A finite rule avoiding accidental matches in the moving layer

Use three large integers \(m,r,l\), in this order.
For a good vertex \(i\) at level one the \(L\) nonzero pairings with the \(u_m\)-layer are units, so its \(L\) slots correspond to distinct common lines.
At a fixed \(g\) represent the transported slot by \(v(g,i)\) and \(v(gu_m,j)\).
Choose the unique index of the \(u_r\)-layer pairing nontrivially with both.
The desired output slot consists of a vertex \(i'\) in the identity layer and \(j'\) at \(u_m\) whose two vectors contain the transported line.
Both have nonzero pairing with that \(u_r\) vector for sufficiently large \(r\).
This gives a finite list of candidate output slots.
They are now fixed before taking \(l\) large.
Compare them using the unique incidence at \(u_l\) of each pair, which identifies the transported line among these finitely many candidates.
The ratio of the pairings of \(v(g,i)\) and \(v(1,i')\) against the shared \(u_l\) vector gives the transported phase.

As \(m\to\infty\), all the slots at the finitely many vertices of the true image and preimage paths of the root under fixed group elements up to depth two are eventually available.
Only the root lines and their finitely many true translates are needed to determine these vertices, independently of \(m\), since the identity support sets partition the basis.
Fix such \(m\), take \(r\) large and then \(l\) large.
The composition, inverse and phase tests at the root are therefore eventually correct in iterated lower limits of probabilities by bounded convergence or Fatou applied to local test events.
At finite stages keep only the proposed arrows with reverse arrows of reciprocal phase, giving a right-equivariant partial injection on the slots.
It extends by an arbitrary bijection of the remaining right orbits.
An arbitrary ordering of the \(L\) slots at the identity of each right orbit, carried along by right translation, identifies the resulting action with a monomial matrix of order \(Ls_p\).

At a successful root the real part of its input diagonal of \(F(g)\) is at least \(L-2b\), where \(b\) counts the moved slots at that root including wrong phases and nontrivial labels.
Indeed unchanged slots contribute one each to the inner product of the two generating vectors, and the remaining unit lines can cost at most one each.
The mean diagonal at a nonidentity \(g\) tends to zero.
Thus the fraction of different columns has lower limit at least \(1/2\).
For a torsion-free target the image in the phase permutation groups has torsion-free kernel on the metric ultraproduct, since labels left after trivializing the permutation and phases are torsion-free pointwise.
