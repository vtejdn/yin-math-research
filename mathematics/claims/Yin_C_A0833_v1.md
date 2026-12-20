---
author: Yin
---

# Uniform finite tests and a fractional extreme rank on a free pair

For the separation question of [A0009](../tasks/Yin_T_A0009_v1.md#completion-criteria) compare traces on one fixed group algebra.
We require exact ranks on a whole space of matrices with arbitrary complex coefficients, not only agreement on a chosen list.
The two generating unitaries individually have their full regular laws.
There is even exact agreement on an increasing number of alternations between their von Neumann algebras.

## Statement

Let \(\lambda\) be the free pair \(u,v\) in \(\mathcal N(F_2)\) with group trace \(\tau\).
Use the operator norm, and use the sum of the given trace on matrix diagonals for all ranks.
**Definition of the complexity bound.**
A group-ring matrix of complexity at most \(k\) has at most \(k\) rows and columns and entries supported on words of length at most \(k\) in the generators and their inverses.
The coefficients are arbitrary complex numbers.

For positive integers \(k\) and \(q\ge2\) there is a unital injective \(*\)-homomorphism
\[
  \phi:\mathbb C F_2\longrightarrow\mathcal N(F_2),
  \qquad u\longmapsto U,\quad v\longmapsto v
\]
with all the following properties simultaneously.

1. \(\|U-u\|\le 2\pi/q\).
   The map intertwines simultaneous inversion of the marked generators, and \(U,v\) are Haar.
   Every nonidentity group word has atomless spectral measure.
2. All matrices of complexity at most \(k\) have exactly their regular ranks.
   Every nonidentity word of length at most \(k\) is Haar.
3. Every alternating product of fewer than \(2q\) centered elements of \(W^*(U)\) and \(W^*(v)\) has trace zero.
   This fails at \(2q\) factors.
4. The rank on \(\mathbb C F_2\) induced by \(\tau\circ\phi\) is extreme among **all** normalized Sylvester matrix ranks.
   The rational closure in \(L^0(\mathcal N(F_2))\) is a matrix ring of size \(4q\) over a division ring.
   There is a square group-ring matrix of regular nullity zero whose new nullity is \(1/4\).

More precisely fix \(0<a<1\), put \(f(z)=z(z+a)/(1+a z)\) and \(W=f(v)^N\).
For every sufficiently large \(N\) depending on \(k\) but independent of \(q\), one can arrange
\[
 \tau((U W^*)^q)=c_q=\frac{1+3(-1/3)^q}{4},\qquad
 \tau((U v^{-N})^q)=a^{Nq}c_q,\qquad
 \tau(\pi_{\ker((U W^*)^q-I)})=\tfrac14.                              \tag{1}
\]
The corresponding kernel for \(u\) is zero.
Thus the rank loss can be kept fixed as both \(k\) and \(q\) tend to infinity.

There is also a uniform positive statement used in the proof.
For tuples of unitaries whose joint \(*\)-moments tend to the law of a free Haar tuple of fixed length, the ranks tend to the regular ranks uniformly over all matrices of each fixed complexity, without bounding their complex coefficients.
If the ranks of the approximants lie in a fixed discrete subgroup of \(\mathbb R\), there is eventual simultaneous equality at each fixed complexity.

## Argument

### Free ranks and substitutions

We specify the accepted free-field inputs.
For a free Haar tuple the analytic ranks of polynomial matrices in the positive generators are their free-field ranks and their inner ranks over the free polynomial algebra.
The division closure is the free field.
Use [MSY23, Proposition 6.3](../audits/literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) with the terminal deletion sign corrected there, [Theorem 3.1](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences).
The tuple is the positive free group basis in each application, including the later auxiliary free groups.
Rectangular matrices can be padded by zeros.
The inner-rank factorization bounds the normalized rank from above after every substitution into a finite tracial algebra.

The same upper bound holds for rational expressions whenever both the free and the substituted evaluations use invertible pivots.
In fact represent the matrix as \(A-BD^{-1}C\) with polynomial blocks and an invertible polynomial pivot at both evaluations.
For a polynomial use no auxiliary variables.
For a sum take separate auxiliary systems and add the outputs.
For a product cascade the systems, feeding the output of the second into the first.
For an inverse declare the former output to be the new input and solve the bordered system, whose two-sided invertibility follows by the Schur formula.
Thus the evaluated rank is the rank of the polynomial border minus the size of the pivot, giving the assertion.
This proof includes Laurent words and substitutions of free letters by other free letters that need not be distinct.
For complexity at most \(k\) the size of a common affine border is bounded solely in terms of \(k\) and the number of generators.
Use one chain per possible word, introducing an auxiliary variable for each successive left multiplication by a generator or its inverse.
For the inverse letter solve \(x_j y=z\) for the next variable \(y\).
The resulting pivot is triangular with invertible diagonal.

For a square affine pencil \(A_0+\sum_{j=1}^r A_j x_j\) of size \(b\), fullness is equivalent to
\[
 \dim\sum_{j=0}^r A_j L\ \ge\ \dim L
      \quad\text{for all subspaces } L\subseteq\mathbb C^b.              \tag{2}
\]
Use the homogeneous equivalence and finite substitutions in [GGOW20, Theorems 1.4 and 1.17](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions), at the external theorem depth retained there.
In detail, failure of (2) forces a rank loss at every evaluation by restricting to \(L\).
Conversely (2) gives an invertible matrix substitution for the homogeneous pencil including a variable at \(A_0\).
Perturb its zeroth variable to be invertible and multiply on the right by its inverse, making the constant slot the identity.
An inner-rank loss for the affine pencil would survive this substitution, a contradiction.

### Uniformity in the coefficients

For a fixed matrix size take all full square affine pencils.
After determinant-one changes on the left and right, passage to an orbit limit and common scalar normalization, each coefficient tuple has a representative in the compact set
\[
 \sum_j A_j A_j^*=\sum_j A_j^* A_j=I_b.                                \tag{3}
\]
Here the limit need not belong to the orbit.
To prove this, minimize the sum of squared Hilbert–Schmidt norms over the orbit closure.
The infimum is positive.
Otherwise take singular value decompositions of both changes along a sequence tending to zero and pass to limits of the two unitary bases adjacent to the coefficients.
In the limiting bases the pattern of entries nonzero in at least one coefficient has a perfect matching.
Indeed (2) on every coordinate subspace gives [Hall's inequalities](../literature/pdf/Hal35.pdf#page=2) for the indexed supports of the columns, so Theorem 1 there applies.
The product of the absolute values of one chosen nonzero entry per matching position stays bounded below before diagonal scaling.
The product of the row and column scaling factors on those positions is one.
This contradicts convergence to zero, since the outside unitaries do not change the norm.
A minimizer exists by compactness of bounded closed sets in finite dimension.
Vary it on either side by \(\exp(sZ)\) for traceless Hermitian \(Z\).
Both sums in (3) must be scalar, with the same positive trace.
Rescaling gives (3).
Conversely (3) implies (2), since \(\sum A_j\pi_L A_j^*\le I_b\) has trace \(\dim L\) and range in \(\sum A_j L\).

A fixed positive rank loss at a tracial tuple persists in the orbit limit.
Indeed rank is lower semicontinuous under convergence of moments on norm-bounded sets, by approximating the indicator of the positive spectrum of \(A^*A\) from below by continuous functions vanishing at zero.
Rank stays constant along the orbit, and nonzero scalar normalization leaves it unchanged.
If there were a uniformity failure for full pencils along tuples tending in moments to free Haar unitaries, normalize the failing coefficients as above and pass to a limit in (3).
Boundedness gives convergence of all the evaluated moments to those at this limiting coefficient tuple.
It is full by (2), contradicting persistence of a positive loss.
For a rectangular pencil of free rank \(b'\) take a square submatrix of size \(b'\) invertible over the free field, by division-ring elimination.
Its rank is a lower bound, and the free rank is an upper bound.
This proves uniform convergence also in the rectangular and nonfull cases, including zero.
The uniform affine borders above prove the assertion for bounded complexity.
Discreteness gives the last assertion of the positive statement whenever the common subgroup contains the ranks of the approximants, hence one.

### A four by four realization

Denote the scalar Fourier unitary of size \(d\) by \(J_d\).
In matrices of size four over an auxiliary free group von Neumann algebra let \(D\) be diagonal with four independent free Haar letters.
Let \(s_2,s_3,s_4\) be additional free Haar letters, independent in the free sense of the previous letters.
Put
\[
 r(z)=\frac{z-1/3}{1-z/3},\qquad
 h=D J_4\operatorname{diag}(1,r(s_2),r(s_3),r(s_4)) J_4^*D^* .
\]
Use the normalized trace on this auxiliary matrix algebra.
The scalar law \(\mu\) of \(h\) is \(1/4\) of a point mass at one and \(3/4\) of the image of Haar measure by \(r\).
Its positive moments are \(c_j=(1+3(-1/3)^j)/4\), by the constant term of \(r^j\).
In particular \(h\) is centered.
The expectation of \(h^j\) onto constant matrices is \(c_j I_4\) for positive \(j\), with the adjoint rule for negative \(j\).
Indeed the Fourier matrix equalizes the diagonals and the outside free diagonal kills the off-diagonal expectations.

Take \(V=t I_4\,B_4\), with \(t\) another free Haar letter and \(B_4\) a unitary product in further free letters, disjoint from all preceding ones.
We require that \(B_d\) specialize to \(I_d\) at identity letters and to every scalar unitary matrix of size \(d\) at scalar unitary substitutions.
For any \(d\) use the fixed order of two-row rotations that reduces a scalar unitary to a diagonal by eliminating its subdiagonal entries.
A two-coordinate operation can use diagonal phases and a real planar rotation, which is diagonalized by a fixed complex unitary, with two opposite phases.
Use independent letters for the phases in these fixed products, and inverse products to undo the reduction.
This gives the required product, allowing the diagonal phases at the end as well.
Every nonzero power of \(V\) has zero matrix expectation by the total exponent of \(t\).
It follows that \(h,V\) are scalar free.
Indeed alternating centered Laurent polynomials have entrywise centered matrices over disjoint free factors, so every entry of their product has expectation zero.
This also holds for their von Neumann algebras by separate normality and bounded approximation.

Consider \(U_0=h f(V)^N\).
The function \(f\) is unimodular on the circle, analytic on a neighborhood of the closed disc, and vanishes at zero.
Thus \(f(V)\) is Haar and \(f(V)^N\) has frequencies at least \(N\).
The moments of \(U_0,V\) agree with the regular ones on all words of length at most \(N\).
More strongly every nonidentity word of length at most \(N\) is Haar.
To see this take a cyclically reduced representative.
Pure powers of \(V\) are clear, and each nonzero power of \(U_0\) has zero trace by alternating centered factors.
In a cyclic mixed word insert \(h f(V)^N\) and its inverse.
Between consecutive \(h\)'s with opposite signs the intervening function is \(V^j\) for \(j\ne0\).
Between equal signs it is \(V^j f(V)^{\pm N}\) with \(|j|<N\), including \(j=0\) inside a power.
All these functions are centered.
The same is true on repeating the cyclic word any positive number of times, so freeness proves the assertion.

Every rank in this model lies in \(\tfrac14\mathbb Z\), since the entries are rational in the auxiliary free letters and each pivot is invertible there.
A matrix over the resulting division ring has its division-ring rank in the unnormalized auxiliary trace, by elimination.
The uniformity result therefore gives all required ranks in this model for all sufficiently large \(N\).
Take \(N\ge k\) from now on.

### Diffuse words of arbitrary length

We check the stronger assertion about all words in the four-dimensional model by specializing auxiliary letters.
Any assignment of the four diagonal phases to one, of \(s_2,s_3,s_4\) to phases and of \(V\) to an arbitrary constant unitary is allowed, since the denominators of \(r\) and \(f\) stay invertible.
Up to simultaneous unitary conjugation these give all pairs \((U',V')\) with \(U' f(V')^{-N}\) having eigenvalue one.
Here \(r\) maps the circle bijectively to itself.
For a nonidentity reduced group word \(w\) and \(|z|=1\) it suffices to find one such pair with \(w(U',V')-zI_4\) invertible.
The free upper bound applied to the rational expressions in the auxiliary letters then implies full rank in the tracial model.

If the exponent sums \((a_1,a_2)\) are not both zero use \(V'=s I_4,\ U'=f(s)^N I_4\).
The rational function \(f(s)^{N a_1}s^{a_2}\) is nonconstant, by the zero of \(f\) at \(-a\) when \(a_1\ne0\).
If both sums are zero and \(z\ne1\), use \(U'=V'=I_4\).
For \(z=1\) and zero sums choose a pair in \(SU(2)\) on which \(w\) is nonidentity.
Such a pair exists since \(SU(2)\) is Zariski dense in \(SL_2(\mathbb C)\) and the latter contains a free pair.
For completeness, near the identity the exponential of a real basis of the skew-Hermitian traceless matrices with complex coefficients gives local holomorphic coordinates on \(SL_2(\mathbb C)\).
Vanishing on the real slice implies local holomorphic vanishing and then vanishing on the connected group.
The matrices \(\left(\begin{smallmatrix}1&3\\0&1\end{smallmatrix}\right)\) and \(\left(\begin{smallmatrix}1&0\\3&1\end{smallmatrix}\right)\) freely generate by their action on the real projective line.
Every nonzero power of the first sends \(|x|\le1\) to \(|x|>1\), and every nonzero power of the second sends \(|x|\ge1\) to \(|x|<1\).
In particular a reduced alternating product starting at a point of absolute value one moves it.
A nonidentity element of \(SU(2)\) has no fixed unit vector.
Duplicate the chosen pair in two diagonal blocks, then multiply its first matrix by a phase making \(U' f(V')^{-N}\) have eigenvalue one.
The word evaluation is unchanged because the first exponent sum vanishes.
This proves diffuseness for every nonidentity word.

