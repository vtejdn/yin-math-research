---
author: Yin
---

# One invariant density for a family of free sum estimates

For a fixed finite list the sizes of its entries can be distributed between rows and columns.
Here one density will work simultaneously for many lists.
The proof first chooses projections at geometric scales.
The two costs of these projections control the trace of the density and the Hilbert space norm after division by the sum of its left and right powers.

## Statement

### Testing mixtures of lists

Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Fix \(0<p<2\), \(\alpha=1/p-1/2\), and write
\[
                     J(b)y=(b y+y b)/2.
\]
Let \(\mathscr A\) be any nonempty family of nonempty finite lists \(a=(a_i)\) of elements of \(L^0(\mathcal M)\).
The lengths may vary.
Let any group \(G\) act by trace-preserving star automorphisms on \(\mathcal M\), preserving \(\mathscr A\) under the entrywise action.
One may take the trivial group.

For finitely many lists \(a^h\in\mathscr A\) and a probability vector \(\lambda\) on them form
\[
                      D=\sum_{h,i}\sqrt{\lambda_h}\,a_i^h\otimes c_{hi},
                                                                    \tag{1}
\]
where the \(c_{hi}\) are a standard free circular family with variance one.
Use the product state.
The following quantities are comparable by positive constants depending only on \(p\), allowing infinity.

1. \(K\), the supremum of \(\|D\|_p\) over all these choices.
2. The same supremum allowing **any** orthonormal system in any tracial \(L^2\) for the \(c_{hi}\).
3. The infimum of
   \[
                   \sup_{a\in\mathscr A}
                           \left(\sum_i\|y_i(a)\|_2^2\right)^{1/2}
   \]
   over a **single** faithful density \(f\in L^1(\mathcal M^G)\), \(f\ge0\), \(\tau(f)=1\), and \(y_i(a)\in L^2(\mathcal M)\) satisfying
   \[
                        a_i=J(f^\alpha)y_i(a)                       \tag{2}
   \]
   for every entry of every list.
   Use infinity if no such choice exists.

For finite \(K\) the construction gives one density bounded below by a strictly positive constant depending only on \(p\), with the displayed cost at most \(C_p K\).
The \(y_i(a)\) are unique for that density.
All constants are independent of the family, algebra and action.

### Row and column form

