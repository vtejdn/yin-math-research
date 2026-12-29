---
author: Yin
---

# Independent review of polar unit balls and normalized matrix probes

## Finding

On 2026-12-29T14:54 UTC I independently checked the full statement and argument of [C2353 v1](../../claims/Yin_C_A2353_v1.md#statement) for Yin.
The working file had Git blob ID `6434f0aeae595bca02eca4d3bee4734a292e35fd` with checkout HEAD `b9af032ab0ed18ed9c392c1eaf00c444ae47fc2b` before its registration in Git.
I worked as an isolated agent outside proof development, starting with the fixed Claim, the relevant Task contract and the mathematical inputs below.
I saw no development dialogue, author defense or prior verdict on this Claim.

**The proof establishes the claimed equivalences, representation, probe formulas, examples, truncation obstruction and radius variant.**
Case 3 retains the norm-one unit and rectangular submultiplicativity of the preceding cases.
The analytic data are subsets of finite powers of the existing compact group, with scalar tests on its recovered sections.
This meets the non-selfadjoint recognition requirement of [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) without an involution or input-algebra labels.
The zero ring remains in the base equivalence and is excluded by the norm-one requirement.
The review leaves the other Task criteria, including the Bloch-ball specialization and the full chain, outside its scope.

### Polarity and arrows

I checked that the two separating character families in C2346 recover the entire dual by finite-coordinate separation and that the graph test for pair comparison enforces multiplication in the stated order.
The central maps of C2351 give the required scalar actions and intertwining condition.
Finite products therefore give the indicated pairing with every additive character of a matrix space, including the singleton for an empty size.
Taking polars twice gives closed sets on the compact side, and the gauge hypotheses give precisely the norm balls on the section side.
For a point outside a norm ball a norming real functional scaled to take a value in \((1,3)\) separates it even after division by four and reduction modulo one.
Conversely on \(B/m\) the first multiple escaping the closed quarter arc would still have absolute representative at most \(1/2\).
Thus the character is continuous and its real slopes are additive and homogeneous by uniqueness on each line.
The bound on all real contractions of a unit-ball vector bounds its slope by \(1/4\).
Rescaling each fixed argument into the ball gives a continuous inverse in (2), and rotation preserves the norm on passing to the complex functional.

Pairing with a group image equals pairing the pulled-back section with the original point.
Double polarity gives both directions of the ball inclusion test, with multiplication imposed separately for algebra arrows.
Partial permutations give isometric padding and bound a matrix norm below by the largest entry norm and above by the sum of the entry norms.
These bounds prove the completeness assertion at each fixed size.

### The representation

The direct sum axiom permits addition of witnesses for \(D\) using a single block contraction.
Polarization and \(\|a\|^2[1]-[a]\in D\) give domination in both directions on the real fixed space.
Equality of brackets gives identical Gram matrices for the coefficient columns in a common finite basis, so a scalar unitary after padding suffices even for dependent columns.
In (6) the auxiliary column \(u\) is restored after each contraction.
Acting successively on it and one fresh scalar coordinate, with identities elsewhere, yields
\[
 m\|a\|^2\le mr+\|u\|^2 \quad (r\ge0).
\]
The upper bound uses a single normalized column block for \(u\), or zero if \(u=0\), and the lower bound uses the scalar row with \(m\) coefficients \(1/\sqrt m\).
For \(r<0\), moving \(r[1]\) across the bracket equality instead gives \(m(-r)\le\|u\|^2\) for every \(m\), which is impossible.

Consequently the sublinear order bound of C2351 is finite and takes value \(\|a\|^2\) at \([a]\).
Real Hahn–Banach domination gives the asserted normalized functional without a closure assumption on \(D\).
Its complex extension respects the flip, and evaluating each cone inequality bounds the sum of squared lengths after left multiplication by the original sum.
This descends through the null space at every size and norms \(a\) on the class of \(1\).
Flattening over \(M_n(\mathcal A)\) for \(n\ge1\) preserves the axioms since scalar matrices become \(S\otimes I_n\).
The diagonal matrix units act by orthogonal projections and the opposite off-diagonal units give mutually inverse contractions between their ranges.
The first corner therefore gives a completely contractive representation whose amplification norms the chosen matrix.
The sum of these representations is uniformly bounded at every size, completely isometric by padding, and has closed image by completeness.
Concrete norm-closed unital operator algebras on nonzero complex Hilbert spaces satisfy all the axioms.

### Normalized probes and the level obstruction

Testing real and imaginary multiples in (3) recovers the full normalized trace.
Expansion of (7) gives \(n^{-1}\sum_{ij}\Phi(a_{ij})_{ij}\), verifying the indices in (4) and the two inverse maps.
The extension by Hahn–Banach has norm and unit value one.
The two signs of the real parameter in the selfadjoint test force real values, and testing complements of positive contractions gives positivity.
The vectors \((R\otimes I_n)w\) have squared norm \(\operatorname{Tr}(R^*R)/n\) and exhaust the tensor product.
Thus Cauchy–Schwarz bounds all the required coefficients and positive blocks give positive quadratic forms for the extension.
The two first-factor supports each have dimension at most \(n\), proving the amplification test by separate compressions for norm and a common compression for positivity.
The formulas are pointwise continuous and affine and commute with precomposition, including the nonmultiplicative coordinate average.
Compression to the span of the input and output components preserves the tested coefficient in (5), and padding by vector functionals preserves unital complete contractivity.

In the square-zero models the maps with columns \(Pu\) jointly separate \(E\).
Both images are finite dimensional and omit the adjoints of nonzero pure columns.
For each threshold \(s>\|Z\|\) the right factor from the Schur complement is unchanged, and \(I_m\otimes P\) intertwines the left factors because \(Z\) acts on the first coordinate.
At \(m\le N\) one contraction \(P\) can be isometric on the span of the \(m\) output components of a norming vector for that transformed column.
It may depend on the threshold, since the second norm uses all \(P\).
Testing all such \(s\) handles equality at the diagonal norm too.
At \(d=N+1\) the squared norms are \(d\) and \(\sup_P\operatorname{Tr}(PP^*)=N\).
An isometric algebra isomorphism would act unitarily on the square-zero ideal, and this calculation holds for every orthonormal basis.
The equal lower levels give identical polars and normalized slices there.

### Other examples and radii

The square-zero contraction estimate gives \((1+\sqrt5)/2<2\) for the operator bound on \(1+d\).
The two coordinate norms \(2^{1/q}\) and \(2^{1-1/q}\) violate the Hilbert bound on opposite sides of \(q=2\), including the endpoints.
The Hilbert–Schmidt ideal estimates give the rectangular product bound while doubling the pure nilpotent gives norm \(\sqrt2\).
The transported norm has \(\|t\|=1/2\) and \(\|t^2\|=1\).
Uniform polynomial approximation to \(1/(2-t)\) witnesses incompleteness, and the isotropic range for \(J\) gives \(a^\#a=0\) with \(a\ne0\).

For subgroups, the multiples test reduces the polar to the annihilator.
Right continuity of the increasing balls ensures attainment of the infimum, including at zero.
The annihilator of \(T_aK(ts)\) tests \(ba\) because C2346 acts by right translation on the argument.
Compactness of the image allows recovery from this annihilator, so equality at every \(s\) gives \(\nu(ba)=t\nu(b)\) for \(t>0\), and the second clause forces zero for \(t=0\).
The converse, the support ideal and both arrow tests follow by the same annihilator correspondence.
The two open tests are exactly strict upper and lower bounds on evaluations.
Linear polynomials distinguish the indicated \(p\)-adic evaluation kernels.

### Sources

I checked Conway, second edition, III.6.2–6.7, for domination, complexification, extension and attainment.
These forms apply to real sublinear bounds and normed spaces without completeness.
I checked Paulsen, printed pp. 73–75, 113, 233 and 252.
In addition to the stated Smith and Blecher–Ruan–Sinclair references, Chapter 6, especially Theorems 6.3–6.4 and the paragraph following them, gives the functional correspondence, unitality test and extension for subspaces containing the unit used in (4) and (7).
This supplements the attribution for steps proved locally.
I used the recorded BRS90 abstract, JKPP11 comparison and JSY22 convention at their stated scopes and did not audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2353 statement](../../claims/Yin_C_A2353_v1.md#statement) | All norm classes, arrows, probes, topology, reconstruction and truncation assertions. |
| [Finding](#finding) | [C2353 argument](../../claims/Yin_C_A2353_v1.md#argument) | Complete proof including (1)–(8), omission examples and the ultrametric variant. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Intrinsic non-selfadjoint analytic recognition and its separation tests only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character separation, closed subgroups, sections, translations and arrows. |
| [Finding](#finding) | [C2351](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central actions, slopes and real order-unit domination. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Rectangular matrix norm convention. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Hahn–Banach and elementary Hilbert space facts. |
| [Finding](#finding) | [BRS90](../literature/BRS90/readme.md) | Attribution of the unital representation theorem. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#matrix-tests-and-the-generated-envelope) | Proposition 8.11, Corollary 16.7 and Theorem 17.9 as comparisons. |
| [Finding](#finding) | [Pau02 Chapter 6](../literature/Pau02/readme.md#yin) | Normalized functionals, complete contractivity and extension into matrices. |
| [Finding](#finding) | [JKPP11](../literature/JKPP11/readme.md) | Fixed-level operator space comparison only. |
| [Finding](#finding) | [JSY22](../literature/JSY22/Yin_U001.md#ordinary-seminorms) | Affine seminorm convention and topology over the stated base field. |