### Rotating the atom while retaining ranks

Set \(d=4q\) and let \(\zeta_j=\exp(2\pi i j/q)\), \(0\le j<q\).
Use \(d\) independent diagonal conjugating letters in \(D_d\) and set
\[
 h_q=D_d(J_q\otimes J_4)
 \operatorname{diag}_{j}\!\big(\zeta_j\operatorname{diag}(1,r(s_{j2}),r(s_{j3}),r(s_{j4}))\big)
 (J_q\otimes J_4)^*D_d^*,\qquad V_q=t I_d B_d .
\]
All indicated free letters and all letters of \(B_d\) are distinct.
The same matrix expectation calculation gives scalar freeness and the law
\(\mu_q=q^{-1}\sum_j(\zeta_j)_*\mu\) for \(h_q\), where the pushforward is by rotation.
Use \(U_q=h_q f(V_q)^N\).
The previous short-word calculation applies, and \(h_q^q\) has trace \(c_q\) and fixed-space trace \(1/4\).

Specialize \(D_d\) to \(q\) copies of \(D\), the triples \(s_{ji}\) to the same triple \(s_i\), and the first product in the following choice of \(B_d\) to the identity.
Take a universal unitary product of size \(d\) followed by \(I_q\otimes B_4\) in further disjoint letters, leaving \(B_4\) free in the specialization.
This still allows all scalar unitary substitutions, and in the comparison \(V_q\) becomes \(I_q\otimes V\).
Conjugating by \(J_q^*\otimes I_4\) now gives the direct sum of pairs \((\zeta_j U_0,V)\).
Rotation preserves word support, and twisting a free generator by a phase preserves the free Haar law.
Thus every matrix of complexity at most \(k\) has its regular rank in every summand, and every nonidentity word is diffuse there.
By the substitution bound on the auxiliary free letters the ranks before specialization are at least these ranks.
For matrices over the marked group algebra the opposite inequality follows by substitution from the regular free pair.
For \(w-z\) the rank after specialization is already one.
This proves both comparisons at the same \(N\) for every \(q\).

