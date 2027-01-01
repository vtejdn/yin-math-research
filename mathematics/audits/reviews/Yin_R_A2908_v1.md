---
author: Yin
---

# Independent review of the cyclic restriction and phase estimates in C2918 v1

## Finding

At 2027-01-01T14:00 UTC a separate agent for Yin, uninvolved in developing the proof, checked the complete statement and argument of C2918 v1 and found no gap at the stated scope.
The initial review used the fixed claim, the contract and the mathematical inputs below, without proposer discussion, drafts, defenses or prior verdicts on C2918.
Locating the normal-form source also displayed other mathematical passages and two source locator rows of C377 v3.
Only its normal-form source is used here.
This finding checks applicability of the upstream results and does not repeat their proofs or the original literature audits.

### Restriction and changes of variables

The first extension embeds \(W\) because \(\langle(c,-d)\rangle\) meets \(W\times\{0\}\) trivially.
Its map to \(W/\langle c\rangle\) has infinite cyclic kernel \(\langle t\rangle\), so both kernel and quotient are torsion-free.
Each amalgamation identifies two infinite cyclic subgroups in the kernel of the map onto \(\mathbb Z/d\).
Normal form preserves the embeddings and excludes torsion outside conjugates of the factors by taking powers of cyclically reduced words.
The finite generation assertion follows from the finite number of factors and the finite index.
On \(t^{j+in}K\) for \(0\le j<n,\ 0\le i<D\), the label \(t^n\) advances \(i\) with the sole wrap coefficient \(c\).
Since \(t\) commutes with \(W\), elimination gives \(B^D-cI_k\) in each cycle.
The trace factor is \(d\), hence the full logarithm before restriction has factor \(n/d=1/D\).
The same calculation in \(\langle W,t^n\rangle\) gives the single cycle and preserves the omitted logarithm upon inclusion and identity padding.

Augmentation allows one difference per signed nonidentity term of \(B\), plus \(k\) for \(1-c\).
In each circuit the inverse label acts on the left and commutes with its own \(g\), giving exactly \(D_0(1-g)/Q\).
The recurrence multiplies the combined differences on the left by the geometric sum.
Thus it uses \(O_{k,b}(nD)\) wires, including the circuit inputs since \(P^{1-\delta}\le D\).
Splitting repeated uses by copies costs at most a constant times the wire count.
Each definition has one pivot and at most two incoming terms, and each variable has at most two further uses.
The \(kn\) final rows balance the original inputs, so padding to \(k_*d\) works uniformly.

Unit shears and signed permutations contribute zero to the full logarithm.
Normalizing the \(kn\) outputs costs \(kn\log(Q/D_0)\), and normalizing the pivots costs \(-q\log\det J\).
All changes have bounded inverses over the rational group ring, preserving injectivity and bounded invertibility.
The sum of costs is forced by subtraction for finite logarithms only.
The pivot ratios \(m_0/n_0\) and \(SP^9/n_0\) tend to zero, and \(P^{0.1}\log P=o(P)\).
Maximality gives \(D<2^{2000(1-\delta)}P^{1-\delta}=o(P)\), so even the upper bound \(k\log(b^D+1)\) leaves the asserted negative order after division by \(d\).
Projection onto the original inputs is a bounded isomorphism on the graph of solved equations, giving dimension \(kn\) and the claimed norm bound.
For \(3-a-b_1\) the regular tree bound leaves a gap \(2-\sqrt3\) after subtraction of a unitary.
In an arbitrary unitary representation, \(B^Dx=cx\) gives equality of endpoint norms, forcing both free generators to fix \(x\) at the first step.
Then \(Bx=x\), so the equation gives \(cx=x\).
The coset representation detects the resulting permutation module, whose induced tensor resolution has alternating rank \(1-3+2=0\) per copy.

### Brown measures and phases

Joint substitution with trace rescaled by \(k\) gives (3).
Tonelli gives (4) for the negative part, and the positive part is uniformly bounded.
Injectivity is needed to identify the resulting full logarithm with the omitted one.
Bounded size and coefficient sum leave finitely many signed patterns after labeling terms and passing to their support subgroups.

