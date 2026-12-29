---
author: Yin
---

# Preserving the determinant sign under Fourier restrictions and limits

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin.
The finite models in [C2396](Yin_C_A2396_v1.md#statement) detect individual coefficients by selecting the same random sites at the input and the output.
One can keep a possibly nonsofic group in the coefficients, where finite lattice counting no longer applies.
The substitute is a cost for a whole matrix of rational expressions.
Its change on taking an inverse accounts for the singular logarithm that can escape in the finite models.

## Statement

For a discrete group \(G\) use the affiliated algebra of the left regular representation, regular probability trace \(\tau\) summed on matrix diagonals as \(\mathrm t\), and
\[
  L(T)=\mathrm t\log(I+|T|),\qquad
  \mathcal P(T)=\int_{(0,\infty)}\log s\,d\mu_T(s),\qquad
  \mu_T(B)=\mathrm t\mathbf1_B(|T|).
\]
Work with rectangular matrices with \(L(T)<\infty\), allowing \(\mathcal P(T)=-\infty\) initially.
Write \(T^\dagger\) for the affiliated inverse between the supports extended by zero.
Convergence for \(L\) means \(L(T_i-T)\to0\).
For \(H\le G\) use \(E_H\) on trace integrable entries to retain exactly the group coefficients in \(H\).

Assume \(D(G)\), meaning \(\mathcal P(T)\ge0\) on all square matrices over \(\mathbb ZG\).
There are rings \(\mathcal B(G)\) of affiliated operators for **all** such groups, with the following simultaneous properties.

1. They contain \(\mathbb ZG\), are closed under adjoints and limits for \(L\), and respect injective group homomorphisms between groups satisfying the sign.
   Every finite matrix over \(\mathcal B(G)\) satisfies
   \[
                         0\le\mathcal P(T)<\infty.                  \tag{1}
   \]
   Whenever \(\mathcal P(T)=0\), all entries of \(T^\dagger\) belong to \(\mathcal B(G)\).
   For fixed matrix sizes, convergence for \(L\) in these rings implies convergence of the regular ranks.

2. For every sofic group \(Q\) the product \(G\times Q\) satisfies \(D\) and
   \[
      X\in\mathcal B(G\times Q),\quad \mathrm t|X|<\infty
                     \quad\Longrightarrow\quad
      E_{G\times\{1\}} X\in\mathcal B(G),                            \tag{2}
   \]
   identifying the subgroup with \(G\).
   More generally, suppose
   \[
        X=Y+\sum_{j=0}^k Z_j u_j\in\mathcal B(G\times Q),
          \qquad \mathrm t|Y|<\infty ,
   \]
   where the \(u_j\in Q\) are distinct with \(u_0=1\) and each \(Z_j\) is arbitrary affiliated over \(G\).
   Then \(Z_0+E_{G\times\{1\}}Y\in\mathcal B(G)\).
   In particular the intersection of \(\mathcal B(G\times Q)\) with the affiliated algebra of the first factor is exactly \(\mathcal B(G)\), even for nonintegrable elements.

3. For every homomorphism \(\pi:G\to Q\) into a sofic group and \(H=\ker\pi\),
   \[
      X\in\mathcal B(G),\quad \mathrm t|X|<\infty
                       \quad\Longrightarrow\quad
                      E_H X\in\mathcal B(G).                         \tag{3}
   \]
   One can likewise separate the terms of a finite sum on distinct right cosets of \(H\) with arbitrary affiliated coefficients on \(H\), even in the presence of a trace integrable remainder.
   Each recovered coset term includes the corresponding coset restriction of the remainder.
   The operations above can be iterated.
   For trace integrable \(X\), if a coefficient is isolated from the rest of its Fourier support by such a map, that coefficient is an integer.
   The map may be different for different coefficients.
   If they are all so isolated then \(X\in\mathbb ZG\).
   In particular
   \[
             \mathcal B(Q)\cap L^1=\mathbb ZQ\qquad(Q\text{ sofic}).   \tag{4}
   \]

4. For torsion-free \(G\), a matrix over \(\mathcal B(G)\) with \(\mathcal P(T)=0\) has coordinate kernel and image, taking closure of the image.
   Thus after removing the zero rows and columns the remaining matrix is square and invertible in the affiliated algebra.
   In particular a scalar contraction in \(\mathcal B(G)\) is zero or unitary.

These statements use no assertion of \(D\) for torsion-free groups in general.
For (3) the sign is needed on \(G\) alone.
Membership on the right is asserted in the original group, with no assertion of descent to the ring for \(H\) in that formula.

## Argument

### Singular counts

Use the [affiliated operations and coset inclusions of C764](Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions).
In matrix approximations below \(\mathrm t\) is divided by the number of copies of the original coordinates, with the same division in \(L,\mathcal P\) and the singular counts \(d_T(s)=\mu_T((s,\infty))\).
The mass of the full input stays bounded for each fixed shape.
We detail the convergence facts that will also be used for unbounded variables.

For positive \(s,t\),
\[
 d_{X+Y}(s+t)\le d_X(s)+d_Y(t),\qquad
 d_{XY}(st)\le d_X(s)+d_Y(t).                                      \tag{5}
\]
Indeed use the intersection of the subspaces below the two cutoffs for the sum.
For the product intersect the subspace below \(t\) for \(Y\) with the preimage of that below \(s\) for \(X\).
The codimension lost in the preimage is at most \(d_X(s)\) by polar decomposition.
The bounds follow by intersection with the part above the claimed threshold.
Compression by contractions can only decrease each upper count.
Adjoints have the same counts.
These arguments also apply to differences of rank at most \(\delta\), giving
\(\left|d_X(s)-d_Y(s)\right|\le\delta\) when the rank of \(X-Y\) is at most \(\delta\).

Integration of the counts gives
\[
 \begin{split}
       L(X+Y)&\le 2(L(X)+L(Y)),\\
       b_{2K}(X+Y)&\le b_K(X)+b_K(Y),\\
       b_{K^2}(XY)&\le 2(b_K(X)+b_K(Y)),\qquad
       b_K(T)=\int_K^\infty d_T(s)\,\frac{ds}{s}.                  \tag{6}
 \end{split}
\]
In particular finiteness of \(L\) is stable under addition and multiplication.
Convergence in measure means that all positive upper counts of differences tend to zero.
It passes to sums, adjoints and products of convergent sequences by (5), using uniform smallness of the counts at large thresholds.
The same reasoning applies to pairs of sequences with differences tending to zero and with that uniform smallness.
If the reference is a fixed matrix, possibly repeated on the diagonal, convergence in measure implies weak convergence of singular measures, by applying (5) with an arbitrarily small shift in threshold at continuity points.

Convergence for \(L\) is equivalent to convergence in measure together with
\[
                       \lim_{K\to\infty}\limsup_i b_K(T_i)=0.       \tag{7}
\]
Indeed \(L\) dominates the measure tests after multiplication by the reciprocal of \(\log(1+s)\).
The second line of (6) transfers (7) between the sequence and the differences from the fixed limit.
On the differences use bounded truncation and the fact that the part of \(\log(1+s)\) exceeding \(\log(1+K)\) is at most \(\log_+(s/K)\).
This also proves convergence of \(L(T_i)\) and of the positive logarithms \(b_1(T_i)\) under convergence for \(L\).
Thus the operations just listed preserve convergence for \(L\), by (6).

### The ring over one group

Use expressions in rectangular integral matrices with sums, products, adjoints, and generalized inverses.
Allow coordinate selections by integral matrices.
For an expression evaluating to \(T\) use the following nonnegative cost \(a\), dependent on the expression.
Use zero at an integral matrix, preserve the cost on taking adjoints, and set
\[
 \begin{split}
   a(S+T)&=a(S)+a(T),\\
   a(ST)&=2(a(S)+a(T)),\\
   a(T^\dagger)&=2(a(T)+\mathcal P(T)).
 \end{split}                                                         \tag{8}
\]
Use the original summed trace in actual costs, or divide every cost by the same number of copies when normalizing traces.
The factor two on multiplication accommodates the last estimate of (6).
The logarithms are finite by [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), since every expression is over the actual rational star-regular closure.
For any [height of C676](Yin_C_A0676_v1.md#statement), use the graph cost \(q\) of [C2401 (3)](Yin_C_A2401_v1.md#statement).
Those results give by induction
\[
     0\le q(T)\le a(T),\qquad
     h(\ker T)+h(\operatorname{im}T)\le a(T)+\mathcal P(T).           \tag{9}
\]
In particular every cost in (8) is nonnegative.

Call a matrix \(X\) with \(L(X)<\infty\) admissible if there are integers \(m_i\ge1\) and expressions \(T_i\) of the shape of \(I_{m_i}\otimes X\) with
\[
      \frac{a(T_i)}{m_i}\longrightarrow0,\qquad
      \frac{L(T_i-I_{m_i}\otimes X)}{m_i}\longrightarrow0 ,           \tag{10}
\]
here using unnormalized numerators.
Let \(\mathcal B(G)\) consist of the admissible scalar operators.
Copying a whole expression on the diagonal by repeating every leaf \(m\) times multiplies the cost by \(m\).
Thus finitely many approximations can always use common multiplicities.
Equations (6), (8) and (10) imply closure under sums, products and adjoints.
They also give closure under limits for \(L\) by choosing one approximation for each member of a converging sequence with both errors at most the reciprocal of its index, and using the first estimate of (6).
As integral coordinate embeddings and selections have zero cost, the admissible matrices are exactly those with all entries admissible.
An injective group homomorphism preserves all costs and errors by decomposition over subgroup cosets.

Use traces divided by \(m_i\) in the following limit argument.
For \(T_i\) as in (10), the positive logarithms converge to \(b_1(X)\).
The negative logarithmic integrals on the positive spectrum are bounded by \(b_1(T_i)+a(T_i)\) by (9) in this normalization.
Consequently the masses of \((0,\epsilon)\) are uniformly small as \(\epsilon\downarrow0\).
Weak convergence now gives convergence of the zero masses by continuous cutoff and hence of ranks.
By truncating the negative logarithm and removing the known zero masses,
\[
                 \mathcal P(X)\ge\limsup_i\mathcal P(T_i)\ge0.       \tag{11}
\]
This proves (1).
The same small mass argument gives rank convergence under convergence for \(L\) of admissible matrices, using (1) directly.

If \(\mathcal P(X)=0\), the negative logarithmic integrals converge as well, so for \(T_i^\dagger\) we have (7) by subtracting the truncated negative logarithms.
The inverses converge in measure to the repeated \(X^\dagger\).
For details, on the bounded regularizations \(T^*(TT^*+\delta I)^{-1}\), with \(\delta>0\), use (5) and the resolvent identity for the inverses of norm at most \(1/\delta\).
Off the part with singular values in \((0,\epsilon)\) these regularizations differ from \(T^\dagger\) by at most \(\delta/\epsilon^3\) in operator norm.
The excluded ranks tend uniformly to zero with \(\epsilon\).
Thus (7) gives convergence for \(L\) and (8) gives vanishing normalized cost.
This proves the inverse assertion.

### Passing an expression through permutation models

For \(J\) satisfying \(D(J)\) and \(Q\) sofic, [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) gives \(D(J\times Q)\).
We will take \(J=G\).
In a **fixed** expression over \(J\times Q\), use finite permutation models of the finitely generated subgroup of \(Q\) containing all labels.
Use the [word tests of C974](Yin_C_A0974_v1.md#models-and-measurements), repeating copies to make model sizes \(N\to\infty\).
Choose words for the labels, taking the identity word at \(1\), and use a left action of the free group by inverting a right action.
Replace \((g,u)\) by \(g\) times the permutation for \(u\), using adjoints for inverse operations on the unitaries.
Evaluate the expression on these matrices over \(J\), including taking the actual generalized inverses.
Denote the result by \(T_N\) and divide costs and traces by \(N\).
For auxiliary integral group polynomials the same rule applies and for comparison polynomials we can also use complex coefficients.

We need the following two facts.

* The singular measures of each expression converge weakly to the singular measure on \(J\times Q\), with convergence of the ranks.
* After passing to a subsequence on which the costs, positive logarithms and omitted-zero logarithms converge for every subexpression, we have
  \[
               a_*(T)+e(T)\le a(T),\quad
               a_*(T)=\lim_N a(T_N),\quad
               e(T)=\lim_N b_1(T_N)-b_1(T)\ge0.                    \tag{12}
  \]
  Such a subsequence always exists.
  The same excess \(e(T)\) is \(\lim_N L(T_N)-L(T)\) and \(\lim_{K\to\infty}\lim_N b_K(T_N)\), by bounded continuous differences and weak convergence.

Here are the details.
First, normalized costs and both logarithmic integrals on the positive spectrum are bounded separately in absolute value at each node.
This follows by induction from (6) at \(K=1\), (8) and (9), starting with the uniform norm bounds at the integral leaves.
In particular the positive masses below \(\epsilon\) tend uniformly to zero as \(\epsilon\downarrow0\), as in (11).

Moments of bounded group polynomials converge by the permutation word tests, since the trace of each monomial is the product of the group trace over \(J\) and the normalized number of fixed points.
In a fixed expression every generalized inverse can be replaced by a bounded continuous regularization to within arbitrarily small error in measure, uniformly in the models and in the limit.
For \(D^\dagger\) use \(D^*(DD^*+\delta I)^{-1}\) as above.
Make the replacements from the outside inward.
For previously fixed regularizations, small changes in the input in measure give small changes of their outputs in measure.
Indeed the off-diagonal blocks of
\[
      \tfrac12\big((B+i\sqrt\delta I)^{-1}+(B-i\sqrt\delta I)^{-1}\big),
      \qquad B=\begin{pmatrix}0&D\\D^*&0\end{pmatrix},
\]
are the regularization and its adjoint.
Use the resolvent identity with the uniform bounds \(1/\sqrt\delta\).
For sums and products use (5), since the unchanged terms have uniformly small counts at large thresholds by the bounded positive logarithmic integrals or the fixed regularizations.
Hence at each of the finitely many replacements we may make the final change arbitrarily small in measure.

With all regularizations fixed, every operation now has bounded inputs and outputs, uniformly in \(N\).
Uniform polynomial approximation of continuous functions on compact real intervals and the moment comparison give weak convergence of singular measures for these regularized expressions.
The measure errors allow removal of the regularizations by (5), proving weak convergence for the original expressions.
As before, control at zero then gives rank convergence.
This argument also gives weak convergence for the difference between an expression and any fixed complex comparison polynomial, without needing a bound near zero for that difference.

Pass to the subsequence just described.
For (12) the base case has no excess.
By (6) the excess is subadditive under sums, and under products it is at most twice the sum of the two excesses.
Adjoints preserve the excess.
For an inverse, positive and negative logarithms exchange places, so
\[
 e(T^\dagger)=e(T)+\mathcal P(T)-\lim_N\mathcal P(T_N).
\]
Since \(e(T^\dagger)\ge0\), (8) gives
\[
 a_*(T^\dagger)+e(T^\dagger)
 \le a_*(T^\dagger)+2e(T^\dagger)
 =2\big(a_*(T)+e(T)+\mathcal P(T)\big)\le a(T^\dagger).
\]
This completes (12).
For a difference \(T-A\) with a fixed comparison polynomial \(A\), \(e(T-A)=e(T)\) by the sum estimates in both directions and boundedness of \(A_N\).
In particular, for \(K\ge1\),
\[
 \lim_N b_K(T_N-A_N)=b_K(T-A)+e(T).                                  \tag{13}
\]
Indeed the upper and lower excess bounds obtained using (6) hold for every further convergent subsequence of the bounded positive logarithmic integrals.

### Extracting a coefficient over the first group

We prove the stronger version of (2).
By [C2358 (2)](Yin_C_A2358_v1.md#statement) for the finite sum \(X-Y\), every \(Z_j\) has finite \(L\).
Fourier restriction \(E_J\) to \(J=J\times\{1\}\) is contractive in trace norm.
Indeed for group polynomials test the trace norm by the trace pairing with contractions in the subgroup algebra, using the polar part there to attain it.
In the pairing with such contractions the discarded labels contribute zero.
Polynomials are dense in trace norm by bounded truncation and then approximation in trace Hilbert norm.
They are likewise dense for \(L\) on its finite domain by truncating the logarithmic integral first.
These statements also hold in the first factor alone.

Fix \(0<\epsilon<1\).
First approximate \(Y\) in trace norm with error at most \(\epsilon\) by a complex group polynomial \(A\).
Collect all the nonidentity \(Q\)-labels in \(A\) and in the list of the \(u_j\) into a set of size \(d\).
Set \(p=1/(4(d+1))\).
The model will only have to avoid these finitely many labels.
Fix \(K\ge1/p\).

Now choose complex group polynomials \(B_j\) in \(J\) approximating the \(Z_j\) for \(L\), and put
\[
           B=A+\sum_j B_j u_j,\qquad B_0'=E_J A+B_0.
\]
We may make \(L(B_0-Z_0)\) and \(L(\sum_j(B_j-Z_j)u_j)\) arbitrarily small without changing \(p\).
Choose an expression \(T\) over \(J\times Q\) with multiplicity \(m\) in (10) for \(X\).
The error \(L(T-I_m\otimes X)/m\) and the cost \(a(T)/m\) may also be arbitrarily small.
In particular, writing \(W=T-I_m\otimes B\), we can ensure
\[
   \frac{\mathrm t\min(|W|,K^2)}m\le 3\epsilon,\qquad
   \frac{b_K(W)}m\le 3p\epsilon,\qquad
   \frac{a(T)}m\le p\epsilon,\qquad L(B_0-Z_0)\le\epsilon .          \tag{14}
\]
To see this, \(W\) is as close as desired for normalized \(L\) to \(I_m\otimes(Y-A)\).
The first two test integrals in (14) are continuous at that repeated target by weak convergence and (7).
At the target the respective normalized bounds are \(\epsilon\) and \(\epsilon/K\), since \(\log_+(s/K)\le s/K\).

Keep \(m,T,B\) fixed, take permutation models as above and use the subsequence of (12).
For all sufficiently large \(N\), by weak convergence, (12) and (13),
\[
 \frac{\mathrm t\min(|W_N|,K^2)}{Nm}\le 4\epsilon,\qquad
 \frac{b_K(W_N)}{Nm}\le 5p\epsilon,\qquad
 \frac{a(T_N)}{Nm}\le 2p\epsilon .                                   \tag{15}
\]
Here and through the sampling argument the numerators again use original summed traces and costs, without any division.

Exclude the \(o(N)\) fixed sites of the \(d\) nonidentity permutations.
Sample each remaining site independently with probability \(p\).
For each of those permutations delete a sampled site if its image was also sampled.
The final set \(S\) has
\[
        \mathbb E |S|\ge p(N-o(N))-d Np^2\ge pN/2,
        \qquad \mathbb P(x\in S)\le p .
\]
On the coordinates above \(S\), using all \(m\) copies, the principal restriction of the comparison matrix \(I_m\otimes B_N\) is exactly the repetition of \(B_0'\).
Denote the corresponding restriction of any matrix by a subscript \(S\), reordering coordinates as needed.

Split \(W_N=U+V\) by clipping singular values at \(K^2\) in its polar decomposition.
Then
\[
           \mathrm t|U|\le4Nm\epsilon,\qquad
             L(V)\le 3 b_K(W_N)\le 15Nmp\epsilon ,
\]
since \(\log(1+s)\le3\log(s/K)\) for \(s>K^2,\ K\ge4\).
The trace norm satisfies
\[
   \mathrm t |U_S|
    \le \tfrac12\mathrm t\big((|U|)_S+(|U^*|)_S\big).
\]
Indeed factor \(U\) into the two square roots and the polar partial isometry, then apply trace Cauchy–Schwarz to the compressed factors using a contraction to test the trace norm.
Consequently
\[
   \mathbb E L((W_N)_S)
       \le 2p\,\mathrm t|U|+2 L(V)\le38Nmp\epsilon .
\]
This uses just the one-site probability bound for \(U\) and contractivity of compression on every singular count for \(V\).
The expression for \((T_N)_S\) has cost at most \(4a(T_N)\) by the two integral coordinate maps in (8).
The expected sum of this cost and the logarithmic error is therefore at most \(46Nmp\epsilon\).
Comparison with \(m\mathbb E|S|\) gives a nonempty choice with that sum divided by \(m|S|\) at most \(92\epsilon\).
For an empty choice use zero contribution.

We have thus approximated repetitions of \(B_0'\) with this normalized cost and error.
Also
\[
                  L(B_0'-Z_0-E_JY)\le4\epsilon
\]
by (6), (14) and trace norm contractivity.
Letting \(\epsilon\downarrow0\) proves admissibility of \(Z_0+E_JY\), as required.
In particular (2) holds and the asserted intersection follows by taking just one coefficient with \(Y=0\) and using the first-factor inclusion for the converse.

### General homomorphisms

Embed \(G\) in \(G\times Q\) by \(g\mapsto(g,\pi(g))\).
Then (2) preserves the coefficients in \(H=\ker\pi\), giving (3) by (10) and the embedding property.
This identification for \(L^1\) follows first for group polynomials and then by trace norm continuity.
For a finite sum \(\sum_j f_j g_j\) on distinct right cosets with \(f_j\) affiliated over \(H\), the embedded terms are \(Z_j u_j\) with \(Z_j=f_j g_j\) in the first factor and \(u_j=\pi(g_j)\) in the second.
Right translation before extraction accesses each coset.
The same reasoning includes the integrable remainder.

All members of \(\mathcal B(G)\) are fixed under conjugation in the group basis by (10), since this holds at the leaves, is preserved by all expression operations, and conjugation preserves singular counts.
For a scalar multiple of the identity in this ring the scalar is therefore real.
Subtracting the nearest integer and applying (1) shows it is integral.
Thus a singleton in a fiber of the support gives an integral coefficient by (3) and translation.
Fourier coefficients of an integrable entry vanish at infinity by trace norm approximation with polynomials.
If all coefficients are integers they have finite support.
They determine the entry since it defines a normal functional and the group ring is weak-star dense.
This proves the coefficient assertions and (4), taking \(J\) trivial in the product sign and using the identity homomorphism in (3).

### Zero logarithm in a torsion-free group

If \(T\) has logarithm zero, its support projections belong to the matrix ring by the inverse assertion.
Consider any matrix projection over \(\mathcal B(G)\).
In fact each diagonal entry \(D\) is a positive contraction and (1) forces it to be a projection, since the logarithm is strictly negative on \((0,1)\).
Then the projection equation on the diagonal forces every off-diagonal entry to be zero.

It remains to show that a scalar projection \(P\) in \(\mathcal B(G)\) is zero or one.
Use (10) for \(P\), and write \(P_i\) for the projection on the image of \(T_i\).
This projection is over the actual rational star-regular closure.
By the inverse argument \(P_i=T_i T_i^\dagger\) converges in measure to the repetition of \(P\).
By (9) and (11), \(h(P_i)/m_i\to0\) in original traces.

Fix an infinite-order element \(g\), and write \(g_i=I_{m_i}\otimes g\).
Use [C2401 (4)](Yin_C_A2401_v1.md#a-bound-for-contractions) on \(P_i g_i\) with invariant space \(\operatorname{im}P_i\).
It has no unit modulus eigenvalue, since equality of norms would give such an eigenvalue for \(g_i\).
It has graph cost at most \(2h(P_i)\) by the [projection estimate in C2401](Yin_C_A2401_v1.md#from-trace-to-nullity).
Thus for each large integer \(l\),
\[
        |\tau(Pg)|=\lim_i m_i^{-1}|\mathrm t(P_i g_i)|
                                \le C\log(l)/l .
\]
Here boundedness of the projections and convergence in measure give convergence of normalized traces by trace norm convergence.
Sending \(l\) to infinity kills every such coefficient.
For torsion-free \(G\) only the identity can remain.
This proves the coordinate and deletion assertions.
Finally any scalar contraction has logarithm zero by (1), and is a partial isometry by its singular spectrum.
The coordinate assertion proves the last conclusion.

## Current assessment

[Selected decision](#decision-reviewed-fourier-restriction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:22 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous rings, the determinant and rank conclusions, both types of restriction, integrality, and the torsion-free case. |
| argument | [Argument](#argument) | Cost and logarithmic approximation, loss under model evaluation, sampling, embeddings and projections. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated operations, traces and subgroup embeddings. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness of the two logarithms of regular expressions. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence of a height for the group. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Equations (3) and (4), including the graph cost estimate on projections. |
| dependency | [C559](Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Determinant sign on the direct product with a sofic group. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Finite permutation approximation convention and word tests only. |
| dependency | [C2358](Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Equation (2) for logarithmic integrability on finitely many cosets. |
| support | [C2396](Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Source of the simultaneous restriction of inputs and outputs, and comparison for trace integrable entries. |

### Decision reviewed-fourier-restriction

| Field | Value |
| --- | --- |
| date | 2026-12-29T19:26 |
| status | proved |
| reason | The cost controls both the positive logarithm lost by permutation models and the next inverse. Sampling avoids a prescribed finite set of labels and keeps the remaining trace norm error proportional to the retained fraction. R2394 checks all four conclusions, with the input in the constructed ring throughout part 3. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous rings, the determinant and rank conclusions, both types of restriction, integrality, and the torsion-free case. |
| argument | [Argument](#argument) | Cost and logarithmic approximation, loss under model evaluation, sampling, embeddings and projections. |
| dependency | [C764](Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated operations, traces and subgroup embeddings. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness of the two logarithms of regular expressions. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence of a height for the group. |
| dependency | [C2401](Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Equations (3) and (4), including the graph cost estimate on projections. |
| dependency | [C559](Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Determinant sign on the direct product with a sofic group. |
| dependency | [C974](Yin_C_A0974_v1.md#decision-reviewed-uniform-sofic) | Finite permutation approximation convention and word tests only. |
| dependency | [C2358](Yin_C_A2358_v1.md#decision-reviewed-cyclic-cosets) | Equation (2) for logarithmic integrability on finitely many cosets. |
| support | [C2396](Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Source of the simultaneous restriction of inputs and outputs, and comparison for trace integrable entries. |
| review | [R2394](../audits/reviews/Yin_R_A2394_v1.md#finding) | Independent inspection of the full statement and argument, including loss under inversion, sampling in matrix algebras over the first group, and the zero logarithm case. |
