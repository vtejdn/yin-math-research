---
author: Yin
---
# Two translations with prescribed cyclic laws at a strict crossing

On 26 December 2026 UTC a delegated researcher for Yin tested the simultaneous use of [C1935 (6)](Yin_C_A1935_v1.md#two-columns) and both translation equations on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I checked the construction and added quantitative bounds on the retained mass and the freedom to prescribe a lower bound tending arbitrarily slowly to zero.
The obstruction below concerns the inference from those data with finitely many cyclic spectral laws.
The questions for the regular trace in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) remain open.
The starting point is [L25](../ledger/Yin_L_A0025_v1.md), which used three relative laws for one trinomial and failed a regular trace test at a short word.

## Statement

Fix linearly independent \(a,b\in\mathbb R^2\) satisfying
\[
 |A|<2|B|,\qquad A=\|a\|^2-\|b\|^2,\qquad B=a_1a_2-b_1b_2.
\]
Let \(\mathcal W\) be any finite list of nonidentity words in the free group on \(g,h\).
There are unitaries \(g,h\) generating a free group in a finite von Neumann algebra with a faithful normal tracial state \(\tau\), such that every word in \(\mathcal W\) has Haar spectral measure.
For
\[
 Z=[e_1-e_2g,\ a-bh],\qquad
 F(t)=(\operatorname{Tr}_2\otimes\tau)\big(\mathbf1_{[0,t]}(|Z^*|)\big),
\]
we can arrange either of the following outcomes in separate models.
The matrix trace has \(\operatorname{Tr}_2(I_2)=2\).

* \(0<F(0)<1\).
* \(F(0)=0\) and \(\int_0^1 F(t)\,dt/t=\infty\).

In particular we can prescribe the regular free group trace on an arbitrary fixed ball and the full spectral laws of all its nonidentity words.
The models depend on the ball.
More precisely let \(L\ge1\) bound the word lengths and let \(\psi:[0,\infty)\to[0,1]\) be any nonincreasing function tending to zero.
For a constant \(C>0\) depending only on \(a,b\), the first model can have \(F(0)\ge\exp(-CL^2)\).
The second can have
\[
                      F(e^{-T})\ge\exp(-CL^2)\psi(T)
                                         \qquad(T\ge0) .             \tag{Q}
\]
It still has divergent integral even if \(\psi\) is integrable.
The two translation equations are the rows of \(\operatorname{diag}(g,h)Z^*(x,y)^{\mathsf T}=0\),
\[
  gx-y=0,\qquad h(a_1x+a_2 y)-(b_1x+b_2y)=0.                  \tag{1}
\]
The two residuals have sum of squared norms at most \(t^2\|(x,y)\|^2\) on the spectral space through \(t\).
The proof of (6) in C1935 uses just those estimates, unitarity and the strict crossing, so it applies to the whole spectral space in both models.
This includes the orthogonality of the two component images on the exact kernel.

## Argument

### A singular two-dimensional representation

Choose \(r\in\mathbb C\) with \(\operatorname{Re}r=-A/(2B)\), \(\operatorname{Im}r\ne0\) and \(|r|<1\).
Put
\[
 u=e_1,\qquad v=(r,\sqrt{1-|r|^2})^{\mathsf T},\qquad
 c=a_1u+a_2v,\qquad d=b_1u+b_2v.
\]
Then \(\|c\|^2-\|d\|^2=A+2B\operatorname{Re}r=0\) and both vectors are nonzero.
Prescribe \(g u=v\) and \(h c=d\).
Thus \((u,v)\) solves (1) for every unitary completion.

