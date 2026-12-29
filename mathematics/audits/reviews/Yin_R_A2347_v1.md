---
author: Yin
---

# Automatic bilinearity of the polarized Bloch envelope

## Finding

At 2026-12-29T16:04 UTC an isolated agent outside proof development independently reviewed the full statement and argument of C2374 v1, working-tree Git blob `453e59743455e8c41298b7df5e1badb1665aa181`.
The reviewer received the fixed Claim, the Task scope and the necessary inputs without development discussion, author defenses or prior findings on the Claim.

**Verdict.** The proof establishes the fibre criterion for (G2) under (G1) and the continuous complex bilinearity of the polarized product under both conditions.
The seven-dimensional example rules out automatic associativity.
This resolves the two parts of A0009 v6, milestone (WM4)(a), within the Bloch specialization.
The review does not cover the full reconstruction contract.

### The fibre criterion

I checked the pullback convention, compactness and norm bounds in C1281 v2, Lemma 1 and Proposition 2.
Affine functions separate points of \(K\), so the fibre in (1) is precisely the inverse image of \(x\) under evaluation at the first vector state.
The finite Bloch coordinate formula makes algebraically affine probes continuous and their pullback entries continuous in the probe.
Closedness in the compact space of affine probes, together with the constants, gives nonempty compact fibres.
Projection of the closed superlevel sets from the compact family to the Hausdorff space \(K\) proves upper semicontinuity.

For the isometry \(J\) with first column \(u\) and range containing \(Au\), the identity \(JJ^*Au=Au\) preserves the entire squared norm of the compressed first column.
The first entry of the compression on every test \(g\) is \(t g(x_1)+(1-t)g(x_2)\).
The choice of \(J\) may depend on \(f\), and a plane containing \(u,Au\) exists even when they are collinear or either weight vanishes.
This gives concavity with the required sign.
A single unitary coefficient in (G1) transports the first-vector bound to every unit vector, which recovers exactly the matrix inequality.

The truncated hypograph is convex, closed and contained in \(K\times[0,4\|f\|_\infty^2]\).
Strict separation from \((x,s)\) with \(s>q_x(f)\) gives a separator whose vertical coefficient is positive by comparison at the same \(x\).
Hence the infimum of all continuous affine majorants equals the maximum in (1) pointwise.
A least majorant must realize that infimum everywhere, and a continuous affine maximum is itself admissible.

### Norms and flow

The selfadjoint pullback bound follows by testing vector states.
Taking real and imaginary parts gives the factor two for complex functions and hence the factor four in (4) by differencing squared norms on the same fibre.
At a norming point of real \(h\) its first entry exhausts the column bound, so the increment in (5) is independent of the maximizing probe.
For \(h=a-b\), that increment is \(2h(x)\operatorname{Re}f(x)+h(x)^2\).
The weighted sum at \(b+u,b-u,b\) vanishes for every complex \(u\).

The real vector space \(E\) of continuous affine functions is closed in \(C(K,\mathbb R)\).
On each bounded ball (4) gives a finite Lipschitz bound, and adding the two bounds for \(Q(a\pm u)-Q(a)\) gives the stated linear growth.
The path space is complete and successive integral iterates have differences bounded by a geometric progression with ratio \(\delta L<1\).
This gives existence and uniqueness locally.
The scalar integral estimate in the proof works in both time directions and bounds the speed up to each finite endpoint.
Completeness then gives continuation and uniqueness gives the inverse flow.

For the difference \(w\) of two solutions, take any maximizer \(x_h\) of \(|w(t+h)|\).
Its deficit for \(|w(t)|\) is at most \(2\|w(t+h)-w(t)\|_\infty\).
For each \(\epsilon>0\), (6) gives a strictly positive lower bound for the deficit on the compact set where \(|\dot w(t)|\ge\epsilon\) whenever this set is nonempty.
Thus \(\dot w(t)(x_h)\) tends to zero uniformly in the choice of maximizer.
Evaluating the uniform first-order expansion of \(w\) at \(x_h\) gives an upper bound for the norm change, and evaluating it at a maximizer at \(t\) gives a lower bound.
Both bounds are \(o(|h|)\), also when \(w(t)=0\).
This proves isometry without metrizability of \(K\) or smoothness of the norm.
Surjectivity permits conjugating the reflection and doubling the midpoint defect against a fixed bound.
Differentiating midpoint preservation in time alone and using evenness forces \(W(a)=W(0)=2Q(u)\).

### Polarization and sharpness

Evenness permits interchanging the two arguments in (2), and simultaneous multiplication by \(\mathrm i\) supplies imaginary directions.
In each variable of \(D\) the second difference cancels exactly, giving separate midpoint identities.
The same identities for \(B\) follow by subtracting two instances of (2).
Continuity and vanishing on the axes imply real bilinearity in both cases.
Expanding the mixed term \(D\) now gives (2) on all of \(V\).
In (3) the odd indices contribute \(\mathrm i B(\mathrm i a,b)\), so the first argument of \(H\) is conjugate-linear and the twist by \(a^*\) gives the specified bilinear product.
The skew identity for \(B(\mathrm i a,b)\) gives Hermitian symmetry and zero imaginary part on the diagonal.
Continuity follows from (4) and polarization in either equivalent norm.
I checked that the scalar shift, involution and norm arguments giving (17)–(18) in C1281 v2 require no associativity.

For C2349 I checked the seven-dimensional doubling construction, the oriented plane probes and their attainment of the proposed majorant on the sphere.
Twice the length of the projected cross product of the perpendicular components is at most the sum of their squared lengths, giving positivity of the defect.
Isometric compression preserves the inequality and contact on the sphere forces leastness on the ball.
For perpendicular imaginary quaternion units \(p,q\), the two parenthesizations of \((p,0)(q,0)(0,1)\) in the doubled real algebra give \((0,pq)\) and \((0,qp)\).
These differ, and the map sending imaginary vectors \(a\) to \(-\mathrm i a\) in the polarized algebra preserves that obstruction.

### Source verification

I checked Conway, second edition, Theorem IV.3.9 on printed p. 111, and accept its strict separation statement for the real locally convex product space above.
I did not audit its proof dependencies.
I also checked Nica, arXiv:1306.2380v1, p. 1, for the reflection argument for bijective isometries of real normed spaces.
The Claim proves the needed midpoint conclusion locally.
I found no unresolved source or mathematical input for this Claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2374_v1.md#statement) | All hypotheses and conclusions, including the equivalence, polarization, norm identities and failure of automatic associativity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2374_v1.md#argument) | Whole proof from fibre compression and strict separation through the global flow, midpoint argument and complex polarization. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Scope of the Bloch specialization only. |
| [Finding](#finding) | [Working milestones](../../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) | (WM4)(a) on bilinearity and associativity under (G1) and (G2). |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Definition 1, Lemma 1 and Proposition 2 for the probe topology, matrix combinations, polarization and (14), (16)–(18). |
| [Finding](#finding) | [C2349 v1](../../claims/Yin_C_A2349_v1.md#decision-reviewed-balls-and-associativity) | Sufficiency of the oriented probes, doubling in dimension seven and nonassociativity. |
| [Finding](#finding) | [Conway](../literature/Con90/readme.md#yin) | Theorem IV.3.9, p. 111, strict separation of the truncated hypograph and a point. |
| [Finding](#finding) | [Nica](../literature/Nic13b/readme.md#yin) | Reflection proof of midpoint preservation on p. 1 of the first arXiv version. |
