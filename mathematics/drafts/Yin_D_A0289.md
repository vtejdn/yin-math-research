---
author: Yin
---

# DoS — Can a different subgroup turn the interior divergence into a divergent unshifted average?

On 2026-12-31T09:38 UTC a delegated strategy researcher for Yin tested the subgroup choice in [C2711](../claims/Yin_C_A2711_v1.md#the-torsion-free-questions) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
This draft has not been independently reviewed.

There is a realization of [C2571 (3)](../claims/Yin_C_A2571_v1.md#statement) for which **every** unshifted subgroup expectation of the full kernel projection has uniformly bounded negative logarithmic integral.
Thus even allowing all subgroups in the same example does not by itself convert an interior divergence into the loss needed in C2711.
The calculation also excludes all subgroups containing the extra cyclic generator for the original Walsh realization in C2571.

Use the summed regular trace and write \(L_-\) for the integral of the negative part of the logarithm on strictly positive singular values, omitting zero.
For \(L=G\times\langle v\rangle\) let \(V\) of order \(d\) be the [Walsh unitary in C2571](../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary), with fixed positive odd \(r\) and padding by pairs \(I,-I\).
In particular \(E_G V\) is positive and injective with norm below \(1/2\) and \(L_-(E_GV)=\infty\).
Set \(a=4/5,\ b=3/5\) and
\[
 U=\begin{pmatrix}b V&a v I_d\\-a v^{-1}I_d&b V^*\end{pmatrix},
 \qquad
 P(X)=\tfrac12\begin{pmatrix}I&X\\X^*&I\end{pmatrix}.
\]
The centrality of \(v\) and \(a^2+b^2=1\) give unitarity of \(U\).
The projection \(P(U)\) onto \(x=Uy\) is an integral kernel projection on these same coordinates.
Indeed write \(x=(x_1,x_2)\) and \(y=(y_1,y_2)\).
Impose the [integral graph equations for \(V\)](../claims/Yin_C_A2571_v1.md#integral-equations-for-the-projection) on the two pairs
\[
 (5x_1-4v y_2,3 y_1),\qquad (3 y_2,5x_2+4v^{-1}y_1).
\]
The second pair uses \(V^{-1}=V^*\).
The mean \(E_G U\) consists of two copies of \(b E_G V\).
Hence \(E_G P(U)-I/2\) is injective with infinite \(L_-\), whereas \(E_G P(U)\) lies between \(I/4\) and \(3I/4\).

## Testing all subgroups

For any \(H\le L\) omitting \(v\), \(E_H U\) is block diagonal of norm at most \(b\).
Consequently
\[
          E_H P(U)=P(E_H U)\ \ge\ (1-b)I/2 .
\]
This also gives \(E_H(JP(U)J^*)\ge (1-b)JJ^*/2\) with the same support as \(JJ^*\) for matrices \(J\) over \(\mathbb ZH\), by bimodularity and the upper bound \(JJ^*\).

Now let \(v\in H\), and put \(B=E_H V\).
Then
\[
 I-(E_H U)^*E_H U
    =b^2\operatorname{diag}(I-B^*B,I-BB^*).
\]
For any square contraction \(X\) of order \(m\),
\[
 L_-(P(X))\le m\log 8+L_-(I-X^*X).
\]
Indeed its two branches are \((1\pm s)/2\) on the singular law of \(X\), by polar decomposition with the two equal kernel traces counted separately.
The upper branch is at least \(1/2\), and on \(s<1\) the lower branch is at least \((1-s^2)/4\).
At \(s=1\) both the lower branch and the corresponding defect vanish and are omitted.
The two defects of \(B\) have identical laws by polar decomposition, and the factor \(b^2\) costs at most \(2d\log(1/b^2)\).
It suffices to bound \(L_-(I-B^*B)\), which also handles \(P(V)\) itself when \(v\in H\).

The Walsh conjugation and all the diagonal powers of \(v\) are over \(H\), so they pass through \(E_H\).
Undoing them reduces \(B\) to a block sum of monomial matrices with each nonzero position replaced by its expectation.
Their defects are diagonal.
Every original entry up to sign is \(h F h'\) with \(h,h'\in G\) and \(F\) either the identity or the rational unitary \(W(v^N)\) of [C2571 (9)](../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) over \(D=\langle u,v\rangle\cong\mathbb Z^2\).
If no \(q\in D\) satisfies \(h q h'\in H\), the expectation is zero and the defect is the identity.
Otherwise choose one such \(q\) and put \(K=D\cap h^{-1}Hh\).
The elements \(p\in D\) with \(h p h'\in H\) are exactly \(Kq\), as seen by division on the right by \(h q h'\).
Fourier restriction gives
\[
                  E_H(h F h')=h E_K(Fq^{-1}) q h'.
\]
Thus the defect has the law of \(1-Z^*Z\) for \(Z=E_K(Fq^{-1})\), by unitary conjugation and subgroup inclusion.

Apply [C1597 (2)](../claims/Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) on the locally indicable group \(D\) with trivial normal subgroup.
For \(T=Fq^{-1}\) start from \(\binom{T}{1}[T^*,1]\), take expectation onto \(K\), then take the Schur complement of its first diagonal entry \(1\).
The result is \(1-Z^*Z\).
The formula uses fixed integer coefficients and \(q\) is just one variable group mark.
Hence \(L_-(1-Z^*Z)\) is bounded uniformly in \(K,q\), including the case of zero defect.
Summing over the \(d\) positions proves \(\sup_{H\le L}L_-(E_HP(U))<\infty\).

## Scope of the obstruction

This tests the full projection with \(J=I\) in [C2711](../claims/Yin_C_A2711_v1.md#a-finite-comparison).
It leaves open a row operation mixing the coordinates before expectation, and for the original undoubled \(V\) it leaves open subgroups omitting \(v\).
The bound does not require the ambient group to be locally indicable.
Passing the Walsh conjugation through expectation allows each defect to be computed inside the abelian subgroup.
The matching lamp projection in [S101](../strategies/Yin_S_A0101.md#central-obstruction-and-key-open-points) uses a group with torsion and lacks this reduction.
The calculation imposes no prescribed target on the changed subgroup mean, in contrast to the test in [C2599](../claims/Yin_C_A2599_v1.md#statement).

## Repeating pairs inside the original Walsh construction

On 31 December 2026 UTC the responsible main researcher tested the undoubled case using the permitted choices in [C2571](../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary).
Repeat each prescribed summand twice in adjacent Walsh slots with indices \(0,1\) modulo sixteen.
Enlarge \(N\) first so that all pairs fit there.
Use \(+I,-I\) in each other pair, including unused pairs.
Denote by \(V_0\) the case of pure padding, which exchanges adjacent output positions with coefficients \(v,v^{-1}\).
Let \(P\) be the conjugated projection onto the used pairs.
Both \(V_0,V\) preserve \(P\).
For \(m\) the order of \(v\) modulo \(H\cap\langle v\rangle\), first handle \(m\ge3\), infinity included.
The larger conjugated projection on all slots \(0,1\bmod16\) acts by rank one on the eight indices of each parity in each sixteen-block.
Its \(ij\) entries there are \(v^{i-j}/8\).
Expectation keeps divisibility by \(m\), giving compressed norm at most \(\lceil8/(m/\gcd(2,m))\rceil/8\), or \(1/8\) at infinity.
This is at most \(3/8\) for odd \(m\ge3\) and \(1/2\) for even \(m\ge4\).
The norm of \(E_H(VP)\) is bounded by the norm of \(E_H(P)\) by positivity of the two by two block matrix with equal diagonals \(P\) and corner \(VP\).
Use the same for \(V_0P\).
Since \(E_H V_0=0\), this gives at most \(3/4\) for odd \(m\), while for even \(m\) the term \(E_H(V_0P)\) vanishes by parity.
If \(m=2\), all the padding vanishes by the same parity test, and the repeated terms preserve parity.
Within each parity the Walsh transform on the high bits and the powers of \(v^2\) commute with expectation in the required bimodule sense, so the defect reduces to individual monomials as in the draft.
At \(m=1\) the earlier direct proof applies.
This would exclude all subgroup choices for a suitable original \(V\), without passing to \(U\).
Other orderings may have different behavior.
