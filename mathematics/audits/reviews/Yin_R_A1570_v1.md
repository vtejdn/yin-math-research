---
author: Yin
---
# Independent review of rank, logarithms and projection recovery for independent lamps

## Finding

At 2026-12-24T08:33 UTC I concluded that the full [proposal for C1610 v1](../../claims/Yin_C_A1610_v1.md#decision-initial) of 2026-12-24T08:27 UTC is mathematically valid.
I reviewed it for Yin in a separate agent context with no part in its development.
I received the fixed proposal and scope, checked the mathematical inputs at their uses and consulted standard references for attribution.
I had no development dialogue, author defense or previous verdict on this proposal.
This finding covers (1)–(4) and their stated consequences, without assessing Task completion.

### Kernel and rank

The subgroup copies preserve the spectral data on each right coset.
Commuting shifts past the projections in a word leaves either a nontrivial shift with trace zero or a product of commuting projections from independent site and index pairs.
Repetitions at a pair use the same Bernoulli variable.
This gives exactly the required moments and hence the expected kernel diagonal by bounded spectral limits, including deterministic projections.

After contracting the finite trees at each site, every external edge corresponds to a distinct edge of the free Cayley tree.
Deletion therefore separates the branches as claimed.
The active restriction preserves the kernel in both directions.
In the cut argument the absolute sum over edges is bounded by the maximum degree times the two vector norms, so regrouping by columns leaves only the cut term.
A kernel vector witnessing activity at the cut column annihilates the adjoint kernel coordinate at the row.
This gives dense range on the active rows.
The polar isometry of the restriction extended by zero is equivariant before any choice of signs.
Right translation exchanges the expected outgoing and incoming sums of squared entries, yielding (5) with summed traces.

The branch criterion requires actual square-summable solutions.
Restriction provides necessity, and a finite union of scaled solutions on disjoint branches suffices.
The two branches of each kind have identical typed trees and independent deletion variables.
At a row, two or more successes are necessary and sufficient.
For \(p<1\), putting \(d=1-pt^2\) gives \(u=p(1-t^2)/d\) and \(U=p(1-t^2)^2/d^2\).
I obtain
\[
 d^2(R-U-qL)=pqt(p+qt-2t^2+qt^3+pt^4)
             =pqt(1-t)^2[p(1+t+t^2)+t].
\]
At \(p=0\) this gives \(R=L\), while at \(p=1\) the two cases \(t<1\) and \(t=1\) give \(R=U=1\) and \(R=U=u^2\), respectively.
No uniqueness of a solution to the probability equations is needed.
Thus the upper bound \((1-s)L\) and the lower bound \(\max(0,1+\sum_i p_i-n)\) agree on the resulting nullity, with \(L=0\) forced if \(s>1\).
The true affiliated pivots \(1-a_i\) eliminate the first \(n\) variables, leaving the column with the stated order of factors.

### Logarithms and recovery

The partial shifts and their inverses agree with free translation whenever both endpoints lie in the ball.
The doubled radius separates its smaller ball, so the finite regular models eventually reproduce each word test in expectation.
Only the projections need this model.
The common Gram norm bound and the decreasing continuous upper approximations pass the integer product estimate to the limit, including zero eigenvalues.
The first moment \(4n+s\) divided by the positive mass \(m\ge n\) is at most five, and \(m\le n+1\) gives the claimed upper bound after halving.

The polar identifications in (6) turn both maps into bounded injective operators with dense range in the same \(Q\) corner.
Here the ordinary determinant sees no kernel atom.
Multiplicativity includes determinant zero, and multiplying the normalized logarithms by \(\tau Q\) restores the summed trace.
In (7) the regularized operator is bounded below by \(\epsilon E\) on \(E\).
The Schur complement subtracts a positive term, giving the asserted logarithmic inequality after integration.
Normal conditional expectation kills words with nontrivial net shift and traces out every other lamp, so support in \(1-P_i\) forces the diagonal expectation to be a scalar multiple of \(1-P_i\).
The column estimate has the correct inverse order, and the lower comparison has trace \(r_i/\sqrt5\) by the constant Fourier coefficient of \((3-2\cos t)^{-1}\).
Thus each nonzero lamp has a strictly positive weight at most one.
The bounded upper parts justify the decreasing limits even at \(-\infty\), and zero lamps contribute zero without defining a weight.
This gives both inequalities in (2) and the uniform bound at fixed \(n\).

For \(s\le1\), equality of traces under \(Q\le E\) gives \(Q=E\) and hence (3), including the asserted finiteness equivalence.
At \(s=1\) the projection onto the closure of the range of \(B\) equals the indicated diagonal projection by the same trace argument.
Every initial set of columns is injective, so consecutive Gram blocks are affiliated units and each scalar Schur complement is a unit by block elimination.
This uses only the displayed operators, adjoints, shifts and rational constants.
For \(n\) independent copies of a positive lamp of rank \(1/n\), the complement of each final lamp block gives its kernel projection.
Padding adds \(n-1\) zero columns and only zero singular values.
The two differences cost four terms per index.
Any torsion element projects trivially to the free group and then has trivial image in every torsion-free lamp factor.

### Sources and scope

The cited inputs suffice at their stated uses.
C1376 supplies the coordinate convention, C429 the exposed operator convention and integer estimate, and C1532 the comparison of supports and resolvents.
The free acting group here lies outside the amenable wreath actions in C429's restricted construction class.
The present proof uses no assertion for that class.
I checked the finite tracial adaptation of FK52 against the normalized corner and the statement of HP03 at its recorded scope.
The proof supplies the compression and singular limit directly.
I did not repeat the original paper audits.

For attribution, free group residual finiteness and separation of finite sets appear in [J. F. Manning, *Cubulating spaces and groups*, 3 March 2020, Lemma 2.2(2) and Theorem 2.8, pp. 11–12](https://pi.math.cornell.edu/~jfmanning/teaching/notes/cubulating20200303.pdf#page=11).
A related support and boundary formula is [J. Salez, *Spectral atoms of unimodular random trees*, arXiv:1609.09374v1, Theorem 2, (13), p. 5](https://arxiv.org/pdf/1609.09374v1#page=5).
It counts spectral mass for the whole adjacency operator of a unimodular random tree.
The one-sided column calculation in (5) and the subsequent probability comparison are proved here independently of that formula.
I checked these statements for context only and found no unresolved external premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1610_v1.md#statement) | All hypotheses, (1)–(4), uniformity, finiteness, integral and torsion-free assertions and the positive-copy example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1610_v1.md#argument) | Whole proof from the Bernoulli model through (5)–(7), including endpoints and actual scalar inversion. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Subgroup trace, spectral support and affiliated inclusion by the coset representation. |
| [Finding](#finding) | [FK52 U001](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity on a normalized finite corner, allowing determinant zero. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar inversion of consecutive Gram blocks by actual affiliated pivots. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Orbit coordinates, expected diagonal and right translations. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Operator access and the finite integral Gram estimate only. |
| [Finding](#finding) | [C1532](../../claims/Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Polar identifications and resolvent compression with the divergent case checked locally. |
| [Finding](#finding) | [HP03 U001](../literature/HP03/Yin_U001.md#hp03-u001) | Attribution of unital operator Jensen compression. |
