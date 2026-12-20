---
author: Yin
---

# Recovering the part of a derivation outside all commutators

For a star derivation into the affiliated algebra, test singular tails on the self-adjoint unit ball of its domain.
The largest mass remaining at arbitrarily high thresholds is the trace of one central projection.
On its complement a single affiliated operator implements the derivation.
On that projection a sequence of inputs converging to zero in norm has derivatives whose absolute values escape to infinity in measure.
The represented algebra must generate the whole target von Neumann algebra.

## Statement

### A central projection from scalar tests

Let \(D\) be a unital star subalgebra norm dense in a unital \(C^*\)-algebra \(A\).
Suppose \(\pi:A\to M\) is a unital star homomorphism with \(\pi(D)''=M\), where \(M\) is a von Neumann algebra with a faithful normal tracial state \(\tau\).
Let \(\partial:D\to L^0(M)\) be complex linear with
\[
   \partial(xy)=\pi(x)\partial(y)+\partial(x)\pi(y),\qquad
   \partial(x^*)=\partial(x)^* .
\]
There is no continuity assumption.
Put
\[
  N_X(s)=\tau(1_{(s,\infty)}(|X|)),\qquad
  \beta(s)=\sup_{x=x^*\in D,\ \|x\|_A\le1}N_{\partial(x)}(s),
                \qquad \alpha=\lim_{s\to\infty}\beta(s).
\]
There is a largest central projection \(z\in M\) with
\[
       z\partial(x)=[\pi(x),T]\qquad(x\in D)
       \quad\text{for some }T\in z L^0(M),\ T^*=-T .               \tag{1}
\]
It is also the largest central projection on which \(\partial\) is continuous from norm to measure.
Then
\[
                              \alpha=\tau(I-z).                    \tag{2}
\]
In a factor the only alternatives are innerness and \(\beta(s)=1\) at **every** \(s>0\).

For every sequence \(s_j\to\infty\) and self-adjoint contractions \(x_j\in D\) with \(N_{\partial(x_j)}(s_j)\to\alpha\),
\[
             1_{(s_j,\infty)}(|\partial(x_j)|)\longrightarrow I-z
                                 \quad\text{in }L^2(M,\tau).         \tag{3}
\]
Such a sequence exists for any prescribed thresholds.
Taking \(y_j=x_j/\sqrt{s_j}\) for positive thresholds gives norm convergence to zero, \(\partial(y_j)\to0\) in measure on \(z\), and
\[
   \tau\big((I-z)1_{[0,R]}(|\partial(y_j)|)\big)\to0
                       \quad(0<R<\infty),\qquad
   (I+|\partial(y_j)|^2)^{-1}\longrightarrow z\quad\text{in }L^2.  \tag{4}
\]

### Changes in the tests

The answer in (2) is unchanged by allowing all contractions, including **all** square matrix sizes with the entrywise derivation, the matrix norm of the source and normalized matrix trace on the target.
It is also unchanged by replacing \(N_X(s)\) with
\[
                      Q_X(s)=\tau\left(\frac{|X|^2}{s^2 I+|X|^2}\right)
                                                                    \tag{5}
\]
in any of these versions.
The quotient denotes bounded functional calculus and requires no logarithmic moment.

## Argument

### Why a loss of mass gives a common compression

