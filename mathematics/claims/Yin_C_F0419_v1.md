---
author: Yin
---

# Reserved rows with extra output directions from both orientations of an eliminated column

<a id="statement"></a>
## Allowed output spaces

Let \(X_j,\ 1\le j\le g\), be the zero-diagonal parts of the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered entries of second absolute moment \(1/n\) above the diagonal and (L-off).
Use a fixed compact family of irreducible \(q\)-square tuples \(B=(B_j)\) excluding the zero tuple.
The tuple and any initial set \(T_*\) of \(o(n)\) sites in probability are part of auxiliary data jointly independent of the off-diagonal arrays.
With the same independence allow a sequence of diagonal unitary matrices \(D_h\), \(h\ge1\), with \(D_1=1\), and increasing complex subspaces \(\mathcal L_p\subset\mathbb C^n\) for integers \(p\ge1\), with \(\dim\mathcal L_p=o(n)\) in probability for each fixed \(p\).
All specifications may vary with \(n\).
Also allow increasing sets \(P_p\) of sites, possibly sample dependent, each of size \(o(n)\) in probability for fixed \(p\).
For each deterministic initial segment \(A\) of the sites assume that \(P_p\cap A\) can be determined by the auxiliary data and the edges meeting \(A\).
For example use the endpoints of edges failing prescribed individual tests.

There are deterministic \(p_n\uparrow\infty\) sufficiently slowly, a deterministic initial segment \(A\) of \(o(n)\) sites and a random \(T\supset T_*\) of \(o(n)\) sites in probability such that the following holds.
The choice of \(T\) uses only \(T_*, (D_h)_{h\le p_n},\mathcal L_{p_n},P_{p_n}\cap A\), the edges touching \(A\) and deterministic specifications.
It does not use \(B\).
Write \(O=T^c\), \(P=P_{p_n}\), and set
\[
     \mathcal D_T=\mathcal L_{p_n}+\mathbb C^P+
        \sum_{h\le p_n,\ j\le g}D_h
               \left(X_j\mathbb C^T+\bar X_j\mathbb C^T\right),          \tag{1}
\]
using \(\mathbb C^J\) for a coordinate subspace.
In particular \(\dim\mathcal D_T=o(n)\) in probability.

Take \(I=O\) or omit from \(O\setminus A\) any bounded number of sites.
Let \(V_i\) be arbitrary diagonal site blocks on \(I\) with \(\|V_i\|\le C\), for fixed \(C\), and \(\sum_{i\in I}\|V_i\|^2\le n\epsilon_n\) for deterministic \(\epsilon_n\to0\).
Write
\[
       M_I=1+\operatorname{diag}_{i\in I}V_i+
                            \sum_j B_j\otimes(X_j)_{I,I}.
\]
For each fixed \(d\ge1,r\ge0,a,b>0\), with \(d,r\) integers, there is a \(\beta>0\) such that with probability tending to one the following implication holds simultaneously.
Let \(Z\) be an isometry of width \(d\) on the input at \(I\).
Let \(J_1\subset I\setminus A\) contain at most \(r\) sites.
Allow arbitrary \(U\) of the output shape with columns in \(\mathbb C^q\otimes\pi_I\mathcal D_T\), with no norm bound.
If
\[
                    \|\pi_{I\setminus J_1}(M_I Z+U)\|\le e^{-an},      \tag{2}
\]
then for every \(q\)-by-\(d\) matrix \(C_0\) of Hilbert--Schmidt norm one,
\[
        \#\{i\in I\setminus A:|\operatorname{Tr}(C_0^*Z_i)|
                                           \ge e^{-bn}\}\ge\beta n .   \tag{3}
\]
Here \(Z_i\) denotes a site block.
The same conclusion holds for \(M_I^*\) with the **same** space (1).
One may arrange the construction simultaneously for finitely many tuples, including those on deterministically diagonally conjugated arrays by pulling the tests back to \(X_j\) and including the required diagonal factors and images of the additional subspaces in the lists above.
One may require \(p_n\) to stay below any prescribed divergent sequence eventually.

