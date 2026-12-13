---
author: Yin
---

# Augmentation bounds on integral elimination of modular pivots

The delegated researcher developed this project deduction for Yin on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#route).
The [interval argument in L102](../ledger/Yin_L_A0102_v1.md#a-limitation-of-triangular-submatrices) rules out leaving a bounded number of coordinates by permuting rows and columns to find a triangular minor.
We use the augmentation at a single prime to treat arbitrary invertible integral changes of basis, even after adjoining identity blocks and enlarging the group.
The main agent suggested including targets of positive rank after augmentation.

## Statement

Let \(G\) be a discrete group and write \(X_0=\varepsilon(X)\) for entrywise augmentation, which sends every group element to \(1\).
Consider a matrix over \(\mathbb ZG\)
\[
                A=\begin{pmatrix}J&R\\ L&W\end{pmatrix}
\]
with square diagonal blocks of sizes \(m,t\) and \(\det J_0\ne0\).
Say that elimination leaves size \(h\) if for some overgroup \(G'\supseteq G\), some \(a,b\ge0\), some invertible matrices \(U,V\) over \(\mathbb ZG'\) and some \(B\in M_h(\mathbb ZG')\),
\[
               U(A\oplus I_a)V=B\oplus I_b .                         \tag{1}
\]
This includes eliminating any square block with inverse over the integral group ring.

Form the finite abelian groups
\[
 C=\mathbb Z^m/J_0\mathbb Z^m,\qquad
 M=(L_0J_0^{-1}R_0\mathbb Z^t+\mathbb Z^t)/\mathbb Z^t
                     \ \subseteq\ (\mathbb Q/\mathbb Z)^t .
\]
For a prime \(p\) put \(d_p=\operatorname{null}_{\mathbb F_p}(J_0\bmod p)\) and \(r_p=\dim_{\mathbb F_p} M[p]\), where \(F[n]\) denotes the subgroup killed by \(n\) in an abelian group \(F\).
Then
\[
               h\ \ge\ \operatorname{null}_{\mathbb F_p}(A_0\bmod p)
                 \ \ge\ \left\lceil\frac{d_p-r_p}{2}\right\rceil .     \tag{2}
\]
In particular \(2h\ge d_p\) whenever \(L_0J_0^{-1}R_0\) is integral, with no restriction on \(W\).
The bound in terms of \(d_p,r_p\) alone is sharp.
More generally, for \(n=p^j,\ j\ge1\), write \(K_n=\ker(A_0\bmod n)\) on columns over \(\mathbb Z/n\mathbb Z\).
Then
\[
                |C[n]|\le |K_n|^2 |M[n]|
                         \le n^{2h}|M[n]|.                            \tag{3}
\]

Suppose \(J\) itself is an integer matrix, \(q\ge2\) is an integer and \(H=qJ^{-1}\) is integral.
For \(p\mid q\), let \(p^e\) be the exact power of \(p\) dividing \(q\).
Then \(T=LHR\bmod p^e\) factors over \((\mathbb Z/p^e\mathbb Z)G\) through \(d_p\le 2h+r_p\) coordinates.
Here \(r_p\) is the dimension of the subgroup killed by \(p\) in the image of \(T_0\) on columns modulo \(p^e\).
In particular, for squarefree \(q\) one has \(r_p=\operatorname{rank}_{\mathbb F_p} T_0\).
If \(T_0=0\) modulo the whole prime power, bounded size after (1) requires a bounded intermediate dimension for the same modular target.

For the [triangular construction in L102](../ledger/Yin_L_A0102_v1.md#a-triangular-choice-of-the-desired-output) with the actual widths from [C479](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target), one has \(h\ge cN^{1236}\) for an absolute \(c>0\) and all sufficiently large even \(N\).
This still holds with an arbitrary lower right block, and also for the [torsion-free construction in C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse) with that freedom.
For the unmodified matrix of C480 one even has \(h\ge dt\), the entire target size there.
For the matrix of [C478 before packing](Yin_C_A0478_v1.md#combining-the-congruences) the bound is at least the largest prime block size for its specified factors and arbitrary \(W\).
That size tends to infinity.
The scalar construction in C478 uses a different operation.

## Argument

### The two kernels after augmentation

The augmentation on an overgroup restricts to the original augmentation.
It preserves invertible matrices and so does subsequent reduction modulo \(n\).
Hence (1) gives \(|K_n|=|\ker(B_0\bmod n)|\le n^h\).
In particular it gives the first inequality of (2).
An integral block elimination fits (1) by permuting the block into position, clearing its row and column by block shears, and multiplying it by its integral inverse.

For a finite abelian group \(F\) one has \(|F[n]|=|F/nF|\) by counting the kernel and image of multiplication by \(n\).
In particular \(|C[p]|=p^{d_p}\), since \(C/pC\) is the cokernel of \(J_0\bmod p\).
The group \(C\) is finite since \(\det J_0\) kills it by the adjugate formula.
Let \(D\) be the image in \(C\) of \(R_0\mathbb Z^t\) and define
\[
        \varphi:C\longrightarrow(\mathbb Q/\mathbb Z)^t,\qquad
        [v]\longmapsto L_0J_0^{-1}v+\mathbb Z^t .
\]
Adding \(J_0u\) to \(v\) changes \(L_0J_0^{-1}v\) by the integer vector \(L_0u\), so the map is well defined.
Since \(\varphi(D)=M\), the map \(D/pD\to M/pM\) is onto.
Thus \(|M[p]|\le |D[p]|\le |C[p]|\) and \(r_p\le d_p\).

Projection onto the first \(m\) coordinates maps the cokernel of \(A_0\bmod n\) onto
\[
  \mathbb Z^m/(J_0\mathbb Z^m+R_0\mathbb Z^t+n\mathbb Z^m)
             =(C/D)/n(C/D).
\]
Indeed every output of the first block row vanishes in this quotient and every class has a lift with zero last coordinates.
As \(A_0\bmod n\) acts between finite groups of equal size, its cokernel has size \(|K_n|\).
This gives
\[
                         |(C/D)[n]|\le |K_n| .                        \tag{4}
\]

For the other kernel there is an isomorphism
\[
      \ker(J_0\bmod n)\longrightarrow C[n],\qquad
                 x\bmod n\longmapsto [J_0x/n].
\]
Changing the lift of \(x\) changes \(J_0x/n\) by an element of \(J_0\mathbb Z^m\).
The inverse sends \([v]\in C[n]\) to \(nJ_0^{-1}v\bmod n\).
Indeed \(nv\in J_0\mathbb Z^m\) makes the column integral, and adding \(J_0u\) to \(v\) adds \(nu\) to the column.
Under this isomorphism \(\varphi\) takes the value \(L_0x/n+\mathbb Z^t\).
Consequently each element of \(D[n]\) killed by \(\varphi\) gives a distinct vector \((x,0)\bmod n\) in \(K_n\).
The image of \(D[n]\) is contained in \(M[n]\), so
\[
                          |D[n]|\le |K_n|\,|M[n]| .                   \tag{5}
\]
The map \(C[n]\to (C/D)[n]\) has kernel \(D[n]\).
Multiplying (4) and (5) proves (3), and taking \(n=p\) proves the rest of (2).

### Sharpness and repeated blocks

For fixed \(p\) one can attain equality in (2) for arbitrary \(0\le r_p\le d_p\) with integer entries.
Take \(J=p I_{d_p}\) and combine the following disjoint blocks, grouping all pivot coordinates first.
Use \(r_p\) blocks \(\left(\begin{smallmatrix}p&1\\1&0\end{smallmatrix}\right)\), each invertible over \(\mathbb Z\) and contributing one dimension to \(M[p]\).
For each pair of remaining pivot coordinates take
\[
                   \begin{pmatrix}
                        p&0&0\\0&p&1\\1&0&1
                   \end{pmatrix}.
\]
Here \(L_0J_0^{-1}R_0=0\).
The last two rows and the first and last columns form a unimodular minor, leaving one coordinate.
A single unpaired pivot \(p\) is kept.
One may add an identity block if needed.
This realizes \(h=\lceil(d_p-r_p)/2\rceil\), allowing the empty remainder.

If \(J_0\) is a direct sum of pivots, \(d_p\) adds over the summands.
Thus repeating a pivot \(l\) times requires \(2h\ge l d_p\) for the original \(d_p\) if the full new \(L_0J_0^{-1}R_0\) is integral.
This applies even when the new \(L,R,W\) couple the copies under this hypothesis.
Coupling \(l\) diagonal blocks \(p I_b\) by \(I_b\) on the first block superdiagonal and zeros elsewhere off the diagonal gives \(d_p=b\), since reduction modulo \(p\) leaves just the shift.
The bound \(2h\ge b\) still applies if the augmented product is integral.
Vanishing of the separate diagonal targets alone does not ensure this integrality for coupled blocks.
For example, with \(l=2,\ b=1,\ L_0=\operatorname{diag}(1,0)\) and \(R_0=\operatorname{diag}(0,1)\), the only nonzero entry of \(L_0J_0^{-1}R_0\) is \(-1/p^2\) in position \((1,2)\).

### An integer pivot and the modular target

For \(H=qJ^{-1}\) integral, the group \(M\) identifies, by multiplication of representatives by \(q\) and reduction modulo \(q\), with the image of \(L_0 H R_0\bmod q\).
The Chinese remainder decomposition of the columns splits this image into its images at the exact prime powers dividing \(q\).
Only the factor modulo \(p^e\) contributes elements killed by \(p\).
This proves the assertion about \(r_p\).
For \(e>1\) reduction of \(T_0\) modulo \(p\) alone can lose this information, as the one entry \(p\bmod p^2\) shows.

The image \(E\) of \(H\bmod p^e\) on scalar columns is a quotient of \(C\), since \(HJ=qI_m\).
Hence \(E/pE\) has dimension at most \(d_p\).
Lift a spanning list of length \(d_p\) to \(E\) and call the subgroup generated by the lifts \(E'\).
The equality \(E=E'+pE\) gives \(E=E'+p^e E=E'\) by iteration.
Writing each column of \(H\bmod p^e\) in these generators gives a matrix factorization \(H=H_1 H_2\bmod p^e\) through \(d_p\) coordinates.
Thus \(T=(L H_1)(H_2 R)\) in the indicated group ring.
In particular for \(J=\bigoplus_{\ell\mid q}\ell I_{b_\ell}\) indexed by the prime divisors of squarefree \(q\), one has \(d_p=b_p\) and \(T=(q/p)L_pR_p\bmod p\) with the corresponding column and row blocks.

### The torsion-free examples

In L102 the common target is \((1-s)I_t\), with augmentation zero at each prime.
Write \(t_p,r'_p\) for the output and intermediate sizes of the \(1-s\) factorization in C479.
In [C479, (7)](Yin_C_A0479_v1.md#factorization-over-the-group-algebra) the number \(w\) equals \(2(m-|E|)+R|E|\), where \(m=p^{1236}\) and \(R=p^5\).
Thus \(w\ge2p^{1236}\), and [restriction of scalars there](Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) gives \(r'_p=24w\).
For \(b_p=r'_p\lceil t/t_p\rceil\) it follows that
\[
                            h\ge b_p/2\ge24p^{1236}.                 \tag{6}
\]
This applies also after performing the integral elimination in L102, since two reductions of the form (1) compose by adjoining the extra identities.

In [C480, (2)–(3)](Yin_C_A0480_v1.md#the-same-target-at-many-primes) the target is \(y\otimes I_t\), again of augmentation zero because \(y=d^4 I_d-S\) and \(\varepsilon(S)=d^4 I_d\).
The intermediate size is \(b_p=J' r'_p\lceil t/t_p\rceil\), with \(J'\) the number of terms used for \(y\).
It is positive since \(S\) has rank one and \(d>1\) for large \(N\).
This gives (6) for this construction too.
For both applications the largest prime \(P\) in the product \(q\) satisfies \(P\ge N/(8\log 2)\).
Indeed [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) gives \(\log q\ge N/2\).
As in [L103](../ledger/Yin_L_A0103_v1.md#which-cost-would-suffice), every prime in \((u,2u]\) divides \(\binom{2u}{u}\le4^u\) for integral \(u\ge1\).
Summing the logarithmic bounds over powers of two up to the last one strictly below \(P\) gives \(\log q\le 4P\log 2\).

For the [original lower right block in C480, (4)–(5)](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse), reduce the augmentation modulo two.
Every prime pivot is invertible there, and the augmented Schur complement equals
\[
            -\varepsilon(S+q^{-1}y)\otimes I_t=-d^4 I_{dt}.
\]
The denominator \(q\) is odd and \(d=2^{\lfloor(\log_2N)/16\rfloor}\) is even for large \(N\).
The complement therefore vanishes modulo two, giving nullity \(dt\) and \(h\ge dt\).

### The matrix before the scalar construction

In [C478](Yin_C_A0478_v1.md#combining-the-congruences) the target is \(e I_t\) for \(e=(1-a)/2\) at odd primes, so (2) always gives at least half the prime block size.
For the specified factors, [both parts of the left matrix](Yin_C_A0478_v1.md#one-involution-for-all-primes) contain a multiplier \(1-z_p\) and hence have augmentation zero modulo \(p\).
Copying, restricting and scaling preserve this vanishing.
All pivot columns for this prime vanish in \(A_0\bmod p\), proving \(h\ge 2 r'_p\lceil t/m_p\rceil\), where \(r'_p,m_p\) now denote the widths and output sizes of C477.

To see the growth directly, in [C477](Yin_C_A0477_v1.md#choice-of-field-and-directions) put \(D=\ell_p+1\), \(s=\lfloor\log_p D\rfloor\ge100\) and \(n=10(s+20)\).
The [hole count](Yin_C_A0477_v1.md#increasing-the-number-of-holes) leaves at least \(p^n/2\) points for large \(p\), since at most \(6p^5p^n/D^2\) were removed.
The [packing formula](Yin_C_A0477_v1.md#packing-without-a-splitting-field) gives \(r'_p\ge p^n/(2\ell_p^2)>p^{8s+198}/2\) since \(\ell_p<p^{s+1}\).
The [scalar in C478](Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) instead uses a corner of a finite group algebra and clears denominators.
The estimates here leave open fixed size by other constructions, and give no lower bound for the determinant of an arbitrary integral matrix.

## Current assessment

[Selected decision](#decision-reviewed-augmentation-elimination)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:32 |
| status | open |
| reason | The augmentation estimates, the factorization at prime powers and the applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds for integral elimination, modular widths and the three constructions. |
| argument | [Argument](#argument) | Kernel and cokernel counts, sharpness, repeated blocks, integer pivots and applications. |
| dependency | [C479](Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | The common binomial and exact widths before and after scalar restriction in (6). |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | The tensor target, augmented relator matrix, intermediate sizes and Schur complement modulo two. |
| dependency | [C477](Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) | The affine dimension, number of holes and packing width at each prime. |
| dependency | [C478](Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | The left factors before packing, their widths and the lower bound for the prime product. |
| support | [L102](../ledger/Yin_L_A0102_v1.md#a-triangular-choice-of-the-desired-output) | The elimination problem and the repeated binomial factors to which (6) applies. |
| support | [L103](../ledger/Yin_L_A0103_v1.md#which-cost-would-suffice) | The elementary dyadic estimate for the largest prime used in (6). |

### Decision reviewed-augmentation-elimination

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:42 |
| status | proved |
| reason | The augmented kernels and cokernels at each prime power bound what can remain after every integral equivalence in (1). The specified widths and the separate reduction at two yield the lower bounds for the three applications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds for integral elimination, modular widths and the three constructions. |
| argument | [Argument](#argument) | Kernel and cokernel counts, sharpness, repeated blocks, integer pivots and applications. |
| dependency | [C479](Yin_C_A0479_v1.md#decision-reviewed-torsion-free-factorizations) | The common binomial and exact widths before and after scalar restriction in (6). |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | The tensor target, augmented relator matrix, intermediate sizes and Schur complement modulo two. |
| dependency | [C477](Yin_C_A0477_v1.md#decision-reviewed-large-prime-compression) | The affine dimension, number of holes and packing width at each prime. |
| dependency | [C478](Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | The left factors before packing, their widths and the lower bound for the prime product. |
| support | [L102](../ledger/Yin_L_A0102_v1.md#a-triangular-choice-of-the-desired-output) | The elimination problem and the repeated binomial factors to which (6) applies. |
| support | [L103](../ledger/Yin_L_A0103_v1.md#which-cost-would-suffice) | The elementary dyadic estimate for the largest prime used in (6). |
| review | [Independent finding R449](../audits/reviews/Yin_R_A0449_v1.md#finding) | All statements, the sharpness of the estimate from two dimensions alone, repeated blocks, prime powers and the actual parameter choices. |
