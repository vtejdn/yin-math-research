---
author: Yin
---

# One integral test for a joint simulation of binary words by rational operators

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), [C1362](Yin_C_A1362_v1.md#binary-tests-and-errors) tests errors on weights already assigned to individual addresses.
Here the input is a single projection.
It need not split into address subspaces.
We test short words jointly, allowing unbounded rational operators, and use one integral matrix for the positive spectral cost at every accuracy.
The number of letters used to build this matrix stays bounded as the length of the address increases.

## Statement

### Joint tests

Fix integers \(k,h\ge1\) and put \(m=kh\).
For a discrete group \(G\) use the regular left representation, with trace \(\mathrm t\) summed over matrix diagonals.
Use any fixed finite list of expressions producing \(k\)-square matrices from group labels and rational scalars, using addition, multiplication, blocks, adjoints and matrix relative inverses in the affiliated algebra.
Relative inverses act between the supports and are zero on the kernel of the adjoint.
For any \(d\ge1\) take actual \(A_i\), \(1\le i\le d\), by separate choices and substitutions in these formats.
They need not be bounded, normal or invertible.

Work in any finite von Neumann algebra containing \(M_k(\mathcal N(G))\) unitally with faithful normal tracial state \(\varphi\) restricting to \(\mathrm t/k\), using the induced affiliated inclusion.
Let \(\|X\|_2^2=\varphi(X^*X)\), allowing infinity.
Take orthogonal projections \(e_a\), \(a\in\{0,1\}^d\), with \(\varphi(e_a)\le 2^{-d}\) and sum \(q\).
In each nonzero corner take a unitary \(U_a\) with Haar law for its normalized trace.
The ideal letters \(B_i\) are the unitaries of the \(q\)-corner with
\[
               B_i e_a=e_a+b_{i,a}(U_a-e_a),\qquad
                   b_{i,a}=\mathbf1_{a_i\ne a_1}.
\]
Thus \(B_1=q\).
This includes the commutators of the first binary letter with each of the others when the two free choices have Haar commutator, also after taking a common positive integer power.

For \(t\ge0\) test a projection \(Q\le q\) by
\[
          \|(w(A)-w(B))Q\|_2\le e^{-t}                                \tag{1}
\]
for all words in the letters and their adjoints of lengths one through \(m+3\).
These are closed affiliated products.
Write \(\beta(t)\) for the supremum of \(\varphi(Q)\) over the joint tests, allowing the extension and the entire ideal system to vary, with the actual tuple fixed.

### Alternative and constants

There is a finite list of square integral word matrices depending only on \(k,h\) and the original formats.
Use group labels occurring in the actual substitutions, with identity labels allowed.
One of the following conclusions holds.

* Some evaluation on the list has nullity outside \(h^{-1}\mathbb Z\).
* There is a **single** evaluation \(M\) on the list, depending only on the actual tuple and its presentation, such that
  \[
     \boxed{\quad
       \beta(t)\le
          \frac{2(m+1)}{2^d}
          +\frac1k b_M(e^{-t/2})
          + C_m(1+t)^{2m}e^{-t/(2m+1)}
                           \quad(t\ge0),\quad}                       \tag{2}
  \]
  where \(b_M(u)=\mathrm t\mathbf1_{(0,u]}(|M|)\) in summed trace, omitting zero.
  Each evaluation needed for this alternative uses labels from at most \((m+1)(m+3)\) of the actual letters.
  Sizes and sums of absolute coefficients are bounded by the list alone.

In the second case, \(L_-(M)=\int_0^1 b_M(u)\,du/u\) satisfies
\[
                \int_0^T\beta(t)\,dt
                  \le\frac{2(m+1)T}{2^d}+\frac2k L_-(M)+C'_m .       \tag{3}
\]
The right sides use no sum over \(d\) evaluations.
In particular, when \(h=1\) and \(G\) varies over torsion-free groups, a family with fixed formats and \(k\), \(T/2^d\) bounded and either the integral in (3) or \(T\beta(T)\) unbounded must already supply a fractional integral nullity or unbounded negative logarithms for the bounded list.
The latter is a failure of the uniform lower bound, since the positive parts are uniformly bounded by the sizes and coefficient sums.
The former would give a torsion-free failure even of individual finiteness by [C1114](Yin_C_A1114_v1.md#statement).
This is a necessary consequence of a joint simulation, with no assertion that a small final residual implies (1).

## Argument

### A finite list for all kernel checks

Use the following relation polynomials in the letters, with the constant term evaluated at the unit of the respective algebra,
\[
  X_1-I,\quad X_i^* X_i-I,\quad X_i X_i^*-I,\quad
  X_i X_j-X_j X_i,\quad (X_i-I)(X_j-I)(X_i-X_j).
\]
They vanish on the ideal tuple by its two possible values at every address.
Let \(\mathcal R\) contain all products of one of these polynomials on the left with any word of length at most \(m\) in the letters and their adjoints on the right, including the empty word.
For selection of kernels also allow rows \(X_i-X_j\).
Here each row is a whole block with \(k\) outputs.

For any stack \(T\) of at most \(m+1\) such rows evaluated on the actual tuple, use the graph equations of [C516 (1) and (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
They give integral matrices \(M_T,N_T\) satisfying, in the original rectangular sizes,
\[
            \nu(T)=\nu(M_T)-\nu(N_T),\qquad
            b_T(u)\le b_{M_T}(u),                                    \tag{4}
\]
where \(\nu\) is the summed kernel trace.
Indeed the graph is a projection to input and output coordinates of the affiliated kernel of a finite integral system.
Append the output selector to obtain \(M_T\), and then append the input selector as well for \(N_T\).
Projection onto the input from the kernel of \(M_T\) has affiliated image the kernel of \(T\), with kernel given by \(N_T\), giving the dimension formula by polar decomposition.
The spectral inequality is the graph comparison in C516 at \(u/\sqrt{1+u^2}\le u\).
As in [C1362 (6)](Yin_C_A1362_v1.md#integral-matrices-for-the-kernels-and-the-positive-tails), padding by zeros only changes the nullities by integers and preserves the positive counts.

Each row uses at most \(m+3\) letter slots and the available rational formats are fixed.
Renaming the slots, using separate auxiliary variables for the graph operations and clearing scalar denominators therefore needs only finitely many integral word matrices, before all substitutions.
Include the zero matrix for an empty test.
If the first conclusion does not hold, every such stack has kernel trace in \(h^{-1}\mathbb Z\).

### The largest reducing part satisfying the relations

For any sublist of the indicated rows, its whole kernel is obtained from at most \(m\) rows.
Indeed start at the full input of trace \(k\) and retain only rows that strictly reduce the kernel.
Until \(m\) reductions have occurred, (4) makes each drop at least \(1/h\), since a proper inclusion of projections has strictly smaller trace by faithfulness.
At \(m\) drops the kernel is zero.
Rows that do not reduce it remain redundant after further intersections.

Let \(p_j\) be the kernel projection for the rows of \(\mathcal R\) using right words of length through \(j\), \(0\le j\le m\).
In the affiliated module, the next kernel is obtained by requiring in addition that each letter and adjoint send the column into the preceding kernel.
This follows by splitting a nonempty right word at its last letter.
In particular equality at one step implies invariance and equality at every later step.
All traces belong to \(h^{-1}\mathbb Z\) by the selection argument.
If there is no equality in these \(m\) steps then \(p_m=0\).
Thus \(p=p_m\) satisfies
\[
                (I-p) A_i p=(I-p) A_i^* p=0\qquad(1\le i\le d).
\]
Taking adjoints gives the other off-diagonal zeros.
On \(p\) the letters and adjoints satisfy both unitarity equations, so the compressed operators are bounded unitaries, commuting there by the relations.
No domain intersection of unbounded ordinary products is used.

Within \(p\) consider the kernels of the pair differences \(A_i-A_j\).
Their projections commute by simultaneous spectral calculus for the commuting unitaries.
Every intersection has trace in \(h^{-1}\mathbb Z\), since one can select again from the entire list defining \(p\) together with these differences.
Every atom of the simultaneous partition therefore has trace in the same lattice by finite inclusion-exclusion.
There are at most \(m\) nonzero atoms.
On each such atom the partition of the letter indices by equal values has at most two classes.
Indeed \(A_1\) is the identity there, and two distinct classes different from its own would make all three factors of the last relation injective in the corner.
Their product cannot vanish on a nonzero corner.
We will use only equality within classes.

### A single small singular space

Take \(T_0\) to be the stack of at most \(m\) rows selected from \(\mathcal R\) alone for \(p\).
For a full kernel one may use just a zero block.
Choose \(M\) to be the padded \(M_{T_0}\) from (4).
We use the input algebra \(M_k(\mathcal N(G))\) embedded in the ambient tracial algebra.
When stacking outputs, sum the copies of \(\varphi\) and denote the resulting trace square norm again by \(\|\cdot\|_2\).
This gives \(1/k\) times the original summed trace on the corresponding Grams.

By expansion into at most eight words per row and (1),
\[
                         \|T_0 Q\|_2\le 8\sqrt m\, e^{-t}.
\]
Constant terms agree on \(Q\).
Put \(e=\mathbf1_{(0,e^{-t/2}]}(|T_0|)\), and let \(Q'\) be the intersection of \(Q\) with \(I-e\).
By dimension comparison and (4),
\[
         \varphi(Q-Q')\le\varphi(e)\le k^{-1}b_M(e^{-t/2}),\qquad
                   \|(I-p)Q'\|_2\le8\sqrt m\, e^{-t/2}.                \tag{5}
\]
Indeed outside \(p+e\) the modulus of \(T_0\) is at least \(e^{-t/2}\), and right multiplication by \(Q'\le Q\) does not increase the error norm.
This argument works in the extension since the bounded spectral projections of the original affiliated modulus are preserved.

For every word tested in (1), \(p w(A)\) acts by a unitary on \(p\) and vanishes on \(I-p\).
Thus
\[
       \|p w(B)Q'\|_2\ge\|pQ'\|_2-e^{-t}.
\]
The full squared norm of \(w(B)Q'\) is \(\varphi(Q')\).
Subtracting the squared norm on \(p\) costs at most
\(\|(I-p)Q'\|_2^2+2e^{-t}\), since both norms being compared are at most one.
We have proved the uniform estimate
\[
                       \|(I-p) w(B)Q'\|_2\le C_m e^{-t/2}.             \tag{6}
\]
It uses no norm bound on \(w(A)\) outside \(p\), and the same cut \(Q'\) works for every word.

### Remaining addresses

If \(p=0\), (5) already bounds the remaining trace.
Otherwise let \(l\le m\) be the number of nonzero atoms on \(p\).
For \(1\le r\le d\), set aside the addresses whose first \(r\) bits are constant or whose partition into equal bits there agrees with that of an atom on these indices.
Each partition allows at most two prefixes, and the total trace set aside is at most \(2(l+1)2^{-r}\).

For any other prefix choose for each atom \(j\) a pair \(i_j,i'_j\le r\) whose actual values coincide on the atom and whose ideal bits differ on this prefix.
Such a pair exists since the actual partition has at most two classes and otherwise would refine the two nonempty bit classes.
The product
\[
              W(X)=\prod_{j=1}^l(X_{i_j}-X_{i'_j})
\]
in atom order vanishes on \(p\) at the actual tuple.
The zero factor on each atom suffices, as every atom reduces the compressed letters.
Expanding into at most \(2^l\) words and using (1) on the \(p\)-part and (6) on its complement gives
\[
                             \|W(B)Q'\|_2\le C_m e^{-t/2}.
\]
For these chosen pairs let \(E\) be the sum of all the address projections with different bits in every pair.
There \(W(B)\) restricts to \(\pm(U_a-e_a)^l\) on each corner.
For \(0<s\le1\) the trace on \(E\) where the modulus is at most \(s^m\) is at most \(s\) by the Haar arc bound, since \(l\le m\).
Thus
\[
                  \|E Q'\|_2^2\le s+s^{-2m}\|W(B)Q'\|_2^2
                                    \le C_m e^{-t/(2m+1)}
\]
on putting \(s=e^{-t/(2m+1)}\).
This uses the spectral lower bound on the rest of \(E\), followed by compression by \(Q'\).
The at most \(r^{2m}\) choices of pairs give projections covering all addresses outside the set put aside.
Sum the trace bounds and take \(r=\min(d,1+\lfloor t\rfloor)\), for which \(2^{-r}\le 2^{-d}+2^{-t}\).
Adding back (5) proves (2).

The function \(\beta\) is nonincreasing by the nested tests.
Integration gives (3) by the substitution \(u=e^{-t/2}\) and integrability of the last term of (2).
It also bounds \(T\beta(T)\).
For \(h=1\) any nonintegral kernel trace of a finite integral matrix is a failure of complex strong Atiyah on that torsion-free group, yielding the last implication by C1114.
No claim of such a failure is made.

## Current assessment

[Selected decision](#decision-reviewed-joint-rational-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:51 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The bounded-format rank alternative, the one-matrix estimate (2) for common inputs, the integral comparison (3) and their implications for torsion-free groups. |
| argument | [Argument](#argument) | Kernel selection by graph equations, stabilization of the invariant module, one positive singular cut and comparison of ideal words on the complement of the reducing part. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph construction (3) and comparison (1) for relative inverses in finite rational expressions. |
| dependency | [C1362](Yin_C_A1362_v1.md#decision-reviewed-address-bound) | Dimension subtraction by the two graph matrices in (6) and use of fixed templates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A fractional nullity over a torsion-free group would supply an integral divergent matrix on a torsion-free group. |
| support | [C2783](Yin_C_A2783_v1.md#row-partitions-for-list-ii) | Row partition idea for short products with an input that need not reduce the ideal tuple. |

### Decision reviewed-joint-rational-words

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:55 |
| status | proved |
| reason | I use the finite formats with fixed rational scalars, as in R2770. The whole ideal tuple is tested on one common projection, with one positive singular count chosen before that projection and the accuracy. A small residual for a single prescribed trajectory does not supply these comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The bounded-format rank alternative, the one-matrix estimate (2) for common inputs, the integral comparison (3) and their implications for torsion-free groups. |
| argument | [Argument](#argument) | Kernel selection by graph equations, stabilization of the invariant module, one positive singular cut and comparison of ideal words on the complement of the reducing part. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph construction (3) and comparison (1) for relative inverses in finite rational expressions. |
| dependency | [C1362](Yin_C_A1362_v1.md#decision-reviewed-address-bound) | Dimension subtraction by the two graph matrices in (6) and use of fixed templates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | A fractional nullity over a torsion-free group would supply an integral divergent matrix on a torsion-free group. |
| support | [C2783](Yin_C_A2783_v1.md#row-partitions-for-list-ii) | Row partition idea for short products with an input that need not reduce the ideal tuple. |
| review | [R2770](../audits/reviews/Yin_R_A2770_v1.md#finding) | Independent review of the full statement and proof, including kernel selection, the amplified trace factors and the scope of C1114. |
