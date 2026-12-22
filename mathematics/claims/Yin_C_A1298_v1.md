---
author: Yin
---

# Products of two abelian subgroups in arbitrary overgroups of a fixed lifting problem

The support bound in [C1297](Yin_C_A1297_v1.md#statement) uses a homomorphism to a wreath product.
Passing to an arbitrary overgroup could destroy the homomorphism.
Here a different fixed right lift gives an obstruction in the overgroup itself, even if it has torsion.
The proof uses the elementary commutator calculation in Itô's theorem on a finite set and a monochromatic line.
I considered this question on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).

## Statement

For a sufficiently large prime \(p\), take the outer dimension \(t\) and the intermediate dimension \(b=8p^6\) of [C607](Yin_C_A0607_v1.md#statement), so \(t>2b\).
There are a finitely generated recursively presented torsion-free group \(H\), an infinite order central \(s\) and fixed integral matrices
\[
           U\in M_{t,b}(\mathbb ZH),\qquad V\in M_{b,t}(\mathbb ZH),
           \qquad UV\equiv (1-s)I_t\pmod p
\]
with \(VV^*\) boundedly invertible.
Put
\[
          P=\pi_{\ker V},\qquad l=a+\lfloor\log_p a\rfloor,\qquad
          Y_a=(1-s^{p^l})I_t .
\]
For every \(a\ge1\) the equation
\[
                      M V=Y_a-p^aT                                  \tag{1}
\]
is attainable over \(\mathbb ZH\).
In **every** overgroup \(J\) of \(H\), an integral \(t\)-square \(T\) over \(J\) satisfying even
\[
                       TP=p^{-a}Y_aP                                 \tag{2}
\]
makes the stack of \(V,T\) injective with singular mass at least \(t-b\) in \((0,2p^{-a}]\), using the sum of group traces on the diagonal.

Allow covering sets
\[
                    x A y B z,\qquad A,B\le J\ \text{abelian},
                              \quad x,y,z\in J .                     \tag{3}
\]
The two groups and all three elements may vary with the set, \(a\) and \(J\).
Singletons and translates of a single abelian group are allowed.
For each fixed \(m\ge1\) the following hold.

1. For all sufficiently large \(a\), in any solution of (1) over \(\mathbb ZJ\), the union of supports in **each row of \(M\)** cannot be covered by \(m\) sets (3).
   There is no coefficient bound.
2. For every fixed \(B_0>0\), for all sufficiently large \(a\), in any solution of (2) over \(\mathbb ZJ\), the support of **each diagonal entry of \(T\)** with collected coefficients bounded by \(B_0\) in absolute value cannot be covered by \(m\) sets (3).
   Only coefficients on \(H\) need this bound.

The thresholds depend only on the fixed construction, \(m\) and, in part 2, \(B_0\).
For example, part 2 excludes a bounded number of translated products of two geometric sums of arbitrary lengths with uniformly bounded integral prefactors and no repeated labels within each product.
This includes two infinite cyclic directions having trivial intersection after conjugating across the intervening translate, with distinct powers in each sum.
There is no requirement that the directions lie in \(H\).
Even a finitely presented torsion-free overgroup is available by [C746](Yin_C_A0746_v1.md#statement).

For this same example there is also a homomorphism to \(\mathcal L=\mathbb Z^{(\mathbb Z)}\rtimes\mathbb Z\).
In overgroups admitting an extension of that homomorphism the full [C1297 bound (3)](Yin_C_A1297_v1.md#a-bound-even-with-cyclic-polynomials) and its gate consequence hold for (2) without a coefficient bound.
None of these claims optimizes the choice of lift for a prescribed modular product.

## Argument

### A finite obstruction to two abelian factors

Use \( [h,k]=hkh^{-1}k^{-1}\).
Let \(x_1,\ldots,x_4\) freely generate a free group in any ambient group and put
\[
        E=\{e\}\cup\{x_i,x_i^{-1}:1\le i\le4\}
                   \cup\{x_i^{-1}x_j:1\le i,j\le4\}.                \tag{4}
\]
We claim that \(E\) cannot be contained in a single (3).
Translate the conjugates of the factors to the left, writing (3) as \(A'B'g\).
If this contains \(e\), then \(g=b^{-1}a^{-1}\) with \(a\in A', b\in B'\), so the set equals \(A'(aB'a^{-1})\).
Rename the two abelian factors \(A,B\).

Here we adapt the lemma and the calculations in parts (i) and (ii), especially (1) and (2) of part (ii), in [Sharifi, Sha24](../audits/literature/Sha24/readme.md#yin), a proof of the global theorem of [Itô, Ito55](https://doi.org/10.1007/BF01180647).
The global theorem used as background in [C287](Yin_C_A0287_v1.md#reducing-the-intersection-and-bounding-the-support) assumes a whole group is a product.
We need just the decompositions forced by (4).
In the online formula text I read on 22 December 2026 UTC, the opening convention in Sha24 displays \(xyxy^{-1}y^{-1}\), which would simplify to \(xyxy^{-2}\).
The lemma's expansion and part (i) both use \(xyx^{-1}y^{-1}\) as here.
The argument below checks the identities directly and uses no global theorem.

Suppose \(E\subset AB\).
Write
\[
             x_i=a_i b_i,\qquad x_i^{-1}=c_i d_i,
                   \qquad a_i,c_i\in A,\quad b_i,d_i\in B .
\]
Then \(d_i a_j\in AB\) for every \(i,j\), since \(c_i d_i a_j b_j\in AB\).
Consequently all the commutators \([a_j,d_i^{-1}]\) commute pairwise.
Indeed, for \(h=a_j,k=d_i^{-1},u=a_s,v=d_r^{-1}\), write
\[
              u^{-1}k=v_1u_1,\qquad v^{-1}h=u_2v_2,\qquad
                   u_i\in A,\quad v_i\in B .
\]
The first decomposition follows by inversion, the second directly.
Conjugating by \(u\) gives \(u^{-1}[h,k]u=[h,v_1]\), since \(u\) commutes with \(h\) and \(u_1\) disappears between \(h\) and \(h^{-1}\) in the expansion.
Similarly \(v^{-1}[h,k]v=[u_2,k]\).
Applying the second calculation to \([h,v_1]\) and the first to \([u_2,k]\) gives
\[
      (uv)^{-1}[h,k](uv)=[u_2,v_1]=(vu)^{-1}[h,k](vu).
\]
Thus \([h,k]\) commutes with \(uv(vu)^{-1}=[u,v]\).

Finally, moving commuting factors past each other gives
\[
\begin{aligned}
 [x_i,x_j]
 &=\big(a_i[a_j,b_i]a_i^{-1}\big)^{-1}
                    a_j[a_i,b_j]a_j^{-1}\\
 &=[a_j,d_i^{-1}]^{-1}[a_i,d_j^{-1}].
\end{aligned}
\]
For the first line the product expands to \(a_i b_i a_j b_i^{-1} b_j a_i^{-1} b_j^{-1} a_j^{-1}\), which equals \([x_i,x_j]\) by commutation within \(B\).
For the second use \(a_i b_i=d_i^{-1}c_i^{-1}\) and \(c_i\in A\), and similarly at \(j\).
It follows that \([x_1,x_2]\) commutes with \([x_3,x_4]\), impossible by free reduction.
This proves the claim.

### From a line to a covering obstruction

For completeness, we use the following elementary proof of the finite line statement of Hales and Jewett ([HJ63](https://www.jstor.org/stable/1993764)).
I checked this formulation for any finite numbers of colors and letters in the opening of the [published abstract of Pol12](https://annals.math.princeton.edu/2012/175-3/p06) on 22 December 2026 UTC for attribution.
We do not use the density theorem or import the proof in either paper.
For every alphabet size \(d\) and number \(r\) of colors there is \(N(d,r)\) such that any coloring of the words of length \(n\ge N(d,r)\) has a monochromatic line.
On that line fix the letters outside a nonempty set of positions and use the same variable letter throughout that set, taking every possible value.

The one-letter case takes length one.
Choose two letters \(\alpha,\beta\) when \(d\ge2\) and put \(k=N(d-1,r)\).
Choose block lengths from last to first by
\[
                        n_i=r^{d^{i-1+\sum_{j>i}n_j}}
                                     \quad(1\le i\le k).
\]
Use the sum of those lengths, fixing any extra letters.
From first to last, put one variable in each block.
For block \(i\) compare the \(n_i+1\) strings of \(\alpha\)'s followed by \(\beta\)'s.
Record for each its colors in all contexts of the earlier \(i-1\) variables and the later raw positions.
There are at most \(n_i\) color vectors.
Take two equal ones and put a common variable in the positions where their strings differ, fixing the rest of the block.
Swapping \(\alpha,\beta\) on this variable henceforth leaves the color unchanged for every context.
After all choices, the induction hypothesis with \(\beta\) deleted gives a line on the \(k\) variables.
Its missing value has the color of the \(\alpha\)-value by changing one variable at a time.
The varied blocks give the required nonempty set of positions.

Take the direct product of \(n\) copies of the free group on \(x_1,\ldots,x_4\), embedded in any group.
If \(E^n\) were covered by \(r\) sets (3), color each point with any one of its covering sets.
At length at least \(N(|E|,r)\), one such set contains a line, hence after translation a copy of (4) in the diagonal free group on its variable positions.
This contradicts the preceding obstruction.
The conclusion holds also for any fixed left and right translates of \(E^n\).

### A right lift with commuting positions

Let \(H_0=H_p\) of C607 and \(Z=\langle s\rangle\le H_0\).
Let \(F\) be the free group on \(x_1,\ldots,x_4\), let \(L=F\times\mathbb Z\), and put
\[
           K=L^{(\mathbb Z)}\rtimes\langle v\rangle,\qquad
           H=H_0*_{Z}(Z\times K).
\]
Here \(v\) shifts positions up by one and the base is the restricted direct product.
We regard \(L\) at position zero.
The group \(K\) is generated by \(v\) and this copy of \(L\), with a recursive presentation obtained by requiring its distinct translates to commute.
It is torsion-free by projection to the shift group and torsion-freeness of the base.
The amalgam retains \(Z\) centrally and is recursively presented.
It is torsion-free since a finite order element is conjugate into a vertex group by the amalgam normal form ([DW13 v3](../literature/pdf/DW13--arxiv-v3.pdf#page=22), Corollary 3.9, Example 3.11 and Remark 3.13(ii)), as a cyclically reduced word of length at least two has powers of unbounded reduced length.
Use the retraction \(\rho:H\rightarrow K\) killing \(H_0\).
Projection of the copies of \(L\) onto their integer coordinate gives the indicated map \(\varphi:H\rightarrow\mathcal L\).

Choose lifts \(U,V_*\) of the factors of C607 in \(H_0\).
For \(g\) any of its stable letters, so \(g\notin Z\) by projection onto the group on those letters, set
\[
           V_0=V_*+pR[I_b\ \ gI_b\ \ 0],\qquad P_0=\pi_{\ker V_0}.
\]
Take \(R\) a sufficiently large integer.
Then \(V_0V_0^*\) is boundedly invertible and
\[
         zP_0=0,\quad z\text{ a square-summable row supported in }
                   h Z\quad\Longrightarrow\quad z=0 .              \tag{5}
\]
Indeed use the [argument of C1297 (4)](Yin_C_A1297_v1.md#reserving-two-letters) for \(Z\).
After scaling \(V_0\) by \(1/(pR)\) the limiting row matrix has product with its adjoint \(2I_b\).
The limiting kernel projection has norm on each such row at least \(1/\sqrt2\) times the row norm, since the off-diagonal terms translate by \(g,g^{-1}\) into the complement of the coset.
The projections converge in norm.

In \(L\) put \(D_0=E\times\{0,1\}\), using additive notation for the integer component, and use the group-ring elements
\[
     A=p+\sum_{d\in D_0}d,\qquad D=A v,\qquad C=1-pD .
\]
Thus the identity coefficient in \(A\) is \(p+1\).
Choose \(p>|D_0|\).
The inverse \(A^{-1}\) is supported on \(L\) with coefficient sum in absolute value at most \(1/(p+2-|D_0|)\), by expanding about the identity coefficient.
Consequently
\[
             Q=C^{-1}=-\sum_{j\ge1}p^{-j}(v^{-1}A^{-1})^j
                       \quad\text{in }\ell^1(K).                    \tag{6}
\]
Put \(V=V_0 C\), with \(C\) acting diagonally.
The positive lower bound for \(CC^*\) gives invertibility of \(VV^*\).
The modular product is unchanged.
The [telescoping and binomial calculation of C642](Yin_C_A0642_v1.md#raising-the-precision) uses only this product and centrality of \(s\), so gives (1).
The dimension and injectivity argument in [C1297](Yin_C_A1297_v1.md#an-integral-consequence-of-the-projection-equation) applies to (2) over every overgroup.
Indeed \(P\) has trace \(t-b\) by polar decomposition and \(Y_a\) is injective by infinite order.
The stack has norm at most \(2p^{-a}\) on \(P\), so its strict upper singular subspace meets \(P\) trivially.

### Integrality after projecting back to the subgroup

If \(X\) is integral over \(H\) and \(XP=0\), then
\[
                               XQ\in M_t(\mathbb ZH)                 \tag{7}
\]
for square \(X\).
Indeed \(XQP_0=0\) since \(VQ=V_0\).
Consider one row of \(XQ\) with possible labels \(x w\), where \(x\) ranges over a finite list from \(X\) and \(w\in K\).
In a fixed left \(H_0\)-coset, \(\rho(xw)\) is fixed, so at most one \(w\) works per \(x\).

If \(xw,x'w'\) lie in the same coset, then \(w^{-1}x^{-1}x'w'\in H_0\).
In \(H/Z=(H_0/Z)*K\), write \(c\) for the image of \(x^{-1}x'\).
If \(c\notin K\), it has an \(H_0/Z\) syllable in its reduced word.
For \(w^{-1} c w'\) to belong to \(H_0/Z\), the initial \(K\) syllable of \(c\) must cancel exactly with \(w^{-1}\), with \(w=e\) if there is no such initial syllable.
Thus \(w\) is fixed and only one coset is possible for this pair.
In all but finitely many cosets, every such pair therefore has \(c\in K\).
Then \(w^{-1} c w'\in K\cap(H_0/Z)=\{e\}\), so all labels in that coset lie in a single translate of \(Z\).

Right multiplication by \(P_0\) preserves the rows supported on each left \(H_0\)-coset.
By (5) all but finitely many cosets contribute zero.
This proves finite support.
Now compare successive heights given by the shift coordinate under \(\rho\) in
\[
                           XQ-p(XQ)D=X .
\]
Each term of \(D\) has height one, so starting below the support proves integrality, giving (7).

Restrict \(T\) entrywise to \(H\), denoting this by \(T_H\).
This preserves (2) since \(P\) has its entries in \(\mathcal N(H)\).
Put \(X=Y_a-p^aT_H\), and set \(n=a-1\).
Then (7) and the finite geometric sum give
\[
              N=XQ\equiv Y_a\sum_{j=0}^{n}p^jD^j
                                   \pmod{p^a}.                      \tag{8}
\]
Each word
\[
       w(d)=d_0 v d_1 v\cdots d_{n-1}v,\qquad d_i\in D_0
\]
is the configuration with entries \(d_i\) at positions \(0,\ldots,n-1\) followed by \(v^n\).
The words are distinct, have height \(n\), and multiplication by \(s^{p^l}\) moves them out of \(K\).
Hence on every diagonal the coefficient at each of them in (8) equals \(p^n\) modulo \(p^a\).
By (6) the heights in \(Y_aQ\) are negative.
It follows for every diagonal \(i\) that
\[
                     \left|[w(d)](T_H Q)_{ii}\right|\ge 1/p,       \tag{9}
\]
where the square brackets extract a coefficient.

### Applying the two covering bounds

In (1), restrict \(M\) to \(H\) as well.
Then \(N=M_H V_0\).
Thus the support of row \(i\) of \(M\), multiplied on the right by the fixed finite union \(S\) of supports of \(V_0\), contains all \(w(d)\).
Take the letters \((x,0)\), \(x\in E\), and remove the final \(v^n\) by right translation.
A cover by \(m\) sets (3) for that row would give one by \(m|S|\) such sets for \(E^n\).
This is impossible for \(n\ge N(|E|,m|S|)\), using \(N(d,r)\) for the line bound above.

For (2) choose a fixed finite set \(S'\subset K\) so the coefficient sum in absolute value of \(Q\) outside it is less than \(1/(p B_0)\).
Such a set exists by (6).
When the indicated diagonal coefficient bound holds, these omitted terms contribute less than \(1/p\) in absolute value to each coefficient in (9).
Thus the support of \(T_{ii}\) multiplied on the right by \(S'\) contains every \(w(d)\).
Apply the same argument with \(m|S'|\).
For the geometric sums in the statement, any coincidence \(a y b=a' y b'\) with \(a,a'\in A,\ b,b'\in B\) would give \(a'^{-1}a=y b'b^{-1}y^{-1}\in A\cap y B y^{-1}\).
Trivial intersection gives the asserted multiplicity bound.

Finally, without any coefficient restriction, (9) gives for each word a label of \(T_{ii}\) of the form \(w(d)w^{-1}\), \(w\) in the support of \(Q\).
Such \(w^{-1}\) is a product of terms \(h v\) with \(h\in L\), by (6).
Its appended configuration uses only positions from \(n\) onward.
Choosing letters with every possible binary integer component therefore gives all binary prefixes and a blank negative past under \(\varphi\).
The [count of C1297](Yin_C_A1297_v1.md#counting-with-a-blank-past) applies when \(\varphi\) extends.
This last argument alone gives no such count in the arbitrary overgroups of parts 1 and 2.

## Current assessment

[Selected decision](#decision-reviewed-two-abelian-factors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:05 |
| status | open |
| reason | The finite commutator test, covering bounds in arbitrary overgroups and the fixed lift await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both arbitrary-overgroup assertions, the gate bound when the map extends, the standing equations, fixed data and spectral mass. |
| argument | [Argument](#argument) | Commutators, line coloring, subgroup restriction, (5)–(9) and the two covering arguments. |
| dependency | [C607](Yin_C_A0607_v1.md#statement) | Full dimensions, central subgroup, stable letters and modular product. |
| dependency | [C642](Yin_C_A0642_v1.md#raising-the-precision) | Telescoping and central binomial for the chosen lifts. |
| dependency | [C1297](Yin_C_A1297_v1.md#argument) | Projection estimate on one coset, spectral argument and counting after passing to the wreath product. |
| dependency | [C746](Yin_C_A0746_v1.md#statement) | Existence of a finitely presented torsion-free overgroup. |
| dependency | [Sha24](../audits/literature/Sha24/readme.md#yin) | Commutator method adapted from the lemma and parts (i) and (ii), with both required decompositions proved here. |

### Decision reviewed-two-abelian-factors

| Field | Value |
| --- | --- |
| date | 2026-12-22T19:10 |
| status | proved |
| reason | I accept the proof. The finite commutator calculation needs only the indicated products, and the truncation in part 2 uses just the one bounded diagonal on the original subgroup. The correction to the literal simplification in the source note leaves all calculations unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both arbitrary-overgroup assertions, the gate bound when the map extends, the standing equations, fixed data and spectral mass. |
| argument | [Argument](#argument) | Commutators, line coloring, subgroup restriction, (5)–(9) and the two covering arguments. |
| dependency | [C607](Yin_C_A0607_v1.md#statement) | Full dimensions, central subgroup, stable letters and modular product. |
| dependency | [C642](Yin_C_A0642_v1.md#raising-the-precision) | Telescoping and central binomial for the chosen lifts. |
| dependency | [C1297](Yin_C_A1297_v1.md#argument) | Projection estimate on one coset, spectral argument and counting after passing to the wreath product. |
| dependency | [C746](Yin_C_A0746_v1.md#statement) | Existence of a finitely presented torsion-free overgroup. |
| dependency | [Sha24](../audits/literature/Sha24/readme.md#yin) | Commutator method adapted from the lemma and parts (i) and (ii), with both required decompositions proved here. |
| review | [R1249](../audits/reviews/Yin_R_A1249_v1.md#finding) | R1249 checked the two-factor test, coloring, group and projection formulas, coefficient bounds and overgroup scopes, including the corrected source note and the normal form citation. |