For \(T=u_0^{-1}B\), each contributing primitive cycle has product one by torsion-freeness and length divisible by \(D\) by its degree.
Its rotations give divisibility of the summed trace by \(D\).
The first-moment argument of C927 applies to \(T^j\) using C1511 for \(I-vT^j\), with no separate functional calculus assumption.
On the disk the trace has modulus at most \(k<D\), hence vanishes.
Reverse Fatou gives integrability at radius one, and \(|1-r\lambda|\ge r|1-\lambda|\) supplies domination for the limit.
The finite conditional law test applies to \(B,c\) in \(W\).
The growth and diameter tests apply in the root extension with central infinite cyclic subgroup \(\langle u_0\rangle\) and Gram coefficient sum at most \((b+k)^2\).
They allow kernels.

For \(l\) distinct surviving frequencies, shifting an extreme to zero retains a maximal coefficient at absolute frequency at least \(L/2\).
The two real components together cost \(O(x/y)\) on the large derivative set since each has at most \(2L+1\) monotonicity intervals when nonconstant.
For \(l>2\), the normalized derivative threshold is at most \(2y=x^{(l-2)/(l-1)}\).
Induction therefore adds only an absolute constant per term, starting from the constant derivative modulus for two terms and allowing a single surviving monomial separately.
The phase replacement moves the angle by at most \(\pi\epsilon/D\), including for negative Laurent exponents in the derivative estimate.
Projecting the compact sublevel set by \(w\mapsto w^D\) costs at most \(D\) in Haar measure.
Beyond the stated cutoff the integrated tail contributes at most \(k(s-1)/D\), proving (5).
Under the strict bound \(|p_j|<D/2\), a frequency collision implies equality of both exponents, so the final growth bound is uniform in the second exponents.
Neither the graph estimate nor these conditional tests resolve the unrestricted questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2918 v1 statement](../../claims/Yin_C_A2918_v1.md#statement) | All quantifiers, conclusions and restrictions. |
| [Finding](#finding) | [C2918 v1 argument](../../claims/Yin_C_A2918_v1.md#argument) | Entire proof, example, auxiliary assertions and estimates. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, templates and limits of the result. |
| [Finding](#finding) | [C2801 v1](../../claims/Yin_C_A2801_v1.md#statement) | Unit weights and simultaneous output. |
| [Finding](#finding) | [C2801 costs](../../claims/Yin_C_A2801_v1.md#costs-and-the-final-columns) | Repetitions, scalar multiplier and full pivot cost. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Amalgam normal form as sourced there. |
| [Finding](#finding) | [C2896 v1](../../claims/Yin_C_A2896_v1.md#full-restriction) | Coset convention, trace and unitary quotient. |
| [Finding](#finding) | [C2896 free pair](../../claims/Yin_C_A2896_v1.md#the-free-pair) | Permutation module, resolution and divisibility comparison. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Full logarithm and shears. |
| [Finding](#finding) | [C1222 v1](../../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) | Signed linearization, copies and graph. |
| [Finding](#finding) | [C1222 tree estimate](../../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) | Regular lower bound. |
| [Finding](#finding) | [C1511 v1](../../claims/Yin_C_A1511_v1.md#statement) | Joint polynomial substitution and full logarithm. |
| [Finding](#finding) | [C927 v1](../../claims/Yin_C_A0927_v1.md#matrices-and-bounded-traces) | Bounded first-moment calculation. |
| [Finding](#finding) | [C2208 v1](../../claims/Yin_C_A2208_v1.md#prime-powers-for-the-two-blocks) | Primitive cycles and rotations. |
| [Finding](#finding) | [C2916 v1](../../claims/Yin_C_A2916_v1.md#conditional-law) | Central conditional law and weights. |
| [Finding](#finding) | [C2916 polynomial test](../../claims/Yin_C_A2916_v1.md#integral-polynomials-and-rectangular-matrices) | Full logarithm dichotomy. |
| [Finding](#finding) | [C2917 v1](../../claims/Yin_C_A2917_v1.md#a-finite-growth-test) | Projected powers for the Gram matrix. |
| [Finding](#finding) | [C2917 central characters](../../claims/Yin_C_A2917_v1.md#central-characters) | Diameter criterion and omitted logarithm. |
| [Finding](#finding) | [C1790 v1](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) | Derivative argument with explicit dependence on the term count. |
