---
author: Yin
---

# Essential norms of sums of translates on small spectral spaces

An agent working on strategies for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md) found an obstruction to comparing scalar Gram matrices on a small spectral space with the norm of an average of conjugations away from finitely many directions.
I extend the argument to finite-dimensional subalgebras inside the corner.
For three terms the **full** overlap of the translated spectral spaces has at most a quadratic excess over the squared essential norm.
The norm of the entire map on the corner, even with complex weights, differs in square from the essential value by at most a linear error.

## Statement

### Conditional expectations in the corner

Use a diffuse finite von Neumann algebra \(M\) acting on a separable Hilbert space, with faithful normal finite trace \(\tau\).
Diffuse means there are no minimal nonzero projections.
This includes the group von Neumann algebra of every nontrivial countable torsion-free group, with its regular trace, and its matrix algebras with trace summed on the diagonal.
Use the trace Hilbert norms \(\|X\|_2^2=\mathrm t(X^*X)\), summing on any additional matrix indices.

Take \(p\ne0\) a projection in \(M\), a finite list \(T_i\) of bounded columns of the same size over \(M\), and set
\[
           \Phi(X)=\sum_i T_i X T_i^*,\qquad C_{ij}=pT_i^*T_j p .
\]
Use the domain \(L^2(pMp)\) and the target trace Hilbert space of the output matrices.
The essential norm \(\|\Phi\|_{\rm ess}\) is the infimum of the operator norms after subtraction of a compact linear operator between these spaces.
Take any finite-dimensional unital star subalgebra \(A\subseteq pMp\) with unit \(p\), and write \(E_A\) for the trace-preserving expectation.
Then
\[
 \begin{split}
 \|\Phi\|_{\rm ess}^2\|X\|_2^2
       &\ge\sum_{i,j}\|X^{1/2} E_A(C_{ij}) X^{1/2}\|_2^2
                              \qquad(0\le X\in A),\\
 \|\Phi(p)\|_2^2-\tau(p)\|\Phi\|_{\rm ess}^2
       &\le\sum_{i,j}\|C_{ij}-E_A(C_{ij})\|_2^2.                       \tag{1}
 \end{split}
\]
In particular with \(A=\mathbb C p\) the essential norm squared dominates \(\operatorname{Tr}(D^2)\), where \(D_{ij}=\tau(C_{ij})/\tau(p)\) and \(\operatorname{Tr}\) is the ordinary matrix trace.

### Three unitaries

Take \(U_0,U_1,U_2\in M\) unitary, \(a_i>0\) fixed, \(B=\sum_{i=0}^2 a_i U_i\), and suppose \(\|Bp\|\le\epsilon\) with \(0<\epsilon\le1\).
Complex phases of the original coefficients can be included in the unitaries.
Write \(\Phi_\lambda(X)=\sum_i\lambda_i U_i X U_i^*\), with arbitrary complex weights such that \(\sum_i|\lambda_i|\le1\).
Use the same corner domain.
For constants depending only on the \(a_i\),
\[
 \begin{split}
    0\le \|\Phi_\lambda\|^2-\|\Phi_\lambda\|_{\rm ess}^2
                      &\le C\epsilon ,\\
    \frac{\|\Phi_\lambda(p)\|_2^2}{\tau(p)}-\|\Phi_\lambda\|_{\rm ess}^2
                      &\le C\epsilon^2\qquad(\lambda_i\ge0).
                                                                    \tag{2}
 \end{split}
\]
For \(a_i=1,\ \lambda_i=1/3\), put \(H=\operatorname{Im}(p U_0^* U_1 p)\).
Then
\[
 \begin{split}
       \|\Phi_\lambda\|_{\rm ess}^2
               &=\tfrac12+\tfrac23\|H\|^2+O(\epsilon),\\
       \frac{\|\Phi_\lambda(p)\|_2^2}{\tau(p)}
               &=\tfrac12+\tfrac23\,\frac{\tau(H^2)}{\tau(p)}+O(\epsilon).
                                                                    \tag{3}
 \end{split}
\]
The estimates are uniform over the algebra and projection.
In particular the essential norm on the corner is at most the norm of the full map on the orthogonal complement of the constants, since removing the scalar input changes the corner map by finite rank.
In the regular representation, take \(p=\mathbf1_{(0,e^{-h}]}(|B|)\) when nonzero.
A proposed strict excess of the full overlap in (2) over that squared norm is at most \(C e^{-2h}\), even allowing the nonnegative weights to change at every height \(h\ge0\).
These estimates do not themselves bound the integral of the trace of \(p\).

