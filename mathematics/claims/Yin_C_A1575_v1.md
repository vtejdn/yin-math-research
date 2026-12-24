---
author: Yin
---

# Finite tests for simultaneous filtrations on lattices with dimension gaps

A logarithmic filtration can give an inequality about just a few specified subspaces.
We show that this inequality, with a controlled additive error, follows from a computable finite list of lattice operations on those subspaces.
Only the dimensions on that list need tests.
They can be irrational, and only proper inclusions need a gap.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1344](Yin_C_A1344_v1.md#why-the-maximum-exists-without-completeness) for attainment.
We allow dimensions varying with the data, prove finite sufficiency and give a terminating search using only rational linear inequalities.
A bounded search of the local materials, public project directory and external literature on slope filtrations on lattices, approximate supermodularity and rank tests in amalgamated products supplied no finite test of this form.

## Statement

### Lattices sharing their fixed elements

Fix positive integers \(n,m\), a positive rational \(\delta\) and finite groups \(H_i\) for \(1\le i\le m\).
Use \(m\) bounded lattices \(L_i\) with distinguished elements \(K_i\) and actions of \(H_i\) by lattice automorphisms.
Identify their fixed sublattices by specified isomorphisms with a common bounded lattice \(L_0\).
Use terms starting from \(0,1,K_i\) in each \(L_i\), with meet, join, the actions and the following transfers allowed.
For a term \(P\) in \(L_i\), form
\[
                     \rho_i(P)=\bigwedge_{g\in H_i}gP
\]
and use this fixed element in any \(L_j\).
This also gives terms in \(L_0\).
The \(0,1\) of each lattice are common elements.

Let \(d_i:L_i\to[0,n]\) be modular increasing functions taking \(0,1\) to \(0,n\), respectively.
Let \(v_i:L_i\to\mathbb R\) vanish at zero.
Both families are invariant under their actions and agree on the common lattice, where we omit subscripts.
Use a real \(a\ge0\), and assume
\[
       0\le v_i(Q)-v_i(P)\le a(d_i(Q)-d_i(P))\qquad (P\le Q).       \tag{1}
\]
For \(W\in L_0\) put
\[
                 b(W)=\sum_{i=1}^m d_i(K_i\wedge W)-(m-1)d(W).
\]

### Finite inequality

There is an algorithm on \(n,m,\delta\) and the multiplication tables of the groups.
It produces a positive integer \(c\), finite lists of pairs of terms in the individual lattices for the two tests below and a finite list \(\mathcal W\) of common terms including zero.
Use the following tests with one \(e\ge0\).

* On the first list, \(P\le Q\) implies \(P=Q\) or \(d_i(Q)-d_i(P)\ge\delta\).
* On the second list,
\[
                 v_i(P)+v_i(Q)\le v_i(P\wedge Q)+v_i(P\vee Q)+e .   \tag{2}
\]

Whenever these tests pass,
\[
 \boxed{\quad
       \sum_i v_i(K_i)-(m-1)v(1)
                 \ \le\ a\max_{W\in\mathcal W} b(W)+ce .
       \quad}                                                       \tag{3}
\]
There are no conditions on the size of the lattices or on gaps at other pairs.
The output is independent of \(a,e\).

## Argument

### Search over finite lists

Use a separate sort for each \(L_i\).
In addition to the lattice and action symbols use maps \(F_{ij}\) from sort \(i\) to sort \(j\) for the transferred meets \(\rho_i\).
Impose the usual bounded lattice and group action identities, including preservation of both lattice operations and endpoints.
Impose \(F_{ii}=\rho_i\), invariance of \(F_{ij}(P)\) under \(H_j\), \(F_{jk}F_{ij}=F_{ik}\), and preservation of endpoints by the transfers.
Require that transfers preserve meets and joins of fixed elements, using \(\rho_i(P),\rho_i(Q)\) as the arguments.
On the fixed parts they thus give mutually inverse identifications.

Use variables \(D_i(P),v_i(P)\) for each term, with \(D_i\) standing for \(a d_i\).
Use the stated invariance and agreement, so in particular the values at \(F_{ij}(P)\) are those at \(\rho_i(P)\).
Impose modularity of \(D_i\), bounds \(0\le D_i\le na\), the endpoint equations, \(v_i(0)=0\), and (1) with upper bound \(D_i(Q)-D_i(P)\).
Impose the first test with gap \(\delta a\) in \(D_i\), and impose (2).
Include \(a,e\ge0\).

Enumerate all ground instances of these conditions on terms.
At step \(j\ge1\) take a growing finite part exhausting them, and finitely many common terms exhausting all transferred terms, always including zero.
Use the negation of (3) for that list with \(c=j\), writing \(a b\) with \(D_i\) in place of \(d_i\).
This means strict inequalities against each of the finitely many right sides.
Include all subterms used.
Guess equality classes of those terms within each sort, checking congruence wherever both results of an operation occur, and require equality of the numerical values on equal terms.
In order conditions use the lattice test \(P\wedge Q=P\), including that meet.
There are only finite choices followed by rational linear feasibility, with weak and strict inequalities.
One can eliminate a real variable by comparing every lower bound with every upper bound, using a strict comparison whenever either bound is strict.
Stop at inconsistency and output the two lists used, the common terms and \(j\).
Every actual violation with the stated tests would give a feasible assignment by taking \(D_i=a d_i\).

### Varying dimensions and the error scale

Suppose there is a feasible assignment at every step.
Use a nonprincipal ultrafilter on the steps.
Pass to the term lattices modulo the chosen equalities on a set in the ultrafilter.
Congruence and every required identity hold since each finite condition is eventually present.
We get precisely the stated identifications of the fixed parts, with each fixed class represented by its own transferred meet.
Take the ordered ultrapower of the real numbers for numerical values, extending each sequence arbitrarily at the finitely many missing steps.
We use the same letters for these values before taking the further quotient below.

The strict violation against the zero term gives
\[
             \sum_i v_i(K_i)-(m-1)v(1)>[j]e\ge0
\]
in this ordered field, where \([j]\) denotes the infinite step index.
Since \(0\le v_i\le na\), we have \(a>0\).
Divide \(D_i\) by \(a\) to get bounded ordered field dimensions \(d_i\), modular and increasing with gap at least \(\delta\) on every strict inclusion.
In particular each lattice has finite height.
There are only finitely many different dimensions in each lattice.
Indeed in a nontrivial lattice take a maximal proper element \(U\), available by finite height.
For \(P\not\le U\) we have
\[
                d_i(P)=d_i(P\wedge U)+d_i(1)-d_i(U).
\]
Induct on height inside \(U\).
This reasoning also applies on every interval from zero.

For volumes and parameters use the further ordered additive quotient \(\Lambda\) by the convex subgroup of values bounded in absolute value by some standard integer times \(e\).
For \(e=0\) this subgroup is zero.
Write \(v_i,a\) also for their resulting classes.
Multiplication on \(\Lambda\) by any bounded ordered field scalar is well defined.
It preserves order for nonnegative scalars and is strictly order preserving and invertible for positive scalars bounded below by a positive standard number, since their reciprocals are bounded.
Thus (1) holds in this module and (2) holds there with zero error.
Against each fixed common term the violation is still strict,
\[
                 \sum_i v_i(K_i)-(m-1)v(1)> a b(W).                 \tag{4}
\]
Indeed the difference before quotienting exceeds \([j]e\) for that term.
Here and below the dimensions are the ordered field values, so products such as \(a b(W)\) use the indicated module action.

### The common maximizing flag

For \(t\in\Lambda\) maximize \(v_i(P)-t d_i(P)\).
The cofinal dimension proof in [C1344](Yin_C_A1344_v1.md#why-the-maximum-exists-without-completeness) gives a largest optimizer here and on each interval from zero.
For clarity, the objective is supermodular and the dimension list finite.
A dimension is cofinal if its objective values dominate every attained value in the sense that for each attained value some element there does at least as well.
There is at least one cofinal dimension since a noncofinal dimension is strictly bounded above by a single attained value.
If there is no maximum, choose a threshold among the attained values bounding every noncofinal dimension, using any attained value if there are none.
Fix \(V\) of largest cofinal dimension above this threshold.
Every element of smallest cofinal dimension above the threshold lies inside \(V\).
Otherwise its meet and join with \(V\) both have noncofinal dimensions, contradicting supermodularity.
The interval up to \(V\) is then cofinal and shorter, since cofinality at the top dimension would give a maximum.
This proves attainment by induction.
The join of optimizers is optimal, so one of largest dimension is largest by inclusion.

At \(u<t\), if \(V\) is optimal at \(u\) and \(P\) at \(t\), replacing them by \(V\vee P,V\wedge P\) increases the sum of objectives by at least
\[
                       (t-u)\big(d_i(P)-d_i(P\wedge V)\big).
\]
A proper inclusion in the last difference would make this strictly positive by the gap.
Hence \(P\le V\).
In particular the largest optimizers, even when taken over all parameters, form a finite chain.
The largest optimizer in the full lattice is fixed by the group and is also largest in the common lattice.
Its objective there is independent of \(i\), giving one common flag \(W_t\).

### Integrating in the quotient

We justify the finite sums of [C1344](Yin_C_A1344_v1.md#the-finite-sums-in-the-ordered-group) for the varying dimensions.
Consider a full lattice or one restricted to \(P\le V\).
Its envelope of maximum objectives is the maximum of the lines belonging to its finite chain of largest optimizers.
Distinct members of this chain have dimension difference of absolute value at least \(\delta\).
Consequently their crossing parameters exist by the bounded reciprocal property.
This argument needs no reciprocal for the dimension difference of two incomparable elements.
Between consecutive crossings the winning chain member is constant.
At each endpoint it still gives the value of the envelope by the order of the affine differences.
The group \(\Lambda\) admits midpoints, so every nonempty interval of positive length has interior parameters.

By (1) the endpoint values at \(0,a\) of the restricted envelope are \(v_i(V),0\).
Summing successive decreases of the winning lines gives \(v_i(V)\) as the sum of the interval lengths times the corresponding dimensions.
If \(Q\) is the restricted largest optimizer at \(t\), then \(Q\le V\wedge W_t\).
Indeed \(Q\wedge W_t\) is a permitted restricted trial, so supermodularity makes \(Q\vee W_t\) optimal on the full lattice.
Therefore, with integrals denoting these finite sums,
\[
              v(1)=\int_0^a d(W_t)\,dt,\qquad
              v_i(K_i)\le\int_0^a d_i(K_i\wedge W_t)\,dt .
\]
When \(a=0\) in the quotient these conclusions follow directly from (1).
Refine the finitely many subdivisions together and bound the combined sum by \(a\) times the largest \(b(W_t)\) on the open intervals, using zero if there are none.
Each \(W_t\) is represented by a common term.
This contradicts (4) and proves termination.

## Current assessment

[Selected decision](#decision-reviewed-finite-filtrations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:38 |
| status | open |
| reason | The uniform finite implication for arbitrary gaps and its terminating algorithm await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lattices with shared fixed elements, finite tests and estimate (3) for arbitrary real dimensions. |
| argument | [Argument](#argument) | Search, passage to varying dimensions, attainment, common flag and termination. |
| dependency | [C1344](Yin_C_A1344_v1.md#why-the-maximum-exists-without-completeness) | Cofinal dimension and finite envelope arguments adapted to an ordered module with varying dimensions. |

### Decision reviewed-finite-filtrations

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:40 |
| status | proved |
| reason | I accept the finite implication and search. Comparable dimension gaps justify all divisions on the maximizing chain even for varying dimensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lattices with shared fixed elements, finite tests and estimate (3) for arbitrary real dimensions. |
| argument | [Argument](#argument) | Search, passage to varying dimensions, attainment, common flag and termination. |
| dependency | [C1344](Yin_C_A1344_v1.md#why-the-maximum-exists-without-completeness) | Cofinal dimension and finite envelope arguments adapted to an ordered module with varying dimensions. |
| review | [R1535](../audits/reviews/Yin_R_A1535_v1.md#finding) | Independent inspection of the lattice reduction, uniform finite estimate and termination for arbitrary comparable dimension gaps. |
