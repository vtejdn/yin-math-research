---
author: Yin
---

# Testing the entire system of geometric sums after changing the comparison operators

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) from [C2619](Yin_C_A2619_v1.md#statement).
That measured construction uses one equation to select the clock inputs.
Here I keep this equation and allow a new scalar left factor in front of the geometric sums.
I test the logarithm of the **whole** bounded system, without asking for accurate readings at intermediate stages or prescribing the spaces on which the residual must be small.
Distinct factors can also be used if their separate equations are retained.

## Statement

Use left convolution of any discrete group \(G\) with the regular trace summed on matrix diagonals.
Use \(\mathcal P\) for the logarithmic integral of positive singular values omitting the kernel.
As in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), write \(\mathscr L\) for the affiliated ring with integrable positive logarithm and \(\ell\) for the full logarithm, equal to \(-\infty\) in the presence of a kernel on a square.
Subscripts on these symbols indicate a subgroup when needed.
The empty square has logarithm zero.

Assume \(J\rtimes\langle V\rangle\le G\) with \(V\) generating a copy of \(\mathbb Z\).
Fix \(m\ge2\) and write
\[
             L(g)=\sum_{j=0}^{m-1}g^j .
\]
For \(1\le i\le r\), take arbitrary scalar affiliated operators \(F_i\) over \(G\).
Use the calls and associated equations
\[
               W_i(a)=F_i L(Va),\qquad D_i=F_i L(V)-1
                       \qquad(a\in J).                                  \tag{1}
\]
Take an \(n\)-square matrix \(T\), \(n\ge1\), given by a polynomial expression in finitely many of the \(W_i(a)\) with coefficients in \(\mathscr L_J\), in the indicated order.
Only the calls themselves may occur as variables, without their adjoints or inverses.
The call \(W_i(a^{-1})\) is allowed.
Require that replacing every call by one gives a matrix \(T_*\) with
\[
                               \ell(T_*)>-\infty .                      \tag{2}
\]

Use bounded integral systems for \(T,D_i\) with their own auxiliary variables.
Precisely, let
\[
 M=\begin{pmatrix}M_{11}&M_{12}\\M_{21}&K_0\end{pmatrix},\qquad
 C_i=\begin{pmatrix}c_i&b_i\\a_i&K_i\end{pmatrix}
\]
be square matrices over \(\mathbb ZG\) with the \(K_j\) square invertible over the affiliated algebra, \(M_{11}\) of size \(n\) and \(c_i\) scalar.
Their Schur complements at \(K_0,K_i\) are respectively \(T,D_i\).
One can also take nonzero integer multiples of each indicated Schur complement, with absolute multiplier at least one.
Form the rectangular \(B\) by using \(M\) once and adding one copy of each \(C_i\) on each of the \(n\) original input coordinates.
The corresponding input is shared, all auxiliary variables and all output rows are separate.
Take also the bounded integral square
\[
                        Y=\begin{pmatrix}I&B\\B^*&0\end{pmatrix}.
\]
The following alternatives concern the actual regular representation.

* If any \(D_i\) is injective, then \(B,Y\) are injective and for every such \(i\),
  \[
       \tfrac12\mathcal P(Y)=\mathcal P(B)
       \ \ge\ n\mathcal P(C_i)+\mathcal P(K_0)
                         +n\sum_{j\ne i}\mathcal P(K_j).                 \tag{3}
  \]
* If all \(D_i=0\), then \(B,Y\) are injective and
  \[
       \tfrac12\mathcal P(Y)=\mathcal P(B)
       \ \ge\ \ell(T_*)+\mathcal P(K_0)
                          +n\sum_j\mathcal P(K_j).                      \tag{4}
  \]
