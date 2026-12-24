---
author: Yin
---

# Independent review of the color path estimates for small singular values

## Finding

At 2026-12-24T18:25 UTC I found the full [C1735 statement](../../claims/Yin_C_A1735_v1.md#statement) proved by its [argument](../../claims/Yin_C_A1735_v1.md#argument), including the repetition variant and coset application.
I reviewed the submission through its [initial decision](../../claims/Yin_C_A1735_v1.md#decision-initial) in an isolated agent context with no role in its development.
I read the fixed proposal and then the cited comparison and its trace conventions, without proposer discussions, defenses or prior findings.

### Paths and weights

Two different nonbacktracking paths of lengths at most \(2L\) with the same ordered endpoints would produce a cycle of length at most \(4L\) in their union, including the case of a nonempty return.
Proper coloring makes continuation unique when available, so uniqueness at length \(2L-2\) applies to both final even levels, including when \(L=2\).
In (4) a weight \(w_i\ge1/2\) gives \((1-w_i)/w_i\le1\), covering equality and the single color case.
Zero \(q_i\) give a seminorm in (8), for which the triangle inequality still holds.
Otherwise the two root choices agree at the switching point and the return branch has sum greater than one near zero, ensuring a solution with every \(0<q_i<1\).
Then \(c\le1-q_i^2\) and \(w_b/h_b=q_b/c\) give both bounds in (4) by weighted Cauchy–Schwarz.

### Correlations and propagation

Every column has its \(i\)-edge, whereas a missing \(b\)-edge at the next row contributes zero.
For available extensions the adjoint product in (5) is \(U(p)^*U_i^*U_b\), so the coefficient stays \(a_b\) even for complex scalars and noncommuting unitaries.
In (6) the rank-one trace bound follows from the single possible nonzero singular value, and the finite trace bound uses unit trace on each diagonal identity.
Each word has at most \(n\) starts, and across all relevant lengths each ordered endpoint pair contributes at most once.
Writing \(B_u\) for column \(u\) of \(P^{1/2}\), the two columns \(B_vU(p)\) and \(B_u\) have squared \(L^2\)-norms equal to \(p_v,p_u\).
Thus the factor \(1/m_j\) absorbs the count for a word before summing the products \(p_up_v\) over distinct pairs in (7).

Each longer even word has a unique decomposition \(wib\), so summing (4) charges its squared correlation with precisely the weight \(h_b\).
The allowed \(i\) have total weight one at the root and \(h_{\mathrm{last}(w)}\) elsewhere.
Summing the errors in (8) costs at most \(\sqrt{2jn\,\mathrm t Z^*Z}\) by (6).
Since \(\sum_{j=k}^L F_j^2/m_j\le1\), this gives \(n\,\mathrm t Z^*Z\ge(1-A^{-1/2})^2/(2L)\) for \(A>1\), exceeding \(1/(24L)\) for \(A\ge2\).

### Spectral and coset conclusions

The rank-one test gives (1), hence invertibility of \(Q=Y^*Y\) in the faithful representation.
Testing with \(Q^{-1}/\mathrm t(Q^{-1})\) gives \(n\,\mathrm t Z^*Z=n/\mathrm t(Q^{-1})\).
For \(A\ge2\) the resulting quadratic bound ensures \(D(0)=0\) and puts \(r=\delta/(24s^2)\) within \([0,L]\) whenever \(\delta=D(s)>0\).
The normalized spectral test gives \(F_j\ge1-1/\sqrt{12}>1/2\) through \(\lfloor r\rfloor\), so \(r/4\le1/\delta\) by (6), including the root.
Thus \(\delta\le\sqrt{96}s\), and the negative logarithmic integral is at most \(1+\log 10\) by splitting at \(1/10\).
Scaling follows from \(|cY|=c|Y|\).
Left multiplication permutes the cosets and transports each full input block by \(x_v^{-1}g_i x_u\in H\), preserving the regular trace convention without any torsion condition.

### Sources and limits

The comparison uses [C1484](../../claims/Yin_C_A1484_v1.md#statement) with [C1483's conventions](../../claims/Yin_C_A1483_v1.md#graphs-and-traces).
Its cubic bases admit three colors by successively removing perfect matchings.
Indeed, in a positive regular bipartite graph, alternating search from an unmatched column of a maximum matching would reach only matched rows, giving more reached columns than their neighboring rows, contrary to counting incident edges.
Every color word without consecutive repeats is then available from every column.
For nonzero \(f\), C1484 (2) gives unbounded negative normalized logarithms even after dividing \(B\) by \(\sqrt3\), precluding a uniform linear bound.
This checks the comparison at its stated interface only.
The estimates themselves use elementary inequalities and spectral calculus, with no outstanding source issue identified.
This review covers neither the construction of those covers nor completion of a broader task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1735_v1.md#statement) | Both path criteria, all operator and tracial bounds with their constants, scaling and full coset sections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1735_v1.md#argument) | Entire proof from the scalar weights through the endpoint estimates, propagation, spectral tests and coset identification. |
| [Finding](#finding) | [C1484 statement](../../claims/Yin_C_A1484_v1.md#statement) | Large girth and divergent normalized logarithmic losses for nonzero profiles as a comparison only. |
| [Finding](#finding) | [C1483 graph and trace conventions](../../claims/Yin_C_A1483_v1.md#graphs-and-traces) | Label orientation, summed regular trace and logarithm convention in the comparison. |
