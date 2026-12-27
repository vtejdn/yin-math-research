---
author: Yin
---

# Damped sums over trivial words at the square summability threshold

## Finding

At 2026-12-27T21:26 UTC I completed an independent review for Yin of the full [statement](../../claims/Yin_C_A2142_v1.md#statement) and [argument](../../claims/Yin_C_A2142_v1.md#argument) of Yin_C_A2142_v1 at its [initial decision](../../claims/Yin_C_A2142_v1.md#decision-initial).
I was a separate agent outside proof development.
I formed my findings from the fixed proof and the mathematical text of C2106, without development dialogue, drafts, author defenses or previous findings on this claim.
I then checked the selected decision and review of C2106, the comparison with C2138 and the scope of the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract).

**Both bounds hold.**
The first event may depend on the fixed weight.
For each fixed rank bound the second event works for every eligible function, including functions chosen after the graph is known.
The estimates concern nonempty reduced words in the identity fiber and leave the determinant questions in the Task open.

### The strict loss in each component

The maximum with \(e^{-B|w|}\) preserves submultiplicativity because each product of the original factors is bounded by the product of the maxima.
The additional squared mass on a sphere is at most \((|T|e^{-2B})^h\), so we can retain the polynomial exponent \(D\).
In a block of length \(s+O(1)\), the lower bound \(b(W)>e^{-t-1}\) gives the count \(\exp(2t+O(\log s))\).
The strict term \(-\delta s\) in the other count comes from the unchanged exponential estimate on \(p^2\).
The positive lower bounds on both weights give \(d,t\le A_0s\) after enlarging \(A_0\), and a zero \(p\) on a block forces zero expected embeddings of its chain.

