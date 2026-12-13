---
author: Yin
---

# Integral tests on products and complex ranks in a general approximation

The limit group in a rank approximation for [A0001](../tasks/Yin_T_A0001_v1.md#contract) need not have finite models.
Even the approximating groups may occur as coefficients acting freely on infinite sets with finite orbit space.
Here the reduction of [C449](Yin_C_A0449_v1.md#statement) works in this setting.
It suffices to use products of the models with **distinct** indices.
At a rank drop we use the first length at which some generalized kernel chain cannot be extended.
One extra copy of the limit then suffices for that parameter, including for rectangular pencils.

## Statement

Let \(x=(x_1,\ldots,x_l)\) be a tuple in a finite von Neumann algebra with a faithful normal tracial state, and \(x(i)\) uniformly bounded tuples in possibly different such algebras.
Assume convergence of traces of all words in the tuples and their adjoints to those for \(x\).
On rectangular matrices write \(\nu\) for the trace of the kernel projection, summing over the input diagonal without dividing by the matrix size.
Rank is input width minus \(\nu\).
Use spatial tensor products with product traces.
For \(r\) tuples the separate lists of variables act on separate factors.
All polynomial matrices below are finite and may use adjoints of the variables.

1. For a fixed integer \(s\ge0\), suppose every **integral** polynomial matrix on \(2^s\) tuples satisfies
   \[
        \nu\big(T(x(i_1),\ldots,x(i_{2^s}))\big)
           \ \longrightarrow\ \nu\big(T(x,\ldots,x)\big)
                   \qquad (i_1<\cdots<i_{2^s},\ i_1\to\infty).
                                                                    \tag{1}
   \]
   Then on a single tuple every polynomial matrix with coefficients in a field \(\mathbb Q(\lambda_1,\ldots,\lambda_s)\subseteq\mathbb C\) has convergent nullity with the correct limit.
   The field need not be closed under conjugation.
   The conclusion also holds if the integral tests are made just on \(x(i)\) and \(2^s-1\) fixed copies of \(x\).
   In particular as \(s\) varies the only tests needed are on integral matrices.
   For a fixed complex matrix, if convergence fails, it already fails for some integral matrix on the indicated products.
2. Consider a [general approximation in the sense of Jaikin-Zapirain](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), with coefficient groups \(H_i\) acting on sets \(X_i\).
   The actions of the coefficient groups are free with finite nonempty orbit space.
   There is no freeness assumption on the abstract groups.
   If for every \(r=2^s\) the [integral determinant bound](Yin_C_A0451_v1.md#the-determinant-identity) holds on
   \[
                             H_{i_1}\times\cdots\times H_{i_r}
                  \quad(i_1<\cdots<i_r,\ i_1\text{ sufficiently large}),    \tag{2}
   \]
   then the ranks of all fixed complex group-ring matrices converge, normalized by the number of orbits.
   The limit group itself satisfies that determinant bound on all finite direct powers.
   Only (2) for the indicated \(r\) is needed for ranks at \(s\) parameters.
   This recovers [Jaikin-Zapirain, Theorem 10.1](../literature/pdf/JZ19.pdf#page=67) for sofic \(H_i\), and also allows the determinant hypothesis directly.
3. Without any determinant hypothesis, the universal general approximation conjecture for complex group-ring matrices is equivalent to its integral version.
   One can also restrict both assertions to approximating coefficient groups in a given class closed under finite direct products, allowing arbitrary limits.
   If imposing a separate class restriction on the limits, require that class to be closed under finite direct powers.

These implications give no assertion of the integral approximation conjecture for unrestricted groups.
In particular the bound in (2) cannot be tacitly assumed for every torsion-free coefficient group, in view of [C434 and its external input](Yin_C_A0434_v1.md#statement).
The two uses of a direct product here concern ranks in limits.
They do not give integrality of a rank in a product from integrality in its factors.

## Argument

### Passing to fixed copies

All mixed tuples converge in moments as their varying indices go to infinity, by factoring each word trace.
Fixed matrix evaluations have uniform norm bounds by the coefficient sums and the common variable norm bound.
For such an evaluation \(A\), write \(P\) for the kernel projection.
The formula
\[
  U_j=(I-A^*A/D)^j,\qquad
             \|U_j-P\|_2^2=\operatorname{tr} U_{2j}-\nu(A)            \tag{3}
\]
holds for any common \(D>\|A\|^2\), with matrix trace as above.
The traces of \(U_j\) decrease to the nullity, so nullity is upper semicontinuous under this moment convergence.
If the nullities converge as well, then (3) makes the \(2\)-norm error arbitrarily small at any sufficiently large fixed \(j\) and then all sufficiently late indices.

Put \(r=2^s\).
Keep the first index \(i\) of (1) fixed, and send the other \(r-1\) indices to infinity in increasing order, all larger than \(i\).
For \(i\) large enough each of the original nullities is at least the claimed limit minus a prescribed error.
Upper semicontinuity gives this same lower bound with \(r-1\) fixed limit copies.
Upper semicontinuity as \(i\to\infty\) now gives equality in the limit.
For \(r=1\) there is nothing to replace.
Ignoring unused variables proves the same assertion with any smaller positive number of copies.

### Reading a whole chain in a single copy

For a pencil \(A-zB\) with \(m\) outputs and \(n\) inputs in a finite tracial von Neumann algebra, set \(C=A-\lambda B\) and
\[
    D_k(v_1,\ldots,v_k)=(Cv_j-Bv_{j-1})_{j=1}^k,\qquad v_0=0 .
\]
Suppose \(\nu(C)>\inf_z\nu(A-zB)\).
Use the tracial Hilbert representation and the affiliated algebra for module images.
Let \(V_j\) be the image on the first component of the affiliated kernel of \(D_j\).
By [the chain calculation in C449](Yin_C_A0449_v1.md#detecting-an-exceptional-parameter), these images decrease and there is a first \(k\) with \(V_{k+1}\subsetneq V_k\).
Indeed if there were no drop the dimensions of the chain kernels would be \(j\nu(C)\) by the first-component maps.
Imposing \(Bv_j=0\) would cost at most \(m\) and give polynomial solutions injectively determined by evaluation at \(j\) distinct parameters in an open disk of strictly smaller nullity, an impossibility as \(j\to\infty\).
At this **first** drop,
\[
            \nu(D_k)=\sum_{j=1}^k\dim V_j=k\nu(C).
                                                                    \tag{4}
\]
For any other pencil \(A'-zB'\), even over a different algebra, \(\nu(D'_k)\le k\nu(C')\) for \(C'=A'-\lambda B'\), by the same component maps.

The same calculation supplies Hilbert columns \(v\in\ker D_k\), \(w\in\ker D_k^*\) with \(w_1^*Bv_1\ne0\).
Indeed the map sending \(v\) to \((Bv_1,0,\ldots,0)\), compressed from the first kernel to the second, would otherwise be zero, allowing all first components in \(V_k\) to extend in the affiliated modules.
Thus
\[
    Cv_j=Bv_{j-1},\qquad w_a^*C=w_{a+1}^*B,\qquad w_{k+1}=0 .
\]
The scalar matrix \(w_a^*Bv_b\) is upper triangular with constant nonzero diagonal and constant entries on each superdiagonal.
For \(a>1\) use \(w_a^*Bv_b=w_{a-1}^*Bv_{b-1}\), with \(v_0=0\).

Over the tensor product of the primed and original algebras take
\[
             W'=A'\otimes B-B'\otimes A=C'\otimes B-B'\otimes C,
                      \qquad P'=\pi_{\ker W'} .
\]
Define bounded maps on the Hilbert spaces, including the displayed matrix coordinates, by
\[
       T u=\sum_{j=1}^k u_j\otimes v_{k+1-j},\qquad
             (S y)_a=(I\otimes w_{k+1-a}^*B)y .
\]
For \(u\in\ker D'_k\) the relations \(C'u_j=B'u_{j-1}\) and \(Cv_j=Bv_{j-1}\) give \(W'Tu=0\) by reindexing the two sums.
For \(y\in\ker W'\), applying \(I\otimes w_{k+1-a}^*\) to the equation gives \(C'(Sy)_a=B'(Sy)_{a-1}\), with zero at the left endpoint.
Thus \(S\) sends this kernel into \(\ker D'_k\).
The matrix
\[
       R=ST=(w_{k+1-a}^*Bv_{k+1-j})_{a,j=1}^k
\]
acts on the \(k\) components by an invertible lower triangular scalar matrix constant on each subdiagonal.
It and its inverse are polynomials in the shift \((u_j)\mapsto(0,u_1,\ldots,u_{k-1})\), hence preserve \(\ker D'_k\).
Consequently
\[
                          F'=R^{-1}SP'T                            \tag{5}
\]
is an idempotent onto \(\ker D'_k\), since it takes values there and fixes it pointwise.
Its entries belong to the primed von Neumann algebra by the vector slices on the other factor.
Equivalently they commute with the commutant of the primed algebra by construction.
Its trace is \(\nu(D'_k)\), since for the orthogonal projection \(Q'\) onto that kernel one has \(Q'F'=F'\) and \(F'Q'=Q'\).

### Removing a scalar

Assume a sequence of tuples as above converges in moments.
Here each tuple may include fixed factors.
Take a pencil evaluated on this sequence, writing primes for the corresponding matrices and no primes for the limit.
If there is a drop at \(\lambda\), use \(W'\) with its second factor kept at the limit.
If the nullities of \(W'\) converge correctly then
\[
                               \nu(D'_k)\longrightarrow\nu(D_k).
\]
In fact the trace of (5) is a fixed finite linear combination of traces on the varying algebra applied after taking vector coefficients on the fixed tensor factor.
For a polynomial \(U_j\) from (3) for \(W'\), these traces converge by factoring each term and using moment convergence.
The vectors can be approximated in norm by columns of bounded elements of the fixed algebra in its tracial representation.
The resulting errors against \(U_j,P'\) are uniform since both are contractions and the primed trace is normalized on scalar entries.
For bounded vectors \(a,b\) each such functional on a block \(Z\) is a sum of product traces of \((I\otimes a^*)Z(I\otimes b)\), bounded by a fixed constant times \(\|Z\|_2\) by Cauchy–Schwarz.
Equation (3) therefore gives the same convergence for \(P'\), proving the claim.
By (4) and the primed inequality following it,
\[
            \liminf \nu(C')\ge k^{-1}\nu(D_k)=\nu(C).
\]
The reverse upper bound holds by upper semicontinuity.

If there is no drop at \(\lambda\), one needs no extra tensor factor.
For \(M\ge2\) distinct rational parameters \(t_1,\ldots,t_M\), [the polynomial rank estimate in C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) gives
\[
                 \nu(C')\ge \frac1M\sum_{j=1}^M\nu(A'-t_j B')-n/M .
\]
Indeed the total deficiency from maximum rank at these points is at most that maximum, which is at most \(n\).
If all the rational specializations have convergent nullities, the lower limit is at least \(\nu(C)-n/M\) because \(\nu(C)\) is minimal.
Let \(M\) tend to infinity and again use upper semicontinuity.
There is no need to test a cyclic factor or to decide whether \(\lambda\) is an exceptional point.

For the induction on \(s\), first clear scalar denominators nonzero at \(\lambda_s\) and make the matrix affine in this last scalar over \(\mathbb Q(\lambda_1,\ldots,\lambda_{s-1})\).
Use \(u_j=z u_{j-1}\) as additional equations with the old inputs \(u_0\), so the new kernel is the graph of the powers at each specialization of the polynomial matrix, with unchanged dimension.
In the exceptional case the two lists for \(W'\) use two copies of the limit wherever a fixed list had already occurred, and one varying list remains.
Thus the total number of lists at most doubles, and all coefficients of \(W'\) belong to the preceding field.
The rational tests in the other case also have coefficients there.
Iteration uses at most \(2^s\) lists, ending with integral tests after clearing rational denominators.
This proves part 1.

### General approximations

Use [Jaikin-Zapirain, Section 6.3 and Conjecture 4, pp. 493–494](../literature/pdf/JZ19.pdf#page=30).
A finitely generated free group \(F\) acts on the right of each \(X_i\), commuting with the free left action of the countable \(H_i\).
For each finite ball in \(F\), on a proportion tending to one of the \(N_i=|H_i\backslash X_i|\) orbits the words fixing a point are exactly those in that ball giving the identity of the marked limit \(G\).
The test is independent of the representative by commutation.
Choosing representatives, the free generators, acting by inverse right translations on column vectors, give monomial unitary matrices with entries in \(\mathbb ZH_i\) after identifying each coefficient coordinate by inversion with the left regular representation.
Equivalently if \(r_a\cdot w^{-1}=h r_b\) for the representatives, the block from \(a\) to \(b\) for \(w\) is left multiplication by \(h^{-1}\) on the inverted coordinates.
The normalized trace on \(M_{N_i}(M_{H_i})\) of each word is the fraction of orbits satisfying the fixed point test for that word.
It converges to the corresponding group trace.
Right row actions give the same rank assertions by inversion and transposition.

On any product of lists from (2) a fixed integral matrix thus evaluates to a matrix over the integral ring of that product of coefficient groups, with trace divided by \(\prod_j N_{i_j}\).
For rectangular matrices \(Y\) use the determinant bound on \(Y^*Y\), dividing its logarithmic integral by two for the singular values of \(Y\).
For a common norm bound \(D>1\) and input width \(n\), the measures \(\mu\) of the absolute values, of mass \(n\), satisfy
\[
                   \mu((0,\delta])\le
                        n\log D/|\log\delta|\qquad(0<\delta<1).
\]
This follows by splitting the nonnegative integral over positive singular values at \(\delta\).
Moment convergence gives weak convergence on the common compact interval by polynomial approximation in the squared singular value.
A continuous function equal to one at zero, vanishing on \([\delta,D]\) and between zero and one elsewhere therefore approximates the mass at zero up to the displayed error on the models.
Sending \(\delta\) to zero proves (1).

The [truncation argument in C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) also passes the integral determinant bound to \(G^r\) for each power (2).
Replace the logarithm on the positive half-line by its maximum with \(-L\), giving it value zero at zero.
This is upper semicontinuous, so the limiting integral is nonnegative, and then one lets \(L\) increase.
Subgroups preserve the spectral measures by [restriction to cosets](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Every positive power embeds in a large enough power of two.
This proves part 2, including sofic coefficients since finite products of sofic groups are sofic by taking products of the permutation models and satisfy the bound by C451.

Finally the product of models in (1) is itself a general approximation of \(G^r\) along every increasing-index tuple sequence with first index tending to infinity.
Use separate markings, the product of the sets and the product coefficient action.
Words act separately in each factor, and simultaneous tests hold off the union of the exceptions in the factors.
The universal integral conjecture therefore gives (1) on every such sequence, which implies (1) in the stated sense by taking a contradicting sequence if necessary.
This proves part 3, with the reverse implication immediate.

### Scope of the comparison

The source comparison on 13 December 2026 UTC used the retained [JZ19](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) definitions and the original pp. 493–494, 530.
Theorem 10.1 assumes sofic coefficient groups and concerns all subfields of \(\mathbb C\).
Here the integral product hypotheses suffice directly, without invoking invariance under coefficient-field embeddings.
The chain pairing of C449 uses two fixed copies to read the ordinary kernel.
The computation here reads an entire chain instead and uses the minimal length of a strict drop to recover convergence.
This gives a convergence result and does not change the separate individual computability argument in C449.

## Assessment history

### Decision general-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:25 |
| status | open |
| reason | The first-drop chain and convergence arguments for tracial tuples and general approximations await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, distinct indices, bounds for each field, normalization, moment and determinant hypotheses and class restrictions. |
| argument | [Proof](#argument) | Whole argument including (1)–(5), chains, slice estimates, passage to fixed copies, specialization and product models. |
| dependency | [General approximations](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Section 6.3 and Conjecture 4 on journal pp. 493–494, normalization and comparison with Theorem 10.1, p. 530. |
| dependency | [Affiliated operations](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of Anantharaman and Popa for the general finite tracial setting as in C449. |
| dependency | [First-component maps](Yin_C_A0449_v1.md#detecting-an-exceptional-parameter) | The existence of a drop, dimension formula and left and right Hilbert chains up to the nonzero triangular pairing. |
| dependency | [Interpolation](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Finite sum of rank deficiencies at rational parameters. |
| dependency | [Integral determinant bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | The sofic case, passage by upper semicontinuity and the kernel-removed convention. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of spectral measures by inclusion of a direct subproduct. |
| support | [Complex marked approximation](Yin_C_A0449_v1.md#approximation-in-the-marked-topology) | Two-copy comparison and linearization of scalar parameters. |
| support | [Small determinants](Yin_C_A0434_v1.md#statement) | Limitation on assuming the product hypothesis, with the explicit external assumption of that result. |

### Decision reviewed-general-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:32 |
| status | proved |
| reason | The independent review verifies all three parts, including the first drop and the distinct indices in (1). In the slice estimate bounded vectors are columns of elements of the fixed von Neumann algebra in its tracial representation. The word trace counts orbits on which that word fixes the representative. Only the single relevant product size is needed for ranks at \(s\) parameters. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three parts, distinct indices, bounds for each field, normalization, moment and determinant hypotheses and class restrictions. |
| argument | [Proof](#argument) | Whole argument including (1)–(5), chains, slice estimates, passage to fixed copies, specialization and product models. |
| dependency | [General approximations](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Section 6.3 and Conjecture 4 on journal pp. 493–494, normalization and comparison with Theorem 10.1, p. 530. |
| dependency | [Affiliated operations](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of Anantharaman and Popa for the general finite tracial setting as in C449. |
| dependency | [First-component maps](Yin_C_A0449_v1.md#detecting-an-exceptional-parameter) | The existence of a drop, dimension formula and left and right Hilbert chains up to the nonzero triangular pairing. |
| dependency | [Interpolation](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Finite sum of rank deficiencies at rational parameters. |
| dependency | [Integral determinant bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | The sofic case, passage by upper semicontinuity and the kernel-removed convention. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of spectral measures by inclusion of a direct subproduct. |
| support | [Complex marked approximation](Yin_C_A0449_v1.md#approximation-in-the-marked-topology) | Two-copy comparison and linearization of scalar parameters. |
| support | [Small determinants](Yin_C_A0434_v1.md#statement) | Limitation on assuming the product hypothesis, with the explicit external assumption of that result. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0400_v1.md#general-approximation) | All statements, whole proof, normalization in the general approximation and scope of the product tests. |

## Current assessment

[Selected decision](#decision-reviewed-general-approximation)
