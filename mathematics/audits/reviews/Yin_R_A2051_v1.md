---
author: Yin
---

# Finite comparison from cuts in the kernel of a free product quotient

## Finding

At 2026-12-27T13:22 UTC I found the full [statement](../../claims/Yin_C_A2084_v1.md#statement) and [argument](../../claims/Yin_C_A2084_v1.md#argument) of [C2084 v1, initial decision](../../claims/Yin_C_A2084_v1.md#decision-initial) correct.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary input passages before checking the selected decisions and review coverage of the direct dependencies.
I received no prior verdict on C2084, development discussion or defense of the argument.

### Minimization and the cyclic cover

For projections \(D,E,F\), the loss from \(D\) to \(D\cap E\cap F\) is at most \(d^+(D,E)+d^+(E,F)\), by projecting \(D\cap E\) off \(F\).
A linear image loses at most the dimension discarded from its domain, by relative inversion between supports.
This gives contraction for each directed distance, and enlarging individual images to their pairwise joins gives the sum bound for the join.
Dimensions of the image sums are submodular because the maps preserve joins and send a meet into the intersection.
In particular \(d(B,D)=2\dim(B+D)-\dim B-\dim D\) is submodular in \(B\).

For near minimizers with summable errors, submodularity bounds the excess at each finite tail join by the sum of those errors, since the meet has value at least the infimum.
Normality gives convergence in the dimension metric along the increasing joins and then the decreasing tails.
Among minimizers a countable join approaching the supremal total dimension dominates every minimizer, since adjoining any other one preserves minimality and cannot increase dimension.
Faithfulness gives the asserted order relation.
The greatest minimizer for the orbit average is thus fixed, and testing at the original projection proves (3).

In (6) the cut in coset \(i\) has block \(y^{-i}a_i y^i\), of trace \(\tau(a_i)\).
The two positive image terms are continuous and submodular, and the other terms are modular.
Right multiplication by \(y\) cycles the cosets by normality of \(J_s\) and commutes with the left action, including the spectral projections and polar part of an affiliated \(X\).
It shifts the \(a_i\) without twisting them.
The summed diagonal trace is invariant since each diagonal coefficient at a coset representative is unchanged on moving within that coset by right multiplication by \(J_s\).
The greatest minimizer is therefore a constant tuple.
At that tuple the cut is the coset image of a single projection, and all three terms scale by \(s\).
At \(a_i=y^iey^{-i}\) the cut is instead \(e^{\oplus s}\), and each output block of the join uses a subset of the return labels.
Its increase is at most \(b_s(e)\), in the direction required for (5).
This proves transfer for arbitrary affiliated coefficients, even when the conjugate cuts do not commute.

### The pencil and its output dimension

The retraction to \(H\) supplies a finite generating list there.
After lifting it and adjoining \(u,y\), the corrections for the original generators belong to \(N\).
Following their words in the cosets gives the stated labels, with inverse steps using inverse labels.
Between consecutive conjugate blocks of \(H*\langle u\rangle\) the intervening exponent of \(y\) is a difference of two indices plus a multiple of \(s\).
It vanishes only for equal indices and zero intervening multiple, so the asserted free product follows by reduction, also for trivial \(H\).
In particular a word containing stable letters has zero \(M_L\)-expectation when inverse neighbors are separated by terms supported off \(N\).
Finite linear combinations of group elements and bounded \(L^2\) approximation with the \(N\)-expectation subtracted give the same rule for centered vertex coefficients.
Thus C1003 (1) applies with both edge algebras \(M_N\), transports \(\operatorname{Ad}g_i\), and vertex \(M_L\).
The coset blocks of \(X\) belong to the vertex affiliated algebra because \(y^{-i}Py^i\le L\).
The input width in (7) is \(h+l\), with summed traces throughout.

There are \(4m+1+2M\le s+1\) specified letters eventually, and both \(Mh\) and \(Ma\) are \(O(s^2)\) while \(l\ge s^{10}\).
The two block selections can overlap each other since one selects outputs and the other inputs.
The coordinate image of \([F]_N\) contains \(Z\) and is over \(M_N\).
It lies in \(B\) since the full \(x\) space plus \(B\) contains \(F\).
This gives the exact coordinate image \(B\) needed for lifting.

The two transports in a pair may differ.
Each preserves the dimensions after its own constant projection \(P_\pm\), and the ranges lie in orthogonal eigenspaces.
The kernel losses add to \(\dim(B\cap DB)\) because this intersection is \(D\)-invariant and splits into its two eigenspaces.
Their image sum therefore has dimension \(2\dim B-\dim(B\cap DB)\), proving (9).
Since \(Z\le B,U\), this gives \(\dim B-t\le\gamma\) and \(d(B,DB)\le2\gamma\).
Modulo scalar signs each group element uses at most \(2m\) involutions.
Applying (3) gives \(d(B,E)\le4m\gamma\), with the signs killing off-diagonal entries of \(E\) and the flips equating the diagonal ones.
Passing through \(Z\) gives \(d(U,E)\le D_*\).

For each letter the indicated constant projection \(D'\) eliminates any \(x\) contribution and leaves \(D'\alpha_i B\) inside \(D'U\).
Consequently
\[
  \operatorname{rank}_{\mathbb C}(D')\,d^+(\alpha_i e,e)
     \le d(B,E)+d(U,E)\le 2D_* .
\]
The scalar rank is at least \(l/2\), and equal traces double the directed loss to give (11).
For the diagonal letter, \(R\alpha_i B\le U\) gives the same upper bound \(2D_*\) on the directed loss from \(R\alpha_i E\) to \(E\).
Each \(v_j\) occurs at least \(l/(4r)\) times on the second half.
Its loss after transport is at most \(8rD_*/l\), and removing the transport costs at most \(8D_*/l\) by (11).
Adding the individual increases over \(e\) for the \(r=O(s)\) labels and the \(s+1\) free letters proves (12).

The inputs supported on \(x\) give disjoint copies of the transported hull of \(F_x\) in \(U\).
Projection off \(E\) preserves the separation of these blocks, so some copy loses at most \(D_*/M\).
Its dimension is at least \(\dim F_x\), and its intersection with the corresponding block of \(E\) has dimension at most \(h\tau(e)\), which suffices for (13).

For (14), \(B\cap E_2\) loses at most \(d^+(E,B)\) in \(E_2\).
It lies in the direct sum of its separate block images and the unused part of \(E_2\), so the sum of the block codimensions is at most \(D_*\).
On the best block the transported image misses at most \(D_*/M+8aD_*/l\) from \(e^{\oplus a}\) in directed distance.
Every vector of this image lifts with zero first half of \(z\), and this letter ignores \(x\).
Applying \(X_s\) therefore gives the stated lower bound inside the kernel of the first output projection on \(W\).
Its dimension adds to \(\dim U\) by rank and nullity.
Subtracting \(t+\dim F_x\) and applying (5) leaves the error
\[
  2D_*/M+8(h+a)D_*/l+sc b_s(e)
       =O\big((s^{-1}+s^3/l)m\gamma\big).
\]
It vanishes for \(\gamma=0\) and is at most \(\gamma\) eventually, uniformly in \(F\).
Thus the nullity is at most \(s(k-\beta)\) and the rank at least \(l+s\beta\) for every sufficiently large \(s\).

### Elimination, converse and recovery

For the two scalar lines, left multiplication by the displayed inverse square root preserves rank and bounds the coefficients since the resulting sum of their products with their adjoints is at most the identity.
The countable exceptional sets from C22 leave a common parameter attaining both lower bounds on each line.
The full square block is then an affiliated unit, and Gram elimination gives a rational inverse.
Writing the modified first row of blocks as \((D,H)\) and the second as \(X_s(K,L')\), elimination gives \(Y=K-L'H^{-1}D\).
For \(X=C\oplus A\), varying the first \(sk\) rows of \(Y\) to an invertible block and normalizing on the right gives the stated stack.
Its first output has rank \(s\operatorname{rk}C\), and the kernel of projection onto that output in the image is exactly the lower image on \(\ker C^{[s]}\).

Conversely the stack supplies \(Y\) for a single \(s\).
The commutator bounds pass through words and rational inversions and hold in \(J_s\) with the same ranks as in \(G\).
On \(e^{\oplus sk}\) the error outside \(e^{\oplus sw}\) is bounded by the commutator rank for \(Y\).
The remaining input costs at most \(sk(1-\tau(e))\).
Replacing \(e^{\oplus s}\) by its coset counterpart costs \(O_s(b(e))\) by the same estimate at the representatives.
Division by \(s\) gives (4), with a constant allowed to depend on this witness.

The endpoint cuts force \(\lambda\le k-\operatorname{rk}C\) and \(\lambda\le\operatorname{rk}A\).
A zero stack target or zero input width needs only the zero map at the admissible target.
At the first endpoint (1) is the stated injectivity order.
At the second, the two complementary compressed ranks sum to the full rank up to the two off-diagonal losses, and the individual boundary increases agree under complementation.
Substitution of \(1-e\) thus gives the surjectivity order in both directions.
Faithfulness turns full dimensions into equality of the actual image modules, and both orders force the endpoints to coincide.

In (2) evaluation at \(1\) gives \(a=\operatorname{rk}(A\oplus B)\).
At positive rank the column result with \(k=\beta=a\) makes \(Z\) injective with the full image, so its rational Gram projection contains the range projection of \(A\) in coset coordinates as a diagonal block.
The identity coset column recovers each bounded entry by agreement on the separating trace vector.
At rank zero both matrices vanish.
The unit \(AA^*+I-Q\) acts by \(AA^*\) on the range of \(Q\) and by the identity on its orthogonal complement, giving both claimed formulas.
For \(t=p/d\) with \(d>0\), taking \(d-1\) further copies gives (2).
Conversely C2071 (2) applies to rational \(A\) as well, and the Schur border of the rational kernel projection adds an integer multiple of \(\tau\) modulo the boundary.
This gives a group-ring opposite over \(G\) without locating one over \(P\).

### Sources and limits

I found no missing source input.
I checked the selected applications against [R961](Yin_R_A0961_v1.md#finding), [R2046](Yin_R_A2046_v1.md#finding), [R2038](Yin_R_A2038_v1.md#finding), [R53](Yin_R_A0053_v1.md#whole-argument-finding) and [R1952](Yin_R_A1952_v1.md#finding) at the scopes below.
I used the recorded KP23 source inspection for the comparison only and did not re-audit external proofs.
The support restriction enters in (8), after the unrestricted transfer.
The result leaves single-copy comparison, general existence of opposites and the full deletion question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2084 v1 statement](../../claims/Yin_C_A2084_v1.md#statement) | All target ranks, some versus every sufficiently large cover, both orders, recovery, rational multiples and the converse with an opposite over the original group. |
| [Finding](#finding) | [C2084 v1 argument](../../claims/Yin_C_A2084_v1.md#argument) | Whole proof, including (3)–(15), arbitrary affiliated transfer, different transports, joint output dimension, both eliminations, necessity and descent. |
| [Finding](#finding) | [C1003 v1](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Formula (1) with common edge algebra, distinct conjugations and rectangular affiliated vertex coefficients. |
| [Finding](#finding) | [C2079 v1](../../claims/Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Coset embedding, trace factor, affiliated operations, rationality and recovery from the identity column, independent of gap assumptions. |
| [Finding](#finding) | [C2071 v1](../../claims/Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Changes of generators, complementary cuts, rational compression and the group-ring border of the kernel projection. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Vandermonde estimate and simultaneous generic rank after bounding each affine pencil. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational inversion of square units, Gram projections and relative inversion on the support. |
| [Finding](#finding) | [KP23 U001](../literature/KP23/Yin_U001.md#kp23-u001) | Background on the finite orbit question only. Estimate (3) does not bound the prescribed sum of intersections there. |
| [Finding](#finding) | [C2072 v1](../../claims/Yin_C_A2072_v1.md#passing-to-the-prescribed-kernel) | Stacking argument checked directly here for the prescribed intermediate rank. |
| [Finding](#finding) | [C2080 v1](../../claims/Yin_C_A2080_v1.md#statement) | Comparison only with the earlier conjugation gap result for unrestricted matrices at suitable finite indices. |
