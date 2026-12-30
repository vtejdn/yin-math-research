---
author: Yin
---

# Divisibility from the upper singular band of the cubic replacements

## Finding

At 2026-12-30T12:52 UTC an isolated agent for Yin independently checked the entire statement and argument of C2546 v1, including the two variants under “Other targets and limits”.
The reviewer took no part in developing the proof and received the fixed mathematical inputs, the task contract and the applicable rules without prior review findings or development discussion.
The proof establishes (1)–(4) and the variants with their stated hypotheses.
It gives a necessary size condition for matching this particular band.
It leaves open the transfer of small singular values alone and the lower bounds in A0006 v2.

### Diameter and spectral count

Multiplying the two reflections gives the displayed \(J_{12}\), with \(J_{12}^2\) supported in the last column and \(J_{12}^3=0\).
The cyclic permutations give the corresponding formulas for the other two products.
The three \(Q\)-skew matrices \(A,B_0,C_0\) span the three-dimensional rational space because their coordinate minor in positions \(11,22,12\) has determinant \(-1\).
Inverting this minor preserves odd denominators.
I obtain the three stated bracket rows and determinant \(-2\).
This accounts for exactly the extra factor of two used at depth \(p+q=n-1\).

At \(n=4\) already \(2n-3\ge n+1\), so multiplying the three preceding powers supplies the first digit of \(C_0\).
For a word preserving \(Q\) with value \(I+2^n X\) and digit \(Z\), the transform \(X(I+2^{n-1}X)^{-1}\) is \(Q\)-skew and agrees with \(X\) modulo four.
Subtracting \(Z\) and halving therefore gives a valid next digit modulo two.
After both corrections, errors in the commutator are multiples of \(2^{p+q+2}\), including the effect of the two inverses.
Products realizing twice each basis vector need only boundedly many factors.
The largest recursive depth is \(q+1\le 3n/4\) for \(n\ge9\), giving polynomial length after summing through the modulus exponent.
The tree ball in C1484 bounds that exponent by \(O(1+\log l)\).

Averaged squared displacement of a mean-zero vector is twice its squared norm, while telescoping gives at most \(2D^2 E(f)\).
The edge projection has constant diagonal \((2l-1)/(3l)\) by transitivity and rank, so deletion preserves at least a third of the energy.
On the orthogonal complement of the copywise constants vanishing at old sites, the inserted norm squared is at most \(3D^2\) times the energy.
Distinct chosen attachment endpoints give the full factor \(2+9D^2\), even for parallel original edges and arbitrary unitary labels.
Each of the \(3m\) independent constant directions has two boundary edges per \(2l\) vertices, giving quotient \(1/l\) on their span.
The spectral space strictly above \(t\) intersects the complement trivially even at \(t=3-\gamma\), and \(t<3-1/l\) gives trivial intersection of the constant span with the spectral space through \(t\).
The two dimension inequalities force trace \(3m\), with just one positive copy of the singular spectrum.

### Comparison and variants

The shifted source threshold \(3-2/l+\delta\) is at most \(3-3/(2l)\), and \(\delta\le\gamma/2\) gives the other bound in (6) by monotonicity.
The exponential is real, positive semidefinite and equivariant, with absolute row sums bounded by \(e^{-3T}e^{3T}\).
Since \(2T/l=o(1/R)\), the space above \(3-2/l\) lies in \(P\), while the space through \(3-\gamma/2\) misses \(P+M\).
Thus (6) bounds the two traces in (7) with multiplier \(k\) on \(2k\) types.
With \(N=2k\) and \(\theta=1/(4d)\), (3) gives \(\log(2N/\theta)\le R^{1/200}\) and \(2k\delta\le\theta/(NR)\) as required in C2545.
Its lower error is at most \(\mathrm t M\le\theta\), so \(|3k-dz|\le dk\delta+1/4<1\).
Integrality and \(\gcd(3,d)=1\) prove divisibility, also for \(\delta=0\).
For fixed admissible \(\kappa\), exponential growth in \(g\) gives \(l\ge L^\mu\) for some \(\mu>0\), and the C1484 upper exponent gives \(k^2d\sqrt l\,\delta=o(1)\) throughout \(k\le L^{1/17}\).
It also gives \(d<L^{1/17}\) eventually, settling the larger sizes.

In the approximate variant the tail at three gives \(D_1\le(3+\delta)^2+2Ck^2\delta D_1\), with \(2Ck^2\delta=o(1)\) in the required range.
The bounded-support estimate of C1999 then gives error \(o(1/k)\) in both moments.
Integrality of the summed traces and girth force exact values \(3,15\), which follow directly from equality of laws in the exact variant.
Reversing weighted edges yields the two copies of the mean of \(h_x^2\), with \(c_x\) subtracted once for overlap.
The sign assumption controls the remaining walks.
The restriction on coefficients of size two handles \(h_x\le5\), and \(12\lfloor h_x/4\rfloor<2(h_x-3)^2\) for \(6\le h_x\le8\).
For \(h_x\ge9\) the last comparison reduces to \((h_x-9)(h_x-2)\ge0\).
Strict positivity below three and mean three thus force absolute degree three everywhere.

### Source scope

The direct inputs suffice at the uses listed below.
The Bra18 source record identifies the commutator method and locates Propositions 2.5 and 4.11 in the preprint.
The arithmetic was checked locally and requires no general diameter theorem.
I found no missing source input in this proof and did not independently audit Bradford's paper, the discovery search or unrelated conclusions of the supporting Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2546 statement](../../claims/Yin_C_A2546_v1.md#statement) | All quantifiers, thresholds, size conditions and conclusions (1)–(4). |
| [Finding](#finding) | [C2546 argument](../../claims/Yin_C_A2546_v1.md#argument) | Whole proof, both extensions without the degree bound and scope limits. |
| [Finding](#finding) | [C1483 graph conventions](../../claims/Yin_C_A1483_v1.md#graphs-and-traces) | Label action, summed trace and adjacency normalization. |
| [Finding](#finding) | [C1483 replacement](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth) | Attachments, size and girth for each replaced edge. |
| [Finding](#finding) | [C1484 reflections](../../claims/Yin_C_A1484_v1.md#short-explicit-edge-replacements) | Modulus, transitivity, girth, tree ball and order bound. |
| [Finding](#finding) | [C1484 scale](../../claims/Yin_C_A1484_v1.md#effect-on-the-whole-list) | Fixed choice of \(\kappa\) and upper exponent in \(L\). |
| [Finding](#finding) | [C1999 tree moments](../../claims/Yin_C_A1999_v1.md#the-first-excess-over-the-tree) | Equality through degree four in (2). |
| [Finding](#finding) | [C1999 tail estimate](../../claims/Yin_C_A1999_v1.md#from-approximation-to-exact-moments) | Bounded-support estimate (5) for the second and fourth moments. |
| [Finding](#finding) | [C2545 integer estimate](../../claims/Yin_C_A2545_v1.md#statement) | Kernel hypotheses, endpoint conventions, parameter bounds and both errors in (2). |
| [Finding](#finding) | [Bra18](../literature/Bra18/readme.md#yin) | Method attribution and recorded inspection limits. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the original lower-bound questions only. |
