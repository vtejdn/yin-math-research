---
author: Yin
---

# Trace norm distance of a cycle from finite paths as the exact logarithmic cost of filling it

I obtained this comparison for Yin on 29 December 2026 UTC on [S112](../strategies/Yin_S_A0112.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
A delegated researcher for Yin supplied the initial binary tree construction and the distinction between a gap on Hilbert space and trace class solvability.
The problem in [C1056](Yin_C_A1056_v1.md#two-closures) is whether one can approximate an ordinary finite-rank cycle by finitely supported cycles in trace norm.
After adjoining a free direct factor we can fill the original cycle exactly and measure the distance by the singular values of the filling.

## Statement

### Cost of filling a cycle

Present \(G\) by a finite nonempty marking \(S\) and a finite list of word relations \(r=1\).
On \(H=\ell^2(G)\) use right translations \(\rho_s\delta_x=\delta_{xs}\).
Call a tuple \(T\) of ordinary trace class operators on \(H\) a cycle if
\[
                       \sum_{s\in S}[\rho_s,T_s]=0 .
\]
Let \(Z_c\) be the space of cycles with finite matrix support on the group basis, and put
\[
                   \delta(T)=\inf_{T'\in Z_c}
                         \sum_{s\in S}\|T_s-T'_s\|_1 .
\]
Here \(\|\ \|_1\) uses ordinary operator trace, even for an infinite group.

Use the relation matrix \(J_G\) of [C841](Yin_C_A0841_v1.md#the-right-action-and-the-gauges).
In row notation \(KJ_G\) takes an operator \(K_r\) for each relator.
An occurrence \(r=u s v\) adds \(\rho_u K_r\rho_v\) to column \(s\) and \(r=u s^{-1}v\) adds \(-\rho_{u s^{-1}}K_r\rho_{s^{-1}v}\).
For \(W=G\times F_d\), \(d\ge2\), use the product presentation with \(d\) free letters and the mixed relations \(s a-a s\), where \(a\) ranges over those letters.
Thus the mixed row on \(K_{sa}\) adds \(-[\rho_a,K_{sa}]\) to column \(s\) and \([\rho_s,K_{sa}]\) to column \(a\).
Write \(J_W\) for this matrix.
Let \(\widetilde T\) have entries \(T_s\otimes P_e\) at the base letters and zero at the free letters, with \(P_e\) the projection onto the identity vector in the free factor.
A filling is a tuple of ordinary compact operators with
\[
                              KJ_W=\widetilde T .                    \tag{1}
\]
Write \(s_j\) for the singular values in decreasing order, starting at one, and use the sum over relation components \(i\)
\[
                     D_N(K)=\sum_i\sum_{j=1}^N s_j(K_i).
\]
Put \(L=\max(1,\max_r |r|)\), using \(1\) for the empty list, \(b=2d-1\), and \(B=\max(b,(2|S|)^{L^2})\).

* There is always a filling in weak trace class, meaning \(s_j(K_i)=O(1/j)\).
  Every filling satisfies
  \[
               \liminf_{N\to\infty}\frac{D_N(K)}{\log N}
                                     \ge \frac{\delta(T)}{\log B}.   \tag{2}
  \]
  Some weak trace class filling has upper limit at most \(\delta(T)/\log b\).
  In particular for \(b\ge(2|S|)^{L^2}\) the minimum lower limit and the minimum upper limit are both \(\delta(T)/\log b\), attained together with an actual limit.
* For **any** \(d\ge2\), \(\delta(T)=0\) holds exactly when a filling exists with \(s_j(K_i)=o(1/j)\) in every component.
  This is also equivalent to the existence of a filling with \(\liminf D_N(K)/\log N=0\).
* A trace class filling exists exactly when some trace class tuple \(K'\) has \(K'J_G=T\).

### Compressed derivatives

In the second assertion one can test all finite-rank cycles by testing just the rows
\[
                      \mathcal P J_A,\qquad
   \mathcal P_{(i,j),(u,v)}=Q_{iu}\otimes P_{vj}^{\rm op}              \tag{3}
\]
of [C923 (3)](Yin_C_A0923_v1.md#the-relations-of-a-finite-presentation).
Here \(A\) runs through rectangular complex group-ring matrices, \(P,Q\) are the kernel projections of \(A,A^*\), and \(J_A\) is the derivative of a free lift of its entries.
The identification of an elementary tensor with a finite-rank operator is \(v\otimes w^{\rm op}\mapsto(\xi\mapsto v\tau(w\xi))\), with group trace \(\tau\).
Precisely, all ordinary finite-rank cycles have \(\delta=0\) if and only if all the rows in (3) admit fillings after the indicated lift with singular values \(o(1/j)\).
This is equivalent to the bounded-operator derivation criterion of C1056 (5).
It imposes no continuity assumption on scalar differentials.

There is also a gap for the operator on columns over \(W\) in the coarse representation whenever \(S\) includes two elements freely generating a free subgroup on those elements.
With \(d_0\) the column of the differences \(s\otimes1-1\otimes s^{\rm op}\) on all marks of \(W\), then
\[
                        d_0d_0^*+J_W^*J_W\ \ge\
                                   (4-2\sqrt3)I .                   \tag{4}
\]
This construction applies to the [universal finitely presented torsion-free group of C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) as base, using two free generators among its marks.
The product remains finitely presented, torsion-free and universal, and preserves every matrix nullity from the base.

## Argument

### Finite paths and partial sums

The finite support cycles are exactly the images of finite support relation tuples.
Indeed [C1056](Yin_C_A1056_v1.md#circulations-on-the-individual-orbits) writes them as linear combinations of finite closed paths.
These are precisely word derivatives at identity words with group-basis inputs, by the path calculation in [its two annihilators](Yin_C_A1056_v1.md#the-two-annihilators).
Every identity word belongs to the normal subgroup generated by the defining words.
Differentiation of a product of conjugates of these or their inverses gives only translates of the defining rows with signs, since each relator evaluates to the identity.
Conversely all such rows are cycles by C841 (1).

We use the elementary estimate for compact \(K\)
\[
             |\operatorname{Tr}(DK)|\le \|D\|\sum_{j=1}^N s_j(K)
                             \quad(\operatorname{rank}D\le N).       \tag{5}
\]
For \(\|D\|\le1\) expand \(K\) in singular vectors.
The absolute coefficients paired with \(s_j\) are each at most one and sum to at most \(N\), by expanding \(D\) into at most \(N\) rank-one contractions and applying Cauchy–Schwarz on the two orthonormal families.
This proves (5), and matching the first \(N\) singular vectors attains the upper bound for contractions.
In particular the partial sums are subadditive.
For this last fact compare [Fack and Kosaki, Theorem 4.4(ii), p. 289](../literature/pdf/FK86.pdf#page=22) for the integral of singular values, here at an integer in the ordinary trace.

### Testing a filling on finite balls

Take a bounded tuple \(A_s\) with \(\max_s\|A_s\|\le1\) annihilating \(Z_c\) under \(\sum_s\operatorname{Tr}(A_s T_s)\).
Such tests compute \(\delta(T)\) by separation and trace class duality as in C1056.
Since the finite support relation inputs are arbitrary, each defining word gives a zero operator by summing
\(\rho_v A_s\rho_u\) with the inverse-letter conventions above.
Lift \(A_s\) to \(A_s\otimes I\) and put zero at free letters.
These still annihilate the formal relation rows under transposition, including the mixed rows by commutation with the free factor.

Let \(C_n\) be diagonal multiplication on the product by
\[
                \left(1-\frac{|g|_S/L^2+|f|_{F_d}}{n}\right)_+ ,
                       \qquad (g,f)\in G\times F_d .
\]
Word lengths allow inverses.
The rank is at most \(C(n+1)B^n\) with a fixed constant \(C\).
Indeed the number of free words at length \(j\) is at most \(2d b^j\) and the corresponding base ball has size at most \(2(2|S|)^{L^2(n-j)}\).
Test (1) with the lifted tuple multiplied on the right by \(C_n\).
The left pairing with the prescribed target converges to \(\sum_s\operatorname{Tr}(A_s T_s)\) by bounded strong convergence and trace class.
On the input side, move \(C_n\) past the rightmost translation in every transposed row.
All main terms vanish.
For a base word, each such translation has length at most \(L\) and the commutator norm is at most \(L/(n L^2)\).
Summing at most \(L\) occurrences gives norm at most \(1/n\).
In a mixed row the only commutator is with one free letter, giving the same bound.
Each resulting test has rank at most \(N_n=\lceil C'(n+1)B^n\rceil\) for one fixed \(C'\).
Thus (5) bounds the pairing by \(D_{N_n}(K)/n\).
For \(N_n\le N<N_{n+1}\) use monotonicity and \(\log N_{n+1}/n\to\log B\).
Taking all tests gives (2).

### A flow with corrections on spheres

Take finite support relation tuples \(B^i\) on the base, starting with \(B^0=0\), such that
\[
           R^i=T-B^i J_G,\qquad
               \sum_s\|R_s^i\|_1\longrightarrow\delta(T).
\]
Use integer stages on consecutive depth intervals, interpolating linearly from \(B^i\) to \(B^{i+1}\) in \(l_i\ge1\) equally spaced steps during stage \(i\).
The lengths can be taken arbitrarily large.
Write \(B_{-1}=0\), let \(B_j\) be the value reached after the step at depth \(j\ge0\), and set
\[
                V_j=B_j-B_{j-1},\qquad U_j=T-B_jJ_G .
\]
Thus \(U_j\) is a cycle, \(\sum_s\|U_{j,s}\|_1\to\delta(T)\) by convexity and the definition of the distance, and we take \(l_i\) so large that \(\sum_r\|V_{j,r}\|_1\le 2^{-i}\) in stage \(i\).

Let \(b_0=1,\ b_j=2d b^{j-1}\) for \(j\ge1\), the sphere sizes in the free tree.
On a base relator put the block diagonal operator with block \(V_{j,r}/b_j\) at each vertex of depth \(j\).
In the mixed slot \(s,a\) put \(M_{sa}\rho_a^{-1}\), with \(M_{sa}\) block diagonal.
Each unoriented edge occurs once as \(f\to f a\) for a positive generator \(a\).
If this edge joins depths \(j\) and \(j+1\), put the block \(\pm U_{j,s}/b_{j+1}\) at \(f\) in \(M_{sa}\), positive when directed outwards, negative otherwise.
There is just one such block per \(f\) for a fixed \(s,a\).
All resulting operators are compact, since the blocks are compact with norms decreasing to zero in the tail.

The free columns vanish since every block uses a cycle for the \(s\) sum.
The mixed contribution to a base column is \(\sum_a(M_{sa}-\rho_a M_{sa}\rho_a^{-1})\).
It gives \(U_0\) at the root and \((U_j-U_{j-1})/b_j\) at each other vertex, by the counts of children.
The added base rows give \(V_j J_G/b_j\).
This verifies (1) at every vertex.

For mixed entries the singular values are those of the block diagonals.
Through depths \(j<m\), counting the mixed blocks by the shallower endpoint, the total trace norm is
\[
                 \sum_{j=0}^{m-1}
                      \left(\sum_s\|U_{j,s}\|_1+
                                      \sum_r\|V_{j,r}\|_1\right)
                          =m\delta(T)+o(m).
\]
All blocks at remaining depths have norm \(O(b^{-m})\).
Thus the first \(N\) singular values in each slot add at most \(O(N b^{-m})\) from this tail.
Take \(m=\lceil\log_b N\rceil\) to prove the desired upper limit.

### Weak trace class and the endpoint

For a compact slot \(K_i\) let \(n_i(t)\) count its singular values strictly above \(t>0\).
Use \(n(t)=\sum_i n_i(t)\).
Boundedness of \(t n(t)\) is equivalent to weak trace class in all slots, and convergence to zero as \(t\downarrow0\) is equivalent to \(s_j=o(1/j)\) there by monotonicity.

In a single stage the mixed blocks at depth \(j\) are convex combinations of scaled copies of two fixed trace class tuples \(R^i,R^{i+1}\).
For one fixed component with singular values \(\sigma_k\), using all depths only increases the count, and
\[
             \sum_{k\ge1}\ \sum_{j:\ b_{j+1}<\sigma_k/t} b_{j+1}
                             \ \le\ \frac{b}{b-1}\frac{\sum_k\sigma_k}{t}.
\]
The same bound with a fixed extra factor holds for the base blocks using \(b_j\) and the constant \(V_j\) on that stage.
For a convex combination count the two terms at \(t/2\), by restricting to the intersection of subspaces where each has norm at most \(t/2\).
Consequently the count \(n^{(i)}(t)\) from stage \(i\) satisfies
\[
    t n^{(i)}(t)\le C_d\left(\sum_s\|R^i_s\|_1+
                                 \sum_s\|R^{i+1}_s\|_1+2^{-i}\right).
\]
Counting by stages here uses the diagonal blocks before the right unitary on each mixed entry.
The counts add exactly even when the directions of successive edges differ.

To control the sum of these estimates choose the lengths as follows.
Let \(m_i\) be the first depth of stage \(i\).
The operator norms of every block at depths at least \(m_i\) are at most \(C_0 b^{-m_i}\) for a constant independent of all lengths.
When choosing the length of stage \(i-1\), the stages through \(i-2\) are already fixed and have trace class total, so their combined count multiplied by \(t\) tends to zero.
Require it to be at most \(2^{-i}\) whenever \(t\le C_0 b^{-m_i}\), possible by increasing that length.
Now if \(C_0 b^{-m_{i+1}}<t\le C_0 b^{-m_i}\), only stages \(i-1,i\) remain to be estimated after this small contribution, dropping a nonexistent initial stage.
This proves weak trace class and gives \(t n(t)\to0\) if \(\delta(T)=0\).
Conversely \(s_j=o(1/j)\) gives \(D_N=o(\log N)\) by summation, and (2) applies.

If \(K'J_G=T\) with trace class inputs, tensor the inputs with \(P_e\) and use zero in the mixed slots.
In the reverse direction take the partial trace over the free Hilbert space of a trace class solution.
This contraction on trace class is obtained by summing diagonal blocks, first for rank one by Cauchy–Schwarz and then by summing singular terms.
It commutes with the base left and right actions and kills free commutators by cyclicity against every test \(A\otimes I\).
This proves the assertion about trace class.

### Testing only compressed derivatives

The rows (3) have finite rank as operator tuples by their finite tensor descriptions.
Their boundary vanishes since the derivative applied to inner differences gives the left and right products of \(A\), killed respectively by \(Q A=0\) and \(A P=0\).
Thus the condition on finite-rank cycles implies that on the rows.

For the converse, if a row has \(\delta=0\) so does every translate of that row by left multiplication on the first tensor factor and right multiplication on the second by group elements.
These actions on the finite-rank operators are left translations composed on the two sides, commuting with the right translations and preserving finite support and trace norm.
Pair all such translates with the values of any derivation from \(\mathbb C G\) into \(\mathcal B(H)\) for the left regular action, in the convention of [C1056](Yin_C_A1056_v1.md#the-two-annihilators).
They annihilate \(Z_c\), so the pairings vanish.
By the product rule and the formula for (3), these are all group-basis matrix entries of
\(Q\partial(A)P\).
Indeed the unshifted \((i,j)\) entry pairs the identity vector on both sides, and the two multiplications allow both vectors to vary independently.
It follows that \(Q\partial(A)P=0\) for every \(A\), which by C1056 (5) gives the finite-rank cycle criterion.

### The gap

In the block split of the marks into base and free, use \(D_s=s\otimes1-1\otimes s^{\rm op}\) for each mark in either block.
The mixed rows \((-D_a,D_s)\) cancel the off-diagonal entries of \(d_0d_0^*\) since the two factors commute also with adjoints.
They contribute \(\sum_a D_a^*D_a\) on each base diagonal and \(\sum_s D_s^*D_s\) on each free diagonal.
The other contributions on each block are positive.

Two free generators \(u,v\) in either sum suffice.
Here \(D_u^*D_u=2-\Phi(u)-\Phi(u)^*\) with \(\Phi(u)=u\otimes(u^{-1})^{\rm op}\).
The two diagonal group elements freely generate a subgroup, acting by copies of its regular representation.
On the four-regular tree the adjacency form is bounded above by \(2\sqrt3\) times squared norm.
Indeed for finitely supported vectors orient edges from the root to the children and bound the doubled absolute product by \(1/\sqrt3\) times the squared parent value plus \(\sqrt3\) times the squared child value.
Every nonroot coefficient is \(2\sqrt3\) and the root coefficient is \(4/\sqrt3\).
This proves (4).
For the universal base one can add the two marks with defining relations, since it contains the free group.
All nullities are preserved under subgroup inclusion by the coset decomposition of the regular representation.

This argument measures closure of the finite paths.
It leaves the finite-rank quotient before closure and the possible scalar differential values on that quotient undecided.

## Current assessment

[Selected decision](#decision-reviewed-cycle-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:36 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact logarithmic cost, weak and ordinary trace class thresholds, the row criterion and spectral gap. |
| argument | [Argument](#argument) | Finite paths, cutoff lower estimate, tree flows, simultaneous attainment, compressed derivatives and product gap. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | Orientations of the row and boundary actions and the relation identity. |
| dependency | [C1056](Yin_C_A1056_v1.md#decision-reviewed-orbit-cycles) | Decomposition of finite cycles, pairing, bounded-operator derivations and the equivalence (5). |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Availability of the universal finitely presented torsion-free base in the application only. |
| support | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Comparison with its coarse factorization and identification of the derivative rows. |
| support | [FK86](../literature/pdf/FK86.pdf#page=22) | Attribution for subadditivity of the singular value sums, Theorem 4.4(ii) in the published edition, proved directly here for compact operators. |

### Decision reviewed-cycle-cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:42 |
| status | proved |
| reason | Finite ball tests measure the original distance from below. Corrections on successive free spheres attain the normalized distance for sufficiently many free generators and give the little-oh criterion for every free rank at least two. R2202 checks both dual pairings, the counts, compressed rows and product gap. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact logarithmic cost, weak and ordinary trace class thresholds, the row criterion and spectral gap. |
| argument | [Argument](#argument) | Finite paths, cutoff lower estimate, tree flows, simultaneous attainment, compressed derivatives and product gap. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | Orientations of the row and boundary actions and the relation identity. |
| dependency | [C1056](Yin_C_A1056_v1.md#decision-reviewed-orbit-cycles) | Decomposition of finite cycles, pairing, bounded-operator derivations and the equivalence (5). |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Availability of the universal finitely presented torsion-free base in the application only. |
| support | [C923](Yin_C_A0923_v1.md#decision-reviewed-coarse-extension) | Comparison with its coarse factorization and identification of the derivative rows. |
| support | [FK86](../literature/pdf/FK86.pdf#page=22) | Attribution for subadditivity of the singular value sums, Theorem 4.4(ii) in the published edition, proved directly here for compact operators. |
| review | [R2202](../audits/reviews/Yin_R_A2202_v1.md#finding) | Independent inspection of (1)–(5), simultaneous attainment, the trace class criterion and use of the stated inputs. |
