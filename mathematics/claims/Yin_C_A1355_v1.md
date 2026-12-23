---
author: Yin
---

# Correcting a one-site compression by commutators with right translations

Yin's local index question in [S99](../strategies/Yin_S_A0099.md#breakthrough-target-and-mechanism) asks how the group trace could become the ordinary rank of a projection for [A0001](../tasks/Yin_T_A0001_v1.md#contract).
On 23 December 2026 UTC I tested a signed correction to the [positive compression of C1352](Yin_C_A1352_v1.md#a-lower-bound-for-scalar-compressions).
It gives an exact identity on the examples where scalar cutoffs fail.
For a group factor the best error after allowing unbounded input ranks is exactly the original distance to the chosen integer.

## Statement

Let \(G\) have a finite marking \(S\) and symmetric word length.
Use \(H_J=\ell^2(G,\ell^2(J))\) for a nonempty finite or countable label set \(J\), \(\rho_s\delta_x=\delta_{xs}\) on sites, and \(R_g=\rho_{g^{-1}}\).
Use \(\mathcal M\) for the commutant of the right translations, \(\tau\) for the group trace summed on label diagonals and \(\operatorname{Tr}\) for the usual trace.
Let \(E_J\) inject the labels at the identity, and put \(e_J=E_J E_J^*\).
Let \(P\in\mathcal M\) be an orthogonal projection with \(r=\tau(P)<\infty\).
Put
\[
             Y=P e_J P,\qquad
             \partial K=\sum_{s\in S}[\rho_s,K_s].
\]
Then \(\operatorname{Tr}Y=r\).
In the infima below each \(K_s\) has finite ordinary rank with no common bound.
Let \(0\le n\le |J|\) be an integer.

1. For a fixed ordinary rank \(n\) orthogonal projection \(L\) on \(H_J\),
   \[
            \inf_K\|Y-L-\partial K\|_1=0                                  \tag{1}
   \]
   if and only if the right translates of any orthonormal basis of \(\operatorname{ran}L\), indexed by the basis and \(G\), form an orthonormal basis of \(\operatorname{ran}P\).
   Here \(\|\cdot\|_1\) is the trace norm.
   Equivalently, \(P=VV^*\) for a right-equivariant isometry \(V:H_n\to H_J\) with \(L=V e_n V^*\).

2. If the group von Neumann algebra is a factor, then
   \[
       \boxed{\quad\inf_{\operatorname{rank}L=n,\ K}
                  \|Y-L-\partial K\|_1=|r-n|.\quad}                          \tag{2}
   \]
   Here \(L\) again ranges over orthogonal projections.
   The lower bound holds for every group.

3. For any group and isometry as in part 1, write \(V_x\) for its convolution blocks, with \(V_{ab^{-1}}\) from site \(b\) to \(a\).
   If only finitely many blocks are nonzero, there is an exact solution
   \[
                              Y-L=\partial K                               \tag{3}
   \]
   with finite-rank inputs of finite site support.
   In particular this holds with \(n=1\) in the examples of [C1352](Yin_C_A1352_v1.md#all-optimal-realizations) and [C1354](Yin_C_A1354_v1.md#the-projection-and-the-cutoff), for all optimal realizations.
   If instead \(\sum_x(1+|x|)\|V_x\|_{\mathrm{HS}}<\infty\), (3) has trace-class inputs with
   \[
       \sum_s\|K_s\|_1\le
         \left(\sum_x\|V_x\|_{\mathrm{HS}}\right)
         \left(\sum_y |y|\|V_y\|_{\mathrm{HS}}\right).                       \tag{4}
   \]
   Conversely any exact solution with finite-rank inputs requires \(E_J^*P E_J\) to have finite ordinary rank.
   For an optimum of [C1352](Yin_C_A1352_v1.md#the-weighted-pairing) this requires \(M\) to have finite rank.

4. For fixed \(L\) and \(b\ge0\), (3) admits trace-class inputs with \(\sum_s\|K_s\|_1\le b\) if and only if
   \[
        |\operatorname{Tr}(A(Y-L))|
           \le b\max_{s\in S}\|[A,\rho_s]\|
                     \qquad(A\text{ of finite rank}).                      \tag{5}
   \]
   Take the maximum to be zero for an empty list.
   If a sequence realizing zero error in (1) has this same cost bound and bounded ordinary input ranks, an exact finite-rank solution with those bounds exists.

The isometry in part 3 is an extra hypothesis.
For a general projection selected by the weighted estimate, the existence of this isometry is precisely an issue in using (1) to obtain the desired integer.

## Argument

### What the trace norm remembers

The operator \(P E_J\) is Hilbert–Schmidt with squared norm \(r\), so \(Y\) is trace class of trace \(r\).
The trace-norm dual is \(\mathcal B(H_J)\) under \((A,X)\mapsto\operatorname{Tr}(AX)\).
Indeed a bounded functional tested on \(uv^*\) gives a bounded sesquilinear form, and finite-rank operators are dense.
For a finite-rank tuple, cyclicity gives
\[
             \operatorname{Tr}(A\partial K)
                  =\sum_s\operatorname{Tr}([A,\rho_s]K_s).                   \tag{6}
\]
Hence the annihilator of all such boundaries is \(\mathcal M\).
Hahn–Banach gives
\[
      \inf_K\|Y-L-\partial K\|_1
             =\sup_{A\in\mathcal M,\ \|A\|\le1}
                         |\tau(AP)-\operatorname{Tr}(AL)|.                  \tag{7}
\]
Here \(\operatorname{Tr}(AY)=\operatorname{Tr}(E_J^*PAP E_J)=\tau(PAP)=\tau(AP)\), with cyclicity justified by the two Hilbert–Schmidt factors for the first equality and \(\tau(P)<\infty\) for the group trace.

Suppose (1) holds and let \(\xi_1,\ldots,\xi_n\) be any orthonormal basis of \(\operatorname{ran} L\).
For a finitely supported vector \(u\) on finitely many labels take
\[
                         A=\sum_g R_g uu^* R_g^* .
\]
This is a bounded equivariant positive operator.
Indeed the synthesis map sending \(\delta_x\) to \(R_{x^{-1}}u\) is a finite sum of left translations with label coefficients, so the sum converges strongly to that map times its adjoint.
By (7),
\[
 \sum_{g,i}|\langle u,R_g\xi_i\rangle|^2
       =\operatorname{Tr}(AL)=\operatorname{Tr}(AY)
       =\sum_g\|E_J^*R_g P u\|^2=\|P u\|^2.
\]
We used inversion of the index in the first equality and equivariance in the third.
The analysis map is thus a contraction on a dense set and the equality extends to all \(u\).
Every vector of the family \(R_g\xi_i\) has norm one.
Testing with that vector saturates the bound with its own term, so it belongs to \(\operatorname{ran}P\) and is orthogonal to every other indexed vector.
The equality also gives completeness, including the empty case.

The resulting isometry \(V\) sends the \(i\)-th basis vector at site \(x\) to \(R_{x^{-1}}\xi_i\).
Conversely an isometry as stated satisfies
\[
             \operatorname{Tr}(AL)=\tau(V^*AV)=\tau(AP)
                                   \qquad(A\in\mathcal M),
\]
using the sum trace for rectangular products and the finite initial trace.
Thus (7) proves (1).

### Distance to a given integer

Taking \(A=I\) in (7) gives the lower bound in (2).
For the upper bound we use comparison of projections in a factor, recalling the argument to include a countable amplification.
The center of \(\mathcal M\) is scalar since commuting with label matrix units forces equal diagonal copies of a central group-algebra operator.
For two nonzero projections \(p,q\) in the factor we have \(p\mathcal M q\ne0\).
Indeed the closed span of \(\mathcal M q H_J\) reduces both \(\mathcal M\) and its commutant, hence has a nonzero central projection and is the whole space.
Polar decomposition now gives nonzero equivalent subprojections.
Take a maximal family of such matches with orthogonal initial projections and orthogonal final projections, using the union for chains.
The sum of the partial isometries converges strongly, and one remainder must vanish.
Thus a finite trace projection embeds in one of at least its trace, using faithfulness for ties.

Compare \(P\) with the projection onto \(n\) fixed labels over all sites.
If \(r\ge n\), choose \(P'\le P\) equivalent to that label projection.
If \(r<n\), first match \(P\) to a subprojection of those labels and then embed the remaining part of those labels into \(I-P\), which has sufficient trace since \(|J|\ge n\).
This gives \(P'\ge P\) equivalent to the label projection.
In either case choose an equivariant isometry \(V\) from \(H_n\) onto \(P'H_J\) implementing the equivalence.
For \(L=V e_n V^*\), (7) now has supremum \(|r-n|\) since \(P-P'\) has a single sign.

### Moving the second site to the identity

Write \(Z=V^*e_J V\) on \(H_n\).
Then \(Y-L=V(Z-e_n)V^*\).
The block of \(Z\) from \(y\) to \(x\) is \(V_{x^{-1}}^* V_{y^{-1}}\), of trace norm at most \(\|V_{x^{-1}}\|_{\mathrm{HS}}\|V_{y^{-1}}\|_{\mathrm{HS}}\).
Under the summability in part 3 the embedded blocks sum absolutely in trace norm.

Move each block from the pair \((x,y)\) to \((xy^{-1},e)\) by simultaneous right translation along a shortest word for \(y^{-1}\).
Each step is conjugation by \(\rho_s\) or its inverse.
The difference of a block \(X\) and its forward translate is \([\rho_s,-X\rho_s^{-1}]\).
For a backward step it is \([\rho_s,\rho_s^{-1}X]\).
The cost per step is at most \(\|X\|_1\).
The moved blocks at \((g,e)\) sum to
\[
           \sum_y V_{y^{-1}g^{-1}}^* V_{y^{-1}}=(V^*V)_{g,e}
                                      =\mathbf1_{\{g=e\}}I_n .
\]
Thus \(Z-e_n\) is a boundary with total cost at most (4).
Conjugating the inputs by \(V\) and \(V^*\) gives (3) and preserves the cost by isometry and equivariance.
With finite propagation in the right-invariant metric \(|yx^{-1}|\), only finitely many blocks occur and the conjugated inputs retain finite site support.
The two Laurent filters in C1352 and C1354, including any constant label unitary, form precisely such a column \(V\) with \(n=1\).

Conversely, an exact finite-rank solution forces \(Y\) to be finite rank.
Since \(Y=(P E_J)(P E_J)^*\), this implies \(E_J^*P E_J=(P E_J)^*(P E_J)\) is finite rank.
In the notation of C1352 this operator is \(rc(D_tM)^*D_tM\) with \(rc>0\), so \(D_t M\), and hence \(M\), must have finite rank.

### Cost and rank bounds

Equation (6) also holds for trace-class inputs, so (5) is necessary.
Conversely (5) gives a well-defined bounded linear functional
\[
                ([A,\rho_s])_s\ \longmapsto\ \operatorname{Tr}(A(Y-L))
\]
on the indicated subspace of tuples of compact operators with the maximum norm.
Extend it with norm at most \(b\) by Hahn–Banach.
Each component acts by trace pairing with a trace-class operator \(K_s\), and the sum of their trace norms is at most \(b\).
For this duality, testing a component on rank-one operators again gives a bounded operator \(K\).
In its polar decomposition \(K=U|K|\), testing on \(pU^*\) for finite-rank projections \(p\) bounds \(\operatorname{Tr}(p|K|)\) by the functional norm.
Thus \(K\) is trace class, and finite-rank density in the compact operators gives the asserted representation and norm.
The norm of the tuple functional is the sum of the component norms by aligning complex phases of the individual tests.
Equation (6) and separation by finite-rank tests give (3).

Finally, a sequence with uniformly bounded costs has a subsequence converging against all compact tests in every component, by a diagonal subsequence on a countable dense set and the norm bound.
The limits still have total cost at most \(b\) by the same duality.
Each ordinary rank bound passes to the limit because all minors of the next size in matrix coefficients vanish.
Equation (6) passes to the limit on finite-rank tests, giving the required exact solution.

## Current assessment

[Selected decision](#decision-reviewed-local-correction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T03:17 |
| status | open |
| reason | The distance formula, the exact correction and the two boundedness tests await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions, including fixed and variable projections, estimates, examples and the two solution classes. |
| argument | [Argument](#argument) | Whole proof, covering duality, orthonormal translates, factor comparison, movement along paths and passage to the limit. |
| dependency | [C1352](Yin_C_A1352_v1.md#all-optimal-realizations) | Laurent column for all choices in the product examples. |
| dependency | [C1352 compression](Yin_C_A1352_v1.md#the-weighted-pairing) | Equality of the compressed projection with the weighted Gram for the necessary finite-rank condition. |
| dependency | [C1354](Yin_C_A1354_v1.md#the-projection-and-the-cutoff) | Laurent column in the short-word example, including the universal group. |

### Decision reviewed-local-correction

| Field | Value |
| --- | --- |
| date | 2026-12-23T03:19 |
| status | proved |
| reason | I accept all four conclusions. The distance computes the trace norm quotient by the closed space of boundaries. Exact solutions on the cutoff examples use their finite Laurent columns, and the general solution with a cost bound requires the stated inequality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four assertions, including fixed and variable projections, estimates, examples and the two solution classes. |
| argument | [Argument](#argument) | Whole proof, covering duality, orthonormal translates, factor comparison, movement along paths and passage to the limit. |
| dependency | [C1352](Yin_C_A1352_v1.md#all-optimal-realizations) | Laurent column for all choices in the product examples. |
| dependency | [C1352 compression](Yin_C_A1352_v1.md#the-weighted-pairing) | Equality of the compressed projection with the weighted Gram for the necessary finite-rank condition. |
| dependency | [C1354](Yin_C_A1354_v1.md#the-projection-and-the-cutoff) | Laurent column in the short-word example, including the universal group. |
| review | [R1310](../audits/reviews/Yin_R_A1310_v1.md#finding) | Independent verification of the full statement and argument, including fixed and variable projections, duality, all label spaces, the exact examples and bounded inputs. |
