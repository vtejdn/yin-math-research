---
author: Yin
---

# Exact matrix tests using a group involution and one conjugate in the group ring

One group involution and its conjugate by a selfadjoint unitary suffice to copy the small singular values of an arbitrary group-ring matrix.
A further commuting group involution selects one copy, with the exact lattice of kernel dimensions on an extension with bounded torsion.
The same tests detect membership of the kernel projection in the original division closure.
For integral entries the conjugating unitary has dyadic rational coefficients and the necessary torsion bound grows only linearly in the matrix size at bounded row and column sums.

I obtained the construction on 26 December 2026 UTC for Yin's [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The [matrix units in C138](Yin_C_A0138_v1.md#encoding-the-input-columns) use a cylinder in the full binary shift.
Here a finite normal elementary abelian group and a single permutation of its characters give the required signs and trace.

## Statement

Let \(G\) be a countable discrete group and \(X\in M_k(\mathbb CG)\), \(k\ge1\).
Use left convolution, trace \(\mathrm t\) summed on matrix diagonals, \(\nu\) for the trace of the kernel projection and \(\mathcal P\) for the logarithmic integral over positive singular values.
Write \(D_G\) for the division closure of \(\mathbb CG\) in the affiliated algebra \(U_G\).

There exist a power of two \(m\ge4\), a real number \(\lambda>0\) with \(\|X\|\le\lambda/2\) and a power of two \(D\) with
\[
                          4km\le D<8km .
\]
Take an elementary abelian group \(E\) of order \(D\) and a cyclic action on it transitive on its nonidentity elements.
Put
\[
             L=E\rtimes\mathbb Z,\qquad J=G\times L
\]
using that action.
There are distinct nonidentity \(g,h\in E\) and a selfadjoint unitary \(U\in\mathbb CJ\).
With the scalar group trace \(\tau\), define
\[
 \begin{aligned}
           P&=(1+g)/2,\qquad R=P(1+h)/2,\qquad Q=U P U,\\
           T&=P+Q-1=(g+U g U)/2,\qquad C=1-R+RQR .
 \end{aligned}
\]
For every bounded Borel function \(f\) on \([0,1]\),
\[
 \begin{aligned}
  \tau f(|T|)&=(1-4k/D) f(1)+\tfrac4D\,\mathrm t f(|X|/\lambda),\\
  \tau f(C)&=(1-k/D) f(1)+\tfrac1D\,\mathrm t f(X^*X/\lambda^2).       \tag{1}
 \end{aligned}
\]
In particular
\[
 \begin{gathered}
            D\nu(C)=D\nu(T)/4=\nu(X),\\
       D\mathcal P(C)/2=D\mathcal P(T)/4
                      =\mathcal P(X)-(k-\nu(X))\log\lambda,          \tag{2}\\
       p_{\ker C}\in D_J
        \quad\Longleftrightarrow\quad p_{\ker T}\in D_J
        \quad\Longleftrightarrow\quad p_{\ker X}\in M_k(D_G).         \tag{3}
 \end{gathered}
\]
The two projections \(P,Q\) both have trace \(1/2\), and \(\tau R=1/4\).
When \(G\) is torsion-free all torsion in \(J\) lies in \(E\).
Thus the usual lattice \(D^{-1}\mathbb Z\) for \(C\) tests the integer lattice for \(X\) without any extra divisibility assumption.

For integral \(X\) let \(b\ge1\) be an integer bounding the absolute coefficient sum in every row and every column.
One can take \(m\) to be the least power of two at least \(4b\) and \(\lambda=m/2\).
Then
\[
       Dm\, U,\quad Dm^2\,T,\quad Dm^2\, C\in\mathbb ZJ,\qquad
       \|T\|_{\ell^1}\le1+2k(1+m^2),\quad
       \|C\|_{\ell^1}\le1+k(1+m^2).                                 \tag{4}
\]
The action, \(g,h\) and all parameters in these bounds can be fixed using just \(k,b\).
The unitary \(U\) may vary with \(X\).
The integral scaling of a scalar output \(Y\) adds \((1-\nu(Y))\log(Dm^2)\) to its omitted-zero logarithm when using the scale \(Dm^2\).

