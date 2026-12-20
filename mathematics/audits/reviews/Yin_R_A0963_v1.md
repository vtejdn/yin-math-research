---
author: Yin
---

# Attainable supports and the spectral formula in C1005

## Finding

At 2026-12-20T18:36 UTC an isolated agent for Yin independently checked the full statement and argument of [C1005 v1 as registered at 2026-12-20T18:33 UTC](../../claims/Yin_C_A1005_v1.md#decision-initial).
I had no role in proof development.
For this initial review I read the claim first, then its mathematical inputs, the relevant scope of the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) and the cited source material.
I received no development discussion, author defense or prior finding on C1005.
The proof supports all the stated conclusions.
This finding concerns the relative independence test and makes no assessment of Task completion.

### Attainability

By the [trace pairing of C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data), testing against any \(d\in D\) gives
\[
  \tau(dv^*xv)=\tau(dex)=\tau(dexe)
\]
because \(v,e\in Q\), \(vv^*=e\) and \(e^2=e\).
Thus the two-letter limit gives the actual \(L^1\) vanishing of \(E_D(e_\alpha x)\).
The normal pairings \(\tau(d\,\cdot\, x)\) pass to every weak-star cluster point.
The corner interval in \(Q\) is weak-star compact by the closed conditions on predual evaluations in the product of disks, and these pairings cut out a closed feasible set containing zero.

