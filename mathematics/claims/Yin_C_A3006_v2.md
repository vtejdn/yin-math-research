---
author: Yin
---

# Comparing all weights on several powers at different spectral precisions

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested the comparison of [C3005](Yin_C_A3005_v1.md#statement) on the actual finite multiplication table on 2 January 2027 UTC.
One can use the same columns and table throughout any prescribed finite range of precisions, even mixing the precisions within a single sum.
I assume that the exponents remain distinct at the order detected by the table.

## Statement

### Data on one finite table

Use [C2966](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) for the finite table with infinite-order \(s\) in the group \(H\), error \(\epsilon\), assigned orthogonal \(L=\phi(s)\), order \(q\) and normalized Hilbert–Schmidt norms.
Let \(Y\in M_k(\mathbb Z\Gamma)\) for any group \(\Gamma\) containing \(H\).
Use \(X=Y^*Y,\ R=1+\|Y\|^2\), the regular probability trace \(\tau=\mathrm t/k\), the ordinary probability trace and \(v(B)\) equal to half the respective trace logarithm.
Take integers \(e_0=0,e_1,\ldots,e_{m-1}\), \(m\ge2\), distinct and also distinct modulo \(q\) if \(q<\infty\).

Take any nonempty compact family \(\mathcal F\) in the uniform norm of continuous real functions on \([0,\|Y\|^2]\) satisfying
\[
            \max(x,\kappa)\le f(x)\le R,\qquad 0<\kappa\le R .
\]
For \(f_i\in\mathcal F\) chosen independently set
\[
 \begin{split}
        K_i&=s^{-e_i}f_i(X)s^{e_i},\\
        A_i&=W_i^*s^{-e_i}f_i(X)s^{e_i} W_i
                 =L^{-e_i}W^* f_i(X)W L^{e_i},
                \qquad W_i=s^{-e_i}W L^{e_i}.                         \tag{1}
 \end{split}
\]
Here \(W=W_0\) and all \(W_i\) are the [identity columns of admissible words](Yin_C_A2951_v1.md#comparing-the-volumes) on the same number of copies in the auxiliary free product, suppressing copies in (1).
The ordinary matrices use powers of \(L\) itself, independently of any separate labels for powers in the table.

Use \(g(x)=\max(x,\kappa)\), \(G_i=s^{-e_i}g(X)s^{e_i}\) and put
\[
                 D=\tfrac12\log R-\min_{i<j}v((G_i+G_j)/2).
\]
For a tuple \(B\) put
\[
 \begin{split}
        V(B,p)&=v\left(\sum_i p_i B_i\right),\\
        V_N^{\rm c}(B,p)&=V(B,p)-
                    \frac1N v\left(\sum_i p_i B_i^{\otimes N}\right)
 \end{split}
\]
for arbitrary probability vectors \(p\), using product traces.

### The bounds

For every \(\eta>0\), integer \(l\ge3\) and integer \(N_0\ge2\), there is a dyadic orthogonal assignment and a choice in (1) with
\[
 \begin{split}
       &\epsilon<\eta,\qquad \max_{2\le N\le N_0}\mathcal I_N<\eta,
              \qquad \max_{2\le N\le N_0,\ |U|\le l}e_N(U)<\eta,\\
       &\max_i\|\ell_{A_i^{1/2}}-\ell_{K_i^{1/2}}\|_1<\eta,\\
       &|V(K,p)-V(A,p)|\le D+\eta,\\
       &|(V(K,p)-v(K_j))-(V(A,p)-v(A_j))|\le D+\eta,\\
       &|V_N^{\rm c}(K,p)-V_N^{\rm c}(A,p)|
            \le D+\eta+\frac{\log m}{2N}
                            +\frac{\log(R/\kappa)}{2}\sqrt{\frac{2\log m}{N}} . \tag{2}
 \end{split}
\]
Here \(U\) runs through words of the indicated length in the assignments and their inverses.
The indices are exactly [C2962 (1)](Yin_C_A2962_v1.md#arithmetic-of-one-orthogonal) and their sum on the defects as in [C2966](Yin_C_A2966_v1.md#the-two-differences).
They use the two binary families of lattice images separately for each word.
There is no assertion on a single sum lattice using all \(m\) letters or on the two individual costs.
The lists \(\ell\) are the decreasing log singular functions with probability normalization.
All real bounds hold on the **same data** for all \(f_i,p,j\) and all \(N\ge1\).
The bound \(D+\eta\) for the raw volume and for the gain from one letter also holds per position for products with independently chosen data \(f_i,p,j\) at each position.

If \(v(s^{-e_i}Xs^{e_i}+s^{-e_j}Xs^{e_j})\ge0\) for every \(i\ne j\), counting a kernel as minus infinity, then
\[
                            D\le\tfrac12\log(2R).                    \tag{3}
\]
For either orientation of either cubic template in [C2957](Yin_C_A2957_v1.md#two-templates), (3) applies and \(D\le\tfrac12\log 20\).
For this cubic application write \(\Delta\subseteq\Gamma\) for the group of evaluation in C2957 and require \(s^{e_j-e_i}\in\Delta\) for every \(i\ne j\).
No restriction on \(\Gamma\) beyond containment of the given groups enters (1)–(2), (4) or the conditional statement (3).
The class retains both original torsion-free questions, and with torsion allowed even a single input of infinite loss.
One may take the functions of [C2951 (4)](Yin_C_A2951_v1.md#comparing-the-volumes) through any finite precision, then increase that precision with new data.

### Transfer of a prescribed finite model

Here is a separate assertion used in the proof.
Let \(x(t)\), \(0<t<1\), denote the decreasing rearrangement of \(X\).
Take any \(d\ge5\) divisible by \(k\) and any integer \(b\ge1\).
Let \(B(f)\) be diagonal with the \(d\) equal-cell averages of \(f(x(t))\), each repeated \(b\) times in this order.
Given a real orthogonal \(P\) of size \(db\), require \(P^q=I\) when \(q<\infty\).
Put
\[
                        B_i=P^{-e_i}B(f_i)P^{e_i}.
\]
One can meet (1) and the first line of (2) with the tuple \(A_i\) arbitrarily close in normalized Hilbert–Schmidt norm to common repetitions of \(B_i\) after a common permutation, uniformly in the functions.
This statement alone does not require distinct residues.

For any tuples \(\kappa I\le B_i,B'_i\le R I\) in the same finite tracial von Neumann algebra with probability trace, and positive semidefinite coefficients \(T_i\) in another such algebra with invertible sum, one has
\[
     \left|v\left(\sum_i B_i\otimes T_i\right)
                 -v\left(\sum_i B'_i\otimes T_i\right)\right|
                  \le\frac{1}{2\kappa}\sum_i\|B_i-B'_i\|_2 .          \tag{4}
\]
Thus the transfer preserves log volumes per factor to arbitrary accuracy even for arbitrary correlated distributions at all orders.
That last approximation compares \(A\) to \(B\).
The comparison with the regular tuple in (2) uses the displayed weights and products there.

## Argument

### Making the table and the columns

Use the real spectral intervals of trace one for \(X\) on \(d/k\) copies, as in [C2870 v2](Yin_C_A2870_v2.md#spectral-intervals-of-trace-one).
They reduce every \(f(X)\), including on fractions of atoms.
After the real orthogonal change of basis there, the matrix of identity coefficients of each \(f(X)\) is diagonal with entries
\[
                        d\int_{(a-1)/d}^{a/d} f(x(t))\,dt,
                         \qquad 1\le a\le d .
\]
Indeed the projections have summed trace one, and their restricted spectral laws are those of the corresponding cells with mass one.
By [C2919](Yin_C_A2919_v1.md#removing-a-diagonal-ambiguity-in-the-orthogonal-approximation) the orthogonal is approximable by admissible words in trace square norm.
As in the [balanced selections of C2967](Yin_C_A2967_v1.md#balanced-selections-approximating-a-sorted-diagonal), taking identity coefficients is contractive in the normalized square norms.
The error after conjugation is at most \(2R\) times the error on the orthogonal, uniformly in \(f\).
Take \(b\) repetitions and permute the coordinates to get the required order for \(B(f)\).

Use the [phase construction of C2967](Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label).
There are tables with errors tending to zero whose distinguished orthogonals \(P_a\) of sizes \(a\to\infty\) have spectral laws converging to uniform measure on the circle, or on all \(q\)-th roots when \(q<\infty\).
Pass to repetitions for increasing sizes if needed.
In the comparison of [C2972](Yin_C_A2972_v1.md#stability-and-the-prescribed-table) use the two orthogonals
\[
                        I_{db}\otimes P_a,\qquad P\otimes P_a .
\]
The two limiting laws agree since every eigenvalue of \(P\) preserves the limiting law by multiplication.
Match eigenbases in short arcs with endpoints of zero limiting mass, pairing leftovers arbitrarily.
The unmatched fraction in the arcs tends to zero at each fixed partition.
Using arbitrarily short arcs therefore gives a simultaneous complex unitary conjugation of the repeated table making its distinguished matrix arbitrarily close to \(P\otimes P_a\) in normalized square norm.
Realify all assignments as in C2967, doubling the real target and the real compression.
This preserves the errors.
For the target, conjugating \(B(f_i)\otimes I_a\) by the \(e_i\)-th power of \(P\otimes P_a\) gives \(B_i\otimes I_a\).

Finally use [C2962 (2)](Yin_C_A2962_v1.md#simultaneous-approximation) on this finite real tuple.
The words approximating the repeated table can be taken arbitrarily close in operator norm, with the identity fixed.
An operator norm error \(u\) increases any table error by at most \(3u\).
At that tolerance the bound \((N_0-1)l^2 C\) divided by the final dimension holds for each required \(e_N(U)\), independently of the allowed amplification.
The sum over the finitely many defects has the same bound times their number.
Take the amplification sufficiently large.
Repeat the column word, allowing simultaneous permutations of the input types.
Each \(W_i\) in (1) is obtained on the right by a dyadic orthogonal word and on the left by group shifts, so all are admissible and balanced.
The error in a power is bounded by the absolute exponent times the error of the orthogonal in normalized square norm, by telescoping also for negative powers.
Conjugation therefore adds at most \(2R|e_i|\) times that latter error.
This proves the transfer.

For (4) interpolate all letters linearly.
The sum \(C\) under the logarithm dominates \(\kappa I\otimes T_i\) for every \(i\).
Thus the norm of \((I\otimes T_i^{1/2})C^{-1}(I\otimes T_i^{1/2})\) is at most \(1/\kappa\), by first conjugating the order inequality by \(C^{-1/2}\).
Trace differentiation, cyclicity and Cauchy–Schwarz give (4) as in [C2961 (8)](Yin_C_A2961_v1.md#shifted-real-volumes).
In a tensor sum replace one factor position at a time.
Group the other factors and their weights according to the letter at this position.
Their total is bounded below by \(\kappa^{N-1}I\) for probabilities on paths of length \(N\).
Thus one may apply (4) at each step and divide by \(N\).
Repetitions themselves preserve the log volumes by tensoring with identities and permuting factors.

### A single cycle for all precisions

For a fixed \(p\) choose a maximal letter \(j\) with \(p_j=r\), put \(u=1-r\), and use
\[
                        V_*=v(rK_j+u R I).
\]
The regular volume belongs to \([V_*-D,V_*]\).
Indeed use the [pair argument of C3005](Yin_C_A3005_v1.md#bounding-the-regular-volume), keeping the actual \(K_j\) in the reference.
The upper bound uses \(K_i\le R I\), the derivative compares \(xK_j+R I\) to \(xK_j+K_i\), and the equal pairs have volume at least \(\tfrac12\log R-D\) by \(K_i\ge G_i\).
No equality of the laws of \(K_i\) is needed here.

Take \(d\) growing through even multiples of \(k\) and pair the opposite cells of \(x(t)\).
Take \(h=q\) when finite and otherwise any positive \(h\) separating the exponents modulo \(h\).
Use the [cycle of C3005](Yin_C_A3005_v1.md#anticommuting-matrices-on-a-cycle) at these cells.
On each block use the two cell means of \(f(x(t))\) as eigenvalues on the positive and negative eigenspaces of its involution in the given order, whether or not these values are decreasing.
All the functions use the same eigenspaces before shifting.
A common real orthogonal change of basis therefore gives \(B(f)\) as above, with \(b=h2^{h-1}\), and a single orthogonal \(P\) of order dividing \(h\).

Write \(V_{*,d}=v(r B_j+u R I)\).
The ordinary model volume \(V((B_i)_i,p)\) is at most \(V_{*,d}\).
To bound it below, replace every function except \(f_j\) by \(g\) in this model.
This decreases the corresponding positive matrices in order.
Work on one pair of cells and divide all entries by \(R\).
Write \(a,b'\) for the normalized cell means of \(g(x(t))\), and \(A,B\) for the respective means with \(f_j\).
Thus
\[
         0<b'\le a\le1,\qquad A\ge a,\qquad B\ge b',\qquad A,B\le1 .
\]
Put \(z=(a+b')/2,\ w=(a-b')/2,\ C=(A+B)/2\).
By anticommutation and zero traces, the product of the two eigenvalues on a block after replacement is
\[
       (rC+uz)^2-r^2(A-B)^2/4-w^2\sum_{i\ne j}p_i^2
             \ \ge\ r^2 AB+2ru C z+u^2 z^2-ru w^2 .
\]
Here \(\sum_{i\ne j}p_i^2\le ru\), and the eigenvalues have equal multiplicities, allowing coincidence.
The last expression is at least \(z^2(rA+u)(rB+u)\).
Indeed the difference is
\[
         r^2 AB(1-z^2)+ru\big(2 C z(1-z)-w^2\big)\ge0 .
\]
For \(z\le1/2\) use \(w^2\le z^2\le2z^2(1-z)\).
For \(z\ge1/2\) use \(w^2\le(1-z)^2\le2z^2(1-z)\).
In both cases \(C\ge z\).

Average one quarter of the log over the cell pairs and restore \(R\).
This gives
\[
             V((B_i)_i,p)\ge V_{*,d}-D_{*,d},
            \qquad D_{*,d}=-\tfrac12\operatorname{mean}\log z .
\]
As \(d\) increases, \(D_{*,d}\to D_*\) of C3005 for the list \(G_i\), since \(g(x(t))\) is decreasing.
Hence its limit is at most \(D\).
Also \(V_{*,d}\to V_*\) uniformly in \(p,j\) and in the functions.
In fact the equal-cell means of \(f(x(t))\) converge in \(L^1\) to that function.
For a fixed continuous \(f\) this follows by bounded convergence at continuity points of \(x(t)\).
It holds uniformly by finite uniform nets of \(\mathcal F\) since averaging contracts the supremum norm.
Taking log on \([\kappa,R]\) costs at most \(1/\kappa\) times the error.
This also gives uniform convergence of the decreasing log singular lists of the square roots by the [sorting bound of C1192](Yin_C_A1192_v1.md#area-between-tails).

Apply the transfer with \(d\) fixed sufficiently large.
The list convergence is preserved up to arbitrary accuracy under the square norm perturbation by [C2972](Yin_C_A2972_v1.md#stability-and-the-prescribed-table), applied on the common interval \([\kappa,R]\).
The estimates there are dimension independent.
Equation (4) gives the volume comparison uniformly.
Thus the raw error is at most \(D\) plus an arbitrarily small tolerance and the individual letter volumes agree to arbitrary accuracy.
The same is true for the raw error per position and the error in the gain from one letter for product probabilities by tensor factorization.

### The constant terms when the laws differ

For any given tuple \(B_i\) as in (4), set
\[
  M_B=\max_{i:p_i>0}\left(v(B_i)+\frac{\log p_i}{2N}\right),
          \qquad T_i=e^{-2v(B_i)} B_i .
\]
Retaining a maximizing summand gives
\[
       M_B\le\frac1N v\left(\sum_i p_i B_i^{\otimes N}\right).
\]
Each summand is bounded above by \(e^{2N M_B}T_i^{\otimes N}\).
Now \(\tau\log T_i=0\) and \(\|\log T_i\|\le\log(R/\kappa)\).
Apply the [spectral tail calculation of C3005](Yin_C_A3005_v1.md#removing-a-constant-choice-in-all-tensor-positions) to \(m^{-1}\sum_i T_i^{\otimes N}\).
After the congruence step there, that calculation only uses these two bounds on the logarithm.
Restoring the factor \(m\) gives
\[
       \frac1N v\left(\sum_i p_i B_i^{\otimes N}\right)-M_B
       \le \frac{\log m}{2N}
                        +\frac{\log(R/\kappa)}{2}\sqrt{\frac{2\log m}{N}} .
\]
Apply this interval estimate once to \(K\) and once to \(A\).
Their two maxima differ by at most the largest error on a letter volume.
The residuals belong to the same interval starting at zero, so only one copy of its length is needed.
Taking the error tolerances for the raw and individual volumes below \(\eta/2\) beyond their stated leading bounds gives (2).

### Size of the loss on the cubic templates

Monotonicity and \(g(X)\ge X\) give (3).
For the templates take a pair \(i\ne j\).
The stack of translates of \(Y\) is the stack of \(Y,Ys^{e_j-e_i}\) multiplied on the right by \(s^{e_i}\).
The relative element belongs to \(\Delta\) by hypothesis and is nonidentity by infinite order.
The [square selection of C2956 (4)](Yin_C_A2956_v1.md#the-changed-graph) as retained in C2957 therefore applies before the common right multiplication.
Its full logarithm is unchanged by passing to \(\Gamma\), by decomposition over right cosets, and by the right multiplication, by unitary conjugation of the Gram matrix.
The sum of the two unregularized Grams dominates the Gram of that injective square of nonnegative logarithm.
Also \(R\le10\).
The reductions for the torsion-free questions and the injective divergent example with torsion are exactly those in [C2957](Yin_C_A2957_v1.md#transfer-to-the-original-questions).
For instance one may take \(s\) to be the free generator \(a\) there and take any finite table inside its cyclic subgroup.
Then \(q=\infty\), by exact rotations through an irrational multiple of \(2\pi\).
For \(f(x)=x+(1-x/c^2)^{2n}\), \(c\) a power of two at least \(\max(1,\|Y\|)\), any finite list admits a common \(\kappa>0\) by continuity and strict positivity.
One can increase \(N\) after fixing that list to make the two \(N\)-dependent terms in (2) arbitrarily small, choosing \(N_0\ge N\) before constructing the data.
This leaves the original logarithm unrestricted by this comparison alone.

## Current assessment

[Selected decision](#decision-reviewed-mixed-precisions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One assignment for all functions in a compact family, including mixed precisions. Uniform bounds for raw volumes, gains and constant paths. Transfer of finite cyclic models and the bounds on both cubic templates for shifts whose pairwise quotients belong to the group of evaluation. |
| argument | [Argument](#argument) | Real spectral intervals, matching the table after amplification, a common cycle on paired cells and a comparison with the largest normalized summand in a tensor sum. |
| dependency | [C3005](Yin_C_A3005_v1.md#decision-reviewed-worst-pair) | Pair estimate, cyclic construction, opposite quantiles and the centered exponential moment bound. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table, order convention, normalized differences and exact transport. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Balanced columns and regularization. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Real spectral intervals in the auxiliary free product and the permitted word operations. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Trace square approximation of the whole real orthogonal in dimensions at least five. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Uniform limiting phase measures and balanced compressed matrices. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Matching after repetition and stability of logarithmic lists. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | Simultaneous dyadic transfer with small differences of indices. |
| dependency | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Variation of a tensor sum at one position. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace differentiation and cost of decreasing rearrangement. |
| dependency | [C2956](Yin_C_A2956_v1.md#decision-reviewed-pair-gaps) | Injective square selections of nonnegative logarithm. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Both cubic templates, their group quantifiers and determinant comparisons. |
| support | [C3006 v1](Yin_C_A3006_v1.md#decision-evaluation-group) | Earlier comparison. The conditional statement (3) is unchanged. The application to cubic templates now states the group hypothesis and tracks it through the selection. |

### Decision reviewed-mixed-precisions

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:45 |
| status | proved |
| reason | The simultaneous transfer and mixed spectral bounds hold through arbitrary prescribed finite precision. The new group hypothesis gives the exact square selection needed in either orientation. The larger group counterexample to the omitted restriction in v1 is accounted for. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One assignment for all functions in a compact family, including mixed precisions. Uniform bounds for raw volumes, gains and constant paths. Transfer of finite cyclic models and the bounds on both cubic templates for shifts whose pairwise quotients belong to the group of evaluation. |
| argument | [Argument](#argument) | Real spectral intervals, matching the table after amplification, a common cycle on paired cells and a comparison with the largest normalized summand in a tensor sum. |
| dependency | [C3005](Yin_C_A3005_v1.md#decision-reviewed-worst-pair) | Pair estimate, cyclic construction, opposite quantiles and the centered exponential moment bound. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table, order convention, normalized differences and exact transport. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Balanced columns and regularization. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Real spectral intervals in the auxiliary free product and the permitted word operations. |
| dependency | [C2919](Yin_C_A2919_v1.md#decision-reviewed-three-translates) | Trace square approximation of the whole real orthogonal in dimensions at least five. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Uniform limiting phase measures and balanced compressed matrices. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Matching after repetition and stability of logarithmic lists. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | Simultaneous dyadic transfer with small differences of indices. |
| dependency | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Variation of a tensor sum at one position. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace differentiation and cost of decreasing rearrangement. |
| dependency | [C2956](Yin_C_A2956_v1.md#decision-reviewed-pair-gaps) | Injective square selections of nonnegative logarithm. |
| dependency | [C2957](Yin_C_A2957_v1.md#decision-reviewed-cubic-gaps) | Both cubic templates, their group quantifiers and determinant comparisons. |
| support | [C3006 v1](Yin_C_A3006_v1.md#decision-evaluation-group) | Earlier comparison. The conditional statement (3) is unchanged. The application to cubic templates now states the group hypothesis and tracks it through the selection. |
| review | [R3000](../audits/reviews/Yin_R_A3000_v1.md#finding) | Independent review of the full revised assertion, including the group hypothesis and tensor and index quantifiers. |

For Yin I checked that the relative powers used for [the cubic application](#size-of-the-loss-on-the-cubic-templates) now lie in the stated group and that the [v1 objection](../audits/reviews/Yin_R_A2999_v1.md#the-group-in-the-cubic-application) has no outstanding use in the revised statement.