In particular, for finitely generated torsion-free \(G\), the integrality in A0001 on this group is equivalent to the lattice test for all the \(C\) just constructed over complex coefficients.
Complete deletion in [A0003 (1)](../tasks/Yin_T_A0003_v3.md#contract) is equivalent to either scalar kernel test in (3) on the same family, by [C137](Yin_C_A0137_v1.md#the-number-of-auxiliary-vectors).
Square matrices suffice there by using \(X^*X\) for a rectangular input.
For A0006, individual determinant class or uniform lower bounds at fixed complexity on the original matrices are equivalent to the corresponding tests on their integral outputs in (4), by (2).
For the uniform assertion, \(b\) may be taken to be the total input bound, and conversely that row bound gives total bound \(kb\).
The tests concern these specified outputs in groups with torsion.
They do not require the corresponding assertions for arbitrary matrices in the extensions.

## Argument

### Writing a contraction as a corner

First consider integral \(X\).
Use a bipartite graph on row and column indices, with one signed and labeled edge per unit of coefficient magnitude.
Its edges are a union of \(b\) matchings.
Indeed add dummy edges to fill all degrees to \(b\), pairing the equal total deficits of the two sides.
In the resulting regular multigraph each set of rows has at least as many neighbors by counting its incident edges.
A maximum matching must cover the rows, since otherwise the alternating paths from unmatched rows either give an augmentation or reach fewer columns than rows, contradicting this count.
Remove a perfect matching, iterate and discard the dummy edges.

Each matching gives a partial monomial matrix.
Complete its permutation, retaining the assigned signed group entries and using opposite signs on the added entries in two completions.
Their mean is the partial matrix.
Appending cancelling pairs of unitary matrices gives a list of \(m\) monomial unitaries \(V_i\) with entries signed group letters or zero, with
\[
                    \frac1m\sum_{i=1}^m V_i=X/\lambda,
                    \qquad\|X\|\le b\le\lambda/2 .
\]
For complex coefficients choose \(b\) to bound the number of group terms in every row and column, again at least one, and choose \(a\ge1\) bounding all coefficient moduli.
Repeat the construction on \(X/a\), using the fact that any point of the closed unit disk is the mean of two unimodular numbers on each occupied edge.
Use \(\lambda=am/2\).
In both cases the stated norm bound follows by summing the norms of the \(b\) partial matrices.

Put \(d=2k,\ N=dm\), and let \(W_m\) be the real orthogonal matrix obtained by taking tensor powers of
\(\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)/\sqrt2\).
Let \(I_0\) include the first \(d\) coordinates of the \(N\) coordinates.
Use
\[
       B=(W_m^*\otimes I_d)
          \operatorname{diag}_{i=1}^m
                   \begin{pmatrix}0&V_i\\V_i^*&0\end{pmatrix}
          (W_m\otimes I_d).
\]
It is a selfadjoint unitary with
\[
          I_0^* B I_0 = A=
               \frac1\lambda\begin{pmatrix}0&X\\X^*&0\end{pmatrix},
               \qquad\|A\|\le1/2 .                                  \tag{5}
\]
In the integral case \(m B\) has integral coefficients.
Every row and column of \(B\) has coefficient sum in absolute value at most \(m\), since each \(d\)-square block is a signed sum of the \(m\) middle blocks divided by \(m\).

### Selecting the signs

Take the least power \(D\) of two at least \(2N\).
For completeness, in a splitting field of \(x^D-x\) over the binary field, its \(D\) distinct roots form a field since powering by \(D\) preserves addition and multiplication.
Use its additive group for \(E\).
Its nonzero elements form a cyclic multiplicative group.
Indeed in a finite abelian group the exponent is attained as an element order by combining elements of maximal prime-power orders for each prime.
Here every element is a root of the polynomial for that exponent, so it is at least the group order.
Take the generator \(s\) of \(\mathbb Z\) to act by multiplication by a field generator of order \(D-1\).
Each power \(s^j\), \(1\le j<D-1\), has difference from the identity invertible as an additive map on \(E\).
Consequently it fixes no nontrivial character, so the nontrivial characters are a single orbit.