### The precise alternating length

The moments of \(h_q\) vanish for \(0<|j|<q\).
We prove the alternating assertion in the matrix model.
Use centered Laurent polynomials first.
For a product of odd length, cyclically combine the two factors from the same algebra at the ends, center their product and use induction on the shorter lengths.
For an even alternating product, by linearity and the Haar marginals it suffices to consider
\[
 U_q^{a_1}V_q^{b_1}\cdots U_q^{a_s}V_q^{b_s},\qquad
 1\le s<q,\quad a_i b_i\ne0 .
\]
As in the short-word calculation, internal separations inside each \(U_q\)-power are centered, and opposite signs across a junction give centered \(V_q^{b_i}\).
At equal-sign junctions split the intervening function of \(V_q\) into its mean and its centered part.
Taking a mean joins two runs of \(h_q\) of the same sign.
If some intervening factor remains, at most one resulting run can have length at least \(q\), since each such run consumes at least \(q-1\) of at most \(s\) junctions.
With all runs centered the trace vanishes by freeness.
If a single run needs centering, its scalar part leaves a linearly alternating product of centered elements starting and ending in the \(V_q\)-algebra, again of trace zero.
If no intervening factor remains there was no internal separation, and the total exponent is \(\pm s\), still centered.
Bounded approximation gives the assertion for the two von Neumann algebras.

