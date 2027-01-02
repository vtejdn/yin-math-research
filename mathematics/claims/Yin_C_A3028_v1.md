---
author: Yin
---

# All finite logarithmic determinants on torsion-free groups with bounded inverses

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I combined the [interval of C3027](Yin_C_A3027_v1.md#one-moving-term) with the [negative values of C1222](Yin_C_A1222_v1.md#consequences) on 2 January 2027 UTC.
The interval gives exact values.
The large negative examples reduce the matrix size needed for a prescribed loss.
In the computable case the inverse norm matters because a word algorithm alone supplies no given rate of logarithmic approximation near zero.

## Statement

### Values and simultaneous choices

Use regular left convolution on a discrete group, the group trace \(\mathrm t\) summed over matrix diagonals and \(\mathcal P(Z)=\mathrm t\log |Z|\) for boundedly invertible square matrices.
Then the range of \(\mathcal P\) for such integral matrices over finitely generated torsion-free groups is **all of \(\mathbb R\)**.
If the group is required to have decidable word problem the range is exactly the computable reals.
The respective determinants are all strictly positive reals and all strictly positive computable reals.

More precisely, given any sequence of finite reals \(t_e\), \(e=0,1,\ldots\), there is a **single** torsion-free group \(J=\langle u,v\rangle\) with no nontrivial finite-dimensional linear representations over any field and matrices \(Z_e\) with \(\mathcal P(Z_e)=t_e\).
A uniformly computable sequence can be realized with decidable word problem and a computable sequence of matrices.
Separately, every computable real occurs on the single finitely presented torsion-free group \(V_*\) of [C561](Yin_C_A0561_v1.md#the-two-universal-groups), also with the linear representation restriction.
We do not require a word algorithm for \(V_*\) or assert that all its values are computable.

In each case one can use **sparse pencils** as in [C781 (1)](Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) in the two fixed generators of the chosen group.
Thus
\[
           Z=A+uP+vQ,\qquad
           \det(A+XP+YQ)=\pm X^i Y^j,\quad i,j\ge0,                 \tag{1}
\]
where \(A\) has entries in \(\{0,\pm1\}\), \(P,Q\) are disjoint diagonal projections with entries zero or one and \(X,Y\) commute.
There are at most three terms in each row and column, counting multiplicity.
Alternatively one can require positive integral matrices of identity augmentation, so their images in every finite-dimensional linear representation are identity matrices.

### Size for a prescribed sequence

There is a constant \(\gamma>0\) such that, writing \(t_+=\max(t,0)\), \(t_-=\max(-t,0)\), the size of \(Z_e\) in (1) can be taken to be
\[
       O\big(1+(t_e)_++(t_e)_-^{\,1-\gamma}+\log(e+2)\big).         \tag{2}
\]
The bound holds also in the uniformly computable case and for the alternative positive matrices.
On \(V_*\) one can use (2) for the computable members of a list indexed by programs for approximations, with \(e\) the program index and no requirement on invalid indices.
For one real on a group chosen for it, take the constant sequence and \(e=0\).
The positive term in (2) has optimal order for (1) since the operator norm is at most three.
No bound on all inverse norms is asserted.
Neither question about a possible value \(-\infty\) for one matrix or an unbounded loss at bounded complexity on torsion-free groups is decided by these varying sizes.

## Argument

### Computability in the presence of a gap

For an integral square matrix \(Z\) of size \(d\) with a bounded inverse, choose rational \(l>0\) and an integer \(D\) with \(l I\le Z^*Z\le D I\).
The series
\[
      \mathcal P(Z)=\frac12\left(d\log D-
                 \sum_{j\ge1}\frac{\mathrm t((I-Z^*Z/D)^j)}{j}\right)
\]
has error after \(N\) terms at most \(d(1-l/D)^{N+1}D/(2l)\).
All traces in this formula are rational and can be evaluated by the word algorithm.
For a single matrix, the existence of the two bounds suffices since they can be fixed in the program.
For a family this argument is uniform with uniform word tests and supplied bounds.

### A computable sequence of large finite losses

We specify the part of [C1222](Yin_C_A1222_v1.md#one-fixed-pair-of-generators) needed for effectivity.
Use its decidable group \(K\) with a fixed pair of generators and take its blocks at \(r=1\), before approximation of a function.
Use \(p=2^m\) in place of its \(P\), for all sufficiently large multiples \(m\) of \(2000\).
There are boundedly invertible sparse pencils \(B_p\) in that pair, with unimodular augmentation, satisfying
\[
        b_p=-\mathcal P(B_p)>0,\qquad
        1\le b_p\le p^H,\qquad
        d_p:=\operatorname{size}(B_p)\le C b_p p^{-\delta}          \tag{3}
\]
for a fixed integer \(H\ge1\), \(C>0\) and rational \(0<\delta<10^{-9}\).
Indeed [C1222 (10)](Yin_C_A1222_v1.md#identity-augmentation-and-bounded-multiplicity-of-labels) and (11) give \(b_p\asymp n p\) and \(d_p=O(n p^{1-10^{-9}}\log p)\) with \(n\) polynomially bounded in \(p\).
Here the integer product there has logarithm \(\ell\asymp p\).
The powers \(p\) have a fixed successive ratio.

Both the pencils and the numbers \(b_p\) can be taken uniformly computable.
For the pencils use the effective circuit and label enumeration in C1222, with one sufficiently large starting exponent fixed once.
Its two copies have the [diagonal pivots of C1108 (13)](Yin_C_A1108_v1.md#argument) multiplied by a positive integer.
The rational factors and the labels in [C1222 (7)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost) are part of the construction.
The proof of (8) there gives a lower singular bound \((2-\sqrt3)/Q_0\) on the last Schur complement, with \(Q_0\) the explicit prime product.
Thus the block inverse formula gives a computable upper bound for the inverse norm, using the coefficient sums for the other blocks and the diagonal reciprocal for the pivot.
The copy and gate equations add triangular pivots whose inverse bounds are obtained by finite back substitution.
Consequently the sparse matrix \(A_1\) before the identity augmentation step has a computable rational lower singular bound \(a_0\in(0,1]\).

For the augmentation step use [C560 (4)–(5)](Yin_C_A0560_v1.md#the-reducing-summands) with \(L\) as there, enlarged if needed to bound \(1+\|A_1\|\).
At \(0\le\lambda\le a_0/(2L)\), the lower singular bound on \((1-\lambda)A_1+\lambda I\) is at least \(a_0/2\) by the triangle inequality.
At larger \(\lambda\), (5) gives a lower bound \(a_0^2/(36L^4)\) on the positive matrix.
The bound at zero includes the kernel of the auxiliary positive parameter.
Hence the resulting \(T_1\) has computable upper and strictly positive lower bounds.
The remaining sparse construction preserves its logarithm exactly, by elimination with signed unitary pivots.
The series above applied to \(T_1\) in the group with the word algorithm gives the desired uniform computation of \(b_p\).
This use of a lower bound involves no general recognition of bounded invertibility.

### The residual real in a fixed interval

Let \([A_0,B_0]\) be the interval of C3027, with \(A_0>0\) and \(A_0<B_0\).
Use one fixed scalar there of logarithm \(B_0\), for instance with no deletions at its index.
Use also a fixed pencil from (3) of logarithm \(-b_*\).
Take integers \(h,n_0\ge1\) with
\[
                 h(B_0-A_0)>2B_0,\qquad n_0 b_*> h B_0+1 .
\]

First reduce the target \(t=t_e\) as follows.
If \(t>-1\) we may put \(R=t\) and use no large negative blocks.
If \(t<-1/2\) we may use the following procedure with \(T=-t\).
Choose an available \(p\asymp (T+2)^{1/(2H)}\), keeping the least allowed power for small \(T\).
For instance approximate \(T\) within \(1/4\), round that rational down and use the largest admissible power with \(p^{2H}\) no larger than this integer plus two, falling back to the least power.
Choose \(n\ge1\) such that
\[
                        0<R=t+n b_p<2 b_p .
\]
This is possible since the interval for \(n\) has length two.
Include \(n\) copies of the large negative block.
The two tests on \(t\) are open and cover the line, so in the computable setting take the first one certified, with a fixed rule for ties.
The choice of \(n\) also uses only strict comparisons by simultaneous search.
In this second case the size cost is at most
\[
             n d_p\le C(T+2 b_p)p^{-\delta}
                        =O(1+T^{1-\delta/(2H)}),
                \qquad 0<R=O(1+\sqrt T).                            \tag{4}
\]

In either case choose an integer \(j\ge0\) with
\[
              \lambda_e=(R+n_0 b_* - j B_0)/h\in (A_0,B_0).
\]
The interval for \(j\) has positive lower endpoint and length greater than two.
Thus strict comparisons suffice once more, and \(j=O(1+\max(R,0))\).
Use \(j\) copies of the fixed positive scalar, \(n_0\) of the fixed negative pencil and \(h\) copies of the scalar of logarithm \(\lambda_e\).
The sum of these logarithms is \(R\).
Adding the earlier negative blocks if used gives \(t\) exactly.
All summands have unimodular augmentation.
For a uniformly computable input sequence the resulting \(\lambda_e\) are uniformly computable, even at zero or any exact integer rounding boundary.

### Coding the addresses and keeping sparsity

In the solvable group of C3027 reserve index zero for the fixed scalar of logarithm \(B_0\) and use index \(e+1\) for the value \(\lambda_e\).
To keep the word length small adjoin a stable letter \(d\) with \(d^{-1}s d=s^2\).
Here \(s\) is the infinite cyclic shift of that construction.
The two cyclic edge maps are injective, so by the [HNN normal form and tree argument of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) the group embeds and torsion-freeness persists.
The word problem is preserved when decidable.
Indeed projection of the base to the exponent of \(s\) supplies the only possible exponent for a power of \(s\).
Test equality by the base word algorithm, checking parity for the subgroup generated by \(s^2\).
These give both the subgroup tests and rewritings used in reduction across the stable letter.
Recursive presentability when required is preserved by adding the displayed relation.
The recursion \(s^{2j+i}=d^{-1}s^j d\,s^i\), \(i=0,1\), now gives words of length \(O(1+\log(e+2))\) for \(s^{e+1}\) and its inverse.

Take the direct product of this extended group with \(K\).
Apply [C561](Yin_C_A0561_v1.md#statement) to embed this finitely generated product into the group \(J\) with the required pair and linear representation property, preserving the word algorithm when available.
Every inclusion here preserves the regular spectral law, inverse bounds and logarithm by the decomposition into right cosets.

For the assertion about \(V_*\), use the [recursive construction of C3027](Yin_C_A3027_v1.md#one-recursive-presentation-and-the-free-pair-option), running at index \(e+1\) the program for \(\lambda_e\) from the above procedure applied to program \(e\) for \(t_e\).
An invalid program may cause the procedure to stop producing bits or to give an arbitrary set.
All valid programs give exactly the required bits.
The direct product constructed above is now recursively presentable, since the finite marking of \(K\) has decidable word problem.
Embed this one product in \(V_*\) by [C561](Yin_C_A0561_v1.md#the-two-universal-groups), fixing words for its generators there once.
The estimates concern actual matrices on that group and need no word algorithm there.

In either ambient group the abelianization is trivial since it is finitely generated and admits no nontrivial finite quotient.
Choose balanced words in the pair \(u,v\) for every member of the finite generating list of the embedded product, meaning words with both exponent sums zero.
They exist by writing each as a product of commutators.
In the decidable case these words can also be found by enumeration.
The substitution thus has constant cost per letter, and a product of balanced words remains balanced.

Form the direct sum specified above.
Apply the [sparse construction of C781](Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) starting at the balanced words, exactly as in [C1222](Yin_C_A1222_v1.md#one-fixed-pair-of-generators).
The determinant of the augmentation here is \(\pm1\), which suffices since the Schur complement over the commuting Laurent ring is this augmentation matrix.
The other pivots give signed monomials with nonnegative exponents.
Over the group the auxiliary pivots are signed unitaries.
Triangular elimination and [multiplicativity for the bounded invertible matrices](Yin_C_A0513_v1.md#argument) preserve the full logarithm, the unit shears contributing zero.
This yields (1) with a bounded inverse and the exact requested value.

The number of auxiliary coordinates is at most a constant times the sum of input size, number of terms counting repetitions and total substituted word length.
Indeed copying leaves and adding terms use binary trees and each letter uses a bounded number of equations.
The large negative pencils require constant word length per term, so their cost is bounded by (4) up to a constant.
The fixed blocks cost \(O(1+j)\).
Only the fixed \(h\) copies of the varying scalar use the address of length \(O(1+\log(e+2))\).
This gives (2) with \(\gamma=\min(1/2,\delta/(2H))\).
For the upper norm bound three in (1), Cauchy–Schwarz in each row costs at most three in the squared norm and each input occurs at most three times.
Thus \(\mathcal P(Z)\le \operatorname{size}(Z)\log3\).

Finally start with \(t_e/2\) for the positive version.
Let \(C\) be the ordinary augmentation matrix of the resulting pencil \(Z\).
It is unimodular by (1), so \(C^{-1}\) is integral and has logarithm zero.
The choice \((ZC^{-1})^*(ZC^{-1})\) has identity augmentation, is boundedly invertible and has the required logarithm by the same multiplicativity.
Every finite-dimensional linear representation of the ambient group is trivial, giving the assertion on representations.
The conversion between positive determinant values and finite logarithms uses the exponential and its inverse, both computable on their stated domains.

## Current assessment

[Selected decision](#decision-reviewed-all-finite-logarithms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All real logarithms and the classification with decidable word problem, simultaneous sequences, the fixed finitely presented group for computable values, sparse and positive versions and the size bound. |
| argument | [Argument](#argument) | Effective lower singular bounds for the auxiliary negative blocks, exact interval adjustment, shortened addresses in the two fixed letters and unimodular specialization. |
| dependency | [C3027](Yin_C_A3027_v1.md#statement) | The exact interval with augmentation one, one conjugated term and both effective versions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The effective negative blocks at one repetition, the size and logarithm estimates and the group with a word algorithm. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Positive scalar diagonal pivots and signed arithmetic circuits. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Positive identity augmentation construction and its quantitative spectral bounds. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Normal forms and torsion in the extension and the torsion-free universal group. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Embedding into the two-generator groups, word problem, linear representations and the fixed finitely presented choice. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Balanced words, sparse equations and commuting specialization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithm of invertible products and triangular elimination. |

### Decision reviewed-all-finite-logarithms

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:35 |
| status | proved |
| reason | R3022 checks the effective gaps in the finite blocks, the strict choices of multiplicities, the two distinct group constructions and the size and determinant after sparse elimination. The range assertion uses varying sizes and only individual bounded inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All real logarithms and the classification with decidable word problem, simultaneous sequences, the fixed finitely presented group for computable values, sparse and positive versions and the size bound. |
| argument | [Argument](#argument) | Effective lower singular bounds for the auxiliary negative blocks, exact interval adjustment, shortened addresses in the two fixed letters and unimodular specialization. |
| dependency | [C3027](Yin_C_A3027_v1.md#decision-reviewed-interval) | The exact interval with augmentation one, one conjugated term and both effective versions. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The effective negative blocks at one repetition, the size and logarithm estimates and the group with a word algorithm. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Positive scalar diagonal pivots and signed arithmetic circuits. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Positive identity augmentation construction and its quantitative spectral bounds. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Normal forms and torsion in the extension and the torsion-free universal group. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Embedding into the two-generator groups, word problem, linear representations and the fixed finitely presented choice. |
| dependency | [C781](Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Balanced words, sparse equations and commuting specialization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithm of invertible products and triangular elimination. |
| review | [R3022](../audits/reviews/Yin_R_A3022_v1.md#finding) | Independent review of every conclusion and its proof including the applicability of the upstream constructions. |