Choose distinct \(g,h\ne1\) in \(E\), in multiplicative group notation for the group ring.
They are linearly independent over the binary field in the additive model.
Each pair of signs on them occurs \(D/4\) times among the characters.
Choose \(N\) distinct nontrivial characters, the first \(k\) with signs \((+,-)\), the next \(k\) with \((+,+)\), and all others with negative first sign.
There are enough since \(D/4-1\ge k\) and \(D/2\ge N\).

Let \(e\) be the character projection of the first of these characters, the sum of its signed group elements divided by \(D\).
Choose powers \(s^{l_i}\) transporting \(e\) to the indicated projections for \(1\le i\le N\).
Then \(e_{ij}=s^{l_i}e s^{-l_j}\) are matrix units with \(\tau(e_{ii})=1/D\) and coefficient norm one.
Write \(\Phi\) for the corresponding copy of matrices over \(\mathcal N(G)\) and \(f_0=\Phi(I_N)\).
The group \(G\) is a direct factor, so \(\tau\Phi=\mathrm t/D\).
The map is a normal unital inclusion into the corner with identity \(f_0\).
Use
\[
                        U=1-f_0+\Phi(B).
\]
On that corner \(P\) is the copy of \(P_0=I_0 I_0^*\) and \(R\) selects just the second \(k\) coordinates.
On the complement \(Q=P\), so \(T=g\) there and \(C\) is one.

In this description \(T=g+\Phi(BP_0B-P_0)\), while \(C\) is one plus the copy of the compression of \(BP_0B-P_0\) to those second \(k\) coordinates, extended by zero.
Each occurrence of a matrix unit costs at most one in coefficient norm and a denominator \(D\).
The matrix \(BP_0B\) is the sum of \(2k\) outer products of columns and rows, each costing at most \(m^2\).
For the restriction to the second \(k\) coordinates only the first \(k\) intermediate indices contribute by (5).
This gives (4), including the denominator \(Dm\) for \(U\).

### The singular laws

Inside the corner \(C\) is \(X^*X/\lambda^2\) on the second \(k\) coordinates and the identity elsewhere, by (5).
For \(T\) put \(S_0=B I_0\) and \(Z=(I_0,S_0)\).
The matrix
\[
              Z^*Z=\begin{pmatrix}I&A\\A&I\end{pmatrix}
\]
is bounded below by \(I/2\).
On the range of \(Z\), the operator \(P_0+BP_0B-I\) intertwines by \(Z\) with
\[
                             \begin{pmatrix}0&A\\A&0\end{pmatrix}.
\]
This follows by applying it first to \(I_0\) and then to \(S_0\).
The displayed matrix commutes with \(Z^*Z\), so the polar isometry of \(Z\) gives the same intertwining.
The operator is minus the identity on the orthogonal complement of this range within the corner.
Now \(|A|\) has the two diagonal blocks \(|X^*|/\lambda\) and \(|X|/\lambda\), of equal laws by polar decomposition and equality of the kernel traces for square matrices.
This proves (1), and integration off zero yields (2).

### Division closures

