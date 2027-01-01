---
author: Yin
---
# Independent review of the cubic templates on four letters

## Finding

On 2027-01-01T16:17 UTC I checked the complete statement and argument of [C2930 v1](../../claims/Yin_C_A2930_v1.md#statement) for Yin in an isolated agent review.
I took no part in developing the proof.
I received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs, without prior findings on the proof, development discussion or author defenses.
I find the claim valid at its stated scope, including the comparison for arbitrary kernels, the injective reductions and the example with torsion.

### Input and uniformity

For \(A=T^*T\) the trace on the kernel is unchanged, the positive singular values are squared and the uncollected coefficient sum is at most \(b^2\).
Taking \((m,r,k,M,\epsilon)=(k,u,v,b^2,1/4)\) in the notation of [C2865](../../claims/Yin_C_A2865_v1.md#statement) gives one copy of the law of \(T^*T\) and an additional mass \(uk\) supported in the interval of (3) before taking logarithms.
This yields (3) and \(b_0\) even for \(T=0\).
Transposing the finite row inverses gives the required column inverses since the full integral array is symmetric.
On the positive part of the law, the independent circle factor adds an integrable logarithm of mean zero by [C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates).
It adds no kernel, and both orientations of the difference act injectively on finite vectors on each infinite orbit.

The \(b_0\) pairs in each position have fixed signs, since reversing the assigned elements absorbs negative coefficients and unused pairs cancel.
The extra marks generate the full product even if every pair cancels.
[C2929](../../claims/Yin_C_A2929_v1.md#marking-and-lengths) allows all these repetitions, gives positive words independent of the assignment and preserves the requisite subgroup and torsion conditions.
Right cosets preserve both the regular laws and finite-vector injectivity.
For the [matrix tests](../../claims/Yin_C_A2929_v1.md#matrix-tests), the basis change costs at most a factor two in length, so [C2654](../../claims/Yin_C_A2654_v1.md#statement) at \(W=N\) gives the strict thresholds \(4l(r+1)\) and \(8l(r+1)\) and the distribution bound stated in C2929.
Equality of the full laws on a proper subset follows from the free subgroup directly.

### The graph and the cover

The [splittings](../../claims/Yin_C_A1483_v1.md#sparse-signed-equations-and-positive-paths) preserve each occurrence and join the split vertex by identity edges up to sign.
The new pivots are units, and back substitution along a path gives \((-1)^h x_1\cdots x_{h+1}\) in that order, including for the empty word.
In particular no inverse letter is needed in the final array.
Distinct paths separate repeated incidences.
The initial identity connections and the four added letter pairs give generating walks based at an old row.

The two deficits of each internal pair can be matched together, leaving equal total deficits on the two sides.
The [five by five pattern](../../claims/Yin_C_A1483_v1.md#completing-degrees-without-changing-the-equations) has a connected identity route between its ports after the indicated relabeling.
Subtracting row four from row three and bringing rows three and five to the front gives diagonal block determinants \(-(1+z+z^2)\) and \(1+z+z^2\), with an odd row permutation.
Thus the determinant is \((1+z+z^2)^2\), with circle logarithm zero.
The forced rows and columns in the first principal minor leave equal rows.
For the alternative relabeling of the original block the same expansion gives \((2+z)^2\) and logarithm \(2\log 2\).

For [the edge deletion in C1483](../../claims/Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth), the inverse entry \(1/2\) gives a nonzero cofactor as well as an invertible block.
Changing the punctured matching on the alternating cycles leaves a path with the two ports as endpoints and isolated common edges.
The path has even vertex count both before and after removing the endpoints, with a unique matching in each case.
Thus the top terms of \(q\) and \(p\) each come from one permutation and survive every prime.
Separate copies restore all degrees without repeated positions, and any crossing cycle contains both attachments and a path of length at least \(g-1\) between the ports.

At consecutive internal pairs \(2j-1,2j\) the identity link makes the two short walks into walks at the same row.
Even at an odd path end only one pair is left over.
The last substitution changes a row-to-row transport to \((s' z^h)(s z^h)^{-1}=s's^{-1}\), so all generating walks survive.
The connected copies give access to every vertex type, proving connectivity of the cover, whose cycles project without backtracking.
Every vertex can reach a common base of the two short walks within a computable distance depending only on \(g\).
The same conjugation of the free pair at each start permits [the tree estimate in C1483](../../claims/Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends).
The bound \(4-2\sqrt3\) loses at most a computable factor from walk length and the number of possible starts in a degree-three ball.
The sign change on one side then controls both spectral endpoints.

### The two polynomial eliminations

Equation (4) uses only the commutation with \(Y_0\), whose entries are integers.
The upper left blocks are \(A(q_0 I)\) and \(-A_1(p I)\), with the polynomial on the right in each case.
For finite vectors, a nonzero Laurent polynomial on each infinite \(z\)-orbit is injective over every field in which it stays nonzero.
At the first stage the zero cofactor kills the contribution at the returning port after multiplication by the determinant, in either orientation.
At the second stage the equation \(q y_e=-p x_j\) forces agreement of the returning values on all edges of column \(j\).
The resulting vector lies in \(\ker A_1\), hence vanishes on finite support, and injectivity of \(p,q\) recovers both inputs.
For the adjoint, applying \(q^*\) to the zero sum at column \(j\) gives \(-p^*\sum_{e=(i,j)}s_e^*x_i=0\).
This uses no interchange of an old letter with \(p^*\).
The same conclusion follows from injectivity of \(p^*,A_1^*,q^*\) on finite vectors.
These arguments also apply in characteristics two and three.
Full column rank at every prime forces all Smith factors to be units, and composition and algebraic tensor products over each prime field preserve the injections.

### Logarithms and the contract

The full block logarithm is the integral of the logarithm of the absolute fiber determinant, finite and nonnegative for each nonzero integral determinant polynomial here.
The [logarithmic ring criterion of C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) therefore permits the affiliated inverse pivots even when a polynomial vanishes on a finite subset of the circle.
The right multiplier in (4) factors as \(\operatorname{diag}(q_0 I,I)\) times a unit lower shear, giving \(s_0\ell(q_0)\) by the [triangular rule used in C2922](../../claims/Yin_C_A2922_v1.md#a-weight-at-one-site).
Removing the other off-diagonal block and the diagonal units preserves rank in both directions, so stabilization preserves the stated nullity.
For injective input the correction from each stage is \((h_0-s_0)\ell(q_0)+s_0\ell(p_0)\).
It vanishes at the first stage and equals \(m_1(2\ell(q)+\ell(p))\) at the second, also if the initial full logarithm is \(-\infty\).

For \(B_2=UB_1V\), the generalized inverse of \(B_1\) is
\[
 (B_1^\dagger B_1)V B_2^\dagger U(B_1 B_1^\dagger),
\]
since inserting the middle three factors between two copies of \(B_1\) recovers \(B_1\).
The support projections have zero \(J\), so [C927 (3)](../../claims/Yin_C_A0927_v1.md#what-a-single-power-sequence-can-force) transfers finiteness of \(J(B_j^\dagger)\) both ways.
For finite values, applying that inequality to both the bounded operators and the compressed inverses gives (5) with the summed trace.
The shear containing \(-X(D')^{-1}\) is conjugate to the bounded shear by \(\operatorname{diag}(I,D')\).
The coefficient bounds on the bounded factors and \(J(W^{-1})=J(W)-\ell(W)\) for units with nonnegative full logarithm give a computable cost for all changes.
This proves (1) without subtracting infinite logarithms.

There are boundedly many initial occurrences and splits for fixed \(k,b\), at least one slot of length greater than \(N\), and all path lengths are \(O_{k,b}(N+1)\).
Both completions cost bounded factors for fixed \(g\), giving (2) and \(f(m)/N\to0\) without any monotonicity assumption.
Searching for \(N>8f(m)\) therefore works above the prescribed lower limit before any evaluation.
The forward bound uses exactly \(3m\) terms, and the upper inequality in (1) gives the reverse lower bound.
For the injective restriction, all two-generator inputs can be retained intact, including finite presentations.
[C1397, parts 1–2](../../claims/Yin_C_A1397_v1.md#statement) at subgroup order one first yields the rank lattice from the injective tests over the chosen class.
Only then does its estimate apply with \(D=1\) and \(b'=9(k+b)^2\), giving the claimed explicit bound by a finite maximum.
This avoids assuming finite presentation of a support subgroup.

In [C2927](../../claims/Yin_C_A2927_v1.md#scalar-construction) the kernel of \(C\) has trace at least \(1/2\).
On this subspace \(Y_1\) has the independent scalar law of [C1114](../../claims/Yin_C_A1114_v1.md#statement) scaled by that trace, so its logarithm diverges.
The circle factor and the bounded invertible factor \(2d-D_1\) preserve injectivity and divergence.
The nonzero coefficients at \(w^2,w^2h\) retain the involution \(h\) on the support subgroup.
Thus (6) supplies the stated example with torsion.

**Source scope.**
I checked the cited project statements and relevant arguments for applicability, including the summed trace conventions.
I found no missing source input in the new deductions.
I used the upstream results as given, without independently recertifying their full proof chains or the original external sources.
The uniform equivalence concerns one bound per \(k,b\) across the indicated evaluations, with explicit transfer when bounds are supplied.
It gives no particular growth rate and does not decide the torsion-free questions or complete A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2930 v1 statement](../../claims/Yin_C_A2930_v1.md#statement) | All template properties, ranges, equivalences, and the example allowing torsion. |
| [Finding](#finding) | [C2930 v1 argument](../../claims/Yin_C_A2930_v1.md#argument) | Entire proof and cited interfaces, including both orientations at every prime and the logarithmic estimates for arbitrary kernels. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zeros, group classes and quantifiers for the reductions only. |
