---
author: Yin
---
# An injective integral matrix in a finite presentation from a rank failure

One can retain both finite presentation and injectivity in [C1394](Yin_C_A1394_v1.md#statement).
A fractional kernel dimension gives a positive contraction with two endpoint atoms.
An equation restricts every possible kernel vector to positions where the contraction takes exactly an endpoint value.
To keep enough small spectrum we store several address bits in a block of constant weight.
Permutations of sites then give genuine matrix units on the selected part, with no similarity loss.
The construction needs neither a prescribed real dimension nor a decision procedure for the initial word problem.

I developed this argument for Yin on 23 December 2026 UTC for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(k\ge1\).
Suppose a finitely presented group with normal subgroup of order \(k\) and torsion-free quotient has a finite complex group-ring matrix of regular rank outside \(k^{-1}\mathbb Z\).
Fix any \(\gamma\) with \(0<\gamma<10^{-9}\).
Then some **finitely presented two-generator group** \(J\) with central cyclic subgroup \(C\) of order \(k\) and torsion-free quotient by \(C\) has an **injective positive integral Gram matrix** \(B\) with
\[
             b_B(e^{-t})\ge a t^{-1+\gamma}                       \tag{1}
\]
for some \(a>0\) and all sufficiently large \(t\).
Here \(b_T(u)=\operatorname{Tr}\mathbf1_{(0,u]}(|T|)\) uses left convolution and the group trace summed on matrix diagonals.
We can require the spectral measure to be equivalent to Lebesgue measure on \([0,\|B\|]\).
In particular \(\ell(J)=k\) and \(\mathcal P_J(B)=-\infty\).

More generally the same conclusions hold with a prescribed finite abelian central subgroup \(C\) if the input is a finitely presented central extension by that \(C\) with torsion-free quotient and a nonintegral normalized rank at some character.
Without finite presentation on the input, the conclusions hold with finite generation on the output.

For \(k=1\), positivity of the determinant of every injective integral Gram matrix on **one** finitely presented torsion-free group containing all finitely presented torsion-free groups implies complex strong Atiyah on all finitely presented torsion-free groups.
Such a group exists by [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
This is an implication without a decision of either assertion.

### A circuit estimate

Under the same input assumption fix \(\varepsilon>0\).
There are a fixed integral word matrix \(U\) and a fixed \(c\ge1\) such that for any injective integral square matrix \(X\) on a torsion-free group, of size \(h\) and signed circuit length \(s\) as in [C482](Yin_C_A0482_v1.md#statement), some evaluation on a finitely generated group with the specified \(C\) and torsion-free quotient satisfies
\[
         U\text{ injective},\qquad
         b_U^\psi(cu)\ge \frac{b_X(u)}{c N^{1+\varepsilon}}
            \quad(0<u\le1,\ \psi\in O),\qquad N=2h+3s.            \tag{2}
\]
The superscript denotes the trace normalized in that character, and \(O\ne\varnothing\) is fixed below.
Here \(h\ge1\).
Under the finite presentation assumption, a computable sequence of circuits and uniform recursive presentations for the groups of \(X\) gives uniform recursive presentations for the marked output groups.
The construction can use fixed finite choices depending on the initial witness and \(\varepsilon\).

## Argument

### Two atoms with almost all the mass

Use [C1394, (2)](Yin_C_A1394_v1.md#common-dimensions-and-group-operations).
Work over its rational central cut \(e\) on \(O\), with unit denoted by \(1\), checking traces in each character separately.
The full group trace on the cut is \(1/k\) times the sum of these normalized traces.
Use the central products, free copies, semidirect products, free lists and shift groups there, keeping \(C\) fixed.
Every reference below to independent copies in a product uses this convention.
All rational expressions use actual inverses of affiliated units on the cut.

By [the first scalar calculation of C1394](Yin_C_A1394_v1.md#an-actual-half-projection) a positive contraction \(x\) of common nullity \(\beta\in(0,1)\) is available by such an expression over the rationals.
We can arrange a common nullity \(\theta<1/2\) arbitrarily close to \(1/2\).
Indeed the sum of \(l\) independent commuting copies has nullity \(\beta^l\).
Take the direct sum of \(m\) copies of that sum for integers \(l,m\) with \(m\beta^l=\theta\) in the desired open interval, possible since \(\beta^l\to0\).
The comparison of [C780, (6)](Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) with the identity on one coordinate supplies a common row injective on the kernel.
Use the same scalar calculation again.
The two integers can be fixed once, without an algorithm for approximating \(\beta\).

Call the resulting contraction \(x_0\).
With a free cyclic letter \(w\) put \(x_1=w x_0 w^{-1}\) and
\[
                   f=x_0(x_0^*x_0+x_1^*x_1)^{-1}x_0^* .
\]
This is the positive contraction in [C429, (1)](Yin_C_A0429_v1.md#halving-an-unknown-nullity).
Freeness of the two kernels of common trace below one half makes the displayed inverse actual in every character.
The kernel and the one-eigenspace both have trace \(\theta\).
We use only these two endpoint masses and the bound \(0\le f\le1\).
The new group is finitely generated and remains recursively presented when the initial group is finitely presented.

### A marker from positive contractions

Take \(l\ge1\) independent copies of \(f\) with an infinite cyclic generator \(V\) rotating the sites, writing \(f_i=V^if_0V^{-i}\).
The following two rows have joint kernel the projection \(\Pi_l\) specifying \(f_0=1\) and \(f_i=0\) for \(1\le i<l\).
It has normalized trace \(\theta^l\).
The rows are
\[
                 1-f_0,\qquad
           f_0 V(1-(1-f_0)V)^{-1}f_0-V^l f_0 .                   \tag{3}
\]
The inverse exists by the degree character of \(V\), as in [C491, (4)](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift).
Indeed the other coefficients are fixed and a positive-dimensional kernel would give uncountably many distinct eigenvalues with positive-dimensional kernels, impossible by finite interpolation and the finite trace.
The degree character fixes \(C\).
This reasoning applies to the other marker inverses below as well.

Work on affiliated columns, where the kernel is generated by the Hilbert space kernel projection.
For a joint solution \(\xi\), put \(y=(1-(1-f_0)V)^{-1} f_0\xi\).
Then
\[
            f_0\xi=\xi,\qquad f_0 V y=V^l\xi,\qquad
            y=\xi+V y-V^l\xi .
\]
Write \(p_i=\mathbf1_{\{1\}}(f_i)\).
Multiplying the second identity by \(p_0\) gives \(p_0 V y=V^l\xi\) since \(V^l\) commutes with \(p_0\).
Thus the same equations hold for the projections \(p_i\), and [C735, (4)–(5)](Yin_C_A0735_v1.md#one-position-per-period) gives \(p_i\xi=0\) for \(1\le i<l\).
Here the inverse for the projection is again actual, and nonzero powers of \(V\) have no fixed vectors.
Also \(y=\sum_{i=0}^{l-1}V^i\xi\) since \(1-V\) is an affiliated unit.
The terms \(V^i\xi\) for \(1\le i\le l\) lie on distinct patterns with a single site marked by the \(p_i\).
These patterns reduce \(f_0\), so the second identity forces \(f_0 V^i\xi=0\) for \(1\le i<l\).
This proves necessity of the claimed pattern, and the same finite sum gives sufficiency.

For any affiliated operator \(T\) from a separate factor, the fixed expression
\[
       W_l(T)=V^{1-l} T f_{-1}\big(1-VT(1-f_{-1})\big)^{-1} f_0       \tag{4}
\]
reduces \(\Pi_l\) and agrees there with \(T^l\).
Indeed on the union of the translates of \(\Pi_l\) the \(f_i\) are the corresponding projections.
There the finite geometric series argument of C491 applies.
The powers of \(V\) in (3) and (4) each count as one group label.
No spectral projection in this argument is needed as an instruction.

### Address blocks

For a fixed even positive integer \(r\) set
\[
 b=\left\lfloor\log_2\binom r{r/2}\right\rfloor,\qquad
                  \lambda=2^b\theta^r .
\]
Choose \(r\) large and \(\theta<1/2\) sufficiently close to \(1/2\) that
\[
                  -\log_2(\theta\lambda)/b<\varepsilon/2 .          \tag{5}
\]
Indeed \(\binom r{r/2}\ge 2^r/(r+1)\) since this is the largest binomial coefficient, so at \(\theta=1/2\) the numerator is at most \(2+\log_2(r+1)\).
These are fixed parameters of the word matrix.

Use \(r\) independent copies of \(f\) per block.
Choose \(2^b\) distinct strings of weight \(r/2\), indexed by the \(b\)-bit strings \(a\).
Let \(q_a\) be the product taking \(f_i\) for each one and \(1-f_i\) for each zero in the corresponding weight-\(r/2\) string.
Set \(q=\sum_a q_a\).
Then \(q\) is a positive contraction, and its one-eigenspace is precisely the union of those endpoint patterns, of trace \(\lambda\).
Indeed at a joint spectral point the \(q_a\) give the probabilities of the selected outcomes of independent binary trials with the specified probabilities.
An interior coordinate allows two positive-probability outcomes differing in one place, at most one of which has the selected weight.

Let \(P_a\) be the projection of the corresponding endpoint pattern.
Use group elements \(g_a\) permuting the copies to take the reference pattern to pattern \(a\), with the reference indexed by \(0\) and \(g_0=1\).
Such permutations exist by constant weight and we implement them by the action of a free group.
On \(\sum P_a\), the operators
\[
                            g_a q_0 g_c^{-1}                       \tag{6}
\]
are matrix units.
Indeed \(g_c^{-1}\) carries each endpoint pattern to another endpoint pattern, and \(q_0\) kills all the resulting patterns except that from \(P_c\).
There it is the identity.
The same reasoning applies to adjoints, giving reduction by the selected projection.
The restrictions are \(g_a P_0 g_c^{-1}\) and multiply by the matrix unit rule.
In particular sums of fixed lists in (6) supply each of the \(b\) coordinate bit projections and its flip.
There are only finitely many such formulas, with \(r\) fixed.

Take
\[
      L=\lceil (\log_2 N)/b\rceil,\qquad d=bL,\qquad D=2^d ,
\]
so \(N\le D<2^b N\).
Take \(L\) independent blocks, including the free permutation letters separately in each block, with an infinite cyclic generator \(\rho\) rotating blocks.
Call the event that all blocks are selected \(E\).
It has trace \(\lambda^L\), and the matrix units on the \(D\) addresses have diagonal traces \(\lambda^L/D\).
The input group acts in an ordinary independent factor, giving the copy \(\Phi\) of matrices of size \(D\) with this trace multiplier.
A power of \(\rho\) as one label can transport the bit formulas to any required block.

Require (3) on a separate marker factor of length \(L\), and add the row
\[
                         1-W_L(\rho q)^*W_L(\rho q) .               \tag{7}
\]
Here \(q\) is from the first address block.
On \(\Pi_L\) the product before subtraction is \(((\rho q)^L)^*(\rho q)^L\), the product of the squares of all the commuting block contractions.
Thus the joint kernel is \(\Pi_L E\).
The actual marker inverses need no condition on the address blocks.

### Time strings and injectivity

Use the circuit reduction, padding to \(D\), five matchings, binary lists and permutation routing of [C491, (3)](Yin_C_A0491_v1.md#a-sequence-of-instructions).
These require only the address bit projections and the flips, which are now the exact matrix units on \(E\).
They apply to any padded dimension \(D=2^d\) at least \(N\).
The first free lists fix the full address group and the auxiliary circle generator \(z\).
The stable letters therefore preserve \(E\), as do the bit formulas by (6).
The padded matrix \(X'\) is injective with \(b_{X'}(u)\ge b_X(u)\) by the triangular gate and copy equations.
On \(E\) the sum of the five routed products in C491 is
\[
                       h_z^{2d}\Phi(X'),\qquad h_z=(z-1)/2.          \tag{8}
\]
There is no similarity conjugation.
The infinite order of \(z\) gives injectivity of \(h_z\) and \(\|h_z\|\le1\).
All uses of a fixed instruction now have a finite list of possible bit formulas, since \(b\) is fixed.
This enlarges the list of formulas by a constant.
One step may still use each varying label as one group element.

Use the [time permutation of C491](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) of period \(T=O((d+1)^2)\) on \(m=O((1+\log(d+1))^2)\) sites, padding the steps by identities.
Use \(m\) independent copies of \(f\) as time variables.
As there, \(S\) permutes the sites by the time permutation, and \(\sigma\) rotates through all sites, by the action of a free group.
Use a second independent marker factor of length \(m\).
Apply (3) there and (7) with \(L,\rho,q\) replaced by \(m,\sigma,1-f_0+f_0^2\), with \(f_0\) here the first time variable.
The contraction \(1-t+t^2\) on \([0,1]\) takes value one exactly at the endpoints.
Thus these rows select \(\Pi_m\) in the second marker and the event \(E_{\rm time}\) of all endpoint values in the time variables.
The latter has trace \((2\theta)^m\), with uniform conditional law on the \(2^m\) strings.

On \(\Pi_m E_{\rm time}\) read the time list using
\[
                W_m\big(\sigma(a'_0 f_0+a'_1(1-f_0))\big)
\]
for the fresh binary letters \(a'_0,a'_1\) of [C491](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas).
By (4) it reads exactly the indicated words in the time order, followed or preceded by \(\sigma^m\), which commutes with the time projections and the data.
The second free lists and Boolean selectors therefore give the prescribed group elements and the choices of formulas at each time, using the same fixed number of labels for all lengths.
Both sets of list embeddings remain valid modulo \(C\) by [C1394](Yin_C_A1394_v1.md#retaining-the-small-positive-spectrum).
In particular these lists fix the common central subgroup.
Although a letter of the second list may move \(E\), the evaluated expressions on the selected time and marker part are the required instructions, which reduce \(E\).
The varying labels for unused alternatives can be set to the identity.
Only fixed inverses are needed, including that of \(z-1\).
The row (7) and the two marker pairs are evaluated separately from the instruction list.

Use the block operator of [C491, (6)](Yin_C_A0491_v1.md#an-operator-with-fixed-formulas) with the top left block \(1-P_{\rm start}\) of [C1114](Yin_C_A1114_v1.md#an-injective-template).
On shorter time orbits take the instructions and the start projection zero.
Stack (3) and (7) for **each** marker construction on every input coordinate of this block operator.
Their kernel restricts every coordinate to
\[
                          \Pi_L E\Pi_m E_{\rm time}.
\]
This projection reduces the block operator by the evaluations above.
On shorter orbits the operator is the identity.
On full orbits the cut at the last time makes the lower pivot the identity minus a nilpotent, and the correcting power \(S^{-T}\) cancels the time shift.
The resulting Schur complement is the identity on the nonstarting strings and the negative of (8) on the starting strings.
This proves injectivity of the stack as an affiliated matrix.

For the small-space comparison take the spectral space of \(|X'|\) up to \(u\) in the copy on the selected addresses, restricted to both markers and starting strings of full orbits.
Solve the lower equations as in [C1114](Yin_C_A1114_v1.md#an-injective-template).
The lift retains its first coordinate, has zero output in every test row and has remaining output bounded by \(u\) times the norm of the original coordinate by (8).
The operators used on this restricted space are bounded.
The normalized dimension is at least
\[
            \frac{(\theta\lambda)^L}{D}\,
               \theta^m(2\theta)^m\,\frac{c_0}{T}\, b_X(u),          \tag{9}
\]
since a fraction at least \(c_0>0\) of uniform time strings have full period and one in \(T\) then starts an orbit.
Use the Gram matrix of the stack and the actual realization of [C1394, (4)](Yin_C_A1394_v1.md#retaining-the-small-positive-spectrum), extending by the identity off \(e\).
It gives an injective integral word matrix \(U\) with \(b_U^\psi(c'u)\) at least (9) for \(0<u\le1\) and a fixed \(c'\).
Here the Gram step first uses threshold \(u^2\), and all pivot comparisons preserve nullity.
The estimate is per character, with all constants fixed before the choice of circuit.

By (5) the first factor in (9) is bounded below by a fixed positive multiple of \(N^{-1-\varepsilon/2}\).
The reciprocal of the other factors is \(\exp(O((1+\log(d+1))^2))\), at most a constant times \(N^{\varepsilon/2}\).
Increasing \(c\) proves (2).
All choices of routing and labels use finite procedures, and the group operations preserve uniform recursive presentation by the argument for (6) in C1394.
The integers specifying the choice of \(r,\theta\) can be included as fixed constants in the algorithm.

### An injective interval system

Take any sequence \(U_j\) of the injective evaluations in (2).
Put all these markings on the pairs at odd distances of [C1394](Yin_C_A1394_v1.md#pairs-of-generators-with-a-shared-center).
As there, obtain injective integral systems
\[
             M_j=A_0+b_0 A_1+v^j y'v^{-j} A_2,
             \qquad b_{M_j}^\psi(u)\ge b_{U_j}^\psi(u)
\]
of one fixed size.
The triangular auxiliary systems preserve injectivity.
Take an independent shift with sites from the group giving \(f\).
In its lamp representation on each \(\psi\in O\) the site values \(s_i\) are independent with the spectral law of \(f\).
Their probabilities at zero and at one are both \(\theta\).

Use [C448, (6)](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) with these weights.
Specifically, on two columns \(\xi_i,\zeta_i\) at each site take the two outputs
\[
 \begin{split}
 &s_i(\xi_{i+1}-v\xi_i)
       +(1-s_i)\big((A_0+b_0 A_1)\xi_i+A_2\zeta_i\big),\\
 &s_i(\zeta_{i+1}-v\zeta_i)
       +(1-s_i)(\zeta_{i+1}-y'\xi_{i+1})
 \end{split}
\]
and add the four outputs
\[
         s_i(1-s_i)(\xi_i,\zeta_i,\xi_{i+1},\zeta_{i+1}).          \tag{10}
\]
This is one bounded matrix \(Z\) of actual rational expressions.

Almost surely the edges \(s_i=1\) have only finite connected components on the integer line, including isolated vertices.
On every such interval the first two equations propagate both columns by \(v\).
If either boundary edge has an interior weight, (10) kills both columns at the adjacent vertex in every kernel vector.
Propagation kills the entire interval.
If both boundary weights vanish, the left test supplies \(\zeta_i=y'\xi_i\) at the initial vertex and the right test gives precisely \(M_j\) on the final \(\xi\), where \(j\) is the number of open edges.
This also forces zero.
Thus \(Z\) is injective on the cut.

An interval with two zero boundaries reduces \(Z^*Z\).
Indeed the two outputs at a zero edge belong separately to the left and right intervals and every row of (10) vanishes there.
For such an interval the lift of any input of \(M_j\) has all other outputs zero and norm \(\sqrt{2(j+1)}\) times the original norm, as in C448.
The occurrence probability at a given initial vertex is \(\theta^{j+2}\).
Summing the origin trace over the possible positions in those disjoint intervals gives the punctured tail bound
\[
              b_Z^\psi(u)\ \ge\
                 \sum_{j\ge0}\theta^{j+2} b_{U_j}^\psi(u).           \tag{11}
\]
The remaining intervals give a nonnegative contribution.
Realize \(Z^*Z\) by actual inversion, extend by the identity off \(e\), clear denominators and take the final Gram matrix \(W\) as in C1394.
Then \(W\) is injective and, for \(0<u\le1\) and a fixed \(c_1\ge1\),
\[
               b_W(c_1 u)\ge
                   \frac1k\sum_{\psi\in O}\sum_{j\ge0}
                                  \theta^{j+2} b_{U_j}^\psi(u).      \tag{12}
\]
The resulting group is finitely generated, and recursively presented in the uniform recursive case.

### Keeping the exponent in a finite presentation

Choose rational \(\delta\) with \(\gamma<\delta<10^{-9}\).
By [C1114, (2) and its certificates](Yin_C_A1114_v1.md#effective-small-spaces), for \(P=2^m\) and all sufficiently large multiples \(m\) of \(2000\) there are effective injective inputs with
\[
            b_X(2^{-P/4})\ge n,\qquad
            N\le nP^{1-\delta},\qquad 1\le n\le P^H               \tag{13}
\]
for a fixed integer \(H\).
Here one can use the polynomial bound for \(n\) and the original exponent \(10^{-9}\) in (2) there.
For the search version replace its relaxed bounds by those in (13), fixing \(H\) and a sufficiently large starting index.
The original witnesses supply the same two certificates, and the power difference absorbs the constant in the circuit bound.
The rational exponent permits exact integer comparisons.
The groups are torsion-free with uniform recursive presentations.

Now choose \(\varepsilon>0\) with \(\delta-(H+1)\varepsilon>\gamma\) and fix the parameters of (2).
By (2) and (13) we have
\[
                   b_U^\psi(e^{-\alpha P})
                      \ge c_2 P^{-1+\delta-(H+1)\varepsilon}
\]
for large \(P\), for some fixed \(\alpha,c_2>0\) and all \(\psi\in O\).
Choose an integer \(D_0\) divisible by \(2000\) so large that
\[
              \delta-(H+1)\varepsilon+\log_2(\theta)/D_0>\gamma .
\]
Use \(P_j=2^{D_0(j+j_0)}\) for a sufficiently large fixed \(j_0\).
For large \(t\), take the first index with \(\alpha P_j-\log c_1\ge t\).
Then \(P_j\) is comparable to \(t\) by fixed factors and \(\theta^{j+2}\) is a constant times \(P_j^{\log_2(\theta)/D_0}\).
This one term in (12) proves (1) for \(W\).

Use the [final circle factor, embedding and generator reduction in C1394](Yin_C_A1394_v1.md#all-scales-on-one-group).
The circle factor gives equivalence to Lebesgue measure while preserving injectivity and (1).
The other steps preserve the spectral measure and \(C\), with finite presentation in the recursive case.
The integral of \(b_B(e^{-t})\) diverges by (1), proving the determinant claim.
In the torsion-free finitely presented case, passage to the universal group preserves this injective witness by right cosets.

## Current assessment

[Selected decision](#decision-reviewed-endpoint-circuits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:28 |
| status | open |
| reason | The projection-free choice of endpoint instructions, control of the kernel outside the selected part and simultaneous bounds in the recursive construction need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injective positive tests, finite presentation, the prescribed finite abelian variant, all indicated tail exponents, the universal group and the circuit estimate. |
| argument | [Argument](#argument) | Endpoint selection, constant weight matrix units, two marker systems, routing, injectivity on intervals, mass estimates and recursive presentations. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Reduction to an orbit, scalar calculation, common center in all group operations, integral realizations, indexed embeddings and the final circle and presentation steps. |
| dependency | [C780](Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) | One common row on kernels of dimension strictly below one. |
| dependency | [C429](Yin_C_A0429_v1.md#halving-an-unknown-nullity) | Positive contraction with equal endpoint masses. |
| dependency | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First return for commuting projections and a shift of infinite order. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit size, gate and copy system, matchings and permutation routing. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Degree characters, power formula, routed product, time permutation, lists, and the block operator. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective modification, small-space lift, effective torsion-free inputs and the two certificates. |
| dependency | [C448](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Two-column propagation, lift and spectral calculation on each isolated interval. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented torsion-free group containing all finitely presented torsion-free groups. |

### Decision reviewed-endpoint-circuits

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:32 |
| status | proved |
| reason | The marker tests restrict every kernel vector to exact endpoint patterns. The constant weight blocks realize the address matrix units on that space with arbitrarily small exponent loss, and the interval tests kill the remaining defective components. This gives both injectivity and recursive presentations without computing a fractional dimension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injective positive tests, finite presentation, the prescribed finite abelian variant, all indicated tail exponents, the universal group and the circuit estimate. |
| argument | [Argument](#argument) | Endpoint selection, constant weight matrix units, two marker systems, routing, injectivity on intervals, mass estimates and recursive presentations. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Reduction to an orbit, scalar calculation, common center in all group operations, integral realizations, indexed embeddings and the final circle and presentation steps. |
| dependency | [C780](Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) | One common row on kernels of dimension strictly below one. |
| dependency | [C429](Yin_C_A0429_v1.md#halving-an-unknown-nullity) | Positive contraction with equal endpoint masses. |
| dependency | [C735](Yin_C_A0735_v1.md#decision-reviewed-first-returns) | First return for commuting projections and a shift of infinite order. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit size, gate and copy system, matchings and permutation routing. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Degree characters, power formula, routed product, time permutation, lists, and the block operator. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective modification, small-space lift, effective torsion-free inputs and the two certificates. |
| dependency | [C448](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Two-column propagation, lift and spectral calculation on each isolated interval. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented torsion-free group containing all finitely presented torsion-free groups. |
| review | [R1351](../audits/reviews/Yin_R_A1351_v1.md#finding) | Independent inspection of both estimates, the group and presentation assertions, the universal implication and the mathematical inputs at their invoked scopes. |
