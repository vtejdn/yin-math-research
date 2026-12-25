---
author: Yin
---

# From return growth to the full logarithm on arbitrary groups

For an integral nonnegative walk with sublinear positive logarithms of its normalized powers, its diagonal minus the walk has nonnegative full logarithm unless a finite strongly connected component of the lift is singular.
The exception is exact.
For complex weights one can test the positive logarithms on the actual matrix and bound only the closed walks of an integral majorant.
Under an operator spectral radius bound, the omitted logarithm and projection results for directed walks extend to groups with torsion.

I obtained the tests on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They combine the [count of exits in C1886](Yin_C_A1886_v1.md#statement) with the [radial equality of C1865](Yin_C_A1865_v1.md#statement).
For torsion-free groups compare [C1884](Yin_C_A1884_v1.md#statement).

## Statement

Take the finite graph of [C1886](Yin_C_A1886_v1.md#statement) on \(k\) types over any discrete group \(\Gamma\), with positive integral diagonal \(D\) and nonnegative integral walk \(W\).
Replace each edge weight \(w_e\) by a complex \(z_e\) with \(|z_e|\le w_e\) to form \(Z\), keeping the same group labels.
Write
\[
        K=D^{-1}W,\qquad X=D^{-1}Z,\qquad T=D-Z .
\]
Use the summed regular trace \(\mathrm t\), the logarithm \(\ell\) including zero and the omitted logarithm \(\mathcal P\).
Suppose
\[
          \limsup_n \mathrm t(K^n)^{1/n}\le1,\qquad
          \lim_n n^{-1}\mathrm t\log^+|X^n|=0.                       \tag{1}
\]
When \(Z=W\), the second condition implies the first.

Take one \(C\) from each right translation orbit of critical finite components of the lift of \(W\), meaning that the internal matrix \(K_C\) has eigenvalue one.
Write \(d(C)\) for its stabilizer order, and \(T_C\) for the corresponding finite compression of \(T\).
Then
\[
             \ell(T)=L+\sum_C\frac{\log|\det T_C|}{d(C)},
                         \qquad 0\le L<\infty .                    \tag{2}
\]
In particular \(\ell(T)=-\infty\) exactly when one of the indicated finite matrices is singular.
If there is no such singularity, then \(T\) is injective, and \(\ell(T)\ge0\) for integral \(z_e\).
With no critical finite component this bound holds for all the complex weights satisfying (1).
The test concerns the full logarithm, so at a singularity it gives no conclusion by itself on the omitted integral.

Suppose now \(r(K)\le1\) for the regular operator spectral radius.
Then (1) holds and the following additional statements apply to maximal strongly connected components \(J\) of the finite type graph.

* If the lift over \(J\) has a critical finite component, all internal edges over \(J\) stay within finite translates of that component.
  The nullity of \(T[J]\) is the corresponding ordinary finite nullity divided by \(d(C)\).
  Both kernel projections are over \(\mathbb C\Gamma\), and \(\mathcal P(T[J])\ge0\) for integral \(z_e\).
* Every other \(T[J]\) is injective and has full logarithm at least zero, including for complex \(z_e\).
* When no directed path joins two distinct singular type components, \(T\) has nullity equal to the sum of these component nullities and
  \[
                 \mathcal P(T)\ge\sum_J\mathcal P(T[J]).              \tag{3}
  \]
  Both kernel projections have entries in the division closure of \(\mathbb C\Gamma\) in the affiliated algebra.

Here a type component is singular if \(T[J]\) has nonzero kernel, and the two kernel projections refer to the matrix and its adjoint.
For torsion-free groups the component nullities in (3) are integers.
Even on arbitrary groups (3) gives a nonnegative omitted logarithm for integral weights, in particular on every strongly connected type graph under the radius bound.

## Argument

### Passing to the boundary

By [C1865 (2)](Yin_C_A1865_v1.md#statement) for \(X\) with trace normalized by \(k\), the absolute traces \(|\mathrm t(X^n)|\) are bounded by \(k\).
This gives the first condition from the second if \(Z=W\).
That formula and [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) give
\[
          \ell(T)=\ell(D)
             -\lim_{u\uparrow1}\operatorname{Re}
                       \sum_{n\ge1}\frac{u^n\mathrm t(X^n)}{n}.       \tag{4}
\]
At each \(u\in(0,1)\) the series is absolutely convergent even with each term expanded into labelled walks, by absolute domination by \(K\) and (1).
Every contributing walk stays within one strongly connected component of the lift of \(W\).

Remove from the list of types those occupied by the orbits of the indicated \(C\).
As in [the component argument of C1886](Yin_C_A1886_v1.md#components-and-the-finite-case), those lists are disjoint, and the remaining types \(S\) carry exactly the other orbits.
Every lifted component stays strongly connected on its own sites, since a path leaving and returning would include only sites of that same component.
The series contributions on \(S\) converge absolutely at \(u=1\) by [C1886 (2)](Yin_C_A1886_v1.md#statement) and domination.
Thus
\[
          L=\ell(D[S])-\operatorname{Re}
                         \sum_{n\ge1}\frac{\mathrm t(X[S]^n)}{n}
\]
is finite and nonnegative.
Each critical finite orbit contributes \(d(C)^{-1}\log|\det(D_C-uZ_C)|\) to the right side before taking the limit in (4), including its share of the diagonal term.
Indeed \(uX_C\) has spectral radius below one by the finite walk argument of C1886 and domination, so the ordinary power trace expansion applies.
The factor \(1/d(C)\) uses the \(d(C)\) sites of each represented type.
Taking the limit proves (2), and nonzero ordinary integral determinants have modulus at least one.

### When the operator radius is bounded

The powers of \(X\) are absolutely dominated by those of \(K\).
Hence \(r(K)\le1\) gives both parts of (1) by the norm spectral radius formula.
The argument applies also to every type restriction.
If no critical finite component occurs over \(J\), the assertion on \(T[J]\) follows immediately.

Suppose a critical finite component \(C\) occurs over \(J\).
No edge internal to the type graph on \(J\) can leave \(C\) in the lift.
Otherwise fix a site \(x\) of \(C\) at which the diagonal walk sum internal to \(C\) diverges as \(u\uparrow1\), as in [C1886](Yin_C_A1886_v1.md#components-and-the-finite-case).
Take a fixed path inside \(C\) to the tail of an exiting edge, use that edge, and then follow a fixed path in the type graph back to the type of \(x\), using strong connectivity of \(J\).
The resulting walk ends at \(x h\) for some \(h\in\Gamma\), in the distinct translate \(C h\).
No return to \(C\) is possible after the exit.
Before this fixed walk allow any internal return at \(x\), then repeat by translation at \(x h,x h^2,\ldots\).
The first exit locates the fixed piece by its prescribed prefix length, and its prescribed total length locates the start of the next return.
Thus for each \(n\) the choices of \(n\) returns give distinct walks ending at \(x h^n\).
For \(u<1\) close enough to one, the internal return sum times the weight of the fixed walk exceeds one.
The entries of \((I-uK[J])^{-1}\) would then be unbounded by its norm convergent walk series, a contradiction.
This step uses a bound on the operator itself, since the endpoints can vary with \(n\).

The type set of \(C\) is therefore closed under internal edges of \(J\), hence equals \(J\).
All sites over \(J\) belong to translates of \(C\), with no edges between different translates inside \(J\).
The kernel projection and spectral calculations are now those of \(T_C\) with the trace divided by \(d(C)\).
The projections commute with right translations and have finite support in each column since each component is finite.
They therefore have group-ring entries.
For integral weights the product of the positive squared singular values on \(C\) is a positive integer by the characteristic polynomial of \(T_C^*T_C\).
This gives the omitted sign.

Finally use [the proof for incomparable singular components in C1884](Yin_C_A1884_v1.md#incomparable-singular-components).
It requires just finite full logarithms on the nonsingular components, finite omitted logarithms and group-ring kernel projections on the singular ones.
The preceding calculation supplies all three properties.
In particular the nonsingular blocks have affiliated inverses, and removing the middle block's two kernels does not change the rank of the full triangle.
This gives (3) and both projection statements.
For a torsion-free group the stabilizer of each finite component is trivial by freeness on sites.

## Current assessment

[Selected decision](#decision-reviewed-return-growth)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:26 |
| status | open |
| reason | The two growth conditions and the finite-component arguments await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite exceptions to the full logarithmic inequality under return and power growth, and the omitted logarithm on arbitrary groups under the radius condition. |
| argument | [Argument](#argument) | Radial trace series, decomposition by orbits in the lift, translated exits and compression at the singular components. |
| dependency | [C1886](Yin_C_A1886_v1.md#decision-initial) | Convergence and sign of the series off critical finite components, with trace weights on their orbits. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Trace bound and radial equality for sublinear positive logarithms of powers. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity with the positive diagonal. |
| dependency | [C1884](Yin_C_A1884_v1.md#decision-reviewed-critical-walks) | Kernel lifts and equal-rank compression on a triangle with incomparable singular components. |

### Decision reviewed-return-growth

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:29 |
| status | proved |
| reason | I accept the proof after R1850 confirmed the radial formula, the orbit weights and the separation of critical components under spectral radius control. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The finite exceptions to the full logarithmic inequality under return and power growth, and the omitted logarithm on arbitrary groups under the radius condition. |
| argument | [Argument](#argument) | Radial trace series, decomposition by orbits in the lift, translated exits and compression at the singular components. |
| dependency | [C1886](Yin_C_A1886_v1.md#decision-reviewed-logarithmic-returns) | Convergence and sign of the series off critical finite components, with trace weights on their orbits. |
| dependency | [C1865](Yin_C_A1865_v1.md#decision-reviewed-integrated-tail) | Trace bound and radial equality for sublinear positive logarithms of powers. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity with the positive diagonal. |
| dependency | [C1884](Yin_C_A1884_v1.md#decision-reviewed-critical-walks) | Kernel lifts and equal-rank compression on a triangle with incomparable singular components. |
| review | [R1850](../audits/reviews/Yin_R_A1850_v1.md#finding) | Independent inspection of both criteria, including the C1886 exit count and the C1884 compression in the required scopes. |
