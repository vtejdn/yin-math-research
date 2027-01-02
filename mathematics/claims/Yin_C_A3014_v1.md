---
author: Yin
---

# Finite-place invariance and an archimedean series for the integer power coefficients

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I checked on 2 January 2027 UTC a proposal of agent-S to apply [OpenAI, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6) to the entire tensor of coefficients in [C2935](Yin_C_A2935_v1.md#a-single-positive-coefficient).
The proposal uses interpolation and a linear functional pairing with the tensor itself.
I use the simultaneous changes in [C3013](Yin_C_A3013_v1.md#statement), quantify the required real norm change and distinguish the original tensor from a scalar obtained by identifying its coordinates with those of a second copy.

## Statement

### Placed coefficient tensors

Use the single-column construction, groups, rows, partial augmentations and notation \(W^{(i,S)}_{n,q}(B;m)\) of C3013, including the preparation \(X_B\) and its positive integer budget.
Use \(N=n-q\).
Take the field \(\mathbb Q(\mathrm i)\), with \(\mathrm i^2=-1\).
Place the \(q\) sites at any points of the plane.
Use a finite coefficient space at each site containing the required group coordinates, allowing zero padding.
Write \(\mathscr H\) for the geometric functional, \(P_v\) for a local functional at scale \(\lambda>0\) in the support of the corresponding distribution of Theorem A.1, and \(W(\mathcal A)\) for the mean width of the finite nonempty set of points \(\mathcal A\).
Fix the same functionals when comparing different tensors.

For \(T=W^{(i,S)}_{n,q}(B;m)\) the following hold.

1. \(\mathscr H(T)\) and **every finite-place value** \(P_v(T)\) are those of the tensor
   \[
         \sum_{\ell_1+\cdots+\ell_q=N}
                   e_{\ell_1}\otimes\cdots\otimes e_{\ell_q},
                     \qquad 0\le\ell_j\le N,                          \tag{1}
   \]
   using the indicated coordinate basis.
   Every matrix flattening with at least one whole site on each side and no split site has rank \(N+1\) and all nonzero Smith factors one.
   The maximum norm of the coefficients at every finite place is one.
   For comparison with the input \(B=0\) in the same group one can additionally use the **same** integral basis changes for all the simultaneous tests of C3013, including the prescribed translates.
2. For the unique infinite place, with \(F(T)\) the Euclidean coefficient norm,
   \[
        |P_\infty(T)-\lambda\log F(T)|\le \mathscr H(T)
                  \le W(\mathcal A)\log(qN+1).                       \tag{2}
   \]
   The first inequality holds for any nonzero rational tensor at the same placement.
   The bound on \(\mathscr H\) uses the special tensor.

### The series at infinity

Use \(q=2^r,\ r\ge1,\ n=q^2,\ N=q^2-q,\ S=\{1\}\).
Write \(T_{i,q}(B)=W^{(i,\{1\})}_{q^2,q}(B;m)\).
For placements of uniformly bounded diameter and any fixed \(\lambda>0\) the series
\[
        \sum_{r\ge1} \frac{r}{q}\sum_{i=1}^{h}
                  \exp\left(\frac2q
                     \left(\frac{P_\infty(T_{i,q}(B))}{\lambda}
                                             -N\log m\right)\right)   \tag{3}
\]
is comparable to \(\mathcal S(B)\) of [C3012](Yin_C_A3012_v1.md#coefficients-and-their-norms) with the parameters of C3013.
Here and below \(q\) in a summand always means \(2^r\).
The comparison is uniform over the allowed local functionals, with computable constants given the diameter bound and \(\lambda\).
Thus the entire series tests the original individual and uniform lower bounds in the same quantifiers.
Yet on the same group one input can have finite and another infinite loss while agreeing on all the data of part 1 under the stated changes.
The infinite loss used for this example is on a group with torsion.

### What the change of real norms must cost

In the same notation define
\[
      A_q=\max_i
            \left(\frac{F(T_{i,q}(B))}{F(T_{i,q}(0))}\right)^{1/q}.
\]
Then \(\sum_{r\ge1}r A_q^2/q\) is again comparable to \(\mathcal S(B)\), now with constants depending only on \(k,b,m\).
If \(\mathcal P_G(B)=-\infty\), then
\[
          \limsup_{r\to\infty}\frac{\log A_{2^r}}{\log(2^r)}
                            =\tfrac12 .                               \tag{4}
\]
On each finite choice of coefficient spaces, any common site map taking the zero-input tensors to the indicated tensors for all rows on the \(q\) sites has operator norm at least \(A_q\) in the real Euclidean norms.
If different maps are used at the sites but kept the same across the rows, the geometric mean of their norms has the same lower bound.
This assertion uses a tensor product of the site maps.

One can instead read the series using finite places **after an additional pairing**.
For each tensor \(T=T_{i,q}(B)\) let \(N(T)\) be the positive integer obtained by bilinearly pairing two copies in the group basis at all sites.
The series
\[
       \sum_{r\ge1}\frac{r}{q}\sum_{i=1}^{h}
       \exp\left(
              \frac{\sum_p v_p(N(T_{i,q}(B)))\log p-2N\log m}{q}
           \right)                                                   \tag{5}
\]
equals \(\mathcal S(B)\) exactly.
Here \(v_p\) is the ordinary integer valuation at the rational prime \(p\).
Thus equality of individual finite-place values before pairing does not extend to all the paired scalars in the example with different losses.

## Argument

### The source and its use

I checked the definitions on [p. 5](../literature/pdf/Ope26k.pdf#page=5), the full statement of [Theorem A.1 on p. 6](../literature/pdf/Ope26k.pdf#page=6), including the rendered formulas, and the product inequality discussion on [p. 7](../literature/pdf/Ope26k.pdf#page=7).
This is the [OpenAI preprint dated 9 December 2026](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf) at the indicated commit.
I accept the theorem at the following scope and did not re-audit the existence proof.

* The field here is totally imaginary and its sole archimedean place has weight one.
  The tensors and linear operations below are over the number field and in finite dimensions.
  I use the rules for functionals in the supports of the distributions.
* Parts (1)–(2) give geometric monotonicity under restrictions, local monotonicity under single-point contractions, the scalar rules, additivity on products and the value \(W(\mathcal A)\log l\) of the geometric functional on the shared label of size \(l\).
  These cover grouping at coincident points.
* I use the upper bound in part (3) and part (4) with a uniform geometric increase verified below, including arbitrary extra legs.
  The second inequality of part (3) will only be used to identify the direction of comparison.

This application concerns ordinary tensors of group coefficients.
It makes no extension of the theorem to a von Neumann algebra or a regular trace.
The triangular changes, the norm criterion and the valuation identity in (5) do not require the existence of these functionals.

### Reduction over the integers

Use the [largest heights in C3013 (3)](Yin_C_A3013_v1.md#the-largest-height-at-each-length).
For a fixed \(i,S,m\) the coefficients \(a^{(S)}_{i,\ell}(B;m)\), \(0\le\ell\le N\), can be taken as distinct vectors of a common integral basis.
Indeed the constant is the unit, and every new vector has a highest height with a unique coordinate there of coefficient \(1\) or \(-1\), above all previous heights.
Replacing those coordinate vectors successively gives a triangular basis change with unit determinant in absolute value on a finite coordinate set containing their supports.
This applies to any \(S\) in C3013, including all copies or just the first.

In the resulting basis, [C3012 (5)](Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors) gives the entries
\[
             m^{N-\sum_j\ell_j}\mathbf1_{\{\sum_j\ell_j\le N\}}
\]
with zero padding, interpreting entries beyond the cutoff as zero.
On the first leg replace each coordinate indexed by \(\ell\) by that coordinate minus \(m\) times the next one, using zero beyond \(N\).
This is a simultaneous unit upper triangular operation.
It gives exactly (1).
Any flattening across two nonempty groups of sites has at most \(N+1\) different nonzero rows, indexed by the total length on the row side.
Keep just one varying index on each side and fix all others at zero.
This gives a unit anti-diagonal submatrix of size \(N+1\), proving the rank and the Smith assertion since the changes were unimodular on the two sides.
The tensor in (1) is primitive also when \(q=1\).

Geometrically, all the changes and their inverses are restrictions acting at the sites.
At each finite place an integral unimodular change and its inverse have operator norm at most one for the maximum norm, by the ultrametric inequality.
This remains true after tensoring with identities or grouping several changes at a point.
Padding and deleting zero coordinates are also contractions in both directions on the relevant tensors.
Hence all values in part 1 and the finite maximum norms are preserved.
For simultaneous comparison with \(B=0\) use the [finite lattices of C3013](Yin_C_A3013_v1.md#finite-lattices) instead of the difference operation, which depended on \(m\).
This applies to every finite collection and permits independent choices of placements for its members.
It also preserves the values of linear combinations in a common format when all the same site maps apply.

### The two inequalities at infinity

A simple nonzero tensor has geometric value zero by local restrictions to and from the scalar unit.
The tensor (1) is the coefficient of degree \(N\) in
\[
                 \left(\sum_{\ell=0}^N e_\ell t^\ell\right)^{\otimes q}.
\]
The polynomial has degree at most \(qN\).
Interpolation at \(qN+1\) distinct rational numbers writes the coefficient as a linear combination of that many simple tensors.
Such a sum is a restriction of the shared label of that size on \(\mathcal A\), by sending each coordinate at a point to the corresponding group of vectors and including each scalar multiplier at one point.
Thus \(\mathscr H(T)\le W(\mathcal A)\log(qN+1)\).
This also handles \(N=0\).

For any nonzero rational tensor \(T\), use the rational linear operation \(L_T\) pairing with \(T\) in the given basis.
Its operator norm at infinity is \(F(T)\) by the Euclidean formula.
For a tensor with arbitrary extra legs, tensoring first with \(T\) and applying the coordinate pairings at each point realizes \(L_T\) on the designated legs.
The increase in \(\mathscr H\) is at most \(\mathscr H(T)\) by additivity and restriction.
Apply Theorem A.1 (4) and the scalar rule to obtain
\[
     2\lambda\log F(T)=P_\infty(L_T T)
             \le P_\infty(T)+\mathscr H(T)+\lambda\log F(T).
\]
Here \(L_T T=F(T)^2>0\) since the entries are rational.
This is the lower bound in (2).
The other side is Theorem A.1 (3).

For a placement of diameter at most \(D\), the Gaussian definition of the mean width on p. 6 gives \(W(\mathcal A)\le \sqrt{2\pi}\,D\,\mathbb E\|g\|\) by subtracting one point before taking the maximum, with \(g\) standard Gaussian in two dimensions.
The right side is at most \(2\sqrt\pi D\) by Cauchy–Schwarz.
With \(N=q^2-q\), each term in (3) thus differs from the corresponding term of \(\mathcal S(B)\) by a factor between
\[
              \exp\left(-\frac{4\sqrt\pi D\log(qN+1)}{\lambda q}\right)
              \quad\text{and}\quad
              \exp\left(\frac{4\sqrt\pi D\log(qN+1)}{\lambda q}\right).
\]
Both tend to one with effective uniform bounds.
This proves the assertion about (3).

### The size of an archimedean change of basis

For \(B=0\) the matrix \(X_0\) of C3013 has just the column \(u\) of trinomials.
Its only nonzero singular band has squared variable \(u^*u\ge h I\), by the circle estimate there.
Thus the multiplier \(x/(m/q+x^2)\) in C3012 (2) is bounded by \(1/h\) on this band and is zero at zero.
It follows that \(F_{i,q}(0)^{2/q}\) is bounded above by a computable constant depending only on \(k,b,m\), and is at least one by positivity and the constant term in the [length comparison of C3012](Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors).
The same lower bound holds for every \(B\).
Taking the maximum over the fixed \(h\) rows instead of the sum changes the comparison by at most \(h\).
This gives the series comparison for \(A_q\), since the normalizing power of \(m\) cancels from the ratios.

For general inputs \(x/(m/q+x^2)\le\tfrac12\sqrt{q/m}\) on \(x\ge0\), so \(A_q^2\le C(k,b,m)q\).
If for some \(\epsilon>0\) one had \(A_q\le q^{1/2-\epsilon}\) eventually along these powers of two, the series would converge by comparison with \(\sum_r r\,2^{-2r\epsilon}\).
C3013 would give finite loss.
This proves (4) for divergent inputs.
For site maps the tensor product operator norm is the product of the Euclidean operator norms, by singular value decomposition, and it bounds every indicated norm ratio before the \(q\)-th root.
This proves the assertion about the changes of coordinates.

In the group of the [integral divergent scalar of C1114](Yin_C_A1114_v1.md#statement), use \(B\) that scalar, \(k=1\), and the zero input with the same coefficient budget and parameters.
Equations (1)–(3) above apply to both.
The comparison of (3) and [C3012 (3)](Yin_C_A3012_v1.md#coefficients-and-their-norms) with the change of C3013 gives convergence only at the zero input.
In particular there is no bound on (3) from the stated pointwise finite-place values and geometric values that would always be finite on such data at the zero input and hold for both inputs.

### What changes under pairing

On a rational tensor integral at every finite place and primitive there, the local upper bound of Theorem A.1 (3) gives \(P_v(T)\le\mathscr H(T)\) at each finite place.
The product inequality gives
\[
           \mathbb E P_\infty(T)\ge \mathscr H(T)
                 +\sum_{v\ {\rm finite}}n_v
                            (\mathscr H(T)-\mathbb E P_v(T))
\]
in this field, with \(n_v\) the local degree divided by the field degree as on p. 5.
The sum converges by the theorem.
It gives a lower bound, whereas boundedness of (3) asks for upper control.
In the comparison just given its entire right side is the same at the two inputs.

With the extra group basis pairing, \(N(T)=\sum_x T_x^2=F(T)^2\) by definition, summing over all multi-indices.
The fundamental theorem of arithmetic gives \(\log N(T)=\sum_p v_p(N(T))\log p\), including value zero when \(N(T)=1\).
This proves (5) with no tensor functional as an assumption.
If all the paired scalars had the same finite valuations at the two inputs, their series would agree, contrary to (3) and the example.
The maps in C3013 need not preserve this pairing.
Formula (5) gives no bound on its prime contributions.

## Current assessment

[Selected decision](#decision-reviewed-adelic-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:27 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All individual finite-place values and geometric values agree with a single length tensor. At infinity a weighted series detects the two determinant questions. The scale of any real comparison, the direction of the product inequality and the identity after a specified group basis pairing. |
| argument | [Argument](#argument) | Triangular reduction and a difference at one site, interpolation, uniform geometric increase for a rational linear functional, comparison with the coefficient series, and elementary prime factorization. |
| dependency | [C3013](Yin_C_A3013_v1.md#statement) | Single-column preparation, compatible integral changes of basis and highest coefficients over the integers. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Independent coefficient expansion, estimates on the real norms and summation criterion. |
| dependency | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 (1)–(4) for ordinary placed tensors over the indicated totally imaginary field, with the definitions on pages 5–6 and local and global bounds on pages 6–7. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | An integral scalar of infinite loss at a fixed group with torsion. |
| support | [C2935](Yin_C_A2935_v1.md#decision-reviewed-single-median) | The choice of powers and the designated entry. |

### Decision reviewed-adelic-coefficients

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:33 |
| status | proved |
| reason | The common integral comparison fixes every finite-place value at the stated placements. The rational pairing and the height of the interpolated tensor control the archimedean error in each summand, with the original upper-bound question still required. Pairing in the group basis gives a separate exact formula. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All individual finite-place values and geometric values agree with a single length tensor. At infinity a weighted series detects the two determinant questions. The scale of any real comparison, the direction of the product inequality and the identity after a specified group basis pairing. |
| argument | [Argument](#argument) | Triangular reduction and a difference at one site, interpolation, uniform geometric increase for a rational linear functional, comparison with the coefficient series, and elementary prime factorization. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column preparation, compatible integral changes of basis and highest coefficients over the integers. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Independent coefficient expansion, estimates on the real norms and summation criterion. |
| dependency | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 (1)–(4) for ordinary placed tensors over the indicated totally imaginary field, with the definitions on pages 5–6 and local and global bounds on pages 6–7. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | An integral scalar of infinite loss at a fixed group with torsion. |
| support | [C2935](Yin_C_A2935_v1.md#decision-reviewed-single-median) | The choice of powers and the designated entry. |
| review | [R3008](../audits/reviews/Yin_R_A3008_v1.md#finding) | Independent verification of the full statement and proof, including Theorem A.1 at its stated scope, the uniform series comparison, the norm obstruction and the paired valuations. |
