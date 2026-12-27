---
author: Yin
---

# Almost sure convergence for nested inverses of sparse letters at any diverging degree

<a id="statement"></a>
## The limit when new dense letters are needed for the graph

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take a fixed square expression \(F\) of order \(m\) built from complex constant matrices and the selfadjoint letters by addition, multiplication, adjoints and arbitrary finite nesting of rectangular Moore–Penrose inverses.
Allow nonzero kernels at any of the free evaluations.
Use the actual Moore–Penrose outputs at every size and the affiliated Moore–Penrose convention at free standard semicirculars in a finite von Neumann algebra with a faithful normal tracial state.
We retain [the independent Hermitian array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) and arbitrary coupling over the sizes.

In particular suppose all diagonals vanish and, after a possible common deterministic diagonal unitary conjugation at each size, the strict upper entries in each letter satisfy
\[
  W_{j,ih}=\frac{\theta_j\epsilon_{j,ih}}{\sqrt{n p_{j,ih}}},
       \qquad
       \Pr\{\epsilon_{j,ih}=1\}=\Pr\{\epsilon_{j,ih}=-1\}=p_{j,ih}/2,
       \qquad
       \Pr\{\epsilon_{j,ih}=0\}=1-p_{j,ih}.
\]
Take \(\theta_j\in\{1,{\rm i}\}\) and \(d_n\le n p_{j,ih}\le C_0 d_n\) for a fixed \(C_0\) and \(d_n\to\infty\), however slowly.
Alternatively one may use the four equiprobable phases \(1,-1,{\rm i},-{\rm i}\) conditional on a nonzero entry, with \(\theta_j=1\) and this alternative on every letter.
In both models a nonzero entry has modulus \(1/\sqrt{n p_{j,ih}}\).

Then the empirical eigenvalue probabilities of \(F(W)\) converge weakly almost surely on the whole sequence to the Brown probability of \(F(s)\).
The means converge weakly.
Use algebraic multiplicity, weights \(1/(mn)\) and the normalized free matrix trace.
The potentials centered by their respective unit disk averages converge almost surely in all local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the norm errors on fixed disks.
The extension to nested inverses using auxiliary letters in the dense subspace was developed for Yin on 2026-12-27.

<a id="general"></a>
## More general sparse inputs

Here is a sufficient condition for the same conclusions.
Keep (L-off), (D-trunc) and use either of the following options after the common unitary change.

* Each strict upper entry satisfies \(\overline{W_{j,ih}}=\sigma_j W_{j,ih}\) almost surely for signs \(\sigma_j\in\{1,-1\}\) fixed per letter at each size.
* For every letter
  \[
       \liminf_n\ \min_{\sigma=\pm1,\ |\lambda_i|=1}
       \frac1{n^2}\sum_{i\ne h}
            \left(1-\operatorname{Re}\big(\sigma\bar\lambda_i\lambda_h
                                  n\,\mathbb E W_{j,ih}^2\big)\right)>0.
                                                                    \tag{1}
  \]

