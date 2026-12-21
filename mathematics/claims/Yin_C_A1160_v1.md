---
author: Yin
---
# Repetition of a group label can leave a modular kernel preserved by all endomorphisms

The unrestricted determinant comparison still allows a modular kernel which does not survive two occurrences of the same group label.
The two occurrences can be conjugations inside the original finite group.
One can make the smallest support of a nonzero relation arbitrarily large.
We also classify the additive maps preserving the relations on the normal subgroup in the example.

A delegated researcher for Yin found the signed representation and the \(q=8\) separation using two additive three-dimensional spaces on 21 December 2026 UTC in the investigation of [A0008](../tasks/Yin_T_A0008_v2.md#original-question) along [S37](../strategies/Yin_S_A0037.md#next-discriminating-step-and-decision-conditions).
I developed the family, the classification and the minimum-support separation below.
The [free group construction of C1156](Yin_C_A1156_v1.md#repeating-a-label) violates the unrestricted comparison.
Here all the comparisons hold, and the obstruction is inside a finite normal \(2\)-subgroup.

## Statement

Let \(q=2^m\) for any odd integer \(m\ge3\).
Put \(K=\mathbb F_{q^2}\) and write \(V\) for its additive group, also viewed as an affine plane over \(\mathbb F_q\).
Let
\[
  H=K^\times\rtimes\langle \sigma\rangle,\qquad
  \sigma(v)=v^4,\qquad G=V\rtimes H
\]
with the indicated field automorphism and scalar multiplications acting on \(V\).
There are adjoint-invariant normalized Sylvester ranks \(\rho_{p,a}\) on \((\mathbb Z/p^a)G\) satisfying **all** the comparisons and compatibility conditions of [C663 (1)–(3)](Yin_C_A0663_v1.md#statement).
At every prime and every height the ideal of elements of rank zero is preserved by every group endomorphism.

Write \(J\) for that ideal at \(p=2,\ a=1\).
Then
\[
 \begin{split}
 J&=\bigoplus_{h\in H}J_V h,\\
 J_V&=\left\{f\in\mathbb F_2[V]:
               \sum_{v\in D}f_v=0\text{ for every affine }
                                    \mathbb F_q\text{-line }D\right\}.        \tag{1}
 \end{split}
\]
The least support size of a nonzero element of \(J\) is \(q+2\).

Let \(T:V\rightarrow V\) be any additive map, acting on the group ring by linear extension \(T_*\) on the labels.
Then
\[
 \boxed{\quad T_*J_V\subset J_V
       \quad\Longleftrightarrow\quad
     \ker T\text{ contains an }\mathbb F_q\text{-line, or }T
        \text{ is a semilinear automorphism over }\mathbb F_q.\quad}           \tag{2}
\]
For every failure there is a witness on exactly \(q+2\) labels.
In particular, for \(T(v)=v+v^4\) there is such an \(f\in J_V\) with
\[
                    \sum_{v\in V} f_v\,[v]\,[\sigma v\sigma^{-1}]
                                     \notin J,                              \tag{3}
\]
using brackets for group elements in the group ring.
The two inner automorphisms here are the identity and conjugation by \(\sigma\).

These examples do not violate evaluation faithfulness or stable finiteness.
In fact the ordinary regular matrices of these finite groups give a different compatible family faithful on every first digit.

## Argument

### An integral signed representation

Fix a one-dimensional \(\mathbb F_q\)-subspace \(L\subset V\).
For each sign character of \(L\) choose an extension \(\chi\) to \(V\), using the trivial extension for the trivial character.
This is possible by extending a binary basis.
Take the direct sum \(B\) of the signed permutation representations
\[
              v\longmapsto \chi(v)\,\lambda_{V/L}(v+L)
\]
on the free integral module on \(V/L\).
Changing the extension conjugates by a diagonal sign matrix, since the ratio of two extensions is a character of \(V/L\).
Over the complex numbers the representations together contain each character of \(V\) exactly once, by Fourier expansion on \(V/L\).
Induce \(B\) from \(V\) to \(G\) to obtain an integral signed permutation representation \(\Phi\) unitarily equivalent to the regular representation.
Indeed the direct sum is unitarily equivalent to the regular representation of \(V\), and induction uses one copy on each coset.
Write \(d=|G|\).

On reduction modulo \(p^a\) take as rank the length of the image of the expanded matrix divided by \(ad\).
These are the ordinary normalized image ranks over finite chain rings, as in [C1156](Yin_C_A1156_v1.md#lengths-and-minors).
For the triangular inequality the image projects onto the image of one diagonal block with kernel containing the image of the other.
Products cannot increase either image length, and direct sums add.
The group adjoint acts by transpose, which preserves the elementary divisors.
Compatibility follows by identifying multiplication by \(p^{b-a}\) at height \(b\) with the embedding of the height \(a\) module.

For an integral matrix \(X\) let \(s_1,\ldots,s_l\) be the positive Smith entries of \(\Phi(X)\).
The regular rank is \(l/d\) and the successive increments of \(a\rho_{p,a}\) are
\[
                       d^{-1}\#\{j:v_p(s_j)<a\}.
\]
Thus the total weighted deficit in C663 (2) is \(d^{-1}\log\prod_j s_j\).
This is bounded by the omitted-zero logarithmic determinant with regular trace.
Indeed the product of the Smith entries is the gcd of the maximal nonzero minors, whereas the product of nonzero singular values is the Euclidean norm of their list by Cauchy–Binet.
The zero matrix gives zero on both sides.
For completed rational evaluations with pivot invertible modulo \(p\), use the same integral bordered matrix as in [C663](Yin_C_A0663_v1.md#completed-rational-evaluations).
The pivot has full rank at every height at this prime and over the complex numbers by its ordinary determinant.
Elimination subtracts its size from both ranks, so the single-prime bound for the bordered matrix gives (3) there.
These arguments also apply to the unmodified regular permutation matrices, whose reductions are faithful on the group ring by evaluation at the identity vector.
Consequently evaluation faithfulness follows from C663, and direct finiteness at all sizes also follows immediately from finite dimensionality.

### Kernels at all heights

For any modulus write an element as \(\sum_h f_h h\) over the group ring of \(V\).
In the induced representation a fixed \(h\) uses only blocks from a coset \(u\in H\) to \(hu\).
The block for \(f_h h\) is the action of \(f_h\) in \(B\) after conjugation of the labels by \((hu)^{-1}\).
As \(u\) varies this tests all \(H\)-translates of \(L\), which are exactly the \(\mathbb F_q\)-lines through zero by scalar transitivity.
Different \(h\)'s use disjoint block positions.
By independence of the extension choices, the vanishing criterion for each \(f_h\) is therefore
\[
         \sum_{v\in D} (f_h)_v \chi(v)=0 \pmod {p^a}
         \quad\text{for all affine lines }D
                  \text{ and all sign characters }\chi\text{ of }V .        \tag{4}
\]
In fact the entries of each signed block are these sums.
Reducing at the first power of two gives (1).

Every endomorphism \(\varphi\) of \(G\) sends \(V\) into \(V\), since \(|H|=(q^2-1)m\) is odd.
Its restriction has \(H\)-invariant kernel and is therefore zero or invertible by the transitive scalar action on nonzero vectors.
In the first case (4) with the trivial character gives zero augmentation for each coefficient \(f_h\), so the image of the entire element vanishes.
In the second case the restriction normalizes \(H\) in the binary linear group.
Indeed conjugation by \(\varphi(h)\) on \(V\) is the action of the induced image of \(h\) in \(H\), and the action is faithful.

Such a normalizer preserves the \(\mathbb F_q\)-lines.
To see this the commutator subgroup of \(H\) is the subgroup of cubes in \(K^\times\), by the fourth power action.
Its centralizer in \(H\) is \(K^\times\).
For \(1\le j<m\), the map \(\sigma^j\) cannot fix the whole subgroup of order \((4^m-1)/3>4^{m-1}\), by the degree of \(X^{4^j}-X\).
Thus the scalar group is characteristic, as is its unique subgroup of order \(q-1\).
The latter has orbits on nonzero vectors exactly the punctured lines.
Additivity now preserves the affine lines too, and sign characters are permuted.
It follows from (4) that every coefficient after applying the restriction of \(\varphi\) is still killed in the representation.
Right multiplication by \(\varphi(h)\) preserves this vanishing, proving the assertion for all endomorphisms.

### Minimum supports and a quadratic test

The minimum support for even intersections in (1) is the affine plane case of [Calkin, Key and de Resmini, Theorem 1](../audits/literature/CKdR99/readme.md#yin).
We include the argument since the construction will detect individual maps.
A point of a nonempty support needs another point on each of the \(q+1\) lines through it, giving the lower bound \(q+2\).
For equality use
\[
                        S=\{0\}\cup\{v\in K:v^{q+1}=1\}.
\]
It has size \(q+2\) by cyclicity of the multiplicative group.
Each line through zero meets the norm-one set once since squaring permutes \(\mathbb F_q\).
For a line \(u+t v\) missing zero, \(t\in\mathbb F_q\), the quadratic equation for norm one has nonzero linear term \(u^q v+u v^q\) and thus either zero or two roots.
So \(S\) gives a relation, and (1) transfers the minimum to \(J\).

Write \(\operatorname{tr}\) for the trace \(\mathbb F_q\rightarrow\mathbb F_2\) and \(t_c(v)=cv+(cv)^q\) for \(c\in K\).
These are the \(\mathbb F_q\)-linear forms on \(V\), since the pairing is nondegenerate by the nonzero map \(w\mapsto w+w^q\).
Composing with \(\operatorname{tr}\) gives all binary linear forms, as \(\operatorname{tr}(1)=1\) and the two binary spaces have the same dimension.
One has
\[
    \sum_{v\in S}\operatorname{tr}(t_c(v))\operatorname{tr}(t_d(v))
                       =\operatorname{tr}(c d^q+c^q d).                     \tag{5}
\]
Indeed on the norm-one group \(t_c(v)=cv+c^q v^{-1}\).
In multiplying the two trace expansions, the powers of \(v\) are \(\pm2^i\pm2^j\) for \(0\le i,j<m\).
Their absolute values are at most \(q\), so only zero exponents survive summation.
They give (5), since \(q+1\) is odd.
Choose \(c,d\) with \(c d^q+c^q d=1\), possible by taking \(c=1\) and using surjectivity of the relative trace.
Thus for **any** two independent \(\mathbb F_q\)-linear forms \(a,b\), a linear change of coordinates over \(\mathbb F_q\) takes \(S\) to a set \(S'\) with
\[
             \sum_{v\in S'}\operatorname{tr}(a(v))
                                   \operatorname{tr}(b(v))=1.               \tag{6}
\]
It still gives a relation of minimum support.

### Which maps preserve the kernel

Use the binary transpose of \(T\) on the space of \(\mathbb F_q\)-linear forms under the pairing \((a,v)\mapsto\operatorname{tr}(a(v))\), and call it \(T^\vee\).
Suppose some \(\mathbb F_q\)-line of forms has image under \(T^\vee\) spanning dimension two over \(\mathbb F_q\).
Take two members \(c a,d a\) of this line whose images are independent, with \(c,d\in\mathbb F_q\).
Apply (6) to those images.
For the resulting set the sum
\[
                 \sum_{v\in S'} \operatorname{tr}(c\,a(Tv))
                                      \operatorname{tr}(d\,a(Tv))
\]
equals one.
Yet the summand as a function of \(Tv\) is constant on each fiber of \(a\).
If \(T_*\) preserved the relation, every such fiber would receive even mass, a contradiction.

It remains to classify binary linear maps sending each line into a line.
If the range of \(T^\vee\) lies in one line of forms, \(T\) kills its annihilator line by the trace pairing.
If the range spans dimension two, take two forms \(a,b\) with independent images.
They themselves are independent by the line condition.
Write
\[
        T^\vee(ca)=\eta(c)T^\vee(a),\qquad
        T^\vee(cb)=\xi(c)T^\vee(b).
\]
The two functions are additive and take one to one.
The condition on the line of \(a+b\) gives \(\eta=\xi\), and that on the line of \(a+db\) gives \(\eta(cd)=\eta(c)\eta(d)\).
Thus \(\eta\) is a field automorphism.
The transpose \(T\) is semilinear with inverse field automorphism, by the nondegenerate pairing and invariance of the trace under field automorphisms.
It is invertible by the same pairing.

Conversely when \(T\) kills a line, every nonempty fiber of \(T\) is a union of affine lines, so it kills \(J_V\).
A semilinear automorphism permutes the affine lines.
This proves (2) with the stated witnesses.
Finally \(v\mapsto v+v^4\) has kernel \(\mathbb F_4\), of size strictly between one and \(q\).
It fails both conditions, proving (3).

## Current assessment

[Selected decision](#decision-reviewed-repeated-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:07 |
| status | open |
| reason | The signed representations at every prime and height and the minimum-support classification of label maps require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full comparisons, endomorphisms, (1)–(3), minimum support and the limitation for the group property. |
| argument | [Argument](#argument) | Whole proof, including signed induction, normalizers and the trace pairing (5)–(6). |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Compatibility, determinant and completed comparisons, bordering and the consequence of a faithful first digit. |
| support | [C1156](Yin_C_A1156_v1.md#decision-reviewed-first-kernel) | Length normalization and comparison with the restricted free group example. |
| support | [CKdR99](../audits/literature/CKdR99/readme.md#yin) | Theorem 1 with plane dimension two and flats of dimension one, proved here at this scope. |

### Decision reviewed-repeated-labels

| Field | Value |
| --- | --- |
| date | 2026-12-21T21:12 |
| status | proved |
| reason | Independent inspection confirms the full family of comparisons, the characterization of preservers and the smallest witnesses. The obstruction lies in a finite normal subgroup and concerns a choice of ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full comparisons, endomorphisms, (1)–(3), minimum support and the limitation for the group property. |
| argument | [Argument](#argument) | Whole proof, including signed induction, normalizers and the trace pairing (5)–(6). |
| dependency | [C663](Yin_C_A0663_v1.md#decision-full-reviewed-scope) | Compatibility, determinant and completed comparisons, bordering and the consequence of a faithful first digit. |
| support | [C1156](Yin_C_A1156_v1.md#decision-reviewed-first-kernel) | Length normalization and comparison with the restricted free group example. |
| support | [CKdR99](../audits/literature/CKdR99/readme.md#yin) | Theorem 1 with plane dimension two and flats of dimension one, proved here at this scope. |
| review | [R1112](../audits/reviews/Yin_R_A1112_v1.md#finding) | All claims, the signed construction and the classification using the trace pairing, with all inputs. |
