---
author: Yin
---

# Subgroup intersections of division closures under locally indicable quotients

## Statement

For a discrete group \(P\) write \(M_P=\mathcal N(P)\) for its group von Neumann algebra in the left regular representation, \(U_P=L^0(M_P)\) for the affiliated algebra and \(D_P\) for the [division closure](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) of \(\mathbb CP\) in \(U_P\).
We use the canonical trace and the unnormalized matrix trace, and take sums and products in the affiliated algebra.

Let \(N\lhd G\) and suppose that \(N\) is torsion-free and satisfies [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract).
Suppose \(G/N\) is locally indicable, meaning that each of its nontrivial finitely generated subgroups maps onto \(\mathbb Z\).
For every \(H\le G\), put \(B=H\cap N\).
Then
\[
             D_G\cap U_H=D_H
             \quad\Longleftrightarrow\quad
             D_N\cap U_B=D_B .                                      \tag{1}
\]
In particular \(D_G\cap U_N=D_N\), and for locally indicable \(G\) one has \(D_G\cap U_H=D_H\) for every \(H\le G\).

Moreover, multiplication induces an injection of left \(D_G\)-modules
\[
                D_G\otimes_{D_N}U_N\longrightarrow U_G .             \tag{2}
\]
The tensor product is algebraic.
Consequently, for \(L\le N\) injectivity of \(D_G\otimes_{D_L}U_L\rightarrow U_G\) is equivalent to injectivity of \(D_N\otimes_{D_L}U_L\rightarrow U_N\).
No countability assumption on either group, normality of \(H\) in \(G\) or separability of \(H\) in \(G\) is needed.

