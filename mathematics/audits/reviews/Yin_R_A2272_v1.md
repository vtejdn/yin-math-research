---
author: Yin
---

# Exact decay exponents and the dimension of the space of translates

## Finding

**PASS** at 2026-12-29T10:22 UTC for the whole statement and argument of the [initial decision of C2304 v1](../../claims/Yin_C_A2304_v1.md#decision-initial).
I reviewed the proposal for Yin as a separate agent with no role in its development.
I read the fixed proposal followed by the relevant statements and arguments of the six declared inputs.
I had no development discussions, author defenses or prior review findings.

The upper spectral cut for \(|Yp_t|\) lies in \(p_t\).
Each finite truncation of the upper cut meets a restriction satisfying the norm bound trivially, since vectors in the truncation belong to the operator domain.
Trace comparison and passage to the limit give the stated equivalence, including agreement with C2242 on bounded rows.
For \(E=\mathbf1_{(e^{\epsilon t},\infty)}(|V|)\), C513 gives integrability in the input matrix size and hence \(\epsilon t\,\mathrm t(E)\le\mathrm t(E\log^+|V|)\to0\).
On the good restriction for \(Y\), passing to the kernel of \(EY\) costs at most \(\mathrm t(E)\) by polar decomposition and leaves a bounded product with the required exponent loss.
Taking suprema permits arbitrarily small losses, also for the constants in sums and finite stacks.
Coordinate projections give the reverse stacking bound.
The multiplier conclusion is the inequality in (1), which allows strict increase.

At each fixed \(i\), iterating the C2074 Gram bounds from \(p_t\) gives \(\lambda(A_i)\ge 2^{-i}\), and \(S_i=(I+T_i)A_i\) inherits this bound.
The comparisons for \(R_i^*R_i\) and \((E_{H_i}S_i)^2\) in C2075 preserve the lower bounds on the rates.
For the reverse inequalities, C2236 with starting level zero and depth \(i+1\) supplies arbitrarily large \(s\) with a band of trace at least \(c/s\) inside \(p_s\).
On that band both \(\|A_i x\|\) and \(\|A_{i+1}x\|^2\) are at least \(e^{-\rho s/2^i}\) for unit vectors.
The coset inequality of C2075 applies to \(A_{i+1}\) with subgroup \(H_i\), giving the latter bound up to a positive constant for the quadratic forms of both \(S_i\) and \(E_{H_i}S_i\).
Every restriction losing \(o(1/s)\) meets the band, excluding each larger rate by choosing \(\rho\) sufficiently close to one.

A finite list of generators would bound all positive row exponents in the indicated submodule away from zero, hence also the exponents of the proposed matrices by stacking.
For a finite-dimensional translate span, the coordinate and generator relations suffice because \(sD s^{-1}=D\) permits reduction of every word by induction.
Independence of the basis in the quotient forces every reduced relation to have zero coefficients, even when the elements of \(H\) are dependent over \(D\).
For \(H_j\), descent and rational coefficients put all later \(R_i\) over the required ring since every such \(D\) contains \(\mathbb Q\).

For abelian \(K\), C513 gives inverses in the logarithmic ring for nonzero denominators.
Clearing a common left denominator therefore preserves the embedding of the C2302 row quotient after localization.
Its relation criterion gives \(\dim_F W=p\) and \(\operatorname{rank}(BQ)=t_0\).
The opposite projected columns in C2302 span the same \(d\)-dimensional space inside \(gW\cap hY\).
The coordinate equation gives \(W+gW=gW+hY\), proving the estimate for \(e\).
Equality \(d=p\) would make \(W\) invariant under both generators and hence under \(H_j\), contrary to (2).
The missing \(v^2\) component of C2242 gives \(QB^2Q=0\) since \(Q\le P\).
Thus \(BQ\) and \(B^*Q\) have orthogonal ranges, and the second rank is at least \(\operatorname{rank}(QBQ)\ge t_0-d\).

The cyclic division rings of C2302 act on the quotient because they lie in \(\mathscr L_G\), giving divisibility by four for \(U\) and by two for \(V\).
Consecutive \(g\)-translates add at most \(e\) dimensions each.
Equation (5) puts \(wY\) in \(U\), and \(w^2\in K\) gives \(Y+wY\subseteq V\).
Equality \(V=U\) would make \(U\) invariant under \(g,w\) and hence \(h=g^{-1}w\), again contradicting (2).

For \(p=2\) these bounds force \(e=1,q_0=4,Y=V=W=wW\).
Equation (5) then puts \(W\) and \(g^{-1}W=g^3W\) in \(gW+g^2W\) of dimension three, which excludes this case.
For \(p=3\), \(e=1\) forces \(q_0=4\) and \(2\le d+1\le t_0\le b_0\le2\), giving I.
With \(e=2\) the bounds force \(d=1,Y=W,q_0=8\).
The first four translates each of \(x\) and \(y\) span \(U\) since \(g^4\in K\), so these eight vectors are a basis.
Only the line \(Fgx\) is common to \(W\) and \(gW+g^2W\) in this basis.
The \(w\)-invariant intersection \(W\cap wW\) lies in that line and has even dimension, so it vanishes.
This gives \(b_0=6\) and \(k\ge2t_0-d=5\), leaving only I at width four since \(p<k\).

I found no missing direct input in the argument.
I accepted the six fixed results at the interfaces below and did not re-audit their external sources or full dependency chains.
The finding gives necessary conditions and covers neither existence of a string nor completion of the torsion-free Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2304 statement](../../claims/Yin_C_A2304_v1.md#statement) | All rate, module and dimension assertions, including the two cases for \(p=3\). |
| [Finding](#finding) | [C2304 argument](../../claims/Yin_C_A2304_v1.md#argument) | Whole proof from the spectral restrictions to the orbit basis and width bound. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram identities, positivity and fixed norm bounds. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Coset and square estimates, finite generation and descent. |
| [Finding](#finding) | [C2236](../../claims/Yin_C_A2236_v1.md#decision-reviewed-common-band) | Simultaneous lower bounds on the band through level \(i+1\) and subgroup entries of \(R_i\). |
| [Finding](#finding) | [C2242](../../claims/Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Bounded row condition, generators, orders and vanishing compressed square. |
| [Finding](#finding) | [C2302](../../claims/Yin_C_A2302_v1.md#decision-reviewed-common-kernel) | Minimal projection, localization, relations and ranks, and the cyclic division rings. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Matrix logarithmic ring and inverses for locally indicable subgroups. |
