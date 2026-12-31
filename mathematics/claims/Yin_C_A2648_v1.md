---
author: Yin
---

# Exact reduction of an injective lift at bounded scalar Mahler measure

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an integral matrix with arbitrary group labels has a scalar determinant if every rank-one term receives its own variable.
We show that its logarithmic Mahler measure alone can take the place of both size and coefficient sum in the uniform question.
The compression pays a common denominator of all minors just once.

## Statement

Let \(\Gamma\) be a discrete group.
Use the notation of [C2646](Yin_C_A2646_v1.md#scalar-variables-and-group-labels), with arbitrary integer matrices \(A,P,Q\) of sizes \(n\times n,n\times s,s\times n\), respectively.
The labels \(g_1,\ldots,g_s\) in \(\Gamma\) can repeat or equal the identity.
Take
\[
  T=A+P\operatorname{diag}(g_i)Q,\qquad
  f(x)=\det(A+P\operatorname{diag}(x_i)Q)
\]
with **independent** scalar variables, even for equal labels.
Use left convolution and the regular trace summed on diagonal entries.
Write \(\ell\) for the full logarithmic singular integral, which agrees with the omitted-zero logarithm \(\mathcal P_\Gamma\) on injective matrices.
Write \(m\) for the logarithmic Mahler measure with Haar probability.

Suppose \(T\) is injective.
Then \(f\ne0\).
Remove from \(f\) all monomial units and factors \(1\pm x^\alpha\) with \(\alpha\ne0\), as in [C2647](Yin_C_A2647_v1.md#statement).
Let \(d\) be the affine dimension of the remaining exponent set, and \(D\) the modulus of **any** nonzero coefficient of \(f\).

If \(d=0\), then \(\ell(T)\ge\log D=m(f)\), with the possible additional terms specified below.
For \(d>0\), there exist integral \(d\) by \(d\) matrices \(E,F\), with \(\det E=D\), and words \(W_i\) in the original labels such that
\[
 \begin{split}
      J&=E+\operatorname{diag}(W_i)F,\qquad
      q(y)=\det(E+\operatorname{diag}(y_i)F),\\
      J&\text{ is injective},\qquad \ell(T)\ge\ell(J),\\
      m(q)&=m(f).
 \end{split}                                                     \tag{1}
\]
In both cases the original full logarithm is the lower bound shown plus a sum of contributions \((\log 2)/h\) from the discarded cycles whose group product has finite order \(h\).
This formula also holds with a value of negative infinity.
For torsion-free \(\Gamma\) each such contribution is \(\log 2\) and occurs only at the identity.
The support of \(q\) has affine dimension \(d\) and \(q\) has no factor \(1\pm y^\alpha\), \(\alpha\ne0\).
The matrices and the formal words may be chosen independently of the group substitution.

For an integer \(B\ge1\) with \(m(f)\le B\), set \(M=3^B,\ K_0=1,\ K_j=M+j!K_{j-1}^{2j}\).
With the computable \(N(B)\) of C2647,
\[
  d\le N(B)-1,\qquad D\le M,\qquad
  |E_{ij}|\le D,\qquad |F_{ij}|\le d K_d D^d .                      \tag{2}
\]
The coefficient sum of \(J\) is at most \(d^2D+d^3 K_d D^d\), before or after collecting terms.
When \(m(f)=0\), one necessarily has \(d=0\).

Consequently, over any fixed group or any class of groups the following tests for **injective** integral matrices are equivalent.

* There is a finite lower bound in terms of matrix order and total absolute coefficient sum.
* There is a finite lower bound in terms of an upper bound on \(m(f)\) alone, in arbitrary presentations as above.

In the second test it suffices to treat the form \(J\) in (1) with \(q\) of full affine dimension, free of the indicated factors and of positive logarithmic measure.
Explicit bounds convert to explicit bounds.
For the class of **all torsion-free groups** either test is also equivalent to the uniform test on all matrices with zero omitted in A0006 v2.
In the individual finiteness question on that class it likewise suffices to test injective \(J\) of this form, with no common upper bound on \(m(q)\).
The last two assertions use an implication across the entire class.

## Argument

### Normalizing the determinant

The rank assertion of C2646 gives \(f\ne0\).
Let \(a\) be a supported exponent with coefficient \(c\), \(|c|=D\).
Set \(\epsilon_i=1-2a_i\), \(k_i=g_i^{\epsilon_i}\).
The [zero-character calculation of C2646](Yin_C_A2646_v1.md#linearization-at-a-chosen-coefficient), including its mixed minor argument, gives a rational matrix \(C\) such that
\[
 \begin{split}
          p(z)&=\det(I+\operatorname{diag}(z_i)C),\\
          f(x)&=c x^a p((x_i^{\epsilon_i})_i),\\
          \ell(T)&=\log D+\ell(I+\operatorname{diag}(k_i)C).          \tag{3}
 \end{split}
\]
Here \(D\) times every minor of \(C\) is integral.
The last matrix is injective, and we take \(C\) block diagonal by dropping arrows between distinct strongly connected components as in (5)–(6) there.
In particular the mixed minor bound still holds after this operation.
The monomial factor and variable inversions in (3) preserve the absolute value law apart from the factor \(D\).

### Which blocks give the unit binomials

The connection with factorization for a generic diagonal is [Al Ahmadieh, Lemma 5.1 and Theorem 5.2, preprint pp. 10–11](../literature/pdf/AlA26--arxiv-v2.pdf#page=10).
Inverting variables and multiplying by their product changes that determinant into the one with constant term one used here.
We give the argument in this form, including the possible constant block.

Write \(C_I\) for a diagonal block and \(p_I(z)=\det(I_{|I|}+\operatorname{diag}(z_i)_{i\in I} C_I)\).
A singleton without a loop gives one.
A singleton with a loop gives a linear polynomial.
For a larger block let
\[
                  U=C_I(I_{|I|}+\operatorname{diag}(z_i)C_I)^{-1}.
\]
The determinant derivative gives \((\partial_i p_I)/p_I=U_{ii}\) and
\[
              \partial_j\big((\partial_i p_I)/p_I\big)=-U_{ij}U_{ji}.
                                                                    \tag{4}
\]
Indeed differentiation of the inverse gives \(\partial_j U=-U e_j e_j^{\mathsf T}U\).

For \(i\ne j\), \(U_{ij}\) is nonzero.
Use the formal series at zero and a shortest directed path from \(i\) to \(j\) in the graph with arrows \(u\to v\) when \(C_{uv}\ne0\).
The product of its interior variables has coefficient the signed product of its edge entries.
All contributing walks have that minimum length and are simple.
No different ordering of the same interior vertices is possible, since the first different successor would skip ahead along the first path and give a shorter path.
The opposite direction works as well.

It follows from (4) that every variable is active and that no two variables can lie in separate factors.
As the polynomial is multiaffine, every factorization over \(\mathbb C\) uses pairwise disjoint variable sets for its nonconstant factors.
This proves irreducibility, also in the Laurent ring since the constant term is one.
The binomials under consideration are themselves irreducible there by the width-one argument of C2647.
Therefore they correspond exactly to components with
\[
                             p_I=1\pm\prod_{i\in I}z_i .
\]
Indeed the change in (3) is a Laurent monomial automorphism up to a unit over \(\mathbb Q\).
An associate of such a binomial with constant term one and all its variables active has the displayed form.
The resulting primitive integer binomial divides the integral polynomial over the integers as well, by primitivity.

Each such component consists of one directed cycle on all of \(I\).
For a shortest directed cycle an extra arrow between its vertices would give a shorter cycle by returning along the first cycle.
Thus the principal determinant on those vertices has a single nonzero term.
It must use all vertices by the displayed polynomial, proving the assertion.
The product of entries around the cycle has modulus one and is rational, hence equals \(1\) or \(-1\).

### Lifting and removing a cycle

Order a cycle by its successors \(i_1,\ldots,i_r\).
For \(r>1\) eliminate the last \(r-1\) coordinates, whose block is triangular with diagonal one.
The resulting entry is
\[
           1+(-1)^{r-1}\Big(\prod_{j=1}^r C_{i_j,i_{j+1}}\Big)
                                  k_{i_1}\cdots k_{i_r},
                \qquad i_{r+1}=i_1 .
\]
This follows by back substitution, and gives the original entry for \(r=1\).
Block shears and the eliminated block have full logarithm zero by [C513](Yin_C_A0513_v1.md#argument).
The remaining entry \(1\pm w\) must be injective.
For \(w\) of infinite order its logarithm is zero by restriction to the cyclic subgroup and circle integration.
For order \(h<\infty\), the trace law is uniform on the \(h\)-th roots of unity and the absolute product of the values \(1\pm\zeta\) is either zero or two by evaluating \(t^h-1\).
Only two is possible here, giving \((\log 2)/h\).
In a torsion-free group the finite case can occur for \(w=1\) and the plus sign.

### The remaining determinant

Let \(C'\) be the remaining direct sum, with corresponding \(p'\) and sublist \(k'\).
We may also drop the identity blocks coming from singletons without loops.
By (3) and the component calculation, the remaining integral polynomial from the statement is \(D p'\) up to a sign, variable inversions and a monomial.
Its nonzero coefficients have modulus at most \(e^{m(f)}\) by C2647.
Thus every principal minor of \(C'\) is bounded by \(M/D\) in modulus and \(D\le M\).
All mixed minors still have the denominator bound, since this is a principal submatrix.
The affine dimension is now the dimension of the span of the exponents of \(p'\), which include zero.
C2647 gives the bound on \(d\) in (2).
For \(m(f)=0\), its argument at zero budget leaves a single term.
For \(d=0\), \(p'=1\) and [C2645](Yin_C_A2645_v1.md#statement) gives zero logarithm for the remaining block, proving the claim in this case.

Suppose \(d>0\).
Use C2645 with principal bound \(M\) and denominator \(D\).
Writing \(W_i\) for the words there, we obtain a rational matrix \(S\) of order \(d\) with
\[
 \begin{split}
       \ell(I+\operatorname{diag}(k') C')&=\ell(I+\operatorname{diag}(W_i)S),\\
       b(y)=\det(I+\operatorname{diag}(y_i)S)&=p'(z)\big|_{z_j=1,\ j\notin R},
 \end{split}
\]
where the remaining coordinates \(R\) are relabelled in order.
The new matrix with group labels is injective, \(|S_{ij}|\le K_d D^{d-1}\), and \(D\) times each minor of \(S\) is integral.
Coordinate projection is an isomorphism on the exponent span of \(p'\), so the new span has dimension \(d\).
Every equality of two finite sums of exponents holds before projection exactly when it holds after projection.
Thus the squared moduli of \(p'\) and \(b\) have identical moments on their respective tori by taking constant terms.
Their laws coincide by polynomial approximation on a common compact interval, so their logarithmic measures agree.

No new unit binomial factor can appear in \(b\).
Otherwise disjoint active variables in a multiaffine product would pair all terms by one nonzero translation, with coefficient ratio fixed at \(1\) or \(-1\).
Each lifted pair has the same difference by injectivity of projection on the span, giving the forbidden binomial in \(p'\).

### An integral change of columns with determinant \(D\)

Generate a row lattice by the rows of \(I_d\) and \(S\).
It lies between \(\mathbb Z^d\) and \(D^{-1}\mathbb Z^d\).
Choose a basis matrix \(L\) of rows with positive determinant.
For example choose a row with minimal positive first coordinate, subtract its multiples to clear that coordinate, and repeat on the kernel of that coordinate.
At each stage the projections are discrete and the remaining group contains the corresponding standard rows.

Then \(L^{-1}\) and \(SL^{-1}\) are integral by expressing all the generators in the basis.
Write \(\det L=1/h\) with \(h=\det L^{-1}\) a positive integer.
Each basis row is an integer combination of the generators.
Multilinearity and expansion on rows of the identity show that \(D\det L\) is an integer by the bound on all minors of \(S\).
Hence \(h\) divides \(D\).

Multiply the first column of \(L^{-1}\) by \(D/h\).
The resulting column lattice has a basis matrix \(E\) of determinant \(D\) with entries of modulus at most \(D\).
Indeed the same successive projection procedure on columns gives a lower triangular basis with positive integer diagonal and the same absolute determinant, since two bases differ by an invertible integer change with integral inverse.
For each column reduce its entries below the diagonal by subtracting multiples of the later columns in increasing order.
Each remainder is nonnegative and smaller than the corresponding diagonal entry, and the product of those entries is \(D\).
All columns still belong to \(L^{-1}\mathbb Z^d\), so \(F=SE\) is integral and has entries of modulus at most \(dK_dD^d\).

Now \(J=(I+\operatorname{diag}(W_i)S)E\).
Full logarithms add under this multiplication by C513, and \(q=D b\).
The change of columns therefore accounts exactly for the term \(\log D\) in (3).
This proves (1), the precise cycle corrections and (2).
All choices before evaluating the cycle corrections used only the integer data and the chosen coefficient.

### Comparing the tests

A lower bound at bounded order and coefficient sum now applies by (2), taking the minimum with zero and over the finitely many admissible integer parameters.
If \(d>0\), the zero-budget assertion gives \(m(q)>0\).
Conversely an injective integral matrix of order \(n\) and coefficient sum \(L_1\) is obtained with \(A=0\) by taking a separate rank-one numerical matrix for each nonzero coefficient at each entry and group label.
For example use that coefficient times a standard column and the corresponding standard row.
The independent scalar matrix has norm at most \(L_1\) on the torus by the triangle inequality.
Thus the nonzero \(f\) has \(m(f)\le n\log(1+L_1)\), and \(B=1+n L_1\) suffices.
This proves both comparisons on injective inputs.

Finally the [passage from injective to arbitrary matrices in C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions) applies over the whole torsion-free class.
Finiteness on all injective inputs there forces integer ranks by the conditional divergent example used in that argument.
One may then select a square injective submatrix of the same rank, with no larger coefficient sum or order and with logarithm no larger than the original omitted logarithm.
Rank zero gives zero directly.
This proves the remaining equivalences and does not infer integer ranks from finiteness on a single group.

## Current assessment

[Selected decision](#decision-reviewed-exact-mahler-reduction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction of the injective test to integral rows in bounded dimension at bounded independent Mahler measure, with exact finite-order corrections and the two class-wide implications. |
| argument | [Argument](#argument) | Component identification and elimination, projection of scalar laws, a lattice basis clearing all denominators at once and comparison with the original tests. |
| dependency | [C2646](Yin_C_A2646_v1.md#decision-reviewed-exposed-dimension) | Nonvanishing, zero-character normalization of the lift and the scalar polynomial, component reduction and all mixed minors. |
| dependency | [C2647](Yin_C_A2647_v1.md#decision-reviewed-multiaffine-support) | Multiaffine width, unit binomials, logarithmic means, the zero budget and the effective support bound. |
| dependency | [C2645](Yin_C_A2645_v1.md#decision-reviewed-cycle-dimension) | Reduction to the exponent span with bounded entries, denominator control on all minors, simultaneous injectivity and full logarithms. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears and multiplicativity for the full logarithm. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Class-wide passage from injective to arbitrary torsion-free inputs for individual and uniform questions. |
| support | [AlA26, Lemma 5.1 and Theorem 5.2](../audits/literature/AlA26/readme.md#yin) | Factorization for a generic diagonal, proved in the required form above. |

### Decision reviewed-exact-mahler-reduction

| Field | Value |
| --- | --- |
| date | 2026-12-31T01:44 |
| status | proved |
| reason | A lattice basis with determinant equal to the chosen coefficient modulus absorbs the full scalar cost. The injective comparison discards only nonnegative logarithms, including the explicit finite-order corrections. The passage to all matrices uses the whole torsion-free class. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction of the injective test to integral rows in bounded dimension at bounded independent Mahler measure, with exact finite-order corrections and the two class-wide implications. |
| argument | [Argument](#argument) | Component identification and elimination, projection of scalar laws, a lattice basis clearing all denominators at once and comparison with the original tests. |
| dependency | [C2646](Yin_C_A2646_v1.md#decision-reviewed-exposed-dimension) | Nonvanishing, zero-character normalization of the lift and the scalar polynomial, component reduction and all mixed minors. |
| dependency | [C2647](Yin_C_A2647_v1.md#decision-reviewed-multiaffine-support) | Multiaffine width, unit binomials, logarithmic means, the zero budget and the effective support bound. |
| dependency | [C2645](Yin_C_A2645_v1.md#decision-reviewed-cycle-dimension) | Reduction to the exponent span with bounded entries, denominator control on all minors, simultaneous injectivity and full logarithms. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Elementary shears and multiplicativity for the full logarithm. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Class-wide passage from injective to arbitrary torsion-free inputs for individual and uniform questions. |
| support | [AlA26, Lemma 5.1 and Theorem 5.2](../audits/literature/AlA26/readme.md#yin) | Factorization for a generic diagonal, proved in the required form above. |
| review | [R2630](../audits/reviews/Yin_R_A2630_v1.md#finding) | Independent review of the factorization, lift, common minor denominator, projection, bounds, quantifiers and direct source uses. |
