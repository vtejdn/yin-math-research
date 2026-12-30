---
author: Yin
---

# Mixed rank limits for two tracial approximations with exact separate ranks

I obtained this criterion for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC.
At the [rank gap of C2496](Yin_C_A2496_v1.md#statement) there need be no common operator norm bound on the scalar coefficient matrices.
We can still recover every separate complex rank from a bound on their mean logarithmic volume.
The issue that remains is a comparison on the tensor product of the two rank closures.

## Statement

Use finite von Neumann algebras with faithful normal tracial states, traces summed on matrix diagonals and product traces for tensor products.
Use rank \(r\) given by range dimension and \(L^0(\mathcal M)\) for affiliated operators, taking closures in their operations.
Write \(R(x)\) for the actual unital complex star-regular closure of a tuple, allowing arithmetic, adjoints, blocks and entries of matrix relative inverses.
Write \(E(x)\) for its closure in rank distance \(r(a-b)\).
For tracial law convergence test joint star moments after the separate transforms \(x_i(1+x_i^*x_i)^{-1/2}\).

### Integral models

Let \(x_l=(X_{1,l},\ldots,X_{s,l})\) be tuples in \(M_{N_l}(\mathbb Z)\) with normalized matrix trace, \(s\) fixed, such that
\[
           C=\sup_l\frac1{N_l}\sum_{i=1}^s
                      \log\det(I+X_{i,l}^*X_{i,l})<\infty .           \tag{1}
\]
They have subsequences converging in tracial law.
Along **any** such subsequence with limit \(x\), all ranks of fixed complex star-polynomial matrices converge to their ranks at \(x\).
The same holds for all fixed expressions as in \(R(x)\), with relative inverses at each evaluation.

### Comparing the mixed ranks

Let \(x_l,y_l\) be two arbitrary sequences of affiliated tuples, each converging in tracial law and in all complex star-polynomial matrix ranks to \(x,y\), respectively.
A fixed tuple is permitted on either side.
Use the spatial tensor products at each index and at the limit, writing \(r_{\rm sp}\) for the limiting model's rank.
Take any nonprincipal ultrafilter on the sequence indices.
On the algebraic tensor product
\[
                         E(x)\otimes_{\mathbb C} E(y)
\]
there is a normalized Sylvester matrix rank \(\rho\) with the following properties.
On sums of tensors of fixed regular expressions, \(\rho\) is the corresponding ultralimit of ranks, also for rectangular matrices.
On the whole product,
\[
 \begin{split}
                       \rho &\ge r_{\rm sp},\\
         \rho(A\otimes B)&=r(A)r(B)
              \qquad(A\text{ over }E(x),\ B\text{ over }E(y)).
 \end{split}                                                         \tag{2}
\]
The second formula uses the Kronecker product of rectangular matrices.
These conditions and the ultralimit prescription determine \(\rho\) uniquely.

Two facts hold for **any** normalized Sylvester rank on the indicated tensor product satisfying (2).

1. If \(D\subseteq E(y)\) is a unital commutative complex star subalgebra, the rank agrees with \(r_{\rm sp}\) on \(E(x)\otimes D\).
2. If the ranks agree on \(A\otimes B\) for unital complex star subalgebras \(A\subseteq E(x), B\subseteq E(y)\), they agree there also after passing in each factor to the rank closure of its star-regular closure.

The assertions also apply with the two factors exchanged.
In particular all mixed ranks of fixed regular expressions taken separately in each factor converge if one limiting tuple generates an abelian von Neumann algebra.
No conclusion of equality on all mixed matrices for general tuples is asserted.

## Argument

### Recovering the ranks by integral minors

The normalized mass of \(|X_{i,l}|\) above \(T>0\) is at most \(C/\log(1+T^2)\).
This gives subsequences by [C1077 (2)](Yin_C_A1077_v1.md#coordinates-on-the-generators).
Omit the sequence index for the moment.
With \(N=N_l\) put
\[
             D_i=I+X_i^*X_i,\qquad
             U_i=D_i^{-1},\qquad V_i=X_i D_i^{-1}.
\]
These last two matrices are contractions.
In terms of \(b_i=X_i D_i^{-1/2}\) they are \(1-b_i^*b_i\) and \(b_i(1-b_i^*b_i)^{1/2}\).
Along the specified subsequence their joint star moments converge by polynomial approximation on \([0,1]\), with the corresponding expressions at \(x\) by [C1077 (1)](Yin_C_A1077_v1.md#coordinates-on-the-generators).

Take a \(k\)-square affine pencil \(P\) in these contractions and their adjoints with arbitrary integral coefficient matrices.
Every minor of its \(kN\)-square value is a rational number with denominator dividing
\[
                          D=\prod_i(\det D_i)^{3k}.                  \tag{3}
\]
Indeed \(U_i\) is selfadjoint.
Each of the three possible terms for \(i\), with coefficient \(A\), factors as
\[
           (A\otimes W)(I_k\otimes D_i)^{-1}(I_k\otimes Z),
       \qquad (W,Z)=(I,I),(X_i,I),(I,X_i^*) .
\]
Use all these pivots in a block diagonal integral matrix, retaining zero coefficients as needed.
Restricting to any equal numbers of rows and columns of the pencil only restricts the outside factors and the constant part.
The resulting submatrix is a Schur complement with these same pivots, by giving one outside factor a minus sign.
Its determinant times \(D\) is integral by block elimination.

The product of all positive singular values is at least \(1/D\), since a nonzero minor of order the rank is bounded by that product by taking exterior powers.
Use the empty minor for rank zero.
Thus the omitted-zero logarithm after normalizing the internal size \(N\) is at least \(-3Ck\).
This bound is uniform even over the coefficient matrices of \(P\).
Apply [C726 (1)–(2)](Yin_C_A0726_v1.md#statement) to get all complex polynomial matrix rank convergences on the transformed list.
The [linear systems for graphs in C1128](Yin_C_A1128_v1.md#limiting-ranks-and-projections) give the same conclusion for regular expressions.
Indeed the range rank is a difference of two polynomial matrix ranks, using auxiliary variables for the graph.
As \(U_i\) is injective also at the affiliated limit, \(V_i U_i^\dagger=X_i\) at all evaluations with the appropriate tuple.
This proves the integral assertion.

### The mixed lower bound

For general sequences the same graph argument first gives convergence for all separate regular expressions.
In particular an expression representing zero at the limit has ranks tending to zero.
Thus each factor's regular closure maps to the ring of sequences of joint affiliated operators modulo sequences of rank tending to zero along the ultrafilter, by evaluation of expressions and amplification in the corresponding leg.
These maps preserve the ring operations and have commuting images.
The ultralimit of ranks on matrices over this quotient is well-defined by the bound on rank change by the sum of ranks of the entry changes.
It satisfies the closed Sylvester axioms.
Pulling back gives \(\rho\) on \(R(x)\otimes R(y)\).
The tensor formula in (2) holds there by tensoring support projections.

We give details of the lower bound to account for relative inverses in **both** legs.
Represent any \(m\)-by-\(n\) mixed matrix as
\[
                       P=\sum_{i=1}^s A_i\otimes B_i
\]
with \(A_i\) of size \(m\)-by-\(n\) in the first factor and \(B_i\) single entries in the second.
Use homogeneous linear equations with auxiliary variables to compute, on input \(v\), first \(z_i=B_i v\) entrywise and then \(w_i=A_i z_i\), retaining \(\sum_i w_i\) as output.
Omit amplifications.
Take the combined equations \(S\) over polynomial matrices in the original tuples and the output map \(T\).
In all evaluations,
\[
                    r(P)=r\binom{S}{T}-r(S).                         \tag{4}
\]
Indeed the output on the kernel is the image of \(P\).
The equations determine each output uniquely and admit a linear choice of all auxiliary variables for every input over the affiliated ring.
For instance to compute \(b=Z^\dagger a\) require \(b=Z^*c,\ Z^*(Zb-a)=0\), with the choice \(c=(Z^*)^\dagger b\).
The other operations use their ordinary equations, computing the adjoint expression separately as needed.
These are the graph calculations of C1128.

The rank of \(S\) is the sum of the ranks of the individual equation matrices with their input columns deleted.
In each stage the input columns are combinations of the remaining columns by solvability for all inputs.
Eliminate these columns in the last stage first by column additions using only its own output and auxiliary columns, zero in every earlier stage.
Continue backwards in this way to get the block sum and unused input columns.
Thus \(r(S)\) converges since every summand is computed in just one factor.
The mixed polynomial matrix \([S;T]\) has lower semicontinuous rank under joint convergence of laws by [C1074](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations).
The latter convergence holds because the transformed joint words split into separate words and their traces multiply.
This proves the first line of (2) on \(R(x)\otimes R(y)\).

### Extension and comparison on regular closures

Every entry in the larger algebraic tensor product is a finite sum of simple tensors.
Approximate each component in rank distance by regular expressions.
The ranks of the resulting matrices have a limit independent of the choices.
Indeed changing one component changes rank by at most its rank distance times the rank of the other component.
For independence of the presentation, any two finite presentations can first be written in bases of the two finite-dimensional complex spans of their combined components.
The resulting coefficient arrays are identical.
One may approximate every component by the corresponding linear combination of approximations to those bases, which proves independence.
The same estimates using subadditivity and the product bound allow sum, product and block operations to be passed to the limit, proving the Sylvester axioms, both lines of (2) and uniqueness.
The rank closures are star-regular, since relative inversion increases rank distance by at most a factor three by [C417 (8)](Yin_C_A0417_v1.md#operations-and-limits).
Completeness uses the [rank limit argument of C977](Yin_C_A0977_v1.md#equality-in-the-original-factor).

We verify that (4) also works **inside the tensor product** for an arbitrary Sylvester rank when \(A_i,B_i\) are regular expressions on the subalgebras in part 2.
In the preceding column elimination take also invertible row and column permutations as necessary.
Each separate diagonal equation block admits a relative inverse over its factor, so \(S\) admits an inner inverse \(H\) in the tensor product, with \(SHS=S\).
Set \(\pi=I-HS\).
Row elimination replaces \(T\) in the stack by \(T\pi\).
The rank of the resulting stack equals the sum of the ranks of \(S\) and \(T\pi\), since multiplication on the right by \([HS,\pi]\) gives the block diagonal and stacking is recovered by the column \([I;I]\).

Write \(V\) for the input selector.
Then \(T\pi=PV\pi\) and there is a matrix \(J\) of chosen solutions with \(SJ=0,\ VJ=I,\ TJ=P\).
All entries are in the tensor product by the separate linear choices above.
The identities can be checked in the spatial affiliated ring.
Indeed the algebraic tensor product of the two affiliated subalgebras embeds there.
For a finite sum multiply on the left in each leg by \((1+\sum_i a_i a_i^*)^{-1/2}\) for the respective finite component list.
These are units in the affiliated rings and reduce to bounded lists, where injectivity follows from the Hilbert space tensor product on trace vectors.
Since \(\pi J=J\), the two ranks of \(T\pi\) and \(P\) are equal by mutual factorization.
Thus (4) holds with any such rank and gives equality on the two regular closures from equality over the starting subalgebras.
The preceding approximation then proves part 2.

### Independent central variables

For part 1 enlarge \(D\) to its star-regular closure in \(E(y)\), still commutative by joint functional calculus.
Here and below algebraic star commutation in an affiliated ring suffices.
Indeed the bounded pairs \((U,V)\) of the proof of (3) for the commuting entries commute also with each other's adjoints, by taking the indicated inverses in that ring.
They determine the entries by \(V U^\dagger\), so their abelian von Neumann algebra contains the spectral data.
Set \(C_0=Z(E(x))\).
By [C1139](Yin_C_A1139_v1.md#statement) it suffices to prove equality on every
\[
                         a=\sum_{i=1}^h c_i\otimes d_i
                              \quad(c_i\in C_0,\ d_i\in D).
\]
In fact equality on these elements includes equality on their squares.
The spatial ranks of \(a\) and \(a^2\) coincide by normality, yielding the square identities required in C1139.

The commuting normal tuples \(c,d\) have joint spectral distributions on \(\mathbb C^h\), independent in the product.
Their individual linear-subspace events give projections in \(C_0,D\), respectively, by testing linear equations with relative inverses.
Here the center is closed under relative inverses of its elements.
Indeed for central \(z\), put \(p=zz^\dagger=z^\dagger z\).
For \(w\in E(x)\) we have \(p w(1-p)=z^\dagger w z(1-p)=0\), and similarly \((1-p)w p=0\).
Thus \(z^\dagger w=z^\dagger w z z^\dagger=w z^\dagger\).

Up to null sets the event \(\sum_i c_i d_i=0\) is a countable union of rectangles on which the bilinear pairing vanishes identically.
To see this, remove first the mass of \(c\) at zero, then at each dimension \(b=1,\ldots,h\) remove all \(b\)-dimensional linear subspaces of positive remaining mass.
There are at most countably many at that step, since distinct ones intersect in smaller dimension with remaining mass zero.
The pieces of \(c\) obtained in a subspace \(W\) have zero mass on every proper linear subspace of \(W\).
Thus for fixed \(d\) such a piece contributes only a null set unless \(d\in W^\perp\), using the bilinear annihilator.
Integrate in \(d\) to get the assertion with rectangles \(W\times W^\perp\), including \(W=0\).

For every finite union of these rectangles the associated projection \(p\) lies in \(C_0\otimes D\) and satisfies \(ap=0\).
Its rank for \(\rho\) is precisely the product-law mass of that union, by refining into disjoint rectangles and using (2).
Ranks add on orthogonal idempotents because their sum and their direct sum factor through one another.
Hence \(\rho(a)\le 1-\rho(p)\).
Taking increasing finite unions gives \(\rho(a)\le r_{\rm sp}(a)\), and (2) gives the reverse inequality.
This proves part 1.
For the asserted convergence when one tuple generates an abelian algebra, all ultralimits then agree with the spatial value.

## Current assessment

[Selected decision](#decision-reviewed-mixed-rank-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:01 |
| status | open |
| reason | Independent verification is pending for the integral estimate, the mixed comparison and both extension assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral models, all mixed ultralimit ranks and equality on commutative factors and on regular closures. |
| argument | [Argument](#argument) | Uniform minor denominators, both graph systems, extension in rank distance and the central rectangle proof. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Transformed law coordinates and compactness under uniform tightness. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Complex polynomial ranks under moment convergence and the uniform integral affine pencil bound. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Graphs by finite equations over affiliated inputs and rank by projection to the output. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Lower semicontinuity of rank of a fixed polynomial matrix. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Factor three for rank distances under relative inverses. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Completeness of the rank closure inside the affiliated ring. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Equality of ranks on the product from equality on its center and the central square identities. |

### Decision reviewed-mixed-rank-limits

| Field | Value |
| --- | --- |
| date | 2026-12-30T01:05 |
| status | proved |
| reason | One determinant clears the bounded coordinates for integral models. The separate graph calculations lift the comparison through rank closure, and the central rectangle argument proves equality in the commutative case. The locator for C417 (8) now points to its subsection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral models, all mixed ultralimit ranks and equality on commutative factors and on regular closures. |
| argument | [Argument](#argument) | Uniform minor denominators, both graph systems, extension in rank distance and the central rectangle proof. |
| dependency | [C1077](Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Transformed law coordinates and compactness under uniform tightness. |
| dependency | [C726](Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Complex polynomial ranks under moment convergence and the uniform integral affine pencil bound. |
| dependency | [C1128](Yin_C_A1128_v1.md#decision-reviewed-relative-continuity) | Graphs by finite equations over affiliated inputs and rank by projection to the output. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Lower semicontinuity of rank of a fixed polynomial matrix. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Factor three for rank distances under relative inverses. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Completeness of the rank closure inside the affiliated ring. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Equality of ranks on the product from equality on its center and the central square identities. |
| review | [R2471](../audits/reviews/Yin_R_A2471_v1.md#finding) | Whole argument, normalized integral minors, both graph systems, extension to rank closures and equality in the stated cases. |
