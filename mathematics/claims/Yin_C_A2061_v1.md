---
author: Yin
---

# Polynomial growth of the coefficient spaces on all abelian cosets of a rational sum

In [C2046](Yin_C_A2046_v1.md#statement), when the square integrable output has a cover by finitely many abelian cosets and the group is sofic, one recovers a sum of rational functions.
The separate functions can be unbounded.
We show that on **every** finite-rank free abelian coset the actual Fourier coefficients satisfy the dimension bound used in [C2058](Yin_C_A2058_v1.md#polynomial-multiples-of-shifts).
In particular the support on each coset has algebraic closure a finite union of affine subspaces, with large translated lattice boxes on every positive-dimensional component.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The key is to consider the differences of one coefficient jointly in its torus variables and the character parameters of all its intersections.
Their uniform square integrability follows from the total alone, and we can read off the positions outside the other cosets by taking a Fourier coefficient in the parameters.

## Statement

Let \(G\) be any discrete group with its left regular representation, group trace and affiliated algebra \(U_G\).
Write
\[
             \mathcal V_G=\sum_{g,H}g\,\operatorname{Frac}\mathbb CH
\]
using finite sums over group elements and finitely generated free abelian subgroups.
Assume \(u\in\mathcal V_G\cap L^2(\mathcal N(G))\).
On **any** \(gH\) of this kind, identify \(H\) with \(\mathbb Z^r\) in any basis and put \(a(n)=\widehat u(g n)\), with \(n\) denoting the corresponding group element.
Then
\[
    \boxed{\quad
            \dim_{\mathbb C}\operatorname{span}
              \{n^\alpha a(n+h):|\alpha|_1\le N,\ |h|_\infty\le N\}
                             =O((1+N)^r).\quad}                      \tag{1}
\]
The same conclusion holds on right cosets by conjugation.
The constant may depend on the input and the coset.
In fact for any expression \(u=\sum_i g_i f_i\) with \(f_i\in\operatorname{Frac}\mathbb CH_i\), the actual coefficients can be partitioned on the **same list** of cosets, in any prescribed order, into square integrable terms satisfying (1) on their own subgroups.
A position belonging to several cosets is allocated to the first of them.
There is no assertion that the individual terms of this partition are rational functions.

The Zariski closure of \(\operatorname{supp}a\) in \(\mathbb C^r\) is a finite union of translates of complex spans of subgroups of \(\mathbb Z^r\) by integer points.
On every irreducible component of positive dimension the support contains translates of all finite subsets of a fixed lattice of full rank in that component, inside one coset.
Thus if \(u\notin\mathbb CG\), its support includes arbitrarily long progressions
\[
                        y,\ yh,\ \ldots,\ yh^{m-1}                   \tag{2}
\]
with a **fixed** infinite-order \(h\) and a possibly changing \(y\).
Indeed the original list covers the Fourier support, as proved below.
It even suffices for (2) to fail on each coset of the list, with the progression required to stay on that coset, to force \(u\in\mathbb CG\).

### Consequences for the finite-rank equation

Let \(G\) be finitely generated, torsion-free and sofic.
For square integrable \(u\) supported on a finite union of cosets of abelian subgroups, solvability of the original equation in [A0003](../tasks/Yin_T_A0003_v3.md#contract) implies all these conclusions.
Indeed that equation gives membership in the actual regular closure by [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected), thus in its rank closure.
[C2046 (1)](Yin_C_A2046_v1.md#statement) then gives the hypothesis on \(u\), using just the finitely generated subgroups on the labels of each fraction.
The same reasoning applies directly to square integrable elements of that rank closure with the stated support.
If (2) fails, this proves the equivalences
\[
      u\text{ satisfies the original equation},\qquad
                            u\in D_G,\qquad u\in\mathbb CG .          \tag{3}
\]
Here \(D_G\) is the division closure of \(\mathbb CG\) in \(U_G\), and the reverse implications follow from the inclusions and C131 v1.

For example, consider support on a left translate of
\(\{a^n b^{n^2}:n\in\mathbb Z\}\) for two generators \(a,b\) of a copy of \(\mathbb Z^2\).
A progression of length three in this set would have to act on the right by a label in that copy, by its first two terms.
First-coordinate step \(s\) gives second difference \(2s^2\) of the second coordinates, so \(s=0\) and the progression is constant.
Thus only finite sums on this support pass (3).
The same applies on any finite union of left translates of this set since each such translate meets any progression with a fixed infinite-order step in at most two points.
For this last assertion, three visits at arbitrary distinct indices give a positive power of the step in the copy.
Taking the greatest common divisor of the two differences of indices gives a step in the copy by Bézout's identity, and a line with this nonzero direction meets the parabola at at most two points.

## Argument

### The dimension estimate under the elementary operations

For a rank \(r\) lattice \(H\) in integer coordinates, call \(\mathcal B(H)\) the space of square integrable functions whose coefficient sequences satisfy (1).
The bound is invariant under affine changes of integer basis by enlarging the two degree and shift bounds linearly.
Finite sums preserve it by taking sums of spans.
Multiplying the coefficients by a character changes the translated sequences by the same character and separate scalar factors.
Finitely supported sequences also satisfy the bound, by counting their possible positions after translation.

Restriction to any sublattice with its own exponent is [the affine restriction calculation of C2058](Yin_C_A2058_v1.md#affine-restrictions).
Extension by zero preserves the bound as well.
For a primitive subgroup use coordinates \((x,y)\) making it \(y=0\), with \(x\) of dimension \(s\).
Each shift in \(y\) then has only one occupied plane, and within that plane each polynomial restricts to a polynomial in \(x\) of no higher degree.
There are \(O((1+N)^{r-s})\) planes and the bound in each is \(O((1+N)^s)\).
For a finite-index subgroup split shifts into their finitely many residues.
In each residue translate the resulting support coset back to the subgroup.
The remaining shifts in its coordinates have size \(O(1+N)\) and restricting the polynomial does not raise its degree.
These two cases suffice by passing through the saturation.
Consequently the family meets the hypotheses of [C2059 (2)](Yin_C_A2059_v1.md#exact-cancellation).

There is one more operation we will need.
On the torus suppose \(g=q f\) with \(q\) a nonzero Laurent polynomial and \(f,g\) integrable.
If \(\widehat g\) satisfies (1), so does \(\widehat f\).
The argument is an extension of [the parameter calculation of C2058](Yin_C_A2058_v1.md#polynomial-multiples-of-shifts).
Write \(R=q q^*\) with \(q^*\) the conjugate on the torus.
For a fixed \(N\) and real \(s>2N+2\) take
\[
                       f_s=f R^s=g q^*R^{s-1}.
\]
Test the derivatives of order at most \(N\) of \(z^{-h} f_s\) for \(|h|_\infty\le N\) by integration against smooth functions, defining the derivatives by integration by parts.
They are distributions of order at most \(N\), so multiplication by \(C^N\) functions here is defined by multiplication on test functions.
The same applies to the derivatives of \(g\).
For these orders the product rule follows from the ordinary product rule in the pairing.

Each resulting derivative can be written as \(R^{s-1-N}\) times a sum of derivatives of \(g\) of orders at most \(N\) multiplied by Laurent polynomials of degree \(O(1+N)\) in both directions of every coordinate.
In fact at order \(j\) factor out \(R^{s-1-j}\).
Another differentiation of the common factor leaves a scalar times the derivative of \(R\) after removing \(R^{s-2-j}\).
Differentiating a term in the remaining sum costs at most an extra factor of \(R\).
At the end adjust the remaining exponent by a power at most \(N\).
All products are valid at the zeros of \(R\) by the choice of \(s\), since the real powers extend there by the positive-part powers with the needed differentiability.

Before multiplication by the common factor the dimension is \(O((1+N)^r)\) by (1) on \(\widehat g\).
Indeed the Fourier coefficients of a monomial times a derivative of \(g\) are polynomial multiples of a translate of \(\widehat g\).
Fourier coefficients separate these distributions, since the partial Fourier sums of a smooth test function converge with its derivatives through order \(N\), by integration by parts to any higher order giving summable coefficient bounds.
Multiplication by the common \(C^N\) factor does not increase dimension.
Thus the required coefficient spaces for \(f_s\) have the same polynomial bound, uniformly in \(s>2N+2\).
Every finite evaluation minor violating it vanishes for those real \(s\), hence throughout \(\operatorname{Re}s>0\) by holomorphy of the coefficient integrals.
Letting \(s\downarrow0\) gives the bound for \(f\) by dominated convergence and finite-dimensional separation by evaluations.

### Extracting the part outside all other cosets

Use \(\mathcal M(H)=K_H\mathcal B(H)\) as in C2059 (2).
It contains every fraction over \(H\).
We prove the partition assertion for sums
\[
                   u=\sum_i g_i f_i,\qquad
                   f_i\in\mathcal M(H_i),\quad u\in L^2.
\]
Take the **last** coset in the prescribed order, with index \(i\), and use \(H=H_i\), \(h_j,E_j,J\) as in [C2059 (1)](Yin_C_A2059_v1.md#statement).
On the compact parameter group \(\prod_{j\in J}\widehat{H/E_j}\) and the original torus \(\widehat H\), consider
\[
       B(\chi,z)=
            \prod_{j\in J}(I-\overline{\chi_j(h_j)}R_{\chi_j}) f_i(z).
                                                                    \tag{4}
\]
It is a measurable function of both variables, using any measurable representative and the translations on the torus.
By C2059 its squared integral in \(z\) for every fixed \(\chi\) is at most \(4^{|J|}\|u\|_2^2\).
Consequently it is jointly square integrable.
Averaging it over the parameter group gives a function \(a_i\) with
\[
               \widehat a_i(h)=\widehat u(g_i h)
                          \prod_{j\in J}\mathbf1_{\{h\notin h_jE_j\}}.
                                                                    \tag{5}
\]
Indeed the coefficient in (4) is \(\widehat u(g_i h)\) times the product of \(1-\chi_j(h_j^{-1}h)\), and orthogonality of characters gives (5) with the independent parameters.
In particular we do not integrate \(f_i\) separately.

We claim that \(a_i\in\mathcal B(H)\).
Each parameter group is a torus times a finite group by the cyclic decomposition of \(H/E_j\).
Fix one combination of its finite coordinates.
We show that on the product of the remaining parameter torus with \(\widehat H\), (4) satisfies (1) with the combined lattice dimension.
Choose a nonzero Laurent polynomial \(q\) on \(H\) with \(g=q f_i\in\mathcal B(H)\).
For \(D\subseteq J\) put \(\chi_D=\prod_{j\in D}\chi_j\) on \(H\).
After multiplication by
\[
                         \prod_{D\subseteq J} q(\chi_D z)
\]
the function (4) becomes a finite sum of joint Laurent polynomial multiples of \(g(\chi_D z)\).
This common multiplier is nonzero, since for every fixed choice of the parameters each factor is a translate of a nonzero Laurent polynomial in \(z\).
The coefficients of \(g(\chi_D z)\) are those of \(g\), multiplied by a fixed character for the finite coordinates and extended by zero to the combined lattice along a graph subgroup.
In detail a monomial of index \(h\) retains its \(z\)-index \(h\) and gains the parameter indices given by the free coordinates of its images in \(H/E_j\) for \(j\in D\), with zero elsewhere.
This calculation passes from polynomials to square integrable \(g\) by isometry, since each \(z\)-translation preserves Haar measure.
Thus the cleared function satisfies (1).
The division argument just proved gives the same conclusion for (4).

The average in the torus parameters is restriction of this coefficient sequence to zero parameter indices.
The finite coordinates require only a finite linear combination.
This proves the claim, including the case of no parameters.

### Returning the other pieces to their intersections

For each choice of characters the difference product in (4) takes \(a_i\) to \(B(\chi,\cdot)\).
Indeed the Fourier formula for (4) already vanishes at every position removed by the indicators in (5).
Thus the product kills \(f_i-a_i\) in the affiliated algebra.
By [C2059 (3)](Yin_C_A2059_v1.md#exact-cancellation),
\[
                         f_i-a_i\in
                              \sum_{j\in J}h_j\mathcal M(E_j).
\]
After translation by \(g_i\) these are terms on the actual intersections with earlier cosets.
Add them to their respective earlier summands, which preserves the coefficient condition by translation and extension by zero after clearing.
The new total is \(u-g_i a_i\), still square integrable, and its Fourier vector agrees with the old one at every position of the earlier cosets.
Induction on the number of summands gives the desired partition.
For the empty sum the total vanishes, so this also proves there is no support outside the list.

Restrict this finite partition to any \(gH\).
On intersecting a coset of the list with \(gH\) one gets either the empty set or a translate of the intersection of the subgroups.
The term is thus given by restriction and translation in its original lattice, followed by extension by zero and translation in \(H\).
This gives (1) on every such coset.
The argument would not be justified by taking the Fourier coefficients of the initial \(f_i\) separately.

### The algebraic closure of the support

For clarity apply [the component argument of C2058](Yin_C_A2058_v1.md#finding-a-lattice-on-which-the-support-is-dense) to any sequence satisfying (1).
Every irreducible component of its support closure maximal under inclusion up to lattice translations is an affine space of the indicated form.
For finite components this just means a point of the lattice.
In the infinite case the proof there uses only (1) and the maximality of the chosen component.

All other components have this form too, by induction on the ambient rank.
Indeed such a component \(C\) lies in a lattice translate \(L\) of a maximal component.
If a maximal component were the entire ambient space it would be the only component.
Thus \(L\) has strictly smaller dimension.
Restrict to its integer lattice.
This preserves the dimension estimate with the smaller exponent and \(C\) is still a component of the restricted closure.
In fact the original support points on \(C\) away from other components are dense there, and any larger irreducible set in the restricted closure would also be in the original closure.
Apply the induction hypothesis to conclude.
The zero-dimensional start is immediate.

Finally restrict to the integer lattice of each positive-dimensional component.
The support is dense there, and the [shift maps of C2058](Yin_C_A2058_v1.md#shift-maps-on-the-graph-of-a-sequence) give translated boxes of all sizes in one residue of a finite-index sublattice there.
This proves the full-rank assertion and the fixed-step consequence (2).
These tests give necessary structure of the Fourier coefficients under the abelian coset hypothesis.
They do not give division-closure membership from the dimension bound alone or remove soficity from the use of C2046.

## Current assessment

[Selected decision](#decision-reviewed-all-abelian-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:52 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension bound (1) on every finite-rank free abelian coset, the prescribed partition, algebraic closure and full-rank boxes, fixed steps and the sofic finite-rank criterion (3). |
| argument | [Argument](#argument) | Division by a Laurent polynomial with integrable result, parameter averaging, transfers to the earlier cosets, affine restrictions, all components of the closure and the applications. |
| dependency | [C2058](Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | Growth argument by differentiation with a parameter, restrictions to affine lattices, maximal components and shifts preserving a dominant component. |
| dependency | [C2059](Yin_C_A2059_v1.md#decision-reviewed-character-differences) | The character formula with a uniform square norm bound and the transfer criterion (3) for the chosen coefficient spaces. |
| dependency | [C2046](Yin_C_A2046_v1.md#decision-reviewed-output-cosets) | Recovery of translated rational functions for the specified rank closure and abelian coset cover on a sofic group. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the regular closure for the original unrestricted equation. |

### Decision reviewed-all-abelian-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:57 |
| status | proved |
| reason | I accept the bounds, support conclusions and the finite-rank criterion with their stated hypotheses. The square integrable allocation need not be a partition into rational functions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Dimension bound (1) on every finite-rank free abelian coset, the prescribed partition, algebraic closure and full-rank boxes, fixed steps and the sofic finite-rank criterion (3). |
| argument | [Argument](#argument) | Division by a Laurent polynomial with integrable result, parameter averaging, transfers to the earlier cosets, affine restrictions, all components of the closure and the applications. |
| dependency | [C2058](Yin_C_A2058_v1.md#decision-reviewed-translated-boxes) | Growth argument by differentiation with a parameter, restrictions to affine lattices, maximal components and shifts preserving a dominant component. |
| dependency | [C2059](Yin_C_A2059_v1.md#decision-reviewed-character-differences) | The character formula with a uniform square norm bound and the transfer criterion (3) for the chosen coefficient spaces. |
| dependency | [C2046](Yin_C_A2046_v1.md#decision-reviewed-output-cosets) | Recovery of translated rational functions for the specified rank closure and abelian coset cover on a sofic group. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the regular closure for the original unrestricted equation. |
| review | [R2028](../audits/reviews/Yin_R_A2028_v1.md#finding) | Independent review of the distribution argument, the joint parameter spaces, the partition and each component, including the scope of the equivalence. |
