---
author: Yin
---

# Comparing all correlated paths of a cubic cover with a bound depending only on the girth

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I combined the cubic construction and the comparison of logarithmic volumes on 2 January 2027 UTC.
The lower bound for sums of translates decreases polynomially with the number of translates.
Only a small part of the compressed singular law needs that lower bound.
This gives a constant error per position even as the number of translates grows.

## Statement

### Two cubic templates

Fix the parameters \(k,b,N,g,p_0\) of C2957 and a positive integer \(M\ge2\).
Use \(k\)-square integral group-ring inputs of total absolute coefficient sum at most \(b\).
For an integer \(d\ge0\), there are two computable templates with all conclusions of C2957, one for arbitrary inputs and one for injective inputs.
The template parameters may now include \(M,d\).
Writing \(p\) for the side size and \(Y\) for the evaluation, the size estimate can be taken to be
\[
           N\le p\le C(k,b,g,p_0)(1+d) M^2 (N+1).
\]
The graph is simple, connected, bipartite, cubic and of girth at least \(g\), with connected regular cover, labels from the same four positive letters and the identity, and all coefficients equal to one.
Use either \(Z=Y\) or \(Z=Y^*\) with the regular representation of the evaluation group \(\Delta\).
For every \(2\le m\le M\) and every list of distinct \(s_i\in\Delta\), C3046 (2)–(3) hold with constants depending only on \(g\).
In particular
\[
     \sum_i \|Z s_i\xi_i\|^2\ \ge\ c_g M^{-7}\sum_i\|\xi_i\|^2
                    \qquad\left(\sum_i\xi_i=0\right).               \tag{1}
\]
The norm gap from three and the two-translate bounds of C2957 still depend only on \(g\).
Both torsion-free determinant questions retain their original scope, including the restriction to finitely presented torsion-free groups if imposed.
With torsion allowed the second template can still give a single injective evaluation with logarithmic integral \(-\infty\).

### Simultaneous comparisons

Write \(X=Z^*Z,\ R=1+\|Z\|^2\le10\).
Take any nonempty compact family of real continuous functions on \([0,\|Z\|^2]\) with
\[
                         \max(x,\kappa)\le f(x)\le R
\]
for a common \(\kappa>0\).
Use \(v\) for half the probability trace logarithm, with product traces on tensor products.
Use \(s_1=e\) and words in a finite multiplication table for the \(s_i\), as in C3011, with the first word empty.
One can work in a larger ambient group containing \(\Delta\) and the table, provided the indicated \(s_i\) are distinct elements of \(\Delta\).
Use ordinary real orthogonal assignments of common dimension \(D\), identity at the identity, with word evaluations \(L_i\).
Write \(\epsilon\) for the maximum normalized Hilbert–Schmidt error on the specified products, taken to be zero for no products.
Call a pair forced to agree if \(\|L_i-L_j\|_{2,D}\to0\) along every sequence with \(\epsilon\to0\), with the norm normalized by \(\sqrt D\).

Assume no pair is forced to agree.
Use either of these choices.

* For a table on one distinguished infinite-order element and words which are distinct powers of its assigned letter as in C3006 v2, take \(d\ge M\lceil\log_2 M\rceil\).
* For arbitrary words take \(d\ge16M^4\).