Each central cut \(e\) on which \(\partial\) is norm to measure continuous admits a single implementer in \(eL^0(M)\), by [C914 (5)](Yin_C_A0914_v1.md#a-norm-test-for-derivations) with the two representations both equal to \(e\pi\).
Use the normalized trace on a nonzero cut.
Taking the adjoint at \(x^*\) shows that the negative adjoint also implements, so the skew part suffices.
Conversely an implementer gives continuity and a uniform tail tending to zero there on the unit ball by the sum and product estimates.
Consequently
\[
                   \tau(e)\le1-\alpha                               \tag{6}
\]
for every such central projection.
It remains to find one with at least this trace.

Choose self-adjoint contractions \(x_j\) with \(T_j=\partial(x_j)\) satisfying
\[
     F_j=1_{(j,\infty)}(|T_j|),\qquad
     \tau(F_j)\longrightarrow\alpha,\qquad E_j=I-F_j.
\]
We use the tracial ultrapower \(M^\omega\) over a free ultrafilter on the positive integers with its tracial state \(\tau_\omega\), as in [C873](Yin_C_A0873_v1.md#from-finite-lists-to-the-group).
The constant inclusion is normal and extends to \(L^0(M)\) by spectral truncation.
Let \(E=[E_j]\) so that \(\tau_\omega(E)=1-\alpha\).
Write \(N^\omega\) for the corresponding tail.
We claim that for every self-adjoint contraction \(x\in D\) and every \(s>0\),
\[
        N^\omega_{E\partial(x)E}(6s)
               \le \beta(s/2)+\beta(s)-2\alpha .                   \tag{7}
\]
In particular these compressions are uniformly bounded in measure.
No sequence of unbounded \(T_j\) is being treated as an element of the bounded ultrapower.

### Separating the two spectral subspaces

Fix \(x,s\) in (7).
Write \(Y=\partial(x)\), \(Z=Y1_{[0,R]}(|Y|)\) for \(R>0\) and \(\kappa=N_Y(R)\).
The operators \(T_j,Y,Z\) are self-adjoint.
Use [the tail estimates of C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices), in particular the inequality for perturbations of rank at most \(\kappa\) at an unchanged threshold.
Since \((x_j+x)/2\) is a self-adjoint contraction,
\[
                     N_{T_j+Z}(s)\le\beta(s/2)+\kappa .             \tag{8}
\]

Write \(T_j+Z\) in blocks for \(E_j,F_j\).
On \(F_j\) the lower block \(D_j=F_j(T_j+Z)F_j\) has a bounded inverse in that corner of norm at most \((j-R)^{-1}\) for \(j>R\).
Indeed the inverse of the high block of \(T_j\) has norm at most \(1/j\), so use the Neumann series after factoring that block.
On a zero corner the terms involving it are omitted.
Both off-diagonal blocks come only from \(Z\).
Right multiplication by the lower triangular matrix with identity diagonal and lower entry \(-D_j^{-1} F_j Z E_j\), and left multiplication by its adjoint, give the block diagonal with entries
\[
    A_j=E_j(T_j+Z)E_j-E_j Z F_j D_j^{-1} F_j Z E_j,\qquad D_j .
\]
These are identities in the affiliated algebra.
For all sufficiently large \(j\) each triangular multiplier has norm at most two, \(j-R>4s\), and the last subtracted term has norm at most \(R^2/(j-R)<s\).
The trace of a spectral projection of a block is computed in the original trace, without renormalizing the corner.
It follows from (8) by cutting \(T_j+Z\) at \(s\) before multiplication that
\[
              \tau(F_j)+N_{A_j}(4s)
                       \le N_{T_j+Z}(s)\le\beta(s/2)+\kappa .
\]
Also \(N_{E_j T_j E_j}(s)\le\beta(s)-\tau(F_j)\), since \(F_j\) is its removed high spectral part.
Therefore
\[
                  N_{E_j Z E_j}(6s)
                    \le\beta(s/2)+\beta(s)-2\tau(F_j)+\kappa .
\]
For bounded \(Z\) this upper bound passes to \(E Z E\) with the limiting right side.
Approximate the strict threshold indicator from below by continuous functions on \([0,R]\) and take traces by bounded continuous functional calculus in the ultrapower.
The difference \(E(Y-Z)E\) has rank at most \(\kappa\) by the constant inclusion.
Letting \(R\to\infty\) proves (7).
Splitting a contraction into its real and imaginary parts now gives uniform boundedness in measure of \(E\partial(x)E\) for all contractions \(x\in D\).

### From the compression to a central cut

For arbitrary fixed \(a,b\in D\), the family
\[
                         E\pi(a)\partial(x)\pi(b)E
                        \qquad(x\in D,\ \|x\|_A\le1)
\]
is bounded in measure in the ultrapower.
Indeed expand \(\partial(axb)\).
Its compression is bounded in measure by scaling the preceding test, and the two other terms involve only fixed derivatives multiplied on the left and right by norm bounded families.

Let \(P\) be the join of the left supports of \(\pi(a) E\) for \(a\in D\).
Its range is invariant under \(\pi(D)\) and its adjoints, so \(P\) commutes with the constant copy of \(M\) by generation and normality.
It satisfies \(P\ge E\).
The entire family \(P\partial(x)P\) for contractions \(x\in D\) is bounded in measure.
To verify this first take a finite list \(a_i\), put \(W=[\pi(a_i)E]_i\) as a block row and \(P_0\) its range projection.
The entries of \(W^*\partial(x)W\) form finitely many families just controlled, taking \(a_i^*\) on the left.
They give boundedness in measure of this fixed-size matrix by addition of its corner entries.
If \(W^\dagger\) is the affiliated partial inverse from polar decomposition, \(W W^\dagger=P_0\).
Thus
\[
          P_0\partial(x)P_0=(W^\dagger)^*
                              (W^*\partial(x)W)W^\dagger
\]
is uniformly bounded in measure by multiplication by fixed affiliated matrices.
The \(P_0\) increase over finite lists to \(P\), with traces tending to its trace.
Replacing \(P\) by \(P_0\) costs at most \(2\tau_\omega(P-P_0)\) in rank, uniformly in \(x\).
This proves the claim.

Let \(h\) be the trace-preserving conditional expectation of \(P\) onto \(M\).
It is a central positive contraction by bimodularity.
Since \(P\) commutes with \(M\), it reduces every \(\partial(x)\) and commutes with every spectral projection of its absolute value.
Consequently
\[
          N^\omega_{P\partial(x)P}(s)
               =\tau\big(h\,1_{(s,\infty)}(|\partial(x)|)\big).
\]
Put \(z=1_{(0,1]}(h)\).
On \(1_{[d,1]}(h)\) with \(d>0\) the original tails are bounded by \(1/d\) times the displayed tails, and the trace of \(1_{(0,d)}(h)\) tends to zero as \(d\downarrow0\).
Thus the unit ball has bounded image in measure after cutting by \(z\).
By scaling this is norm to measure continuity, so (1) holds there.
Now
\[
          \tau(z)\ge\tau(h)=\tau_\omega(P)
                              \ge\tau_\omega(E)=1-\alpha .
\]
Together with (6) this proves (2).
For any other central cut of continuity its join with \(z\) is also such a cut, by using their respective implementers on the disjoint pieces.
The trace bound and faithfulness force inclusion in \(z\).

### Recovery and changes of tests

For any sequence in (3) the part of the high projection on \(z\) has trace tending to zero by the single implementer.
The part on \(I-z\) thus has trace tending to \(\tau(I-z)\).
Centrality now gives (3) by squaring the difference.
Approximate maximizers exist by the definition of the supremum and monotonicity of \(\beta\).
For \(s_j\) sufficiently large the same high space lies above \(R\) after scaling by \(1/\sqrt{s_j}\).
On \(z\) continuity gives convergence to zero in measure of the scaled derivatives.
These two statements prove (4) by bounded calculus, separating the spectral intervals at fixed positive thresholds.

For all matrix sizes on the inner cut, the amplified derivative is implemented by \(I_k\otimes T\).
A contraction on either side cannot increase a singular tail and the normalized matrix tail of \(I_k\otimes T\) equals that of \(T\).
Thus the same upper bound \(\tau(I-z)\) holds in the limit, and the scalar self-adjoint tests already supply the lower bound.
Finally for every \(C>1\) and either trace convention with total mass one,
\[
         \frac{C^2}{1+C^2} N_X(Cs)
                     \le Q_X(s)\le N_X(s/C)+C^{-2}.
\]
Taking the indicated suprema, sending \(s\to\infty\) and then \(C\to\infty\) proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-central-escape)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:24 |
| status | open |
| reason | Test whether all failures of innerness of a star derivation can be measured by the escaping singular mass on self-adjoint scalar contractions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A norm dense unital star algebra, any generating unital star representation, arbitrary affiliated star derivation, central cut, all near maximizers, normalized matrix tests and resolvent observations. |
| argument | [Argument](#argument) | Schur estimate for a fixed perturbation at the high spectral projection, bounded passage to the ultrapower, invariant span of the low compression, central descent and innerness by triangular splitting. |
| dependency | [C914 (5)](Yin_C_A0914_v1.md#a-norm-test-for-derivations) | Innerness on each norm to measure continuous central cut. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail inequalities for bounded and affiliated factors. |
| dependency | [C873](Yin_C_A0873_v1.md#from-finite-lists-to-the-group) | Constant inclusion and extension of the tracial ultrapower to affiliated constants. |
| dependency | [AP18, Section 5.4 and Proposition 5.4.1](../literature/pdf/AP18.pdf#page=81) | Finite tracial ultrapower with the limit trace on bounded sequences. |
| dependency | [AP18, Theorem 9.1.2](../literature/pdf/AP18.pdf#page=146) | Normal bimodular trace-preserving expectation onto the original algebra. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Spectral truncation and the affiliated algebra operations in measure. |

### Decision reviewed-central-escape

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:29 |
| status | proved |
| reason | The high corner accounts for its full trace under every fixed bounded perturbation. Maximizing that trace leaves uniform tails on the low corner, and its invariant span yields the whole central cut of innerness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A norm dense unital star algebra, any generating unital star representation, arbitrary affiliated star derivation, central cut, all near maximizers, normalized matrix tests and resolvent observations. |
| argument | [Argument](#argument) | Schur estimate for a fixed perturbation at the high spectral projection, bounded passage to the ultrapower, invariant span of the low compression, central descent and innerness by triangular splitting. |
| dependency | [C914 (5)](Yin_C_A0914_v1.md#a-norm-test-for-derivations) | Innerness on each norm to measure continuous central cut. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail inequalities for bounded and affiliated factors. |
| dependency | [C873](Yin_C_A0873_v1.md#from-finite-lists-to-the-group) | Constant inclusion and extension of the tracial ultrapower to affiliated constants. |
| dependency | [AP18, Section 5.4 and Proposition 5.4.1](../literature/pdf/AP18.pdf#page=81) | Finite tracial ultrapower with the limit trace on bounded sequences. |
| dependency | [AP18, Theorem 9.1.2](../literature/pdf/AP18.pdf#page=146) | Normal bimodular trace-preserving expectation onto the original algebra. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Spectral truncation and the affiliated algebra operations in measure. |
| review | [R872](../audits/reviews/Yin_R_A0872_v1.md#finding) | Independent full check of the Schur inequality, strict thresholds, order of limits, central descent, all near maximizers, and matrix and resolvent versions. The needed part of C914 was checked directly. |
