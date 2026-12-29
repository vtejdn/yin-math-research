---
author: Yin
---

# Excluding a normal factor and testing two Gram matrices at a time

I obtained this finite support obstruction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The smooth example of [C2339](Yin_C_A2339_v1.md#an-example-at-the-sharp-constant) starts with two identical positive factors.
In the [group automorphism proposal of C2015](Yin_C_A2015_v1.md#why-look-at-the-two-products), one cannot take the initial product to be the Gram matrix of a nonzero **normal** factor and transport its two factors separately.
A more general obstruction tests the order of the two adjoints on a binary tree, without any automorphisms or injectivity.
The arithmetic argument uses a length comparison related to [C1334](Yin_C_A1334_v1.md#the-arithmetic-bound).
Here the multiplicative gain can differ at every vertex.

## Statement

### A necessary strict inequality

For any discrete group \(G\) use matrices in \(M_k(\mathbb C G)\) with \(k\ge1\), left convolution, normalized regular matrix trace \(\tau\) and \(\|W\|_2^2=\tau(W^*W)\).
Take \(A\ne0\), put \(X=AA^*\), and suppose
\[
  X=r U V^*,\qquad
  UU^*=\varphi(X),\qquad VV^*=\psi(X),\qquad r>1 .                  \tag{1}
\]
Here \(\varphi,\psi\) are entrywise group automorphisms each followed by conjugation by a unitary matrix over \(\mathbb C G\).
The unitary may be different for the two maps.
The matrices \(U,V\) need only be group-ring matrices satisfying these equations.
Then
\[
 \boxed{\quad
   \tau(\varphi(X)\psi(X))-\tau(X^2)/r^2
     =\|U^*V\|_2^2-\|UV^*\|_2^2
     =\tfrac12\|U^*V-V^*U\|_2^2>0 .
       \quad}                                                      \tag{2}
\]
If \(A\) is injective, neither \(UU^*,VV^*\) nor \(U^*U,V^*V\) commute as a pair.

In particular, suppose \(\alpha,\beta\) are group automorphisms and
\[
                    AA^*=\lambda\,\alpha(A)\beta(A)^*,
                                      \qquad |\lambda|\ne1.          \tag{3}
\]
Then \(|\lambda|>1\) and (1) holds with
\(U=(\lambda/|\lambda|)\alpha(A),\ V=\beta(A)\).
Consequently \(A\) cannot be normal.
Writing \(D=A^*A,\ \gamma=\alpha^{-1}\beta\), the strict test also says
\[
                      \|X-\gamma(X)\|_2<\|D-\gamma(D)\|_2 .          \tag{4}
\]
More generally, in \(AB^*=\lambda\,\alpha(A)\beta(B)^*\) with \(B=S A\) for any unitary \(S\) over the group ring and \(|\lambda|\ne1\), one has (1) and (2) with the same \(U\) and \(V=S^*\beta(S)\beta(A)\).
The normality exclusion concerns (3) with identical initial factors.

### A finite test on a binary tree

Fix positive integers \(k,m,b\), a rational \(M\ge1\) and a positive rational \(\eta\).
There are a computable positive integer \(N\) and a computable \(\delta>0\) with the following property.

Use any group \(G\) and take a full binary tree through depth \(N\), the root at depth zero.
At vertex \(w\) put a \(k\)-square matrix \(A_w\) with \(\|A_w\|_2=1\) and at most \(m\) terms per entry.
Across the whole tree use at most \(b\) distinct complex coefficients, all of modulus at most \(M\).
The list is allowed to vary between instances.
At each nonterminal vertex choose \(r_w\in[1+\eta,M]\), with **no** common list required.
For \(U=A_{w0}, V=A_{w1}\), form
\[
     e_w=\|A_w A_w^*-r_w UV^*\|_2,\qquad
     h_w=\|U^*V\|_2^2-\|UV^*\|_2^2 .
\]
Then some nonterminal vertex satisfies
\[
                              \max(e_w,h_w)\ge\delta .                \tag{5}
\]
In particular a tree of arbitrary depth of **normal** matrices must have an equation error of at least \(\delta\) once it reaches this depth, since \(h_w=0\) for two normal children.
All word lengths are unrestricted.

For the specializations (3), take \(\|A\|_2=1\), at most \(m\) terms per entry and \(1+\eta\le|\lambda|\le M\).
Even without exact equality, the maximum of
\[
   \|AA^*-\lambda\alpha(A)\beta(A)^*\|_2,\qquad
   \tau(X\gamma(X))-\tau(D\gamma(D))                                \tag{6}
\]
has a computable positive lower bound depending only on \(k,m,M,\eta\).
There is no claim of a bound on \(|\lambda|\) in this approximation test.

These results leave open (3) for general nonnormal \(A\) passing the strict test, and the scaled products with independent factors.

## Argument

### From the order of the adjoints to commuting squares

First suppose \(X=rUV^*\) with \(r>0\) and \(X\) selfadjoint.
Then \(UV^*=VU^*\) and
\[
     \tau((U^*V)^2)=\tau((VU^*)^2)=\|UV^*\|_2^2 .
\]
Expansion of the squared norm gives the equalities in (2) when \(X=AA^*\) and (1) holds.
The last two quantities in (2) agree for any such selfadjoint product.
If \(\|U^*V\|_2\le\|UV^*\|_2\), we have \(U^*V=V^*U\).
Hence
\[
   X^2=r^2 UV^*UV^*=r^2 UU^* VV^* ,
                     \qquad [UU^*,VV^*]=0,                          \tag{7}
\]
the commutation following by taking adjoints.

### Finite arithmetic under repeated squaring

We record the details that allow every coefficient to be complex.
Given finitely many complex constants, one can simultaneously replace them and their conjugates by algebraic numbers arbitrarily close to them, preserving conjugation and every polynomial equality over \(\mathbb Q\) originally true of these constants and their conjugates.
Here only the ring generated by the constants is specialized.

Indeed take real and imaginary parts and a maximal algebraically independent subset of this finite real list.
Over the rational function field in the independent coordinates adjoin the remaining real numbers successively by their monic minimal polynomials.
Represent their coefficients in the earlier power bases.
Localize the polynomial ring in the independent coordinates by inverting the finitely many nonzero polynomial denominators needed.
At every step the quotient by the monic polynomial is free on that power basis over the preceding ring and embeds in the given field by independence over the preceding fraction field.
Thus all equalities are preserved by any evaluation respecting these polynomials.
Approximate the independent coordinates by rationals avoiding the denominators.
Choose successive real roots near the given ones, possible by continuity at each simple real root.
For instance one can use opposite signs on arbitrarily short intervals about the root and proceed along convergent sequences.
These roots are algebraic by induction.
Recombine the real and imaginary parts using the given \(i=\sqrt{-1}\).
This gives the required specialization, including any fixed finite list of strict real inequalities by closeness.

We also use the following elementary bound.
A product of at most \(C n\) matrices of fixed size, with at most a fixed number of terms per entry from a fixed finite set of algebraic coefficients, has every nonzero scalar coefficient of modulus between \(e^{-C' n}\) and \(e^{C' n}\).
The group labels may vary arbitrarily.
Indeed the coefficient is a sum of at most exponentially many products of at most \(C n\) constants by counting the paths.
Represent the constants by their multiplication matrices in a fixed rational basis of the finite field extension they generate.
These matrices have a common integer denominator.
The matrix representing the sum has norm at most exponential and a common denominator at most exponential by the same count.
If the coefficient is nonzero its matrix is invertible, so its determinant has modulus at least inverse exponential by clearing denominators.
Its inverse has norm at most exponential by the cofactor formula.
The coefficient itself is an eigenvalue, since evaluation of coordinates in the given complex embedding is a nonzero left eigenvector.
This proves both bounds.

Suppose equality were possible in the last inequality in (2).
By (7),
\[
                 X^2=r^2\varphi(X)\psi(X),\qquad
                  [\varphi(X),\psi(X)]=0 .
\]
Apply the specialization to the coefficients of \(A\), the two unitary matrices for the maps and \(r\), preserving \(A\ne0,\ r>1\).
Both displayed identities survive, including unitarity in the maps, by comparing the coefficients at each label.
Use the same names for the specialized matrices.
Define \(Y_0=X,\ Y_j=\varphi(Y_{j-1})\psi(Y_{j-1})\).
Raising the commuting product to \(2^{j-1}\) and iterating gives
\[
                        X^{2^j}=r^{j2^j}Y_j\quad(j\ge1).             \tag{8}
\]
In particular \(Y_j\ne0\) since \(X\) is nonzero positive.
It is a product of length \(O(2^j)\) over a fixed list of coefficient choices.
In fact each application of the recursion doubles the previous length and adds just four unitary factors or their adjoints, and all entrywise group automorphisms preserve coefficients.
The left side has the same length bound.
Comparing a nonzero coefficient at \(n=2^j\) contradicts the preceding exponential bounds as \(j\to\infty\).
This proves (2).

### Consequences for one factor

When \(A\) is injective, so are \(U,V\) by (1), finiteness and the specified maps.
If \(U^*U,V^*V\) commute, write \(U=R H,\ V=T K\) with \(R,T\) unitaries and \(H,K\) commuting positive injective operators.
Then \(UV^*=R H K T^*\) has polar unitary \(R T^*\).
Positivity forces \(R=T\), making \(U^*V=V^*U\) in contradiction to (2).

If \(UU^*,VV^*\) commute, use instead \(U=H R,\ V=K T\) with the same conventions on the letters.
In the [affiliated algebra](Yin_C_A2319_v1.md#two-finite-computations) use inverses on full support.
Then
\[
           H^{-1}(UV^*) H^{-1}=(R T^*) (K H^{-1})
\]
is positive, being the product of \((UV^*)^{1/2} H^{-1}\) with its adjoint in the order \(Z^*Z\).
Here and below affiliated products are closed products.
As \(K H^{-1}\) is positive of full support by joint spectral calculus, uniqueness of the polar unitary again gives \(R=T\), which also implies \(U^*V=V^*U\).

For (3) and its variant with \(B=S A\), multiply the latter equation on the right by \(S\).
With the indicated \(U,V\) we get (1) with \(r=|\lambda|\), initially without knowing \(r>1\).
In the variant the second map uses conjugation by \(S^*\beta(S)\).
Since \(\|U\|_2=\|V\|_2=\|A\|_2\), the trace of the equation gives \(r\ge1\) by Cauchy-Schwarz, hence \(r>1\).
For (3),
\[
     \|U^*V\|_2^2=\tau(X\gamma(X)),\qquad
     \|UV^*\|_2^2=\tau(D\gamma(D)).
\]
As \(\tau(X^2)=\tau(D^2)\), (2) is precisely the strict comparison (4).
Normality would give \(X=D\).

### The tree calculation and effectivity

An infinite tree satisfying \(e_w=0,\ h_w\le0\) everywhere would satisfy (7) at every vertex.
The positive multipliers in this exact tree take only finitely many values.
Indeed \(1=r_w\tau(UV^*)\), and each such trace comes from at most a fixed number of products of two coefficients or their conjugates and the factor \(1/k\).
Specialize the finitely many coefficients and multipliers as above, preserving all the identities, the normalizations and all strict inequalities \(r_w>1\).
This is a single specialization of the generated ring even though labels and vertices form infinite lists.

Put \(X_w=A_w A_w^*\) at every vertex.
After specialization, (7) gives for \(j\ge1\)
\[
      X_{\varnothing}^{2^j}
        =\left(\prod_{l=0}^{j-1}\prod_{|w|=l} r_w^{\,2^{j-l}}\right)
                                     \prod_{|v|=j} X_v .             \tag{9}
\]
The rightmost product uses lexicographic order.
At each step only siblings have to commute, since one expands each remaining power in its own position in the product.
The scalar in parentheses is at least \((\min r_w)^{j2^j}\).
Every factor \(X_v\) uses two matrices over the fixed coefficient set and its conjugate, with bounded term counts.
Again the root power is nonzero and the same exponential comparison gives a contradiction.

For completeness here is a finite search using compactness as in [C2293](Yin_C_A2293_v1.md#uniform-and-effective-choice).
Use one abstract group generator per possible term slot of the infinite tree.
Every group of labels is represented by word equality for a quotient of this free group.
Enumerate Boolean coordinates for triviality of words, with the countably many finite constraints of a normal subgroup, namely identity, closure under products and inverses, and invariance under conjugation by words.
Use a complex list of length \(b\) from a closed box containing the disk of radius \(M\), with a disk constraint for each entry.
Choose a member or an unused slot at each term position, allowing repeated values and labels.
Give every nonterminal vertex a real coordinate from \([1+\eta,M]\), treating an empty interval as vacuous.
The resulting countable product is compact by diagonal extraction.
Every norm squared and every real trace comparison used in the tree is a polynomial over the rationals in a finite set of real coordinates once finitely many word and slot answers are fixed.
The same is true of squared equation errors.

At stage \(j\) use the first \(j\) normal subgroup constraints, all the constraints through depth \(j\) including normalization, and \(e_w^2\le 1/j^2,\ h_w\le1/j\) above the bottom.
Enumerate the finite choices involved at this stage and subdivide the closed real boxes by rational meshes.
Reject a box when rational interval arithmetic proves violation of some constraint on it.
Search over both stage and mesh.
Some stage is infeasible because simultaneous feasibility at every stage would give an infinite exact tree by compactness, with \(h_w\le0\).
At that stage the finite conjunction on each discrete choice has no solution in the compact boxes.
Therefore a fine enough mesh rejects every box, since otherwise a convergent sequence of centers of retained boxes would solve the conjunction by continuity and convergence of interval bounds.
This computes \(N=j,\ \delta=1/j\) for (5).
For two normal children \(h_w=0\) by cyclicity, even if the equation is inexact.

To get (6) use the same search with just the slots of \(A\), the real and imaginary parts of \(\lambda\) in the prescribed closed annulus, and word labels indexed additionally by the free group on two symbols.
Let the two symbols shift these generators by left multiplication on the indices.
Include invariance of the normal subgroup under the two shifts and their inverses, again a countable list of finite constraints.
This gives group automorphisms on the quotient.
Every actual assignment is represented by labeling all shifted slots with the corresponding translates, since the subgroup generated by all those translates is invariant.
Individual coefficients are bounded by \(\sqrt k\) in a collected presentation by the normalization, so the box of radius \(k\) in each real coordinate suffices.
At stage \(j\) require the two entries of (6) to be at most \(1/j\), squaring just the first comparison.
An exact equation with the second entry nonpositive contradicts (4).
Thus the same search halts and supplies the claimed bound.

## Current assessment

[Selected decision](#decision-reviewed-strict-gram-test)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:51 |
| status | open |
| reason | Independent verification is pending for the strict inequality, its consequences and the effective tree obstruction. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two Gram tests, automorphic applications, binary tree, uniform effective estimates. |
| argument | [Argument](#argument) | Adjoint order, specialization, arithmetic, tree expansion, polar decompositions and compact search. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Ordinary product proposal. |
| support | [C2339](Yin_C_A2339_v1.md#decision-reviewed-critical-angles) | Smooth example with equal initial factors. |
| support | [C1334](Yin_C_A1334_v1.md#decision-reviewed-balanced-products) | Earlier comparison between scalar gain and arithmetic length. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated inverse convention. |
| support | [C2293](Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Earlier finite search on word and parameter assignments. |

### Decision reviewed-strict-gram-test

| Field | Value |
| --- | --- |
| date | 2026-12-29T13:56 |
| status | proved |
| reason | The independent review verifies the growth contradiction, the two commutation assertions and the compact searches. I accept these finite support obstructions. The nonnormal case passing (4) remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two Gram tests, automorphic applications, binary tree, uniform effective estimates. |
| argument | [Argument](#argument) | Adjoint order, specialization, arithmetic, tree expansion, polar decompositions and compact search. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Ordinary product proposal. |
| support | [C2339](Yin_C_A2339_v1.md#decision-reviewed-critical-angles) | Smooth example with equal initial factors. |
| support | [C1334](Yin_C_A1334_v1.md#decision-reviewed-balanced-products) | Earlier comparison between scalar gain and arithmetic length. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated inverse convention. |
| support | [C2293](Yin_C_A2293_v1.md#decision-reviewed-cyclic-rank-gap) | Earlier finite search on word and parameter assignments. |
| review | [R2308](../audits/reviews/Yin_R_A2308_v1.md#finding) | Full independent review of (1) through (9), the finite tree and all cited interfaces. |
