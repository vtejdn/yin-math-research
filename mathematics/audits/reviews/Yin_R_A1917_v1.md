---
author: Yin
---

# Independent review of the inverse domains in the free compression to integral rank

## Finding

At 2026-12-26T12:00 UTC I found the full statement and argument of [C1950 v1](../../claims/Yin_C_A1950_v1.md#decision-initial) correct, including the second proof of (4) and the repeated projection example.
I reviewed the fixed text dated 2026-12-26T11:58 UTC as an isolated agent for Yin with no role in its development.
I formed my mathematical judgment from the statement, argument, [Task contract](../../tasks/Yin_T_A0003_v3.md#contract) and fixed mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no prior verdict on C1950 or development discussion.

### The two compressions of the resolvent

I checked that the construction of C1693 gives both properties used here.
Conjugation by \(W\) carries its free pair to \(\mathcal B\) and \(WM_m(\mathbb C)W^*\) with the same normalized trace.
The initial diagonal of the second factor in that construction becomes the last adjoint diagonal in \(W\).
Its letters freely generate over the other lists and \(K\) inside the embedded subgroup, even though their representatives use the same two ambient generators.
Restriction to that subgroup is legitimate since right cosets give copies of the same regular representation.

For \(E=0,F=q\) in C1694 the support trace and the corner trace are both \(\theta\), so \(t=u/\theta\) runs inside \((0,1)\).
With \(y=ux/(1-u)\) we have \(z+y=\theta/l\) and \(l(x+y)=1\).
In particular \(D_0=q/\theta-I\), and the ratio squared for convergence of the series in trace square norm is
\[
  \|R\|_2^2\|D_0\|_2^2
       <\frac{u}{1-u}\frac{1-\theta}{\theta}<1 .
\]
The inverse in the \(q\) corner extends by zero to \(V(J+zI)^{-1}V^*\).
In pairing each expanded term containing \(D_0\) against a test matrix in \(\mathcal B\), cyclic permutation absorbs any outer \(R\)'s into the test matrix.
The residual alternating word starts and ends with \(D_0\), so its pairing with both parts of the test matrix, scalar and centered, vanishes.
Pairings pass to the limit by Cauchy–Schwarz, leaving \(l(I+R)\) as claimed in (8).

For the resolvent on \(r\) coordinates the reserved letters leave exactly \(u_i C_{ij}u_j^{-1}\), and multiplying by \(V^*\) removes the terminal letter.
Free reduction kills the latter on restriction to \(K\) and leaves only \(\delta_{ij}\tau(C_{ii})\) in the former.
Trace square approximation suffices for arbitrary bounded entries.
Conjugating the constant matrices by a permutation of the first \(r\) coordinates preserves their joint moments with \(W^*HW\) by freeness and fixes the compressing projection.
Polynomial approximation at fixed \(z>0\) therefore gives equal diagonal traces for the resolvent.
Their sum is \(ml\) by (8), giving \(l/\theta\) on each diagonal.
These are precisely the diagonal and mixed terms of the first quadratic form in (1).
Differentiation at positive \(x\) uses bounded resolvents in operator norm and gives the second form with the factor \(z'(x)\).

### Limits, elimination and actual domains

The derivative in the argument is positive since \(u<\theta\), and tends to zero by the bound \(xt/(t+x)^2\le 1/4\) and \(1-u\ge 1-\theta>0\).
The formula for \(z\) gives limits zero and infinity.
For integral rank the last pivot index in C1695 is \(r-1\) and its support trace is one.
Together with the bounded inverse of the preceding block this proves injectivity of \(J\), including \(r=1\) with no preceding block.
Every shorter leading compression is bounded below.

Spectral monotone convergence tests the actual inverse domains.
The lower bound \(l\ge(1-\theta)/x\) excludes \(d\ne0\) even for the half power.
The remaining limit requires \(k\) orthogonal to the kernel and square integrable after applying \(H^{-1/2}\), exactly \(k\in\operatorname{ran}T^*\) by polar decomposition.
The right side of the second identity in (1) is at least \((\|d\|^2/\theta+\|k\|^2)/(1+x)^2\).
Dividing by \(z'(x)\) excludes every nonzero pair for the full inverse.
All these range tests persist in overgroups because the projection to the original coset commutes with the square operators and intertwines the rectangular ones.

Elimination gives \(h=HVv+Hf-T^*g+c\), hence the signs in the residual equation for \(Jv\) are correct.
The zero residual in both components of (2) gives exactly (3), with \(v=0\) sufficient.
The graph over the first \(m+a\) coordinates has bounded coordinate inverse and dimension \(m+a\), leaving loss \(m+r\).
The same elimination with a shorter compression uses only bounded inverses.

Write \(T=U H^{1/2}\).
On \(\overline{\operatorname{ran}T}\), \(U^*\) is isometric and \(T^*\) is injective.
Thus (2) with \(k=T^*Mf\) gives (4), since \(TVz=Mf\) implies \(Jz=Bf\) and zero is attainable.
On the support, the two limits for this \(k\) have norms \(\|U^*Mf\|\) and \(\|H^{-1/2}U^*Mf\|\), respectively.
The second is finite precisely when \(Mf\in\operatorname{ran}T\), proving (5) with the stated infinite value otherwise.
Block elimination leaves \(w^*Bf\) as the last right side.
Indeed \(w^*J=(0,s)\), and a solution for the last coordinate uniquely determines the earlier ones by the bounded inverse of \(A\).
In the affiliated algebra \(hs(D^{-1}-I)=hs(shs)^{-1}=s^{-1}\), which places \(hs\) to the left of \(D^{-1}\) as in C1698.
The inclusion \(\operatorname{ran}D\subseteq\operatorname{ran}s\) and vanishing of \(Bf\) on \(\ker M\) give both equalities in (6), also for \(s=J\) in size one.
The complement of this kernel has summed dimension \(\operatorname{rank}M\).

### Direct projection test and example

In \(U_i^*U_j\) the quadratic reduction removes matching letters from the junction.
Only a complete match contributes a scalar, with coefficient one.
Each other term contains \(b_0\) and compresses to zero by the same trace pairing as in (8), using bounded subgroup columns and then density.
This proves orthonormality for every starting unit vector \(\xi\) in the subgroup space.
The two reducing pairs give successive coefficient ratios \(\sqrt{(1-\theta)/\theta}\) and its negative reciprocal.
Since \(c_0=1\), Bessel's inequality excludes the resulting alternating even coefficients.
The closed range projections of \(TV\) and \(T\) are nested with the same summed trace \(r\), so the normal equation forces equality of the outputs.
Projecting the equation off the subgroup puts \(pVz\) in the intersection in (9), proving the direct argument.

For the example \(X/2\) is a projection of trace \(n\).
Taking \(u=f/2\) gives \(z=(I-X/2)f\), and any two solutions differ only in \(u\) by an element of \(\ker X\).
Hence \(T\) has nullity \(n\) and rank \(3n\), while \(M\) has rank \(2n\).
The losses are \(2n\) and \(7n\) respectively, even though the affiliated solution recovers the bounded first coordinate by the same equations.

### Inputs and scope

The selected decisions for C1693, C1694, C1695 and C1698 have independent coverage of the invoked steps in [R1653](Yin_R_A1653_v1.md#review-bindings), [R1654](Yin_R_A1654_v1.md#review-bindings), [R1655](Yin_R_A1655_v1.md#review-bindings) and [R1658](Yin_R_A1658_v1.md#review-bindings).
I found no missing substantive source input in the argument.
The block identities of C1698 apply here by the displayed operator algebra calculation for arbitrary \(K\), without extending its group ring or regular closure theorem to general von Neumann algebra coefficients.
C1703 supplies the comparison class, and C1705 concerns existence of a suitable realization in its group ring setting.
Failure of density for this pencil leaves complete deletion in A0003 undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1950 statement](../../claims/Yin_C_A1950_v1.md#statement) | All group, operator and trace hypotheses, both quadratic forms, ranges, pencil and scalar inverse domains, and dimension losses. |
| [Finding](#finding) | [C1950 argument](../../claims/Yin_C_A1950_v1.md#argument) | Whole proof including (7)–(9), the argument with two free projections, overgroups and the repeated projection example. |
| [Finding](#finding) | [C1693](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Normalized matrix freeness, reserved diagonal letters and embedding of their free subgroup. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Centered inverse series in the corner of trace equal to the support trace with zero eliminated block. |
| [Finding](#finding) | [C1695](../../claims/Yin_C_A1695_v1.md#decision-reviewed-logarithmic-pivots) | Last pivot support and all preceding bounded inverses at positive integral summed rank. |
| [Finding](#finding) | [C1698](../../claims/Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | Affiliated solution, Schur elimination, scalar denominator and order of its multipliers in the common correction. |
| [Finding](#finding) | [C1703](../../claims/Yin_C_A1703_v1.md#statement) | Comparison of the graph computed directly in (3) with the subgroup domain for an injective sum over two factors. |
| [Finding](#finding) | [C1705](../../claims/Yin_C_A1705_v1.md#statement) | Context for the density test and its existential quantifier over group ring realizations. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Scope comparison with complete deletion only. |
