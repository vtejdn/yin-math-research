---
author: Yin
---

# Independent review of free columns and the principal block of a kernel projection

## Finding

At 2026-12-24T15:31 UTC I verified the full statement and argument of [C1699 v1 through its initial decision](../../claims/Yin_C_A1699_v1.md#decision-initial), dated 2026-12-24T15:29 UTC.
I reviewed the proposal in a separate agent context with no role in its development.
I read the fixed proposal and then its mathematical prerequisites at the invoked scope, without proposer discussions, defenses or prior findings on this submission.
The proof passes, including the converse for families with \(p<m\).

### Distribution and endpoints

The normalized row is a coisometry with the original kernel, so its initial projection has summed trace \(m\) and its complement has trace \(p\).
For each Borel set in \((0,1]\), the spectral projections of \(SS^*\) and \(S^*S\) match by the polar partial isometry.
The excess mass \(m-p\) of the former law lies at zero and moves to one under \(x\mapsto 1-x\).
Thus \(RR^*\) and \(D\) have equal spectral counts through every closed cutoff \(s^2<1\), including zero.
For \(0\le X\le Y\), projection onto the low space of \(X\) is injective on the low space of \(Y\) at the same cutoff, since a nonzero vector in the strictly higher space of \(X\) has strictly larger Rayleigh quotient.
Polar decomposition therefore compares their traces even at atoms.
Applied to the two bounds on \(R^*R\), this gives the factors \(\sqrt a,\sqrt b\) in (1) in the stated order and proves the nullity identity.
Invertible left multiplication leaves the entire kernel projection unchanged.

### The two gap implications

Conjugation by the chosen basis sends \(P\) to a constant projection and \(Q\) into the free conjugate algebra of C1693.
In normalized trace their masses are \(p/m\) and \(q=1-N_A(s)/m\), since \(A\) is square and the upper cutoff is strict.
The contraction bound gives \(KK^*\le 2I\).
For \(0<s\le1\), the lower estimate \(KK^*\ge s^2(P+Q)\) and the increasing bound in C1342 (6) at total mass at least \(1+\eta/m\) give (2).

Conversely put \(b_0=a-s^2>0\).
Compression to \(F=I-P\) gives \(FQF\ge b_0F\), so \(QF\) has initial support \(F\) and \(q\ge c=\tau_m(F)>0\).
In C1694 the eliminated projection is zero and the input is \(Q\), with rank \(q\), so the entire interval \(0<v<1\) is available even when \(q=c\).
The normalized corner estimate \(d_B(x)\ge b_0/(b_0+x)\) gives \(x_B(v)\ge b_0(1-v)/v\) by strict decrease.
Consequently \(S_Q(-cv)=S_B(-v)\le1/b_0\).
Multiplying by the positive denominator before passing to the limit gives
\[
        q-cv\ge b_0(1-cv)
        \quad\Longrightarrow\quad
        p-N_A(s)\ge p b_0 \qquad(v\uparrow1).
\]
This proves (3) and excludes the critical equality \(q=c\) without evaluating a transform at its endpoint.

For one operator, normality gives the strict positive cutoff margin from \(\nu(A)<p\).
For a family, a common lower bound reduced to \(0<a\le1\) gives \(s=\sqrt{a/2}\) and \(\eta=pa/2\) by (3), with the reverse implication supplied by (2).
The bounded right inverse \(K^*(KK^*)^{-1}\) exists under a positive lower bound, and surjectivity gives a bounded inverse on the orthogonal complement of the kernel.
The case \(p=m\) gives \(P=I\) even for \(A=0\), as required by the separate assertion.
The dyadic choice in C1693 gives at most \(mp\cdot m\) signed terms after scaling.
The right coset decomposition preserves spectral bounds and the identity vector trace under further group embeddings.

### Sources and limits

The three declared dependencies cover the substantive inputs.
I checked their indicated formulas and constructions at the uses below, including the corner normalization and the dyadic choice of unitary.
I found no missing source for a substantive step.
The comparison with C1697 supplies no premise.
This finding covers C1699 alone and makes no assessment of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1699_v1.md#statement) | Full distribution identity, (1)–(3), both gap criteria, boundary cases, integral coefficients and embeddings. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1699_v1.md#argument) | Entire proof including the spectral comparisons, strict cutoff, compression limit and uniform constants. |
| [Finding](#finding) | [C1342](../../claims/Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Inequality (6) for the two free projections under normalized trace. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Conjugated algebra freeness in (1), embedding in two free generators and dyadic signed words. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Equations (1) and (3) for compression of a projection without elimination, including the full open interval when the traces agree. |
