---
author: Yin
---

# Spread on every positive fraction of the sites

<a id="statement"></a>
## Approximate solutions with arbitrary values on exceptional sites

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
Let \(\mathcal K\) be a compact set of tuples \(T=(D,B_1,\ldots,B_g)\) of complex \(q\)-square matrices, with \(q,g\ge1\) fixed, such that for every tuple
\[
     \dim\Big(DU+\sum_j B_jU\Big)\ge\dim U\quad(U\subset\mathbb C^q
                   \text{ a subspace}),\qquad
                     \bigcap_j\ker B_j=\{0\}.
\]
For example [strict expansion](Yin_C_F0424_v1.md#statement) and at least one active noise letter suffice.
Use site order and put \(M(T)=I_n\otimes D+\sum_j W_j\otimes B_j\).

For every \(0<\kappa<1\) there is \(\delta>0\) with the following property.
For each \(0<\theta<1\) and \(a>0\) there is \(c>0\) such that, except with probability \(O(e^{-c' n})\) for some \(c'>0\), the implication below holds simultaneously for every \(T\in\mathcal K\), every \(E\) of at most \(\delta n\) sites and every \(v=(v_i)\), \(v_i\in\mathbb C^q\).
Suppose
\[
      \|v_{E^c}\|\le1,\qquad
      \#\{i\notin E:\|v_i\|\ge a/\sqrt n\}\ge\theta n,\qquad
                             \|M(T)v\|\le c .
                                                                         \tag{1}
\]
Then fewer than \(\kappa n\) sites have \(\|v_i\|\le c/\sqrt n\).
There is **no bound** on \(v_E\).
In particular \(\delta\) can be chosen before the cap \(L\) if the first two tests in (1) are replaced by
\[
            \|v_{E^c}\|=1,\qquad
                \max_{i\notin E}\|v_i\|\le L/\sqrt n .
\]
Indeed one can use \(a=1/2,\ \theta=1/(2\max(1,L)^2)\).
For \(q=1\) with nonzero noise, compact sets of scalar spectral shifts are allowed.
The conclusion addresses visibility of near kernels in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It does not bound the smallest singular value.

<a id="minor"></a>
## Low singular spaces in every large principal restriction

Given \(0<\eta<1\), there is \(b>0\) such that with exponentially small failure, simultaneously for \(|J|\ge n/2\) and \(T\in\mathcal K\) the principal square \(M(T)_{J,J}\) has at most \(\eta n\) singular values below \(b\).
We give details for uniformity over these exponentially many sets.

Choose a deterministic cutoff \(\epsilon_n\downarrow0\) so slowly that
\[
             n^{-1}\sum_{i<l,j}\mathbb P\{|W_{j,il}|>\epsilon_n\}
                                 \longrightarrow0 .
\]
This follows by Markov at each fixed cutoff and (L-off).
Erase such entries and their reflections and zero all diagonals, writing \(\widetilde M(T)\) for the resulting pencil, with its drift retained.
For any fixed \(r>0\), outside exponentially small failure the number of erased upper entries is at most \(rn\).
This follows by the exponential Markov inequality on independent indicators of total mean \(o(n)\).
The same holds at any fixed positive diagonal cutoff for the number of sites exceeding it in any color by (D-trunc).
Thus the difference from \(M(T)\), for all restrictions and tuples, is a sum of rank at most \(3qrn\) and norm as small as desired by the diagonal cutoff.

Suppose \(T_n\to T\) in \(\mathcal K\), \(|J_n|/n\to u\in[1/2,1]\), for deterministic choices.
For the erased model on \(J_n\), the expected singular probabilities converge weakly to the singular law of
\[
                         D\otimes1+\sqrt u\sum_j B_j\otimes s_j
\]
with the standard free semicirculars.
For the original restriction this follows first for fixed limiting coefficients by the [weak singular comparison](Yin_C_F0397_v1.md#weak), rescaling the matrices by \(\sqrt{n/|J_n|}\) to use the restricted size.
The averaged conditions persist by the size bound, since every restricted tail is bounded by a full tail at a fixed smaller cutoff up to a constant.
The comparison in probability works along any sequence of sizes tending to infinity by its proof.
Removing the entries above, with arbitrarily small rank fraction and norm error, preserves it.
Passing from the limiting coefficients including the scale factor to the varying coefficients costs \(o_{\mathbb P}(1)\) in normalized Hilbert–Schmidt norm in the erased model by the second moments.
This suffices by the singular value variational inequalities, splitting that error into a small norm and a small rank.
Bounded tests give the expectation statement.

Every displayed free law has no mass at zero by the [affine dichotomy](Yin_C_F0385_v17.md#statement), since the positive rescaling preserves all image dimensions.
Take
\[
                  f_b(t)=\min(1,(3b-t)^+/b),\qquad t\ge0.
\]
By compactness, for some small fixed \(b>0\), the expected sums of \(f_b\) over the singular values of the erased restrictions are bounded by \(\eta n/4\) for all large \(n\) uniformly in the choices.
Otherwise take \(b\downarrow0\), increasing sizes and a convergent subsequence of tuples and size fractions.
Comparison to every fixed larger cutoff would force an atom at zero.

For a square matrix \(A\), \(\sum_i(s_i(A)-t)^+\) for \(t\ge0\) is convex and \(\sqrt{\dim A}\)-Lipschitz in Hilbert–Schmidt norm, where \(\dim A\) denotes the size.
It is the maximum over \(k\) of the sum of the top \(k\) singular values minus \(kt\), including \(k=0\).
Each such sum before subtraction is the maximum real trace against a rank-\(k\) partial isometry, of Hilbert–Schmidt norm \(\sqrt k\), by singular value decomposition.
The sum of \(f_b\) is the size plus the difference of two such convex functions at \(3b\) and \(2b\) divided by \(b\).
As functions of the independent erased upper entries, the two convex functions have Lipschitz constants \(O(\sqrt n)\) since the coefficient norms are bounded and the reflected map is real linear.
By [bounded-product convex concentration (9)](Yin_C_F0187_v2.md#argument), the probability of an upward deviation of \(\eta n/4\) for the sum of \(f_b\) is at most
\[
                            C\exp(-c_b n/\epsilon_n^2).
\]
The diameter of each real two-dimensional coordinate block is at most \(2\epsilon_n\), and the mean differs from a median for each convex function by \(O(\sqrt n\,\epsilon_n)\) by integration.
No independence of the two parts of an entry is used.

Sum this bound over all sets and an \(n^{-2}\)-net in the compact coefficient set of polynomial cardinality.
The erased inputs have Hilbert–Schmidt norm at most \(n\) eventually, so the net costs \(o(n)\) in the sums by the same Lipschitz bounds.
Thus there are at most \(3\eta n/4\) singular values below \(2b\) simultaneously outside exponentially small failure.
Choose \(3qr<\eta/4\) and the norm error below \(b\) in the first paragraph.
Singular value interlacing gives the required estimate.

<a id="rows"></a>
## A test on an independent rectangle with a small space of coefficients

We record the counting step used below.
Fix \(0<\beta<1/4\) and disjoint site sets \(I,J,E\) partitioning the sites with \(|I|=\lfloor\beta n\rfloor\).
Let \(\mathcal V\) be a complex linear subspace of dimension at most \(\gamma n\) of arrays \(u=(u_{j,l})_{1\le j\le g,\,l\in J\cup E}\) with values in \(\mathbb C^q\).
It may depend on all data outside the unordered pairs from \(I\) to \(J\cup E\).
For a specified \(A_0>0\), choose \(\gamma>0\) small enough depending only on \(A_0,\beta,q,g\).
Then for each \(\theta_0>0,\ a_0>0\) there is \(h>0\) such that the following has probability at most \(e^{-A_0 n}\) for large \(n\).
There is a \(u\in\mathcal V\) such that
\[
 \begin{split}
       &\#\{l\in J:\max_j\|u_{j,l}\|\ge a_0/\sqrt n\}\ge\theta_0 n,\\
       &\Big\|\sum_j\sum_{l\in J\cup E} W_{j,il} u_{j,l}\Big\|
                                  \le h/\sqrt n
                       \quad\text{on at least } |I|/2\text{ sites } i\in I .
 \end{split}                                                           \tag{2}
\]
In the sum \(j\) ranges over all colors.
The same bound holds conditionally given the indicated outside data.

Condition on these data.
Ignore \(o(n)\) deterministic bad rows from the [linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) for the finitely many colors.
For any fixed \(u\) with the first count at threshold \(a_0/2\), one color and one channel have at least \(\theta_0 n/(gq)\) coefficients of modulus at least \(a_0/(2\sqrt{qn})\).
By the row estimate, conditioning also on all other summands, the probability in each good row of passing all real and imaginary coordinate tests at threshold \(2h/\sqrt n\) can be made less than any fixed \(p>0\) by choosing \(h\) small, then \(n\) large.
The rows in \(I\) use disjoint unordered pairs.
This estimate is uniform in the subspace and in the prescribed values on \(E\).

For clarity use the [copied rows and hyperplane argument](Yin_C_F0398_v1.md#spread) with a fixed number \(L\) of copies including the original.
Test a countable dense set in the subspace at these relaxed thresholds, using rational coordinates in a basis.
An event in (2) gives a witness passing the coordinate tests on at least \(|I|/3\) good original rows.
Choose the first such witness satisfying also the relaxed count.
With conditional probability at least \(1/2\) it passes on at most \(|I|\) additional rows in all other copies together, by Markov with \(p<1/(2L)\).
Thus it suffices to count patterns with at most \(2|I|\) successes in the whole array of copies.

After independent random permutations of the copies in each row, the probability of at least \(|I|/3\) original successes for any fixed such pattern is at most
\[
                   \binom{2|I|}{\lceil |I|/3\rceil}
                         L^{-\lceil |I|/3\rceil}.
\]
Indeed each prescribed collection of successes must use distinct rows to be selected, with independent probabilities \(1/L\).
On fixed samples the number of coordinate test patterns is bounded by
\[
                         \sum_{i\le 2\gamma n}\binom{4qLn}{i}
\]
by the hyperplane region bound in real basis coordinates, which follows by adding one hyperplane at a time and counting the regions it cuts by restriction.
For the closed tests an arbitrarily small common contraction clears all boundary equalities without changing any failed tests.
The coefficient count is unnecessary in this pattern bound.
First choose \(L\) large so that the permutation probability is at most \(e^{-(A_0+2)n}\).
Then take \(\gamma\) sufficiently small for the pattern count to be at most \(e^n\), using \(\binom mr\le(em/r)^r\).
Only afterwards choose \(h\) to meet the individual row bound.
Permutation invariance of the samples and the factor two prove (2)'s probability estimate.

<a id="proof"></a>
## Deleting the small coordinates

Take \(\beta=\kappa/8\) and obtain \(\gamma\) from (2) with \(A_0=4\).
Choose \(\eta,\delta,\tau>0\) so small that
\[
       \eta+2qg(2\delta)+q\tau<\gamma,\qquad
          2\delta<\min(\kappa/4,1/4),\qquad 4\tau<\beta/4 .
\]
Use \(b\) from the first estimate with this \(\eta\).
All of these choices precede \(\theta,a\).
Take \(\theta,a\) as in (1) and fix \(\lambda>0\) with
\(\max_j\|B_j x\|\ge\lambda\|x\|\) for all \(T\in\mathcal K\), by compactness and the joint kernel assumption.

Enlarge the exceptional set in (1) by every site having any diagonal entry of modulus greater than one.
Call the enlarged set \(E\).
The additional sites are at most \(\min(\delta,\theta/2)n\) except with exponentially small probability.
Hence \(|E|\le2\delta n\) and the first count in (1) still holds with \(\theta/2\).
If the conclusion fails with \(c<a\), choose \(\lfloor\beta n\rfloor\) of the small sites outside \(E\) as \(I\) and let \(J=(I\cup E)^c\).
Then \(|J|\ge n/2\), \(\|v_I\|\le c\), \(\|v_J\|\le1\) and all the remaining counted sites are in \(J\).

Use the [uniform leakage bound](Yin_C_F0399_v1.md#proof) for the zero-diagonal inputs.
With exponentially small failure it holds for every data-dependent vector.
By applying the scalar estimate to finitely many channels and colors, taking its exceptional fraction sufficiently small, obtain the following for the original pencil on sites outside \(E\).
On all but \(\tau n\) sites, its zero-diagonal part applied to any vector of norm \(u\) has site norm at most \(C u/\sqrt n\).
The same bound with an extra factor \(\xi\) holds for a difference of tuples at distance at most \(\xi\) in maximum coefficient norm on the same good sites.
These assertions allow arbitrary coordinate restrictions by padding with zeros, and for a new vector the exceptional sites may change.
The drift and input diagonal terms outside \(E\) have operator norm at most \(C\), or \(C\xi\) for the difference.

Take \(T_0=(D_0,B_{01},\ldots,B_{0g})\) from a fixed finite \(\xi\)-net in \(\mathcal K\) approximating \(T\).
On the rows in \(J\) the residual in (1), removal of \(v_I\) and approximation of the tuple on \(v_J\) yield
\[
      M(T_0)_{J,J}v_J \in \mathcal H+\{\|y\|\le C(c+\xi)\},             \tag{3}
\]
where \(\mathcal H\) is spanned by the coordinate spaces at up to \(\tau n\) exceptional sites of \(J\) and by the column spaces of \(W_{j,J,E}\otimes I_q\) over the colors.
Indeed the leakage on \(v_I\) and the error on \(v_J\) can use a common union of at most \(\tau n\) sites by taking smaller initial fractions.
The unbounded contribution from \(v_E\) lies exactly in those column spaces.
Neither that contribution nor its coefficients need approximation.

Let \(G\) invert \(M(T_0)_{J,J}\) on its singular values at least \(b\) and vanish on the remaining output directions.
By (3) the vector \(v_J\) is within \(C(c+\xi)/b\) of some \(w\) in the sum of \(G\mathcal H\) and the right singular space below \(b\).
Use in (2) the space of arrays
\[
             u_{j,l}=B_{0j}w_l\quad(l\in J),\qquad
                      u_{j,l}\text{ unrestricted for }l\in E .
\]
On the principal count event its dimension is at most
\[
             \eta n+q\tau n+2qg|E|\le\gamma n.
\]
For fixed labels of the sets, exceptional rows and \(T_0\), the space uses only the data allowed in (2).
Set it to zero if this dimension bound fails, using just that space's dimension.

If \(c,\xi\) are sufficiently small, then \(\|w_l\|\ge a/(2\sqrt n)\) on at least \(\theta n/4\) sites in \(J\) by the norm error.
Use \(\theta_0=\theta/4,\ a_0=\lambda a/2\) in (2) and choose \(h\) there.
On \(E\) take \(u_{j,l}=B_jv_l\).
In the rows on \(I\), the term from \(v_I\) has site norm at most \(C c/\sqrt n\) off at most \(\tau n\) sites by leakage and the pointwise smallness, including diagonal and drift.
The norm error \(v_J-w\) and the coefficient approximation on \(v_J\) contribute at most
\(C(c+\xi)(1+b^{-1})/\sqrt n\) per site outside a further \(\tau n\) sites by leakage.
The residual itself has norm per site at most \(c/\sqrt{\tau n}\) off at most \(\tau n\) sites by (1).
Taking \(c,\xi\) sufficiently small now makes the second test of (2) hold on at least half the rows.
These choices have no dependence on the labels or on \(n\).

There are at most \(4^n\) choices of \(E,I\) and the exceptional subset of \(J\) used in \(\mathcal H\), and a fixed finite number of net tuples.
For each choice use the conditional estimate (2) without conditioning on the common high-probability events.
Their failures were charged separately.
The union bound proves the claim.

## Current assessment

[Selected decision](#decision-fraction-reviewed)

## Assessment history

### Decision fraction-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:30 |
| status | open |
| reason | Simultaneous principal singular counts and independent rectangular tests control the coordinates even when values on exceptional sites are unrestricted. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Visibility on every positive fraction](#statement) | Uniform estimate, quantifier order and bounded-coordinate consequence. |
| argument | [Principal counts](#minor) | Full argument starting with convex concentration uniformly over principal restrictions. |
| support | [Rectangular tests](#rows) | Small coefficient subspaces and the cost of multiple copies. |
| support | [Deleting the small sites](#proof) | Construction of the coefficient space and independence before the union bound. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry laws and averaged conditions. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Sufficient coefficient criterion in the example. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the visibility problem. |
| dependency | [Weak singular comparison](Yin_C_F0397_v1.md#weak) | Weak convergence on rescaled restrictions including the non-identical array case. |
| dependency | [Affine dichotomy](Yin_C_F0385_v17.md#statement) | Finiteness of the free log under no shrinkage, excluding a singular atom. |
| dependency | [Bounded-product convex concentration (9)](Yin_C_F0187_v2.md#argument) | Standard convex concentration inequality on independent bounded blocks as stated there, without re-auditing the external proof. |
| dependency | [Linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Uniform coordinate small-ball bound at a fixed positive fraction of sites. |
| dependency | [Copied rows and hyperplane argument](Yin_C_F0398_v1.md#spread) | Copied-row comparison and hyperplane count, with the modification to many copies proved here. |
| dependency | [Uniform leakage bound](Yin_C_F0399_v1.md#proof) | Leakage outside a prescribed small fraction, simultaneously for all scalar vectors. |

### Decision fraction-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:35 |
| status | proved |
| reason | The principal count holds uniformly at exponential cost and the exceptional values enter the independent tests through a space of small dimension. Independent inspection confirms the order of choices and the conditional argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Visibility on every positive fraction](#statement) | Uniform estimate, quantifier order and bounded-coordinate consequence. |
| argument | [Principal counts](#minor) | Full argument starting with convex concentration uniformly over principal restrictions. |
| support | [Rectangular tests](#rows) | Small coefficient subspaces and the cost of multiple copies. |
| support | [Deleting the small sites](#proof) | Construction of the coefficient space and independence before the union bound. |
| dependency | [Independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry laws and averaged conditions. |
| dependency | [Strict expansion](Yin_C_F0424_v1.md#statement) | Sufficient coefficient criterion in the example. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the visibility problem. |
| dependency | [Weak singular comparison](Yin_C_F0397_v1.md#weak) | Weak convergence on rescaled restrictions including the non-identical array case. |
| dependency | [Affine dichotomy](Yin_C_F0385_v17.md#statement) | Finiteness of the free log under no shrinkage, excluding a singular atom. |
| dependency | [Bounded-product convex concentration (9)](Yin_C_F0187_v2.md#argument) | Standard convex concentration inequality on independent bounded blocks as stated there, without re-auditing the external proof. |
| dependency | [Linear concentration estimate (6)](Yin_C_F0398_v1.md#proof) | Uniform coordinate small-ball bound at a fixed positive fraction of sites. |
| dependency | [Copied rows and hyperplane argument](Yin_C_F0398_v1.md#spread) | Copied-row comparison and hyperplane count, with the modification to many copies proved here. |
| dependency | [Uniform leakage bound](Yin_C_F0399_v1.md#proof) | Leakage outside a prescribed small fraction, simultaneously for all scalar vectors. |
| review | [Independent review](../audits/reviews/Yin_R_F0432_v1.md#finding) | Visibility on each positive fraction, including arbitrary exceptional coordinates and joint compact tuples. |