The two edges joining the lines of \(u,v\) and those of \(c,d\) are disjoint or form a path.
Indeed \(B\ne0\) excludes a coincidence of both endpoint pairs, and the endpoints within each edge are independent.
Distinct lines among these endpoints are never orthogonal.
For independent real coefficient pairs \(p,q\), the imaginary part of
\((p_1u+p_2v)^*(q_1u+q_2v)\) is \((p_1q_2-p_2q_1)\operatorname{Im}r\).
Orient a path consistently, using inverse generators as needed.
For each oriented edge take the corresponding prescribed unit vectors \(s,t\) in order, dividing \(c,d\) by their common norm.
Choose unit vectors \(s',t'\) on their perpendicular lines and use
\[
 U(z)=t s^*+z t'(s')^*,\qquad |z|=1,
\]
with the same parameter \(z\) on both edges.
Use the adjoint to recover an original generator whose orientation was reversed.
Write \(g(z),h(z)\) for these completions.

For any nonempty cyclically reduced word \(w\), count the \(p\) positive and \(q\) negative letters in the oriented alphabet.
Its ordinary two-dimensional trace is a Laurent polynomial with nonzero extreme coefficients at \(p\) and \(-q\).
For degree \(p\) take the perpendicular transport on positive letters and the prescribed transport on negative letters.
The trace of this product of rank-one maps is a cyclic product of consecutive inner products, in the order in which the maps act.
For distinct endpoint lines every choice of original or perpendicular vectors gives a nonzero inner product, by distinctness and nonorthogonality in dimension two.
At a common endpoint consecutive transports must traverse the path in the same orientation or both in reverse, since an immediate reversal is excluded.
Thus either both vectors there are perpendicular vectors or both are prescribed vectors, so their inner product is nonzero as well.
Interchanging the choices proves the assertion at degree \(-q\).
At least one transition involves distinct lines, as a forest has no nonempty closed walk without a reversal.
At this transition the corresponding inner product has modulus strictly less than one even if exactly one vector is replaced by its perpendicular, since the original lines are nonorthogonal.
Consequently both extreme coefficients have modulus strictly less than one.

The determinant of \(w\) is a unit scalar times \(z^{p-q}\).
A fixed eigenvalue \(\lambda\) on any arc would give
\(\operatorname{Tr}_2(w)=\lambda+\det(w)/\lambda\) identically, with \(|\lambda|=1\).
If \(p,q>0\), the exponents on the right miss both extremes.
Otherwise its constant coefficient has modulus one, also impossible.
The discriminant cannot vanish identically, since the square of the trace has two distinct extreme degrees and four times the determinant has just one.
In particular no nontrivial word acts as the identity on an arc.
Cyclic reduction and conjugation preserve these spectral conclusions.

### Bounded densities and perturbation

Enlarge the list by \(g,h\), cyclically reduce each word and replace the result by its shortest repeating block.
Retain one representative of each such block up to cyclic rotation and inversion.
Call the resulting set \(\mathcal V\).
Haar measure is preserved by nonzero integer powers and inversion, so it suffices to realize the specified laws on \(\mathcal V\).

Take a small closed arc of positive length avoiding the finitely many discriminant zeros for these words.
On its interior their eigenvalues have local real analytic arguments, by the quadratic formula.
None of these arguments is constant on a subarc, so we can shrink to a common closed subarc \(I\) on which every derivative is bounded away from zero and every argument ranges over less than a full turn.
For normalized arclength on \(I\) and normalized matrix trace, the laws of all words in \(\mathcal V\) have bounded densities by change of variables.
Replacing \(h\) by \(h_\epsilon=e^{\mathrm i\epsilon}h\) rotates each word by a scalar phase and leaves these bounds unchanged.
For each fixed \(\epsilon\) the resulting pair still generates an abstract free group, since equality of any word to the identity almost everywhere would give a constant eigenvalue for the original word on an arc.