The [earlier support criterion](Yin_C_A0158_v2.md#statement) relates multiplication to matrix projections for countable groups.
Here the intersection in (1) is obtained directly by descending each homogeneous term of a rational expression, while (2) uses a shortest linear relation.

## Argument

### Subgroup and cyclic coordinates

The [canonical subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserve and reflect affiliated units by the decomposition over right cosets, and identify \(D_P\) with the division closure of \(\mathbb CP\) inside \(U_G\) for \(P\le G\).
For subgroups \(P,R\) of any discrete group,
\[
                         U_P\cap U_R=U_{P\cap R}.                    \tag{3}
\]
Indeed the bounded transform \(F(x)=x(1+x^*x)^{-1/2}\) of an element of the intersection belongs to both von Neumann algebras.
Its Fourier vector at \(\delta_e\) is supported on \(P\cap R\), so the subgroup expectation fixes it by faithfulness of the trace.
Now \(x=F(x)(1-F(x)^*F(x))^{-1/2}\) belongs to \(U_{P\cap R}\).
These arguments use the actual full affiliated algebras, also for uncountable groups.

A locally indicable group has no nontrivial finite cyclic subgroup, so \(G/N\) is torsion-free.
As \(N\) is also torsion-free, this gives the same conclusion for \(G\).
By [Jaikin-Zapirain and López-Álvarez, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) with coefficient field \(\mathbb C\), \(G\) satisfies complex strong Atiyah.
The same is true of each subgroup by the coset decomposition, so each \(D_P\) for \(P\le G\) is a division ring by the [torsion-free criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
One can make this reduction on each finitely generated \(P\) first, with normal subgroup \(P\cap N\) and quotient in \(G/N\).
Every group-ring matrix and every finite scalar rational expression use only finitely many group elements, and the subgroup inclusions preserve their ranks and inverses.
This also gives the division ring assertion in the full \(U_G\) irrespective of the convention for uncountable groups in the source.

Suppose \(P\le G\) maps onto \(\mathbb Z\) with kernel \(K\), and \(t\in P\) maps to \(1\).
Distinct powers of \(t\) are right linearly independent over \(U_K\).
Indeed for a finite sum \(\sum_i t^i a_i=0\) multiply on the right by the affiliated unit \((1+\sum_i a_i^*a_i)^{-1/2}\) in \(M_K\).
Writing \(b\) for this multiplier, we have \(b a_i^*a_i b\le 1\) for all \(i\).
The resulting coefficients are bounded and the summands have Fourier supports in disjoint cosets \(t^iK\).
Hence \(a_i b=0\) for every \(i\), giving \(a_i=0\) by invertibility of \(b\).
Conjugation by \(t\) preserves \(D_K\), so with \(\sigma=\operatorname{Ad}_t\) we obtain the actual skew Laurent polynomial subring \(D_K[t^{\pm1};\sigma]\subset D_P\).

Every finite list in \(D_P\) has a common nonzero left denominator in this polynomial ring.
To see this, two nonzero polynomials of degrees at most \(m\) with no negative powers have a common nonzero left multiple.
Multiplying each on the left by polynomials of degrees at most \(m\) gives two left \(D_K\)-spaces of dimension \(m+1\) in a space of dimension \(2m+1\).
Their intersection is nonzero, and initial shifts by powers of \(t\) handle Laurent polynomials.
This gives common denominators by iteration.
In \(D_P\) the left fractions form a division subring, since a common left multiple rewrites \(a b^{-1}\) as a left fraction for nonzero polynomials \(a,b\), and \((b^{-1}a)^{-1}=a^{-1}b\).
They contain \(\mathbb CP\) and hence exhaust \(D_P\).
The same fractions embed \(D_P\) over the Laurent polynomials into \(D_K((t;\sigma))\), the formal skew series with exponents bounded below.
Indeed the lowest nonzero monomial gives a formal inverse by a geometric series after factoring it out, and equality of fractions in either ring is tested by a common left denominator.

### Minimal expressions and strict decrease

We use the [rooted-tree complexity and source](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) of Jaikin-Zapirain and López-Álvarez, arXiv v4, Sections 4.2–4.3.
Write \(V_P=\mathbb C^\times P\) for the scalar multiples of group elements by nonzero scalars, and \(T_P(x)\) for the least tree of a formal expression in \(\operatorname{Rat}(V_P)\cup\{0\}\) evaluating to \(x\in D_P\), with inverse of zero interpreted as zero.
These trees are well ordered.
The tree of an expression is unchanged by enlarging the group or multiplying on the right by a member of \(V_P\).
Thus \(T_G(x)\le T_P(x)\) for \(x\in D_P\), and \(T_P(xu)=T_P(x)\) for \(u\in V_P\), using multiplication back by \(u^{-1}\).
The comparison is unchanged in the fraction embedding above since it preserves the rational operations.

For \(P,K,t\) as above with \(P\) finitely generated, write \(0\ne y\in D_P\) as a formal sum of homogeneous terms \(y_j\in D_K t^j\).
[Proposition 5.1](../audits/literature/JZLA20/Yin_U001.md#key-induction) gives
\[
                       T_P(y_j)\le T_P(y).
\]
If equality holds for any \(j\), then \(y=y_j\) and **every** minimizing expression for \(y\) over \(V_P\) belongs to \(\operatorname{Rat}(V_K)t^j\).
In particular this conclusion applies to any nonzero monomial by equality with its sole term.
The proposition applies with regular coefficient ring \(D_K\), ambient ring \(D_K((t;\sigma))\) and comparison element \(y\) itself.
The division closure there is the embedded \(D_P\), so all nonzero elements of lower complexity are invertible.
Local indicability of \(P\) itself is unnecessary.

### Where the individual terms are affiliated

In the same finitely generated \(P\) let \(C\le P\) be arbitrary.
We claim that
\[
           y\in D_P\cap U_C\quad\Longrightarrow\quad
           y_j\in U_C\quad\text{for every }j.                      \tag{4}
\]
We use no convergence of the series in \(U_P\).
For instance, \((1-2t)^{-1}\) has formal terms \(2^j t^j\) for \(j\ge0\), which do not tend to zero in measure.
We compare two copies of its formal expansion by recording the height \(\chi:P\rightarrow\mathbb Z\) in a central variable.

Let \(J=(\bigoplus_{P/C}\mathbb Z/2)\rtimes P\) for the action by left translation on cosets, and let \(v\) be supported at \(C\) with value \(1\) there.
Then \(J\) is generated by \(P\) and \(v\).
The embeddings
\[
         \iota_1(a)=(0,a),\qquad
         \iota_2(a)=v\iota_1(a)v^{-1}=(\delta_C+\delta_{aC},a)
\]
agree on \(C\) and their images intersect precisely in that common copy of \(C\).
Use the same notation on affiliated algebras.
Each map on formal series
\[
           \sum_j b_j t^j\longmapsto
           \sum_j \iota_i(b_j t^j) z^j,\qquad b_j\in D_K,
\]
is an injective ring map into \(U_J((z))\), since the group powers in its coefficients implement \(\sigma\).
On \(D_P\) its image lies in the scalar division closure of \(\mathbb CJ[z]\) there.
Indeed group elements map to \(\iota_i(a)z^{\chi(a)}\), negative powers are allowed by inversion of \(z\), and inverses of nonzero elements of \(D_P\) map to actual formal inverses.

By [central Laurent specialization](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) this scalar division closure embeds in \(U_{J\times\mathbb Z}\) with \(z\) sent to the central group generator.
The composite on \(D_P\) is exactly the affiliated inclusion for the graph embedding \(a\mapsto(\iota_i(a),\chi(a))\), since they agree on the group ring and preserve inverses.
The two graph embeddings induce identical inclusions on \(U_C\).
For \(y\in D_P\cap U_C\) their values therefore coincide.
Injectivity of specialization gives \(\iota_1(y_j)=\iota_2(y_j)\) coefficient by coefficient.
By (3) and the intersection of the images of \(P\) in \(J\), this proves (4).
No division ring hypothesis on \(J\) is used.

### The intersection

Fix \(G,N,B\) with \(B\le N\) satisfying \(D_N\cap U_B=D_B\).
We prove \(x\in D_H\) for \(0\ne x\in D_G\cap U_H\) by induction on \(T_G(x)\), simultaneously for all \(H\le G\) with \(H\cap N=B\).

Choose a minimizing expression \(\alpha\) for \(x\) over \(V_G\).
By [Theorem 4.4](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) its source \(S\le V_G\) is finitely generated, \(\alpha=\beta\lambda g\) with \(\beta\in\operatorname{Rat}(S)\), \(\lambda\in\mathbb C^\times\), \(g\in G\), and \(S\le V\) whenever \(\alpha\in\operatorname{Rat}(V)V_G\) for \(V\le V_G\).
Let \(A\) be the image of \(S\) under \(V_G\rightarrow G\).
Thus \(x=b g\) for \(b\in D_A\) the value of \(\beta\lambda\).

As in the [cyclic intersection argument](Yin_C_A0148_v1.md#a-cyclic-intersection-in-a-locally-indicable-group), \(F(x)=F(b)g\) by unitary conjugation in the functional calculus.
Its nonzero Fourier vector is supported in \(H\cap Ag\).
Choose \(h=s g\) there with \(s\in A\).
Then
\[
                y=xh^{-1}=b s^{-1}\in D_A\cap U_C,\qquad C=A\cap H,
\]
by (3).
The expression \(\gamma=\alpha h^{-1}=\beta\lambda s^{-1}\) is over \(V_A\), and
\[
          T_G(x)=T_G(y)\le T_A(y)\le\operatorname{Tree}(\gamma)
                          =T_G(x).                               \tag{5}
\]
If \(A\le N\), then \(y\in D_N\cap U_B=D_B\), so \(x=yh\in D_H\).

Otherwise \(AN/N\) is a nontrivial finitely generated subgroup of \(G/N\).
Compose the quotient map with an epimorphism \(AN/N\rightarrow\mathbb Z\), giving \(\chi:AN\rightarrow\mathbb Z\) with kernel \(K'\) containing \(N\).
Its restriction to \(A\) is onto, with kernel \(K=A\cap K'\).
Choose \(t\in A\) of height one.
The series of \(y\) over \(D_K\) is unchanged upon passing to \(D_{K'}((t;\operatorname{Ad}_t))\), since the embeddings agree on Laurent fractions.
Every nonzero homogeneous term satisfies
\[
                  T_G(y_j)\le T_A(y_j)<T_A(y)=T_G(x).            \tag{6}
\]
Indeed equality in the middle would put \(\gamma\) in \(\operatorname{Rat}(V_K)t^j\) by (5) and Proposition 5.1.
Then \(\alpha=\gamma h\in\operatorname{Rat}(V_K)V_G\), forcing \(A\le K\), a contradiction.
This uses the original source of \(\alpha\) and requires no primitivity assertion about \(\gamma\).

By (4), \(y_j\in U_C\).
For \(y_j\ne0\) the Fourier vector of its bounded transform is supported on \(Kt^j\), since \(y_j\in D_K t^j\).
Consequently \(C\cap Kt^j\ne\varnothing\), so \(j\in\chi(C)\).
If \(\chi(C)=0\), the nonzero \(y\) has just one term, contradicting (6).
Write \(\chi(C)=d\mathbb Z\) with \(d>0\), and choose \(w\in C\) of height \(d\).
Set
\[
          L=H\cap K',\qquad c_m=y_{dm} w^{-m}\in D_K\cap U_L .
\]
Indeed \(t^{dm}w^{-m}\in K\) and (3) applies.
Crucially \(L\cap N=B\), even if \(A\) does not contain \(B\).
By (6) and invariance under multiplication by \(w^{-m}\), induction gives \(c_m\in D_L\) whenever \(c_m\ne0\).
Thus the expansion of \(y\) is \(\sum_m c_m w^m\) with all \(c_m\in D_L\).

### Recovering a fraction from its coefficients

Choose \(P_0 y=Q_0\) with \(P_0\ne0\) and \(P_0,Q_0\) Laurent polynomials in \(t\) over \(D_K\).
Multiply both sides on the left by a power of \(t\) so that the denominator has a nonzero constant coefficient.
Retain only degrees divisible by \(d\) in the two polynomials.
The resulting identity still holds formally because \(y\) has degrees in \(d\mathbb Z\).
Rewrite the retained powers by \(t^{di}=(t^{di}w^{-i})w^i\).
We obtain
\[
             \Big(\sum_i p_i w^i\Big)y=\sum_i q_i w^i,\qquad
                  p_i,q_i\in D_K\subseteq D_{K'},\quad p_0\ne0.
\]
Let \(\rho=\operatorname{Ad}_w\), which preserves both \(K'\) and \(L\).
The coefficient equations are
\[
                    \sum_i p_i \rho^i(c_{n-i})=q_n
                               \qquad(n\in\mathbb Z).
\]
Choose a right \(D_L\)-linear map \(f:D_{K'}\rightarrow D_L\) with \(f(p_0)=1\) by extending \(p_0\) to a basis.
As \(\rho^i(c_{n-i})\in D_L\), applying \(f\) to each equation yields
\[
             \Big(\sum_i f(p_i) w^i\Big)y=\sum_i f(q_i) w^i .     \tag{7}
\]
Both sides are images of elements of \(D_{AN}\) in its faithful skew series embedding.
Thus (7) holds in \(D_{AN}\).
Since \(w\in H\) and \(L\le H\), both polynomials in (7) lie in \(D_H\).
The one on the left is nonzero by its constant coefficient and the distinct heights.
Hence \(y\in D_H\) and \(x=yh\in D_H\), completing the induction.

The inclusion \(D_H\subseteq D_G\cap U_H\) follows from the canonical inclusions.
Applying the result with \(H=N\) proves \(D_G\cap U_N=D_N\).
For the converse in (1), \(B\lhd H\) satisfies complex strong Atiyah by restriction and \(H/B\) embeds in \(G/N\).
Hence the just proved normal case gives \(D_H\cap U_B=D_B\).
If \(D_G\cap U_H=D_H\), then \(D_N\cap U_B\subseteq D_H\cap U_B=D_B\), as required.
Taking \(N=\{e\}\) proves the locally indicable case.

### Multiplication over the normal subgroup

If (2) fails, there is a finite left \(D_N\)-independent family \(u_1,\ldots,u_r\) in \(U_N\) admitting a nontrivial relation
\[
                        \sum_{i=1}^r x_i u_i=0,\qquad x_i\in D_G.
                                                                    \tag{8}
\]
Indeed expand the second tensor factors of a nonzero kernel element in a left \(D_N\)-basis.
Choose such a family of least size, so every \(x_i\ne0\), and normalize on the left to \(x_1=1\).
Every other relation on this family with coefficients in \(D_G\) is a left multiple of (8), since subtracting the multiple matching its first coefficient gives a shorter relation if nonzero.

For each \(x_i\) choose a minimizing expression \(\alpha_i=\beta_i\lambda_i g_i\) as in the proof of (5), with source projecting to \(A_i\) and \(\beta_i\in\operatorname{Rat}(V_{A_i})\).
Let \(A\) be generated by all \(A_i\) and \(g_i\).
Then \(A\) is finitely generated.
Since \(\alpha_i\in\operatorname{Rat}(V_A)\), we have \(T_G(x_i)\le T_A(x_i)\le\operatorname{Tree}(\alpha_i)=T_G(x_i)\), so each \(\alpha_i\) minimizes over \(V_A\).
If \(A\le N\), (8) contradicts independence.
Otherwise choose \(\chi:AN\rightarrow\mathbb Z\), \(K'\), \(K\) and \(t\) as before.

Clear a common left denominator of the \(x_i\in D_A\), obtaining
\[
                   p x_i=\sum_n t^n a_{ni},\qquad
                   0\ne p\in D_K[t^{\pm1};\operatorname{Ad}_t],
                   \quad a_{ni}\in D_K .
\]
Here the finite sums use right coefficients.
Multiplication of (8) on the left by \(p\) gives
\[
                    \sum_n t^n\Big(\sum_i a_{ni}u_i\Big)=0 .
\]
Each inner sum belongs to \(U_{K'}\) because \(K,N\le K'\).
The right independence of the powers over \(U_{K'}\) proved above gives \(\sum_i a_{ni}u_i=0\) for each \(n\).
As \(x_1=1\), choose \(n\) with \(a_{n1}\ne0\) from the expansion of \(p\).
Uniqueness after normalization in (8) gives \(x_i=a_{n1}^{-1}a_{ni}\in D_K\) for every \(i\).

Now each \(x_i\) has just its degree-zero term.
By Proposition 5.1 every \(\alpha_i\) lies in \(\operatorname{Rat}(V_K)\).
The least-source property gives \(A_i\le K\).
The value of \(\beta_i\lambda_i\) is therefore a nonzero element of \(D_K\), so \(g_i\in D_K\) as well.
A group element in \(U_K\) belongs to \(K\) by its Fourier support.
Thus \(A\le K\), contradicting that \(\chi\) maps \(A\) onto \(\mathbb Z\).
This proves (2).

Finally, for \(L\le N\) use the identification
\[
       D_G\otimes_{D_L}U_L
             \simeq D_G\otimes_{D_N}(D_N\otimes_{D_L}U_L).
\]
The right \(D_N\)-space \(D_G\) is free and nonzero.
Tensoring with it preserves and reflects injectivity, and the final multiplication into \(U_G\) in (2) is injective.
This gives the last equivalence.

The argument proves (1) for arbitrary subgroups under the stated quotient hypothesis.
The separation of (8) uses \(N\le K'\) and does not by itself prove a corresponding injection for arbitrary \(H\).
For \(N=G\) the hypothesis already requires complex strong Atiyah for \(G\), so this result leaves the general [Atiyah question](../tasks/Yin_T_A0001_v1.md#contract) open.

## Assessment history

### Decision locally-indicable-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:09 |
| status | open |
| reason | The simultaneous induction and the shortest relation argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1), the normal and locally indicable cases, injection (2) and the equivalence for subgroups of the kernel. |
| argument | [Argument](#argument) | Cyclic fractions, termwise comparison of two graph embeddings, simultaneous descent with fixed intersection, coefficient equations and minimal relations. |
| dependency | [Subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions, reflection of units and compatibility of scalar rational operations. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | The torsion-free complex rank criterion of Linnell and Lück for division closures. |
| dependency | [Quotient theorem](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5, arXiv v4, pp. 31–32, for a torsion-free kernel satisfying complex strong Atiyah. |
| dependency | [Rational complexity](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4, especially Lemma 4.3 and Theorem 4.4, for invariance under units, the well-order and the least finitely generated source. |
| dependency | [Coefficient complexity](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1, pp. 25–26, including the conclusion for all minimizing expressions in the equality case. |
| dependency | [Central specialization](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Injectivity on the scalar division closure of polynomials over the group ring of the finitely generated auxiliary group in (4). |
| support | [Cyclic intersection](Yin_C_A0148_v1.md#a-cyclic-intersection-in-a-locally-indicable-group) | The bounded transform and coset translation used before (5), extended here to arbitrary subgroups. |

### Decision reviewed-locally-indicable-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-12T21:15 |
| status | proved |
| reason | I accept the proof of the intersection equivalence for every subgroup and of multiplication injectivity over the normal subgroup, including the transfer for its subgroups. The two graph maps compare formal terms without assuming convergence in the affiliated algebra. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1), the normal and locally indicable cases, injection (2) and the equivalence for subgroups of the kernel. |
| argument | [Argument](#argument) | Cyclic fractions, termwise comparison of two graph embeddings, simultaneous descent with fixed intersection, coefficient equations and minimal relations. |
| dependency | [Subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions, reflection of units and compatibility of scalar rational operations. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | The torsion-free complex rank criterion of Linnell and Lück for division closures. |
| dependency | [Quotient theorem](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5, arXiv v4, pp. 31–32, for a torsion-free kernel satisfying complex strong Atiyah. |
| dependency | [Rational complexity](../audits/literature/JZLA20/Yin_U001.md#rational-complexity) | Section 4, especially Lemma 4.3 and Theorem 4.4, for invariance under units, the well-order and the least finitely generated source. |
| dependency | [Coefficient complexity](../audits/literature/JZLA20/Yin_U001.md#key-induction) | Proposition 5.1, pp. 25–26, including the conclusion for all minimizing expressions in the equality case. |
| dependency | [Central specialization](Yin_C_A0143_v1.md#decision-analytic-laurent-specialization) | Injectivity on the scalar division closure of polynomials over the group ring of the finitely generated auxiliary group in (4). |
| support | [Cyclic intersection](Yin_C_A0148_v1.md#a-cyclic-intersection-in-a-locally-indicable-group) | The bounded transform and coset translation used before (5), extended here to arbitrary subgroups. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0172_v3.md#locally-indicable-quotients) | Complete statement, the fixed-intersection induction and shortest dependence, original source interfaces and limits. |

## Current assessment

[Selected decision](#decision-reviewed-locally-indicable-quotients)
