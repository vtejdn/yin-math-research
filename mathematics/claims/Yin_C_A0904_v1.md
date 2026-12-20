---
author: Yin
---

# Algebraic coefficients and the trace of the finite central part

Restriction of scalars replaces a matrix by a larger one over the smaller field.
To compare ranks, it suffices to do the trace calculation on central idempotents.
When their Fourier support lies in a finite group, their trace is rational and the restriction counts it exactly with the degree of the field extension.

## Statement

### A finite extension

Use the left regular representation, group trace summed on matrix diagonals, affiliated algebra \(U_J\) and actual star-regular closure \(R_F(J)\) of \(FJ\).
Let \(G\) be a discrete group and \(F\subseteq\mathbb C\) a conjugation-stable subfield.
Use \(d_F,\Lambda_F,B_F\) as in [C903](Yin_C_A0903_v1.md#denominators-on-powers).
Assume multiplication is injective on
\[
                        R_F(G^j)\otimes_F\mathbb C
                                      \ \longrightarrow\ U_{G^j}
                                \qquad(j\ge1)
\]
and
\[
                 \liminf_{j\to\infty}
                   j^{-2}\log_2 d_F(G^j)<1 .                        \tag{1}
\]
In particular (1) holds if \(B_F(G)<\infty\).

For every conjugation-stable field \(K\subseteq\mathbb C\) of finite degree \(l\) over \(F\), all the following hold at every power \(J=G^j\).

1. Multiplication identifies \(R_K(J)=R_F(J)\otimes_F K\).
   This is semisimple Artinian.
   Every central projection belongs to \(K[T^j]\) where \(T\) is the largest finite normal subgroup of \(G\).
2. Let \(\theta:K\to M_l(F)\) be the representation by multiplication in an \(F\)-basis.
   Replacing \(c\in K\) by \(\theta(c)\), and \(a\in R_F(J)\) by \(I_l\otimes a\), multiplies the tracial rank of **every** rectangular matrix over \(R_K(J)\) by \(l\).
   Applying instead any field embedding \(K\to\mathbb C\) fixing \(F\) preserves the rank, with no adjoint requirement on the embedding.
3. In particular
   \[
                   d_F(J)\ \mid\ d_K(J)\ \mid\ l d_F(J).          \tag{2}
   \]
   The first factor in this divisibility is finite.

### The algebraic closure

Suppose \(B_F(G)<\infty\) and let \(k\) denote all elements of \(\mathbb C\) algebraic over \(F\).
Then
\[
 \begin{split}
        R_k(G^j)&=R_F(G^j)\otimes_F k,\qquad
        B_k(G)=B_F(G),\\
        d_k(G^j)&\le B_F(G)^j
                            \qquad(j\ge1).
 \end{split}                                                       \tag{3}
\]
Multiplication on \(R_k(G^j)\otimes_k\mathbb C\) is still injective.
For each fixed \(m\ge1\) there is a positive integer \(l_m\) such that
\[
                    d_k(G^m)^n\mid l_m d_F(G^{mn})
                                  \qquad(n\ge1).                   \tag{4}
\]

## Argument

### Length before the comparison of traces

Subgroup inclusion makes every \(d_F(G^j)\) finite under (1), since an infinite denominator persists at all larger powers.
Every finite subgroup order divides \(d_F(G)\) by its averaging projection.
The [finite conjugacy argument of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) gives the finite group \(T\) and its description by elements of finite order with finite conjugacy class.

Fix \(K\) and \(J\).
Put \(S=R_F(J)\) and \(A=S\otimes_F K\subseteq U_J\), using the injection in the statement.
It is stable under adjoints by conjugation stability and the actual multiplication map.
The right regular module of \(S\) has finite length at most \(d_F(J)\), by [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The right \(S\)-module \(A\) is a direct sum of \(l\) such modules, of length at most \(l d_F(J)\).

We check that \(A\) already contains the inverse on supports of each \(a\in A\).
With \(b=a^*a\), the descending chain \(b^n A\) stabilizes by that finite length, so \(b^n=b^{n+1}c\) for some \(n\ge1\) and \(c\in A\).
Multiplication on the left by \((b^\dagger)^n\) **in the ambient algebra** gives \(s(b)=b c\).
Multiplication now by \(b^\dagger\) gives \(b^\dagger=s(b)c\), which belongs to \(A\).
Thus \(a^\dagger=b^\dagger a^*\in A\).
By minimality and the reverse inclusion \(A\subseteq R_K(J)\) this proves \(A=R_K(J)\).
Splitting off minimal right ideals as in C399 proves the semisimple Artinian assertion, since every chain of right ideals is a chain of right \(S\)-submodules.

In particular the number \(b_K(J)\) of orthogonal nonzero projections in [C902](Yin_C_A0902_v1.md#statement) is at most \(l d_F(J)\).
Indeed their right ideals in \(A\) are independent nonzero right \(S\)-submodules.
Thus (1) gives a strict upper bound of one on the lower quadratic coefficient for \(\log_2 b_K(G^j)\).
By [the central support test](Yin_C_A0902_v1.md#statement), all central projections of \(A\) lie in \(\mathbb C[T^j]\).
Here the fixed \(l\) is used on **all** the powers.

### Restriction of scalars

Multiplication on \(A\otimes_K\mathbb C\) is injective by associativity of scalar extension and the assumed injection over \(F\).
Thus if \(e\in A\) is a central projection, its expansion on \(T^j\) has coefficients in \(K\).
In fact the finite group elements are independent over \(\mathbb C\) in \(U_J\).
If \(e\) were outside their \(K\)-span, adjoining \(e\) would give a \(K\)-independent list dependent over \(\mathbb C\), contrary to injectivity.

Write \(t_e=\tau(e)\).
This is rational since it is the ordinary matrix rank of the corresponding projection in the regular representation of \(T^j\) divided by \(|T|^j\).
It is precisely the identity coefficient of \(e\).
After restriction of scalars the resulting idempotent over \(F[T^j]\) has summed trace \(l t_e\) because the identity coefficient becomes \(t_e I_l\).
Its rank is the same as its trace, by ordinary finite-dimensional idempotent diagonalization and division by \(|T|^j\).
For a field embedding as in the statement the identity coefficient stays \(t_e\), so the image idempotent has rank \(t_e\), even if not orthogonal.

Now let \(e\) range over the minimal central projections of \(A\).
Within each matrix block, the equivalent diagonal matrix units have isomorphic image modules, and their sum is \(e\).
Both maps preserve these algebraic identities.
The ranks of the new diagonal units therefore add up to the new rank of \(e\) and are all equal within its block.
As in [the normalization in C899](Yin_C_A0899_v1.md#algebraic-extension-and-actual-inverses), elimination over the division ring reduces each rectangular rank to counting these units.
All invertible changes restrict or embed as invertible changes in the corresponding ambient size.
Thus the two rank formulas on central projections give exactly the asserted formulas for arbitrary matrices.
In particular \(l\Lambda_K(J)\subseteq\Lambda_F(J)\), and the reverse inclusion \(\Lambda_F(J)\subseteq\Lambda_K(J)\) without the multiplier holds by the original field inclusion.
This proves (2).

### A uniform bound over all finite algebraic choices

Suppose now \(B_F(G)<\infty\).
By (2) and the [supremum formula for the rates](Yin_C_A0903_v1.md#denominators-on-powers) every fixed finite \(K\) as above has \(B_K(G)=B_F(G)\).
It follows that \(d_K(G^j)\le B_F(G)^j\), with no dependence on \(l\).
The algebraically closed field \(k\) is the directed union of these \(K\), by adjoining the conjugates of any finite list too.
All finite matrix expressions, including the operations generating the star-regular closure, use only a finite list.
Consequently
\[
                    R_k(J)=S\otimes_F k,\qquad
                    \Lambda_k(J)=\bigcup_K\Lambda_K(J).
\]
Since the denominators at fixed \(j\) are bounded positive integers and any two divide a common one on this list, their maximum is attained and is \(d_k(J)\).
This gives (3) and tensor associativity gives the injection.

For fixed \(m\) choose a single finite extension \(K\) attaining that maximum on \(G^m\) and put \(l_m=[K:F]\).
Products of rank group elements on independent coordinates give
\(d_K(G^m)^n\mid d_K(G^{mn})\) by [C903](Yin_C_A0903_v1.md#reusing-the-last-coordinates).
Using (2) on \(G^{mn}\) with this same \(K\) proves (4).

## Current assessment

[Selected decision](#decision-reviewed-algebraic-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:16 |
| status | open |
| reason | Check the comparison of finite field extension ranks when neither the field representation nor its conjugates preserve the involution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor identification for the regular closure, finite group Fourier support of central projections, exact trace factor, rank invariance under embeddings and the arithmetic and rate assertions. |
| argument | [Argument](#argument) | Length of the scalar tensor before trace comparison, finite group coefficient recovery, rank on each matrix block and passage to the directed union of the finite extensions. |
| dependency | [C903](Yin_C_A0903_v1.md#denominators-on-powers) | Rank group products and the supremum description of the exponential rate. |
| dependency | [C902](Yin_C_A0902_v1.md#statement) | Central projections on powers under a strict upper bound for the lower quadratic coefficient. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Largest finite normal subgroup for bounded torsion. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite length and comparison of rank groups. |
| dependency | [C899](Yin_C_A0899_v1.md#algebraic-extension-and-actual-inverses) | Normalization by equivalent diagonal idempotents in an actual matrix ring. |

### Decision reviewed-algebraic-extension

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:21 |
| status | proved |
| reason | Finite length bounds the projection count before extending the trace comparison. Once the center is supported on the finite normal part, its identity coefficients are rational and their weights determine the exact restriction factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Tensor identification for the regular closure, finite group Fourier support of central projections, exact trace factor, rank invariance under embeddings and the arithmetic and rate assertions. |
| argument | [Argument](#argument) | Length of the scalar tensor before trace comparison, finite group coefficient recovery, rank on each matrix block and passage to the directed union of the finite extensions. |
| dependency | [C903](Yin_C_A0903_v1.md#denominators-on-powers) | Rank group products and the supremum description of the exponential rate. |
| dependency | [C902](Yin_C_A0902_v1.md#statement) | Central projections on powers under a strict upper bound for the lower quadratic coefficient. |
| dependency | [C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Largest finite normal subgroup for bounded torsion. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Finite length and comparison of rank groups. |
| dependency | [C899](Yin_C_A0899_v1.md#algebraic-extension-and-actual-inverses) | Normalization by equivalent diagonal idempotents in an actual matrix ring. |
| review | [R861](../audits/reviews/Yin_R_A0861_v1.md#finding) | Independent full check of the injectivity hypothesis throughout, the length argument, the support test, the nonstar representations and the arithmetic of the finite and algebraic extensions. |