## Argument

### Splitting while preserving observations

For the group example, a minimal projection \(e\) in the matrix algebra would have \(eMe=\mathbb C e\).
An orthogonal list in \(Me\) in the trace Hilbert norm, excluding zero, can be scaled to partial isometries of initial projection \(e\) with mutually orthogonal final projections.
It therefore has length at most \(\tau(I)/\tau(e)\).
But for a nonidentity group element \(g\) the vectors \(g^j e\) have constant positive norm and tend weakly to zero as \(j\to\infty\), by approximation by finite supports and the infinite order of \(g\).
This is impossible in a finite-dimensional space.

The commutant \(N=A'\cap pMp\) is diffuse.
Indeed in each matrix summand of \(A\) commuting with the matrix units identifies the corresponding part of \(N\) with the corner at its first diagonal unit, by summing the diagonal translates of that corner.
Each nonzero corner of \(M\) is diffuse.

For any projection \(f\in N\), a finite list of normal linear observations on \(N\), including the trace, can be halved simultaneously on a projection below \(f\).
Consider \(0\le Z\le f\) having half the values at \(f\).
The feasible set contains \(f/2\) and is weak operator compact since normal functionals are continuous on bounded sets in this topology.
Successively maximize the real and imaginary parts of a countable separating sequence of matrix coefficients on the preceding compact face.
The intersection is one point, extreme in the original set.
If this point had a nonzero spectral projection on \([\delta,1-\delta]\) for some \(0<\delta<1/2\), split that projection into more orthogonal nonzero pieces in \(N\) than the number of real constraints.
A nonzero real linear combination of the pieces would annihilate every constraint.
After scaling to norm at most \(\delta\) it gives perturbations in both directions inside the set, contradicting extremality.
Thus the point is a projection.

Halve repeatedly on the remainder of \(p\), prescribing \(\tau(q a)\) and \(\tau(q a C_{ij})\) for a basis of \(A\) and all pairs.
This gives orthogonal \(q_m\in N,\ m\ge1\), satisfying
\[
       \tau(q_m a)=2^{-m}\tau(a),\qquad
       \tau(q_m a C_{ij})=2^{-m}\tau(a C_{ij})\qquad(a\in A).
\]
Consequently the orthogonal projection of \(q_m C_{ij}q_m\) onto \(A q_m\) is \(E_A(C_{ij})q_m\), as is checked by pairing against \(a q_m\).
The same formula holds with \(C_{ij}\) replaced by \(X^{1/2}C_{ij}X^{1/2}\) and its expectation by \(X^{1/2}E_A(C_{ij})X^{1/2}\), by commutation and cyclicity of the trace.

For \(0\le Z\in pMp\), expanding the square gives
\[
                     \|\Phi(Z)\|_2^2
                      =\sum_{ij}\|Z^{1/2} C_{ij} Z^{1/2}\|_2^2.
\]
Use \(Z=Xq_m\) for \(X\ge0\) in \(A\).
Projection onto \(A q_m\) gives the first right side of (1) multiplied by \(2^{-m}\) as a lower bound.
When \(X\ne0\), the vectors \(2^{m/2}Xq_m/\|X\|_2\) are orthonormal, hence every compact operator takes them to a sequence tending to zero in norm.
This gives the first inequality.
Use \(X=p\) and orthogonality of the expectations to obtain the second.
The scalar specialization follows since \(D\) is Hermitian.

### Approximation by one selfadjoint operator

Now put \(V_i=U_i p\), \(C_{ij}=V_i^* V_j\).
The estimate on \(Bp\) gives
\[
          V_2=-(a_0 V_0+a_1 V_1)/a_2+O(\epsilon)
\]
in operator norm.
Using \(V_i^*V_i=p\), the square of this equality gives
\[
           \operatorname{Re} C_{01}
              =\frac{a_2^2-a_0^2-a_1^2}{2a_0a_1}p+O(\epsilon).
\]
Thus every \(C_{ij}\) is within \(C\epsilon\) in operator norm of a complex linear combination of \(p,H\), with bounded coefficients.
Take a finite spectral partition of \(H\) of mesh at most \(\epsilon\), generating an abelian algebra \(A\).
By contraction of \(E_A\) the matrices \(D_{ij}=E_A(C_{ij})\) satisfy
\[
                \|C_{ij}-D_{ij}\|\le C\epsilon,\qquad \|D_{ij}\|\le1 .
\]
For nonnegative \(\lambda_i\) use the second bound of (1) with \(T_i=\sqrt{\lambda_i}U_i\).
The sum of squared errors is \(O(\epsilon^2\tau(p))\), proving the full overlap assertion.

### Norm on the entire corner

For complex \(\lambda_i\), the positive operator \(\Phi_\lambda^*\Phi_\lambda\) on the input Hilbert space sends \(X\) to
\[
                    \sum_{i,j}\bar\lambda_i\lambda_j C_{ij} X C_{ji}.
\]
It differs in operator norm by \(O(\epsilon)\) from the operator \(L\) with the \(D_{ij}\) in place of the \(C_{ij}\), by the norm bounds on left and right multiplication.
Write \(e_b\) for the nonzero projections of the partition.
The operator \(L\) is scalar on each Hilbert space \(e_b L^2(M)e_c\).
Any nonzero such space is infinite dimensional.
It contains a nonzero bounded element by truncation, hence a nonzero partial isometry by polar decomposition, and splitting its initial projection in the diffuse algebra gives infinitely many orthogonal elements there.
The scalar of \(L\) on the block is real by selfadjointness.

On any nonzero block take an orthonormal sequence.
The values of \(\|\Phi_\lambda(X)\|_2^2\) on this sequence are at least the block scalar minus \(C\epsilon\).
After subtraction of a compact map the same lower estimate holds for the lower limit.
The largest block scalar plus \(C\epsilon\) is an upper bound on the ordinary squared norm, proving the first assertion of (2).

In the equal case, \(C_{01},C_{12},C_{20}\) are all \(-p/2+iH+O(\epsilon)\) by substitution, and the reverse terms are their adjoints.
Write \(h_b\) for the value of \(E_A H\) on \(e_b\).
The block scalar of \(L\) for equal probability weights is therefore
\[
                   \frac{3+6(1/4+h_b h_c)}9+O(\epsilon).
\]
It is bounded above by \(1/2+(2/3)\max_b |h_b|^2+O(\epsilon)\), attained up to that error on a diagonal block.
The maximum absolute value of the \(h_b\) is within \(\epsilon\) of \(\|H\|\) by the mesh.
This proves the first formula of (3).
Finally expand the squared norm at \(p\) using the positive input identity above and the same three compressions.
Each of their squared norms is \(\tau(p)/4+\tau(H^2)+O(\epsilon\tau(p))\).
This gives the last formula.

## Current assessment

[Selected decision](#decision-reviewed-essential-norm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:50 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite-dimensional corner estimates, the scalar Gram bound, ordinary and essential norms for three terms, both equal-weight formulas and the limitation of the comparison. |
| argument | [Argument](#argument) | Halving in the relative commutant with exact observations, orthogonal projections, approximation by the imaginary part and scalar actions on infinite-dimensional blocks. |

### Decision reviewed-essential-norm

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:55 |
| status | proved |
| reason | I accept the proof. Splitting in the relative commutant keeps all finite-dimensional observations in the lower bound. The ternary relation gives one abelian approximation and the full overlap excess is quadratic in the residual. The comparison alone cannot establish the required integrability. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite-dimensional corner estimates, the scalar Gram bound, ordinary and essential norms for three terms, both equal-weight formulas and the limitation of the comparison. |
| argument | [Argument](#argument) | Halving in the relative commutant with exact observations, orthogonal projections, approximation by the imaginary part and scalar actions on infinite-dimensional blocks. |
| support | [Akemann and Weaver, Theorem 3.1, pp. 282–283](../audits/literature/AW03/readme.md#yin) | Attribution for simultaneous halving with normal functionals, proved here at the needed scope. |
| review | [R2791](../audits/reviews/Yin_R_A2791_v1.md#finding) | Independent review of the full statement and argument. The classical attribution was checked separately. |

For the splitting step I matched [Akemann and Weaver, Theorem 3.1](../literature/pdf/AW03--journal.pdf#page=8) in the journal version.
Apply the theorem on \(fNf\) with the real and imaginary parts of the normal constraints on the selfadjoint part, prescribed at \(f/2\).
The positive unit ball with these constraints is nonempty and has a projection by the theorem.
The argument above proves this special case directly without using the additional continuous lifting assertion.
