---
author: Yin
---

# All rational scalars from integer sums of translates of one positive operator

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
A strategic delegate proposed varying one free letter at a time in the gap construction, separating the adjoint by noncommutation and cancelling differences with a free group Laplacian.
Here I give the construction and quantify the number of terms.
In particular, one can test failure by a linear operation on a single bounded element of the rational closure.
The element itself may have a continuous density on one interval.

## Statement

Use left convolution, regular probability trace \(\tau\), and the convention that \(D_{\mathbb Q}\) allows all actual inverses in the affiliated algebra and \(R_{\mathbb Q}\) also allows relative inverses.
Take either row of this table.

| Assertion | Group \(G\) allowed | Closure \(\mathcal A(G)\) |
| --- | --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | The universal finitely presented torsion-free group of [C1093](Yin_C_A1093_v1.md#statement) | \(R_{\mathbb Q}\) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | All finitely generated torsion-free groups | \(D_{\mathbb Q}\) |

Put
\[
  M_Y=\left\{\sum_{\ell=1}^m e_\ell g_\ell Y h_\ell:
     m\ge0,\quad e_\ell=\pm1,\quad g_\ell,h_\ell\in G\right\},
       \qquad B_Y=M_Y+\mathbb ZG .
\]
Under failure of the assertion there exist an allowed \(G\) and a single scalar \(Y\in\mathcal A(G)\) with
\[
          \tfrac14\le Y\le\tfrac34,\qquad
          \tau(Y)=\tfrac12,\qquad
          \boxed{\quad \mathbb Q1\subset M_Y .\quad}                    \tag{1}
\]
The law of \(Y\) has a continuous density positive on the interior of a single compact support interval.
For \(\epsilon=10^{-10}\), put
\[
      m_j=2^{\lfloor(1+\epsilon)j\rfloor},\qquad q_j=m_j!,
                                  \qquad j=0,1,\ldots .
\]
One obtains \(q_j^{-1}1\) using \(O(2^j)\) signed terms with both words of length \(O(1+j)\) in a fixed marking.
The signed sum can even be chosen to vanish upon substituting \(1\) for \(Y\).

In fact the construction of \(Y\) and the signed sums works with \(q_j^{-1}\) replaced by any one sequence of rationals \(r_j\in[-1,1]\) as in [C2312 (1)](Yin_C_A2312_v1.md#statement), computable in the first row.
Here the inclusion in (1) is replaced by \(\sum_j\mathbb Zr_j1\subset M_Y\).
An unconditional version works in \(D_{\mathbb Q}\) of a finitely generated group with torsion.

### Two sufficient tests

Either of the following conclusions for all \(G,Y\) in the row with the indicated order, trace and density conditions suffices to prove its assertion.

* For some prime \(p\) there is an additive map \(B_Y\to\mathbb F_p\) nonzero on \(1\).
* For some finite constant \(C_Y\), whenever \(q^{-1}1\in M_Y\) is obtained with \(m\) signed terms and \(q\) is a positive integer,
  \[
                          \log q\le C_Y m .                             \tag{2}
  \]

The first condition holds whenever \(Y\) is a finite sum of abelian fractions of [C2333 (2)](Yin_C_A2333_v1.md#subgroups-and-integral-coefficients) with arbitrary complex weights.
The second holds for every \(Y\in R_{\mathbb Q}(G)\) if all integral matrices over \(G\) have nonnegative logarithmic determinant with zero omitted.
More precisely, any representation as in (2) with \(m\ge1\) produces an integral matrix \(A\) with at most \(K_Ym\) rows and columns, total absolute coefficient sum at most \(K_Ym\), and
\[
   \mathrm t\mathbf1_{(0,1/q]}(|A|)\ge1,\qquad
   \mathcal P(A)\le K_Ym-\log q,                                      \tag{3}
\]
where \(\mathrm t\) is the summed trace and \(\mathcal P\) uses the singular values with zero omitted.
For \(Y\in D_{\mathbb Q}(G)\) one may take \(A\) square and injective.
No general proof of either sufficient condition or of failure is asserted.

## Argument

### Reading one variable letter

Use [C1093](Yin_C_A1093_v1.md#a-half-projection-and-two-ways-of-combining-matrices) for the first row and [C491](Yin_C_A0491_v1.md#statement) for the second to get a half projection in the indicated closure under failure.
The universal equivalence with complete deletion is [C2090 (1)](Yin_C_A2090_v1.md#statement).
For the unconditional variant start with the average in the group of order two.
For the factorials the logarithmic size bound in C2312 follows from
\[
 \log_2(3+q_j)=O\big((1+j)2^{(1+\epsilon)j}\big)
             =O(2^{(1+2\epsilon)j}),\qquad
        1+2\epsilon<1/(1-10^{-9}).
\]
Apply [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) with the sequence in question and a free group on \(S,f\) acting by a shift and by flipping bit zero.
This gives a finitely generated group \(P\), the universal group in the first row, and independent commuting fair projections \(b_i\) for \(i\in\mathbb Z\) with \(S^{-1}b_i S=b_{i+1}\) and \(f\) interchanging the outcomes of \(b_0\) only.
In \(\mathcal A(P)\) we have
\[
       E_j=(1-b_1)\cdots(1-b_j)b_{j+1},\qquad
       X=\sum_{j\ge0} r_j E_j,\qquad \sum_{j\ge0} E_j=1 .              \tag{4}
\]

Take a direct product with
\[
   J=\langle x\rangle *(\langle d\rangle\times F),\qquad
   F=F(a_1,c_1,a_2,c_2,w_1,w_2),
\]
using infinite cyclic factors and the indicated free group.
Put \(u_j=d^jxd^{-j}\) for all integers \(j\).
These letters and the basis of \(F\) freely generate together.
Indeed, moving every \(F\) word past the adjacent powers of \(d\) between two \(x\) blocks leaves a nonidentity syllable in the second factor unless the indices agree and the intervening \(F\) word is trivial.
Then the \(x\) blocks were already combined in a reduced word.

We have
\[
              V=\sum_{j\ge0} E_j u_j\in\mathcal A(P\times J).
\]
To see this use [the first returns of C2309 v2](Yin_C_A2309_v2.md#reading-a-list-from-first-returns) on the full bit track.
For \(a=1,d\) put \(W_a=b_0(1-Sa(1-b_0))^{-1}Sa b_0\).
The inverse is an actual unit calculation.
Finite sums up to the next one give preimages on an exhaustion of full trace, hence full range support and injectivity.
On \(b_0 E_j\) the return is \((Sa)^{j+1}\), with pairwise disjoint output events since the previous one is then at distance \(j+1\).
Thus \(W_1^*W_d d^{-1}=\sum b_0 E_j d^j\).
Adding its conjugate by \(f\) gives \(\sum E_jd^j\), a unitary which conjugates \(x\) to \(V\).

### A bounded inverse and a continuous density

In \(\mathbb ZF\) put
\[
  D_{lm}=(a_l c_l-c_l a_l)(w_m-1),\qquad
  A_0=\sum_{l,m=1}^2D_{lm}^*D_{lm}.
\]
We have \(A_0\ge(4-2\sqrt3)^2 I\).
In fact for two free letters \(v_1,v_2\) the sum of \((v_i-1)^*(v_i-1)\) is four minus the adjacency operator on copies of the four-regular tree.
On edges oriented away from a root, bound twice the absolute product by \(3^{-1/2}\) times the squared parent value plus \(\sqrt3\) times the squared child value.
The total weight at the root is \(4/\sqrt3\), elsewhere \(2\sqrt3\).
Apply this first to \((c_l a_l)^{-1}a_l c_l\), which freely generate by the two disjoint free factors, then to \(w_1,w_2\).
Consequently \(\|A_0^{-1}\|<4\).

Set
\[
      T=X V A_0^{-1}+A_0^{-1}V^*X,\qquad
      Y=\tfrac12+\tfrac1{128}\left(T+
                     4\sum_{\nu=1}^3(z_\nu+z_\nu^{-1})\right) .       \tag{5}
\]
Here the \(z_\nu\) generate a further direct factor \(\mathbb Z^3\).
We have \(\|T\|<8\) and \(\tau(T)=0\), since \(u_j\notin F\) and \(A_0^{-1}\) is supported on \(F\).
This gives the order and trace bounds.
The three summands in the noise have the independent arcsine laws on \([-8,8]\) and are independent of \(T\) in the product trace.
Each density belongs to \(L^{3/2}\).
Two convolve into \(L^3\) by Young's inequality and the third gives a continuous density by Hölder and continuity of translation in \(L^{3/2}\).
It is positive throughout \((-24,24)\) by integrating on interior boxes.
The convolution with the law of \(T\) has support the union of the corresponding translated closed intervals.
Their interiors overlap since \(\|T\|<8\), and every interior point of the union receives positive density by the support property.
Rescaling proves the assertion.

### Changing just one address

On the subgroup \(P\times\langle F,u_k:k\in\mathbb Z\rangle\) of \(P\times J\) take the six automorphisms
\[
              u_0\longmapsto u_0 v,\qquad v\text{ a basis letter of }F ,
\]
fixing \(P,F\) and all the other \(u_k\).
Adjoin one HNN stable letter for each such automorphism, keeping \(\mathbb Z^3\) as a direct factor.
By HNN normal form the old group embeds and every finite-order element is conjugate into the old group, by cyclic reduction.
In particular the enlarged group is torsion-free in both conditional constructions.
There are only finitely many new generators.
In the first row the associated subgroup generators and their images are recursively listed in the old marking.
Thus the resulting group is recursively presented and embeds into the universal group by [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
Subgroup inclusions preserve the affiliated operations and the trace by the right coset decomposition, as in [C1093](Yin_C_A1093_v1.md#producing-the-half-projection).

Products of stable letters and their inverses implement \(u_0\mapsto u_0 v\) for any \(v\in F\).
Conjugating the implementing word by \(d^j\) targets \(u_j\) instead.
No prescription on the image of \(d\) under a stable letter is needed.
The words for each fixed \(v\) have length \(O(1+j)\).
The series used in the computation are bounded strong sums on orthogonal events, so the conjugations give the indicated actions on their sums.

### Separating the adjoint by integer operations

Fix \(j\ge0\), let \(H_j=u_j F u_j^{-1}\), and put \(Z=r_j E_j u_j A_0^{-1}\).
For \(g\in H_j\) write \(L_g B=gB\), \(S_g B=Bg^{-1}\).
These are commuting left and right actions.
In \(128Y\) the only changing summands for the preceding conjugation with \(g=u_j v u_j^{-1}\) are \(Z,Z^*\).
Subtracting gives
\[
            R_g=(L_g-1)Z+(S_g-1)Z^*\in M_Y .
\]
Each such representation vanishes on substituting \(1\) for \(Y\).
This property persists under integer sums and both group actions.
In the following computation one may therefore take every congruence modulo the subgroup of \(M_Y\) so obtained.
For \(g,h\in H_j\) one has
\[
          R_{gh}-R_g-S_g R_h=(L_g-S_g)(L_h-1)Z .
\]
Fix \(W=(L_h-1)Z\).
It follows that \(aW\equiv W a^{-1}\) for all \(a\in H_j\), and hence
\[
           ac W\equiv aWc^{-1}\equiv Wa^{-1}c^{-1}\equiv caW .
\]
Use \(a,c,h\) conjugate by \(u_j\) to \(a_l,c_l,w_m\), respectively.
This proves
\[
                  r_j E_j u_j D_{lm} A_0^{-1}\in M_Y .
\]
Multiply on the left by \(D_{lm}^* u_j^{-1}\) and sum over \(l,m\) to get \(r_j E_j\).
This costs only a bounded number of signed terms of length \(O(1+j)\).
Conjugating by all subsets of the flips \(S^{-i}fS^i\), \(1\le i\le j+1\), and summing gives \(r_j1\) because the corresponding events partition the identity.
Use the flips in increasing index order so that the intervening powers of \(S\) telescope in word length.
This gives the stated costs, preserved by any fixed embedding.
For the factorials every positive integer divides some \(q_j\), proving (1).

### Additive and determinant obstructions

A map as in the first test exists precisely when \(p^{-1}1\notin B_Y\), by taking a linear form on \(B_Y/pB_Y\) nonzero on the class of \(1\).
This is impossible for every prime under (1).
For a finite sum of abelian fractions let \(D\) be generated additively by their weights and \(1\).
Both translations preserve the format by conjugating the directions.
Thus [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) puts the coefficient of every scalar in \(B_Y\) in \(D\).
The group \(D\cap\mathbb Q\) is finitely generated as a subgroup of a finitely generated abelian group, so all but finitely many primes work.

For (3) take a fixed integral system describing the graph of \(Y\) on affiliated columns, with a distinguished output variable, as in [C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system).
Take \(m\) copies on inputs \(h_\ell x\) for the common input \(x\), with outputs \(y_\ell\), and append the single row \(\sum_\ell e_\ell g_\ell y_\ell\).
This is an integral matrix \(A\) of the stated size and coefficient cost.
Before appending the last row, the system is a graph description of \(q^{-1}1\) with that row as the output.
Explicitly the kernel of the system of the first rows projects onto the whole input, and on it the last row acts by \(q^{-1}\) times the input.
Consequently this kernel has trace dimension \(\nu(A)+1\), where \(\nu\) is nullity, and the norm of \(A\) on it is at most \(q^{-1}\).
This gives the first inequality of (3) by spectral comparison.
Since \(\log_+ t\le t\), the total positive logarithm is at most the trace norm, bounded by the coefficient cost by summing single entries.
This proves (3).

If the expression uses only actual inverses, take one equation per auxiliary variable with invertible auxiliary block in the affiliated algebra.
For a group-ring coefficient the output equation has unit pivot after allowing rational coefficients.
Sums and products introduce only successive outputs, and inverting a unit interchanges its input and output in the graph equations.
For this interchange the new auxiliary block is invertible by solving first for the old input from the prescribed old output, then for all the old auxiliary variables.
Clearing denominators preserves invertibility.
Now the final matrix is square and has zero kernel since \(q^{-1}\ne0\).

Finally \(\log q_j\ge (m_j/2)\log(m_j/2)\) for \(j\ge1\), so \(\log q_j/2^j\to\infty\), contradicting (2) under failure.
This deduction does not require the matrix \(A\) to have finite negative logarithm.

## Current assessment

[Selected decision](#decision-reviewed-integer-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:47 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conditional rows, the torsion example, arbitrary sequences, signed costs, density, the two sufficient tests and (3). |
| argument | [Argument](#argument) | Whole proof including the tagged return, positive inverse, HNN actions, separation, covering by flips and the matrix cost. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | The universal half projection under failure, the graph system, spectral comparison and subgroup inclusions. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection in the rational division closure in the second row. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the two universal assertions in the second row. |
| dependency | [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Prescribed values on a full partition with bit actions in either closure. |
| dependency | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | First return calculation for an independent group label. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Embedding countable recursively presented torsion-free groups into the first row group. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral coefficient descent for abelian fractions. |

### Decision reviewed-integer-translates

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:52 |
| status | proved |
| reason | The tags can be changed separately by the specified conjugations. The second difference eliminates the adjoint, and summing the four squares cancels the inverse without rational coefficients. R2338 checks these calculations, the cost, the law and the two sufficient conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both conditional rows, the torsion example, arbitrary sequences, signed costs, density, the two sufficient tests and (3). |
| argument | [Argument](#argument) | Whole proof including the tagged return, positive inverse, HNN actions, separation, covering by flips and the matrix cost. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | The universal half projection under failure, the graph system, spectral comparison and subgroup inclusions. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Half projection in the rational division closure in the second row. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the two universal assertions in the second row. |
| dependency | [C2312](Yin_C_A2312_v1.md#decision-reviewed-full-partition) | Prescribed values on a full partition with bit actions in either closure. |
| dependency | [C2309 v2](Yin_C_A2309_v2.md#decision-reviewed-return-corners) | First return calculation for an independent group label. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Embedding countable recursively presented torsion-free groups into the first row group. |
| dependency | [C2333](Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Integral coefficient descent for abelian fractions. |
| review | [R2338](../audits/reviews/Yin_R_A2338_v1.md#finding) | Independent review of the fixed proposal and the applications of the seven inputs. |