In the unperturbed model on \(I\), (1) gives a kernel of trace at least \(1/2\) in the indicated matrix convention.
Its trace is at most one by the first equation.
Here are quantitative choices for the arc.
All constants in this part may depend on the fixed coefficient vectors.
In the two extreme coefficients above each modulus is at least \(\kappa^L\) for some \(0<\kappa<1\), by the finite set of nonzero transition moduli.
For a word of length at most \(L\) write \(T(z)\) for its ordinary trace in the two-dimensional family, \(d(z)\) for its determinant and \(D=z\,d/dz\) for the operator on Laurent polynomials.
The discriminant \(T^2-4d\) has top coefficient of modulus at least \(\kappa^{2L}\) at \(2p\), since \(p-q<2p\).
Also for every word with both signs present use the Laurent polynomial
\[
             P_w=(DT)^2-(p-q)T DT+(p-q)^2d .
\]
Its top coefficient at \(2p\) is \(pq\) times the square of the top coefficient of \(T\), again of modulus at least \(\kappa^{2L}\).

Indeed on an interval of simple eigenvalues write \(z=e^{\mathrm i\theta}\), \(\lambda_j=e^{\mathrm i\theta_j(\theta)}\) with analytic local arguments.
Then \(DT=\theta_1'\lambda_1+\theta_2'\lambda_2\) and \(\theta_1'+\theta_2'=p-q\).
Multiplying the two expressions \(DT-(p-q)\lambda_j\) gives
\[
                P_w=-\theta_1'\theta_2'(\lambda_1-\lambda_2)^2.
\]
Every \(|\theta_j'|\le L\), by differentiating the product of unitaries and taking its matrix entry on a unit eigenvector.
More explicitly, on the simple spectrum a local unit eigenvector is obtained by normalizing the corresponding projection applied to a fixed vector.
Differentiating its eigenvalue equation and testing on that same vector of the eigenbasis cancels the eigenvector derivatives.

For a word all of whose oriented letters have the same sign, use the inverse word if necessary to make them positive.
The derivative generator \(-\mathrm i\,w'(\theta)w(\theta)^*\) is the sum of the projections onto the perpendicular output lines of the letters, conjugated by the preceding products.
For length at least two rotate the word to put first two factors whose joining lines are distinct, which is possible by the forest argument.
Conjugating their two projection terms by the inverse first letter gives projections onto the perpendicular of the first input line and the perpendicular of the second output line.
Their sum has a positive lower bound independent of the word and of \(\theta\), by distinctness and the finite set of possible transitions.
Thus both argument derivatives are bounded below by the same positive constant on simple spectrum, using the eigenvector calculation above.
Cyclic rotation does not change eigenvalues.
For a single positive letter, its eigenvalues are always distinct, since a repeated eigenvalue would make the unitary scalar and its endpoint lines equal.
The expectation of its derivative projection on each eigenvector is positive.
Otherwise the vector lies on the prescribed output line and hence also the input line by acting with the adjoint, a contradiction.
Compactness gives a positive uniform lower bound, and inversion preserves the absolute derivatives.

Use the discriminants, the indicated \(P_w\) and the trace polynomial for \(g\).
After clearing negative powers all have degree at most \(2L\), and absolute leading coefficient at least \(\kappa^{2L}\).
There are at most \(C_1 L 3^L\) roots in total, since there are at most \(4\cdot3^{j-1}\) reduced words of each length \(j\ge1\).
For a sufficiently large fixed \(C_2\), the union of the disks of radius \(2\delta\) about the roots, \(\delta=\exp(-C_2 L)\), does not cover the circle.
Indeed each disk cuts out length at most a constant times \(\delta\) by the chord formula.
Use a point outside the union as the center of an arc of angular length at most \(\delta\).
On it every polynomial used has modulus at least \(\kappa^{2L}\delta^{2L}\) by multiplication of its linear factors.
For the trace of \(g\) there is the stronger lower bound \(\kappa\delta\) since the cleared polynomial has degree one.
Take the length of \(I\) to be \(\kappa\delta/8\), increasing \(C_2\) if needed to have \(L\delta<1\).
The trace of \(g\) changes by at most twice the angular distance, so its mean there is nonzero.
The eigenvalues admit analytic arguments along this interval by continuation of the two simple roots.
For mixed signs the formula for \(P_w\) gives
\[
               |\theta_j'|\ge \kappa^{2L}\delta^{2L}/(4L)
                          \qquad(j=1,2).
\]
Together with the one-sign estimates and the length of \(I\), change of variables gives a common upper bound \(\exp(C_3 L^2)\) for the densities.
There is no wrapping multiplicity since each argument changes by less than one full turn.

For a second model, first eliminate \(y=gx\) in (1), leaving
\[
 D(g,h)=h(a_1+a_2g)-(b_1+b_2g).                                  \tag{2}
\]
For almost every \(z\in I\), the matrix \(a_1+a_2g(z)\) is invertible by the density for \(g\) and \(a\ne0\).
For each such \(z\), the ordinary determinant of \(D(g(z),h_\epsilon(z))\) is a nonzero polynomial in \(e^{\mathrm i\epsilon}\) by its leading coefficient.
Choose strictly increasing \(T_j\ge2^j\) with \(\psi(T_j)\le2^{-j}\), \(j\ge1\), and put \(T_0=0\).
Fubini's theorem therefore permits choices \(0<\epsilon_j<\exp(-T_j)/(1+\|d\|)\) for \(j\ge1\) such that the \(j\)-th perturbed operator has zero kernel almost everywhere on \(I\).
The unit vector \((u,v)/\sqrt2\) has residual norm at most \(\epsilon_j\|d\|/\sqrt2\).
Thus each four-dimensional fiber has at least one singular value at most this threshold, contributing at least \(1/2\) of trace in the \(j\)-th block.
Take their direct sum with trace weights \(2^{-j}\).
Its kernel is zero and its integral is at least
\[
 \frac12\sum_{j\ge1}2^{-j}\max\{0,-\log(\epsilon_j\|d\|/\sqrt2)\}=\infty.
\]
If \(T_{j-1}\le T\le T_j\), every block from \(j\) onwards contributes to the trace through \(e^{-T}\).
The total lower bound in this part is \(\frac12\sum_{k\ge j}2^{-k}=2^{-j}\ge\psi(T)/2\).
The word densities are bounded by the same bounds as before.
In both constructions the mean normalized trace of \(g\) on this part is nonzero by the choice of \(I\).

### Changing just one cyclic law

Fix \(w\in\mathcal V\), use the length bound \(L\) from the statement, and let \(m\) denote Haar probability on the circle.
For any bounded probability density \(f\ge1/2\) relative to \(m\), we construct a tracial block with zero kernel for \(Z^*\) in which the spectral laws on \(\mathcal V\) are
\[
  \left(1+\frac{f-1}{N_w}\right)m\quad\text{for }w,\qquad
  m\quad\text{for all the other words}.                           \tag{3}
\]
The positive integer \(N_w\) is independent of \(f\).

Make a cycle of length \(|w|\) with distinct vertices and edges, allowing a loop or parallel edges.
Read \(w\) around it, using a directed edge of the corresponding generator in the reverse direction for an inverse letter.
Cyclic reduction ensures at most one incoming and one outgoing edge of each generator at each vertex.
Fill all missing directions by growing trees with fresh vertices out to distance \(L\) from this cycle, filling each vertex at distance less than \(L\).
For each generator match the remaining unused outgoing and incoming slots arbitrarily.
Their numbers agree since every existing edge of that generator uses one slot of each kind.
All these last edges join vertices at distance \(L\).
The resulting graph has \(N_w\) vertices and its two generators act by permutations.

Give each directed edge \(e\) an independent Haar scalar phase \(s_e\) initially.
Write \(S\) for the phase product along the distinguished cycle in the reading direction, using reciprocals on edges read backwards.
Weight the product measure of the phases by \(f(S)\).
This is a probability measure since \(S\) is initially Haar.
In addition, to each edge off the distinguished cycle assign a distinct free generator \(k_e\) of an auxiliary free group \(K\), and on the cycle put \(k_e=1\).
For each letter \(g,h\) use the matrix
\[
 \sum_{e\ \text{of this letter}} E_{\mathrm{source}(e),\mathrm{target}(e)}
           \otimes s_e\lambda_K(k_e)
\]
over the phase algebra and group von Neumann algebra of \(K\).
Both matrices are unitary since at each source and target there is just one incident term in the corresponding role for that letter, with unitary weight.
Use normalized matrix trace, phase integration and the regular group trace on \(K\).
The row convention reads a product from left to right, using adjoint weights on reversed edges.

For \(v_0\in\mathcal V\) and \(n>0\), the trace of \(v_0^n\) sums weights of closed paths, divided by \(N_w\).
We check that any such path using an edge off the cycle has zero group trace.
If it never uses the cycle edges, its sequence of free labels is reduced and nonempty.
Otherwise split the cyclic path into maximal consecutive blocks of edges off the cycle, separated by nonempty runs on the cycle.
Each block has length at least \(2L+1\), since a nonbacktracking excursion from the cycle to itself must use at least one of the matching edges and traverse the full tree depth before the first and after the last.
Within each block the free labels are reduced.
After dropping cycle edges, cancellation at any junction can remove fewer than \(|v_0|\) letters from each adjacent block.
Indeed cancellation of \(|v_0|\) pairs would give mutually inverse segments of length \(|v_0|\) in the periodic reading of \(v_0\), since different edges off the cycle have different free labels.
This would identify a cyclic rotation of \(v_0\) with its inverse up to rotation.
Such a symmetry pairs the letters on a circle by an index reflection \(i\mapsto j-i\) modulo \(|v_0|\), sending each letter to its inverse.
It would fix a letter or exchange adjacent letters, impossible for a cyclically reduced word.
Thus even with cancellations at both ends every block retains a nonempty middle, and no new junction can arise.
More explicitly, cut at a block boundary and reduce successively from left to right.
The last block already read retains a suffix of length at least \(2L+1-(|v_0|-1)>|v_0|\), so the same cancellation bound applies at the next step.
The product of the edge labels in \(K\) is nonidentity, proving the zero trace assertion.

A closed path entirely on the cycle travels in one direction.
Its periodic reading must have both \(v_0\) and \(w\) or \(w^{-1}\) up to rotation as shortest blocks, whence \(v_0=w\) by the choice of representatives.
Here the periods of a doubly infinite sequence form a subgroup of \(\mathbb Z\), so the least positive period divides each period.
There is just one starting vertex reading \(w\) in the specified direction because \(w\) has no smaller period.
The reverse direction is excluded by the reflection argument.
The only contribution to the \(n\)-th moment of \(w\) is therefore
\(N_w^{-1}\int s^n f(s)\,dm(s)\).
Negative moments follow by adjoints, proving (3).

To verify injectivity it suffices to use the original product measure of the phases by absolute continuity.
Rotate all generator \(g\) phases by \(z\) and all generator \(h\) phases by \(z^2\).
For each fixed original tuple, (2) becomes
\[
  -b_1-b_2zg+a_1 z^2 h+a_2 z^3 hg.
\]
After removing the lowest power the constant coefficient is a nonzero scalar times a unitary.
By [C12 v1 (9)](Yin_C_A0012_v1.md#one-variable-specialization-with-an-affiliated-constant-inverse) applied to this polynomial \(P\) as \(P(\zeta-1)\) with base point \(\zeta=1\), it has zero kernel outside countably many \(z\).
The coefficients are bounded in a finite tracial algebra.
The kernel trace is measurable as the decreasing limit of the traces of \((I+jP^*P)^{-1}\).
Integrating in \(z\) and using invariance of the original product measure under these rotations gives zero kernel trace for (2).
Equation (1) now proves the claim for \(Z^*\) on this whole block.

### Combining the laws

In either two-dimensional construction, let \(\rho_w\) be its bounded density for \(w\in\mathcal V\), taking the trace mixture in the perturbed case.
Assign that construction weight \(\eta>0\) and each of the blocks (3) weight \(\beta=(1-\eta)/|\mathcal V|\).
Choose \(\eta<1\) small enough that
\[
  f_w=1-\frac{\eta N_w}{\beta}(\rho_w-1)\ \ge\ 1/2
\]
for every \(w\), possible since all lists and bounds are finite.
These are probability densities.
In fact \(N_w\le |w|(1+4\sum_{j=0}^{L-1}3^j)\) by the tree construction.
Thus \(\eta=\exp(-C_4 L^2)\) works with \(C_4\) sufficiently large depending only on \(a,b\), since the size of \(\mathcal V\) is at most exponential in \(L\) and every \(\rho_w\) is at most \(\exp(C_3 L^2)\).
For each \(w\) its total density is \(1+\eta(\rho_w-1)+\beta(f_w-1)/N_w=1\).
The direct sum trace is faithful and normal, and freeness of the abstract group follows already on the two-dimensional part.
The other blocks are injective, so the first construction has kernel trace between \(\eta/2\) and \(\eta\), and the second has zero kernel with divergent integral.

This gives the two quantitative lower bounds, including (Q), by choosing \(C\ge C_4+\log 2\).
The trace cannot be the canonical trace of these two group elements.
Otherwise the distinct free words \(h^j g h^{-j}\) for \(1\le j\le n\) would be orthonormal in the trace Hilbert space, and their average would have norm \(n^{-1/2}\).
In the two-dimensional part its trace equals the nonzero mean trace of \(g\) there, independently of \(n\).
Cauchy–Schwarz bounds the full norm below by \(\sqrt\eta\) times the modulus of that mean, a contradiction.

Thus any fixed finite list of cyclic spectral laws, even with both translation equations and their simultaneous orthogonality estimate, leaves both failures possible.
This does not exclude using a growing list with quantitative control, or other consequences of the full regular representation.
The mass retained by this construction can decrease with the length of the words tested.

## Current assessment

[Selected decision](#decision-reviewed-finite-cyclic-laws)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:05 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every strict crossing of the indicated real coefficients and every finite word list, the positive kernel and injective alternatives and the uniform lower bounds in terms of word length. |
| argument | [Argument](#argument) | Two-dimensional family, quantitative arc and perturbation, correction of all powers by the labeled cycles, injectivity, lower bounds and failure of the canonical trace. |
| dependency | [C1935](Yin_C_A1935_v1.md#decision-reviewed-form-constraints) | The derivation of the simultaneous estimate (6) from the two residuals on the entire low spectral space. |
| dependency | [C12](Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Specialization outside countably many parameters for a polynomial with an invertible value. |
| support | [L25](../ledger/Yin_L_A0025_v1.md#a-two-dimensional-kernel-model) | Earlier model with three prescribed relative laws. |

### Decision reviewed-finite-cyclic-laws

| Field | Value |
| --- | --- |
| date | 2026-12-26T11:12 |
| status | proved |
| reason | I accept both finite-list models and the bounds with constants depending only on the two real vectors. The orthogonality occurs after the coordinate change in C1935. Neither trace is the regular trace of the generated free group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every strict crossing of the indicated real coefficients and every finite word list, the positive kernel and injective alternatives and the uniform lower bounds in terms of word length. |
| argument | [Argument](#argument) | Two-dimensional family, quantitative arc and perturbation, correction of all powers by the labeled cycles, injectivity, lower bounds and failure of the canonical trace. |
| dependency | [C1935](Yin_C_A1935_v1.md#decision-reviewed-form-constraints) | The derivation of the simultaneous estimate (6) from the two residuals on the entire low spectral space. |
| dependency | [C12](Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Specialization outside countably many parameters for a polynomial with an invertible value. |
| support | [L25](../ledger/Yin_L_A0025_v1.md#a-two-dimensional-kernel-model) | Earlier model with three prescribed relative laws. |
| review | [R1911](../audits/reviews/Yin_R_A1911_v1.md#finding) | Independent verification of the quantitative density bounds, all cyclic corrections, both low spectral alternatives and the trace distinction. |
