---
author: Yin
---

# Which modular kernel vectors a rational unit can carry

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an auxiliary block with a finite rational inverse could account for many of the rank losses at augmentation.
We measure the part of the modular kernel at augmentation which lifts to actual finite group-ring vectors.
This combines two features of the previous obstructions, allowing both dissimilar small matrices and a separate unrestricted rational unit even in an arbitrary overgroup.

## Statement

### Choice of the input and transformations

Use the stationary coordinate choice of [C2820](Yin_C_A2820_v1.md#statement) for the full \(X\) of C1108 or the equal weights of C2801, with the common multiplier \(D_0\) chosen below.
Write \(l\) for the number of copies within \(X\) and use
\[
  d=20,\quad s=\lfloor P^{1-10^{-9}}\rfloor,\quad
  R=\lfloor P^{10^{-6}}\rfloor,\quad S=32PR+1,\quad
  r=S s^{d+1},\quad n=l R r .
\]
Thus \(n\) counts all the original outer inputs.
Start with \(u\ge1\) full copies under arbitrary, possibly different, embeddings of the data group \(H\) into any discrete group \(G\), with any additional identity summands.
Use invertible changes over \(\mathbb QG\) on the left and right giving a block upper triangular matrix \(T\).
The input copies may be replaced by their integral circuit linearizations.

Let **one end** of the diagonal be an auxiliary square block \(B\) invertible over \(\mathbb QG\), possibly empty.
It may itself comprise many blocks, and can be coupled to the remaining blocks in the given triangular order.
The other square diagonal blocks \(D_i\) are integral over the group ring and need not agree.
Let \(\epsilon\) denote augmentation and let
\[
                \sigma=\operatorname{rk}_{\mathbb Q}\epsilon(T)
                     -\dim B-\sum_i\operatorname{rk}_{\mathbb Q}\epsilon(D_i)
\]
where \(\dim B\) denotes its order.
Use any set \(\Pi\) of primes dividing \(Q\) at which both changes and their inverses have all group coefficients integral.

### Bounds

For all sufficiently large stages, with \(\delta_p\) the rank drop from \(\mathbb Q\) to \(\mathbb F_p\) at augmentation, we have
\[
  \begin{split}
   \sigma+\sum_i \delta_p(D_i)&\ge
             c u n P^{10^{-9}-10^{-6}} &&(p\in\Pi),\\
   \sum_i\|D_i\|_{\ell^1}&\ge
        \mathrm e\,(c u n P^{10^{-9}-10^{-6}}-\sigma)_+
                                     \sum_{p\in\Pi}\log p .             \tag{1}
  \end{split}
\]
The coefficient sums count every label in every entry.
In particular, under integral equivalence and zero excess, the sum is at least \(c' u n P^{1+10^{-9}-10^{-6}}\).
There is no term for \(B\) on the left, even if its own augmented ranks drop at every prime.

With uniformly bounded coefficient sum per \(D_i\) and \(\sigma=0\), the common denominator of the two changes and their inverses must be divisible by the entire product \(Q\).
In particular no integral equivalence gives such a **block diagonal** splitting.
This applies also to triangular splittings under either detecting condition of [C2819](Yin_C_A2819_v1.md#statement).
It does not bound the net logarithmic cost of rational changes, or address arbitrary placements of rational unit blocks between the \(D_i\).

## Argument

### Two modular dimensions

For a matrix \(M\) over \(\mathcal O G\) with \(\mathcal O=\mathbb Z_{(p)}\), let
\[
    \theta_p(M)=\dim_{\mathbb F_p}
       \epsilon\big\{v\in(\mathbb F_pG)^{n_M}:
                                    (M\bmod p)v=0\big\}.
\]
Here \(n_M\) is the number of columns.
Define \(\theta_p^{\rm row}\) by finite rows in the left kernel.
These dimensions are unchanged by adjoining identity summands or by applying changes invertible over \(\mathcal O G\), since the respective changes act by invertible matrices even after augmentation and reduction.
They add on direct sums.
They are unchanged by embeddings of groups, since a finite column over an overgroup splits by right cosets of the original group and the equations separate on those cosets.
Augmentation sums the images of the components.
For rows use left cosets.

If \(B\) is invertible over \(\mathbb QG\) and \(B,p B^{-1}\) both have entries over \(\mathcal O G\), then
\[
                        \delta_p(B)=\theta_p(B)=\theta_p^{\rm row}(B).   \tag{2}
\]
Indeed \(B\) has invertible rational augmentation.
Every modular kernel column at augmentation lifts to an ordinary \(\mathcal O\)-column \(v\) with \(\epsilon(B)v/p\) integral at \(p\).
Then \((p B^{-1})(\epsilon(B)v/p)\) is a group-ring column integral at \(p\), augmenting to \(v\) and killed by \(B\) modulo \(p\).
This gives equality, since all finite kernel vectors always augment into the augmented kernel.
The left argument is identical with the products reversed.
If \(B\) is first, its kernel columns extend by zero into those of \(T\), and if \(B\) is last its left kernel rows do so.
Consequently
\[
                          \delta_p(B)\le
                      \max\{\theta_p(T),\theta_p^{\rm row}(T)\}          \tag{3}
\]
whenever the stated integrality holds.

### The common multiplier and the rational inverse

In the [final batching of C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences), take the product of the finitely many distinct clearing factors required for the different families and branches, using the necessary repetitions in composed stages.
The convolution, matrix and integral quotient estimates of [C1107](Yin_C_A1107_v1.md#statement) have output multipliers with prime factors bounded independently of \(P\).
This includes the simultaneous circulants of the sheet computation, taking \(S\) as size parameter in C1107 (1) with one axis and the same fixed exponent allowance.
The [two auxiliary translations and intervening matrix](Yin_C_A1110_v1.md#statement) have the same prime bound on the multiplier.
The binary additions to equalize factors, and the changes to the routing and prescribed weights in the present constructions, introduce no new clearing factors.
Thus one can keep the stated cost and choose \(D_0\) with all its prime factors bounded.
In particular \(p\nmid D_0\) at every table prime eventually.

All grid weights are units at \(p\) because they are one or signed binomials of order \(N-1<p\).
By [C2814 (5)](Yin_C_A2814_v1.md#selecting-the-scale) with \(m=0,\delta=1\), every entry of \(p X^{-1}\) belongs to the space \(\mathcal W_{\mathcal O}(H)\) of additive sums of lattice fractions with primitive integral denominators and numerators integral at \(p\).
Here one can cancel \(D_0\) in the coefficient ring.
Work for the remainder of the proof at \(p\in\Pi\).
Embeddings preserve membership, and both left and right multiplication by matrices over \(\mathcal O G\) preserve the resulting space in \(G\) by translation and conjugation.
This covers also the [integral gate elimination](Yin_C_A2814_v1.md#the-two-normalizations).
Thus \(p T^{-1}\) has entries in \(\mathcal W_{\mathcal O}(G)\).
These inverses exist in the regular affiliated algebra by the injectivity of \(X\) and stability under embeddings.
At the first or last diagonal block \(B\) the corresponding block of the inverse is \(B^{-1}\), by eliminating with that invertible pivot.
Hence \(pB^{-1}\) has **finite** rational entries in \(\mathcal W_{\mathcal O}(G)\).
By [C2797 (2)](Yin_C_A2797_v1.md#coefficients-and-intersections) they are in \(\mathcal O G\).
Since \(T\) itself is integral at \(p\), so is \(B\), proving that (3) applies.

### Lifts before augmentation

In a single copy remove the scalar multiplier and eliminate the other table pivots, which are invertible over \(\mathcal O H\).
Let \(g\) be the table containing \(p\).
The remaining matrix is
\[
                        \begin{pmatrix}Q_g I_{m_g}&V_g\\
                                          U_g&Z'\end{pmatrix},
               \qquad
                   Q_g Z'-U_g V_g=(Q_g/Q)(1-z)D ,
\]
where \(D\) is the original weighted diagonal of shifts in [C1108 (13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) or the [modified one in C2801](Yin_C_A2801_v1.md#line-identities-and-integral-division).
Over \(\mathbb F_p H\) we therefore have \(U_g V_g=-(Q_g/Q)(1-z)D\), with the scalar and \(D\) invertible there.
The difference \(1-z\) has zero kernel on finite vectors on either side since \(z\) has infinite order.
Thus \(V_g\) is injective on finite columns and \(U_g\) is injective on finite rows.
It follows from the first block equation that the outer coordinate of any kernel column is zero and its inner coordinate lies in \(\ker U_g\).
Likewise the left kernel uses only inner rows killing \(V_g\).

Apply the character of C2820 over \(\mathbb F_p(x)\).
Finite kernel vectors with independent augmentations give independent vectors over this field since some minor is nonzero at \(x=1\).
Consequently either dimension of augmented lifts in this copy is at most \(m_g-b_p r\), where \(b_p=\lfloor p/(2s-1)\rfloor\), by C2820 (1).
By the invariances established above, this gives
\[
                     \max\{\theta_p(T),\theta_p^{\rm row}(T)\}
                                          \le u l(m_g-b_p r).           \tag{4}
\]
The character was applied in \(H\) and need not extend to \(G\).

### The remaining drop

By the [single-table computation of C2815](Yin_C_A2815_v1.md#at-a-single-table), the augmented rank loss of \(T\) is at least \(u l(m_g-2r-2m_*)\), where \(m_*=O(SP^9)\) bounds all numbers of correction positions per table and copy.
Over \(\mathbb F_p\) the rank of the augmented upper triangular matrix is at least the sum of the diagonal ranks.
Hence by (3) and (4)
\[
 \begin{split}
            \sigma+\sum_i\delta_p(D_i)
                 &\ge\delta_p(T)-\delta_p(B)\\
                 &\ge u l\big((b_p-2)r-2m_*\big)
                  \ge c u n P^{10^{-9}-10^{-6}} .
 \end{split}
\]
Indeed \(b_p\ge c_1 P^{10^{-9}}\) uniformly at large \(P\), \(m_*=o(r)\) and \(n=lRr\).
Apply the [integer minor bound of C2815](Yin_C_A2815_v1.md#charging-the-excess-or-the-diagonal-blocks) to each \(D_i\) to obtain the summed inequality (1).
Under integral equivalence take every prime of \(Q\), with \(\log Q\ge P\log2-\log P\).
For uniformly bounded blocks no one of these primes divides a fixed nonzero minor of maximal augmented rank in any such block at large stages.
Thus if \(\sigma=0\) each prime has to occur in a denominator of the four matrices.
The last assertion uses exactly the zero-excess conclusion of C2819.

## Current assessment

[Selected decision](#decision-reviewed-liftable-kernels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diagonal norm and rank bounds with one rationally invertible end block, including arbitrary different embeddings. |
| argument | [Argument](#argument) | Two kernel dimensions, scale and denominator check, specialization before induction and the augmented loss. |
| dependency | [C2820](Yin_C_A2820_v1.md#decision-reviewed-stationary-coordinate) | Stationary first coordinate and two simultaneous rank lower bounds. |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Bounded primes for the common multipliers of the scalar formulas including the simultaneous convolutions. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Bounded primes for the auxiliary multiplier. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Final batching, common scaling and original Schur complement. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Modified Schur complement and unchanged families of scalar formulas. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Inverse inclusion at the unit grid scale and integral gate elimination. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Intersection with the finite group algebra at the chosen prime. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | The rank drop at one table and the integer minor estimate. |
| dependency | [C2819](Yin_C_A2819_v1.md#decision-reviewed-triangular-obstruction) | Cases of vanishing excess. |

### Decision reviewed-liftable-kernels

| Field | Value |
| --- | --- |
| date | 2026-12-31T21:30 |
| status | proved |
| reason | I accept the proof. A rational unit at the first end lifts its augmented kernel on columns, and at the last end it does so on rows. The two dimensions are computed separately in each embedded input group. Thus no extension of the special character is needed. The prime support of the clearing factor can be kept bounded. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Diagonal norm and rank bounds with one rationally invertible end block, including arbitrary different embeddings. |
| argument | [Argument](#argument) | Two kernel dimensions, scale and denominator check, specialization before induction and the augmented loss. |
| dependency | [C2820](Yin_C_A2820_v1.md#decision-reviewed-stationary-coordinate) | Stationary first coordinate and two simultaneous rank lower bounds. |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Bounded primes for the common multipliers of the scalar formulas including the simultaneous convolutions. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Bounded primes for the auxiliary multiplier. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Final batching, common scaling and original Schur complement. |
| dependency | [C2801](Yin_C_A2801_v1.md#decision-reviewed-prescribed-weights) | Modified Schur complement and unchanged families of scalar formulas. |
| dependency | [C2814](Yin_C_A2814_v1.md#decision-reviewed-all-table-primes) | Inverse inclusion at the unit grid scale and integral gate elimination. |
| dependency | [C2797](Yin_C_A2797_v1.md#decision-reviewed-primitive-denominators) | Intersection with the finite group algebra at the chosen prime. |
| dependency | [C2815](Yin_C_A2815_v1.md#decision-reviewed-augmented-losses) | The rank drop at one table and the integer minor estimate. |
| dependency | [C2819](Yin_C_A2819_v1.md#decision-reviewed-triangular-obstruction) | Cases of vanishing excess. |
| review | [R2810](../audits/reviews/Yin_R_A2810_v1.md#finding) | Independent review of the two weights, all table primes, embeddings, end blocks and the remaining loss. |
