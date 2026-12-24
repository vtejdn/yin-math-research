---
author: Yin
---
# When several rational functions of a lamp have the same logarithmic bounds as independent lamps

The rank test of [C1376](Yin_C_A1376_v1.md#a-single-column-and-row-for-each-function) also characterizes bounded differences of regularized logarithmic determinants for rational lamps.
The cost is uniform over all acting groups and all bounded couplings.
For monomials it depends only on the number of functions, provided their subset sums of exponents are distinct.
The comparison includes equations with denominators cleared, even when the rational functions have poles.

I obtained the estimates for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
I use [C1625](Yin_C_A1625_v1.md#statement) for the comparison at one site and compactness of the principal minor image after normalizing a coefficient.

## Statement

### Two choices of lamp functions

On a torus with Haar probability let \(f_i=a_i/b_i\), \(1\le i\le k\), be rational functions given by Laurent polynomials with \(b_i\) nonzero.
On a countable group \(\Gamma\), use an independent copy of the torus variable at each site of the regular action.
Write \(D_a,D_b,D_f\) for the diagonal multipliers with the indicated functions at each site, using \(D_f\) only for essentially bounded functions.
Write \(D_z\) for the same construction using \(k\) independent Haar circle coordinates \(z_i\).

Take a uniformly bounded stationary background \(A,B,C\) independent of the lamps, with dimensions, stationarity and regularization \(F_\epsilon\) as in [C1625](Yin_C_A1625_v1.md#single-site-comparison).
In particular these matrices may be arbitrary bounded convolutions over \(\Gamma\).
For group-ring inputs the operators with Laurent polynomial lamps are the regular ones over the corresponding wreath products by [C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
Consider the two systems
\[
           M_{a,b}=\begin{pmatrix}A&B D_a\\ C&-D_b\end{pmatrix},
           \qquad
           M_{z,1}=\begin{pmatrix}A&B D_z\\ C&-I\end{pmatrix}.        \tag{1}
\]
When all \(f_i\) are bounded also consider
\[
                       T_f=A+B D_f C,\qquad T_z=A+B D_z C.          \tag{2}
\]

The following are equivalent.

1. For all \(\lambda\in\mathbb C^k\) and \(H\in M_k(\mathbb C)\),
   \[
                   \det(I+\operatorname{diag}(f-\lambda)H)
                                      \ne0\quad\text{almost surely}. \tag{3}
   \]
2. In (1) the absolute difference of the two \(F_\epsilon\) is bounded by a constant depending only on the lists \(a,b\), for all the backgrounds, groups and all \(\epsilon>0\).
3. In (1) the two ranks agree even when testing only ordinary complex matrices over the trivial group with \(m=n=k\).

When (2) is defined the analogous two tests for (2) are each equivalent to (3) as well.
At equal ranks every comparison passes to the logarithms omitting zero, with the same cost in both inequalities in the extended reals.
Thus for convolution coefficients the rank formula of C1376 and the uniform logarithmic comparison have the same condition.

### Monomials

Take \(a_i=x^{v_i}\), \(v_i\in\mathbb Z^d\), \(b_i=1\).
Then (3) holds precisely when all \(2^k\) subset sums of the \(v_i\) are different.
In that case a cost for either (1) or (2) is
\[
                      k\log 3+\log\binom{2^k-1}{2^{k-1}} .         \tag{4}
\]
This is independent of \(d\) and the exponents.
For given lists of coefficients in the general Laurent case, the costs when (3) holds can also be chosen uniformly over the exponents and the dimension.

## Argument

### A compact set of determinants

For any subset \(S\) of the \(k\) indices use the polynomials
\[
            p(y)=\det(P+Q\operatorname{diag}(y_i:i\in S))
\]
for complex square \(P,Q\) of size \(|S|\).
For \(S=\varnothing\) use the polynomial one.
Normalize any nonzero polynomial by its largest coefficient modulus.
The resulting family for each \(S\) is compact in coefficient space.
This is the compactness consequence of [Lin and Sturmfels, Theorem 1 and (1)](../audits/literature/LS09/readme.md#yin).
Here is a direct proof in the needed topology.

Each coefficient is a determinant choosing one column from each pair of corresponding columns.
By swapping columns within pairs one can move a largest coefficient to the constant position.
This permutes the coefficients, since the column positions remain fixed.
There are finitely many swaps to consider.
Dividing by the resulting constant of modulus one leaves \(\det(I+H\operatorname{diag} y)\) with every principal minor of \(H\) of modulus at most one.
By [the diagonal scaling argument of C960](Yin_C_A0960_v1.md#scaling-the-error), a positive diagonal conjugation then bounds every entry by a constant depending only on the size.
Indeed, if the largest cycle geometric mean is \(\rho\ge1\), some principal minor on \(j\ge1\) indices has modulus at least \(c_{|S|}\rho^j\).
The scaling can bound every entry by \(\max(1,\rho)\), including when all cycle products vanish.
Diagonal similarity preserves all the coefficients.
Taking subsequences of the bounded matrices and the constant phases proves compactness, since the phase can be restored by multiplying a row, and swapping back again gives the required form.

Condition (3) means exactly that every such nonzero \(p\) stays nonzero as a rational function under \(y_i=f_i\).
Indeed unused indices may be filled by identity blocks, and for a nonzero polynomial choose a numerical point \(\lambda\) with \(p(\lambda)\ne0\).
Factoring out \(P+Q\operatorname{diag}\lambda\) gives the test (3) up to a nonzero scalar, using \(\det(I+UV)=\det(I+VU)\).
The converse follows since the polynomial in that test is one at \(\lambda\).
Nonzero Laurent polynomials vanish on a null set by induction in the number of variables.

Consequently under (3) the nonzero cleared polynomials
\[
                   p(f_i:i\in S)\prod_{i\in S} b_i                \tag{5}
\]
for normalized \(p\) have a common positive lower bound on their maximum coefficient modulus and a finite upper bound on the sum of those moduli.
Indeed clearing gives a fixed linear map on the coefficient vectors with no zero on the compact set.
For fixed lists of input coefficients there are just finitely many such maps up to labeling the resulting monomials, since only coincidences among finitely many products matter.
Keep just the maps for which (3) holds.
The number of monomials has a common finite bound as well.

By [the sparse coefficient estimate of C1614 (5)](Yin_C_A1614_v1.md#sparse-coefficients), the Haar integral of the logarithm of the absolute value of (5) lies in a fixed bounded interval.
Indeed the lower bound is the logarithm of the largest coefficient modulus minus the logarithm of the largest binomial coefficient at order one below the number of monomials.
The upper bound follows by the coefficient sum.
The same reasoning bounds the logarithmic integrals of the individual \(b_i\) uniformly over all permitted coincidences.
The normalized polynomials on independent \(z_i\) satisfy the same type of estimates.

### Comparisons with and without denominators

For bounded \(f\), the single-site tests in (1) of C1625 for (2) are the logarithms of the moduli of \(p(f)\) and \(p(z)\) with \(p(y)=\det(I+H\operatorname{diag} y)\).
Both integrals differ by bounded amounts from the logarithm of the largest coefficient modulus of \(p\), using (5) and subtracting the integrals of the \(\log|b_i|\).
Thus C1625 gives the asserted comparison for (2).
There is no need for a common bound on the essential suprema as the Laurent exponents vary, since the comparison constant is determined by the single-site integrals.

For (1), multiply the last \(k\) columns at each site by independent Haar phases \(\eta_i\), independently also of the original fields.
This right unitary does not change any \(F_\epsilon\), by cyclicity of the expected trace.
We can now use C1625 with the mark of size \(2k\)
\[
      X=\begin{pmatrix}
          \operatorname{diag}(\eta_i a_i)&0\\
          \operatorname{diag}(\eta_i b_i)&0
        \end{pmatrix}.
\]
Indeed use the first block column of this mark, acting on the last \(k\) inputs and followed by the block diagonal coupling \(B,-I\), keeping the first \(n\) inputs in the constant term.
For comparison take \(a_i=z_i,\ b_i=1\) with the same phase law.

Every single-site test reduces by \(\det(I+XH)=\det(I+HX)\) to the logarithm of the modulus of
\[
           \det(I_k+H_1\operatorname{diag}(\eta_i a_i)
                         +H_2\operatorname{diag}(\eta_i b_i))
             =\sum_S \eta_S p_S(f)\prod_{i\in S} b_i ,              \tag{6}
\]
where \(\eta_S=\prod_{i\in S}\eta_i\), \(H_1,H_2\) are the two upper blocks of \(H\), and
\[
       p_S(y)=\det(H_2[S,S]+H_1[S,S]\operatorname{diag}(y_i:i\in S)).
\]
Let \(c\) be the largest coefficient modulus over all \(p_S\), at least one from the empty set.
For either system the integral of the logarithm of the modulus of (6) is at most \(\log c+O(1)\), by the upper bounds for the coefficient sums in (5).
It is at least \(\log c-O(1)\).
Indeed integration first over the \(\eta\) variables bounds the logarithm from below by the logarithm of the modulus of any one coefficient in \(\eta\).
For a polynomial of degree at most one in each variable this follows successively from the one-variable mean of \(\log|a+z b|\), equal to \(\log\max(|a|,|b|)\).
Select a subset realizing \(c\) and use (5).
All these integrations may first be taken with a common upper bound subtracted, so zero values present no interchange problem.
This proves the two single-site inequalities uniformly and C1625 gives the result even with poles in the ratios.

Each comparison forces equal kernel traces by C1625.
If (3) fails, take \(m=n=k\) with \(A=I-\operatorname{diag}(\lambda)H,\ B=I,\ C=H\) on the trivial group.
For (2) the numerical determinant vanishes almost surely after substitution, whereas the independent substitution gives a nonzero polynomial since the value at \(\lambda\) is one.
For (1) elimination of the lower block gives exactly the same determinant times \(\prod_i(-b_i)\) on the common domain of definition.
This reasoning applies even with poles.
The two ranks differ, proving necessity.

### Counting the monomials

If the subset sums are distinct, substitution of \(x^{v_i}\) in any multi-affine polynomial preserves the full list of nonzero coefficients up to their order.
In (6) each subset contributes at most \(2^{|S|}\) terms.
Thus either logarithmic integral in that test is between
\[
              \log c-\log\binom{2^k-1}{2^{k-1}}
                 \quad\text{and}\quad
              \log c+k\log3 .
\]
For the lower bound use a single coefficient of the phases as above and at most \(2^k\) characters in it.
For the upper bound sum \(2^{|S|}\) over all subsets.
The same estimates apply directly in (2), proving (4).

Conversely, from a collision cancel common indices to get distinct disjoint \(I,J\) with equal exponent sum.
The polynomial \(\prod_{i\in I} y_i-\prod_{j\in J} y_j\) is of the determinant form above.
For a single index this is immediate.
Otherwise on \(I\cup J\) use the identity permutation and a permutation consisting of one cycle through all indices.
In the identity positions place \(y_i\) for \(i\in I\) and one otherwise, and in the cycle positions of each column place \(y_j\) for \(j\in J\) and one otherwise.
Choose one sign on the cycle so that its signed product has negative sign.
The only contributing permutations are the two specified, since taking one cycle position forces the next.
This nonzero polynomial vanishes after substitution, contradicting (3).

## Current assessment

[Selected decision](#decision-reviewed-rational-lamps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:56 |
| status | open |
| reason | The coefficient compactness, treatment of poles, constants uniform in the exponents and necessity of the criterion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact criterion for comparing logarithms at all regularizations with independent lamps, for bounded rational functions and equations with denominators cleared, including an exponent-independent monomial estimate. |
| argument | [Argument](#argument) | Normalize the coefficient chart of principal minors by diagonal scaling, bound the cleared torus integrals and compare the block equations after inserting independent column phases. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | The single-site comparison with stationary backgrounds, ranks and passage to positive logarithmic integrals. |
| dependency | [C960](Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) | Bound on cycle geometric means by principal minors and bounded representatives under diagonal similarity. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Coefficient bounds in terms of Mahler measure at fixed numbers of characters. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Regular orbit model and comparison to the criterion in its rank formula. |
| support | [LS09](../audits/literature/LS09/readme.md#yin) | Attribution for closedness of the principal minor image, proved at the needed scope here. |

### Decision reviewed-rational-lamps

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:01 |
| status | proved |
| reason | I accept the proof after checking compactness in the normalized charts, the independent phases in the cleared equations and the uniform monomial count against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact criterion for comparing logarithms at all regularizations with independent lamps, for bounded rational functions and equations with denominators cleared, including an exponent-independent monomial estimate. |
| argument | [Argument](#argument) | Normalize the coefficient chart of principal minors by diagonal scaling, bound the cleared torus integrals and compare the block equations after inserting independent column phases. |
| dependency | [C1625](Yin_C_A1625_v1.md#decision-reviewed-single-site-cost) | The single-site comparison with stationary backgrounds, ranks and passage to positive logarithmic integrals. |
| dependency | [C960](Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) | Bound on cycle geometric means by principal minors and bounded representatives under diagonal similarity. |
| dependency | [C1614](Yin_C_A1614_v1.md#decision-reviewed-sparse-minors) | Coefficient bounds in terms of Mahler measure at fixed numbers of characters. |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Regular orbit model and comparison to the criterion in its rank formula. |
| support | [LS09](../audits/literature/LS09/readme.md#yin) | Attribution for closedness of the principal minor image, proved at the needed scope here. |
| review | [R1586](../audits/reviews/Yin_R_A1586_v1.md#finding) | Independent inspection of the equivalences, coefficient normalization, poles, stationary comparisons, exponent bounds and necessity. |
