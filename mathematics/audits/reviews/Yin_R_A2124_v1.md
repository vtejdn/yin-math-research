---
author: Yin
---

# Long identical returns and harmonic sums on four-regular graphs

## Finding

At 2026-12-27T22:47 UTC I independently reviewed the full [C2155 v1 proposal of 22:44 UTC](../../claims/Yin_C_A2155_v1.md#decision-initial) for Yin.
I was a separate agent outside the development of this proof.
I formed my mathematical findings from the fixed statement and argument, the relevant contracts and the necessary mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no proof-development discussion, defense or earlier verdict on this argument.
I find the proof correct at the stated scope.

### The two finite matrices

The four \(u_i\) are independent by their last four coordinates.
The pairings \(v_i^{\mathsf T}u_j\) are one on the diagonal and \(-8\) off it.
The first replacement changes one coordinate from one to \(47\), and each subsequent replacement exceeds the previous maximum \(M\) since it gives at least \(16M-x_i\) with \(0<x_i<M\).
Thus the integral product differs from the identity, and the bound \(K^g+1<3^k\) preserves a difference modulo \(3^k\).
This excludes loops, repeated directions and reduced cycles through length \(g\).
The common reduction modulo three has order two.
Its kernel acts transitively on each side and is a three-group by the successive additive kernels.
A full adjacency kernel of positive dimension \(d\) over \(\mathbb F_3\) would have \(3^d-1\) nonzero vectors, forcing a fixed vector among them.
Adjacency acts on the two side constants by interchange times four, which is invertible modulo three.

The coordinate permutations and side-preserving translations make all inverse entries opposite edges equal, and one diagonal entry of \(C_g C_g^{-1}\) makes their value \(1/4\).
The graph has a cycle, so transitivity puts every edge on one.
Deleting an edge leaves its endpoints joined only by paths of length at least \(g-1\).
The determinant ratio and inverse entry are \(1-1/4=3/4\) and \((1/4)/(3/4)=1/3\).
For \(D_*\) the first-row cofactors in columns three and four are zero and eight, and the first principal minor is zero.
Thus its determinant is \(16\) and its correction vanishes.
The first row shares neighbors with all the others, and the row and column sums are \(3,4,4,4\).

### From signed terms to long chains

The extra pairs add at most six occurrences per row or column even at size one.
Splitting moves two occurrences to a new equation and leaves one new variable in their place.
The pivot is a signed unit, and splitting columns preserves the old row counts.
Bounded degrees give bounded row and column sums for each round of shears and their inverses, with a bounded number of rounds.
Back substitution along a path gives \((-1)^b a\) for two or three new pairs as required, using just one occurrence of the old label.
The identity connections survive all splits and reach all new path vertices.
Matching the equal deficits and adding one connected \(D_*\) per pair preserves this property and gives linear size.

There are \(4m\) chains with \(bl\) vertices per side each.
The separate copies remove parallel edges.
A cycle inside a chain uses one copy, and a crossing between old endpoints requires at least \(b(g-1)+b+1\) edges.
In particular a closed walk of length at most \(b\) decomposes at old vertices into excursions returning to their entrance ends, or avoids the old vertices altogether.
The only possible transport in each excursion cancels with its inverse, including the phase when present.
This verifies the stronger phase restriction on the constructed walks and gives equality of the individual diagonal coefficients by expanding (1).
Every chain interior has an identity path to the old column, and the old identity paths still connect the old vertices.
Loops through the optional labels therefore generate the whole fiber in the connected-cover assertion.

The internal inverse entry is \((-1)^{b-1}(1/3)^b\) by multiplying the \(b\) port entries with \(b-1\) negative connecting factors.
The Schur complement supplies the remaining minus sign.
The determinant and norm bounds in (4) and the internal inverse bound follow from a nonzero integer determinant and singular values bounded by four, in dimensions \(l\) and \(bl\) respectively.
The connecting maps have norm at most four, so absorbing the pivots and the inverse scalar \(3^b\) in absolute value costs at most \(\exp(O(bl))\) in each direction.
On injective inputs the logarithmic contributions are \(p\log16\), \(4mb\log|\det D_g|\) and \(-mb\log3\).
The shears have zero ordinary logarithm, so (5) remains valid at \(-\infty\).

For singular inputs the right factor carries the kernel to the stabilized original kernel.
The projection formula of C1985 applies in the ambient division closure in both directions.
For a left multiplier \(F\), the order \(X^*F^*FX\le\|F\|^2 X^*X\) bounds the higher spectral dimensions by intersection with the complementary spectral subspaces of \(X^*X\).
Adjoints handle right multiplication since the sizes agree.
Applying the inverse comparisons gives equal positive trace lengths and logarithms differing by \(O(bl)\) per positive quantile.
This proves the \(O(Nbl)\) bound when finite and simultaneous divergence otherwise.

### Tests and harmonic sums

Minimality of \(k\) gives \(l\le 3^{25k}\le e^{Ag}\).
With the test parameters this gives \(N\le(m+2)^C\), so \((\log N)/C\le g\) and \(N^{1/C}\le b\).
The new walks are a subclass of the C2151 tests, while every old test supplies an input \(4C_0^*MC_0\) with the required four occurrences.
No group change is involved.
The nullity factor two in (6) is the same before and after the construction.
This preserves the single-group integrality test on \(P\), the evenness and rationality tests with phases on each finitely generated torsion-free group, and absence of fixed vectors.
The use of C2090 to pass from integrality to the equivalent deletion assertion is universal.

Subtracting the mass \(2\nu(B)\) at one from each numerator gives limit \(-2\mathcal P(B)-4\nu(B)\log2\) by (6) and C2151, with supremum at most \(O(N)\) above a finite limit.
The bounded size costs at each initial size therefore transfer both lower-bound tests, with the restriction to no fixed vectors available for the entire torsion-free class.
The two divergent examples transfer by the same calculation with zero nullity, retaining the hypothesis of failure of A0001 in the torsion-free case.

For (7), the truncated negative logarithms for \(z,-z\) have at most one nonzero term.
Replacing the smaller distance by the product of the distances costs at most \(\log2\), uniformly in the cutoff.
Symmetry thus introduces a factor \(1/2\), canceled by the two copies from \(U^2\).
Indeed with reflections \(S=I-2p\) and \(T=I-2q\), the two blocks of \(I-U^2\) after conjugation are \(I+ST\) and \(I+TS\).
Left multiplication by \(S\) and \(T\), respectively, gives \(S+T\) in each block.
For the isometries \(X=MC_0\) and \(Y=C_0\) at size \(N\), the Gram matrix of \([X,Y]\) differs from the identity by the off-diagonal pair \(B^*/4,B/4\), while the output Gram \(p+q\) has an extra \(2N\) zeros in trace.
The remaining singular law has two copies of \(|B|/2\) and mass \(2N\) at two.
Rescaling costs \(O(N)\), giving exactly the factor two in (7).
A positive lower bound for \(|B|\) also gives one for \(|I-U^2|\) by faithfulness of the trace, hence invertibility of \(I-U\) by unitarity.

### Uniform approximation and the second labelling

C1222 permits the fixed finitely presented group and its generating pair, with \(D=n\lceil L\rceil\) in its construction.
Thus \(L\le D\le m_0\), and \(m_0/(DL)=O_f(L^{-\eta})\).
The choices of \(g,b\) give \(bl\le L^{\eta/4}\), whence
\[
  \frac{Nbl}{DL}=O_f\!\left(\frac{m_0(bl)^2}{DL}\right)
                 =O_f(L^{-\eta/2}).
\]
If \(N\le L^q\), one may take \(c=\kappa/(2q)\) and \(\alpha=\eta/(16q)\) in the girth and return restrictions for large \(L\).
The log-time rounding costs at most \(\log2\) per coordinate, and the truncated negative part is one-Lipschitz in the logarithm.
Identity summands contribute zero.
Dividing (7) by \(2DL\) therefore leaves the integral of the capped list of C1222 up to \(O_f(L^{-\eta/2})\), also at \(t=0\).
Capping is contractive in \(L^1\) uniformly in \(t\), giving (3) and its finite step function rate.

Changing the original pencil occurrences affects at most \(3m_0=o(N)\) labels since \(b\to\infty\).
The augmentation has determinant of absolute value one by the monomial identity.
The optional pairs cancel in (5) and remain available for connectivity.
Both inputs are boundedly invertible, and the second biadjacency has the same logarithm as its invertible integer augmentation.
Its negative logarithmic integral is bounded by the positive one, at most \(N\log4\), giving both bounds for \(U_0\).
For nonzero \(f\), taking \(t\to\infty\) in the uniform estimate gives a limiting sum at least \(c_f DL\) for large \(L\).
The bound on \(N/(DL)\) then gives the claimed power for any \(0<\gamma<\eta/(2q)\) after absorbing constants.

### Sources and limits

I found the direct sources adequate for the uses below.
I checked the selected decisions against the applicable independent coverage in [R2120](Yin_R_A2120_v1.md#finding), [R1440](Yin_R_A1440_v1.md#finding), [R456](Yin_R_A0456_v1.md#finding), [R1952](Yin_R_A1952_v1.md#finding), [R2057](Yin_R_A2057_v1.md#finding) and [R1173](Yin_R_A1173_v1.md#finding).
I used these established inputs at their reviewed scopes without a new audit of their transitive sources.
The result gives tests for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../../tasks/Yin_T_A0006_v2.md#contract).
The prescribed curves concern growing sizes and supply no unconditional divergent torsion-free example at one fixed matrix.
This review makes no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2155_v1.md#statement) | All graph and label restrictions, individual and uniform tests, rank and deletion, divergence, prescribed curves, size, connectivity and comparison claims. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2155_v1.md#argument) | Whole proof through (7), including both finite matrices, chain elimination, singular inputs, phases, all cutoffs and both labellings. |
| [Finding](#finding) | [C2151](../../claims/Yin_C_A2151_v1.md#decision-reviewed-reflection-walks) | Reflection laws, nullity and logarithms, rationality, all test equivalences, individual examples and the atom-corrected harmonic estimate. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Splitting, sign paths, degree completion by zero correction and spectral comparison, with the new degree and pivots checked here. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithmic multiplicativity for bounded injective inputs and zero logarithms of block shears. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Kernel projection transport under stabilization and invertible rational changes in the actual ambient algebra. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the two universal assertions on complex ranks and complete deletion. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed finitely presented group, boundedly invertible sparse pencils, augmentation, trace unit, size, full decreasing lists and rate. |
| [Finding](#finding) | [C1484](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Support for the cubic prototype only. The modulo-three and degree-four calculations are checked above. |
| [Finding](#finding) | [C2101](../../claims/Yin_C_A2101_v1.md#statement) | Support identifying the first factor \(P\) in the single-group test supplied by C2151. |
