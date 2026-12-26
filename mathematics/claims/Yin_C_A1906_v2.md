---
author: Yin
---

# Torsion-free lifts of the two marker computations have a uniform determinant bound

For the fixed rational formulas below, no torsion-free lift of the letters in the [injective template of C1114](Yin_C_A1114_v1.md#an-injective-template) can retain its divergent logarithm.
Even the stack without any of the four first-return tests gives a uniform bound.
There is no need to keep direct products, commuting markers or a cyclic permutation of the lifted markers.
Occurrences of the same group letter can have different lifts before taking the final Gram matrix.

A delegated researcher for Yin analyzed the address and list formulas and obtained the constant-term calculation for a commuting specialization on 26 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I use the height of the second column shift to remove the commutation assumptions.
One inverse in the first power computation can be reversed at a bounded logarithmic cost, causing every second marker to vanish at height zero.
A separate height on the remaining subgroup suffices for the address calculation.

This version revises the [column calculation of v1](Yin_C_A1906_v1.md#the-column-shift) by treating the second power inverse in its own height.
The conclusion and the cost in (8) are unchanged.

## Statement

Use countable discrete groups, left convolution and the group trace summed on matrix diagonals.
For an affiliated square matrix \(X\) with integrable \(\log^+|X|\) write \(\ell(X)\) for its full logarithmic determinant, equal to \(-\infty\) in the presence of a nonzero kernel.
For bounded injective \(X\) this equals the omitted-zero logarithm \(\mathcal P(X)\).
Write \(\mathscr L\) for the ring of affiliated operators with integrable positive logarithm.
We use [C513, the logarithmic ring and (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for multiplicativity, block shears, the criterion for being a unit of \(\mathscr L\) and comparison with the constant coefficient in a cyclic extension.
These facts apply in all matrix sizes and require no rank hypothesis.
Subgroup inclusions preserve the regular laws by right-coset decomposition.

### Reference labels and their lifts

Use the following reference group for the labels, allowing torsion in that group.

1. The data group \(H\) contains a subgroup \(H_b\times\langle z\rangle\) with \(z\) of infinite order.
   Put the fixed address letters and any other fixed data letters in \(H_b\).
   The letters for the second family of lists may be arbitrary elements of \(H\).
2. The time group is \(K_t\rtimes F(S,\sigma)\), with \(S,\sigma\) the two free generators.
   Take a group letter \(u_t\in K_t\) and put \(Z=(1+u_t)/2\).
3. The second marker group is \(K_1\rtimes\mathbb Z^2\), with commuting generators \(V_1,\rho\) of the acting group.
   Take \(u_{00}\ne1\) in \(K_1\) and put \(p_{00}=(1+u_{00})/2\).
4. The first marker group is \(K_0\rtimes\langle V_0\rangle\), with \(V_0\) of infinite order.
   Take \(r\ne1\) in \(K_0\) and put \(p_0=(1+r)/2\).

Let the reference group be the direct product of these four groups.
At the first address require \(a,b\in H_b\) with
\[
                            b^{-1}aba\ne1 .                         \tag{1}
\]
The two canonical generators of \(C_2*C_2\) satisfy (1) by reduced words.
The periods \(b_0,b_1\) and the length \(T\) in the formulas are arbitrary positive integers.
For the original choice \(b_1\) is the number of time sites, \(b_0=\lceil\log_2(2b_1)\rceil\), and \(T\) is the order of the permutation induced by \(S\) on the time sites.
See [C491, the time strings](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) and [the two marker shifts](Yin_C_A0491_v1.md#reading-the-addresses-with-two-additional-cyclic-shifts).
The [two list constructions of C1114](Yin_C_A1114_v1.md#groups-and-word-problems) embed the data group containing the fixed addresses and \(z\) by HNN normal form.
The resulting stable letters used to read lists need not commute with \(z\).

Take any torsion-free group \(\Gamma\) with a homomorphism to this reference group whose image contains the labels used.
For example one may take a free group on those labels.
In the formulas for the stack below, substitute a preimage for each group letter, including signed letters and the indicated long powers as single labels.
More precisely, expand repeated subexpressions as separate copies, pushing adjoints through expressions to the leaves.
At each group leaf one may choose its own preimage of that signed label, leaving rational scalars, identities and all algebraic operations unchanged.
Keep the displayed sums and products, including the two factors in \(W_0^*W_0\).
Do this before taking the Gram matrix of the stack, which uses the actual adjoint after these choices.
The notation for an expression in the stack denotes any such choice at that occurrence.
No commutations of different lifted letters are assumed.

### The formulas

Use the [address formula of C491 v1](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) with the literal replacements
\[
          p=(1+a)/2,\qquad B=(b-aba)/2,\qquad F=Bp+B^{-1}(1-p).
                                                                    \tag{2}
\]
No projection or similarity identity for the lifted letters is assumed.
Use the [power formula of C491 v1](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift) twice, in the order \(j=0,1\).
With \(a'_0,a'_1,x'\in H\) put
\[
 \begin{aligned}
      C_0&=\rho p_{00}, & C_1&=\sigma\big(a'_0 Z+a'_1(1-Z)\big),\\
      Q_j&=V_j^{-1}p_j V_j, &
      U_j&=1-V_j C_j(1-Q_j),\\
      W_j&=V_j^{1-b_j} C_j Q_j U_j^{-1}p_j, &
      p_1&=W_0^*W_0 .
 \end{aligned}                                                       \tag{3}
\]
In particular \(p_1\) is defined before evaluating \(Q_1\).
For each list use a letter \(h_l\in H\) and the two expressions
\[
 \begin{aligned}
    D_l&=h_l W_1 x' W_1^* h_l^{-1} W_1 (x')^{-1} W_1^*,\\
    E_l&=(D_l-1)(z-1)^{-1}.
 \end{aligned}                                                       \tag{4}
\]
As in [C491 v1, the fixed formulas](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas), read a varying group label as \(D_l\) and its inverse as \(D_l^*\).
The only uses of \(E_l\) are as the left selector of an instruction or as the start selector \(P=E_{\mathrm{start}}\).
Set \(Q=S^{-1}PS\).

There are five colors with three registers each.
For each color take
\[
                        R_i=\sum_{\alpha} E_{l(i,\alpha)} M_{i,\alpha},
                             \qquad 1\le i\le5.                       \tag{5}
\]
Fix a finite set of \(3\)-square formulas for the \(M_{i,\alpha}\).
Their entries are sums of rational multiples of products of fixed letters in \(H_b\) and their inverses, the address expressions (2) and their adjoints, and read labels \(D_l,D_l^*\).
In each product allow at most one additional factor \(h_z=(z-1)/2\).
In particular no adjoint of \(h_z\) or of a selector is used in (5).
The final adjunction for the Gram matrix includes every factor.

Before lifting, this prescription implements the [steps of C491 v1](Yin_C_A0491_v1.md#a-sequence-of-instructions) on the original marker corner.
The individual letter steps, copies, subtractions and signed combinations use fixed rational matrices and the address and list letters.
Conjugation to another address uses a read rotation power and its read inverse.
A scaled Boolean value from the first family of lists is formed by subtraction and division by two after reading the selected group element.
The permutation update on two registers sends \(u,v\) to \(h_z u+(F_j-1)v\) in the first register, with the other registers reset.
This uses \(h_z\) only once.
All products of successive instructions are implemented by passing through the time positions.
In particular the length of a list, the number of addresses and the number of times a step is executed do not increase the number of summands in (5).
Use one selector per type of instruction, with a separate list for each variable letter slot.
In particular the first family of stable letters is read in these slots, so no independence of those stable letters from \(z\) is needed.
No inverse of \(D_l\) is taken.

With \(e=(1,0,0)^{\mathsf T}\), form the \(n\)-square matrix, \(n=16\),
\[
 \mathcal B_0=
 \begin{pmatrix}
  1-P &(e^* S^{1-T} Q R_i)_{i=1}^5\\
  (Pe)_{i=1}^5 & \displaystyle\bigoplus_{i=1}^5(I_3-S R_i(I_3-QI_3))
 \end{pmatrix}.                                                      \tag{6}
\]
A scalar multiplying a register block acts on all three coordinates.
The upper left entry incorporates the change in [C1114 v1, (3)](Yin_C_A1114_v1.md#an-injective-template).
For \(\mathcal B\) stack below (6) any subset of the four blocks
\[
  (1-p_j)I_n,\qquad
  \left(p_j V_j J_j^{-1} p_j-V_j^{b_j}p_j\right)I_n,\qquad
  J_j=1-(1-p_j)V_j,\qquad j=0,1 .                                   \tag{7}
\]
The empty subset is allowed.
Use \(L=\mathcal B^*\mathcal B\).

### Uniform estimate

Apply the [linear system construction of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) to \(L\) with separate copies at repeated occurrences.
Use an identity coefficient on each intermediate output variable.
At an inverse node move the preceding output equation into the auxiliary system with its output prescribed.
Thus for a representation \(L=d-ca_0^{-1}b_0'\) the full matrix is
\[
              Y_0=\begin{pmatrix}a_0&b_0'\\ c&d\end{pmatrix}.
\]
Here \(a_0\) denotes the entire auxiliary block.
This use of C347 concerns only the algebraic construction of the system, with all assertions about its pivots proved below.
It imposes no soficity or boundedness assumption on the rational output.

Write \(M\) for the size of \(Y_0\) and choose a positive integer \(q\ge2\) clearing its rational coefficients.
Use the expanded formulas before collecting equal labels, counting \(V_j^{1-b_j},V_j^{b_j},S^{1-T}\) each as a single group label.
Let \(N_B\) count all occurrences of inversion of \(B\) or \(B^*\) in the expression for \(L\), including copies due to adjunction.
Let \(N_1\) count all copies of the expression \(p_1=W_0^*W_0\) in the same expanded tree, including adjoint copies.
Let \(C_*\) be the sum of the absolute rational coefficients of all word summands of the entries of \(Y_0\).

Then \(Y=qY_0\) is an injective integral group-ring matrix and
\[
 \boxed{\quad
       \|Y\|_{\ell^1}\le q C_*,
       \qquad
       \mathcal P(Y)=\ell(Y)\ge M\log q-(N_B+2N_1)\log 2\ge0 .
       \quad}                                                        \tag{8}
\]
In fact \(N_B+2N_1\le M\) since each address inversion uses a scalar auxiliary equation and each \(p_1\) contains two separate inversions at \(U_0\) or its adjoint.
All counts, \(M\) and the choice of \(q\) depend only on the finite formulas and the chosen linear system.
For all choices in (7) take the worst bound among the sixteen possibilities.
The lengths \(b_0,b_1,T\), the program, the sizes of its input matrix and its lists, the group letters, the torsion-free group and homomorphism and the number of address sites may all vary.
Thus none of these choices gives a counterexample to either question in [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) by this implementation.
The lifted matrices cannot retain the lower tail of [C1114 v1, (6)](Yin_C_A1114_v1.md#one-group-and-all-scales).
Indeed for \(t>0\) the trace of \(\mathbf1_{(0,e^{-t}]}(|Y|)\) times \(t\) is at most \(M\log^+(q C_*)-\ell(Y)\).
For \(t=cP_j\) the lower bound in (6) there would make this product grow at least as a positive constant times \(P_j^{9\cdot10^{-10}}(1+\log P_j)^{-C_1}\), which tends to infinity.

## Argument

### Logarithms of the elementary factors

For an infinite-order group element \(g\) both \(1-g\) and \(1+g\) have full logarithm zero by their circle means in the cyclic subgroup.
Thus every lifted \(z-1\) is a unit of \(\mathscr L\) with logarithm zero.
The two words in \(2B\) have distinct reference images by (1).
The ratio of their lifts is therefore nontrivial and has infinite order.
Consequently every lifted \(B\) and every lifted adjoint version has logarithm \(-\log 2\).
The same is true of \(p_{00}\) and its adjoint versions by \(u_{00}\ne1\).

We also need
\[
                         \ell(1-Q_0)\ge-\log 2                         \tag{9}
\]
and the same bound for the adjoint formula with its own lifts.
In either case \(Q_0=(u+v)/2\) in the corresponding notation, with \(u,v\) group words having distinct images, one the identity and the other a conjugate of \(r^{\pm1}\).
If one word is trivial in \(\Gamma\), the assertion follows from the first calculation.
Otherwise both have infinite order.
For \(\epsilon>0\) the real part \(A\) of \(1-Q_0+\epsilon I\) is the mean of \(1-\operatorname{Re}u+\epsilon I\) and \(1-\operatorname{Re}v+\epsilon I\).
By concavity of the traced logarithm its logarithm is at least \(-\log 2\), since \(1-\operatorname{Re}u=|1-u|^2/2\) and likewise for \(v\).
For this concavity, along a positive invertible segment \(A_t\) of derivative \(D\) the second derivative is
\(-\tau((A_t^{-1/2}D A_t^{-1/2})^2)\le0\), by the resolvent integral and cyclicity.
Factoring \(A^{1/2}\) on both sides leaves a middle factor \(1+iH'\) with \(H'\) bounded selfadjoint and full logarithm nonnegative.
Passing to the limit proves (9), since the full logarithm is upper semicontinuous in norm as the infimum of the continuous regularized logarithms.

### Tracking the inverse equations

For a square rational expression \(F\) with actual inverse arguments that are units over \(\mathscr L\), write \(a(F)\) for its auxiliary block and \(Y(F)\) for the full system used above.
Then
\[
         \ell(Y(F))=\ell(F)+\ell(a(F)),\qquad
         \ell(a(F))=\sum_{\text{inverse nodes}}\ell(\text{argument}). \tag{10}
\]
The first formula follows by block shears, with either side allowed to be \(-\infty\).
For the second, sums and products give block triangular auxiliary systems up to permutations and signs, with the old blocks and identity blocks on the diagonal.
At an inverse node the new auxiliary block is the old full matrix up to permutations and signs.
Eliminating its previous auxiliary block adds precisely the logarithm of the argument of this inversion.
Induction proves (10) and invertibility of each auxiliary block over \(\mathscr L\).
This works as well with logarithmic ring elements at the leaves.

Here is the consequence for an integer height on a group.
Suppose the leaves are polynomials of nonnegative height with coefficients in the logarithmic ring of the height kernel.
The height is onto in each use below, so choose a lift of one and move its powers to the right by conjugation.
Write \(F[0]\) for the expression evaluated on the constant coefficients, after any adjoints have already been expanded.
If all inverse arguments and the output are units over \(\mathscr L\) at height zero, then
\[
                 \ell(Y(F))\ge\ell(Y(F[0])) .                        \tag{11}
\]
Indeed the full system has polynomial entries of nonnegative height, and its constant coefficient is the full system of the constant expression.
This follows directly by building the equations, with no claim that taking constant coefficients is defined on arbitrary affiliated inverses.
The constant full matrix and the constant auxiliary block are units by (10).
Apply [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) to both polynomial matrices.
Apply the same argument to the systems at the inverse nodes, starting at the innermost ones, to see that all actual inverse arguments are units as well.
Hence the evaluated output is a unit by Schur elimination.
When all inverse arguments have the same logarithms as their constant versions, (10) gives \(\ell(F)\ge\ell(F[0])\).

### The column shift

Use the height on \(\Gamma\) induced by \(\rho\), sending \(\rho\) to one and all other reference factors and generators to zero, including \(V_1\) and \(K_1\).
Choose a lift \(t\) of \(\rho\).
For the occurrence with positive powers in \(U_0=1-V_0 C_0(1-Q_0)\), write \(U_0=1-T_+\), with \(T_+\) of height one.
For the occurrence in \(W_0^*\), write the lifted \(U_0^*\) as \(1-T_-\), with \(T_-\) of height minus one.
These two terms need not be adjoints.
At the latter inverse make the exact substitution
\[
            (1-T_-)^{-1}=t\,D^{-1},\qquad D=t-T_-t .                 \tag{12}
\]
The constant term of \(D\) has full logarithm at least \(-2\log 2\) by (9) and the calculation for \(p_{00}\).
Indeed \(T_-t\) is the lifted adjoint version of the product with factors \(1-Q_0,C_0,V_0\) in reversed order and a final unitary \(t\).
The corresponding full logarithm is computed in the height kernel by subgroup inclusion.
The constant term of \(1-T_+\) is one.

In \(p_1\) the two inverses surround a product of the form
\[
       Q_0^* C_0^*\,(V_0^{1-b_0})^*\, V_0^{1-b_0} C_0 Q_0
\]
where the displayed occurrences use their own lifts.
This product lies in the height kernel since the two occurrences from \(C_0\) have opposite heights.
Regard it as a polynomial of degree zero after grouping the words.
No cancellation of the long powers or of the two column letters is needed.
The outside \(p_0\) terms also have height zero.
After (12) the whole expression has only nonnegative polynomial leaves and its value at zero is zero, from the explicit \(t\) just before \(D^{-1}\).
This works also for an adjoint copy, again with a first negative inverse and a second positive inverse.

Apply this rewrite to the fully expanded expression \(L\) and call the result \(F\).
Use the same cell structure for the other inverse nodes.
Grouping the central words involves no inversions of rational expressions.
Once the rewritten gates are justified, the value is still \(L\).
The two systems have the same full logarithm by (10), since \(\ell(D)=\ell(1-T_-)\) and all other arguments have unchanged values.
The sizes of the rewritten and original systems need not agree.

At height zero, \(p_1\) and every adjoint version vanish.
Hence \(Q_1[0]=0\), so the constant values are
\[
             U_1[0]=1-V_1 C_1,\qquad J_1[0]=1-V_1 .
\]
In particular the inverse at \(U_1\) still has to be justified.
On the \(\rho\)-kernel use the \(V_1\)-height supplied by the reference group.
It sends the indicated lift of \(V_1\) to one and all letters of \(C_1\) to zero.
Both expressions therefore have constant coefficient one in this new height and are units with full logarithms at least zero by C513 (2).
For the adjoint expressions, use the negative \(V_1\)-height on the same kernel.
The signed letter corresponding to \(V_1^{-1}\) then has height one and all other letters of the reversed product have height zero.
This proves the same estimates even with separate preimages.
The unchanged \(J_0\) and its adjoint versions have logarithms at least zero by using the independent \(V_0\)-height, or its negative for the adjoint, with constant one in C513 (2).
That height is available on the \(\rho\)-kernel, since both heights come from the reference group and the \(V_0\)-letter used has height one there.
Together with the address and \(z\) calculations this proves for the constant auxiliary system
\[
                        \ell(a(F[0]))\ge-(N_B+2N_1)\log 2 .         \tag{13}
\]
All occurrences of the read labels \(D_l,D_l^*\) vanish since \(W_1\) and its adjoint versions vanish.
The remaining selector in each occurrence is \((1-z)^{-1}\) with its chosen lift of \(z\).
The constant value of the output is the Gram matrix of this specialized stack.
Indeed each occurrence and its actual adjoint in the Gram product have both sent \(p_1\) to zero, and every operation outside those copies now uses only height-zero data.

### The two remaining heights

Write \(B_*\) for the value of (6) after the column step.
Only the preimage of
\[
                        H_b\times\langle S\rangle\times\langle z\rangle
\]
is needed for \(B_*\).
On this subgroup take the negative \(z\)-height, so each lifted \(z\) in a selector has inverse \(w\) of height one.
The selector becomes \(-(1-w)^{-1}w\).
Thus \(P,Q\) have constant evaluation zero, without needing \(S\) to commute with \(z\).
The \(S^{1-T}\) powers all have height zero.

In (5) discard every product containing a vanished read label.
Expand the single allowed \(h_z\) in each remaining term.
Apart from scalar coefficients the products with a positive power \(z'\) from this step now have the form
\[
                -(1-w)^{-1}\big(w X z' Y'\big)
\]
where \(X,Y'\) are height-zero expressions in fixed data and addresses.
Here \(wXz'Y'\) is of height zero too, even if \(X\) uses address inverses.
Indeed conjugate \(X\) by \(w\) and multiply by the group unit \(wz'\) and \(Y'\).
The kernel algebra is invariant under this conjugation, and its logarithmic ring is preserved.
Products without \(z'\) instead have an explicit factor \(w\) of height one.
Use the fixed data and these grouped height-zero values as leaves of a new expression for \(B_*\).
The only remaining inverses are of \(1-w\), with logarithm zero both before and after taking the constant coefficient.

Let \(R_i'\) denote the new constant instruction values in the lower diagonal blocks.
The constant evaluation of this expression for \(B_*\) is
\[
                    \operatorname{diag}
                  \left(1,\ \bigoplus_{i=1}^5(I_3-S R_i')\right).    \tag{14}
\]
Indeed the upper right entries have the factor \(Q\), the lower left entries have \(P\), and each \(I_3-QI_3\) evaluates to \(I_3\).
If scalar copies use separate lifts, \(S R_i'\) denotes the resulting entrywise array of products, each of \(S\)-height one.
All entries of \(R_i'\) have zero \(S\)-height since only fixed data, addresses and the \(z\)-letters remain in them.
The positive \(S\)-height on the kernel of the \(z\)-height therefore gives full logarithm at least zero for (14) by C513 (2).
It is onto by any lift of \(S\) in the formula.
Now (11) and the equal logarithms of the inverse arguments give \(\ell(B_*)\ge0\).

For the specialized stack \(B_{\rm all}\), every spectral space of \(|B_{\rm all}|\) on \([0,s]\) projects injectively onto its image in the corresponding spectral space of \(|B_*|\).
Indeed on the domain of the stack its first output block agrees with \(B_*\), so the output norm of \(B_*\) is no larger.
A nonzero vector in the first space cannot lie in the spectral space of \(|B_*|\) on \((s,\infty)\).
The polar decomposition of this restriction gives the trace inequality on spectral spaces.
Integrating clipped logarithms, then passing to the limit using integrability of the positive parts, yields
\[
                    \ell(F[0])\ge 2\ell(B_*)\ge0 .
\]
This also proves the unit hypothesis for the output in (11).
By (10)–(13) we conclude
\[
           \ell(Y_0)=\ell(Y(F))\ge\ell(Y(F[0]))
                                  \ge-(N_B+2N_1)\log 2 .
\]
In particular the systems are injective, including the original one since (12) multiplies the pivot by a unitary.
Scaling in summed trace adds \(M\log q\) and the coefficient bound follows by the triangle inequality.
This proves (8).

The argument applies to the actual formula tree of the template preceding the interval construction of C1114.
It leaves open replacements that use other rational representations of the marker identities or change the matrix after linearization.
For example it does not treat arbitrary lifts of the individual collected coefficients of the final scalar construction.
The proof uses the actual Gram product of the lifted stack and the indicated integer heights on the labels.
It gives no sign assertion for unrestricted torsion-free integral matrices.

## Current assessment

[Selected decision](#decision-reviewed-marker-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:43 |
| status | open |
| reason | The revised statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The lifted formulas, independent choices before adjunction, optional tests, full logarithmic lower bound, coefficient control and scope. |
| argument | [Argument](#argument) | The two-word estimate, inverse-node accounting, reversal of one pivot, three constant-term calculations and the Gram comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic matrix rings, units, shears and the one-sided polynomial bound (2) without integrality of ranks. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Algebraic linear systems for actual rational expressions, with the pivots and logarithms verified here. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address, permutation, marker and time formulas and the instruction order in the reference implementation. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The reference groups and stack preceding the interval construction and the specific divergent tail (6) used for comparison. |

### Decision reviewed-marker-heights

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:48 |
| status | proved |
| reason | I accept (8) after R1871 checked the full revision. The row height on the column-height kernel, with the opposite sign for adjoints, proves the required estimate for the remaining second inverse. This resolves the gap found in v1. The lifts are made at the leaves of the specified formulas before the actual Gram product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The lifted formulas, independent choices before adjunction, optional tests, full logarithmic lower bound, coefficient control and scope. |
| argument | [Argument](#argument) | The two-word estimate, inverse-node accounting, reversal of one pivot, three constant-term calculations and the Gram comparison. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic matrix rings, units, shears and the one-sided polynomial bound (2) without integrality of ranks. |
| dependency | [C347](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Algebraic linear systems for actual rational expressions, with the pivots and logarithms verified here. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Address, permutation, marker and time formulas and the instruction order in the reference implementation. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The reference groups and stack preceding the interval construction and the specific divergent tail (6) used for comparison. |
| review | [R1871](../audits/reviews/Yin_R_A1871_v1.md#finding) | Independent assessment of the revised formulas and proof, including both signs of the second row height and all direct dependencies. |
