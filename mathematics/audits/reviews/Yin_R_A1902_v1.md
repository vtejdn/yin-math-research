---
author: Yin
---

# Independent review of positive definite forms at a smallest failure

## Finding

At 2026-12-26T10:03 UTC I completed the mathematical review for Yin of the [initial decision of C1935 v1](../../claims/Yin_C_A1935_v1.md#decision-initial), dated 2026-12-26T10:00 UTC.
I worked as an isolated agent with no role in developing the proof.
I formed my findings from the fixed statement and argument, the relevant Task contracts and the mathematical inputs before checking the selected decisions and review coverage of the three direct dependencies.
I received no prior verdict on C1935, development discussion or proposed defense.
I find the whole statement proved with the stated field, minimality and uniformity qualifications.
These conditions apply at the specified minima for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and the torsion-free part of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
Neither Task is settled by this argument.

### The minimum and the coefficient field

I checked the interfaces against the arguments of C1920, C1927 and C516.
Their selected findings [R1885](Yin_R_A1885_v1.md#finding), [R1893](Yin_R_A1893_v1.md#finding) and [R459](Yin_R_A0459_v1.md#finding) cover the corresponding reductions, tree calculation and finite extensions.
The new minimum over the real algebraic numbers requires checking those operations again over this field.
The rank factorization, constant elimination and bases of kernels and intersections all stay in the field, which is closed under conjugation.
An identity label gives a constant column, hence a shorter problem, passing to a fixed position on a subsequence if necessary.
In the fractional case the integral increments on a proper sublist allow zero increments to be dropped without changing its closed image.
If a deletion had rank below \(d-1\), restoring the deleted column after this simplification would leave a shorter fractional example.
In the pure loss case an integral rank below \(d\) allows a shorter spanning sublist whose output Gram matrix has the same support and is dominated by that of the original list.
This bounds the omitted-zero loss from above, also along a sequence since there are finitely many sublists.
The complementary block identity then forces both row counts to be \(d\), preserving the failure.
For a deficient replacement the quotient by its constant line in the fractional case reduces rank by one, contradicting the row bound.
In a loss case the shorter relative inverse controls \(Z^{-1}c\), and a nonzero coordinate gives a full replacement for the reconstruction in C1920 (6).
This contradicts divergence and verifies the constant completion and consequent strict spans at fixed directions.

The evaluation matrix of a power basis is invertible by separability and acts on coefficient coordinates independently of the group labels.
At each extension the conjugate blocks contribute nonnegative summands to the negative logarithmic integral off zero, including the original block with its full unnormalized trace.
The two fixed basis changes and subsequent denominator clearing cost bounded amounts by singular threshold comparison, even if some conjugates have kernels.
The resulting integral template has bounded size and coefficient sum.
Conversely there are finitely many integral patterns at bounded size and coefficient sum up to naming their occurrences.
Thus the transfer concerns existence of logarithmic failure before minimizing, with no transfer of the value of fractional rank or of the minimizing length.

### Positive forms and small singular values

Strict separation of the trace-one positive semidefinite section from the linear space \(S\) gives a functional vanishing on \(S\) and strictly positive on every unit rank-one projection.
Its representing matrix is positive definite, and its real part suffices for real data.
Conversely the trace pairing with such a matrix detects every nonzero positive semidefinite element of \(S\).
On \(E_t\) the absolute value of each squared norm difference is at most \((\|a_i\|+\|b_i\|)t\|\xi\|^2\) by unitarity.
For \(c=Q^{1/2}y\) the resulting bound (2) controls \(c^*\xi\) by \(O(\sqrt t)\|\xi\|\).
The projection in (3) is injective because every nonzero vector in the complementary spectral space has strictly larger norm ratio than the specified threshold.
Polar decomposition gives the trace inequality, including at zero.
This excludes a nonzero kernel of \(Z^*\) by completion.
For units, substituting \(s/2-\log C''\) for the logarithmic threshold costs at most \(2d\log^+ C''\) beyond \(2J(T^{-1})\).
The open or closed endpoint convention makes no difference to this integral.

The complex rank test allows any image direction.
For real algebraic coefficients, reduction in the iterated power basis gives identically zero rational functions for every vanishing minor, by independence over the transcendence basis field.
Only finitely many denominators must stay nonzero.
Successive simple real roots persist under sufficiently close rational specialization of the parameters by the intermediate value theorem.
The nonzero signs and positive trace persist by continuity, giving a nonzero algebraic column of a positive semidefinite matrix.
This argument fixes the replacement independently of the labels.

If \(Q\) is positive definite, (2) gives a gap.
For corank one it bounds the component orthogonal to the kernel by \(O(\sqrt t)\|\xi\|\).
Full row rank supplies an affine entry on the kernel direction with coefficients not both zero.
Its low projection at a constant times \(\sqrt t\) receives an injection from \(E_t\), since the kernel coordinate has norm at least \(\|\xi\|/2\) for small \(t\).
For a nonidentity label the circle law gives either a gap or an arc of measure \(O(\sqrt t)\), including when one coefficient vanishes.
This proves (4) uniformly and the resulting inverse logarithm is integrable.

For rational data at \(d=3\) the remaining rank-one case is exhaustive after scaling one coordinate of \(x\) to one.
A one-dimensional rational span gives a rational direction.
In dimension two a rational congruence reduces to \(1,r,0\).
The rational defining equations for the transformed \(S\) either vanish on the entire symmetric corner or hold also for the other real quadratic conjugate of \(r\).
In the latter case summing the two independent outer products gives rank two, so in both cases (4) applies after undoing the congruence.
In dimension three all products of coordinates lie in the rational span of the three weights after rescaling, and their span contains every coordinate.
The coordinate span is therefore a unital finite-dimensional domain over \(\mathbb Q\), hence a field.
Its dual maps injectively into the rational part of \(S\) by \(\varphi\mapsto(\varphi(x_jx_k))_{j,k}\), and dimensions force surjectivity.
Every nonzero functional gives a nonsingular pairing since multiplication by any nonzero field element is onto.
This contradicts the rational rank-two matrices \(D_i\).
No irrational completion is required.

### Two columns and the real torus sections

With the first pair normalized and both diagonal entries of \(H\) set to one, \(a^*Ha-b^*Hb\) varies over the open interval centered at \(A\) of radius \(2|B|\) when \(B\ne0\), and is constant otherwise.
This gives (5) with the correct equality cases.
The two examples have \(A=-8\) and \(B=-2,4\), respectively.
At strict crossing the two distinct projective solutions give an invertible \(R\).
The independent hollow Hermitian matrices \(R^*D_iR\) supply an invertible real system for the real and imaginary parts of \(P^*Q_0\).
The right sides of this system are the compressions of \(D_i\) to \(E_t\), of norm \(O(t)\) by the absolute quadratic form bounds, proving (6).
The mixed term in the norm square of \(c^*\xi\) is then \(O(t)\|\xi\|^2\), while the diagonal terms dominate \(\min_j|c^*v_j|^2\|R\|^{-2}\|\xi\|^2\).

On a rank \(r\) image, the trace and balance constraints have real codimension at most \(d+1\).
If the symmetric or Hermitian dimension exceeds this bound, a nonzero perturbation supported on the image and preserving all constraints reaches smaller rank at both endpoints of its compact feasible interval.
Iteration terminates by strict rank decrease, and the ranges in a decomposition of a positive definite point span the space.
For real ranks at most two, \(x=u+\mathrm i v\) and \(\bar x\) recover the complexified range at conjugate phase tuples, allowing a free phase if both coefficients vanish.
One null line determines just one normalized real matrix.
Nullity at least two allows one more orthogonality equation and hence a freely varying phase.

For three columns the section has relative dimension at least two.
Any two pairs together span dimension three, so a rank-one tuple requires a common real line of the distinct planes and that line determines each phase.
Rays from an interior point with nondecreasing quadratic form on that line reach infinitely many boundary points outside its annihilating face.
For four columns the dimension is at least five and the rank bound gives \(r\le2\).
Finitely many tuples would give finitely many such normalized solutions and hence a polytope.
Enlarging a proper exposed face by tilting its normal until a new vertex ties reaches a facet, so the facet half spaces suffice.
At most \(p\) normals in dimension \(p\) would admit a common nonzero recession direction, using their common kernel or prescribing all pairings negative in the basis case.
Thus at least \(p+1\) distinct affine linear factors would divide the restricted determinant, which is nonzero and of degree at most four.
This contradiction uses independent phases and imposes no character condition on the group.

### Bounded factors, the singular alternative and examples

After perturbing the weights away from zero, the block congruence splits inertia \((d,d)\) into \((d-1,1)\) and \((1,d-1)\).
The swapped endpoints of \(Y\) supply exactly the minus sign needed for the reciprocal weights.
Adding a sufficiently large positive multiple of \(cc^*\) along the negative eigenvector, then varying \(c\) slightly, gives the open sets for (7) by absorption of the mixed norm term.
Rational preimages of these open sets exist by density for both real coefficient fields.
The bounded right inverses of the augmented rows give \(T=Tb\,r+E_1\) and, using \(I-T^*=WY^{-1}N\), \(T=\ell z^*T+E_2\).
Substitution gives error \(E_1+E_2 b r\), uniformly bounded.
For a product \(B t C+D\) with bounded outside matrices the preimage under \(C\) of the low space through \(u\) has codimension at most the high trace of \(t\) above \(u\).
On this subspace the norm is at most \(\|B\|\|C\|u+\|D\|\).
The recovery formula for \(X^{-1}\) and the reverse expression for \(t\) thus give both stated shifts at large \(s\).
These bounded factors need not omit any occurrence.

In the singular real three-column case the adjugate at each rank-two form forces one signed endpoint sum on each intersection line.
Without a common line the three intersections give a basis and the sum of the forms has determinant \(2pqr\ne0\) in the corresponding congruence coordinates.
With a common line the span of the \(v_i\) excludes \(l\) by (1), and any two are independent modulo \(l\).
The unique relation up to scale has all coefficients nonzero.
Right multiplication by \((1-u_i)^{-1}\) and the final row shear are controlled in both directions by the circle law and C1920 (4).
They leave two identity pivots and exactly (9), of rank \(1-\theta\) or with divergent inverse loss as asserted.
Each Cayley transform is skew-adjoint by scalar functional calculus.

At equality in (T) the lifted system has at most \(d\) translated columns and the minimum forces equality.
A dependence among the constant columns would cost at least one full unit of rank, impossible in either case.
Eliminating them preserves the failure, with the reduced tree and constant bases fixed on a subsequence.
For \(B_0\) I obtain row norm square \(3/4\), pairwise inner products \(-1/4\) and \(B_0\mathbf j=\mathbf j/2\), giving the stated inverse and nonvanishing minors.
The two Fourier eigenvalues of \(B_0^{\mathsf T}\) on \(\mathbf j^\perp\) are the stated conjugate pair.
The real parts at \(j=0,1\) already force \((1-\lambda^2)p\bar q=0\), leaving exactly the two constant phase tuples.
The complementary rank formula preserves independence of triples, and any two remaining endpoints span after projection past one column by the nonzero affine cyclic pivot.
The cut costs count changed edges along slot paths to a weighted median vertex, charging at least one distinct slot for each erased occurrence.
Thus the example satisfies (T) while failing (1).
In the last two-column example the pivot leaves \(1+g_1-g_1g_2\), for which the three-distinct-label bound gives only nullity at most \(1/3\).
If \(g_1g_2=1\) the residual is a unit.

The [Pat98 source note](../literature/Pat98/readme.md#yin) supplies abstract-level context only.
The exact statement and location of the real rank bound in the original article remain to be verified.
The local perturbation argument proves both rank counts independently of this attribution.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1935_v1.md#decision-initial) | Fixed proposal of 2026-12-26T10:00 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1935_v1.md#statement) | Both pencils, all three minima, the coefficient fields, trace estimates, ranks, torus conclusions and qualifications on sequences and changes of coefficients. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1935_v1.md#argument) | Whole argument through (1)–(9), including transfer and specialization, both low-dimensional alternatives, the lifted tree, examples and limits. |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) | Minimality, constant reductions, circle law, singular comparisons, both complementary matrices, replacement units, strict spans and inverse identities. |
| [Finding](#finding) | [C1927](../../claims/Yin_C_A1927_v1.md#decision-reviewed-projected-partitions) | Endpoint and projection conventions, complementary ranks, forests, (T), its lift and the fixed-data subsequence. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Multiplication matrices in finite simple extensions and the fixed evaluation changes for restriction of scalars. |
| [Finding](#finding) | [C353](../../claims/Yin_C_A0353_v1.md#the-finite-dimensional-alternative) | Comparison with separation for a Toeplitz section only. |
| [Finding](#finding) | [Pat98](../literature/Pat98/readme.md#yin) | Background from the recorded abstract only, with exact attribution still open. |
| [Finding](#finding) | [C9 v2](../../claims/Yin_C_A0009_v2.md#decision-reviewed-cyclic-inertia) | Scope and numerical limit of the cyclic bound in the final example. |
| [Finding](#finding) | [C4 v3](../../claims/Yin_C_A0004_v3.md#height-layer-certificate) | Context on the extra height and outer coefficient hypotheses. |
| [Finding](#finding) | [C382 v4](../../claims/Yin_C_A0382_v4.md#statement) | Context on subgroup and support restrictions absent from the general minimum. |
