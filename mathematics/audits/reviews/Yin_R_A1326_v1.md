---
author: Yin
---
# Successive products for binary addresses on the circle

## Finding

At 2026-12-23T07:00 UTC an isolated reviewing agent for Yin checked the entire statement and argument selected by [C1370, initial decision](../../claims/Yin_C_A1370_v1.md#decision-initial), including the closing comparison.
The reviewer took no part in development and received the fixed claim, applicable rules and necessary input locators without development discussion or prior findings.
The proof establishes both constructions and the stated rates for every fixed integer \(p\ge1\).

### Events and operator domains

The binary blocks in [C1364, (8)](../../claims/Yin_C_A1364_v1.md#independent-finite-observations-of-one-phase) start with the first index of the chosen list.
Every finite initial string of blocks has probability \(\prod_j L_j^{-1}\), and folding each block pairs two cells at each grid point.
The distance to the nearest integer lies in \([X_j,X_j+1/L_j]\), which gives the two bounds on the chord by the sine inequalities.
Only the rounded variables enter the independence argument.
Rounding (6) costs at most a factor of two, the integral comparison gives \(\sum R_j\le2\kappa\), and \(R_j^{-1}=O(j^2)\) in both cases.
For the finite case use \(m\le j^2\).
The distinguished half-open interval contains exactly 16 grid points, giving probability \(R_i/32\).
Outside that coordinate the failure probabilities sum to at most \(2\sum R_j+1/16+2\sum L_j^{-1}<1/2\), including the rounding cost of the earlier thresholds.
Decreasing finite intersections preserve this estimate and independence from the distinguished coordinate.
The incompatible requirements at \(i\) give disjointness, so the trace of each rank-one field is the probability in (7).

All the scalar denominators are nonzero off a countable union of finite sets.
For fixed \(i\) and a finite product, (7) bounds every multiplier and its required inverse on \(E_i\), hence every intermediate vector from \(h_i\mathcal H\) lies in the next domain.
The common selector \((1-w)/(1-z)\) evaluates to zero or one almost everywhere with the stated substitutions.
The formulas for \(Q,P_a\) reproduce their outputs on a second application, and the row in (8) evaluates to one on the column.
The initial halving occurs since \(B_{\min J}<1\).
Fixing \(G,Q,P_{1/2}\) imposes \(w=0\) and \(y=v=0\), and the prescribed one kills \(f_1\).
This proves inexactness even for the infinite addresses.

### Errors on the original lines

By (7) the ratio \(2R_j/|s_j|\) is at least two at \(i\) and at most one half elsewhere.
This gives (9), so the error at the prescribed one is controlled by \(|d_i|^{-1}+|s_i|^p=O_p(R_i^p)\).
At each earlier occurrence of (8) the zero gate has residual bounded by \(((8i)^p+1)(|t_i|+|s_i|^p)\).
For \(j=i-1\) in the list, \(R_j<1/(32i)\) and the mesh \(R_j/1024\) is smaller than the width of \([1/(32i),1/(16i)]\).
Restricting to this interval retains positive probability by independence and gives \(|s_j|<1/i\).
The factor \(|1+d_i^{-1}|\ge1-(i+1)^{-8p}\) then gives the matching lower bound for \(e_i\) after division by \(\|y_i\|\le2\).

Pointwise the test in (2) acts on the squared singular values by \(\lambda\mapsto\lambda/(1+\lambda)\).
It is bounded by the orthogonal projection off the fixed space, so the two comparison vectors used in the proof bound the normalized trace by \(O_p(R_i^{2p})\).
The initial test is \(f_4 f_4^*/2\), and the first product loses \(s_i^p f_4\).
These give all three positive lower bounds of order \(R_i^p\) for \(e_i,c_i,\sqrt{u_i}\).

### Products and rates

Along the zero path each stage restores the second coordinate to \(B_jt_i\) before the next halvings.
At (8) the first coordinate loses exactly one for \(j=i\).
For \(j\ne i\) the entire output \(\xi_{ij}\) has essential supremum bounded by \(O_p((j+1)^{-6p})\|t_i\|_{E_i}\).
The third coordinate left by subtraction is removed by \(F\) with cost \(|d_jt_i|\).
For each multiplication the two first-one outputs have total norm at most \(3|y|+|ay|\).
In stage \(i\) each distance \(k\) from the peak contributes at most a constant times \(R_i^{p+k}\).
In each other stage the moduli between \(B_j|t_i|\) and \(|d_jt_i|\) are bounded by the larger endpoint.
Their total cost is \(O(\|t_i\|_{E_i}\sum_j q_j(j+1)^{-8p})\).
The halvings form one geometric progression across stages.
These estimates sum the individual essential suprema and bound the intermediate zero-path coordinates as well.

After any first one only constant strings of further bits can survive, with projections \(F\) and \(I-F\).
The prescribed output splits into \(f_1\) and \(s_i^p f_3\) at every later depth.
The all-zero word differs from \(y_i\) by \(O_p(R_i^p)\) before the prescribed step and has norm \(O_p(R_i^p)\) from that step onwards.
At the step itself the prescribed output differs from \(y_i\) by \(O_p(R_i^p)\).
This accounts for all words at every depth and gives (11) after normalization by \(\|y_i\|\ge1\).
For (5) each error term factors on the right through \(h_i\) with norm at most \(c_i\).
Input orthogonality bounds the total norm by \((\sum_i c_i^2)^{1/2}\), and the tail of \(\sum i^{-2p}\) from \(\lceil\sqrt m\rceil\) is \(O_p(m^{(1-2p)/2})\).
The depth is \(1+\sum_j(4q_j+2)-2\log_2 B_m\), and the harmonic sum over the finite list is asymptotic to \((\log m)/2\).
For the infinite list, \(-\log(iR_i)\ge y(i)-1+2\log y(i)-\log\kappa\) with \(y\) as in the proof.
The weighted logarithms eventually dominate a positive multiple of \(y'(i)/y(i)\), giving (3).

### Source checks and limits

The rounded observation argument was checked directly.
The introductory comparison agrees with [C1364's product identity](../../claims/Yin_C_A1364_v1.md#what-the-readings-do-not-implement).
The tests agree with [C1362, (5)](../../claims/Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix).
At (8) the quadratic form of their sum on \(f_1\) is at most \(|s_j|^{2p}\), ruling out [uniform separation](../../claims/Yin_C_A1362_v1.md#binary-tests-and-errors) on sets where this is arbitrarily small.
The first gate costs at least a constant times \((m(1+\log m))^{-p}\) in (1), excluding exponential accuracy in \(P\) for polynomially bounded \(m\) on these inputs.
[C1114, (6)](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) concerns a final spectral threshold.
The comparison uses only that distinction.
No further substantive source input was needed.
This review covers neither the underlying determinant construction nor completion of the determinant problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1370_v1.md#statement) | All quantifiers, templates, domains, readings and bounds (1)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1370_v1.md#argument) | Whole proof, including events, all prefixes and competing products, lower bounds and quantitative conclusions. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A1370_v1.md#scope-for-the-determinant-question) | Failure of separation, first-gate obstruction and limits of comparison. |
| [Finding](#finding) | [C1364](../../claims/Yin_C_A1364_v1.md#independent-finite-observations-of-one-phase) | Direct verification of block independence, grid law and chord bounds in (8). |
| [Finding](#finding) | [C1362](../../claims/Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix) | Comparison of residuals and bounded tests in (5). |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) | Comparison with the final singular-value scale in (6) only. |