For every \(\eta>0\), word length cutoff \(l\ge3\) and arithmetic order cutoff \(N_0\ge2\), there is one dyadic orthogonal assignment with the following properties.
Use identity columns of admissible words as in C3011 with exact transport \(W_i=s_i^{-1}W_1 L_i\), suppressing copies, and set
\[
             K_i(f)=s_i^{-1}f(X)s_i,\qquad
             A_i(f)=W_i^* K_i(f) W_i .
\]
Then \(\epsilon<\eta\), and the binary differences of indices of C2962 (1) on every word in the assignments and their inverses through length \(l\) and orders \(2\le N'\le N_0\), and their sum on the table defects at each such order, are less than \(\eta\).
The decreasing log singular lists of \(K_i(f)^{1/2}\) and \(A_i(f)^{1/2}\) at probability normalization differ in \(L^1(0,1)\) by less than \(\eta\) for every \(i,f\).

On these same data, for independent choices \(f_i\) from the family and all positive semidefinite weights \(T_i\) in any finite von Neumann algebra with a faithful normal probability trace and with boundedly invertible sum, one has
\[
       \left|v\left(\sum_i K_i(f_i)\otimes T_i\right)
                    -v\left(\sum_i A_i(f_i)\otimes T_i\right)\right|
                         \le B_g+\eta .                               \tag{2}
\]
Here \(B_g\) depends effectively only on the girth parameter, independently of \(M,m,d,\kappa\), the input and the table.
For every \(n\ge1\), every law \(\rho\) on the paths in \(\{1,\ldots,m\}^n\) and all choices \(f_{j,i}\) from the family,
\[
   \frac1n\left|
     v\left(\sum_\omega\rho_\omega
                   \bigotimes_{j=1}^n K_{\omega_j}(f_{j,\omega_j})\right)
    -v\left(\sum_\omega\rho_\omega
                   \bigotimes_{j=1}^n A_{\omega_j}(f_{j,\omega_j})\right)
         \right|\le B_g+\eta .                                       \tag{3}
\]
The same bound can be arranged when subtracting the volume per position of any one path on both sides.
The data can depend on the compact family, the table and the finite cutoffs.
Only the real comparisons apply at all orders.
There is no bound here on the separate indices in the arithmetic differences.

### A forced pair

For either template and any \(d\), suppose \(i\ne j\) are forced to agree.
Use
\[
            f_n(x)=x+(1-x/16)^{2n},\qquad
            J_n=\tfrac12(K_i(f_n)+K_j(f_n)),\qquad J=\lim_n J_n
\]
with strong limit.
Use any balanced arrays as in C2951 and C3011 and allow real assignments.
Keep the input fixed and let \(n\to\infty\), \(\epsilon\to0\) and \(\max_i\|s_i W_i-W_1 L_i\|_{2,D}\to0\).
Then
\[
 \begin{split}
   v(J_n)-v(K_i(f_n))
       -v\big((A_i(f_n)+A_j(f_n))/2\big)+v(A_i(f_n))
           &\ \longrightarrow\ v(J)-\mathcal P_\Delta(Y)/p,\\
       \tfrac12\log(\delta_g/2)\ \le\ v(J)&\le \tfrac12\log 10 ,
 \end{split}                                                         \tag{4}
\]
where \(\mathcal P\) uses the **summed** trace and omits zero, and \(\delta_g\) is the gap for a pair of translates in C2957.
The limit includes \(+\infty\).
With the indicated choice of \(d\) for powers, the two alternatives for the table can be realized on the same templates and list after retaining a fixed additional group in the initial marking.
Thus a bound above for the limit in (4) retains the original determinant questions with the template quantifiers, even though (2)–(3) hold with only \(g\) in the constant before the extra tests are imposed.

## Argument

### Preserving the determinant comparisons

In C2957 use its respective two initial encodings and its application of C2929.
Retain the same cancellations, degree splits and signed word paths to obtain the connected graph of degrees two or three at the step just before C2956.
At this step apply C3046 instead.
The free pair conditions in \(\Delta\) are those proved in C2953.
The size at the preceding step is at least \(N\) and at most \(C(k,b,p_0)(N+1)\), giving the asserted bounds.
The additional edges use only the permitted letters.
This gives (1) and the graph, norm and selection assertions.

Here are the other details of transfer.
Equation (5) in C2957 still holds with the new size and constants at the indicated parameters, by composing its earlier finite changes with the two changes from C3046.
Thus the two-sided bounds on individual singular values after stabilization hold for the first encoding.
For the first and second encodings the omitted logarithm differs from \(\mathcal P(T)\) and \(2\mathcal P(T)\), respectively, by at most computable constants at the parameters, with simultaneous divergence, where \(T\) denotes the initial input.
Indeed the cost of the new changes is at most \(p\) times the log of a common bound for the products of norms and of inverse norms.
The new changes and their inverses act boundedly on every coefficient \(\ell^q\) by their row and column estimates, in either orientation.
Thus the left inverse assertions of C2957 persist by composition.
Its finite-column assertions and their use on products and separate tensor products persist by the same prime-field injection criterion.

For the inverse moments in C2957 (4), the second encoding is still selfadjoint before the changes.
The right change in either orientation can still be approximated to \(e^{-t}\) by polynomially many group terms per row and column for \(t\ge1\).
Thus the image of a subspace supported on \(S\) under this approximation uses at most \(C(1+t)^c |S|\) coordinates.
On the input subspace with output norm at most \(e^{-t}\) times input norm, that image retains its dimension and has residual ratio at most \(C'e^{-t}\) for the stabilized encoding for all sufficiently large \(t\), by the two bounded inverse changes and the approximation error.
Exactly as after C2957 (6), the estimate at twice the desired exponent absorbs the polynomial.
This gives the dimension estimate there for \(Z\), and its product and integration arguments apply since each column still has degree three.
This preserves the full range of inverse moments with the original dependence on the input.

At fixed \(M,d\) the size remains linear in \(N+1\).
Thus for any prescribed computable sublinear cutoff one can still search for \(N\) larger than eight times the cutoff at the actual size.
The short tests, both directions for the determinant questions, the finite presentation version and the divergent example then follow by the quantifier argument of C2957.
Here all extra size and change costs are computable at fixed parameters.
One can also choose \(M,d\) by any computable prescription in the input size and budget before this search, with \(M\) arbitrarily large.

### How much of the compression can be small

Decrease \(c_g\) in C3046 to at most one.
Set \(\alpha=c_g^2/10\).
Use the normalized regular tuple with entries \(K_i(f_i)/R\), or the same tuple with the common lower envelope \(x\mapsto\max(x,\kappa)\).
Let \(S\) be its block diagonal compression to the subspace of coordinate sum zero as in C3007.
Use the probability trace on the original matrix algebra and the **summed** trace on the extra index, giving total mass \(m-1\).
Then
\[
           S\ge\alpha M^{-7}I,\qquad
           \mathrm t\,\mathbf1_{[0,\alpha)}(S)\le m/(1+d).              \tag{5}
\]
The lower bound follows from (1), the pointwise lower envelope and \(R\le10\).
All calculations extend to a larger ambient group by decomposition over right cosets.
For the second assertion, on the full block diagonal the same count is at most \(m/(1+d)\) by C3046 (3) and translation.
The orthogonal projection onto the corresponding subspace of the full diagonal is injective on the spectral subspace of the compression strictly below \(\alpha\).
Indeed a nonzero vector in its kernel would have both strict upper and weak lower Rayleigh bounds at \(\alpha\).
This gives (5) by polar decomposition.

In the notation of C3008 (1), use \(u=\tfrac12\log(1/\alpha)\) in the infimum.
It follows that
\[
                \beta\le \tfrac12\log(1/\alpha)
                                  +\frac{7m}{2(1+d)}\log M .           \tag{6}
\]
In both regimes of the statement the last term is at most \(7/2\).
For the powers case the table order \(q\) of C2966 therefore gives the result directly via C3008 (2)–(3), since the extra factorial cost is less than \(1/2\).
Indeed the exponents are distinct modulo \(q\) when finite, since exactly the powers with exponents divisible by \(q\) approach the identity in every sequence of approximate assignments.
The relative elements are in \(\Delta\), as required for the lower bound.
We may use \(B_g=\tfrac12\log(1/\alpha)+4\).

### Arbitrary words

Set \(r=16M^4\).
The ordinary projection construction of C3011 (3) uses only the table, non-forcing and \(r\ge16m^4\).
It yields ordinary assignments of arbitrarily small error and arbitrarily large dimension \(D\) divisible by \(r p\), with a projection \(P_0\) of rank \(D/r\) such that
\[
                       \|P_0 L_i L_j^* P_0\|\le 1/\sqrt r
                                         \qquad(i\ne j).
\]
In detail the amplification there reduces the traces of all the relative words first, with direct repetitions free to impose this divisibility.
The successive choices of real vectors then use only that trace bound and a lower bound on \(D\).
This applies also if the \(s_i\) have finite order.

Take the \(D\) equal cells of the increasing spectral variable for \(X\) at probability normalization, and let \(B(f)\) be the diagonal of cell means of \(f(X)/R\).
The cells after the first \(D/r\) have entries at least \(\alpha\) for every \(f\), by C3046 (3) and \(1+d\ge r\).
Use one orthogonal conjugation of the assignment to make \(P_0\) the projection onto the first \(D/r\) coordinates.
For the ideal tuple \(L_i^* B(f_i)L_i\), put \(P_i=L_i^* P_0 L_i\).
The entries of the tuple dominate \(\alpha(I-P_i)\), with \(\|P_i P_j\|\le1/\sqrt r\) when \(i\ne j\).

For vectors \(\xi_i\) of sum zero put \(x_i=P_i\xi_i,\ y_i=(I-P_i)\xi_i\).
Bounding the cross terms by \(\|x_i\|\|x_j\|/\sqrt r\) gives
\[
           \tfrac12\sum_i\|x_i\|^2
             \le\left\|\sum_i x_i\right\|^2
              =\left\|\sum_i y_i\right\|^2
             \le m\sum_i\|y_i\|^2 .
\]
Thus the compressed ideal diagonal is bounded below by \(\alpha/(1+2m)\).
Its mass below \(\alpha\) is at most \(m/r\) by the same dimension argument as in (5).
Consequently its \(\beta\) is at most
\[
                        \tfrac12\log(1/\alpha)
                             +\frac{m}{2r}\log(1+2m)\le B_g .         \tag{7}
\]

### One choice through every tensor order

Normalize the total weight to the identity first.
By C3008 (1), the excesses of C3007 for the regular tuple and the ideal tuple both lie between zero and \(B_g\), by (6) and (7).
Their difference therefore costs at most \(B_g\).
The remaining comparison is the sum of errors for the separate laws as in C3007 (3).
These errors tend to zero uniformly in the chosen functions by the cell construction of C3006 v2.
In particular the common positive floor makes the logarithm uniformly continuous on the range at this fixed family, and that construction treats compact families, with cells ordered by the spectral variable before sorting the individual lists.
We may take \(D\) sufficiently large for the sum over the present finite list.
A common congruence by the inverse square root of the total weight restores arbitrary invertible sums, and rescaling both tuples by \(R\) preserves the difference.

Use the word-column and dyadic transfer in C3011, now with the compact family transfer of C3006 v2.
The table is already chosen, so no change of phases is needed.
The equal cells give the required common ordered diagonal for the column approximation on \(D/p\) copies, which may be made as numerous as required.
Approximate the diagonal compressions simultaneously in normalized square norm by identity columns of an admissible word on the auxiliary free product.
Then use C2962 (2) on all table matrices with the identity fixed, repeating the column word on the same amplification.
The change of a word in operator norm is at most its length times the chosen operator tolerance.
Hence the exact transports \(s_i^{-1}W_1 L_i\) using the final word evaluations still yield the approximating compressions with arbitrarily small square norm errors.
These are admissible identity selections as in C3011.
The stability estimates of C3006 v2 apply at the fixed common positive floor, uniformly in the positive weights, and to the spectral lists.
Take all such errors sufficiently small for (2) and the separate lists, leaving room for the error in a single path if it will be subtracted.
Taking the initial table error below \(\eta/2\) and then the operator tolerance sufficiently small keeps the product errors below \(\eta\).
The amplification in C2962 gives the stated arithmetic estimates for the finite cutoffs.

The argument of C3008 (3) replaces one factor position at a time.
The sums of the remaining positive products with their probabilities give exactly the operator weights in (2), with invertible total by the positive floor.
Thus the bound adds at most \(n\) times, proving (3), with no independence assumption.
Subtracting the volume per position of one path adds only its separate list error by the product trace formula.
This completes the proof in the absence of a forced pair.

### The opposite case on the same input

Take the data of (4).
The two ordinary compressions there differ in normalized square norm by \(o(1)\), since the transported columns agree up to the two vanishing transport errors and the difference of the assigned words, and \(0<K_i(f_n)\le 10 I\).
By (1) of C2957 we have \(\delta_g I/2\le J_n\le10 I\).
Here one factors out a common right translate to use the nonidentity relative element of the pair.
Thus \(J_n\) decreases strongly to \(J\), \(v(J_n)\to v(J)\), and \(v(J)\) has the displayed bounds.

For a fixed shift \(t>0\), the logarithmic volume difference between the two shifted ordinary matrices \(A_i(f_n)+t I\) and \((A_i(f_n)+A_j(f_n))/2+t I\) tends to zero by the trace derivative bound of C3011 (4).
The cost of removing the shift on either is between zero and
\[
           \delta_n(t)=v(f_n(X)+tI)-v(f_n(X))
\]
by the balanced estimate of C2951 (9), including its use on an average as in C3011.
All these calculations use the common regular law of the two translates and the balance for each of the ordinary arrays.
For finite \(\mathcal P_\Delta(Y)\), first let \(n\to\infty\), then \(t\downarrow0\).
The limiting shift cost decreases to zero by C2951 (4).
Thus the ordinary difference tends to zero, proving (4) by that same result for the regular single letter.
For infinite loss the expression on the left of (4) is at least \(v(J_n)-v(f_n(X)+tI)-o(1)\) at each fixed \(t\).
The same two limits now give \(+\infty\).

Finally start with the original group times the fixed two-generator group \(V\) of C2964, keeping the input on the original factor.
Allow two extra generators in the initial budget so that C2957 retains the whole product for a given generating list of the original group within its budget.
All regular laws of the original input persist.
In the embedded \(V\) use the first \(m\) powers starting at zero of its first infinite-order generator as in C3011.
On the cyclic table, rotations by an irrational multiple of \(2\pi\) separate the powers.
Additional finite word tests from C2964 force their images to approach the identity as in C3011, without changing the graph or the listed translates.
There are sequences with exact transport for these assignments, for instance the trivial assignments with translated identity columns.
The determinant relations of C2957 retained above and the uniform bounds for \(v(J)\) give the asserted equivalence at fixed parameters by multiplying (4) by \(p\).
This also preserves the finite presentation restriction and the example with torsion.
The comparison does not imply a lower bound for the original determinant.

## Current assessment

[Selected decision](#decision-reviewed-cubic-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:33 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two cubic templates with multi-translate bounds, the error independent of the number of translates for all correlated paths of unforced words, and the full determinant comparison recovered by forcing one pair. |
| argument | [Argument](#argument) | Preservation of all graph and inverse tests, control of the lowest unit of the compressed spectrum, the common ordinary projection, dyadic transfer and the limiting pair formula on the same input. |
| dependency | [C3046](Yin_C_A3046_v1.md#decision-reviewed-translate-sums) | Graph replacement, (2) for the compression and (3) for its exceptional mass. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Both determinant encodings, graph construction before the last step, finite inverse moments, class and parameter transfers. |
| dependency | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | The positive four-letter embedding and short tests. |
| dependency | [C2953](Yin_C_A2953_v1.md#decision-reviewed-square-selections) | The free pair hypothesis on the two letters in the evaluation group. |
| dependency | [C3008](Yin_C_A3008_v1.md#decision-reviewed-correlations) | Bound by the lowest trace unit, comparison for powers and correlated path replacement. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Separate spectral laws and the error for arbitrary operator weights. |
| dependency | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Compact family, common cells, dyadic transfer and stability, with the relative elements in the evaluation group. |
| dependency | [C3011](Yin_C_A3011_v1.md#decision-reviewed-word-tests) | Unforced words, common projection construction (3), transfer and shifted estimates in the forced case. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Definition of the order of the assigned letter on a finite table. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | The binary differences of indices and simultaneous approximation on arbitrarily large amplifications. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The balanced arrays, the limit of one volume and the shifted estimate. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | The two-generator group and the tests forcing equality. |

### Decision reviewed-cubic-paths

| Field | Value |
| --- | --- |
| date | 2027-01-02T07:39 |
| status | proved |
| reason | The long paths control the compressed lower edge and the extra invertible blocks restrict its exceptional mass. The common ordinary projection and the dyadic transfer therefore give a comparison independent of the number of unforced words. For a forced pair the shift estimate retains the full normalized determinant loss. I clarified that the restricted projection in (5) need only be injective as noted in R3041. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two cubic templates with multi-translate bounds, the error independent of the number of translates for all correlated paths of unforced words, and the full determinant comparison recovered by forcing one pair. |
| argument | [Argument](#argument) | Preservation of all graph and inverse tests, control of the lowest unit of the compressed spectrum, the common ordinary projection, dyadic transfer and the limiting pair formula on the same input. |
| dependency | [C3046](Yin_C_A3046_v1.md#decision-reviewed-translate-sums) | Graph replacement, (2) for the compression and (3) for its exceptional mass. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Both determinant encodings, graph construction before the last step, finite inverse moments, class and parameter transfers. |
| dependency | [C2929](Yin_C_A2929_v1.md#decision-reviewed-positive-alphabet) | The positive four-letter embedding and short tests. |
| dependency | [C2953](Yin_C_A2953_v1.md#decision-reviewed-square-selections) | The free pair hypothesis on the two letters in the evaluation group. |
| dependency | [C3008](Yin_C_A3008_v1.md#decision-reviewed-correlations) | Bound by the lowest trace unit, comparison for powers and correlated path replacement. |
| dependency | [C3007](Yin_C_A3007_v1.md#decision-reviewed-operator-weights) | Separate spectral laws and the error for arbitrary operator weights. |
| dependency | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Compact family, common cells, dyadic transfer and stability, with the relative elements in the evaluation group. |
| dependency | [C3011](Yin_C_A3011_v1.md#decision-reviewed-word-tests) | Unforced words, common projection construction (3), transfer and shifted estimates in the forced case. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Definition of the order of the assigned letter on a finite table. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | The binary differences of indices and simultaneous approximation on arbitrarily large amplifications. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The balanced arrays, the limit of one volume and the shifted estimate. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | The two-generator group and the tests forcing equality. |
| review | [R3041](../audits/reviews/Yin_R_A3041_v1.md#finding) | Independent review of both templates, all path and weight comparisons, the arithmetic cutoffs, the extended limit and the two choices of table. |
