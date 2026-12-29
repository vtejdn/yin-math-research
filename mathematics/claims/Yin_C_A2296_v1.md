---
author: Yin
---

# Which side of a dyadic recursion can be a finite expression?

I obtained the tests and construction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route), [S3](../strategies/Yin_S_A0003.md#route), [S10](../strategies/Yin_S_A0010.md#route) and [S13](../strategies/Yin_S_A0013.md#route).
In the direct spectral test of C2292, the positive contraction can have a divergent logarithm even when the unitary implementing the recursion belongs to the rational regular closure.
We distinguish these two requirements and measure the cost of approximating the contraction.
The construction uses the pair of streams and the periodic action of C2202.

## Statement

Use left convolution, regular trace \(\tau\) summed on matrix diagonals for rank, and the actual star-regular closure \(R_K(G)\) of \(KG\) in the affiliated ring, for \(K=\mathbb Q,\mathbb C\).
Finite expressions here use arithmetic, matrices, adjoints and relative inverses.
For a projection \(e\) of trace \(d>0\), a scalar positive operator \(0\le X\le1/2\) and a two by two unitary \(U\), put
\[
            \Delta(U,X,e)
              =\operatorname{rk}\big(U(X\oplus X)U^*
                                      -(X^2\oplus e/2)\big).        \tag{1}
\]
The word scalar means size one over the indicated algebra.
The trace on this size is a probability trace.

### Requiring a finite expression for the unitary

Take one of the following rows.

| Assertion | Groups for the tests |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract) | The single universal finitely presented torsion-free group of C1093 |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract) | All finitely generated torsion-free amenable groups |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), equivalently universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) | All finitely generated torsion-free groups |

The assertion is equivalent to
\[
          \boxed{\quad\Delta(U,X,e)\ge d/3
               \quad\text{for all }U\text{ over }R_{\mathbb C}(G).\quad}  \tag{2}
\]
One may take \(X,e\) even in an arbitrary finite tracial extension with the same trace.
It is also equivalent to excluding exact equality of the two operators in (1) with \(U\) over \(R_{\mathbb Q}(G)\), \(e,X\) in the original group von Neumann algebra and \(d=1/8\).

Under failure one can attain that equality with \(e\) also in \(R_{\mathbb Q}(G)\).
The support of \(X\) is \(e\), and its tracial law in this corner with normalized trace is
\[
                   \sum_{j\ge0}2^{-j-1}\delta_{\lambda_j},
                         \qquad \lambda_j=2^{-2^j}.                  \tag{3}
\]
Each atom projection lies in \(R_{\mathbb Q}(G)\).
For the same \(U,e\) there are \(0\le X_n\le1/2\) in \(R_{\mathbb Q}(G)\) for \(n\ge1\) such that
\[
        \begin{split}
           \operatorname{rk}(X-X_n)&=d\,2^{-n},
             &\|X-X_n\|&=\lambda_n,\\
           \Delta(U,X_n,e)&\le4d\,2^{-n}.
        \end{split}                                                  \tag{4}
\]
The graph of \(X_n\) is a coordinate projection of the kernel of an integral group-ring matrix with total absolute coefficient sum \(O(n)\).
The implied constant is fixed for the example.
We count one group label as one term, independently of its word length.
There is also an unconditional example with these properties on a finitely generated amenable group with torsion.

### Requiring a finite expression for the other operator

Let the group satisfy \(D(G)\), meaning that the omitted-zero logarithm of every square integral matrix is nonnegative.
This includes the amenable row and the example with torsion.
Fix any form of finite expression for \(T\) over \(R_{\mathbb C}(G)\), of output size one.
Allow all group labels and complex coefficients to vary and allow \(T\) to be unbounded.
For each fixed \(d_*>0\) there is a uniform positive lower bound for
\[
             \operatorname{rk}\big(U(T\oplus T)U^{-1}
                                      -(T^2\oplus e/2)\big)           \tag{5}
\]
over all such groups and all \(d\ge d_*\).
Here \(e,U\) may even be taken in an arbitrary finite tracial extension, with \(U\) any affiliated unit of size two.
There is also a positive lower bound for the rank distance of \(T\) from any operator with the atoms of (3) on a corner of trace at least \(d_*\), meaning nullity at least \(d_*2^{-j-1}\) at \(\lambda_j\) for each \(j\).

