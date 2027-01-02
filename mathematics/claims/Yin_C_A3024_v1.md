---
author: Yin
---

# Arbitrarily large loss along one orbit of boundedly invertible sparse matrices

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I asked on 2 January 2027 UTC how much the fixed-template question changes when every inverse must be bounded.
The sparse examples of [C1222](Yin_C_A1222_v1.md#statement) have growing size.
Here the power read with three shifts allows the size to stay fixed.
For the torsion-free construction, several occurrences of the same variable can be combined even though the available contractions need not be projections.

## Statement

### A single entry

Use regular left convolution on the discrete group, summed group trace \(\mathrm t\), \(b_M(u)=\mathrm t\mathbf1_{(0,u]}(|M|)\) and \(\mathcal P(M)=\mathrm t\log |M|\) for boundedly invertible \(M\).
Consider the following three cases.

| Hypothesis | Output group \(J\) |
| --- | --- |
| None | Finitely presented, every torsion order dividing two |
| Failure of complex strong Atiyah on torsion-free groups | Finitely generated torsion-free |
| Failure already on finitely presented torsion-free groups | Finitely presented torsion-free |

In each case there are \(s,x\in J\) generating a free group of rank two and a single sequence
\[
           M_j=M_*-e_a s^j x s^{-j}e_b^*,\qquad (M_*)_{ab}=0,
                        \qquad j\ge0,                                 \tag{1}
\]
over \(\mathbb Z J\), with at most three signed terms per row and per column counting multiplicity.
Every \(M_j\) is boundedly invertible.
For every total computable \(g:\mathbb N_0\to\mathbb N_0\), infinitely many indices have
\[
                              \mathcal P(M_j)<-g(j).                 \tag{2}
\]
No word algorithm for this ambient group is asserted.
Given any **one** total computable \(g_*:\mathbb N_0\to\mathbb N_0\), one can require on the same sequence as (2) that \(\mathcal P(M_j)<-j-g_*(j)\) at every index.
The group and sequence in this last assertion may depend on the function.
In the second case one may prescribe any function \(g_*:\mathbb N_0\to\mathbb N_0\) there, including a noncomputable one.

In particular, a finite lower bound on each orbit (1) of boundedly invertible matrices in the second or third group class implies the corresponding complex strong Atiyah assertion.
This implication concerns a fixed size and a fixed coefficient budget on each orbit.
It does not prove or disprove either rank assertion.

## Argument

### Bounded inverses in the arithmetic inputs

Take a rational \(0<\delta<10^{-9}\).
For \(P=2^m\) with all sufficiently large multiples \(m\) of \(2000\) there are effective integral matrices \(A_P\) over torsion-free groups, of sizes \(k\) with signed circuits of \(s_0\) gates, satisfying
\[
  \begin{split}
       &A_P\text{ is boundedly invertible},\qquad
                   b_{A_P}(2^{-P/4})\ge n,\\
       &N=2k+3s_0\le nP^{1-\delta},\qquad 1\le n\le P^H              \tag{3}
  \end{split}
\]
for a fixed integer \(H\).
Use [C1222 (5)–(8)](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
The two copies of the arithmetic group are free factors, with central infinite-order labels \(\zeta_1,\zeta_2\) in the individual factors.
In the last \(n\) coordinates the Schur complement after the invertible diagonal pivot has the form
\[
                    (2-\zeta_1-\zeta_2)\operatorname{diag}(c_i)
\]
with nonzero rational \(c_i\) and \(4\max_i |c_i|\le2^{-P/4}\).
Indeed the denominator in C1222 is the product of \(\lfloor P/m\rfloor\) primes larger than \(P\), and the numerator logs are \(O(P^{1-10^{-9}})+O(\log P)\).
The free tree bound in that argument gives real part at least \(2-\sqrt3\) for the first factor.
Both the complement and the whole matrix are boundedly invertible.
Solving the pivot equations above the last \(n\) coordinates gives an input graph with a contractive coordinate left inverse.
This proves the spectral bound by [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
The power slack in (3) absorbs the fixed cost factor and the added \(O(n)\) gates in C1222, with \(n\) polynomially bounded as in [C1396 (13)](Yin_C_A1396_v1.md#keeping-the-exponent-in-a-finite-presentation).

For effectivity use the [decidable certificate search of C1114](Yin_C_A1114_v1.md#effective-small-spaces) with the following test for the last step.
Use the free product of two copies of one of the tested central extensions there, with the specified infinite-order central generator in each copy.
Use the uniform word algorithm on those copies and free reduction.
Search for a signed circuit, the partition at the final \(n\) coordinates, a rational group-ring inverse for the pivot and a list of nonzero rationals giving the displayed Schur complement.
Test both inverse identities, that complement, the bound on the \(c_i\) and the two size inequalities by exact comparisons.
The two-copy construction supplies these data for every sufficiently large admissible \(m\), with \(H\) and a starting index chosen once.
This gives a computable sequence with uniform recursive presentations.

Use [C3023](Yin_C_A3023_v1.md#a-lower-bound-through-a-fixed-number-of-equations), taking rational \(\varepsilon>0\) so small that
\(\gamma=\delta-(H+1)\varepsilon>0\).
It gives one fixed integral Gram matrix template \(Y\) with evaluations \(Y_P\) boundedly invertible in the chosen torsion class.
For some \(a,c>0\) and all sufficiently large admissible \(P\),
\[
                       b_{Y_P}(e^{-aP})\ge c P^{-1+\gamma}.         \tag{4}
\]
In fact the threshold in C3023 is a fixed multiple of \(2^{-P/2}\) and the dimension is at least \(n/(C N^{1+\varepsilon})\).
In the two cases with finite presentations to be obtained we have uniform recursive presentations for the groups generated by the actual markings.
Indeed one can enumerate the relations on those words in the recursive presentations of the extensions.
In the remaining case only the marked groups and the inequalities are needed, without effectivity of their presentations.

### Choosing one label and keeping every evaluation invertible

Use the positive template
\[
                   Y+\big(|1-u|^2+|1-v|^2\big)I
\]
with two new labels.
There are two types of markings to assign at index \(j\).
One uses the free group on all the formal labels, and is bounded below by the free tree estimate of [C3022 (3)](Yin_C_A3022_v1.md#comparing-the-three-returns), since \(Y\) is a Gram matrix.
The other uses one of the marked groups in (4), with \(u=v=1\).

Any sequence of these markings can be put on pairs
\[
                                y_j=s^j x s^{-j},\quad y'
\]
in one finitely generated group.
Use the [diagram of C3020](Yin_C_A3020_v1.md#putting-the-table-on-conjugates), with the prescribed markings on differences \((j,0)\), and a fixed free marking at all other differences.
Include the stable letter \(d\) fixing \(s\) and inverting \(x\), so \(d y_j d^{-1}=y_j^{-1}\).
In this construction \(s,x\) freely generate.
Each pair group retracts onto either cyclic generator, and the HNN and finite amalgam normal forms apply equally to torsion-free vertex groups.
In particular all torsion remains of order dividing two in the first case and there is none in the other two cases.

If the pair markings are uniformly recursively presented, so is the resulting group.
In detail, in the [pair presentation of C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) enumerate the given relators of each group on its labels.
Add the finite free-list relations on that pair and express its labels by the fixed words in the two pair generators.
Enumerate this for the countable pairs and write the vertices as shift conjugates of the two initial generators, adjoining the shift relations and the two relations for \(d\).
These operations only require enumerations.
On each position we may therefore begin with the free marking and issue the relators of the second type when a specified computation halts.

After recovery of the original labels the template is now a fixed word matrix in \(y_j\) and fixed labels.
Use the [linearization by multiplication equations in C3017](Yin_C_A3017_v1.md#a-single-entry), before imposing any marker equations.
It gives \(H(y)=A+yB\) for the variable \(y\), with \(A\) fixed integral and \(B\) an ordinary integer matrix.
Here \(y=y_j\), distinct from the fixed second pair generator \(y'\).
The auxiliary pivots are signed group elements.
Thus \(H(y_j)\) is boundedly invertible and retains (4) on markings of the second type up to a constant dilation, by the graph lift.
For
\[
                  T(y)=H(y)^*H(y)=T_0+\sum_{i=1}^{h} A_i y B_i       \tag{5}
\]
use \(y^{-1}=d y d^{-1}\) and write each varying outer product separately.
The matrices \(A_i,B_i\) are a fixed integral column and row respectively, and \(T_0=A^*A+B^*B\).
Use \(h\ge1\) by adding a zero term if needed.
At every designated marking \(T(y)\) is positive boundedly invertible.
Its threshold for (4) is squared.

### One occurrence without a rational projection

Use the endpoint contraction \(f\) of [C3021](Yin_C_A3021_v1.md#two-endpoint-masses) in the two conditional cases.
Use an involution average in the first case.
Thus the two endpoint masses equal some \(\theta>0\), and every inverse in the given rational expression is bounded.
On a new independent factor take \(h\) copies with infinite cyclic generator \(t\) rotating the positions.
Use the positive contraction
\[
                        q=f_0\prod_{i=1}^{h-1}(1-f_i),
                          \qquad V_i=t^i q\quad(1\le i\le h).
\]
Its one-eigenspace has trace \(\theta^h\).
For \(a\not\equiv0\bmod h\) put \(q'=t^a q t^{-a}\).
The values of \(q,q'\) on the joint spectrum are probabilities of distinct single-success patterns in independent binary trials with the specified probabilities.
Hence \(q+q'\le I\) and \(qq'\le(I-q)(I-q')\).

For every vector pair \(\xi,\eta\) this gives
\[
            |\langle q t^a q\xi,\eta\rangle|
                 \le \|(I-q^2)^{1/2}\xi\|\,
                      \|(I-q^2)^{1/2}\eta\|.                        \tag{6}
\]
Indeed \(q t^a q=q q' t^a\), and the ratio of \(q q'\) to
\(\sqrt{1-q^2}\sqrt{1-(q')^2}\) in scalar spectral variables is at most one, taking value zero if the denominator vanishes.
The inequality follows by moving the second square root through \(t^a\).
This use of the spectral theorem is only a comparison.

Take an integer \(K\) exceeding \(1+\sum_{i\ne l}\|A_i\|\|B_l\|\), using formal coefficient bounds, and form
\[
      S(y)=K(I-q^2)I_{\rm mat}+q^2 T_0+
                \Big(\sum_i A_i V_i^*\Big)y\Big(\sum_l V_l B_l\Big).
\]
The independent group factor ensures that each \(V_i\) commutes with the original coefficients and \(y\).
The diagonal terms therefore complete \(q^2T(y)\).
For the off-diagonal terms apply (6) to \(B_l\xi\) and \(A_i^*\xi\) with the unitary \(y\) on one of them.
The definition of \(K\) gives
\[
                      \operatorname{Re} S(y)\ \ge\
                         (I-q^2) I_{\rm mat}+q^2 T(y).
\]
The right hand side is bounded below by the smaller of one and a positive lower bound for \(T(y)\), by commutation.
The same real part holds for the adjoint, so \(S(y)\) has a bounded inverse.

On the one-eigenspace of \(q\) all mixed terms vanish by (6) and \(S(y)\) equals \(T(y)\).
Thus \(S(y)\) retains at least \(\theta^h\) times the small spectral mass of \(T(y)\), by applying [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) to the product subspace.
No projection onto the one-eigenspace occurs in the formula.

Compute \(S(y)\) by auxiliary equations with a single row \(w-yz\) for the varying multiplication, using a separate input \(z\) and output \(w\).
All other operations use only fixed expressions with bounded inverses, and one can give each occurrence its own variables.
Elimination as in [C3021](Yin_C_A3021_v1.md#keeping-a-lower-norm-bound) shows the whole square system boundedly invertible.
Clear fixed denominators in the other rows alone and use [the separate copy and partial sum equations of C3017](Yin_C_A3017_v1.md#a-single-entry).
The new pivots are identities and the moving entry stays alone with coefficient \(-1\).
Every step preserves the threshold up to a fixed enlargement by the coordinate lift and the fixed row dilations.
These operations produce (1).

### The loss at the selected indices

All constants in the spectral transfers can be fixed independently of the table, since the template size, coefficient bounds and endpoint mass are fixed in advance.
For each assigned copy of the second type with parameter \(P\), at the corresponding index the result satisfies
\[
              b_{M_j}(e^{-a'P})\ge c'P^{-1+\gamma}
\]
for fixed \(a',c'>0\), after increasing the starting threshold on \(P\).
The positive part of the logarithm is bounded in trace by a fixed constant from the size and absolute coefficient sum.
Thus there are integers \(C_0,C_1\ge1\) such that at every such position
\[
                    \mathcal P(M_j)\le C_0-P^\gamma/C_1.           \tag{7}
\]
The integrals are finite because every evaluation is boundedly invertible.

Here is the choice of markings, allowing two requests at each index.
From the start take the direct sum of **two** copies of the positive template with the extra labels, on separate marking lists of a direct product.
Use the combined marking as the input to each pair construction.
All the preceding operations apply to this fixed larger matrix and either assigned second-type copy suffices for the estimate.
In particular the constants in (7) are chosen for the two-copy construction.
Fix a computable function assigning to \(n\ge0\) an admissible \(P\) large enough for (7) to be strictly below \(-n\).
One can hard-code the two integers, the rational exponent and the finite initial threshold.
There is no claim of an algorithm to determine these constants from a rank failure.

Given \(g_*\), assign the first copy at \(j\) to the second type with request \(j+g_*(j)\).
On the other copy start with the free marking.
If program \(j\) on input \(j\) halts with nonnegative integer output \(n\), impose the second-type relations for request \(n\).
This gives a uniformly recursively presented table in the two cases needing finite presentation, by enumerating the commuting relations of the two direct factors from the start and simulating the program before listing the extra relations.
Thus (7) forces \(\mathcal P(M_j)<-j-g_*(j)\) at every index.
Infinitely many padded programs compute any given total computable \(g\), so the second copy gives (2) for infinitely many \(j\).
In the unrestricted finitely generated construction choose the resulting table directly, regardless of effective presentations or computability of \(g_*\).

When a finite presentation is required, the entire resulting group has a recursive presentation.
The fixed input for \(f\) is finitely presented in these two cases, and there are only finitely many extra product and shift operations after the diagram.
Embed by [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) at the [accepted scope](../audits/literature/Chi14/readme.md#yin), preserving the orders of torsion elements.
The spectra, inverse norms and all the regular traces persist by right coset decomposition.
This proves the assertions.

## Current assessment

[Selected decision](#decision-reviewed-invertible-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One varying group element in one entry, bounded inverse at each index, and negative logarithms exceeding any computable loss bound infinitely often. Two separate conditional implications for torsion-free groups. |
| argument | [Argument](#argument) | Effective boundedly invertible arithmetic inputs, simultaneous prescriptions and the mixed term estimate using one endpoint pattern, followed by two requests per index. |
| dependency | [C3023](Yin_C_A3023_v1.md#statement) | Boundedly invertible Gram template with the fixed spectral transfer, torsion control and uniform presentations. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The two free copies and their small boundedly invertible Schur complement. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Arithmetic groups with decidable word problems and the effective search for circuit data. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Polynomial bound on the number of small directions and the exponent comparison with the circuit size. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison and graph lifts. |
| dependency | [C3022](Yin_C_A3022_v1.md#decision-reviewed-return-bounds) | The free tree bound in the case of the free marking. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The diagram with freely conjugated variables and a single simultaneous reversing letter. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Cyclic retractions, free lists and the explicit pair presentation. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Linearization, keeping a single entry when clearing fixed rows, and sparse equations. |
| dependency | [C3021](Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) | Positive endpoint contractions with bounded inverses, and elimination with fixed boundedly invertible pivots. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 preserving torsion orders for a recursive presentation. |

### Decision reviewed-invertible-orbit

| Field | Value |
| --- | --- |
| date | 2027-01-02T04:55 |
| status | proved |
| reason | The effective two-copy Schur complement has a bounded inverse and keeps the required small subspace. The penalty for leaving the chosen pattern dominates all mixed terms of the single-occurrence realization. Each evaluation is invertible, and two independent requests in the table give the simultaneous loss rates with the stated presentation choices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One varying group element in one entry, bounded inverse at each index, and negative logarithms exceeding any computable loss bound infinitely often. Two separate conditional implications for torsion-free groups. |
| argument | [Argument](#argument) | Effective boundedly invertible arithmetic inputs, simultaneous prescriptions and the mixed term estimate using one endpoint pattern, followed by two requests per index. |
| dependency | [C3023](Yin_C_A3023_v1.md#decision-reviewed-invertible-size) | Boundedly invertible Gram template with the fixed spectral transfer, torsion control and uniform presentations. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The two free copies and their small boundedly invertible Schur complement. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Arithmetic groups with decidable word problems and the effective search for circuit data. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Polynomial bound on the number of small directions and the exponent comparison with the circuit size. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace comparison and graph lifts. |
| dependency | [C3022](Yin_C_A3022_v1.md#decision-reviewed-return-bounds) | The free tree bound in the case of the free marking. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The diagram with freely conjugated variables and a single simultaneous reversing letter. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Cyclic retractions, free lists and the explicit pair presentation. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Linearization, keeping a single entry when clearing fixed rows, and sparse equations. |
| dependency | [C3021](Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) | Positive endpoint contractions with bounded inverses, and elimination with fixed boundedly invertible pivots. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 preserving torsion orders for a recursive presentation. |
| review | [R3018](../audits/reviews/Yin_R_A3018_v1.md#finding) | Independent review of all three cases, spectral estimates, recursive constructions and applicability of the upstream inputs. |