Use [the concentration and neighborhood conditions (1)–(2)](Yin_C_F0800_v1.md#conditions) for each original letter with the same sequences.
Use the first, per-letter version of the concentration condition, and take \(v_n\ge4\log n\).
Use the graph joining distinct sites whenever **any original letter** there is nonzero.
Require the neighborhood condition for every fixed depth.
Use the same exceptional diagonal definition there, with the negative-sign condition only in the signed case.
This version does not require the nonzero variables to be symmetric around zero conditional on any smaller events.
It uses the original support graph, including any nonzero mean subtractions.

<a id="argument"></a>
## Keeping the auxiliary letters out of the propagation graph

Make the indicated change of coordinates first.
The output is conjugated by the same site unitary on every channel, by the Penrose equations at each node.
Use [the completion of the rectangular graph](Yin_C_F0798_v1.md#statement) for \(F\), with independent auxiliary letters.
In the signed option use the real and purely imaginary letters there with zero diagonals, in the coordinates after conjugation.
In the second option take [the complex auxiliary choice](Yin_C_F0798_v1.md#complex).
Thus the enlarged free denominator is injective, the free output is \(F(s)\), and almost surely at all sufficiently large sizes
\[
             F(W)=-C(W,G)Q(W,G)^\dagger B(W,G).
\]
In particular this identity does not require the finite graph to have its maximal rank.
The enlarged input still satisfies the two qualitative conditions.
The signed option keeps the exact signs.
For (1) every new letter has zero strict upper pseudovariance and satisfies (1).
The pairwise separation test on **all noisy strict types** in [the orientation hypotheses](Yin_C_F0659_v1.md#statement) therefore holds.
Indeed whenever a required signing exists, its two types have a common nonempty active set, and the sum of nonnegative defects there is bounded below by the sum on any one active letter, uniformly over signs and site phases.

On an auxiliary strict upper entry the probability of a ball of radius \(e^{-v_n}\) is at most \(C\sqrt n\,e^{-v_n}\), by the uniform density of one real coordinate.
Thus the cap \(\lambda_n/n\) in the concentration condition is attained at every auxiliary pair for all large sizes.
The concentration condition holds on the enlarged tuple after decreasing the common fixed lower constant if necessary.
No exceptional diagonal sites have been added.

Use [the subspace criterion for dense directions](Yin_C_F0801_v1.md#criterion) with \(V\) the coordinate subspace of the new letters.
Here \(V\) is in the space of letter coefficients and is distinct from a matrix used in the graph equations.
The resulting site graph in that criterion uses only the original nonzero entries.
We verify [its rank condition (F)](Yin_C_F0801_v1.md#rank).
By [the strict blocks of the auxiliary letters](Yin_C_F0798_v1.md#flags) we can take simultaneous strict flags of \(Q\) and \(M_z\) in which those letters occur only on strict constant diagonal copies.
Take the adjoint reversed flag on \(Q^*\) and the reverse transpose flags in the other orientation.
The three physical groups have intergroup couplings only in the drift.
Hence any basis of the auxiliary coordinate subspace gives a concatenation of channel maps whose rank is the sum of the corresponding diagonal ranks.
The same is true after signing and transposition on the second set of copies and on the doubled tuple.
Individual sign and flag choices from a finite set can be treated on their respective deterministic subsequences.
Thus the rank condition holds on every required tuple.
Its stabilization depth is fixed, and the graph hypothesis was made for every fixed depth.
This proves the more general assertion by the dense direction criterion.
Integration over the auxiliary array gives the conclusions on the original experiment, as in [the transfer for nested inverses](Yin_C_F0799_v1.md#argument).

<a id="rates"></a>
## Application to the displayed laws

The two-phase model meets the signed option.
In the four-phase model (1) holds since the second complex moment off the diagonal is zero.
In both cases the nonzero modulus is at most \(1/\sqrt{d_n}\), giving (L-off), and distinct atoms at any one position have distance at least \(1/\sqrt n\).
Thus the mass outside any ball of radius \(n^{-4}\) is at least \(p_{j,ih}/2\) for large \(n\), including at probabilities near one.

On the deterministic sizes with \(d_n<8\log n\) take
\[
        \lambda_n=\min(\log n,d_n/2),\qquad
                  t_n=\sqrt{\lambda_n},\qquad v_n=4\log n.
\]
Use no exceptional sites.
Each pair attains \(\lambda_n/n\) in the capped test.
The maximum expected degree of the original graph counting letters separately is \(O(d_n)\), and \(\log(2+d_n)=o(t_n)\).
The [neighborhood bound at every fixed depth](Yin_C_F0800_v1.md#graph) applies.
Use the preceding proof at these sizes.

On the remaining sizes the concentration bound holds with \(\alpha_n=4\log n/n\), including the newly added letters.
Apply the [almost sure comparison above logarithmic degree](Yin_C_F0659_v1.md#statement) directly to the enlarged realization with the same \(v_n\) and zero diagonal.
The orientation and flag checks were made above.
This step needs no neighborhood condition.
Transfer the result to the original output and intersect the events for the two deterministic sets of sizes.
This proves the stated all-size conclusions for every coupling.

## Current assessment

[Selected decision](#decision-nested-sparse-reviewed)

## Assessment history

### Decision nested-sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:05 |
| status | open |
| reason | The proposed nested theorem confines the auxiliary letters to the subspace tested by the horizontal ranks. The original support graph and both orientation hypotheses require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nested sparse limit](#statement) | All-size almost sure limit with two or four equiprobable phases conditional on nonzero entries and arbitrary divergence of the expected degree. |
| support | [Input criterion](#general) | Per-letter concentration on the original entries and fixed-depth propagation for the graph of original supports. |
| argument | [Auxiliary blocks](#argument) | Exact reduction, signs or separation, and verification of the full horizontal rank test in both orientations. |
| argument | [Degrees](#rates) | The two deterministic ranges of degrees and transfer to the original experiment. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and nested outputs. |
| support | [the independent Hermitian array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and entry conventions for the original arrays. |
| dependency | [the concentration and neighborhood conditions (1)–(2)](Yin_C_F0800_v1.md#conditions) | Capped concentration, exceptional diagonal sites and fixed-depth graph growth. |
| dependency | [the completion of the rectangular graph](Yin_C_F0798_v1.md#statement) | Exact finite identity with zero-diagonal auxiliary letters and injective enlarged free denominator. |
| dependency | [the complex auxiliary choice](Yin_C_F0798_v1.md#complex) | Version preserving the pseudovariance separation in the second option. |
| dependency | [almost sure comparison above logarithmic degree](Yin_C_F0659_v1.md#statement) | Full physical flag orientation requirements and all-size comparison at large degree. |
| dependency | [the subspace criterion for dense directions](Yin_C_F0801_v1.md#criterion) | Propagation criterion after removing a fixed subspace of letter directions. |
| dependency | [its rank condition (F)](Yin_C_F0801_v1.md#rank) | Joint rank test for a dense subspace on the full tuples. |
| dependency | [the strict blocks of the auxiliary letters](Yin_C_F0798_v1.md#flags) | Two diagonal groups containing all the auxiliary coefficients. |
| dependency | [the transfer for nested inverses](Yin_C_F0799_v1.md#argument) | Enlargement and projection of the probability-one event. |
| dependency | [neighborhood bound at every fixed depth](Yin_C_F0800_v1.md#graph) | Support graph bound under the expected degree estimate. |

### Decision nested-sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:16 |
| status | proved |
| reason | The independent review verifies the exact graph identity and the rank condition separately in both orientations. The auxiliary letters meet the concentration requirement while the original supports suffice for the sparse propagation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nested sparse limit](#statement) | All-size almost sure limit with two or four equiprobable phases conditional on nonzero entries and arbitrary divergence of the expected degree. |
| support | [Input criterion](#general) | Per-letter concentration on the original entries and fixed-depth propagation for the graph of original supports. |
| argument | [Auxiliary blocks](#argument) | Exact reduction, signs or separation, and verification of the full horizontal rank test in both orientations. |
| argument | [Degrees](#rates) | The two deterministic ranges of degrees and transfer to the original experiment. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and nested outputs. |
| support | [the independent Hermitian array hypotheses](../tasks/Yin_T_F0013_v2.md#input-model) | Independence and entry conventions for the original arrays. |
| dependency | [the concentration and neighborhood conditions (1)–(2)](Yin_C_F0800_v1.md#conditions) | Capped concentration, exceptional diagonal sites and fixed-depth graph growth. |
| dependency | [the completion of the rectangular graph](Yin_C_F0798_v1.md#statement) | Exact finite identity with zero-diagonal auxiliary letters and injective enlarged free denominator. |
| dependency | [the complex auxiliary choice](Yin_C_F0798_v1.md#complex) | Version preserving the pseudovariance separation in the second option. |
| dependency | [almost sure comparison above logarithmic degree](Yin_C_F0659_v1.md#statement) | Full physical flag orientation requirements and all-size comparison at large degree. |
| dependency | [the subspace criterion for dense directions](Yin_C_F0801_v1.md#criterion) | Propagation criterion after removing a fixed subspace of letter directions. |
| dependency | [its rank condition (F)](Yin_C_F0801_v1.md#rank) | Joint rank test for a dense subspace on the full tuples. |
| dependency | [the strict blocks of the auxiliary letters](Yin_C_F0798_v1.md#flags) | Two diagonal groups containing all the auxiliary coefficients. |
| dependency | [the transfer for nested inverses](Yin_C_F0799_v1.md#argument) | Enlargement and projection of the probability-one event. |
| dependency | [neighborhood bound at every fixed depth](Yin_C_F0800_v1.md#graph) | Support graph bound under the expected degree estimate. |
| review | [Independent review](../audits/reviews/Yin_R_F0806_v1.md#finding) | Independent review of the nested all-size limit on signed and phase-separated sparse arrays. |