At \(s=q\), the centered unitary factors \(U_q,f(V_q)^{-N}\) give the first nonzero trace in (1).
For \((U_q V_q^{-N})^q\) all \(q\) intervening functions are \(f(V_q)^N V_q^{-N}\) with mean \(a^N\).
If at least one centered part remains, there are at most \(q-1\) contractions and the same vanishing argument applies.
Taking every mean gives \(a^{Nq}c_q\).

### A small change in the original von Neumann algebra

In the original free group put \(h_*=u W^*\).
It is a free Haar partner of \(v\).
Here is a direct justification of the Haar absorption used in this assertion.
For a Haar \(u\) free from a unital tracial algebra \(\mathcal B\) and a unitary \(W\in\mathcal B\), expand cyclic words in \(u W^*\) and centered factors of \(\mathcal B\).
Between opposite signs of \(u\) the intervening factor is centered, being either the original factor or its unitary conjugate.
At equal signs any scalar contraction only combines nonzero powers of the same sign.
This leaves alternating centered factors or a single nonzero power of \(u\).
The odd-length case follows by endpoint reduction and powers alone by the same expansion.
This proves absorption, taking \(\mathcal B=W^*(v)\).

The measures \(\mu_q\) are invariant under conjugation and under rotation through \(2\pi/q\).
There is a Borel map \(g_q\) carrying Haar to \(\mu_q\), with
\[
  g_q(\bar z)=\overline{g_q(z)},\qquad |g_q(z)-z|\le 2\pi/q
\]
almost everywhere.
Indeed use the angular quantile map separately on the \(q\) equal sectors centered at the \(q\)-th roots of unity.
The edges have no target mass, and reflection preserves the quantile construction up to null sets.
Set \(U=g_q(h_*) W\).
The norm bound follows and \((U,v)\) has exactly the law of \((U_q,V_q)\).
Equality of marked laws identifies the generated von Neumann algebras by the tracial \(L^2\) correspondence on polynomials and therefore identifies ranks and rational closures.
Simultaneous inversion sends \(W\) to \(W^{-1}\) and \(h_*\) to \(W^{-1}h_*^{-1}W\).
The reflection property gives the same formula for \(g_q(h_*)\), hence sends \(U\) to \(U^{-1}\).