For just one list and the trivial group, \(K\) is the tracial \(L^p\) size of its free sum.
It is comparable, with constants depending only on \(p\), to
\[
   \inf_{a_i=x_i+z_i}
      \left\{
       \left\|\left(\sum_i x_i x_i^*\right)^{1/2}\right\|_p
          +\left\|\left(\sum_i z_i^* z_i\right)^{1/2}\right\|_p
      \right\}.                                                     \tag{3}
\]
Here the infimum is over affiliated entries.
This is the row and column comparison of noncommutative Khintchine theory, including the range [below one](../audits/literature/PR17/readme.md#yin).
The simultaneous assertion in (2) uses all mixtures in (1).

## Argument

### Several scales in the coefficient algebra

First normalize to a bound \(K\le1\).
We prove that there are increasing projections \(p_j\in\mathcal M^G\), \(j\in\mathbb Z\), with
\[
 \begin{split}
       \sum_j 2^{jp}\tau(I-p_j)&\le C_p,\\
       \sum_j 2^{(p-2)j}\sum_i\|p_j a_i p_j\|_2^2&\le C_p
                                              \quad(a\in\mathscr A).
                                                                    \tag{4}
 \end{split}
\]
Throughout the proof \(C_p\) denotes a finite positive bound allowed to change with the estimate, depending only on \(p\).

Take finitely many lists and a finite interval \(J\subset\mathbb Z\).
Start with bounded entries.
Use \(t_j=2^{-2j}\), and maximize
\[
                 \sum_{j\in J}2^{jp}\phi\log(I+t_j D^* D)           \tag{5}
\]
on the simplex of weights of these lists, with \(\phi\) the product state.
For these bounded inputs the objective is continuous, so choose a maximizer.
Set \(\delta_j=\phi(I-(I+t_j D^*D)^{-1})\) there.
For every \(x\ge0\) one has
\[
          \sum_{j\in\mathbb Z}2^{jp}
                     \frac{2^{-2j}x^2}{1+2^{-2j}x^2}
                              \le C_p x^p
\]
by summing \(2^{jp}\) for \(2^j\le x\) and \(2^{(p-2)j}x^2\) for \(2^j>x\).
Consequently \(\sum_{j\in J}2^{jp}\delta_j\le C_p\).

Let \(X_j,Y_j\) be the two free conditional resolvents at the selected weights and scale \(t_j\).
As in [C876, (5)](Yin_C_A0876_v1.md#variance-derivatives) the slope of (5) toward the vertex of list \(h\) gives
\[
       \sum_{j\in J}2^{(p-2)j}\sum_i\tau(X_j a_i^h Y_j(a_i^h)^*)
                         \le\sum_{j\in J}2^{jp}\delta_j.             \tag{6}
\]
Indeed each occurrence \(hi\) has variance parameter \(\lambda_h\), so its contribution to the partial derivative is added for that list.
The weighted sum over the lists of these partial derivatives is the radial derivative on the right, and the feasible one-sided slope is nonpositive.
The argument also follows from the minimum in [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) by absorbing the total of all occurrence weights into each scale and testing the two minimizing pairs.
No normalization by the number of entries within a list is made.

Take the meet \(q_j\) of the spectral cuts at \(1/2\) and above of \(X_j,Y_j\).
Then \(\tau(I-q_j)\le4\delta_j\), and
\(\|q_j a_i^h q_j\|_2^2\le4\tau(X_j a_i^h Y_j(a_i^h)^*)\).
This gives both bounds of (4) on the finite interval and the chosen lists.

For arbitrary entries first compress all the chosen entries by the same \(q\) so that they are bounded and
\[
                    \tau(I-q)\sum_{j\in J}2^{jp}\le1 .
\]
This is possible by spectral truncation since the list of entries is finite.
All compressed sums have no larger \(p\)-th moments by [C875](Yin_C_A0875_v1.md#truncation-and-weights).
Intersect each resulting \(q_j\) with \(q\), so the estimates apply to the original entries at cost at most one more in the trace sum.
Finally replace the projections by their meets over \(k\ge j\) inside the interval.
The trace sum increases by at most the factor \((1-2^{-p})^{-1}\) by geometric summation.
The Hilbert norms cannot increase.
We obtain increasing projections on every finite interval for every finite set of lists, with uniform constants.

### Passing to all lists

Use the directed set of finite subsets of \(\mathscr A\) and intervals \([-n,n]\) ordered by inclusion in both coordinates.
Extend the projections at each stage by zero below the interval and by \(I\) above it.
Take an ultrafilter containing every tail.
As in [C875](Yin_C_A0875_v1.md#finite-tests), the bounded product with the ultralimit trace, in its tracial GNS representation followed by von Neumann closure, gives a tracial extension \(\mathcal B\) of \(\mathcal M\).
The images of the projection families give increasing projections \(e_j\in\mathcal B\).
Every finite partial sum in the first estimate of (4) passes by the trace identity.
For the second, fix the list and the finite set of scales before passing to the limit.
Compress the constant entries, truncating first their moduli at \(L\) and testing the resulting moduli squared only up to \(R\).
For each summand the two replacements before and after the ultralimit cost at most \(2R\tau(1_{(L,\infty)}(|a_i|))\) in the truncated trace by the rank estimate of C875.
Bounded continuous calculus passes through the representation of the bounded product.
Thus the bound passes by sending \(L\) to infinity for fixed \(R\), then increasing \(R\) to infinity.
Taking all finite sums proves (4) with \(e_j\) in the extension and the same bounds.

Apply [C877](Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) to return to the invariant algebra.
We give details of the list version of this step, since a separate bound for each entry would incur the length of the list.
The smoothing \(v_j=\sum_{l\ge0}(3/4)4^{-l} e_{j+l}\) and its mixed compression bound in C877 apply entrywise.
Sum that bound over each list before summing in \(j\).
The same convergent series controls the sum independently of list length.
Construct the \(w_j\) in the fixed algebra by the conditional equation of C877 for \(q=2\), where \(q\) here denotes the moment exponent.
These weights depend only on the \(v_j\) and the inclusion.
For a fixed list use [inequality (4) there](Yin_C_A0877_v1.md#conditional-resolvents-and-moving-tests) for each pair \((j,i)\), weighting by \(2^{(p-2)j}\) on a finite set of scales.
For a single translate the first terms on the right sum to at most the bound for the translated **whole list**, which still belongs to \(\mathscr A\).
Apply the simultaneous convex averages to this finite set of pairs.
Each truncated error is then \(4\gamma\) times the corresponding truncated moment as in C877.
Absorption before removing the truncation thus gives the bound summed over the entire list.
The trace bound for the cuts of the \(w_j\) uses only \(j\).
Their tail meets therefore prove (4) in \(\mathcal M^G\) with constants depending only on \(p\).

### Constructing and inverting the density

We have \(p_j\uparrow I\) as \(j\to+\infty\).
Let \(d_j=p_j-p_{j-1}\), \(d_{-\infty}=\bigwedge_j p_j\), and define
\[
                   f_0=I+\sum_{j\in\mathbb Z}2^{jp}d_j .
\]
The projections \(d_j\), including \(d_{-\infty}\), are mutually orthogonal and sum to \(I\).
The positive affiliated sum is well-defined by spectral calculus.
Its trace satisfies \(1\le\tau(f_0)\le1+2^p C_p\) by \(d_j\le I-p_{j-1}\).
Put \(f=f_0/\tau(f_0)\).
This is a faithful invariant density bounded below as asserted.

For each fixed entry \(a_i\), the corner \(d_{-\infty}a_i d_{-\infty}\) is zero since (4) implies \(\|p_j a_i p_j\|_2^2\le C_p 2^{(2-p)j}\to0\) as \(j\to-\infty\).
In any other pair of nonzero corners \(d_k,d_l\), let \(b_k,b_l\) be the respective scalar values of \(f^\alpha\).
Set
\[
           d_k y_i d_l=\frac{2}{b_k+b_l}\,d_k a_i d_l
\]
and take the bottom to bottom corner zero.
For \(j=\max(k,l)\) finite the scalar factor is at most \(2\tau(f_0)^\alpha 2^{(p/2-1)j}\).
At this fixed \(j\) the blocks are orthogonal in tracial \(L^2\), with sum of squared norms before multiplication at most \(\|p_j a_i p_j\|_2^2\).
Indeed they are distinct left and right blocks of that compression, with orthogonality obtained by cyclicity when either projection index differs.
Thus (4) gives convergence in \(L^2\) and \(\sum_i\|y_i\|_2^2\le C_p\) for every list.
The equations hold in \(L^0\) since all blocks agree, using finite sums of the \(d_j\) increasing to \(I\) and continuity of multiplication in measure.

For any faithful density, if \(J(f^\alpha)y=0\) for \(y\in L^2\), cut on both sides by the same spectral projection of \(f^\alpha\) for \([1/n,n]\).
In that corner pair with the compressed \(y\) in \(L^2\).
Both contributions are nonnegative and their average is at least \(1/n\) times the squared Hilbert norm of the compression.
It follows by increasing the cuts that \(y=0\).
This proves uniqueness.

For \(0<K<\infty\) normalize the entries by \(K\), then multiply the \(y_i\) back by \(K\).
If \(K=0\), taking one list at a time forces all entries to vanish.
Indeed compress that list to bounded entries on projections tending to \(I\), and use the Hilbert orthogonality of the circular variables on each zero compressed sum.
Use \(f=I\) in this case.

### Estimates in the reverse direction

We recall elementary bounds including for \(p<1\).
Set \(r=1/\alpha\).
For \(b\in L^r\) and \(y\in L^2\),
\[
         \|b y\|_p\le 2^{1/p}\|b\|_r\|y\|_2 .
\]
After normalizing the two sizes to one, split at \(s^{p/r}\) and \(s^{p/2}\).
The bounded product has norm at most \(s\) and the rank of the remaining terms together is at most the sum of the two discarded tail traces.
Integration against \(p s^{p-1}\) gives the bound by substitution.
The same reasoning applies to \(y b\).
For a sum, splitting both terms at \(s/2\) gives \(\|u+v\|_p^p\le2^p(\|u\|_p^p+\|v\|_p^p)\).

For (2) and any orthonormal system form \(Y=\sum_{h,i}\sqrt{\lambda_h}\,y_i(a^h)\otimes c_{hi}\).
By orthogonality \(\|Y\|_2^2=\sum_h\lambda_h\sum_i\|y_i(a^h)\|_2^2\).
Now \(D=J(f^\alpha\otimes I)Y\) and \(\|f^\alpha\|_r=1\).
The two bounds give quantity 2 at most a constant times quantity 3.
Quantity 1 is at most quantity 2.
This completes the comparison.

### One list

Repetitions of a single list in (1) only replace each circular element by a normalized linear combination on its own block, leaving the joint law unchanged as in [C876](Yin_C_A0876_v1.md#removal-of-bounds-and-of-the-auxiliary-probability-space).
Taking \(x_i=f^\alpha y_i/2\), \(z_i=y_i f^\alpha/2\) in (3) bounds that expression by \(C_p K\).
Indeed the row square root has the singular law of \(f^\alpha(\sum_i y_i y_i^*)^{1/2}/2\) by polar decomposition, and the second factor has squared Hilbert norm \(\sum_i\|y_i\|_2^2\) before division by two.
Use adjoints for the column.

Conversely, put \(b=(\sum_i x_i x_i^*)^{1/2}\) and write \(x_i=b v_i\) with \(\sum_i v_i v_i^*\) the support of \(b\), by polar decomposition of the affiliated row.
When \(\tau(b^p)<\infty\), the sum with the \(x_i\) is
\[
        (b^{1-p/2}\otimes I)\sum_i b^{p/2} v_i\otimes c_i .
\]
The first factor has \(r\)-th moment \(\tau(b^p)\), the second squared Hilbert norm \(\tau(b^p)\).
This gives an \(L^p\) bound by \(2^{1/p}\|b\|_p\).
Use the same estimate on the adjoint of the column sum, since the adjoints of the second-factor variables are orthonormal too.
The sum bound yields \(K\le C_p\) times (3), as required.

## Current assessment

[Selected decision](#decision-reviewed-invariant-density)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:20 |
| status | open |
| reason | Check simultaneous selection of a density below exponent one, with constants independent of both numbers of lists and their lengths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison for mixtures of lists, a single invariant faithful density bounded from below, unique Hilbert preimages and the row and column formula for one list. |
| argument | [Argument](#argument) | Maximizing a sum of regularized logarithms, two costs of nested projections, tracial descent and averaging for whole lists, division in orthogonal blocks and elementary tail inequalities. |
| dependency | [C876](Yin_C_A0876_v1.md#decision-reviewed-random-tests) | Free variance derivatives at all weights, Hilbert tensor pairing and repeated free sums. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Free conditional resolvents for the simultaneous estimates. |
| dependency | [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Tracial extension by finite tests, rank and norm truncations and convergence of compressed moments. |
| dependency | [C877](Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) | Transfer of increasing cuts to the fixed algebra, with the finite-list summation checked here. |
| support | [PR17](../audits/literature/PR17/readme.md#yin) | Context of the row and column estimate and the averaged density question only. |

### Decision reviewed-invariant-density

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:25 |
| status | proved |
| reason | A single maximizer on each finite interval controls the trace cost and the summed squared norms of every list. The costs pass through the tracial extension and the whole-list average. Orthogonal blocks of the resulting cuts give one density. All tensor pairings and moments use the same normalized tracial states. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform comparison for mixtures of lists, a single invariant faithful density bounded from below, unique Hilbert preimages and the row and column formula for one list. |
| argument | [Argument](#argument) | Maximizing a sum of regularized logarithms, two costs of nested projections, tracial descent and averaging for whole lists, division in orthogonal blocks and elementary tail inequalities. |
| dependency | [C876](Yin_C_A0876_v1.md#decision-reviewed-random-tests) | Free variance derivatives at all weights, Hilbert tensor pairing and repeated free sums. |
| dependency | [C874 v2](Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Free conditional resolvents for the simultaneous estimates. |
| dependency | [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Tracial extension by finite tests, rank and norm truncations and convergence of compressed moments. |
| dependency | [C877](Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) | Transfer of increasing cuts to the fixed algebra, with the finite-list summation checked here. |
| support | [PR17](../audits/literature/PR17/readme.md#yin) | Context of the row and column estimate and the averaged density question only. |
| review | [R836](../audits/reviews/Yin_R_A0836_v1.md#finding) | Independent full check of the list and weight quantifiers, all exponents below two, the two costs, transfer, invariant density, uniqueness, both row and column bounds and the comparison with the averaged estimate. |