The sets \(A,T\) also work in the [ordinary elimination estimate](Yin_C_F0416_v1.md#statement), the [bounded enlargement](Yin_C_F0417_v1.md#statement) and the [two-level comparison](Yin_C_F0418_v1.md#statement) with their own other hypotheses.
Here the revealed data may include the independent auxiliary data and the edges meeting \(A\cup T\).
For these applications keep the original range hypotheses on the correction and the independence of the construction from the planar level where required.
The spread implication (2)–(3) alone allows the larger space (1) without a conditioning restriction on \(U\).

<a id="direction"></a>
## A scalar comparison using the directions of actual differences

First fix a positive integer \(p\).
Work conditional on the independent data including the prescribed \(D_h,\mathcal L_p\), taking \(\dim\mathcal L_p=o(n)\) at deterministic rates outside negligible events.
For each oriented off-diagonal entry let \(\Delta\) be the difference of two independent copies of that entry.
Use the [cutoff for linear concentration](Yin_C_F0398_v1.md#proof) at \(\eta_n\downarrow0,\ \eta_n\ge n^{-1/4}\).
On all but \(o(n)\) row indices, all but \(o(n)\) positions in each color have
\[
       \mathbb E |\Delta|^2\mathbf1_{\{1/n\le|\Delta|\le2\eta_n\}}
                                                   \ge 1/n
\]
uniformly by the [weighted cutoff calculation](Yin_C_F0405_v1.md#signs).
Call these positions good.
At each good position \((i,l,j)\), write \(\pi_{ilj}\) for the probability of \(\theta=\Delta/|\Delta|\) weighted by this truncated square and normalized.

Take a support \(F\) and arbitrary scalar inputs on it.
Their output, possibly with an additive vector in \(\mathcal L_p\), is
\[
              z_i=l_i^0+\sum_{l\in F,j}
                      (a_{ilj}(X_j)_{il}+b_{ilj}\overline{(X_j)_{il}})
                         \quad(i\notin F).                             \tag{4}
\]
Each coefficient as a function of \(i\) is a linear combination of \((D_h)_{ii}\), \(h\le p\).
On good row indices define
\[
       e_i=\sum_{l\in F,j\ {\rm good\ at}\ (i,l)}
                    \int\min(1,|a_{ilj}\theta+b_{ilj}\bar\theta|^2)
                                                        \,d\pi_{ilj}.
\]
We sum over all good triples with that row and \(l\in F\).
For fixed scalar parameters the probability of a disk of radius \(u\) in (4) is at most
\[
                         C\sqrt{n(u^2+4\eta_n^2)/e_i} .                \tag{5}
\]
Indeed apply [the linear concentration inequality (4.8)](../literature/pdf/BCH24--arxiv-v2.pdf#page=9) to the independent transformed entries, keeping each conjugate pair together.
On the cutoff, the contribution of the difference to the truncated quotient is at least
\[
         \frac{|\Delta|^2\min(1,|a_{ilj}\theta+b_{ilj}\bar\theta|^2)}
                                                {u^2+4\eta_n^2}.
\]
The other terms can only increase the sum giving the reciprocal squared bound.
The estimates allow arbitrary translations.

Let \(A\) have size \(\lfloor\eta n\rfloor\) for a small fixed \(\eta>0\), or take \(A\) to be the whole set in this paragraph.
Put \(h=\lfloor\theta n\rfloor\) for a fixed sufficiently small \(\theta>0\), \(|F|\le6h\).
For any fixed small \(\alpha>0\), with probability tending to one the following holds simultaneously for all supports and inputs.
If at least \(\alpha\eta n\) good rows of \(A\setminus F\) have \(e_i\ge\alpha h\), then at least \(\alpha\eta n/4\) of these rows have
\[
                            |z_i|>c_\alpha\sqrt{h/n}.                 \tag{6}
\]
Here \(c_\alpha>0\) is independent of \(p,\theta,\eta\), and \(\theta\) is chosen small enough in terms of \(p,\eta,\alpha,g\).
For \(\eta=1\) we will also use (6) simultaneously for \(h\) from \(\lfloor\theta n\rfloor\) through \(\lfloor\theta_0 n\rfloor\), with a fixed small \(\theta_0\) independent of \(p\).
In this latter application only the constant-in-\(i\) part multiplying the ordinary \(X_j\) in (4) is unrestricted on \(F\).
All other inputs are supported on a subset \(T\subset F\) of size at most \(2\lfloor\theta n\rfloor\), with \(p\theta\le\theta_0\).

We give the uniform probability argument since the set of good energy rows depends on the witness.
Choose a subset \(B\) of \(\lfloor\alpha\eta n/2\rfloor\) of the rows with high energy on which a violation would give small outputs, and take a union over all possible choices of \(B\).
There are at most \(2^{\eta n}\) choices.
Approximate the witness by a member of a fixed countable dense set in the coefficient coordinates, keeping \(e_i\ge\alpha h/2\) and both real and imaginary output moduli at most \(2c_\alpha\sqrt{h/n}\) on \(B\).
This uses continuity of the integrals.
Fix a large integer \(L\) depending on \(\alpha\).
Choose \(c_\alpha\) small enough in (5) so each such output test at a fixed parameter with the relaxed energy has probability at most \(1/(4L)\).
The bounds hold for all large \(n\) since \(h/n\) stays bounded below at fixed \(\theta\).
Take the first witness and make \(L\) independent copies of the restricted row data at every site of \(B\).
With conditional probability at least \(1/2\), the total number of small outputs on the copies is at most \(|B|\), by Markov.

The rows are independent on the rectangle, and their \(L+1\) versions may be permuted independently in each row.
For any fixed output pattern with at most \(2|B|\) successes, the probability that all original slots are successes is at most \((2/(L+1))^{|B|}\), by the arithmetic-geometric mean inequality on the row counts.
Use [the hyperplane count with copied rows](Yin_C_F0401_v1.md#linear), counting only the output patterns since energy was used for the fixed copied tests.
The number is at most
\[
                    \sum_{a\le d_0}\binom{4(L+1)n}{a},
\]
where \(d_0\) is the real parameter dimension.
The linear output and positive thresholds permit a common contraction to handle equalities.
In the first application \(d_0\le 4pg|F|+2\dim\mathcal L_p\).
In the second it is at most \(2g|F|+4pg|T|+2\dim\mathcal L_p\).
First take \(L\) large enough to pay for \(B\) with exponential room depending on \(\alpha,\eta\).
In the first application choose \(\theta\) sufficiently small for the patterns and supports.
In the second, \(\eta=1\) and the parameter dimension is at most \(C_g\theta_0 n+o(n)\).
Taking \(\theta_0\) sufficiently small pays for these patterns and all supports and subsets \(T\), including the union over \(h\).
This proves (6).

<a id="exterior"></a>
## Combining witnesses without cancellation

At fixed \(p,\eta\) take \(m=\lfloor\theta n\rfloor\), with \(\theta<\eta/100\) sufficiently small also for (6) below.
Start with \(T_*\) of size at most \(m/2\).
For \(T\) the current set, write \(\mathcal D_T(p)\) for (1) at \(p\).
Use \(n\)-row matrices \(Y_j\) of any common finite width, and an arbitrary matrix \(D\) of the same shape with columns in \(\mathcal D_T(p)\).
For \(J\subset T^c,\ l\le|J|\le4l\) let \(v\) be the \(l\)-th largest stacked Hilbert norm across the colors and columns on \(J\).
We can choose \(T\supset T_*,\ |T|\le2m\) so that for every such test with \(1\le l\le m,\ F=T\cup J\),
\[
    \sum_j\|\pi_{F^c}Y_j\|_{\rm HS}^2+
          \left\|\pi_{A\setminus F}\left(\sum_j X_jY_j+D\right)
                                          \right\|_{\rm HS}^2
                                                   \ge c_\eta l v^2     \tag{7}
\]
with probability tending to one.
The constant \(c_\eta>0\) can be taken independent of \(p,\theta\).
Only \(P_p\cap A\) matters for the coordinate term in \(D\).
Take the first admissible \(T\) in fixed order, with countable dense tests in the inputs, translation coefficients and widths.
On failure use \(T_*\).
These decisions require only the specified data.

As in [the ordinary combination argument](Yin_C_F0416_v1.md#choice), if the construction fails we can adjoin successive disjoint violating \(J\)'s up to the first crossing of \(m\) added sites.
Each violation uses the then current \(T\).
The final union \(F\) including the initial sites has size at most \(6m\) and \(m/4\le\sum l\le5m\).
Normalize each \(v=1\) and multiply the matrices of that witness by a common standard complex Gaussian column, independently from witness to witness.
Sum the resulting scalar inputs and outputs.
The expected exterior squared input and output norms on the final complement in (7) sum to at most \(5c_\eta m\), by independence and nesting of the exterior sets.

In this sum truncate the ordinary inputs to \(F\), retaining all the additional inputs on the earlier \(T\)'s and the translation in \(\mathcal L_p\).
Ignore coordinate translations on \(P_p\) until after testing (6).
This gives exactly (4) on the output complement.
At least \(m/4\) distinct sites \(l'\) were among the \(l\) selected large sites of their own witness.
Choose a color at each such site with row norm at least \(1/\sqrt g\) in that witness.
For every good output row \(i\in A\setminus F\), all but \(o(n)\) of these triples are good, uniformly.
For each good triple and every fixed unit \(\theta'\), the combined scalar
\[
                  a_{il'j}\theta'+b_{il'j}\bar\theta'
\]
has Gaussian variance at least \(1/g\).
Indeed **in that site's own witness** the additional inputs vanish at \(l'\) since \(l'\) is outside its then current \(T\).
Every other witness uses independent Gaussian coefficients.
This is the step that permits arbitrary conjugate inputs on sites selected at earlier stages.

The expected truncated squared modulus is bounded below positively in terms of \(g\) alone.
Integrating in the directions shows \(\mathbb E e_i\ge c_g m\) on all these good rows, while \(e_i\le6gm\).
Thus with probability bounded below positively at least \(\alpha\eta n\) good rows have \(e_i\ge\alpha m\), for a small fixed \(\alpha>0\) depending on \(g\).
Indeed at least \(\eta n/2\) good rows are available and one may use the expectation and maximum of their energy sum.
This probability concerns the auxiliary Gaussian columns on a fixed sample satisfying the simultaneous input events.

By Markov, for sufficiently small \(c_\eta\) we can realize this energy test together with both squared exterior norms summing to at most \(c'_\eta m\), for a prescribed small \(c'_\eta>0\).
But (6) gives at least \(\alpha\eta n/4\) detected rows.
Restoring exterior ordinary inputs changes the output at all but \(\alpha\eta n/16\) rows by at most \(C_{\eta,g}\sqrt{c'_\eta m/n}\), by the [clipped triangle bound](Yin_C_F0399_v1.md#proof).
The coordinate translations affect at most \(|P_p|=o(n)\) rows outside negligible events.
For \(c'_\eta\) sufficiently small the remaining squared output sum exceeds \(c'_\eta m\), a contradiction.

For \(m<l\le m_0=\lfloor\theta_0 n\rfloor\) use (7) with output on the whole complement of \(F\) and a constant \(c_*>0\) depending only on \(g\).
It holds for every \(T\) of size at most \(2m\) on the common high probability events.
Indeed for just one violating matrix test use one Gaussian column and the second application of (6) at \(h=l\), with the same energy proof on at least \(l\) selected sites outside \(T\).
Now the output fraction is one and this gives \(c_*\) independent of \(p,\eta,\theta\).

<a id="frames"></a>
## Rectangular test and normalization

Now take \(p\to\infty,\eta\downarrow0\), choosing \(\theta\) sufficiently small at each step so \(p\theta\to0\) and \((1+c_\eta^{-1})\theta\to0\).
Take successive ranges of \(n\) sufficiently late that
\[
     m\to\infty,\qquad (1+c_\eta^{-1})\log n=o(n),\qquad
          \dim\mathcal L_p+|P_p|=o(n)\quad\text{in probability},
\]
the exterior estimates hold with probability tending to one and the initial size is at most \(m/2\) with probability tending to one.
This gives the asserted \(p_n,A,T\), with \(p_n |T|=o(n)\) in probability, and permits any smaller fixed upper fraction \(\theta_0\) in the full exterior estimate.
The slow ranges also accommodate any prescribed divergent upper bound on \(p_n\).

We check the only change needed in the [rectangular test](Yin_C_F0411_v1.md#flat) at fixed width \(d\).
In (6) there, in addition to the translate in \(\mathcal L_{p_n}\), allow columns in the span of all
\[
          D_h X_j\mathbb C^T,\qquad D_h\bar X_j\mathbb C^T
                              \qquad (h\le p_n)
\]
in each channel, where \(T\) is any subset of the erasure set with \(|T|\le2m\).
Include \(P_{p_n}\) in the erasure set when using this test.
The constants in (6)–(7) there can still be chosen independently of the fixed site cap.
In fact in the old projection also remove the displayed ranges on the old rows in each channel and column, at cost at most \(2qdg p_n |T|=o(n)\).
For a fixed choice of the erasure set, \(T\) and the disjoint cross group, this space is known from the old data and independent specifications, since \(T\) lies among old sites.
The added number of choices is at most \(\sum_{l\le2m}\binom nl=\exp(o(n))\).
The erasure set itself was already arbitrary, so \(P_{p_n}\) does not have to be frozen.
In particular its determination is not conditioned on in the comparison.
The [projection and Gaussian proof](Yin_C_F0411_v1.md#flat) removes whole output spaces before comparing the independent rows.
Its fixed positive rank margin absorbs this \(o(n)\) loss, and the old image and high singular directions are still killed.
The covariance test, cap, meshes and fixed exponential probability bound are unchanged.
This proves the stated extension on events of probability tending to one.
The proof allows the tuple and diagonal unitaries by conditioning on the independent specifications first.
One can impose deterministic \(o(n)\) bounds on the independent dimensions outside negligible events.

For (2), apply (7) to the flattened rows \(B_j Z_i\) on \(I\), with zeros elsewhere, using (1) for the added output.
The [exterior iteration](Yin_C_F0416_v1.md#visibility) now holds verbatim.
Specifically for a unit combination of the columns write \(u_1\ge u_2\ge\cdots\) for its decreasing site norms and \(f(l)=\sum_{i>l}u_i^2+e^{-2an}\).
Taking the top \(l\) sites gives
\[
          f(l-1)\le(1+C_l/l) f(l),\qquad
       C_l=\begin{cases}
                C(1+c_\eta^{-1})&l\le m,\\
                C(1+c_*^{-1})&m<l\le m_0 .
            \end{cases}
\]
In this formula \(C\) denotes a fixed constant depending on the bounds.
For \(l\le m\) the restricted test omits the sources and deleted sites automatically.
For larger \(l\) add them to \(J\).
The joint kernel bound controls the input norms, and the exterior output is the residual minus the bounded site drift.
Thus \(f(m_0)\ge e^{-o(n)}\) uniformly.

Choose \(\theta_0\) below the erasure fraction for the extended rectangular test.
For every set \(H\) of \(h_0=\lfloor m_0/2\rfloor\) sites outside \(I^c\cup P\cup J_1\), the matrix \(Z\) has least singular value at least \(e^{-o(n)}\) on the retained sites outside
\[
                         F=I^c\cup P\cup J_1\cup H,
\]
since \(|F|\le m_0\) on the size events.
Choose \(H\) minimizing the determinant of the Gram matrix \(R\) there.
As in [the fixed-width whitening argument](Yin_C_F0416_v1.md#joint), take \(Y=Z R^{-1/2}\).
The exterior mass is \(d\), the global norm is at most \(e^{o(n)}\), and the residual off the sources is exponentially small after transforming the added output in the same way.
Applying the full exterior estimate (7) at \(l=h_0,\ J=F\setminus T\), gives a \(j\in H\) with \(\|Y_j\|_{\rm HS}^2\le C d/h_0\), now writing \(Y_i\) for site blocks.
Indeed \(|J|\le4h_0\) and the exterior squared norms are bounded by \(O(d)\).
Swapping \(j\) with any retained site \(i\) gives
\[
        1\le\det(1-Y_i^*Y_i+Y_j^*Y_j)
                         \le \exp(\|Y_j\|_{\rm HS}^2-\|Y_i\|_{\rm HS}^2).
\]
This gives the required fixed cap.
The diagonal on retained sites contributes \(o(1)\) by its squared sum and the cap.
Apply the rectangular test to the zero extension, with (1) for the added terms and erasure \(F\).
Each unit functional has fixed positive squared mass on the retained sites of \(Y\), hence modulus at least \(c/\sqrt n\) on a positive fraction there.
Returning by \(R^{1/2}\) costs at worst \(e^{-o(n)}\) on the norm of the transformed functional.
Dropping \(A\) proves (3).
The adjoint uses the adjoint tuple and site blocks, with the same input arrays.

<a id="compatibility"></a>
## Keeping the original elimination tests

The preceding construction supplies both ranges of [the earlier exterior estimate](Yin_C_F0416_v1.md#choice) by taking the extra terms zero, with exactly the required asymptotic choices in the iteration.
For the original correction one can use the same extension supported on \(T\) as in that proof.
The choice of \(T\) still leaves all edges within \(O\setminus A\) with their independent laws after revealing the independent data and the edges touching \(A\cup T\).
Indeed \(P_{p_n}\cap A\) is known before looking outside \(A\).
Thus the [restoration count](Yin_C_F0416_v1.md#deletion) applies, as do the [bounded enlargement and further restorations](Yin_C_F0417_v1.md#restore).
Any additional original assumptions about coefficient independence and the original equations in the [signed distance test](Yin_C_F0417_v1.md#signed) are retained.
Finally the [two-level proof](Yin_C_F0418_v1.md#singular) uses just those conclusions, \(o(n)\) exceptional size, inclusion of the initial sites and a common level-independent choice of \(T\).
This proves compatibility.

## Current assessment

[Selected decision](#decision-directional-reviewed)

## Assessment history

### Decision directional-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:17 |
| status | open |
| reason | The scalar test measures the coefficients against each actual direction law. The new sites in any witness are free of its auxiliary inputs. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Additional outputs](#statement) | Countable specifications, reserved rows, uniform spread and compatibility. |
| argument | [Directional test](#direction) | Full proof from concentration through the earlier restoration estimates. |
| support | [Combining witnesses](#exterior) | Gaussian lower bound for the energy with arbitrary earlier input directions. |
| support | [Several columns](#frames) | Old projection, erasures, norm retention and fixed cap. |
| support | [Compatibility](#compatibility) | Earlier uses of the reserved rows and independence. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and Lindeberg condition. |
| dependency | [Concentration](../literature/pdf/BCH24--arxiv-v2.pdf#page=9) | Equation (4.8) for the independent transformed entries. |
| dependency | [Cutoff](Yin_C_F0398_v1.md#proof) | Good rows, averaged second moment and concentration. |
| dependency | [Weighted cutoff](Yin_C_F0405_v1.md#signs) | Difference law and normalization on permitted entries. |
| dependency | [Independent rectangle](Yin_C_F0401_v1.md#linear) | Several copies per row, contraction and output pattern count. |
| dependency | [Clipping](Yin_C_F0399_v1.md#proof) | Simultaneous leakage estimate with several colors. |
| dependency | [Ordinary setting](Yin_C_F0416_v1.md#statement) | Earlier range and revelation hypotheses. |
| dependency | [Common choice](Yin_C_F0416_v1.md#choice) | Disjoint violating sets and iteration at two fractions. |
| dependency | [Ordinary iteration](Yin_C_F0416_v1.md#visibility) | Tail recursion with arbitrary added inputs at eliminated sites. |
| dependency | [Whitening](Yin_C_F0416_v1.md#joint) | Erasure minimum, swaps and return to original frame. |
| dependency | [Deletion lists](Yin_C_F0416_v1.md#deletion) | Use of the independently retained edges. |
| dependency | [Rectangular estimate](Yin_C_F0411_v1.md#flat) | Projection at fixed width, uniform margins, input cap and Gaussian comparison. |
| dependency | [Enlargement](Yin_C_F0417_v1.md#statement) | Original tests with their other hypotheses. |
| dependency | [Restoration](Yin_C_F0417_v1.md#restore) | Required common events and frozen data. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Original full matrices and coefficient independence. |
| dependency | [Two levels](Yin_C_F0418_v1.md#statement) | Criterion at a common exceptional set. |
| dependency | [Block argument](Yin_C_F0418_v1.md#singular) | Use of the original elimination estimates. |

### Decision directional-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:23 |
| status | proved |
| reason | The copied-row comparison counts sets tested against the directional energies. Independent inspection verifies that each new site's coefficient survives the combined Gaussian witness, with the extra columns removed in the old projection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Additional outputs](#statement) | Countable specifications, reserved rows, uniform spread and compatibility. |
| argument | [Directional test](#direction) | Full proof from concentration through the earlier restoration estimates. |
| support | [Combining witnesses](#exterior) | Gaussian lower bound for the energy with arbitrary earlier input directions. |
| support | [Several columns](#frames) | Old projection, erasures, norm retention and fixed cap. |
| support | [Compatibility](#compatibility) | Earlier uses of the reserved rows and independence. |
| dependency | [Arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and Lindeberg condition. |
| dependency | [Concentration](../literature/pdf/BCH24--arxiv-v2.pdf#page=9) | Equation (4.8) for the independent transformed entries. |
| dependency | [Cutoff](Yin_C_F0398_v1.md#proof) | Good rows, averaged second moment and concentration. |
| dependency | [Weighted cutoff](Yin_C_F0405_v1.md#signs) | Difference law and normalization on permitted entries. |
| dependency | [Independent rectangle](Yin_C_F0401_v1.md#linear) | Several copies per row, contraction and output pattern count. |
| dependency | [Clipping](Yin_C_F0399_v1.md#proof) | Simultaneous leakage estimate with several colors. |
| dependency | [Ordinary setting](Yin_C_F0416_v1.md#statement) | Earlier range and revelation hypotheses. |
| dependency | [Common choice](Yin_C_F0416_v1.md#choice) | Disjoint violating sets and iteration at two fractions. |
| dependency | [Ordinary iteration](Yin_C_F0416_v1.md#visibility) | Tail recursion with arbitrary added inputs at eliminated sites. |
| dependency | [Whitening](Yin_C_F0416_v1.md#joint) | Erasure minimum, swaps and return to original frame. |
| dependency | [Deletion lists](Yin_C_F0416_v1.md#deletion) | Use of the independently retained edges. |
| dependency | [Rectangular estimate](Yin_C_F0411_v1.md#flat) | Projection at fixed width, uniform margins, input cap and Gaussian comparison. |
| dependency | [Enlargement](Yin_C_F0417_v1.md#statement) | Original tests with their other hypotheses. |
| dependency | [Restoration](Yin_C_F0417_v1.md#restore) | Required common events and frozen data. |
| dependency | [Signed test](Yin_C_F0417_v1.md#signed) | Original full matrices and coefficient independence. |
| dependency | [Two levels](Yin_C_F0418_v1.md#statement) | Criterion at a common exceptional set. |
| dependency | [Block argument](Yin_C_F0418_v1.md#singular) | Use of the original elimination estimates. |
| review | [Independent review](../audits/reviews/Yin_R_F0423_v1.md#finding) | Uniform spread for both orientations and compatibility with the original elimination estimates at their own hypotheses. |
