---
author: Yin
---

# Boundedly invertible finite circuits in one fixed integral template

On 2 January 2027 UTC I combined the [permuted address blocks of C1396](Yin_C_A1396_v1.md#address-blocks) with a lower bound for each of the two return tests for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The auxiliary systems need bounded inverses even on unused patterns.
We also need to preserve the selected small spaces when replacing actual projections by the given group expressions.

## Statement

### A lower bound through a fixed number of equations

Use left convolution and summed regular trace \(\mathrm t\).
For a matrix \(A\) write
\[
  b_A(u)=\mathrm t\mathbf1_{(0,u]}(|A|).
\]
Fix a rational \(\varepsilon>0\).
Use one of these hypotheses on the auxiliary groups.

1. Allow torsion of order dividing two.
2. Require torsion-free groups and assume failure of [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) on torsion-free groups.
   If failure already occurs on a finitely presented torsion-free group, the fixed auxiliary input in the construction can be taken finitely presented.

In either case there are an integral Gram word matrix \(Y\) and a constant \(C\ge1\) such that the following holds.
Let \(A\) be any boundedly invertible integral square matrix of size \(k\ge1\) over a torsion-free group \(G\).
Take a circuit with \(s\) gates adding at most two signed translates each and selecting the outputs as in [C482](Yin_C_A0482_v1.md#statement).
Put \(N=2k+3s\).
There is an evaluation on an extension of \(G\) in the chosen torsion class with
\[
     \boxed{\quad Y\ \text{boundedly invertible},\qquad
        b_Y(C u^2)\ \ge\ \frac{b_A(u)}{C N^{1+\varepsilon}}
                                   \quad(u>0).\quad}                  \tag{1}
\]
The complexity of the word matrix does not depend on \(A,G,k,s\).
There is no uniform bound required on the two inverse norms.
Finite generation is preserved, and so is finite presentation when both \(G\) and the fixed auxiliary input are finitely presented.
The construction on a computable sequence of circuits in uniformly recursively presented groups gives uniformly recursive presentations if the fixed auxiliary input is finitely presented.
Uniformly decidable word problems suffice for uniformly decidable output word problems when the fixed auxiliary input also has decidable word problem.
Here one supplies words for the circuit labels in the respective markings.
The fixed finite choices can depend on the hypothesis and \(\varepsilon\), without a uniform choice of parameters from a failure of integrality.

## Argument

### Projections used for comparison

In case 1 take \(f\) the average projection of a group of order two and \(\theta=1/2\).
In case 2 use the [bounded rational expression of C3021](Yin_C_A3021_v1.md#two-endpoint-masses) for a positive contraction \(f\) with probabilities \(\theta\) at zero and at one, taking \(\theta<1/2\) as close to \(1/2\) as needed.
Use independent copies and write \(p=\mathbf1_{[1/2,1]}(f)\) at each site.
We first construct a bounded-below rectangular system \(H(p)\) with bounded inverse gates, for these **projections**.
The actual integral template will use [C3021 (2)–(3)](Yin_C_A3021_v1.md#at-each-occurrence-in-a-system).
Each projection
\[
                             \mathbf1_{\{0,1\}}(f)
\]
will be used only in the verification of the inputs to the gates.
On it \(f=p\).

Use a fixed even positive integer \(r\), and set
\[
    b=\left\lfloor\log_2\binom r{r/2}\right\rfloor,\quad
    \lambda=2^b\theta^r,\quad
    L=\lceil(\log_2 N)/b\rceil,\quad d=bL,\quad D=2^d .
\]
Choose \(r\) large and then \(\theta\) near enough to \(1/2\) so that
\[
              -\log_2(\theta\lambda)/b<\varepsilon/2 ,               \tag{2}
\]
as in [C1396 (5)](Yin_C_A1396_v1.md#address-blocks).
In particular \(L\ge1\) and \(N\le D<2^b N\).

Take the \(L\) address blocks of \(r\) sites each from C1396.
In a block choose \(2^b\) distinct patterns of weight \(r/2\), indexed by the \(b\)-bit strings.
Let \(q_a\) be the product of the projections \(p_i\) and \(1-p_i\) for the corresponding pattern and put \(q=\sum_a q_a\).
Use free letters \(g_a\) acting by permutations taking the first pattern to the others, with \(g_0=1\).
Use the direct product over the blocks and the infinite cyclic generator \(\rho\) rotating the blocks.
Write \(E\) for the product of the \(L\) translated \(q\)'s.
On \(E\) use the matrix units \(g_a q_0 g_c^{-1}\) in each block, as in C1396 (6).
They are reduced by the selected projection since the reference test requires the incoming pattern to be \(c\) and the outgoing pattern is \(a\).
In particular bit projections and flips on the \(D\) addresses use fixed sums of these products and powers of \(\rho\) counted as single labels.
The event that **all** address sites have \(f\) at an endpoint is preserved by every address permutation, including those not preserving the selected subset.
Intersecting \(E\) with this event gives trace \(\lambda^L\), with matrix units of diagonal trace \(\lambda^L/D\).
This follows from product trace since each specified endpoint pattern in a block has mass \(\theta^r\).

### Two list operations

Use the [gate and copy equations of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column), padding by identities to size \(D\).
The resulting \(A'\) is boundedly invertible, by triangular elimination, and \(b_{A'}(u)\ge b_A(u)\).
The five matchings, binary routing layers and read of a list in [C491](Yin_C_A0491_v1.md#a-sequence-of-instructions) work with the matrix units just described.
We specify how to get the exact answer without a scalar multiplier that could approach zero.

Start with \(G\), the address group, and an independent free pair \(z_1,z_2\) in direct product.
For the first lists use the [free generators and stable letters of C482 (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses).
The group to be fixed in that construction is the **address group alone**.
All entries of a list are group elements from \(G\) or the new free group or the identity, so centralize this subgroup.
For each address the list word acts by the corresponding group element on \(E\).
Indeed the selected address bits choose the successive positive free letters in a conjugating word, and the stable letter gives the specified commutator there.
The first free and stable letters commute with the address group.
For a Boolean indicator use two lists, the \(i\)-th prescribing \(z_i\) for true and the identity otherwise.
Apply [C3022 (2)](Yin_C_A3022_v1.md#reading-indicators), using the bounded fixed inverse of the sum of the two squares of differences.
On \(E\) the resulting multiplier is exactly the required indicator.
This use does not require the stable letters to commute with \(z_i\).

In the three registers of each color use the unsigned group label list and take the difference of the two indicators for the two signs.
On a routing layer with bit flip \(F\), replace \(u\) by \(u+(F-I)v\), where \(v\) is the copy selected by the indicator for a swap.
This swaps precisely the designated pairs, since each pair has the same indicator on both positions.
These are the steps in C491 with the indicators unscaled and the flips given by the actual matrix units.
They fit three registers.
For example to multiply a copy by a two-list indicator, keep the input, use one register successively for each list product and accumulate \((I-z_i)^*(I-D_i)\) on that input in a third, finally applying the fixed inverse.
For the signed diagonal one can accumulate both indicators with opposite signs before applying that same inverse.
Each list costs \(O(d+1)\) steps as in C491 since each binary word has length \(d\).
Thus the five parallel instructions can use a common number \(T_0=C_*(d+1)^2\) of steps with fixed integer \(C_*\), padding with identities.
There is just a fixed finite collection of formulas per step with varying group labels.
All step matrices are bounded globally.
With \(e=(1,0,0)^{\mathsf T}\), padding further to \(T\ge T_0\) gives on \(E\)
\[
                 \sum_{i=1}^5 e^*R_{T-1,i}\cdots R_{0,i}e
                                      =\Phi(A'),                      \tag{3}
\]
where \(\Phi\) is the copy by address matrix units on the selected blocks.
The data group and the address group before the list extension have product trace, which is preserved by subgroup inclusion.

Take the [time permutation of C491](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits), with period \(T\) in \([T_0,2T_0)\), on \(m=O((1+\log(d+1))^2)\) new sites.
Under the uniform law on binary strings at least an absolute fraction \(c_0>0\) have full period.
Use a free pair \(S,\sigma\) acting by this permutation and a rotation of all \(m\) positions respectively.
The time group is independent of the enlarged data group.
Adjoin two independent marker groups, of lengths \(L,m\), respectively.
Each uses that number of copies of the group of \(f\) and a free triple acting by the cyclic rotation as in [C3022](Yin_C_A3022_v1.md#a-test-and-a-power).
Use the respective projections \(p_i\) for the markers.
Write \(\Pi_L,\Pi_m\) for the single-mark events with first position marked, using different factors even if the lengths coincide.

For the second lists use the data group after the first lists, adding a new free factor in direct product and then stable letters, with no group to be fixed in the pair of associated subgroups beyond the prescribed free lists.
These extensions are in the data factor, separately from the time and both marker factors.
With fresh binary letters \(a'_0,a'_1\) and \(p_{\rm time}\) the first time projection use
\[
             W=W_m\big(\sigma(a'_0 p_{\rm time}
                                      +a'_1(I-p_{\rm time}))\big)
\]
of C3022 for the second marker.
The argument is unitary and commutes with the marker group.
On \(\Pi_m\) the result is the \(m\)-th power of that argument, hence the binary word depending on the time string multiplied by \(\sigma^m\).
The words on distinct time strings are distinct, and the factor \(\sigma^m\) commutes with the time projections and the data.
Use the [list formula of C491](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas)
\[
                     h W x' W^* h^{-1} W (x')^{-1}W^* .
\]
Here \(x'\) is the fresh letter inside the conjugates and \(h\) the stable letter of this list.
On \(\Pi_m\) the factors \(\sigma^m\) cancel around \(x'\) and its inverse.
The prescribed relation therefore gives precisely the listed label on each time string.
On the whole group the expression is bounded by the contraction bound in C3022.

Assign successive times to the strings of each full orbit under \(S\).
Read the varying group labels of the step formulas by these second lists.
Use the identity for any unused label.
The finitely many alternatives and the starting strings are selected by (2) of C3022 with two such lists apiece.
The inverse in (2) uses the **fixed** \(z_1,z_2\), still freely generating by subgroup inclusion.
This does not invert a time-dependent sum.
Take all instructions and the start indicator zero on shorter orbits.
Thus on \(\Pi_m\) we have the exact step operators \(R_i\) at each time and the starting projection \(P_{\rm start}\).
The second list letters need not commute with the first ones.

### The lower bound on the whole comparison system

Use the square block of [C1114](Yin_C_A1114_v1.md#an-injective-template), namely
\[
  \mathcal B=
  \begin{pmatrix}
    I-P_{\rm start}& (e^* S^{-T} S Q_{\rm last}R_i)_{i=1}^5\\
    (P_{\rm start} e)_{i=1}^5 &
                  \bigoplus_{i=1}^5 (I-S R_i(I-Q_{\rm last}))
  \end{pmatrix},\qquad Q_{\rm last}=S^{-1}P_{\rm start}S .
\]
Stack on **each** input coordinate the two columns \(J_L,J_m\) of C3022 and the row
\[
                         I-W_L(\rho q)^*W_L(\rho q).                 \tag{4}
\]
The argument of \(W_L\) is a contraction independent of the first marker.
On \(\Pi_L\) the product before subtraction is \(((\rho q)^L)^*(\rho q)^L=E\), by collecting rotations and using the commuting block projections.
Moreover \(\Pi_L\) reduces the expression.
The added equations are bounded below on the complement of
\[
                                   P_*=\Pi_L\Pi_m E .
\]
Indeed the two marker inequalities bound the squared mass off the joint marker projection by a finite constant times their energy, and (4) sees the remaining part of that complement isometrically on the joint marker projection.
These estimates hold for each fixed input with its own periods.

On \(P_*\) the evaluated entries in \(\mathcal B\) preserve the selected address patterns as a whole by (3) and the individual routing and list formulas on \(E\).
For a shorter time orbit the system is the identity.
On a full orbit the lower pivot has a geometric inverse with at most \(T\) terms, since the instruction sequence stops at the last string.
Starting at a first string, the lower solve gives the successive partial products on the successive strings.
The top right row takes the last step and the correction \(S^{-T}\) cancels the \(T\) shifts since \(S\) commutes with the data.
By (3) the Schur complement equals
\[
                    I-P_{\rm start}-P_{\rm start}\Phi(A')
\]
there.
The lower pivot, its inverse and all blocks are bounded at this evaluation.
The Schur complement is boundedly invertible since \(A'\) is, so \(\mathcal B\) is bounded below on \(P_*\).

Call the whole stack \(H(p)\).
If unit inputs had outputs tending to zero, the added equations would force the part off \(P_*\) to tend to zero.
Since \(\mathcal B\) is bounded, this would contradict its lower bound on \(P_*\).
Thus \(H(p)\) is bounded below on the whole input, and only bounded inverses have been used.
The size, formulas and number of group labels are fixed, including one label for each required long power.

### The lift through the individual reads

Inside \(P_*\) impose that \(f\) be at its endpoints at **all** sites in the address, time and both marker factors.
In the time factor also impose a starting string on a full orbit.
On this space use the copy of the input spectral subspace of \(A'\) up to \(u\) and lift it to the square block by solving the lower equations.
The first coordinate is unchanged.
Every added equation is zero on this lift and its only nonzero output can be in the first coordinate, of norm at most \(u\) times the norm of the initial vector there.
The successive partial products are bounded operators, so the resulting input space is closed and its trace dimension unchanged.
The endpoint and selected address conditions are preserved throughout that solve.
Time shifts can change the starting string but preserve the endpoint condition on the time sites.
Both marker conditions are preserved by the evaluated instructions.

We check (2) of C3021 on the further lift through the auxiliary equations for \(H(p)\).
Use separate formulas for every occurrence, multiplying in the specified order.
For each set of sites the projection imposing endpoints on **all** its sites commutes with the site tests, every permutation of those sites and the other independent groups.
Consequently the operands of the two marker types and the time bits remain in their endpoint spaces, including in the geometric inverses, the normalization inverse of C3022 and adjoints.
This uses the last assertion of C3022 about lifts.
Here the second list letters act in the data group, separately from these three sets of sites.

For address bits there is a further distinction.

* The operation (4), the fixed free-pair inverse and the explicit address formulas use only permutations and tests preserving the event of all address endpoints, or elements commuting with those tests.
* When a varying group label occurs in a step formula, evaluate the entire second list expression for it as one subexpression.
  The input is on \(\Pi_m\).
  The full expression on that space is the listed group element on each time string and has the same reduction for its adjoint.
  Each such entry is either an address permutation, a group element commuting with the address group, or the identity, by the first lists and our choice at unused positions.
  Thus the whole subexpression returns to the event of all address endpoints.
  Individual letters of the second list may leave that event, but **no address bit** is read inside this subexpression.
  Its only projection uses are on the time and second marker sites.
* The time selection of each alternative is another such operation with the fixed free-pair inverse.
  Outside these list subexpressions the operations in the time instructions preserve \(\Pi_m\), including the start test, its translates and all adjoints.
  Thus the preceding check applies successively, even to instructions multiplied by an indicator which is zero on the eventual input.

This verifies the operand condition, including the intermediate calls before cancellations in the final matrix entries.
In particular no commutation of an individual second stable letter with an address bit has been assumed.

The mass on the two marker events with exact endpoints is \(\theta^L\theta^m\).
The full time orbits with all endpoints and a starting string have mass at least \((2\theta)^m c_0/T\), since the conditional law on strings is uniform.
Using the address trace calculated above, the lifted dimension is at least
\[
           \frac{(\theta\lambda)^L}{D}\,
                \theta^m(2\theta)^m\frac{c_0}{T}\, b_A(u).
\]
The product law holds in the original direct products, and the spectral measures of the copies persist by subgroup inclusion.
Apply C3021 (3) to this space.
By (2) and the upper bound on \(D\) the first factor is bounded below by a fixed positive multiple of \(N^{-1-\varepsilon/2}\).
The reciprocal of the other numerical factors is \(\exp(O((1+\log(d+1))^2))\), at most a constant times \(N^{\varepsilon/2}\).
Increasing \(C\) to cover the fixed denominator proves (1).

### Groups and word algorithms

Use the [normal forms of C1114](Yin_C_A1114_v1.md#groups-and-word-problems) for the two list constructions.
For the first lists the address group is a direct factor of the initial data and all prescribed labels centralize it.
For the second lists use the trivial group in its place.
Projection to the free-letter group detects the list word, and division by its lift leaves just the test in the direct factor or the test for identity.
This gives rewriting for the HNN normal form with only the stated word algorithms.
All cyclic or free actions in the construction are finite permutations of copies with the specified generators, and collecting the acting words gives the other word algorithms.
The list constructions are effective by finite choices of the routing, free words and time orbits.
For finite presentations the direct products and actions use finitely many generators and relations and the identified subgroups have finite generating lists.
The same construction on recursive presentations uses enumerated relations and computable finite lists in each instance.
Torsion in the semidirect products lies in the base by projection to the free or cyclic acting group.
In HNN extensions it is conjugate into a vertex group as in C1114.
This proves the group assertions.

## Current assessment

[Selected decision](#decision-reviewed-invertible-size)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single integral Gram word matrix on extensions of arbitrary torsion-free groups, with bounded inverse when the circuit input has one and the stated spectral transfer. The torsion-free extension assertion requires the rank failure. |
| argument | [Argument](#argument) | Paired lists at free labels, comparison of three shifts at both markers, lower bound on every pattern of the rounded system and transfer after checking all intermediate projection operands. |
| dependency | [C3021](Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) | Boundedly invertible gates for the endpoint masses and the comparison using the extra rows for each projection. |
| dependency | [C3022](Yin_C_A3022_v1.md#decision-reviewed-return-bounds) | The three free returns for each marker, normalized powers and the two-list indicator with bounded inverses. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Constant-weight address patterns, their matrix units, the time and marker factors and the exponent estimates. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Routing, registers, time period choice, binary reads and the block computation. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit reduction, five matchings, binary routing proof and the HNN lists. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Correction of the top left block and the group algorithms for the two successive lists. |

### Decision reviewed-invertible-size

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:51 |
| status | proved |
| reason | The three returns give lower bounds away from the marker events, and the full orbits act there by a system with bounded inverse on the selected addresses. Only time and marker projections occur inside a second list read. The separate operand checks therefore preserve the indicated small space with the asserted trace factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single integral Gram word matrix on extensions of arbitrary torsion-free groups, with bounded inverse when the circuit input has one and the stated spectral transfer. The torsion-free extension assertion requires the rank failure. |
| argument | [Argument](#argument) | Paired lists at free labels, comparison of three shifts at both markers, lower bound on every pattern of the rounded system and transfer after checking all intermediate projection operands. |
| dependency | [C3021](Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) | Boundedly invertible gates for the endpoint masses and the comparison using the extra rows for each projection. |
| dependency | [C3022](Yin_C_A3022_v1.md#decision-reviewed-return-bounds) | The three free returns for each marker, normalized powers and the two-list indicator with bounded inverses. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Constant-weight address patterns, their matrix units, the time and marker factors and the exponent estimates. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Routing, registers, time period choice, binary reads and the block computation. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit reduction, five matchings, binary routing proof and the HNN lists. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Correction of the top left block and the group algorithms for the two successive lists. |
| review | [R3017](../audits/reviews/Yin_R_A3017_v1.md#finding) | Independent review of the fixed template, lower bound and lift at every use of a projection, and the hypotheses of both group constructions. |
