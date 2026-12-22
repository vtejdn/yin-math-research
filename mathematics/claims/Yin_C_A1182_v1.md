---
author: Yin
---
# Exact resolutions of gapped images over a torus of central parameters

A polynomial complex of free modules may lose exactness on passing to a norm completion.
There is an exception that uses the equation **after** the map whose image we want to resolve.
If the image is itself an algebraic kernel and the map has closed range, the completed resolution is split under the following dimension bound on the coefficients.
The number of central variables is arbitrary.

I developed this for Yin on 21 December 2026 UTC to compare [kernel classes](Yin_C_A1178_v1.md#statement) with the regular ranks of [twisted group algebras](../strategies/Yin_S_A0103.md#route).
In applications one can enlarge the algebraic image before using the test, provided the closed range stays the same.

## Statement

Let \(D\) be a unital right Noetherian complex algebra and \(D\rightarrow B\) a unital homomorphism to a unital \(C^*\)-algebra.
Assume that \(B\) has flat dimension at most one as a **left** \(D\)-module.
This means that there is an exact sequence
\[
                        0\rightarrow L_1\rightarrow L_0
                          \rightarrow B\rightarrow0                   \tag{1}
\]
with \(L_i\) flat, meaning that tensoring on the right with \(L_i\) preserves exact sequences of right \(D\)-modules.
No topology enters (1).
Put
\[
       P=D[z_1^{\pm1},\ldots,z_k^{\pm1}],\qquad C=C(\mathbb T^k,B)
\]
with central commuting variables and \(k\ge0\).
Use the homomorphism \(P\rightarrow C\) given by the coordinate functions and the coefficient map.

Consider a complex of finite free right \(P\)-modules with maps acting on columns,
\[
       0\longrightarrow F_h\xrightarrow{d_h}\cdots
       \longrightarrow F_2\xrightarrow{X=d_2} F_1
       \xrightarrow{d_1} F_0,\qquad F_i=P^{n_i},\quad h\ge2.          \tag{2}
\]
Require exactness at every \(F_i\) with \(i\ge1\).
Assume just \(X\) is [gapped at zero](Yin_C_A1178_v1.md#statement) over \(C\).
Write \(q=XX^\dagger\) there.

1. With \(C\) in place of \(P\), the maps from \(F_h\) down to \(F_2\), followed by \(X\) onto \(q C^{n_1}\), form a split exact sequence.
   In particular
   \[
        [q]=\sum_{i=2}^h (-1)^i n_i[1]\quad\text{in }K_0(C).
                                                                    \tag{3}
   \]
   No exactness is asserted at the whole first module after the change of rings.

2. Suppose (2) arose by representing each entry of matrices over another unital algebra by blocks of size \(l\) over \(P\), so \(n_i=l m_i\).
   Suppose their images in \(C\) are the blocks of the same matrices over a unital \(C^*\)-algebra \(A\) under a faithful unital \(*\)-homomorphism \(A\rightarrow M_l(C)\).
   Then the split resolution holds already over \(A\).
   The range projection of the matrix over \(A\) has class \(\sum_{i=2}^h(-1)^i m_i[1_A]\).
   No divisibility or torsion hypothesis on \(K_0(A)\) is needed.

## Argument

### Exactness in formal variables with flat coefficients

Fix a point \(\lambda\in\mathbb T^k\).
Use \(z_j=\lambda_j+t_j\) with commuting formal variables \(t_j\) and put \(I=(z_j-\lambda_j:1\le j\le k)\) in \(P\).
For a left \(D\)-module \(L\) let \(L[[t]]\) be all formal series with coefficients in \(L\), a left \(P\)-module by the substitution, including expansion of the negative powers.
We show for flat \(L\) that
\[
              H_i\big(F_\bullet\otimes_P L[[t]]\big)=0\quad(i\ge1).
                                                                    \tag{4}
\]

Here are the filtration details.
For a submodule \(J\subseteq F\) of a finite free right \(P\)-module there is a constant \(c\ge0\) such that
\[
           J\cap F I^a\ \subseteq\ J I^{a-c}\qquad(a\ge c).         \tag{5}
\]
Indeed \(P\) is right Noetherian.
Adjoining one central variable preserves this property, by taking the ascending ideals of leading coefficients at degrees at most \(n\), with lower degrees shifted up to degree \(n\).
Choose finitely many lifts for generators up to the stabilization index.
Leading degree reduction gives generators of the right ideal.
Central Laurent inversion then preserves finite generation by clearing powers.
The graded ring \(\bigoplus_{a\ge0} I^a v^a\subseteq P[v]\) is a quotient of a central polynomial extension of \(P\), using the generators \((z_j-\lambda_j)v\).
The graded module \(\bigoplus F I^a v^a\) is finite free over it.
Thus its submodule \(\bigoplus (J\cap F I^a)v^a\) is generated in degrees at most some \(c\), which gives (5).
This is the graded argument for [Artin–Rees](../audits/literature/The26b/readme.md#yin-on-artinian-quotients), here with only the ideal generators central.

Tensor the original complex over \(D\) with \(L\).
The result is exact at \(i\ge1\).
Filter each term by the images of \(F_i I^a\otimes_D L\).
Flatness preserves inclusions and finite intersections of submodules, the latter by taking the kernel of subtraction on their direct sum.
In particular (5) for \(J=\operatorname{im}d_i\) shows that each boundary in filtration \(a\ge c\) has a preimage in filtration \(a-c\).
Indeed the map from \(F_i I^{a-c}\) onto \(J I^{a-c}\) stays surjective.
The completion of each term for this filtration is \(L[[t]]^{n_i}\), since \(P/I^a\) has the truncated monomials of total degree below \(a\) as right \(D\)-basis.
The completed maps are exactly the substituted matrices.

A cycle of the completed complex in degree \(i\ge1\) is approximated to order \(a\) by an element of \(F_i\otimes_D L\).
Its differential is in filtration \(a\).
Subtract a preimage as above to get an actual cycle agreeing with the completed one to order \(a-c\).
This gives a sequence of actual cycles \(y_j\) converging to the given cycle with errors in filtration \(j\), using larger and larger \(a\).
The \(y_j\) are boundaries.
For successive differences \(y_{j+1}-y_j\), use (5) now for \(\operatorname{im}d_{i+1}\) to take preimages whose filtration goes to infinity.
Summing these preimages, starting with a preimage of \(y_1\), proves (4).
At the top the actual cycles are zero.
The filtration used on the original terms is indeed the one induced by the projections of the completion to the finite jets, by the truncated description above.

The sequence (1) remains exact on taking formal series, by choosing lifts one coefficient at a time.
Since the \(F_i\) are free, (4) gives
\[
           H_i\big(F_\bullet\otimes_P B[[t]]\big)=0\qquad (i\ge2).    \tag{6}
\]
Explicitly, lift a cycle to the middle complex of (1).
Its differential is a cycle in degree \(i-1\) in the first complex.
Subtract the lift of a primitive there, use (4) on the resulting middle cycle and project down.
The extra map \(d_1\) in (2) is needed here even though we will stop at the range of \(X\).

### The gap and specialization

We show that the formal matrix \(X(\lambda+t)\) has image and kernel direct summands over \(B[[t]]\).
Let \(e=X(\lambda)^\dagger X(\lambda)\) and \(f=X(\lambda)X(\lambda)^\dagger\).
Use the constant splittings by \(e,1-e\) and \(f,1-f\).
The block from \(e\) to \(f\) at \(\lambda\) is an isomorphism of the two corners.
Its inverse persists near \(\lambda\) in complex coordinates by the Neumann series and hence also formally.
Invertible triangular operations with holomorphic entries give the direct sum of this block and a Schur complement \(W\) with \(W(\lambda)=0\).

On the nearby torus the resulting matrix has a uniformly bounded inner inverse, meaning a matrix \(Y\) with \(XYX=X\) in the corresponding coordinates.
Indeed \(X^\dagger\) over \(C\) is bounded by the gap and the two inverse changes of coordinates are locally bounded.
The corresponding block of the inner inverse is one for \(W\).
If \(W\ne0\), its norm is therefore at least the reciprocal of a fixed positive upper bound for these inverses.
Continuity forces \(W=0\) on a neighborhood in the torus.
All its Taylor coefficients vanish by one-variable uniqueness on arcs in each variable, tested by continuous linear functionals on \(B\).
Thus the same diagonalization works formally with zero second block, proving the splitting.
For \(k=0\) this is just the original gap.

Now (6) gives a split resolution over \(B[[t]]\) ending at the formal image.
Indeed this image is projective, so the surjection from the term of degree two splits, and we proceed upwards using the resulting projective kernels.
Evaluation at \(t=0\) preserves the splitting, including the inclusion of the image into the first module.
This proves part 1 at each individual \(\lambda\), with coefficients in \(B\).

### From the fibers to the original matrices

For \(i\ge2\) take the positive matrix
\[
              \Delta_i=d_i^*d_i+d_{i+1}d_{i+1}^*,\qquad d_{h+1}=0 .
\]
In each fiber it is invertible.
In fact the splittings there give a matrix identity
\(1=s_i d_i+d_{i+1}s_{i+1}\), using the image projection in degree one to extend \(s_2\).
In a faithful Hilbert space representation, pairing this identity against a vector \(\xi\) bounds \(\|\xi\|\) by a constant times \(\|d_i\xi\|+\|d_{i+1}^*\xi\|\).
This proves the assertion by positivity.
The inverses are continuous on the compact torus by continuity of inversion.
Consequently all the \(\Delta_i\) are invertible over \(C\).
In part 2 the positive matrices before the faithful representation are invertible as well, by spectral permanence for unital \(C^*\)-subalgebras, which also preserves the gap of \(X\).
For the positive matrices used here an inverse on the represented space is already in the subalgebra by summing a rescaled geometric series.
The same test for \((H-a)^2\) with \(H=H^*\) and \(a\) real, gives permanence of the spectrum of \(H\).

In either algebra the identities \(d_{i-1}d_i=0\) give the splitting directly.
The two summands in \(\Delta_i\) have product zero in both orders.
Multiplying each by \(\Delta_i^{-1}\) gives complementary projections.
The second projection has image \(\ker d_i=\operatorname{im}d_{i+1}\), since it factors through \(d_{i+1}\) and the first projection vanishes on the kernel.
Here we can place \(\Delta_i^{-1}\) on either side of its summands.
Thus each surjection onto the next kernel splits, and at \(X\) we use its range projection.
Adding the classes of these direct summands gives (3) and its version in \(A\).
In the latter case the block realization has served only to test invertibility.

## Current assessment

[Selected decision](#decision-reviewed-formal-splitting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:44 |
| status | open |
| reason | I submit the formal completion argument and its use of one extra exact term, including the descent to the original block algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Split resolution for a gapped image and the formula with descent from a block representation. |
| argument | [Argument](#argument) | Completion, the one-degree loss, splitting on the torus and invertible positive matrices. |
| dependency | [C1178](Yin_C_A1178_v1.md#closed-range-and-elementary-elimination) | Gap convention, relative inverses and range projections. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-artinian-quotients) | Graded proof of commutative Artin–Rees for comparison. The needed version here is proved directly. |

### Decision reviewed-formal-splitting

| Field | Value |
| --- | --- |
| date | 2026-12-21T23:48 |
| status | proved |
| reason | I accept the proof and independent inspection. Exactness at the source of the preceding equation absorbs the possible loss of one degree. The positive matrices give the descent without any torsion assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Split resolution for a gapped image and the formula with descent from a block representation. |
| argument | [Argument](#argument) | Completion, the one-degree loss, splitting on the torus and invertible positive matrices. |
| dependency | [C1178](Yin_C_A1178_v1.md#closed-range-and-elementary-elimination) | Gap convention, relative inverses and range projections. |
| support | [The26b](../audits/literature/The26b/readme.md#yin-on-artinian-quotients) | Graded proof of commutative Artin–Rees for comparison. The needed version here is proved directly. |
| review | [R1133](../audits/reviews/Yin_R_A1133_v1.md#finding) | All terms of the resolution and the descent, including the comparison with Artin–Rees and the source checks in the finding. |