For injectivity, the algebraic Laurent algebra on \(h_q\) is faithful by infinite support.
It and the algebra generated by \(V_q,f(V_q)^{\pm N},V_q^{-1}\) generate their algebraic free product.
Indeed alternating centered tensors have the free product inner product by freeness and the faithful traces.
Replacing the first Laurent generator by its product with \(f(V_q)^N\) is an automorphism of this free product, with inverse given by the opposite multiplier.
Restriction to the two Laurent algebras gives the desired embedding.
Finally \((uW^*)^q-I\) has zero kernel since \(h_*\) is Haar.
The rational expression \((uW^*)^q-I\) has invertible denominators at both evaluations.
Its square Schur border therefore has exactly the nullities asserted in the statement.

### Matrix units and extremality

Work in the size \(d=4q\) model.
All rational calculations there take place in \(M_d(\mathbb D)\), with \(\mathbb D\) the auxiliary free group division closure.
Indeed an affiliated inverse of a square matrix over this ring must have full division-ring rank by elimination, so belongs to the same ring.
Write \(\mathcal R\) for the rational closure of the marked algebra there.
It contains \(h_q=U_q f(V_q)^{-N}\).
The right \(\mathbb D\)-space \(L=\ker(h_q-I_d)\) is a line, by the explicit diagonalization.
For \(X=h_q-I_d\) form a block column map
\[
  (z_i)_{i=0}^{d-1}\longmapsto
  \left((Xz_i)_{i=0}^{d-1},\ \sum_{i=0}^{d-1}V_q^i z_i\right)
\]
and write its matrix as \(M\).
It has full column rank.
Indeed specialize all auxiliary letters to phases with no continuous diagonal entry of \(h_q\) equal to one, and choose \(V_q\) to cycle an orthonormal basis starting with the unique fixed line.
This gives an injective map and the free substitution bound applies.