For a quantitative bound let the graph of \(T\) be a coordinate projection of an integral kernel as in (4), with total absolute coefficient sum \(s\).
Write \(\epsilon\) for the rank in (5) or the rank distance in the preceding assertion with corner trace \(d\).
Then for every positive integer \(n\),
\[
                 \boxed{\qquad
                  s\ \ge\ \log 2\,\big(dn/2-(2^n-1)\epsilon\big).
                  \qquad}                                           \tag{6}
\]
Thus (4) has optimal linear order in this cost in the amenable examples, even allowing a different group satisfying \(D\) for each approximation to the spectral law in the stated rank sense.
The results give no decision on the three assertions or the torsion-free determinant questions in [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Argument

### Two immediate rank bounds

Let \(\epsilon=\Delta(U,X,e)\).
The kernel of \(X-1/2\) has trace at least \((d-\epsilon)/2\) by subtracting \(I/2\) on both sides of (1) and using the rank triangle inequality.
Right multiplication of the difference by \(U\) gives first row entries \(U_{1j}X-X^2U_{1j}\), each of rank at most \(\epsilon\).
On that kernel they give \((1/2-X^2)U_{1j}\).
The left factor has bounded inverse, so each \(U_{1j}\) has kernel of trace at least \((d-3\epsilon)/2\).
Ranks on the original algebra are unchanged in the extension.
If the row assertion holds then every nonzero scalar in \(R_{\mathbb C}(G)\) has rank one.
Indeed integral ranks on the group ring give integral ranks on graphs and expressions by C837.
In the amenable case use the division ring under the domain hypothesis as in C2189, and for the universal deletion equivalence use C2090.
At least one first row entry is nonzero, proving (2).

For (5) denote the rank error by \(\epsilon\) and put \(b_j=\nu(T-\lambda_j)\).
One has
\[
              2b_0\ge d-\epsilon,\qquad
              2b_{j+1}\ge b_j-\epsilon,\qquad
              b_j\ge d\,2^{-j-1}-\epsilon .                         \tag{7}
\]
Indeed the kernel for \(\lambda_j\) is contained in the kernel of \(T^2-\lambda_{j+1}\) on affiliated columns, and conjugation by a unit preserves rank.
The last inequality also follows immediately from the rank distance hypothesis in the second test.

### Uniformity with arbitrary complex coefficients

For (6) take the integral kernel \(\ker L\) in the hypothesis.
Its projection to the two graph coordinates is over the rational regular closure by C837.
Apply [C676 (1)](Yin_C_A0676_v1.md#statement) first to \(L\) on the full domain and then to the coordinate projection on its kernel.
For the resulting height \(H\) this gives
\[
           H(\operatorname{graph}T)\le H(\ker L)
                       \le\mathcal P(L)\le\mathrm t |L|\le s ,
\]
using the contraction bound on coordinate projection and the trace norm triangle inequality on signed terms.
The graph gives \(T\) over that same closure by composing the inverse input map on the graph with the output projection, using relative inverses.
The rational graph bound of [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) and (7) prove (6) by summing \(b_j2^j\log 2\) for \(0\le j<n\).

Suppose now that (7) holds with \(d=d_*>0\) and errors tending to zero for a fixed form with varying labels and arbitrary scalar coefficients.
Use the projected graph system of C837 and the last part of the proof of C2294.
We get one shape of pencil \(P(w,z)\) on the marked group labels with polynomial dependence on finitely many complex scalar slots \(w\).
Conjugates of coefficients have their own slots.
At each given evaluation, the ordinary nullity excess above the generic nullity at \(z=\lambda_j\) is \(b_j\).
This follows by retaining the common freedom in the lifts of the input and subtracting it at generic \(z\).
Choose one \(z_*\in\mathbb C\) of generic nullity for all evaluations in the sequence.
The exceptional sets are countable by C1022, or by the ordinary mass bound of C2294.

Pass to the subgroups generated by the marked lists.
The determinant sign, all ranks and all relative inverses are preserved by right cosets.
Pass to a subsequence converging as marked groups, by diagonalizing the answers to word equalities.
The limit still satisfies \(D\) and the ranks of every fixed complex word matrix converge by [C476, part 3](Yin_C_A0476_v1.md#statement).
This convergence is uniform in the coefficients on each fixed shape and support by [C972](Yin_C_A0972_v1.md#statement).
Indeed use as letters the finite word supports, with convergence of all star moments by the marking, hence convergence of the fixed affine resolvent traces there.
The uniform conclusion for those traces gives uniform rank convergence by taking arbitrary scalar dilates and then their limit at infinity.
Thus on the **one** limit group, using the varying scalar tuples \(w_i\), we have for every fixed \(j\)
\[
 \liminf_i\big(\nu P(w_i,\lambda_j)-\nu P(w_i,z_*)\big)
                                                \ge d_*2^{-j-1}.    \tag{8}
\]

Pass to a smallest Zariski closed set containing infinitely many terms, counting repetitions, and keep the terms there.
Such a minimal set \(Y\) exists by Noetherianity and is irreducible.
For each of our countably many ranks the values along this sequence converge to the maximum on \(Y\), since every rank sublevel strictly below that maximum is a proper closed subset by C1022 and contains only finitely many terms.
A single \(w\in Y\) attains all those maxima.
For instance take the countable field generated over the rationals by coefficients of equations for \(Y\) and for the proper sublevels at rational thresholds below each maximum.
The coordinate domain over this field obtained by dividing out all polynomials over it vanishing on \(Y\) embeds into \(\mathbb C\) over the field.
Use a transcendence basis for its fraction field, sending its finitely many basis elements to algebraically independent complex numbers and extending over the algebraic part.
The images of the coordinates give the required point.
This argument includes a constant subsequence.

Consequently the one fixed pencil \(P(w,z)\) has rank drops at least \(d_*2^{-j-1}\) at every \(\lambda_j\), since the minimum nullity over \(z\) is at most the value at \(z_*\).
It need not describe a graph after specializing the independent slots.
But the rectangular pencil bound (2) of C2294 contradicts these drops, whose sum weighted by the heights diverges.
This proves both uniform positive gaps.

### A shift and a flip on a fixed corner

In each failure case take a finitely generated torsion-free lamp group \(K\) with a projection \(b\in R_{\mathbb Q}(K)\) of trace \(1/2\).
Use C1093 for the universal finitely presented row, C1402 for the amenable row and C2189 as in C2196 for the unrestricted row.
The first choice is recursively presented and the amenable choice is amenable.
For the unconditional example take \(K=C_2\) and the average of its two elements.
Use independent copies in a restricted direct sum.

We describe the additional permutations needed in [C2202](Yin_C_A2202_v1.md#a-torsion-free-amenable-group-of-shifts).
In that action the ordinary sites are a product \(Y\times\mathbb Z\), with the second coordinate shifted by \(S\).
Indeed the cyclic factor of \(S\) is separate and the coset subgroup has no such coordinate.
Write \(o,fo\) for the two stream indices at level zero and use \(A^{-i}o,A^{-i}fo\) at level \(i\), suppressing position zero.
The stream pairs for different levels are disjoint.
The old labels \(A,t,f\) act on indices alone.
Retain the two spare sites and the two transpositions of individual sites used there.

Add permutations \(\delta,\gamma\) of the stream indices, acting at all positions and fixing the spare sites.
Let \(\delta\) interchange the two streams of level one only.
Let \(\gamma\) exchange the pairs of levels zero and one in order, leaving all other indices fixed.
Use the semidirect product of the finitely supported permutations of the index set \(Y\) by the original solvable group acting on it, then the semidirect product with the finitely supported permutations of the full site set as normal subgroup.
Take the subgroup generated by the prescribed labels in this iterated product.
Both added normal groups are locally finite, so this group of labels is amenable.
Its word problem is decidable by the same coordinate calculation as in C2202, since equality of cosets is decidable and one can compute every prescribed permutation on a finite set.

Lift to the group of integral edge counts and endpoints of C2202, so the resulting group of shifts is torsion-free, finitely generated and amenable, with decidable word problem.
This use of the lift requires only the given finite generating list and the quotient action, regardless of orders of individual permutations.
Let it act on the lamp groups by those permutations and form the semidirect product.
It is finitely generated since the original action already has finitely many site orbits.
It is torsion-free when \(K\) is torsion-free, amenable when \(K\) is amenable and recursively presented when \(K\) is recursively presented.
For the last assertion one can enumerate the shifted lamp relations and the identifications and commutations at equal and unequal sites, together with the shift group relations.
Adjoin also an independent central infinite cyclic factor with generator \(v\).
Call the resulting group \(J\).
In the first row embed \(J\) into the specified universal group, which retains traces, ranks and the indicated operations.

Take \(C\) of trace \(1/4\) on the spare sites as in [C2202 (3)](Yin_C_A2202_v1.md#reading-a-comparison-on-a-common-corner).
In the trace normalized on \(C\) the events \(b_i\) of first disagreement of type \(+\) in each pair, looking from position zero onwards, are independent fair bits.
They lie in \(R_{\mathbb Q}(J)\) by the next disagreement calculation with the two spare sites there.
That calculation uses only the old permutations, the same action on the bits and the infinite-order shift \(S\).
With the unit of this corner written \(C\), put
\[
  e=b_0,\qquad p=e b_1,\qquad c=e-p,\qquad
  E_j=e(C-b_1)\cdots(C-b_j)b_{j+1}\quad(j\ge0).
\]
Thus \(d=1/8,\ E_0=p\) and \(\tau(E_j)=d\,2^{-j-1}\).
These events partition \(e\) up to trace zero.
The first \(N_j=2^{j+2}\) translates of \(E_j\) by \(t\) are disjoint, sum to \(C\) and repeat with period \(N_j\), by the same bit flips as in C2202.
Only the action on the events needs to be periodic.

Set \(X=\sum_j\lambda_j E_j\), with norm convergence.
Write \(W=e A\gamma e,\ F=e\delta e\) for the corresponding corner unitaries.
Indeed \(A\gamma\) fixes \(b_0\) under conjugation and moves \(b_i\) to \(b_{i-1}\) for \(i\ge2\).
The flip \(\delta\) preserves \(b_0\), interchanges \(b_1\) and \(C-b_1\), and fixes the later bits.
Use
\[
                   U_e=\begin{pmatrix}
                           Wc&WFc\\ p&Fp
                       \end{pmatrix},
                     \qquad U=U_e+(1-e)I_2 .
\]
Each column of \(U_e\) is isometric on \(e\) because its two initial projections are complementary there.
The first row final projections \(WcW^*,WpW^*\) sum to \(e\), as do those in the second row, and the two rows have zero cross term.
This gives a unitary over \(R_{\mathbb Q}(J)\).
On the lower output \(X\) contributes \(e/2\), and the cross term vanishes by \(cXp=0\).
On the upper output \(E_0\) contributes zero, and for \(j\ge1\)
\[
                 W(E_j+F E_j F^*)W^*=E_{j-1}.
\]
Indeed addition forgets the first bit after the initial marker, and \(A\gamma\) shifts the later bits back by one.
As \(\lambda_j=\lambda_{j-1}^2\), this proves equality in (1) with zero error.

### Paying a bounded number of terms per atom

It remains to obtain the linear size in (4), despite the large denominators in (3).
First the projections \(E_j\) have a fixed expression with one varying group label.
On \(e\) use the returns
\[
          L_s=e(1-As(1-e))^{-1}As e,\qquad s=1,v .
\]
Here the inverses are taken in the full affiliated ring.
As in [C2202](Yin_C_A2202_v1.md#selecting-periods), on \(C\) the stopped shift reaches a marker almost surely in either direction.
The finite geometric sum up to the stop proves full range of the denominator, and hence invertibility.
Off \(C\) the denominator is the restriction of \(1-As\), injective by infinite order.
On \(E_j\) the next marker is at \(j+1\), so \(L_1^*L_v v^{-1}\) acts by \(v^j\).
Consequently \(E_j\) is the kernel projection of
\[
                   L_1^*L_v v^{-1}-v^j e
\]
inside \(e\).
On every other piece \(E_i\) the difference \(v^i-v^j\) is injective by infinite order.
This proves the claim about a fixed form, since one can take the kernel inside \(e\) by subtracting the initial support of the displayed difference from \(e\).

For \(j\ge1\) put \(a=t^8/2\) and form
\[
                    D_j=E_j(1-a(1-E_j))^{-1} a E_j .
\]
The inverse is bounded by the geometric series.
The first positive return of \(E_j\) under \(t^8\) is at \(N_j/8=2^{j-1}\), including a return at one for \(j=1\).
Thus the only nonzero term acts by \(2^{-2^{j-1}} t^{N_j}\) on \(E_j\), and \(D_j^*D_j=\lambda_j E_j\).
This calculation makes no assertion that \(t^{N_j}=1\).

Now take \(X_n=E_0/2+\sum_{1\le j<n}D_j^*D_j\).
Each summand has a projected graph system of fixed size and bounded integral coefficient sum by C837, clearing fixed rational denominators.
Use one common input, independent intermediate variables and one equation to add the outputs.
This gives the claimed cost.
The omitted atoms give the exact norm and rank in (4).
Replacing \(X\) by \(X_n\) in (1) costs twice the rank difference on the left and at most twice on the right by the difference of the squares.
This proves (4) and finishes the construction.

## Current assessment

[Selected decision](#decision-reviewed-dyadic-recursion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:12 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalences for three rank questions, uniform gap for arbitrary complex coefficients and optimal linear cost in the amenable examples. |
| argument | [Argument](#argument) | First row kernels, transfer to fixed pencils, two stream permutations and exact return lengths. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Sum of heights for rational graphs and complex pencils, and the amenable determinant sign. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height under an integral kernel and projection. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Fixed projected systems for graphs, regular operations and integral ranks. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Determinant sign and rank convergence at fixed complex coefficients under marked convergence. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Uniform rank comparison from pointwise ranks and moments. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Closed rank sublevels over the limit group. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Half projection under failure and the universal group in the finitely presented row. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral scalar of rank one half in the amenable case. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Amenable domain case and the unrestricted realization at rank one half. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of universal deletion and integer rank. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Stream action, lift by edge counts, first disagreement, periods and weighted returns. |
| support | [C2196](Yin_C_A2196_v1.md#fixed-algebraic-resources) | Extraction of a half projection from C2189. |
| support | [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | Dyadic operator equation motivating the two tests. |

### Decision reviewed-dyadic-recursion

| Field | Value |
| --- | --- |
| date | 2026-12-29T09:19 |
| status | proved |
| reason | The first row forces the rank gap, and the two stream permutations implement the required equality in each converse. The uniform obstruction for the contraction uses only the last inequality of (7), with the closed set chosen minimal by inclusion. Graph projections use affiliated columns, equivalently closed coordinate images on Hilbert space. I agree with R2264 on these points and on the two cost bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalences for three rank questions, uniform gap for arbitrary complex coefficients and optimal linear cost in the amenable examples. |
| argument | [Argument](#argument) | First row kernels, transfer to fixed pencils, two stream permutations and exact return lengths. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Sum of heights for rational graphs and complex pencils, and the amenable determinant sign. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height under an integral kernel and projection. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Fixed projected systems for graphs, regular operations and integral ranks. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Determinant sign and rank convergence at fixed complex coefficients under marked convergence. |
| dependency | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Uniform rank comparison from pointwise ranks and moments. |
| dependency | [C1022](Yin_C_A1022_v1.md#decision-reviewed-generic-center) | Closed rank sublevels over the limit group. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Half projection under failure and the universal group in the finitely presented row. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral scalar of rank one half in the amenable case. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Amenable domain case and the unrestricted realization at rank one half. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of universal deletion and integer rank. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Stream action, lift by edge counts, first disagreement, periods and weighted returns. |
| support | [C2196](Yin_C_A2196_v1.md#fixed-algebraic-resources) | Extraction of a half projection from C2189. |
| support | [C2292](Yin_C_A2292_v1.md#decision-reviewed-finite-chains) | Dyadic operator equation motivating the two tests. |
| review | [R2264](../audits/reviews/Yin_R_A2264_v1.md#finding) | Independent inspection of both tests, the realization, uniformity, cost and uses of the selected inputs. |