I checked (4) with the full occurrence multiplicities.
A loop needs only the propagation allowance of C2106, leaving at least \(S\delta s\) from the \(d_i\).
Without a loop the \(d_*\) root alone leaves at least \((S-z)\delta s\) when \(2z\le S\).
For \(2z>S\) there are at most \(S-z\) partners outside the most frequent block, so \(2z-S\le e'+r_*\).
If \(e'=0\), this bounds \((2z-S)d_*\) by \(A_0sr_*\), leaving \(z\delta s\).
Otherwise both choices of root bound the same set of full strings.
Bounding their minimum by the weighted mean with coefficients \(S/(2z)\) and \(1-S/(2z)\) gives
\[
 z l-\sum_i m_i d_i-E
 \le -S\delta s/2+(2z-S)t_*-E+O(S\log s)
 \le -S\delta s/2+A_0sr_*+O(S\log s).
\]
Here \(E\ge e't_*\) even if several exposures give identical words.
The error is at most \(S\delta s/4\) for large \(s\), independently of the size of the component.

The mesh, loop and propagation estimates involve only positions, labels and comparisons.
The bin data add \(O((L/s)\log(s+1))=o(L)\) to the logarithm of the number of patterns.
At each stage the active strings are projections of full assignments, so the root bound applies even at stages missing that root.
The union bound with the Markov multiplier of C2106 gives a common event for the fixed system bounds.
On a realized pattern every stage count is at least one, and the first already bounds the number of lists.
In their product, a component contributes its root cost \(z\) times, each block pays \(d_i\) exactly \(m_i\) times, and the power of \(n\) is nonpositive by C2106 (6).
Summing (4) using C2106 (7) gives \(-\delta H/4+A_0 r+o(L)\) in logarithms, sufficient for (3) with \(\alpha=\delta/8\) since \(H\ge L\).
The constants precede the choice of cutting parameters.

### All lengths on the same event

The retained systems and unpaid occurrences of C2106 give an exponent at most
\[
 H_0\big[-\alpha(1-\xi)+A_0(2D_0/U+\eta U)+\xi\log |T|\big]
\]
for the intervals going to inner pieces.
The term for ignored pieces uses \(b\le1\).
Choosing \(U\) large, then \(\eta\) small, then \(K\) from separation and \(I\) large gives the claimed loss \(\alpha H_0/2\).
Systems without exposures still test feasibility through the empty list.

The specified outer start is a cut.
In linear order, a noncrossing partition and the types cost at most exponentially many choices in the number of intervals.
Each retained system, including the correspondence to its outer intervals, costs a fixed power of \(L\), and each ignored interval has at most \(UL\) possible lengths.
There are at most \(H_0/L\) systems and \(40H_0/L\) intervals.
Once the remaining pair lengths are given, cumulative lengths recover every cut and the outer length, so there is no further factor depending on that length.
Thus the logarithmic overhead before summing pairs is \(O(H_0\log L/L)\), uniformly even for unbounded \(H_0\).

Each pair has cost bounded by \(C_1\rho^{-D-1}\) since inversion gives a square and
\(\sum_{h\ge1}e^{-2\rho h}(1+h)^D\le\int_0^\infty e^{-2\rho x}(2+x)^D\,dx\).
For example \(\kappa=\alpha/(400(D+1))\) charges at most \(\alpha H_0/10\) for the powers of \(\rho^{-1}\).
Absorbing the constants and counting costs leaves at most \(e^{-\alpha H_0/4}\) for large \(L\).
All summands are nonnegative, so the overcount and summation over \(H_0\ge L\) are valid without a prior convergence assumption.
Cyclic reduction leaves a nonempty trivial core, and the conjugator costs at most \(1+C_1 e^{(D+1)\kappa L}\), including the empty conjugator.
The geometric tail therefore gives (1), for example with \(c=\alpha/8\) for large \(L\).
Increasing the damping exponent decreases every summand.

### A common bound for finite Hankel rank

The compact matrix constraint implies \(\sum_{|w|=h}M_wM_w^*\le I_m\) by summing first over the suffix and then over the first letter.
The trace gives squared Hilbert–Schmidt mass at most \(m\) for each tuple over the full monoid sphere.
Entries of every product belong to the same polynomial space of dimension \(q\le(h+1)^{|T|m^2}\).
Evaluations separate these functions, so a maximal absolute evaluation determinant is positive.
Row replacement bounds every interpolation coefficient by one, with the same coefficients for all entries of a given product at a given tuple.
Consequently even at a different maximizing tuple for each word, the squared operator norm is at most \(q\) times the sum of the \(q\) squared Hilbert–Schmidt norms at the fixed nodes.
The reduced sphere contributes at most \(mq^2\), doubled at most by inversion.
For a reduced concatenation \(uv\), submultiplicativity of the matrix norm gives \(b_0(uv)\le b_0(u)b_0(v)\) and \(b_0((uv)^{-1})\le b_0(v^{-1})b_0(u^{-1})\), hence \(b(uv)\le b(u)b(v)\).
This yields one deterministic weight for (1).

Every residual \(v\mapsto f(uv)\) lies in \(\ell^2(T^*)\) by injectivity of prefixing.
Independent residuals remain independent on some finite set since the evaluations span the dual of their finite-dimensional span.
Thus the residual space has dimension at most \(m\).
The map \(g\mapsto(v\mapsto g(av))\) sends the residual at \(u\) to the one at \(ua\), giving the product in word order for row coordinates.
The nonempty monoid words split by first letter, so the sum of squared image norms is \(\|g\|^2-|g(\varnothing)|^2\).
This gives precisely \(\sum M_aM_a^*\le I\), also after zero padding.
Evaluation at the empty word is contractive, proving the pointwise domination by \(\|f\|_2 b(w)\).
The zero function is immediate.
No union over functions is needed, and the rank and norm hypotheses apply on the full monoid.

### Scope of the inputs

The [selected C2106 decision](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) and its [independent review](Yin_R_A2075_v1.md#finding) cover the unchanged graph and matching hypotheses, subdivision and stage construction, free pictures, cutting and noncrossing count.
I checked the uses of those arguments above and relied on that review for their unchanged primary-source inputs, including the matching estimates and picture lemmas.
I did not re-audit the papers.
The exponential decay hypothesis on the old exposed weight is replaced in both the root estimate and the outer summation.
[C2138](../../claims/Yin_C_A2138_v1.md#square-summable-word-coefficients) compares the bounded-fiber setting for operators on the quotient.
Neither its fiber hypothesis nor its inverse conclusion is used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2142_v1.md#statement) | Both damping bounds, the fixed weight hypotheses and the simultaneous quantifiers for each fixed rank bound on the full monoid. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2142_v1.md#argument) | Whole proof including (3)–(4), stage and picture estimates, unbounded lengths, determinant interpolation and the residual representation. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Graph law (1)–(2), matching example, bounded systems through (11), cutting and arrangement counts with the changed weight estimates checked here. |
| [Finding](#finding) | [C2138](../../claims/Yin_C_A2138_v1.md#square-summable-word-coefficients) | Comparison only with the bounded-fiber realization on the quotient. |