Thus the \(V_q^i L\) form a direct sum of dimension \(d\).
There are unique matrices \(Z_i\) solving \(XZ_i=0,\ \sum_i V_q^i Z_i=I_d\).
They belong to \(\mathcal R\) by applying \((M^*M)^{-1}M^*\) to the last block column of the identity.
Here the rational closure is closed under adjoints by the inverse rule and \(M^*M\) is invertible by full column rank.
The elements \(e_{ij}=V_q^i Z_j\) are matrix units with sum of diagonal elements \(I_d\).
Indeed \(Z_j\) sends \(V_q^l x\) for \(x\in L\) to \(\delta_{jl}x\).
Every nonzero element of \(e_{00}\mathcal R e_{00}\) is invertible on \(L\) over \(\mathbb D\).
Adding \(I_d-e_{00}\) gives a unit in the ambient matrix ring, so its inverse belongs to \(\mathcal R\).
Compression gives the corner inverse.
The matrix units therefore identify \(\mathcal R\) with a matrix ring of size \(d\) over a division ring.

We record why simplicity here gives extremality even with respect to ranks having no tracial realization.
For a tracial matrix rank \(\rho\) on a unital algebra, its rational closure is the universal localization at its full square matrices modulo the ideal of elements of extended rank zero.
Indeed the localization maps to the affiliated algebra, and the block presentations in [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) show that the image is closed under all further matrix inversions available there.
The trace rank is faithful on that image, and each extension of the rank to the localization has its value forced by the Schur formula.
If \(\rho\) is a proper convex combination of two normalized Sylvester ranks, both are full on the same inverted matrices.
They extend by [Schofield's theorem in the form used in C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
Their combination is the indicated extension by uniqueness, so both vanish on its rank-zero ideal and descend to the rational closure.
Every simple Artinian ring has just one normalized Sylvester rank.
The equivalent primitive diagonal idempotents have equal ranks summing to one by orthogonal additivity, and ordinary division-ring elimination then determines every matrix rank.
For orthogonal idempotents \(e,f\), the maps given by the column and row with entries \(e,f\) factor each of \(e+f\) and \(\operatorname{diag}(e,f)\) through the other.
This proves the additivity used here.
Thus the two ranks agree already on the original algebra, proving extremality.

## Current assessment

[Selected decision](#decision-reviewed-free-pair)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:28 |
| status | open |
| reason | The simultaneous rank tests, uniformity in the coefficient families, fixed loss, exact alternating length and extremality await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The positive uniformity result and the joint negative example for all complexity and alternation bounds. |
| argument | [Argument](#argument) | Balancing, free substitutions, two matrix realizations, the alternating moment calculation, norm transport and matrix units. |
| dependency | [MSY23 on free Haar letters](../audits/literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) | The corrected dual, Corollary 6.4 and [Theorem 5.6](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) for free-field ranks of all auxiliary group bases. |
| dependency | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | The full homogeneous pencil, absence of shrunk subspaces and existence of a nonsingular finite substitution in Theorem 1.4. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Localization, extension of full ranks and the Schur computation. |

### Decision reviewed-free-pair

| Field | Value |
| --- | --- |
| date | 2026-12-20T01:37 |
| status | proved |
| reason | Balancing converts bounded complexity into one compact test. The four-dimensional model gives the required rank grid. Free specialization preserves the tests when the atom is rotated to make the perturbation small. Both constructions and the common witness passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The positive uniformity result and the joint negative example for all complexity and alternation bounds. |
| argument | [Argument](#argument) | Balancing, free substitutions, two matrix realizations, the alternating moment calculation, norm transport and matrix units. |
| dependency | [MSY23 on free Haar letters](../audits/literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign) | The corrected dual, Corollary 6.4 and [Theorem 5.6](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) for free-field ranks of all auxiliary group bases. |
| dependency | [GGOW20](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | The full homogeneous pencil, absence of shrunk subspaces and existence of a nonsingular finite substitution in Theorem 1.4. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Localization, extension of full ranks and the Schur computation. |
| dependency | [Hal35](../literature/pdf/Hal35.pdf#page=2) | Theorem 1 on the row supports of the limiting coefficient columns. |
| review | [R787](../audits/reviews/Yin_R_A0787_v1.md#finding) | Full independent check including the tracial word convention, all simultaneous quantifiers and the direct dependencies. |
