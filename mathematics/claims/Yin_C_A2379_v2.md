---
author: Yin
---

# Which matrix probes give the same associative product?

On 29 December 2026 UTC I investigated the gap between the envelope and saturation conditions of [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) on [S116](../strategies/Yin_S_A0116.md#route).
A family giving the right squares cannot omit even a single two-dimensional completely positive compression.
Above dimension two, generation of the full family from smaller maps has a different obstruction, given by the dimensions of irreducible representations.

## Statement

### A whole interval of families

Use the nonempty compact convex spaces \(K\) of [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) and put \(V=\operatorname{Aff}(K)\) with complex values and pointwise conjugation.
Throughout, \(n\ge2\) is fixed.
An \(n\)-dimensional probe is a unital complex-linear map \(\Phi:V\to M_n(\mathbb C)\) positive on pointwise nonnegative functions.
Equivalently it is the pullback of a continuous affine map \(S(M_n(\mathbb C))\to K\).
Require the following closure rules for a family \(\mathcal F\) of such probes.

* It is pointwise closed and contains the maps \(f\mapsto f(x)I_n\) for \(x\in K\).
* It is closed under finite matrix convex combinations \(\sum W_j^*\Phi_j(\cdot)W_j\) with \(W_j\in M_n(\mathbb C)\) and \(\sum W_j^*W_j=I_n\).

Consider the following two further requirements.

1. For each \(a\in V\) there is a least continuous real affine \(Q(a)\) in pointwise order satisfying \(\Phi(Q(a))\ge\Phi(a)^*\Phi(a)\) for every \(\Phi\in\mathcal F\).
2. The operation \(a\star b=\tfrac14\sum_{j=0}^3\mathrm i^j Q(b+\mathrm i^j a^*)\) is associative.

Whenever both requirements hold, the product is automatically complex-bilinear and gives a unital \(C^*\)-algebra \(A\) on \(V\) with state space \(K\) and norm \(\max_{\Phi\in\mathcal F}\|\Phi(\cdot)\|\).
In this identification
\[
           \mathcal H_{n,2}(A)\ \subseteq\ \mathcal F\
                   \subseteq\ \mathcal S_n(A).
 \tag{1}
\]
The following notation specifies the endpoints and intermediate families.

* Write \(\mathcal U_k(A)\) for the unital completely positive maps into \(M_k(\mathbb C)\).
  For \(1\le k\le n\), let \(\mathcal H_{n,k}(A)\) be the pointwise closure of the finite sums
  \[
                 \sum_j W_j^*\Psi_j(\cdot)W_j,\qquad
       \Psi_j\in\mathcal U_k(A),\quad W_j:\mathbb C^n\to\mathbb C^k,
               \qquad \sum_j W_j^*W_j=I_n .
   \tag{2}
  \]
* Write \(\mathcal S_n(A)\) for the unital complex-linear maps into \(M_n(\mathbb C)\) satisfying the operator Schwarz inequality
  \[
                       \Phi(a^*a)\ge\Phi(a)^*\Phi(a)
                             \qquad(a\in A).
   \tag{3}
  \]

Conversely take any nonzero unital complex \(C^*\)-algebra \(A\), identify \(A\) with the affine functions on its state space by evaluation and take **any** family satisfying the closure rules and (1).
The two requirements then hold with \(Q(a)=a^*a\), the original norm and the original product.
Both endpoints are allowed.
At \(n=2\) the least family is precisely the standard Bloch family.
The interval consists of a single family exactly in the commutative case.
Otherwise there is a strictly increasing chain of families indexed by \([0,1]\) from the least to the greatest.

### The standard family and the arrows

For every \(1\le k\le n\),
\[
 \mathcal H_{n,k}(A)=\mathcal U_n(A)
     \quad\Longleftrightarrow\quad
      k=n\ \text{or every irreducible representation of } A
                                  \text{ has dimension at most }k .
 \tag{4}
\]
Thus generating higher levels by matrix combinations alone can require arbitrarily large starting sizes even though two levels suffice to reconstruct the algebra.

For unital complex-linear maps \(h:A\to B\) of the underlying spaces, one has
\[
 \begin{split}
       \mathcal H_{n,k}(B)\circ h\subseteq\mathcal H_{n,k}(A)
           &\quad\Longleftrightarrow\quad h\text{ is } k\text{-positive},\\
       \mathcal S_n(B)\circ h\subseteq\mathcal S_n(A)
           &\quad\Longleftrightarrow\quad h(a^*a)\ge h(a)^*h(a)
                                                  \quad(a\in A).
 \end{split}
 \tag{5}
\]
In each case these probes recover the corresponding contravariant arrows on state spaces.
For any two families as in (1), among all continuous affine state maps, preservation of \(Q\) under pullback characterizes the duals of unital \(*\)-homomorphisms.
For the same rule on both sides of (5), using either the same \(n,k\) or the same Schwarz level, such homomorphisms also preserve the chosen probes.
For arbitrary families in (1) even an automorphism can fail the probe inclusion.
More precisely a unital \(*\)-homomorphism \(h:A\to B\) has \(\mathcal F_B\circ h\subseteq\mathcal F_A\) for **every** independent choice in (1) on its two sides exactly when \(h(A)\) is commutative.

## Argument

### Passing to two dimensions

A positive unital functional on \(V\) is evaluation on \(K\).
Otherwise separation from the compact convex image of \(K\) in the pointwise dual would give a real affine function on which the functional is outside its range.
Thus a probe induces the continuous affine map indicated in the statement by composition with states.
In reverse, each continuous affine function on \(S(M_n(\mathbb C))\) comes from a unique matrix, by C1281 v2, Theorem 1.
This identification gives the pullback and identifies pointwise convergence, since finitely many states suffice to read all matrix entries.
The probe family is compact by closedness in a product of compact balls, using \(\|\Phi(a)\|\le2\|a\|_\infty\) from real and imaginary parts.

For \(j\le n\), let \(\mathcal F_{[j]}\) be the compressions by isometries \(\mathbb C^j\to\mathbb C^n\).
This is compact and satisfies the closure rules at size \(j\).
Indeed combine the isometries with the coefficients of a proposed combination, extend the resulting maps to \(\mathbb C^n\) by zero on the last \(n-j\) inputs and use a constant probe with the projection onto that complement.
The combination is in \(\mathcal F\) and its first corner is the proposed one.
Conversely all finite sums as in (2) with members of \(\mathcal F_{[j]}\) and \(k=j\) belong to \(\mathcal F\), by composing each coefficient with the chosen isometry.

The same majorants work for \(\mathcal F\) and \(\mathcal F_{[2]}\).
Compression can only decrease the square in the inequality.
For the reverse use a two-dimensional space containing \(v,\Phi(a)v\) for any unit vector \(v\).
The same test gives equality of the probe norms.
Hence [C2374](Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) applies, including its formula for a maximum at every first state.
The product is complex-bilinear and (17)–(18) of C1281 v2 hold.

### Why associativity suffices for the algebra

Assume associativity and write products by juxtaposition.
For \(x\in K\) use the positive semidefinite form \(x(a^*b)\).
Given any \(a\), the functional \(y(b)=x(a^*ba)\) is positive on squares and continuous by continuity of multiplication.
For selfadjoint \(b\), repeated scalar Cauchy–Schwarz gives
\[
          |y(b)|^{2^m}
              \le y(1)^{2^m-1} y(b^{2^m})
              \le y(1)^{2^m-1}\|y\|\|b\|_{\mathcal F}^{2^m}.
\]
The last step uses only the norm identity for squares, before any submultiplicativity assertion.
If \(y(1)=0\) the first inequality suffices.
Otherwise take roots and pass to the limit.
Applying \(|y(b)|\le y(1)\|b\|_{\mathcal F}\) to \(b=c^*c\) shows
\[
              x((ca)^*ca)\le x(a^*a)\|c\|_{\mathcal F}^2 .
\]
Taking the supremum over \(x\) proves submultiplicativity.
Completeness follows from (14) of C1281 v2, giving the \(C^*\)-algebra.
Evaluations are states.
Every real \(0\le f\le1\) pointwise has \(\|1-f\|_{\mathcal F}\le1\), hence is positive in the algebra.
Thus the state space is exactly \(K\) by the separation argument above.
The upper inclusion of (1) follows immediately.

### Contact at a swap

Let \(\pi:A\to\mathcal B(H)\) be a unital irreducible representation with orthonormal \(v,w\).
We prove that compression to \(v,w\) belongs to \(\mathcal F_{[2]}\).

We first give the needed approximation argument, a special case of [Kaplansky density](../audits/literature/AP18/Yin_U001.md#ap18-u001) following irreducibility.
The commutant of \(\pi(A)\) consists of scalars, since a nonscalar selfadjoint element there would have a nontrivial spectral subspace invariant under \(\pi(A)\).
Equivalently one can take the closed range span of a continuous function supported near one spectral value and vanishing near another.
For any finite list of vectors \(\xi_i\) the closure of the tuples \((\pi(a)\xi_i)_i\) is reducing for the diagonal action.
Its orthogonal projection has scalar blocks by the commutant assertion.
Hence every diagonal action of a bounded \(D\) on \(H\) preserves the closure and \((D\xi_i)_i\) lies there.
This proves simultaneous approximation on finitely many vectors.

For \(D=D^*\) we can approximate using selfadjoint inputs.
Indeed approximate \(D\) first in the weak operator topology and symmetrize.
On a fixed tuple of vectors the weak and norm closures of the real convex set of images agree by Hahn–Banach.
In particular approximate the swap of \(v,w\) on their span, extended by zero, by selfadjoint inputs \(d_j\) on these two vectors.
Set \(h_j=2d_j(1+d_j^2)^{-1}\).
These are selfadjoint contractions, and the approximation persists since
\[
           |2t/(1+t^2)\mp1|=\frac{|t\mp1|^2}{1+t^2}\le 2 |t\mp1|\qquad(t\in\mathbb R)
\]
on applying functional calculus at the eigenvectors \(v\pm w\).
Thus \(\pi(h_j)v\to w\), \(\pi(h_j)w\to v\).

Put \(x(a)=\langle v,\pi(a)v\rangle\).
Choose \(\Phi_j\in\mathcal F_{[2]}\) at \(x\) attaining the first-column maximum on \(h_j\).
Choose the phase of the second vector so the lower left entry on \(h_j\) is nonnegative.
We have
\[
      \Phi_j(h_j)_{11}=x(h_j)\to0,\qquad
      \|\Phi_j(h_j)e_1\|^2=x(h_j^2)\to1 .
\]
As each matrix is a selfadjoint contraction, its off-diagonal entries tend to one and its second diagonal entry tends to zero.
Thus \(\Phi_j(h_j)\) tends to the swap matrix \(J\).

For
\[
     D_j(b,c)=\Phi_j(b^*c)-\Phi_j(b)^*\Phi_j(c)
\]
we have \(0\le D_j(h_j,h_j)\le I_2-\Phi_j(h_j)^2\to0\).
For each fixed vector \(z\), the scalar form \(z^*D_j(\cdot,\cdot)z\) is positive semidefinite by (3), so by Cauchy–Schwarz \(z^*D_j(h_j,b)z\to0\) for each fixed \(b\), since \(D_j(b,b)\le\|b\|^2 I_2\).
Polarizing in \(z\) gives \(D_j(h_j,b)\to0\) in matrix norm, and likewise for the adjoint expression.
Only positivity on the diagonal of the form was used here.

Pass to any convergent subnet with limit \(\Phi\).
Then
\[
       \Phi_j(bh_j)\to\Phi(b)J,\qquad
       \Phi_j(h_j b)\to J\Phi(b).
\]
The first diagonal entry in these two limits gives respectively
\[
      \Phi(b)_{12}=\langle v,\pi(b)w\rangle,\qquad
      \Phi(b)_{21}=\langle w,\pi(b)v\rangle .
\]
To read the last entry, use \(D_j(h_j,bh_j)\to0\) by the same uniform bound \(\|bh_j\|\le\|b\|\).
Then \(\Phi_j(h_jbh_j)\to J\Phi(b)J\), giving \(\Phi(b)_{22}=\langle w,\pi(b)w\rangle\).
The required compression therefore belongs to \(\mathcal F_{[2]}\).

### From irreducible compressions to all maps

We give details for arbitrary size \(m\).
A map \(\Psi\in\mathcal U_m(A)\) gives a state
\[
        \omega([a_{ij}])=\frac1m\sum_{i,j=1}^m
                                      \langle e_i,\Psi(a_{ij}) e_j\rangle
               \quad\text{on }M_m(A).
 \tag{6}
\]
It is positive by complete positivity, and is the normalized trace on scalar matrices.
Compare [Paulsen, pp. 73–75](../audits/literature/Pau02/readme.md#yin), including the matrix-target test of Theorem 6.1.
In the reverse direction read \(m\omega(E_{ij}\otimes a)\) as the \(ij\) entry of a map.
For any state \(\omega\) use the cyclic representation with cyclic unit vector \(\xi\).
The matrix units identify this representation with the amplification of a unital representation \(\pi\) of \(A\) on the first corner.
Indeed the units \(E_{i1}\) identify that corner with each diagonal corner and the diagonal action of \(A\) respects those identifications.
Writing \(\xi=(\xi_i)_i\), the map has the form
\[
             a\longmapsto T^*\pi(a)T,\qquad
             T e_i=\sqrt m\,\xi_i .
 \tag{7}
\]
Thus it is completely positive, and is unital exactly for the prescribed scalar marginal.
This also gives the pointwise topology on maps from the weak star topology on such states.

Recall why the pure states, meaning extreme states, are exactly those with irreducible cyclic representations.
Compare the scalar case of [Arveson, Theorem 1.4.2 and Corollary 1.4.3](../literature/pdf/Arv69.pdf#page=19), printed pp. 159–161.
A nontrivial reducing projection \(P\) gives a positive functional dominated by the state via \(\langle\xi,P\pi_0(\cdot)\xi\rangle\), where \(\pi_0\) denotes the cyclic representation.
It cannot be proportional to the state, since testing products would give \(P\) scalar on a dense cyclic subspace.
Conversely a positive functional dominated by the state gives on the dense cyclic subspace a form
\[
     (\pi_0(b)\xi,\pi_0(c)\xi)\longmapsto \eta(b^*c),
\]
where \(\eta\) is that functional.
The form is positive and bounded above by the Hilbert space form, hence is represented by a positive contraction, which commutes with the action by the product formula.
In an irreducible representation it is scalar.
This is exactly extremality after normalizing a nonzero summand and its nonzero complement.
For \(M_m(A)\) the commutant is the diagonal amplification of the original commutant, by the matrix units, so purity here corresponds to irreducibility of \(\pi\) in (7).

Approximate (6) by finite convex combinations of pure states using Krein–Milman.
Each summand in the associated maps is a positive multiple of (7) for an irreducible \(\pi\).
Writing \(T\) in an orthonormal basis of its range expresses it through compression of \(\pi\) to \(r=\operatorname{rank}T\) vectors.
If \(r\le k\), this compression can be padded to size \(k\) by a constant state on the remaining coordinates with zero rows added to the coefficient map.
Thus when all summands have \(r\le k\), the maps are sums as in (2) except for the normalization.
The matrices \(P=\sum W_j^*W_j\) tend to \(I_m\), since the maps converge to \(\Psi\) on the unit.
Eventually \(P\) is invertible, and replacing \(W_j\) by \(W_jP^{-1/2}\) normalizes the sums without changing the limit.

Apply this with \(m=k=2\).
Every compression used is either the one just proved to lie in \(\mathcal F_{[2]}\) or a state padded by a constant, also available by taking diagonal matrix combinations of constants.
By closure we get \(\mathcal U_2(A)\subseteq\mathcal F_{[2]}\).
The lifting observation proves the lower inclusion of (1).

### Sufficiency and the generation threshold

In the converse direction \(\mathcal S_n(A)\) consists of probes, since (3) implies positivity and hence preservation of adjoints.
It is closed under the required combinations, as compressing a direct sum of operators by an isometry decreases their square in the Schwarz inequality.
Also \(\mathcal U_n(A)\subseteq\mathcal S_n(A)\) by dilation, and \(\mathcal H_{n,k}(A)\subseteq\mathcal U_n(A)\) has the closure properties by composition of coefficients.
Every element of \(\mathcal U_k(A)\) is a corner of a member of \(\mathcal H_{n,k}(A)\), by padding with a state on the complement, one extra dimension at a time.
Consequently (1) makes \(a^*a\) an admissible majorant while every majorant must already pass all standard two-dimensional tests.
By Theorem 1 of C1281 v2 these force it to be at least \(a^*a\).
The norm follows by the same inclusions and (3), and polarization gives the product.

For (4), equality for \(k=n\) follows directly.
If every irreducible representation has dimension at most \(k\), take \(m=n\) in (6)–(7) to get the inclusion of \(\mathcal U_n(A)\) in \(\mathcal H_{n,k}(A)\).
Conversely let \(k<n\) and choose an irreducible \(\pi\) with \(m=k+1\) orthonormal vectors.
Compression to these vectors gives a unital completely positive map \(\Psi\) whose state (6) is pure, since the nonzero vector in the amplified irreducible representation is cyclic.
If (4) has equality on the left, pad \(\Psi\) by a constant to size \(n\), approximate by (2) and compress back.
Then \(\Psi\in\mathcal H_{m,k}(A)\).
In (6) a nonzero summand \(W_j^*\Psi_j(\cdot)W_j\) gives a positive functional of mass \(\operatorname{Tr}(W_j^*W_j)/m\).
After normalization its scalar marginal has rank at most \(k\), being represented by a multiple of the transpose of \(W_j^*W_j\).
Hence our pure state is in the closed convex hull of the compact set of states with scalar marginal of rank at most \(k\).
Compactness follows since this rank bound is closed in finite dimensions.
By Milman's converse the pure state must belong to this set, contradicting its scalar marginal \(I_m/m\).
This proves (4).

### When the endpoints differ

If \(A\) is commutative, each irreducible representation is one-dimensional and every positive map to \(M_n\) is completely positive.
For the latter assertion, as in [Paulsen, Theorem 3.11](../audits/literature/Pau02/readme.md#yin), identify \(A\) with \(C(X)\) and approximate a positive matrix of functions uniformly by finite sums of its point values multiplied by nonnegative functions in a partition of unity.
The image of each summand is positive as a tensor product.
By (4) and (1) the two endpoints agree.

Otherwise some irreducible representation has dimension at least two.
Indeed pure states separate positive elements from zero by Krein–Milman and the state norm formula, so one-dimensionality of all such representations would annihilate every commutator and its square modulus in a faithful sum.
Compress an irreducible representation to \(v,w\) as above, writing \(\Phi\) for the compression.
Compose with
\[
           R(B)=\tfrac14\operatorname{Tr}_2(B)I_2+\tfrac12 B^{\mathsf T},
\]
using the unnormalized trace as in Proposition 3 part 2(c) of C1281 v2.
This belongs to \(\mathcal S_2(A)\) by (3) for each map and positivity.
By simultaneous approximation choose two inputs \(a_1,a_2\) whose actions on \(v,w\) approximate \(E_{11},E_{12}\) on their span, with errors arbitrarily small in \(H\).
Then \((R\Phi(a_i^*a_j))_{ij}\) approaches \((R(E_{ij}))_{ij}\).
The latter is \(I_4/4\) plus one half the flip, with eigenvalue \(-1/4\) on the antisymmetric line.
Thus \(R\Phi\) is not completely positive.
Pad it by a constant state to obtain such an element of \(\mathcal S_n(A)\).
For \(0\le t\le1\) the compact families
\[
               (1-t)\mathcal H_{n,2}(A)+t\mathcal S_n(A)
\]
have the required closure properties by linearity of the combinations.
They are nested by convexity and the endpoint inclusion.
They are distinct because a continuous real linear functional strictly separating the extra map from the smaller compact convex set has a strictly increasing maximum on them.

### Testing arrows

If \(h\) is \(k\)-positive, then \(\Psi h\) is \(k\)-positive for \(\Psi\in\mathcal U_k(B)\), hence completely positive by the matrix-target test in [C2357](Yin_C_A2357_v1.md#two-levels-and-the-two-categories-of-arrows).
Thus (2) and passage to the closure give the first inclusion in (5).
Conversely, using padded maps and compressing gives \(\Psi h\in\mathcal U_k(A)\) for every such \(\Psi\).
To test a positive matrix in \(M_k(A)\) after \(h\), use a faithful representation of \(B\) and a tuple of \(k\) vectors.
Compress the representation to their span and pad by a constant state to size \(k\).
This gives exactly a map \(\Psi\) testing the desired quadratic form, so \(h\) is \(k\)-positive.

Composition preserves (3) by positivity.
Conversely, at each \(a\in A\) and unit vector \(\xi\) in a faithful representation \(\pi\) of \(B\), compress to the span of \(\xi,\pi(h(a))\xi\) and pad to size \(n\).
This is a unital completely positive probe.
The second inclusion in (5) tests (3) on \(\xi\) with the full norm of \(\pi(h(a))\xi\), which proves the converse.
In both cases positive unital maps act by precomposition on states.
The converse follows by pulling back all continuous affine functions and using Theorem 1 of C1281 v2 to realize the resulting map on the algebras.
For the families in (1), preserving \(Q\) is equivalent by polarization to preserving products, since positive maps respect the involution.

Every unital \(*\)-homomorphism is completely positive by applying it to matrix squares, and preserves squares.
This proves the assertion for the same rule in (5).

### Preserving arbitrary choices of probes

By (1) preservation for all choices is equivalent to
\(\mathcal S_n(B)\circ h\subseteq\mathcal H_{n,2}(A)\).
Let \(C=h(A)\), a closed unital \(C^*\)-subalgebra by the closed range theorem.
If \(C\) is commutative then the restriction to \(C\) of each member of \(\mathcal S_n(B)\) belongs to \(\mathcal H_{n,2}(C)\) by the equality of endpoints.
Precomposition with \(A\to C\) gives the required inclusion by (5).

If \(C\) is noncommutative, take the compression \(\Phi:C\to M_2(\mathbb C)\) above for which \(R\Phi\) fails the Gram test on two elements.
The state (6) for \(\Phi\) extends from \(M_2(C)\) to \(M_2(B)\) by state extension, preserving the prescribed scalar marginal.
Hence \(\Phi\) extends to a unital completely positive \(\widetilde\Phi\) on \(B\).
Then \(R\widetilde\Phi\), padded to size \(n\), belongs to \(\mathcal S_n(B)\).
Its composite with \(h\) fails the same Gram test by lifting the two elements to \(A\) and compressing to the first two coordinates.
It cannot belong to \(\mathcal H_{n,2}(A)\).

Even one fixed family can exclude an automorphism.
On \(A=M_2(\mathbb C)\oplus M_2(\mathbb C)\) at \(n=2\), use the members of \(\mathcal S_2(A)\) whose restriction to the first summand is completely positive.
This condition is closed and stable under matrix combinations and allows all unital completely positive probes.
Thus (1) holds and the product is the usual one.
The probe \((a,b)\mapsto R(b)\) qualifies since its first restriction vanishes.
The summand interchange preserves all squares but precomposition gives the excluded \((a,b)\mapsto R(a)\).
The example and the correction of the scalar bound at the swap are due to the independent reviewer of the first version.

### Comparison with fixed-level operator systems

The matrix combinations in (2) are related to the dual cones for the super \(k\)-minimal construction of [Xhabli](../audits/literature/Xha11/readme.md), in particular Definition 5.5.
Here the normalization is imposed after approximation.
For the dimension criterion compare [Kiri](../audits/literature/Kir23/readme.md), Propositions 3.1 and 3.4 on matrix extreme points and generation from one level.
The proof of (4) above uses pure states on ordinary matrix algebras over \(A\), testing a single larger size.

There is a convention to check on [p. 9 of Kiri's arXiv v1](../literature/pdf/Kir23--arxiv-v1.pdf#page=9).
Immediately before Proposition 3.1 the index \(N\) is the **least** upper bound, whereas the abstract uses an upper bound.
The condition on the right in that proposition, absence of matrix extreme points above \(N\), is monotone in \(N\) and cannot alone assert minimality.
For example \(A=\mathbb C\) has only \(\lambda\mapsto\lambda I_j\) at size \(j\), a proper matrix convex combination of size-one maps for \(j>1\) by using the coordinate rows.
It has no matrix extreme points above two, yet its least bound is one.
We use only upper bounds in (4), in agreement with the dimension estimate in the proof of that proposition.

## Current assessment

[Selected decision](#decision-reviewed-associative-families)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:24 |
| status | open |
| reason | This version distinguishes the rules in (5) from arbitrary choices, tests preservation for all choices and corrects the scalar estimate. The full revised proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All associative families, exact threshold for generating the standard family, arrows, and commutative range for universal probe preservation. |
| argument | [Argument](#argument) | Compressions, contact at swaps, pure states, marginal ranks, extending a witness, the summand interchange and comparison with the super minimal and subhomogeneous constructions. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Theorems 1 and 2, Proposition 2 and Proposition 3 part 2(c). |
| dependency | [C2374](Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Existence of contact at every first state and continuous bilinearity. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital matrix probes and the equivalence of complete positivity and positivity at the target size. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach, Krein–Milman and its converse, Gelfand representation, basic positive calculus, states, state extension, closed range, GNS and faithful representations. |
| support | [AP18](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Kaplansky density for comparison with the swap approximation, proved here. |
| support | [Xha11](../audits/literature/Xha11/readme.md#yin) | Fixed-level operator systems and dual cones for comparison. |
| support | [Kir23](../audits/literature/Kir23/readme.md#yin) | Dimension bounds and generation, including the distinction between an upper bound and the least bound on p. 9 of arXiv v1. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products and finite partitions of unity on compact Hausdorff spaces. |
| support | [Pau02](../audits/literature/Pau02/readme.md#yin) | Theorems 3.11 and 6.1 and the functional normalization on pp. 73–75. |
| support | [Arv69](../literature/pdf/Arv69.pdf#page=19) | Scalar case of Theorem 1.4.2 and Corollary 1.4.3 on domination and purity, proved directly here. |

### Decision reviewed-associative-families

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:33 |
| status | proved |
| reason | I accept the interval and the size and map tests. For arbitrary independently chosen families the exact universal preservation criterion for a homomorphism is commutative range. This resolves the arrow problem in v1 while retaining the counterexample to its unrestricted assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All associative families, exact threshold for generating the standard family, arrows, and commutative range for universal probe preservation. |
| argument | [Argument](#argument) | Compressions, contact at swaps, pure states, marginal ranks, extending a witness, the summand interchange and comparison with the super minimal and subhomogeneous constructions. |
| dependency | [C1281 v2](Yin_C_A1281_v2.md#decision-reviewed-bloch-ball-noncommutative-gelfand) | Theorems 1 and 2, Proposition 2 and Proposition 3 part 2(c). |
| dependency | [C2374](Yin_C_A2374_v1.md#decision-reviewed-automatic-bilinearity) | Existence of contact at every first state and continuous bilinearity. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital matrix probes and the equivalence of complete positivity and positivity at the target size. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Hahn–Banach, Krein–Milman and its converse, Gelfand representation, basic positive calculus, states, state extension, closed range, GNS and faithful representations. |
| support | [AP18](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Kaplansky density for comparison with the swap approximation, proved here. |
| support | [Xha11](../audits/literature/Xha11/readme.md#yin) | Fixed-level operator systems and dual cones for comparison. |
| support | [Kir23](../audits/literature/Kir23/readme.md#yin) | Dimension bounds and generation, including the distinction between an upper bound and the least bound on p. 9 of arXiv v1. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products and finite partitions of unity on compact Hausdorff spaces. |
| support | [Pau02](../audits/literature/Pau02/readme.md#yin) | Theorems 3.11 and 6.1 and the functional normalization on pp. 73–75. |
| support | [Arv69](../literature/pdf/Arv69.pdf#page=19) | Scalar case of Theorem 1.4.2 and Corollary 1.4.3 on domination and purity, proved directly here. |
| support | [R2348](../audits/reviews/Yin_R_A2348_v1.md#finding) | Source of the corrected estimate and summand interchange in the [original family](Yin_C_A2379_v1.md#statement). |
| review | [R2350](../audits/reviews/Yin_R_A2350_v1.md#finding) | Entire revised proof, including the corrected approximation, generation bound, comparison sources, summand interchange and commutative range criterion. |