Let \(p_X=p_{\ker X}\).
When \(p_X\in M_k(D_G)\),
\[
                p_{\ker X^*}=I-X(X^*X+p_X)^{-1}X^*
\]
also has entries there by [matrix inverse closure in C132](Yin_C_A0132_v1.md#argument) and polar decomposition.
Thus \(p_A=p_{\ker A}\) has entries there.
The kernel projection of the matrix defining \(T\) on the corner is
\[
                    I_0 p_A I_0^*+S_0 p_A S_0^* .
\]
Indeed \(Z^*Z\) is the identity on the two copies of \(p_A\) and the two displayed projections are orthogonal since \(A p_A=0\).
Its compression by \(I_0\) is \(p_A\).
For \(C\) the matrix projection is just \(p_X\) on the selected block and zero elsewhere.
The copies of these two projections therefore lie in \(D_J\), using actual subgroup inclusion and the matrix units in the group ring.

Conversely, from either kernel projection in \(D_J\) the matrix units give \(e (p_X)_{ij}\in D_J\) for every \(i,j\).
Take the normal finite-index subgroup
\[
                        J_0=G\times\langle s^{D-1}\rangle .
\]
In the [finite coset expansion of C1900](Yin_C_A1900_v1.md#a-minimal-set-of-cosets) each coefficient of an element of \(D_J\) lies in \(D_{J_0}\).
This uses only the first block column argument and no coverage hypothesis.
The coefficient of \(e (p_X)_{ij}\) at the identity coset is \((p_X)_{ij}/D\), since \(E\cap J_0\) is trivial.
By [central specialization in C132](Yin_C_A0132_v1.md#argument), \(D_{J_0}\cap U_G=D_G\).
This proves (3).
Finally \(J/E=G\times\mathbb Z\), proving the assertion on torsion.

### A divergent logarithm of two conjugate involutions

For the positive injective scalar in [C1114 (1)](Yin_C_A1114_v1.md#statement) take \(k=1\).
It follows from (1) that \(T\) and \(C\) are injective, and for some \(c>0\) both have positive singular mass at least \(c t^{-1+10^{-10}}\) below \(e^{-t}\) for all sufficiently large \(t\).
The same holds after the integral scaling in (4), since it only adds a fixed translation to the logarithmic threshold.
In particular the unitary \(g U g U\) has no atom at \(-1\), but
\[
                       \tau\log|1+g U g U|=-\infty .
\]
Indeed \(1+g U g U=2gT\).
The ambient group may still be finitely presented with all finite subgroups elementary abelian of exponent dividing two.
The finite group \(E\) with the cyclic action has a finite presentation for its semidirect product with \(\mathbb Z\), and the direct product with the group in C1114 preserves the asserted torsion condition by projection to the two factors.
This example precludes controlling the logarithm just from the two involution identities and dyadic coefficients.
It makes no assertion of a divergent logarithm for a torsion-free input.

## Current assessment

[Selected decision](#decision-reviewed-conjugate-involutions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:51 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two exact laws, lattice, recovery and logarithm identities, complexity bounds and consequences for the three original tests. |
| argument | [Argument](#argument) | Matchings, compressed selfadjoint unitary, character signs, spectral calculation, descent and the divergent example. |
| dependency | [C138](Yin_C_A0138_v1.md#decision-periodic-scalar-test) | Matrix-unit encoding to compare with the finite normal group used here. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Complete deletion and the criterion by all group-ring matrix kernel projections. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inverse closure, the cokernel formula and descent to the constant algebra from a central cyclic extension. |
| dependency | [C1900](Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | Finite-index coefficients of the actual division closure without assuming coverage. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The unconditional injective positive scalar input, its tail (1), finite presentation and the torsion of its group. |

### Decision reviewed-conjugate-involutions

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:55 |
| status | proved |
| reason | I accept (1)–(4) and the example after R1872 checked both normalizations, the two directions of rational recovery, the lattice and the coefficients. The reduction keeps track of torsion introduced by the finite normal group and does not settle the torsion-free questions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two exact laws, lattice, recovery and logarithm identities, complexity bounds and consequences for the three original tests. |
| argument | [Argument](#argument) | Matchings, compressed selfadjoint unitary, character signs, spectral calculation, descent and the divergent example. |
| dependency | [C138](Yin_C_A0138_v1.md#decision-periodic-scalar-test) | Matrix-unit encoding to compare with the finite normal group used here. |
| dependency | [C137](Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Complete deletion and the criterion by all group-ring matrix kernel projections. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inverse closure, the cokernel formula and descent to the constant algebra from a central cyclic extension. |
| dependency | [C1900](Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | Finite-index coefficients of the actual division closure without assuming coverage. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The unconditional injective positive scalar input, its tail (1), finite presentation and the torsion of its group. |
| review | [R1872](../audits/reviews/Yin_R_A1872_v1.md#finding) | Independent review of the construction, calculations and applications, with attributions for the elementary ingredients. |