* Otherwise some integral \(C_i\) has nullity strictly between zero and one.
  For torsion-free \(G\) this already implies an individual counterexample to both torsion-free bounds of A0006 by [C1114](Yin_C_A1114_v1.md#statement), possibly on a different group.

### Consequences for the clock

Pad the instruction list of C2619 with an identity at time zero in every color and use the indicator of that time in its stack.
All the counts of that claim still apply.
Use the replacements (1) with the clock shift \(V\), the time shift \(S\in J\), and all coefficients outside the calls in \(\mathscr L_J\).
Keep the indicated evaluation of the time lists, including inverse labels read by their own calls, and keep the identity as the instruction at time zero.
The address operations can be changed within the data coefficients, independently of the clock.
More generally it is enough that after all calls are set to one the time selector is the identity and the time-zero instructions remain identities.
Then \(n=16\) and
\[
                                \ell(T_*)=\log 5 .                      \tag{5}
\]
For a single common left factor this uses just the one added equation per input in C2619.
For independent factors, repeating that equation once per factor in the original measured system preserves its small subspaces.

In particular, suppose every \(C_i\) is over the virtually abelian clock of C2619 and \(\mathcal P(K_0)\ge0\).
Then \(Y\) is injective with **nonnegative** logarithm.
This includes rational substitutions for the two marks using actual inverses over the clock alone, with integral auxiliary systems for the calls and with the other main auxiliary pivots of nonnegative logarithm as specified below.
There is no sign or rank hypothesis on the data group.

In general, at bounded sizes and coefficient sums with (5), unbounded negative logarithms for the bounded systems in this construction force either the rank failure above or unbounded negative logarithms on the listed **smaller integral squares**.
This conclusion includes the auxiliary equations.
It does not rule out a construction omitting the equations \(D_i\), changing the common factor between a call and its test, or allowing different dependence on \(V\) in the rest of the system.

## Argument

### Keeping a square submatrix

Affiliated elimination gives \(\nu(C_i)=\nu(D_i)\), with \(\nu\) denoting kernel dimension, since the auxiliary variables are uniquely determined there.
This is the dimension comparison of [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), or follows by the two invertible affiliated block shears.
In particular, if some \(D_i\ne0\) and none is injective, faithfulness gives \(0<\nu(C_i)<1\).
This gives a complex rank failure for an integral group matrix.
The torsion-free consequence is the final implication of C1114.

For an injective \(D_i\), keep the \(n\) complete copies of \(C_i\), and from all the other systems keep only their auxiliary rows.
The result is a square submatrix \(B_0\) on every input column.
With the selected equations first, it is block lower triangular with the \(C_i\) on the first diagonal positions and then \(K_0\) and the copies of \(K_j,\ j\ne i\).
This is injective by successive solution over the affiliated algebra.
If the right side of (3) is finite, all these diagonal blocks are units in \(\mathscr L\) by C513.
Elimination with shears over \(\mathscr L\), whose logarithms are zero, gives \(\mathcal P(B_0)\) equal to the right side.
If the right side is \(-\infty\), no lower estimate is needed.

In either case \(B^*B\ge B_0^*B_0\).
This gives injectivity and \(\mathcal P(B)\ge\mathcal P(B_0)\) by operator monotonicity of the logarithm after adding \(\epsilon I\) and then taking \(\epsilon\downarrow0\).
The Schur complement of \(Y\) at the identity is \(-B^*B\), giving the asserted injectivity and identity for the logarithms by bounded shears.
This argument also applies to the square selected below.

### When all the extra equations vanish after elimination

Suppose \(D_i=0\) for each \(i\).
The polynomial \(L(V)\) is a unit of \(\mathscr L\) with logarithm zero by
\[
                  L(V)=(1-V^m)(1-V)^{-1}
\]
and the circle integral for the two infinite-order group elements.
It follows directly from (1) that **every** call has become
\[
                         L(V)^{-1} L(Va) .                              \tag{6}
\]
Even if the original realizations used other labels in \(G\), the new expressions lie over \(J\rtimes\langle V\rangle\).

Write a new square for \(T\) using (6).
Use an auxiliary variable for each operation, with identity on that variable except when solving \(L(V)w=L(Va)v\), where \(v\) is the argument of the call and \(w\) the new output.
The auxiliary part is block triangular with logarithm zero.
The whole matrix is a polynomial of nonnegative \(V\)-degree over \(\mathscr L_J\) because \(a\in J\) and moving \(V\) across a coefficient acts by conjugation.
Its constant coefficient has identity auxiliary diagonal and Schur complement \(T_*\), since both copies of \(L\) in each solving equation have constant coefficient one.
It is a unit in the logarithmic ring by (2).
By [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), its logarithm is a lower bound for that of the polynomial matrix.
Eliminating the new auxiliary variables at the actual \(V\) thus gives
\[
                                  \ell(T)\ge\ell(T_*).
\]
Here the new system serves only to estimate \(T\).
The pivots in the original bounded equations still count.

Keep \(M\) and just the auxiliary rows of all the \(C_j\) in \(B\).
This gives a block lower triangular square with diagonal \(M\) and the copies of the \(K_j\), injective by the Schur comparison for \(M\).
When the right side of (4) is finite the original pivots are units in \(\mathscr L\), so
\[
                 \ell(M)\ge\ell(T)+\ell(K_0).
\]
Indeed the Schur complement is \(T\) up to the allowed integer scaling with nonnegative logarithmic contribution.
The same submatrix argument proves (4).

### The value of the stack and integrality of its systems

Recall the labels in [C2619](Yin_C_A2619_v1.md#group-labels-at-the-different-times).
The free letters \(a,b\), stable letter \(h\) and data \(g_j\) obey
\[
                   h a^j b a^{-j} h^{-1}=g_j a^j b a^{-j}.
\]
Thus setting the calls to one in the list word gives \(h b h^{-1} b^{-1}=g_0\).
The selector \((g_0-1)(z-1)^{-1}\) obtained for a Boolean list is one for a selected time zero and zero otherwise.
These are identities in the affiliated algebra since \(z\) has infinite order.
The selectors multiply the other expressions, so an unused branch contributes zero even with coefficients in the logarithmic ring.
Make the inserted identity a separate instruction type, with identity instructions on all three registers of each color.
The start indicator \(P_*\) and \(Q_*=S^{-1}P_* S\) now both give the identity when all calls are one.

For clarity the resulting matrix has the form
\[
           T_*=
           \begin{pmatrix}
              0 & (e^* S^{1-m})_{\nu=1}^5\\
              (e)_{\nu=1}^5 & \displaystyle\bigoplus_{\nu=1}^5 I_3
           \end{pmatrix},\qquad e=(1,0,0)^{\mathsf T}.
\]
Its Schur complement is \(-5S^{1-m}\), proving (5).
Before substitution the extra initial step leaves every ordered product unchanged.
The clock is made at the new length, still \(O((1+d)^2)\) for address length \(d\) in C2619.
The dimension factor from (1) there still has order \(m^{-3}\).
Extra copies of the same equation vanish on the original lifted space and cannot create a kernel.
They have fixed count for the fixed list of calls.

The original clock has free abelian lamps and two commuting shifts \(V,S\), both acting by permutations of order dividing \(m\).
Its subgroup generated by the lamps and \(V^m,S^m\) is free abelian of finite index.
The whole clock is torsion-free by projection to the two shifts.
For the height decomposition take \(J\) to include the data and the clock with \(V\)-exponent zero.
Thus the assertions cover the given choices with no restrictions on the data group beyond the specified expression and pivot conditions.

For integral matrices over this clock the ranks are integers by [C1393 (2)](Yin_C_A1393_v1.md#the-integral-range).
Also every injective integral square has nonnegative logarithm.
Use the finite coset matrix over the free abelian subgroup with trace divided by the index, as in [C134](Yin_C_A0134_v1.md#finite-coset-matrices).
The ordinary determinant after Fourier transform is a nonzero integral Laurent polynomial by injectivity.
Its mean logarithm is nonnegative by the one-variable circle formula applied successively, retaining the leading coefficient in each variable and ending at a nonzero integer.
In detail zeros of the nonzero leading polynomials are null by induction and Fubini.
The positive logarithm is bounded, so the resulting lower bound also proves integrability of the negative part.
The sum of logarithms of fiber singular values equals that logarithm almost everywhere.
This proves the asserted sign and applies to the \(K_i\) for \(i\ge1\) and every injective \(C_i\) over the clock.
Thus (3) or (4) gives the sign for \(Y\) if \(\mathcal P(K_0)\ge0\).

For example use \(F_i=q_i L(V)^* p_i\) for any rational expressions in the clock labels with actual inverses, and use such an expression unchanged in the corresponding test.
Write each such scalar operation by a separate system with its own auxiliary variables as in [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison).
Adjoints within \(F_i\) are permitted.
For a sum take both systems, for a product use an intermediate variable, and for inversion move the prescribed output into the equations for the old input.
The old pivot together with the invertible Schur complement gives an affiliated invertible new pivot.
Clearing denominators in individual equations, including the output equation, gives integral systems as in the statement.
The pivots for these clock expressions therefore have nonnegative logarithms.
In the rest of the main system one can use integral data operations as well as inverses with nonnegative logarithm on their actual integral auxiliary blocks.
For \(L(Va)\) the formula with \(1-(Va)^m\) and the inverse of \(1-Va\) keeps the number of terms fixed and contributes a pivot of logarithm zero by infinite order.
The same holds for \(z-1\).
Combining the separate occurrences gives a block triangular main auxiliary part with just the individual auxiliary pivots and identity blocks, allowing row scalings by integers.
These choices give the stated condition on \(K_0\).
The order and coefficient sums are bounded at fixed formulas with bounded numbers and sizes of coefficients, taking group powers as individual labels.

Finally if the systems have bounded sizes and coefficient sums, the number of terms and their multiplicities on the right in (3)–(4) are bounded.
All the squares there are smaller than \(Y\), with bounded coefficient sums by the actual construction of \(B\).
In the absence of the rank alternative, unbounded loss on \(Y\) therefore forces unbounded loss on such squares.
For uniformity over arbitrary group labels one can take a subsequence of a fixed shape and coefficient pattern by finiteness of the integral choices.
No upper estimate for the discarded part of the output is used.

## Current assessment

[Selected decision](#decision-reviewed-geometric-guard)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full system with common or separate tested factors, the rank alternative, the identity specialization of the clock and the smaller squares carrying any remaining loss. |
| argument | [Argument](#argument) | Row selections, elimination at nonnegative height, evaluation of the initial instructions and the virtually abelian clock calculation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, shears, multiplicativity, subgroup restriction and constant coefficient inequality. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Clock group, original extra equations, the list words, selectors and cut stack. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Kernel dimensions for actual auxiliary solves. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The conditional implication from a nonintegral complex nullity in a torsion-free group. |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Integer ranks on the torsion-free virtually abelian clock group. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset matrices and the trace factor. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Pattern for the individual auxiliary systems, also explained here. |

### Decision reviewed-geometric-guard

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:31 |
| status | proved |
| reason | One full tested equation per original input selects the smaller injective square when that test is injective. Otherwise the zero tests give a common height calculation or a separate nonintegral nullity. The sign application retains the specified time-zero value and auxiliary costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The full system with common or separate tested factors, the rank alternative, the identity specialization of the clock and the smaller squares carrying any remaining loss. |
| argument | [Argument](#argument) | Row selections, elimination at nonnegative height, evaluation of the initial instructions and the virtually abelian clock calculation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, shears, multiplicativity, subgroup restriction and constant coefficient inequality. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Clock group, original extra equations, the list words, selectors and cut stack. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Kernel dimensions for actual auxiliary solves. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The conditional implication from a nonintegral complex nullity in a torsion-free group. |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | Integer ranks on the torsion-free virtually abelian clock group. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Finite coset matrices and the trace factor. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Pattern for the individual auxiliary systems, also explained here. |
| review | [R2604](../audits/reviews/Yin_R_A2604_v1.md#finding) | Independent isolated review of all three alternatives, the time-zero stack, the virtually abelian clock and bounded-complexity conclusion. |
