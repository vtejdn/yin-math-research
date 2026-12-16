---
author: Yin
---

# Transferring a rank jump to a stabilizer of an amenable action

For [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) there are two useful ways to approximate a torsion-free group.
One tests all nearby markings.
The other retains a computably enumerable set of true relators, possibly infinite, and considers only groups mapping onto the given group.
The second comparison starts with all finitely generated recursively presentable torsion-free groups, whether or not their matrix ranks are known to be continuous in the first sense.

The [coset windows of C411](Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) and [C418](Yin_C_A0418_v1.md#one-window-on-all-central-cuts) approximate the kernel using regular coefficients from a point stabilizer.
Writing the dimension of those solutions as a difference of two group ring ranks puts the only possible upward error on a matrix over that stabilizer.
This also applies to the jumps tested in [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(k=\mathbb Q\) or \(\mathbb C\).
Use left convolution, the group trace summed on matrix diagonals and rank of the range projection.
For a tuple \(s\) use the marked subgroup \(\langle s\rangle\), allowing repetitions and the identity.
A word matrix has entries in the group algebra over \(k\) of the free group on the indicated letters.
Write \(\operatorname{rk}_s X\) for its rank at \(s\).

Use the following three assertions for a group \(G\).
In each assertion take **every** finite tuple \(s\) in \(G\) and every word matrix \(X\) on that tuple.

* **Continuity.** For every sequence of markings \(s_i\) converging to \(s\) by eventual agreement on each word test,
  \(\operatorname{rk}_{s_i} X\to\operatorname{rk}_s X\).
  Either allow all marked groups or, for torsion-free \(G\), restrict the sequences to torsion-free groups.
  Use the same choice throughout each implication.
* **Tracial approximation.** The same convergence holds for unitary tuples \(s_i\) in finite von Neumann algebras with faithful normal tracial states if all word traces converge to the regular traces at \(s\) and
  \[
             \operatorname{rk}(w(s_i)-1)\to0
                                  \quad\text{whenever }w(s)=1 .
  \]
  The ranks at \(s_i\) then use those traces.
* **Approximation from presentations.** Here \(G\) is torsion-free.
  Put \(N=\ker(F_d\to\langle s\rangle)\) for the marking of length \(d\).
  For every \(\varepsilon>0\) there is a computably enumerable subset \(E\subseteq N\) such that
  \[
     |\operatorname{rk}_{F_d/L} X-\operatorname{rk}_s X|<\varepsilon
       \quad\text{for every }L\triangleleft F_d,\quad
                   E\subseteq L\subseteq N,\quad F_d/L\text{ torsion-free}.     \tag{1}
  \]
  Here \(F_d/L\) has the marked free generators as images.
  There is no effectiveness claim about finding \(E\) from \(s,X,\varepsilon\).

Suppose \(G\) acts amenably on a nonempty set \(\Omega\), using the [Følner convention of C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes).
Then each of these assertions for all the point stabilizers implies the same assertion for \(G\).
The stabilizers need not be normal or finitely generated.
The three implications are separate.
The first two require no maps from the approximating groups to the limit, and their proofs need no determinant hypotheses.

More precisely, suppose that in either of the first two comparisons
\[
                 \limsup_i\operatorname{rk}_{s_i}X
                               -\operatorname{rk}_s X=\delta>0 .               \tag{2}
\]
For every \(\eta>0\) there is a tuple \(h=h(s)\) of words taking values in a single point stabilizer and a fixed matrix \(B\) on that tuple with
\[
              \limsup_i\operatorname{rk}_{h(s_i)}B
                                -\operatorname{rk}_{h}B\ge\delta-\eta .         \tag{3}
\]
If \(X\) has integral coefficients, so does \(B\).
When the ranks of matrices over \(k\langle s\rangle\) lie in a discrete additive subgroup of \(\mathbb R\), one may take \(\eta=0\).
For example this transfers the [jump on the original letters in C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) into a stabilizer whenever the limiting group admits such an action.

The third assertion is equivalent to convergence of the ranks along the directed family of all computably enumerable normal subgroups \(L\subseteq N\) with torsion-free quotient, ordered by inclusion.
One need only test these groups inside [one finitely presented torsion-free group](../literature/pdf/Chi14--arxiv-v4.pdf#page=6).
Consequently under \(\mathsf A_{\rm fp}\), the assertion in A0004, every torsion-free group satisfying the third assertion for \(k=\mathbb C\) has integral complex matrix ranks.
This includes the class generated from all torsion-free groups whose finitely generated subgroups are recursively presentable, by taking subgroups, directed unions and torsion-free groups acting amenably with stabilizers already in the class.
All these conclusions also hold for arbitrarily many iterations of the indicated rules by transfinite induction.
At each finitely generated group so obtained, the equality of the actual division and regular closures in [A0003](../tasks/Yin_T_A0003_v3.md#contract) follows under \(\mathsf A_{\rm fp}\).

## Argument

### A comparison valid on every substitution

Let \(\Gamma=\langle s\rangle\).
For any subgroup \(K\le\Gamma\) and nonempty finite \(F\subset\Gamma/K\), take \(S\subset\Gamma\) finite containing 1 and every label of \(X\) at \(s\), keeping the original formal terms before cancellation.
Write \(X\) as an \(m\)-by-\(n\) matrix and choose a word \(g_c\) representing each coset \(c\in SF\).
Let \(J_F\) have block columns \(g_c I_n\) for \(c\in F\), and use \(J_{SF}\) with blocks of size \(m\) on the outputs.
Form \(B_F\) by transferring each term \(A_w w\) of \(X\) from column \(c\) to row \(b=w(s)c\) with block
\[
                          A_w\, g_b^{-1}w g_c .
\]
Take for \(h\) the finite list of all the words \(g_b^{-1}w g_c\) so used.
At \(s\) they belong to \(K\).
Then \(B_F\) is \(B(h)\) for a word matrix over those letters, preserving integral coefficients when present.

The identity
\[
               XJ_F=J_{SF}B_F,\qquad
               W_F=\begin{pmatrix} B_F\\ J_F\end{pmatrix}                    \tag{4}
\]
uses only free cancellations and the definition of the block positions.
In particular the identity holds for **every** substituted tuple \(t\) of unitaries, even if some of the coset equalities used to select the positions fail there.
Put
\[
                    d_t=\operatorname{rk}_t W_F-\operatorname{rk}_t B_F .
\]
This is the dimension of the closure of \(J_F(t)\ker B_F(t)\), by projecting onto the indicated coordinates or subtracting the dimension of the common kernel.
Polar decomposition on the trace Hilbert space justifies the subtraction for arbitrary finite tracial algebras.
Thus
\[
                             d_t\le n-\operatorname{rk}_t X .                  \tag{5}
\]

Only at the original tuple do we use the coset interpretation.
There the following estimate is the scalar trace case of [C418, (9)](Yin_C_A0418_v1.md#one-window-on-all-central-cuts),
\[
   n-\operatorname{rk}_s X
         -\operatorname{rk}_s X\,\frac{|SF\setminus F|}{|F|}
                     \ \le\ \frac{\nu_K(B_F)}{|F|}
                     \ \le\ d_s\ \le\ n-\operatorname{rk}_s X.                 \tag{6}
\]
Here \(\nu_K\) denotes the kernel dimension with the trace of \(K\).
For the first bound, the window operator on \(\ell^2(K)\) identifies with the restriction from the input cosets \(F\) to the output cosets \(SF\).
Its range projection after this identification is dominated by the compression of the original range projection to the output cosets.
Every coset diagonal block of the latter has trace \(\operatorname{rk}_s X\), by right translation.
This gives the first inequality by subtracting from \(n|F|\).
For the second, let \(p_F\) be the kernel projection of \(B_F\) over the subgroup.
The trace of \(J_Fp_FJ_F^*\) is \(\nu_K(B_F)\), since off-diagonal terms have trace zero by distinct cosets.
It is positive of norm at most \(|F|\), and its support has trace \(d_s\).
This proves (6).

For a prescribed small positive boundary ratio, a window as above can be chosen with \(K=\Gamma\cap G_x\) at one \(x\in\Omega\).
Indeed the action restricted to \(\Gamma\) still satisfies the Følner condition.
Split a finite Følner set into its intersections with orbits and take one with at most the overall boundary ratio.
Identify that orbit with \(\Gamma/K\).
Consequently, for any \(\eta>0\) we can arrange
\[
                    n-\operatorname{rk}_s X-d_s<\eta .
\]
In the discrete case of the statement, \(d_s\) and \(n-\operatorname{rk}_s X\) both lie in the given additive group, since the rank of the identity is one.
The gap then vanishes for a sufficiently small boundary.

### The two sequence comparisons

Rearrange (5) at the substituted tuple and insert the value of the difference at the original tuple to get
\[
 \operatorname{rk}_t X-\operatorname{rk}_s X
 \ \le\
 (n-\operatorname{rk}_s X-d_s)
 +\operatorname{rk}_t B_F-\operatorname{rk}_s B_F
 +\operatorname{rk}_s W_F-\operatorname{rk}_t W_F .                           \tag{7}
\]
For any fixed word matrix \(Y\), convergence of all word traces on unitaries gives
\[
                    \liminf_i\operatorname{rk}_{s_i}Y\ge\operatorname{rk}_s Y .
\]
Indeed choose \(c\) larger than the square of the sum of absolute coefficients.
The trace of \((1-Y^*Y/c)^j\) converges for each \(j\) and decreases to nullity as \(j\to\infty\).
This is the [moment calculation of C772](Yin_C_A0772_v1.md#integer-ranks-before-imposing-the-relation).
For marked groups the traces converge automatically.
Use this lower bound on \(W_F\) in (7), proving (3), including the discrete case.

The tuples \(h(s_i)\) are admissible approximations to \(h(s)\) for the corresponding assertion.
Both the tests on group words and the tracial conditions simply substitute the finitely many words of \(h\).
Ranks of word matrices at tuples in a subgroup agree with the ambient ranks by the right coset decomposition.
Thus the stabilizer hypothesis rules out (2) in each case.
The lower bound on \(X\) gives convergence.

### Keeping enumerably many relators

Suppose now \(G\) is torsion-free and every stabilizer has approximation from presentations.
Fix \(\varepsilon>0\) and take the first term on the right of (7) less than \(\varepsilon/3\).
Apply the assertion to the tuple \(h\) in \(G_x\) for \(B\) and tolerance \(\varepsilon/3\).
Substitute the words of \(h\) into the resulting computably enumerable list, obtaining a computably enumerable list of true relators at \(s\).
If a torsion-free marked group on \(t\) satisfies this list and maps onto \(\Gamma\) by \(t\mapsto s\), the subgroup on \(h(t)\) is also torsion-free and maps onto the subgroup on \(h(s)\).
Its marked kernel lies between the required list of relators on those letters and the true kernel there.
The middle difference in (7) is therefore less than \(\varepsilon/3\).

Add a finite list of true relators at \(s\) ensuring
\[
           \operatorname{rk}_t W_F>\operatorname{rk}_s W_F-\varepsilon/3,
           \qquad \operatorname{rk}_t X>\operatorname{rk}_s X-\varepsilon .
\]
Indeed for each inequality fix a sufficiently high power in the moment argument and record the positive word equalities needed in its trace.
Every inequality of words true at \(s\) holds automatically at \(t\) by the map onto \(\Gamma\).
Now (7) gives (1) for the combined list.

### Directed families of covers

For a computably enumerable \(E\subseteq N\) let \(L(E)\) be the least normal subgroup containing \(E\) and closed under taking roots of positive powers.
It lies in \(N\), is computably enumerable by listing finite deductions and gives a torsion-free quotient.
This also follows from [Chiodo, Proposition 3.8](../literature/pdf/Chi14--arxiv-v4.pdf#page=5).
For the related enumeration of torsion in [Lemma 3.6 of arXiv v4, p. 5](../literature/pdf/Chi14--arxiv-v4.pdf#page=5) only positive exponents can witness finite order.
The range printed there includes zero under [§2.1, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3), and a zeroth power would accept even a generator of the infinite cyclic group.
Ignoring that exponent suffices, as in the positive root rule above, with no change to the lemma or Proposition 3.8.
Applying this operation to unions of two lists shows directedness.
Assertion (1) implies convergence on the directed family by taking the stage \(L(E)\).

Conversely suppose the ranks converge on the family.
Choose a stage \(L_0\) beyond which the error is less than \(\varepsilon/2\).
Add to \(L_0\) finitely many elements of \(N\) that ensure the lower bound \(\operatorname{rk}_t X>\operatorname{rk}_s X-\varepsilon\) by the moment argument for covers.
If an arbitrary intermediate torsion-free quotient satisfying this enlarged list has rank at least \(\operatorname{rk}_s X+\varepsilon\), finitely many of its word tests suffice to force rank strictly above \(\operatorname{rk}_s X+\varepsilon/2\).
Add just the positive equalities of this test to the enlarged list and apply the root closure operation.
The new kernel is contained in the intermediate kernel, so all the inequalities of the test survive too.
This gives a computably enumerable stage contradicting the choice of \(L_0\).
It proves (1).

If every finitely generated subgroup is recursively presentable, each \(N\) is computably enumerable.
One can enumerate consequences of a recursive presentation using fixed representatives of the marked elements.
Then \(E=N\) works in (1).
Every directed stage is a recursively presentable torsion-free group and embeds in the single group of [Chiodo, Theorem 3.9](../literature/pdf/Chi14--arxiv-v4.pdf#page=6).
Thus \(\mathsf A_{\rm fp}\) makes the stage ranks integral, hence their limits integral.
Every group ring matrix uses a finite tuple, so this proves the rank conclusion.
Each assertion is inherited by subgroups and directed unions by the same finite-tuple observation, giving the claimed iterations.
The closure conclusion follows by [C810](Yin_C_A0810_v1.md#locality-and-the-finitely-presented-assertion), since integral matrix ranks force the actual regular closure to be a division ring.

The argument requires no relation between the action and the approximating markings beyond the specific words in (4).
For an arbitrary torsion-free group we have not obtained a covering family satisfying (1) or an action to which one of the transfers applies with known stabilizer hypotheses.

## Current assessment

[Selected decision](#decision-reviewed-stabilizer-jumps)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T17:12 |
| status | open |
| reason | The rank comparison on substitutions and the approximation assertions for all stabilizers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three transfers, the quantitative lower bound for jumps, directed convergence and the conditional applications to torsion-free groups. |
| argument | [Argument](#argument) | Formal window identity, comparison on the actual cosets, sequence and presentation bounds, and convergence for intermediate kernels. |
| dependency | [C411](Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Følner convention and selection in one orbit. |
| dependency | [C418](Yin_C_A0418_v1.md#decision-reviewed-exact-windows) | Scalar trace comparison on the original cosets, also proved here from the window and the trace. |
| dependency | [C772](Yin_C_A0772_v1.md#integer-ranks-before-imposing-the-relation) | Lower semicontinuity by moments, without the later integrality assumption. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=5) | Proposition 3.8 and Theorem 3.9 for recursive presentations and one ambient finitely presented torsion-free group. |
| dependency | [C810](Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit) | The implication from integral ranks to a division ring and equality of closures. |
| support | [C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) | The quantitative jump to which the stabilizer bound applies. |

### Decision reviewed-stabilizer-jumps

| Field | Value |
| --- | --- |
| date | 2026-12-16T17:22 |
| status | proved |
| reason | The formal matrix identity survives every substitution, and only the original marking needs a Følner estimate. The independent review confirms the three transfers and directed-family test, including the conditional rank and closure conclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three transfers, the quantitative lower bound for jumps, directed convergence and the conditional applications to torsion-free groups. |
| argument | [Argument](#argument) | Formal window identity, comparison on the actual cosets, sequence and presentation bounds, and convergence for intermediate kernels. |
| dependency | [C411](Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Følner convention and selection in one orbit. |
| dependency | [C418](Yin_C_A0418_v1.md#decision-reviewed-exact-windows) | Scalar trace comparison on the original cosets, also proved here from the window and the trace. |
| dependency | [C772](Yin_C_A0772_v1.md#integer-ranks-before-imposing-the-relation) | Lower semicontinuity by moments, without the later integrality assumption. |
| dependency | [Chiodo](../literature/pdf/Chi14--arxiv-v4.pdf#page=5) | Proposition 3.8 and Theorem 3.9 for recursive presentations and one ambient finitely presented torsion-free group. |
| dependency | [C810](Yin_C_A0810_v1.md#decision-reviewed-evaluation-near-the-limit) | The implication from integral ranks to a division ring and equality of closures. |
| support | [C809](Yin_C_A0809_v1.md#decision-reviewed-original-letters) | The quantitative jump to which the stabilizer bound applies. |
| review | [R763](../audits/reviews/Yin_R_A0763_v1.md#finding) | Independent review of the window calculation, sequence and presentation tests, Chiodo inputs and conditional conclusions. |
