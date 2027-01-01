---
author: Yin
---

# Normalizing a scaled Gram identity over a normal subgroup

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route) on 1 January 2027 UTC, I tested what happens to the two word lengths of C2942 when many labels have finite orbit.
The intersection in that test can be taken after passing to a quotient.
Only the quotient needs the torsion restriction.
For the original group the key condition concerns the order of the coefficient at the identity of the quotient.
That coefficient need not have a bounded inverse.

## Statement

### Testing quotient labels

Let \(G\) be any discrete group with an action of the free group \(F=\mathbb F(a,b)\) by automorphisms, and let \(K\triangleleft G\) be invariant under all of \(F\).
Suppose \(\Gamma=G/K\) is torsion-free.
Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, and the [positive words \(W_n\) and point condition (1) of C2942](Yin_C_A2942_v1.md#large-sets-of-words).
Letters act entrywise with the rightmost one acting first.

**Definition.**
For a bounded matrix over the group von Neumann algebra of \(G\) the support in \(\Gamma\) is the set of cosets carrying at least one nonzero Fourier coefficient.
Write \(E_K\) for restriction to the identity coset, identified with an operator over \(K\).
Take a positive contraction \(P\) of size \(k\ge1\) whose support in \(\Gamma\) is finite.
For a subgroup \(H\le\Gamma\) containing that support set put
\[
       D=\bigcap_{n\ge0,\ w\in W_n} w^{-1}H,\qquad Y=E_K P .
\]
Thus \(D\) is carried into itself by the positive letters.
Assume the point condition on \(D\), for the induced action in \(\Gamma\).

Suppose
\[
                  (aP)^2\le C P,\qquad(bP)^2\le C P,\qquad C\ge1 .
\]
If some nonempty finite set \(I\) of positive words gives
\[
                           \sum_{u\in I}uY\ge\delta I_k
                                             \quad(\delta>0),          \tag{1}
\]
then
\[
                    \mathrm t\mathbf1_{[0,e^{-t}]}(P)=o(1/t).          \tag{2}
\]

### An obstruction without the gap in (1)

Take a bounded injective matrix \(A\) of size \(k\) over the group von Neumann algebra of \(G\).
Write \(X=AA^*\) and assume its support in \(\Gamma\) is finite.
Take \(H\) and \(D\) as above for this support, retaining the point condition on \(D\).
In this part set \(Y=E_K X\).
Assume a finite nonempty positive word list \(I\) including the empty word gives
\[
     Z=\sum_{u\in I}uY,\qquad
          c^{-1}Z\le w Z\le c Z\quad(w\in W_n,\ n\ge0)                \tag{3}
\]
with a common finite constant \(c\ge1\).
Then
\[
             X=\lambda\,a^{-1}(A)b^{-1}(A)^*,\qquad|\lambda|>1        \tag{4}
\]
is impossible.
It suffices for (3) that \(Y\) have a finite orbit, in particular that \(X\) have finite support in \(G\) and each label in \(K\) occurring in \(X\) have finite orbit.
No assumption on determinant class in \(K\) is needed.

At \(K=G\) the quotient point test is empty, so any realization must fail (3) for every finite list with \(Y=X\).
At \(K=\{1\}\) the second assertion gives the test on the smaller subgroup of C2942 using only finite support of \(X\), even if \(A\) has infinite support.
These obstructions do not give a logarithmic lower bound in general.

## Argument

### Retaining a fixed list of initial words

For \(J\le\Gamma\), write \(E^J\) for the conditional expectation retaining the cosets in \(J\), thus restricting to the inverse image of \(J\) in \(G\).
It is a trace-preserving positive contraction by the [subgroup compression in C2075](Yin_C_A2075_v1.md#restricting-positive-matrices) and satisfies \(E^J E^L=E^{J\cap L}\).
In particular \(E^{\{1\}}=E_K\).

Adapt the [successive restrictions of C2771](Yin_C_A2771_v1.md#keeping-an-explicit-exponent).
For \(r=s_m\cdots s_1\) a word, with the first applied letter \(s_1\), put
\[
        J_r=H\cap s_m H\cap s_m s_{m-1}H\cap\cdots\cap rH,\qquad
                   T_r=E^{J_r}(rP).
\]
Here \(J_1=H,\ T_1=P\) for the empty word.
For \(r'=s_m\cdots s_2\), the coset support of \(rP\) lies in \(rH\), so \(T_r=E^{J_{r'}}(rP)\).
Compression gives
\[
              T_r^2\le E^{J_{r'}}((rP)^2)
                    \le C E^{J_{r'}}(r'P)=C T_{r'} .
\]
Indeed the difference in the first inequality on the subgroup space is the Gram of the component outside it.
The second inequality applies \(r'\) to the bound for \(s_1\).
Iterate by operator monotonicity of the square root to obtain
\[
                         T_r\le C P^{2^{-m}}.                         \tag{5}
\]
Every \(T_r\) is a positive contraction.

For a new letter \(s\) on the left we have \(J_{s r}=H\cap sJ_r\), so \(T_{s r}=E^H(s T_r)\).
Thus appending steps in the order of application can only remove cosets from the transported support.
Choose **one** positive word \(v\), possibly empty, minimizing the sum over \(u\in I\) of the numbers of occupied cosets of \(T_{v u}\).
This is a nonnegative integer and the lists are finite.
For every further positive word \(w\), no coset can now be lost in any term.
Consequently
\[
                    T_{w v u}=w T_{v u}\qquad(u\in I).
\]
Every occupied coset of \(T_{v u}\) therefore belongs to \(D\), since all continuations send it into \(H\).
With \(B=|I|^{-1}\sum_{u\in I}T_{v u}\), we have a positive contraction supported in \(D\) in the quotient, satisfying
\[
 \begin{split}
         E_K B&=|I|^{-1} v\left(\sum_{u\in I}uY\right)
                                            \ge (\delta/|I|) I_k,\\
           wB&\le C P^{\alpha 2^{-n}}\qquad(w\in W_n),\qquad
           \alpha=2^{-|v|-\max_{u\in I}|u|}.
 \end{split}                                                         \tag{6}
\]
The first formula uses that the identity coset always survives and \(K\) is invariant.
The second follows from (5) since \(P\) is a contraction.
This order of \(v,u,w\) retains the lower bound without requiring the letters to commute.

### Products supported on cosets

For each occupied coset \(x\) of \(B\) take a representative \(g\in G\).
The part \(B_x=g E_K(g^{-1} B)\) has operator norm at most one by compression.
It is independent of the representative by the coefficient formula.
The sum of these parts equals \(B\), by the finite support in \(\Gamma\) and faithfulness of the regular trace.
A product of bounded parts on cosets \(x,y\) is supported on \(xy\).
Indeed the representatives normalize the subgroup algebra.
Parts with different cosets are orthogonal for the trace inner product by their disjoint Fourier supports.

If (2) fails choose \(t\to\infty\) with \(t\,\mathrm t Q\) bounded below, \(Q=\mathbf1_{[0,e^{-t}]}(P)\).
Use the proof at [the common projection in C2942](Yin_C_A2942_v1.md#the-common-projection), now with the operator
\[
                        Z_w=I_k-(wB)(w E_K B)^{-1}
\]
for each word of length at most \(n=\lfloor\log_2(t/T)\rfloor\), for large fixed \(T\).
The inverse belongs to the matrix algebra over \(\mathcal N(K)\) and has norm at most \(L=|I|/\delta\).
Equation (6) gives
\[
                  \|Z_w^*Q-Q\|_2\le L\sqrt C e^{-\alpha T/2}
                                            \sqrt{\mathrm tQ}
                                   \le \sqrt{\mathrm tQ}/8 .
\]
The term of \(Z_w\) at the identity coset is zero.
All others are supported on \(w(x)\), for \(x\) in the finite set \(S\) of nonidentity cosets of \(B\), and have norm at most \(L\).
The case \(S=\varnothing\) would give \(Z_w=0\), already impossible.

Use [C2942 (3)](Yin_C_A2942_v1.md#large-sets-of-words) in the group \(\Gamma\) with this \(S\subseteq D\).
On its subsequence let \(Z,Z'\) be the averages of \(Z_w,Z_{w'}\), respectively.
For fixed \(x,y\in S\), the corresponding product of the two averages, with an adjoint on the second, is an average of \(|U_n|^2\) matrices on cosets \(w(x)u'(y)^{-1}\), each of norm at most \(L^2\).
Here \(w,u\) run independently over the chosen longer words and \(u'\) is shortened as in C2942.
Each matrix has norm \(\|\cdot\|_2\) at most \(\sqrt k L^2\).
Grouping by coset, taking the triangle inequality within each group and orthogonality across groups shows that the squared norm is at most
\[
                   k L^4\|X_xY_y^*\|_{2,\Gamma}^2
\]
with exactly the scalar group averages of C2942 (3), since their coefficients count the same products with the same weights.
Summing the finitely many norm bounds gives \(\|Z(Z')^*\|_2=o(2^{-n/2})\).
The two approximations to \(Q\) now imply
\[
       \mathrm tQ/2\le|\mathrm t(Q Z (Z')^*)|
                       \le\sqrt{\mathrm tQ}\,o(2^{-n/2}).
\]
This contradicts \(2^n\mathrm tQ\) bounded below and proves (2).

### An invariant positive form

Now assume (3) and (4).
The matrix \(X\) is positive injective since \(A,A^*\) are both injective by equality of the support traces of a square matrix.
Thus \(Y=E_K X\) is positive injective by compression to the subgroup and right translation, and \(Z\) is injective.

In the Hilbert space of matrices square integrable for the summed regular trace take the closed convex hull of all \(w Z\) with \(w\) positive, including the empty word.
This hull consists of bounded matrices in the subgroup algebra satisfying the bounds in (3).
Indeed these bounds hold on convex combinations and give uniform operator norm bounds.
Convergence in the Hilbert norm under a uniform operator bound gives strong convergence in the regular representation, first on the finitely supported vectors by right translation of the identity columns and then by density.
Thus the subgroup algebra and the two inequalities persist at the limit.

There is a unique element \(M\) of smallest Hilbert norm in this hull.
The parallelogram identity makes any minimizing sequence Cauchy and gives uniqueness.
Each letter acts isometrically and sends the hull into itself, hence fixes \(M\), so its inverse also fixes \(M\).
In particular \(M\) is an invariant bounded positive injective matrix over \(\mathcal N(K)\), and
\[
           Y\le Z\le c M,\qquad M\le c Z .                            \tag{7}
\]
Conversely comparability of \(Z\) with an invariant positive form suffices for (3), by applying the words to the two inequalities.

Let \(s\) be the number of occupied cosets of \(X\).
We have
\[
                               X\le sY .                             \tag{8}
\]
This is the positive form version of the [coset estimate of C2075](Yin_C_A2075_v1.md#restricting-positive-matrices), with only quotient support assumed finite.
Write an input vector as a finite sum of vectors \(\xi_y\) supported on the different cosets \(y\in\Gamma\).
For a pair \(y,z\),
\[
    |\langle X\xi_y,\xi_z\rangle|
       \le\langle Y\xi_y,\xi_y\rangle^{1/2}
              \langle Y\xi_z,\xi_z\rangle^{1/2}
\]
by positivity and the diagonal compressions.
The left side vanishes unless \(zy^{-1}\) is an occupied coset.
For each fixed \(zy^{-1}\) the sum of the upper bounds is at most \(\sum_y\langle Y\xi_y,\xi_y\rangle\) by Cauchy–Schwarz.
Summing and then using density proves (8).

### A bounded factor after normalization

By (7) and (8) the rule
\[
                         M^{1/2}\xi\longmapsto A^*\xi
\]
on the dense range of \(M^{1/2}\) is well defined and extends to a map of norm at most \(\sqrt{sc}\).
It commutes with the right translations, so is \(V^*\) for a bounded matrix over the group von Neumann algebra of \(G\).
Thus \(A=M^{1/2}V\), and \(V\) is injective.
Put \(P=VV^*/(sc)\).
It is a positive injective contraction with
\[
                    X=sc\,M^{1/2}P M^{1/2}.
\]
It has the same quotient support as \(X\).
Indeed \(M^{1/2}\) acts separately on each coset, and its restriction there is injective with dense range.
A block between two cosets therefore vanishes before this multiplication if and only if it vanishes afterwards.
For a group convolution the block from the identity coset to a given coset is zero exactly when that coset is unoccupied, by testing at the identity and then using right translations by \(K\).
Moreover
\[
         Z=sc\,M^{1/2}\left(\sum_{u\in I}u(E_K P)\right)M^{1/2},
\]
by invariance of \(M\) and bimodularity of the compression.
The bound \(M\le c Z\) on the dense range gives (1) for \(P\) with \(\delta=1/(sc^2)\).
A finite list with repetitions can either be averaged with its multiplicities in (6) or replaced by its distinct terms with a correspondingly smaller positive lower bound.

Substitute \(A=M^{1/2}V\) in (4) and cancel the two factors \(M^{1/2}\) by injectivity and dense range.
Writing \(W=V/\sqrt{sc}\) and \(q=|\lambda|\), we get
\[
                     P=WW^*=\lambda\, a^{-1}(W)b^{-1}(W)^* .
\]
Invariance ensures that the very same form occurs on both sides.
Multiplication with the adjoint in the two orders gives \(P^2\le q^2 a^{-1}(P)\) and \(P^2\le q^2 b^{-1}(P)\).
Applying the letters gives the required order inequalities, so (2) holds.

However the [two-product bound C1327 (4)–(5)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) gives, as in [C2771](Yin_C_A2771_v1.md#the-gram-equation),
\[
                  \liminf_{t\to\infty}
                         t\,\mathrm t\mathbf1_{[0,e^{-t}]}(P)
                                  \ge k\log q>0.
\]
Use the two factors \((\lambda/q)a^{-1}(W), b^{-1}(W)^*\) with product \(P/q\), compared with \(W,W^*\).
They are injective contractions, and the marginal singular laws all agree with that of \(P^{1/2}\) by polar decomposition and trace preservation.
Using threshold \(t/2\) for the two factors and multiplying the normalized trace by \(k\) gives the displayed inequality.
This contradicts (2).

If \(Y\) has finite orbit, the two letters act as permutations there and their inverses agree there with positive powers.
Take one positive word per member of the orbit, using the empty word for \(Y\).
Their sum of images is invariant, proving (3).
For a finite sum over \(K\) of labels of finite orbit, listing their finitely many possible images proves the orbit condition.
At \(K=G\) there is one coset and at \(K=\{1\}\) the numerical \(E_K X\) is positive definite and invariant, giving the two specializations.

## Current assessment

[Selected decision](#decision-reviewed-quotient-normalization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral test on a torsion-free quotient with a finite sum of translates, invariant comparison of the identity coset coefficient, finite orbit case and arbitrary bounded factors. |
| argument | [Argument](#argument) | Simultaneous restriction with a common word, counting products of cosets, invariant form in a closed convex hull, bounded change of factors and the two-product lower estimate. |
| dependency | [C2942](Yin_C_A2942_v1.md#decision-reviewed-two-lengths) | Point condition and scalar collision estimate (3) on two lengths, with the comparison on the common projection. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Successive restrictions, order comparison and the application of the two-product estimate. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Conditional expectation as compression, coset Gram estimates and bounded factorization. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Positive lower limit from matching singular laws and an exact scaled product, valid for arbitrary bounded injective contractions. |

### Decision reviewed-quotient-normalization

| Field | Value |
| --- | --- |
| date | 2027-01-01T19:11 |
| status | proved |
| reason | The common word preserves all identity coset coefficients and the mixed products obey the scalar collision count. The invariant form has dense range and cancels on both sides, so the normalized tail contradicts the lower limit for the two products under the stated assumptions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral test on a torsion-free quotient with a finite sum of translates, invariant comparison of the identity coset coefficient, finite orbit case and arbitrary bounded factors. |
| argument | [Argument](#argument) | Simultaneous restriction with a common word, counting products of cosets, invariant form in a closed convex hull, bounded change of factors and the two-product lower estimate. |
| dependency | [C2942](Yin_C_A2942_v1.md#decision-reviewed-two-lengths) | Point condition and scalar collision estimate (3) on two lengths, with the comparison on the common projection. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Successive restrictions, order comparison and the application of the two-product estimate. |
| dependency | [C2075](Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Conditional expectation as compression, coset Gram estimates and bounded factorization. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Positive lower limit from matching singular laws and an exact scaled product, valid for arbitrary bounded injective contractions. |
| review | [R2933](../audits/reviews/Yin_R_A2933_v1.md#finding) | Independent review of both assertions, including the two orders on words, the normalization without a bounded inverse and the summed trace. |
