---
author: Yin
---

# What scalar matrix covariances lose and what growing word spaces recover

For [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) the [covariance question of S53](../strategies/Yin_S_A0053.md#route) allows arbitrarily large Schur presentations.
We distinguish increasing the scalar matrix size over a fixed alphabet from increasing the space of words on which the metric is tested.

## Statement

Use a finite tracial von Neumann algebra with a faithful normal tracial state \(\tau\).
Use \(E_k=\mathrm{id}_{M_k}\otimes\tau\), summed trace \(\mathrm t_k=\operatorname{Tr}_k\otimes\tau\), regularized potential \(F_\epsilon\) and omitted logarithm \(P\) as in [C836](Yin_C_A0836_v1.md#inclusions).
Then the following hold.

1. For a bounded matrix \(Y\) with input width \(k\), put \(G=Y^*Y+\epsilon^2 I\).
   Take \(\epsilon>0\), or \(\epsilon=0\) with \(Y\) injective.
   Then
   \[
        \mathrm t_k\log G
          =\inf_{\substack{C>0,\ C^{-1}\text{ bounded}\\ \mathrm t_k(G C)=k}}
                     -\mathrm t_k\log C.                              \tag{1}
   \]
   Here \(C\) is bounded in the matrix von Neumann algebra.
   Restricting to \(C=C_0\otimes1\) gives \(\log\det E_k G\) for the infimum.
   It agrees with the full value exactly when \(G\) itself is a scalar matrix over the identity.
   The full infimum is attained exactly when \(G\) has bounded inverse, then uniquely at \(G^{-1}\).
2. In each of the groups
   \[
      G_1=\mathbb Z^2=\langle b,t\mid tb=bt\rangle,\qquad
      G_2=\mathrm{BS}(1,2)=\langle b,t\mid tb=b^2t\rangle
   \]
   fix an arbitrary finite word bound.
   There are faithful tracial models of the **same** group algebra with exactly the regular ranks on **all** matrices over \(\mathbb C G_i\) and exactly the regular moments through that bound, for which \(P(1-b)\) takes positive values, finite values arbitrarily far below zero, and \(-\infty\).
   At the regular point \(P(1-b)=0\).
   In particular the entire rank point, the abstract presentation and all the expected Gram matrices of pencils of arbitrary size on any fixed finite word alphabet, with arbitrary scalar row metrics, do not determine the omitted logarithm.
3. On the regular point of either group the following optimized upper bound is exactly \(\frac12\log 2\).
   Allow any square block matrix
   \[
       S=\begin{pmatrix}D&C\\-B&A\end{pmatrix}
          =S_0+S_b b+S_t t,\qquad
          A+BD^{-1}C=1-b,                                           \tag{2}
   \]
   with scalar final block size one and unitriangular \(D\) in the given alphabet, possibly empty.
   For each such \(S\) of size \(l\) and arbitrary scalar positive definite row metric \(H\) take
   \[
       \tfrac12\left(\log\det E_l(S^*(H\otimes1)S)-\log\det H\right).
                                                                        \tag{3}
   \]
   The infimum over both choices has the indicated positive gap from the regular logarithm.
   For any fixed finite word alphabet, including inverses, and arbitrary Schur realizations with a unitriangular pivot and actual identity of the Schur expression in the group algebra, the gap remains strictly positive whenever the family is nonempty.
   Explicitly the bound is at least \(\log(\sqrt3)/N\) for the odd \(N\) chosen in the proof for the finite alphabet.
   In particular \(N=3\) suffices for \(\{1,b^{\pm1},t^{\pm1}\}\).
4. For any bounded matrix \(Y\) over a finitely generated tracial \(*\)-algebra the [word space formula](#a-decreasing-sequence-of-finite-matrix-bounds) (5) recovers \(F_\epsilon(Y)\) by a decreasing sequence of finite scalar matrix bounds starting at the restricted covariance value divided by two.
   Formula (6) gives the nullity and the omitted logarithm, including singular matrices.
   The subspaces used here are invariant under invertible linear recombination of the generators after adjoining their adjoints.

## Argument

### Equality in the scalar bound

The positive operator \(G\) is injective, so \(E_kG\) is a positive definite complex matrix by faithfulness.
For bounded positive \(C\) with bounded inverse one has
\[
  \mathrm t_k\log(C^{1/2}G C^{1/2})
              =\mathrm t_k\log G+\mathrm t_k\log C .
\]
For \(G\) bounded below this follows by differentiating along \(C^{s/2}G C^{s/2}\) with [the positive trace derivative](Yin_C_A0832_v1.md#relative-logarithms).
In general replace \(G\) by \(G+\eta I\) and let \(\eta\downarrow0\).
The congruence regularization adds \(\eta C\), squeezed between scalar regularizations by the two bounds on \(C\), so the assertion follows by operator monotonicity of the logarithm and the scalar spectral integral.
The sum is well defined since \(\mathrm t_k\log C\) is finite.
Under the trace constraint the left side is at most zero by \(\log x\le x-1\).
Equality holds exactly for \(C^{1/2}G C^{1/2}=I\) by faithfulness.
Taking
\[
        C_\eta=\frac{k(G+\eta I)^{-1}}
                        {\mathrm t_k(G(G+\eta I)^{-1})}
\]
gives (1), since the normalizing scalar tends to one and the regularized trace logarithm tends to the given integral.
This covers also \(-\infty\).
The same argument for \(E_kG\) gives the scalar infimum, attained at \((E_k G)^{-1}\).
The equality and attainment criteria follow.

### Several laws at one division rank

For \(G_1\) use the Laurent algebra of \(b\) as base with the identity action.
For \(G_2\) take the same base with the endomorphism \(b\mapsto b^2\).
Start with any nonatomic probability measure \(\mu\) of full support on the circle, invariant under squaring.
Give the base the trace of integration against \(\mu\) and use the canonical cyclic or ascending trace on the extension.
By [C836](Yin_C_A0836_v1.md#the-ascending-algebra-and-the-two-windows) the resulting tracial representation is faithful.
All base ranks are generic Laurent ranks since the exceptional set is finite for each matrix by its minors.
The extension rank at every matrix is given by the same two-window computation, independent of \(\mu\).
For Haar measure this is the regular trace and the rank is integral by the rank-interval stabilization in C836.
The traces of all words of nonzero height vanish.
Every height-zero word is conjugate by a power of \(t\) to \(b^j\) for some integer \(j\), using the direct limit in C836.
It is nonidentity exactly when \(j\ne0\).

Now replace \(\mu\) by the law \(\mu^{[N]}\) obtained by taking a uniformly chosen \(N\)-th root of a variable of law \(\mu\), for odd \(N\).
This preserves full support and absence of atoms, and commutes with squaring since squaring permutes the corresponding roots bijectively.
All its Fourier coefficients at nonzero indices not divisible by \(N\) vanish.
Choose \(N\) larger than the finitely many absolute nonzero exponents needed for the word bound.
This gives every prescribed finite comparison to regular moments.
For products \(x^*y\) from \(\{1,b^{\pm1},t^{\pm1}\}\) the only nontrivial exponents needed have absolute value at most two.
The product formula over roots gives
\[
     P_{\mu^{[N]}}(1-b)=\frac1N\int\log|1-z|\,d\mu(z) .              \tag{4}
\]
The integrands are bounded above, so the formula extends to infinite negative integrals.
For Haar measure the value is zero by the circle integral in [C839](Yin_C_A0839_v1.md#necessary-qualifications-and-differential-maps).

Use the binary expansion \(x=0.X_1 X_2\cdots\) and \(z=e^{2\pi i x}\).
Stationary binary processes below give doubling-invariant laws.
Their positive transition probabilities give full support, and geometric decay of the probability of any given string gives absence of atoms for each fixed process.
Let \(L\) be the length of the initial run of equal digits.
Except at the null binary ambiguities,
\[
                 2^{-L-1}\le\operatorname{dist}(x,\mathbb Z)\le2^{-L}.
\]
Thus \(\log|1-z|=-L\log2+O(1)\) with an absolute constant.
For independent digits of probability \(p\in(0,1)\) of one, the expectation of \(L\) is finite, and tends to infinity as \(p\downarrow0\), already from the initial zeros.
Mix these laws at \(p=2^{-2j}\) with weights \(2^{-j}\), \(j\ge1\).
The resulting nonatomic full-support law is still invariant and gives \(-\infty\) in (4).

Conversely take a symmetric stationary binary Markov chain starting with a fair digit and repeating its previous digit with probability \(\eta\in(0,1/2]\).
The tails \(\mathbb P(L\ge l)=\eta^{l-1}\) control the logarithm uniformly.
As \(\eta\downarrow0\) the law tends weakly to the two alternating strings, at \(1/3,2/3\).
By the tail bound its integral tends to \(\log\sqrt3\).
This proves all the claimed variations without changing any matrix rank or the chosen initial moments.

### What changes under a Schur presentation

For any finite word alphabet take the bound high enough to include the products \(x^*y\) of all its letters.
Then all expectations in (3) agree at every size and every \(H\) in the preceding models.
The relation ideal is fixed because all realizations are faithful.
Any algebraic Schur identity with a unitriangular pivot therefore holds simultaneously.
In each model the Schur block \(1-b\) is injective, so \(S\) is injective.
The pivot has zero logarithm by triangular trace differentiation.
[The Schur formula in C838](Yin_C_A0838_v1.md#general-gluing-along-a-boundedly-invertible-pivot) gives \(P(S)=P(1-b)\), with zero kernel corrections.
The same is true after multiplying by \(H^{1/2}\) on the left and subtracting \(\frac12\log\det H\), by applying the congruence calculation of (1) on the output side and matching the two nonzero singular laws.
Equation (1) makes (3) an upper bound on this value in every model.
Letting \(\eta\downarrow0\) in the Markov construction gives the asserted lower bound on (3).

For the smaller alphabet of (2) we can compute the infimum exactly.
On the positive monoid algebra the substitution \(t\mapsto0,\ b\mapsto z\) is well defined as a map to \(\mathbb C[z]\).
Indeed all terms of positive height form an ideal in this algebra, and height zero consists of polynomials in the infinite-order \(b\).
The inverse of a unitriangular pivot stays over that monoid algebra.
Consequently
\(\det(S_0+zS_b)=1-z\)
by ordinary commutative Schur elimination.
In particular \(\det S_0=1\) and \(Z=S_0^{-1}S_b\) has eigenvalue \(-1\).
By orthogonality the Gram matrix at the regular trace is
\[
 S_0^* H S_0+S_b^* H S_b+S_t^* H S_t\ \ge\ H_0+Z^*H_0 Z,
 \qquad H_0=S_0^* H S_0.
\]
After dividing its determinant by \(\det H_0=\det H\), the lower bound is
\(\det(I+Z_0^*Z_0)\), \(Z_0=H_0^{1/2} Z H_0^{-1/2}\).
The norm of \(Z_0\) is at least one by the eigenvalue.
So this determinant is at least two, and \(S=1-b\) attains it.

One should distinguish direct adjunction of a singular relation matrix from (2).
For block sums the expected Gram splits at the Euclidean metric at every positive regularization and the scalar covariance logarithms add.
Subtracting the auxiliary scalar logarithm leaves precisely the original one.
If instead one adds a block evaluating to zero, its positive-scale contribution is exactly its input width times \(\log\epsilon\).
At scale zero a raw unrestricted optimizer for a singular expected Gram can diverge without representing the omitted logarithm.
The comparisons at fixed finite alphabet above apply to all rules using only those scalar covariances and the abstract rank point, including all relation blocks within that alphabet.
No claim is made for unspecified subtractions depending on additional tracial data.

### A decreasing sequence of finite matrix bounds

Write \(H=L^2(W^*(X),\tau)\) and let \(\mathcal V_m\subseteq H\) be the span of words in \(X,X^*\) of length at most \(m\), applied to the trace vector \(\Omega\), with the empty word included.
Let \(P_m\) project onto \(\mathcal V_m^k\) in \(H^k\), and \(J:\mathbb C^k\to H^k\) place \(\Omega\) in the corresponding coordinate.
Set \(B=Y^*Y\) and \(B_m=P_m B P_m|_{\mathcal V_m^k}\).
All compressions are ordinary finite matrices computed by the word moment Gram matrices and the mixed moments of \(B\), discarding the zero subspace of each Gram matrix.
The spaces are unchanged under the invertible generator changes in A1, since both alphabets linearly span each other including adjoints.

For fixed \(\epsilon>0\) one has
\[
  H_m(\epsilon)=\tfrac12\operatorname{Tr}_k
           J^*\log(B_m+\epsilon^2 I)J
             \ \downarrow\ F_\epsilon(Y) .                            \tag{5}
\]
Indeed [the logarithmic compression inequality](Yin_C_A0836_v1.md#opposite-bounds-from-the-two-windows) gives both the order and the lower bound.
Each compression is positive semidefinite of norm at most \(\|B\|\).
Polynomial approximation gives the limit since \(P_m\to I\) strongly and the trace vectors compute \(\mathrm t_k\).
Equivalently if the entries of \(B\) have word length at most \(d\), take \(d\ge1\).
Then \(B^jJ\) and \(B_m^jJ\) agree when \(jd\le m\).
For \(K\ge\|B\|\) with \(K>0\), rescaling by \(K+\epsilon^2\) in the logarithm series bounds the difference in (5) by
\[
                  k\sum_{j>\lfloor m/d\rfloor}
                         \frac{(K/(K+\epsilon^2))^j}{j}.
\]
The term at \(m=0\) is exactly \(\frac12\log\det E_k(B+\epsilon^2 I)\).

The compression inequality for a positive inverse and the same approximation give
\[
 \begin{split}
 \nu(Y)&=\inf_{\epsilon>0}\ \sup_m
           \operatorname{Tr}_k J^* \epsilon^2(B_m+\epsilon^2 I)^{-1}J,\\
 P(Y)&=\inf_{\epsilon>0,\ m\ge0}\big(H_m(\epsilon)-\nu(Y)\log\epsilon\big).
 \end{split}                                                         \tag{6}
\]
The inverse compressed forms increase to the full one at each fixed \(\epsilon\), by restriction of the inverse quadratic variational problem to the increasing subspaces.
Their limit decreases to the kernel trace as \(\epsilon\downarrow0\).
For the second identity first use (5) and then decrease the scale on the positive spectrum.
The order of the infimum and supremum for the first formula cannot in general be exchanged by this reasoning.
At zero an exact polynomial kernel and a Hilbert space kernel are different tests.

In fact the following exact criterion holds at every positive scale.
Equality at a finite level \(m\) in (5) holds precisely when each \(B^j J\) has range in \(\mathcal V_m^k\), for all \(j\ge0\).
For necessity use the integral formula for the logarithm in the compression proof.
The nonnegative difference equals half the integral over \(t\ge0\) of
\[
   \operatorname{Tr}_k J^*
     \left((B+(\epsilon^2+t)I)^{-1}
                     -(B_m+(\epsilon^2+t)I)^{-1}\right)J ,
\]
where the second inverse is extended by zero.
Its continuous integrand is nonnegative by the same quadratic variational comparison.
Equality forces each coordinate optimizer for the full inverse to lie in the compressed space, by strict concavity of that quadratic maximization.
Thus \((B+(\epsilon^2+t)I)^{-1}J\) has range there for all \(t\).
Expanding at large \(t\) and projecting orthogonally to the space shows that every coefficient \(B^jJ\) has the required property.
Sufficiency follows by taking polynomials and passing to the logarithm.

Consequently equality at **some** finite level occurs exactly when \(B\) has finite spectrum.
Indeed finitely many dimensions give a nonzero scalar polynomial \(p\) with \(p(B)J=0\), and hence \(p(B)=0\) by faithfulness on the coordinate trace vectors.
Conversely a finite spectrum makes powers linear combinations of finitely many powers by interpolation, and each of those has finite word length.
This criterion concerns (5), not arbitrary procedures exploiting the known law.
For \(Y=1-b\) the regular \(B\) has interval spectrum, so the improvement from the initial scalar value to the actual answer is a genuine limit.

## Current assessment

[Selected decision](#decision-reviewed-covariance)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:36 |
| status | open |
| reason | The scalar bound, tracial alternatives, exact Schur infimum and finite stopping criterion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed alphabets with all ranks, the covariance infima, word compression formulas and equality cases. |
| argument | [Argument](#argument) | Trace convexity, invariant binary laws, monoid specialization, and compressed inverses and logarithms. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Positive trace differentiation for bounded inverses. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Logarithmic compression, tracial ascending models and the rank determination by the coefficient matrices. |
| dependency | [C838](Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | The Schur correction in the full-rank case. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Circle integral and the scaling model. |
| support | [HP03](../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Operator Jensen inequality in Theorem 2.1(ii), used via the direct integral proof of C836. |

### Decision reviewed-covariance

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:45 |
| status | proved |
| reason | The scalar dual and growing word spaces give sharp bounds at different levels. The examples on both groups show why arbitrary matrix size over a fixed alphabet and the whole rank point cannot replace growing word spaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed alphabets with all ranks, the covariance infima, word compression formulas and equality cases. |
| argument | [Argument](#argument) | Trace convexity, invariant binary laws, monoid specialization, and compressed inverses and logarithms. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Positive trace differentiation for bounded inverses. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Logarithmic compression, tracial ascending models and the rank determination by the coefficient matrices. |
| dependency | [C838](Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | The Schur correction in the full-rank case. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Circle integral and the scaling model. |
| support | [HP03](../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Operator Jensen inequality in Theorem 2.1(ii), used via the direct integral proof of C836. |
| review | [R801](../audits/reviews/Yin_R_A0801_v1.md#finding) | Independent review of all four assertions, including the scope of the comparison laws, the equality cases, the order of limits and the supporting inputs. |
