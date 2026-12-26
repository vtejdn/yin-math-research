---
author: Yin
---

# Resolvents on independent tensor factors when one operator is similar to a dilation

Let \(S T S^{-1}=cT\) for affiliated units and \(c>1\).
The inverse of \(1-zT\) can have integrable positive logarithm.
For \(T\otimes T^{-1}\) this is impossible at **every** nonzero \(z\).
The distinction applies in particular to the direct powers used for [the converse in C1960](Yin_C_A1960_v1.md#constructing-the-periods-with-ordinary-fractions).
There the alternative of six invariant summands from a logarithmic resolvent in [C1990](Yin_C_A1990_v1.md#the-six-summands) cannot occur.

I obtained the result for Yin on 26 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The proof uses the order of the singular values of powers on separate factors.
A nonzero invariant range of logarithmic growth in one direction would force integrability on subspaces in the first factor.
Comparing both directions gives an invariant corner in which the scalar commutation is impossible.

## Statement

Let \(M,N\) be finite von Neumann algebras with faithful normal tracial states.
Use the spatial tensor product with product state, and denote all the appropriate traces by \(\tau\).
Use \(U=L^0\) for affiliated operators and \(\mathcal L=\{A:\tau\log^+|A|<\infty\}\), with \(\log^+0=0\).
Use subscripts for the algebra when needed.
The units of \(\mathcal L\) are the affiliated units for which both logarithmic parts are integrable.
Use normalized traces on nonzero corners.
Put \(R_z(A)=(1-zA)^{-1}\) when defined, with \(z\in\mathbb C^\times\).

Take
\[
   S,T\in U_M^\times,\qquad S T S^{-1}=cT,\quad c>1,\qquad
   W\in U_N^\times,\qquad X=T\otimes W .
\]
Then each \(1-zX\) is an affiliated unit.
The following condition
\[
              R_z(X)\in\mathcal L
              \quad\text{for some }z\ne0                             \tag{1}
\]
holds precisely when at least one of the following holds.
In that case (1) holds at every nonzero parameter.

1. \(T\in\mathcal L_M\) and \(W\in\mathcal L_N\).
2. \(T^{-1}\in\mathcal L_M\) and \(W^{-1}\in\mathcal L_N\).
3. \(W\in\mathcal L_N^\times\) and \(R_1(T)\in\mathcal L_M\).

More precisely the commuting idempotent and its complement in [C1988 (2)](Yin_C_A1988_v1.md#the-dichotomy) for \(X\) then come from the first factor, as \(E_T\otimes1\) and \((1-E_T)\otimes1\).
Here \(E_T\) is the corresponding idempotent for \(T\).
The statement also holds with the respective logarithmic rings of a larger tracial algebra under a trace-preserving normal unital embedding, using the same elements.

Consequently for any \(m\ge1\) and any unitary \(V\) on a further independent factor, put
\[
                   Z=T^m\otimes T^{-m}\otimes V .
\]
Then
\[
       \boxed{\quad \tau\log^+|R_z(Z)|=\infty
                                \quad(z\in\mathbb C^\times).\quad}  \tag{2}
\]
For **every** representation \(Z=A^{-1}B\) or \(Z=B A^{-1}\) with \(A,B\in\mathcal L\cap U^\times\), all the matrices \(aA+bB\) for \((a,b)\in\mathbb C^2\setminus\{0\}\) are affiliated units and
\[
                        \tau\log|aA+bB|=-\infty .                    \tag{3}
\]
This includes both endpoints without any condition on a common row or column.

In particular take ordinary left fractions \(P,Q\) with \(P Q=\gamma^{-1} Q P\), \(\gamma>1\), on a torsion-free group as in [C1960](Yin_C_A1960_v1.md#statement).
On the four direct factors of (6) there, (2) holds for the constructed \(X\), using \(m=1,V=1\).
When \(P Q\) too is an ordinary left fraction the same is true on its six direct factors, both for the constructed \(X\) and for \(X^{-1}q\) on the lift of C1990.
Thus with \(X=\alpha(u)^{-1}u\), (3) holds on each construction for \(A=\alpha(u), B=u\), and on the six-factor lift for \(A=u,B=\alpha(u)q\).
The existence of the initial fractions over a torsion-free group remains open here.
The argument does not rule out the logarithmic resolvent in C1990 for general periodic inputs.

## Argument

### Passing to an invariant range

We use [the logarithmic ring and its units](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), [Brown probability and invariant corners](../audits/literature/HS07/Yin_U002.md#hs07-u002), and [similarity invariance in C1504 (1)](Yin_C_A1504_v1.md#statement).
In particular, an affiliated unit \(Y\in\mathcal L\) similar by any affiliated unit to \(cY\) has Brown probability \(\delta_0\).
Indeed the probability is invariant under multiplication by \(c\), so disjoint successive dilates of the annulus \(1\le |z|<c\) each have mass zero.
Thus \(1-Y\in\mathcal L^\times\), and \(Y^{-1}\notin\mathcal L\) since the logarithmic integral for \(Y\) is \(-\infty\).
The same reasoning applies to a scaling by \(c^{-1}\) using the inverse conjugator.

For affiliated operators \(A,B\) on independent factors, both nonzero, we will use
\[
                A\otimes B\in\mathcal L
                \quad\Longleftrightarrow\quad A,B\in\mathcal L       \tag{4}
\]
in their own factors.
The singular law of the tensor is the law of the product of independent moduli by polar decomposition and spectral calculus.
The forward implication follows by cutting one of the two moduli below by a strictly positive constant on a set of positive probability.
The reverse implication follows from subadditivity of the positive logarithm on products of nonnegative numbers.

The similarity for \(X\) uses \(S\otimes1\), so [C1988](Yin_C_A1988_v1.md#the-dichotomy) proves the assertion on affiliated units and the equivalence of the resolvent parameters.
Assume (1) and write \(E\) for the idempotent there, with \(p=\operatorname{lp} E\) the orthogonal projection onto its range.
Put \(p'=\operatorname{lp}(1-E)\).
We have
\[
       \tau(p)+\tau(p')=1,\qquad
       Xp\in\mathcal L,\qquad X^{-1}p'\in\mathcal L .
\]
The ranges are invariant for \(X,X^{-1}\), as well as for \(T^{\pm1}\otimes1,S^{\pm1}\otimes1\), since all these operators commute up to nonzero scalars with \(X\) and therefore commute with \(E\).
Invariance here is \((1-p)Dp=0\) in the affiliated algebra for the operator \(D\) in question.
The projections \(p,p'\) need not be orthogonal to each other.

We claim that
\[
    Q_k=\mathbf1_{[0,1]}(|X^k|)\ \longrightarrow\ p
          \quad\text{in trace Hilbert space}.                       \tag{5}
\]
In fact \(\tau(Q_k)\to\tau(p)\) by the two tail limits of C1988 (2).
Also \(X^k p\to0\) in measure by the restricted power convergence in [its proof](Yin_C_A1988_v1.md#algebraic-splitting-and-limits).
Left multiplication by \((1-Q_k)|X^k|^{-1}\) times the adjoint polar unitary of \(X^k\) is contractive and sends \(X^k p\) to \((1-Q_k)p\).
Thus the latter tends to zero in measure, hence in trace Hilbert space by boundedness.
Expanding the square proves (5).
Replacing \(X\) by its inverse gives the corresponding limit \(p'\) by C1988.

### Slices at a fixed positive mass

Put \(A=(\mathrm{id}\otimes\tau)p\), \(A_k=(\mathrm{id}\otimes\tau)Q_k\), positive contractions in \(M\).
The slice is the trace-preserving conditional expectation onto the first factor, hence a contraction in trace Hilbert space.
In particular \(A_k\to A\) in that space.
For any \(s\in(0,1)\) with no atom of \(A\) there, write
\[
               e_s=\mathbf1_{(s,1]}(A),\qquad
               e_{k,s}=\mathbf1_{(s,1]}(A_k).
\]
Then \(e_{k,s}\to e_s\) in trace Hilbert space.
Indeed the convergence for polynomials follows by telescoping and boundedness, hence also for continuous functions by uniform approximation.
Use continuous upper and lower bounds for the indicator differing only near the continuity point, with arbitrarily small trace difference at the limit.

For each such \(s\) we prove
\[
 \begin{split}
         &T e_s\in\mathcal L_M,\\
         &(1-e_s)D e_s=0\qquad(D=T,T^{-1},S,S^{-1}).                \tag{6}
 \end{split}
\]
The key is the nested family of second-coordinate sections of \(Q_k\).
Indeed
\[
 Q_k=\mathbf1_{\{\log |T^k|\otimes1+1\otimes\log |W^k|\le0\}} .
\]
In the joint spectral representation a first-coordinate value \(v\) gives the second-coordinate projection
\(f(v)=\mathbf1_{(-\infty,-v]}(\log |W^k|)\), and \(A_k\) has value \(\tau(f(v))\).
For \(0<s'<s<1\) take the intersection of all these \(f(v)\) of trace greater than \(s\) and remove the join of all those of trace at most \(s'\).
Use the identity for an empty intersection, zero for an empty join.
Since the projections are totally ordered, the first projection has trace at least \(s\), the second at most \(s'\), and the second is under the first.
This uses normality on increasing families and on decreasing families of projections.
The difference \(f_k\in N\) therefore satisfies
\[
 \tau(f_k)\ge s-s',\qquad
       e_{k,s}\otimes f_k\le Q_k,\qquad
                (1-e_{k,s'})\otimes f_k\le1-Q_k .                   \tag{7}
\]
These spectral inclusions also follow by integrating the squared norm of the unwanted component at each \(v\).

Take \(s'\) also a continuity point.
Then (5) and (7) give
\[
           (1-p)(e_s\otimes f_k)\to0,\qquad
                   p((1-e_{s'})\otimes f_k)\to0
                       \quad\text{in trace Hilbert space}.
\]
Each of these products is bounded.
Multiplying with the fixed affiliated \(D\otimes1\) preserves the vanishing in measure, by spectral truncation as in [C1504](Yin_C_A1504_v1.md#argument).
The remaining term uses \((1-p)(D\otimes1)p=0\).
Thus
\[
         ((1-e_{s'})D e_s)\otimes f_k\longrightarrow0
                          \quad\text{in measure}.
\]
Since \(\tau(f_k)\ge s-s'\), the fixed first factor vanishes, by the product law.
Take \(s'\uparrow s\) through continuity points.
The limiting complementary projection is \(1-e_s\), since \(A\) has no atom at \(s\).
This gives invariance in (6).

To see integrability, put
\[
     Z=(\tau\otimes\mathrm{id})
                \big((e_s\otimes1)(1-p)(e_s\otimes1)\big)\in N .
\]
This is positive and \(\tau(Z f_k)=\|(1-p)(e_s\otimes f_k)\|_2^2\to0\).
Hence \(f=\mathbf1_{\{0\}}(Z)\) has trace at least \(s-s'\).
Indeed for each \(d>0\) the trace on \(\mathbf1_{[d,\infty)}(Z)\) paired with \(f_k\) is at most \(\tau(Z f_k)/d\), so the trace of the complementary spectral projection is at least \(s-s'\) in the limit.
Let \(d\downarrow0\).
Now \(\tau(Z f)=0\) gives \(e_s\otimes f\le p\).
Consequently
\[
              (T e_s)\otimes(W f)=X p(e_s\otimes f)\in\mathcal L .
\]
The second factor is nonzero and (4) proves (6) when \(e_s\ne0\).
For \(e_s=0\) the assertion is immediate.

### The projection is in the first factor

Apply the same argument to the inverse with \(A'=(\mathrm{id}\otimes\tau)p'\), writing \(e'_t=\mathbf1_{(t,1]}(A')\) for continuity points \(t\in(0,1)\).
Then \(T^{-1}e'_t\in\mathcal L_M\) and the submodule \(e'_t U_M\) is invariant under the same four operators.
If \(b=e_s\wedge e'_t\ne0\), its range is invariant under them and
\[
          T b,\ T^{-1}b\ \in\mathcal L_M .
\]
Thus on \(b\) they are inverse units in the corner logarithmic ring.
Conjugation by the restriction of \(S\) scales the first by \(c\), since both it and its inverse preserve the intersection.
This contradicts the Brown probability calculation above.
Hence the two projections have zero meet, which gives \(\tau(e_s)+\tau(e'_t)\le1\) by the dimension of their join.
Taking both thresholds down to zero yields
\[
     \tau(\operatorname{supp} A)+\tau(\operatorname{supp} A')\le1
                  =\tau(A)+\tau(A').
\]
Both supports therefore equal their positive contractions by faithfulness.
The orthogonal projection in trace Hilbert space onto the first factor takes \(p\) to \(A\otimes1\), now of the same squared norm.
Thus \(p=A\otimes1\), and similarly \(p'=A'\otimes1\).

If \(p=1\), (4) applied to \(X\) gives condition 1 in the statement.
If \(p'=1\), it gives condition 2.
In the remaining case use \(Xp\in\mathcal L\) and \(X^{-1}p'\in\mathcal L\) in (4) to get \(W,W^{-1}\in\mathcal L_N\).
We next show in this case that the resolvent descends as well.

### Multiplication by a commuting unit of the logarithmic ring

In a finite tracial algebra let \(Y,C\) be affiliated units with \(CYC^{-1}=cY\), \(c>1\).
Let \(J\in\mathcal L^\times\) commute with both \(Y\) and \(C\).
Then
\[
            R_1(Y)\in\mathcal L
              \quad\Longleftrightarrow\quad R_1(YJ)\in\mathcal L,    \tag{8}
\]
and the idempotents of C1988 agree when defined.

For the forward implication put \(R=R_1(Y)\) and use the range projection \(e\) of the idempotent for \(Y\).
By C1988, \(Y,C,J\) and their inverses preserve this range, as does \(R\).
Use upper triangular blocks with respect to \(e,1-e\).
All uses of a diagonal block below are restricted to a nonzero corner.
Restriction to the first corner and passage to the quotient in the second are multiplicative, with inverses given by the corresponding inverse blocks.
For \(R\) this also uses \(R^{-1}=1-Y\).
The Brown probabilities of the diagonal blocks \(R_1,R_2\) here, with subscripts denoting **blocks**, are respectively \(\delta_1,\delta_0\).
Indeed the first assertion is the [choice of the invariant range in C1988](Yin_C_A1988_v1.md#algebraic-splitting-and-limits), and the second follows by subtracting its weighted contribution from the Brown probability of \(R\) using the invariant corner formula.
It follows that \(R_1\) and \(1-R_2\) are units of their corner logarithmic rings.
Hence \(Y_1\) and \(Y_2^{-1}\) belong to those rings by \(Y_1=1-R_1^{-1}\), \(Y_2^{-1}=-R_2(1-R_2)^{-1}\).

Consider
\[
             K=(1-YJ)R=R+J(1-R)\in\mathcal L .
\]
Its diagonal blocks are
\[
      (1-Y_1 J_1)R_1,\qquad
                J_2(1-J_2^{-1}Y_2^{-1})(1-R_2).
\]
In each case the factor involving the difference from one is a unit of the logarithmic ring.
Indeed the subtracted elements have integrable positive logarithm and are similar to their multiples by \(c,c^{-1}\), respectively, by the corresponding blocks of \(C\).
Use the Brown calculation at the start of the proof.
Thus both blocks of \(K\) are units of their logarithmic rings, and the triangular inverse formula gives \(K^{-1}\in\mathcal L\), including the off-diagonal entry.
This proves \(R_1(YJ)=R K^{-1}\in\mathcal L\), now with subscript one denoting the parameter.
Apply the same implication with \(YJ,J^{-1}\) for the converse.

For agreement of the idempotents, the original one commutes with \(YJ\) and therefore with its resolvent and its new idempotent, by the limit of [C1988 (2)](Yin_C_A1988_v1.md#the-dichotomy).
On its original range \(YJ\) has integrable positive logarithm and Brown probability \(\delta_0\) by the scaling.
On the original complementary idempotent range the same holds for \((YJ)^{-1}\), since \(Y^{-1}\) there has integrable positive logarithm and \(J^{-1}\) preserves that range.
On the first range the resolvent of \(YJ\) has Brown probability \(\delta_1\), and on the second \(\delta_0\), by the Brown formula for the reciprocal and the identity \(R_1(YJ)=1-R_1((YJ)^{-1})\).
For example for \(B\) of Brown probability \(\delta_0\) subtract the full logarithm of \(1-B\) from that of \(1-\xi(1-B)\) to compute the potential of \(R_1(B)\) at \(\xi\).
Any nonzero intersection with the opposite new idempotent range would give a restriction whose Brown probability must be supported at both different singletons by the invariant corner formula.
The commutation of the two idempotents now gives equality.

Take \(Y=T\otimes1\), \(C=S\otimes1\) and \(J=1\otimes W\) in (8) when \(W\in\mathcal L_N^\times\).
This proves necessity and sufficiency in the remaining case, with agreement of the idempotents.
In conditions 1 and 2, (4) and the initial Brown calculation applied to \(X\) or \(X^{-1}\) give (1) directly, using \(R_1(X)=1-R_1(X^{-1})\) in condition 2.
The idempotent is respectively \(1\) or \(0\) by the same Brown calculation for the resolvent, for both \(X\) and \(T\).
Under trace-preserving normal unital embeddings spectral calculus and convergence in measure of these elements are preserved, so all membership tests and these limits agree.

### The independent copies in the two period constructions

The unit \(T^m\) is scaled by \(c^m\) under \(S\).
In (2) use this unit on the first factor and \(T^{-m}\otimes V\) on the rest.
Each of the three conditions would put both \(T^m\) and \(T^{-m}\) in the logarithmic ring by (4), impossible by the first Brown calculation.
This proves (2).
It also shows that neither \(Z\) nor \(Z^{-1}\) belongs to that ring.
For instance \(Z\in\mathcal L\) would give both powers by (4).

Every pencil in (3) is an affiliated unit by C1988 for \(Z\) and the given fraction.
If the logarithm were finite at a pair with \(ab\ne0\), the inverse of \(A-zB\) with \(z=-b/a\) would be in the logarithmic ring.
Multiplying by \(A\) on the right in the left fraction case or on the left in the right fraction case would give \(R_z(Z)\in\mathcal L\), contradicting (2).
At either endpoint finiteness would put \(Z\) or \(Z^{-1}\) in the same ring.

In the four-factor construction take \(T=P\otimes Q\), and in the six-factor construction take \(T=P\otimes Q\otimes(PQ)^{-1}\).
In both cases the operator of C1960 is \(T\otimes T^{-1}\) and conjugation by \(Q\) in the first slot scales \(T\) by \(\gamma\).
In the six-factor construction the commuting permutations satisfy \(R^3=\alpha\) with \(R=\alpha\beta\).
Thus both \(R^2\alpha R^{-5}\) and \(\alpha R^{-3}\) are the identity and the lift of [C1990](Yin_C_A1990_v1.md#lifting-the-periods) is a direct product with \(\mathbb Z^2\).
Use \(T^{-1}\) scaled by the inverse conjugator and \(V=q\) to obtain the last claimed case of (2)–(3).

## Current assessment

[Selected decision](#decision-reviewed-independent-resolvents)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:30 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification of all tensor resolvents when the first factor is scaled, the idempotent and embeddings, exclusion on opposite independent powers, all pencil directions and the period constructions. |
| argument | [Argument](#argument) | Full proof of (1)–(8), including the projections of singular powers, nested sections, invariant cuts, commuting logarithmic units and the two direct powers. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Resolvents at all parameters, invariant idempotents and restrictions, power convergence on each part and in the whole algebra, and commutation. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown probability under arbitrary affiliated similarity and continuity of multiplication in measure. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | The four-factor and six-factor constructions of the ordinary fractions and the commutation scalar. |
| dependency | [C1990](Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The two actions in the lift and the hypothesis for six invariant summands. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, units and multiplication of determinants. |
| dependency | [HS07 corners](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness, and decompositions at invariant corners. |

### Decision reviewed-independent-resolvents

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:35 |
| status | proved |
| reason | I accept the proof, in particular the invariance of the cuts and the passage to a fixed nonzero projection on the second factor. The opposite powers have no logarithmic resolvent. For the six-factor lift this rules out the hypothesis of C1990, with no exclusion for arbitrary periodic inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Classification of all tensor resolvents when the first factor is scaled, the idempotent and embeddings, exclusion on opposite independent powers, all pencil directions and the period constructions. |
| argument | [Argument](#argument) | Full proof of (1)–(8), including the projections of singular powers, nested sections, invariant cuts, commuting logarithmic units and the two direct powers. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Resolvents at all parameters, invariant idempotents and restrictions, power convergence on each part and in the whole algebra, and commutation. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown probability under arbitrary affiliated similarity and continuity of multiplication in measure. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | The four-factor and six-factor constructions of the ordinary fractions and the commutation scalar. |
| dependency | [C1990](Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The two actions in the lift and the hypothesis for six invariant summands. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, units and multiplication of determinants. |
| dependency | [HS07 corners](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness, and decompositions at invariant corners. |
| review | [R1970](../audits/reviews/Yin_R_A1970_v1.md#finding) | Independent check of (1)–(8), all factors, the corner and quotient calculations, the two types of pencils and all direct source uses. |