I checked both uses of the [prescribed support theorem of C1004](../../claims/Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) against its [argument](../../claims/Yin_C_A1004_v1.md#argument).
Its [corner calculation and halving](../../claims/Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) use the same nonembedding assumptions and allow every nonzero subprojection in \(Q\).
In particular, equivalent dyadic pieces have identical \(D\)-expectations because their connecting partial isometries commute with \(D\).
For a spectral approximation to any \(h\) in the interval of \(fQf\), \(r_i-t_i p_i\) is therefore centered and fixed by compression to \(p_i\).
The length-two word with letters \(u_i,u_i^*\) inserts \(u_i r_i u_i^*-t_i p_i\) between the chosen endpoints.
The projections sum orthogonally, and the sum of their finitely many test errors plus the spectral error times the endpoint norms can be made arbitrarily small for all targets.
This establishes the approximation in (2) before imposing feasibility.

For feasible \(h\) include the endpoints \(I,x\) and target \(D\) in that approximation for each interior letter needed.
For nonzero \(e\), C1004 (3) gives \(E_D(y_x)=0\) and \(\|exe-y_x\|_1=\|E_D(ex)\|_1\) with the original trace.
The second application of C1004 chooses one unitary on all of \(e\) for the centered list, every prescribed sign pattern and all endpoints and targets simultaneously.
If \(C\ge1\) bounds the endpoint norms and twice the interior norms, replacing the centered entries in a word of length \(l\) costs at most \((l-1)C^l\delta\) when each correction has \(L^1\) norm at most \(\delta\).
This bound is independent of \(e\), so the first approximation can be chosen sufficiently accurate in advance.
Length one needs no correction and zero support gives zero words.
The directed finite tests and tolerances give both limits for arbitrary \(X\).
Equation (2) with one endpoint the identity gives convergence against every bounded trace density, which separates the cluster points in the compact interval.
There is no separability or uniform test assumption.
Taking a subnet approaching the scalar limsup and a further weak-star convergent subnet also justifies the asserted upper bound on traces.

### Duality and stability

The pairing of \(h\) with one multiplier is \(\operatorname{Re}\tau(E_D(hx)d)\) since \(fhf=h\).
Replacing \(d\) by \(id\) gives the negative imaginary part, so the real constraints are exact.
For feasible \(h\), \(\tau(hT)=\tau(h(T-L))\le\tau((T-L)_+)\).
In the reverse direction compactness gives the finite subsystem for each \(c\) above the maximum.
The compact image has positive distance from the disjoint closed ray.
Orienting the separating normal \((a,b)\) toward the ray gives \(b\ge0\), and \(b=0\) contradicts strict separation because the image contains zero.
The choice \(L=-\sum_j(a_j/b)L_j\) belongs to the multiplier space and gives \(\tau((T-L)_+)<c\) by maximizing over the whole corner interval.
This verifies (3) without assuming dual attainment.

For a projection \(e\) the deficit is
\[
 \tau((f-e)B_+)+\tau(eB_-)
   =\tau(B_+)-\tau(eT)+\tau(eL).
\]
On \(B>t\) and \(B<-t\) it dominates \(t\) times the two corresponding terms of the squared distance to \(p\).
On the remaining positive and nonpositive spectral cuts the two distance terms are bounded by the traces of disjoint projections summing to \(f\,1_{[-t,t]}(B)\).
Positivity of the trace pairings suffices even when \(e\) and \(B\) do not commute.
Bounding the last summand by \(\sum_i\|d_i\|\|E_D(e x_i)\|_1\) gives (4) for any stated \(L\).
For an optimal \(L\), zero deficit of a maximizing effect forces \((f-h)B_+^{1/2}=hB_-^{1/2}=0\) by faithfulness.
The two supports fill \(f\) under the kernel hypothesis, forcing \(h=p\).
Along a maximizing net all finitely many error terms vanish by the two-letter test.
The limsup in (4) at fixed \(t\) is then bounded by the spectral trace, which decreases to zero as \(t\downarrow0\) by normality.

### Exact supports and sources

For finite \(X\) and finite-dimensional \(D\), the real and imaginary tests from a basis of \(D\) are represented by selfadjoint densities in \(fQf\) as in the multiplier calculation.
The objective has selfadjoint density \(T\).
I checked the [AW03 audit](../literature/AW03/readme.md#yin) against [Akemann and Weaver, Theorem 3.1, pp. 282–283](../../literature/pdf/AW03--journal.pdf#page=8), reading the statement and the proof through the deduction of the image equality from reference [1, 1.7].
I accept that assertion without rechecking the cited earlier theorems.
The nonzero corner is nonatomic by C1004, and the image equality preserves the imposed constraints and each individual objective value, also in a noncommutative corner.
The zero corner is immediate.
For any nonzero feasible projection the compressed centering identity above permits that exact support in C1004.

In the singleton example the [ICC argument of C991](../../claims/Yin_C_A0991_v1.md#extremality) applies to the free group on two generators.
Conjugating a nonempty reduced word by increasing powers of a letter avoiding cancellation at either end gives infinitely many distinct conjugates.
Its group factor has separable trace Hilbert space, and the dyadic cuts give the specified \(p\le f\).
Factoriality gives the coordinatewise scalar commutant and the [corner embedding convention](../literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) excludes embedding a nonabelian corner into it.
The bound \(|\tau_0(a_j)|\le1/2\) gives \(\|x_j\|\le1\) on the two orthogonal blocks and \(\tau_0(x_j)=0\).
All coordinates count because their weights are strictly positive.
Inside \(f\) the correction disappears, and the real dense span of the \(a_j\) leaves exactly the line through \(h_0\).
Its admissible multiples have eigenvalues \(s,s/2\) on two blocks of trace \(1/4\) each, with \(0\le s\le1\).
Thus only zero is a projection while the largest trace is \(3/8\).

I found no missing substantive source input at these uses.
For C1004 I used its proved version and checked the [Pop14](../literature/Pop14/Yin_U001.md#local-inputs-for-relative-independence) and [AP18](../literature/AP18/readme.md#corners-and-projections-in-finite-algebras) source records at the quantization, nonembedding and comparison steps.
This review does not re-audit the underlying external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1005 v1 statement](../../claims/Yin_C_A1005_v1.md#statement) | All hypotheses and conclusions, including (1)–(4), the optimizer, exact projection values and the singleton example. |
| [Finding](#finding) | [C1005 v1 argument](../../claims/Yin_C_A1005_v1.md#argument) | The entire proof, including both applications of C1004, trace pairings, arbitrary finite tests, separation, the spectral estimate, AW03 and the factor example. |
