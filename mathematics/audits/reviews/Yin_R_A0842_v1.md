---
author: Yin
---

# Independent review of uniform positive-time control in the free unitary interpolation

## Finding

At 2026-12-20T06:55 UTC I completed the initial independent review for Yin of the [C885 v1 candidate registered at 2026-12-20T06:51 UTC](../../claims/Yin_C_A0885_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I formed my findings from the fixed statement and argument, mathematical inputs, applicable rules and Task scope before consulting the reviews of the supporting claims.
I received no prior review of this candidate, proposer discussion or author defense.

The entire statement follows, including the arbitrary initial unitary tuple, the rectangular word extension, both bounds in (2) and the coefficient in (3).
I take \(t_0\) to be a finite positive time, with the upper limit \(T\) allowed to be infinite as in [S35](../../strategies/Yin_S_A0035.md#next-discriminating-step-and-decision-conditions).
This settles its test on the signed integral away from zero and quantifies the kernel subtraction of [A0009 (A4)](../../tasks/Yin_T_A0009_v1.md#contract) on this family.
The short-time problem for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) remains open in this argument.
This review makes no Task completion judgment.

### The two commutators

For the bilateral shift \(M_z\), the two products \(M_zV\) and \(VM_z\) project onto the modes \(l\le0\) and \(l<0\), respectively.
The difference has the required positive sign.
Multiplication by \(p\) is well defined on the weighted equivalence classes since \(\int |pf|^2\,dm\le D\int |f|^2p\,dm\).
Restriction has the same norm bound \(\sqrt D\) in the reverse direction, including when \(p\) vanishes on a set of positive Haar measure.
Intertwining on both sides sends the middle projection to \(f\mapsto (\int fp\,dm)1\), the vacuum projection because \(p\,dm\) is a probability.

The reduced-word inner product follows by contracting the adjacent letters in the reversed first word and the second word.
The centered remainder has zero trace by freeness, and an unmatched nonempty word has zero trace as well.
Hence separating the terminal factor \(i\), allowing its vacuum, is an isometry onto a dense span and gives the asserted tensor decomposition.
For a different left factor even cancellation of a one-letter prefix just returns the empty prefix with the terminal vector unchanged.
For left multiplication by \(u_i\), any nonempty prefix starting in \(i\) has at least two letters because its last factor differs from \(i\).
Thus the nonempty prefixes form a reducing summand on which the left action commutes with the terminal operator.
On the empty prefix the commutator is exactly the single-factor vacuum projection, giving the full vacuum projection on the total space.

In particular every \(v_j\) commutes with \(D_i^0\).
The right multiplier lies on the right of \(D_i^0\), so commuting the left action through the product yields \(\delta_{ij}P_\Omega v_i\rho(v_i^*)\).
On bounded vectors this equals \(\delta_{ij}P_\Omega\) since \(\tau(v_i a v_i^*)=\tau(a)\), and density suffices.
Right multiplication is unitary.
The projection onto \(L^2(W^*(x))\) commutes with the left \(x_j\) and fixes \(\Omega\), so compression preserves the identities and cannot increase the norm.
No freeness among the initial marks is needed.

### Affine and word matrices

I checked [C884](../../claims/Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate) at (1)–(3), including its argument and the coverage in [R841](Yin_R_A0841_v1.md#finding).
In the scalar specialization of [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank), testing a trace-class cycle against a dual between two commutant operators recovers every matrix element by density, as checked in [R840](Yin_R_A0840_v1.md#finding).
This gives a common nullity depending only on the coefficient row.
The gap minimum in C884 likewise uses only this row and dimensions.
With \(R=1+d\) and \(B=\max(1,\sum_{i=0}^d\|A_i\|)\), its \(b^{-1}\) is a fixed multiple of \(D\).
The exponent \(2^{1-n}\) uses the input dimension, since the partial trace gap occurs by the \(n\)-th eigenvalue.
The integral of the capped power tail against \(ds/s\) below one costs \(O_A(1+\log D)\), and the regularization excess costs \(O_A(D\epsilon^{2^{1-n}})\).
Taking all initial marks equal to the identity and the new variables Haar supplies the comparison tuple.
For a zero list the entire mass is at zero and the omitted logarithm and excess vanish.

For a word matrix \(Y\), order the added inputs by increasing suffix length as in [C408](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) and [R350](Yin_R_A0350_v1.md#simultaneous-ranks).
The inverse-letter equation puts \(x_i\) on the diagonal, with only the shorter suffix on its right.
Factoring out the diagonal leaves identity plus a strictly triangular matrix, whose inverse is a finite sum of powers.
Thus the Schur elimination gives \(L=U(Y\oplus I)V\) for the enlarged affine pencil \(L\), with both units and their inverses bounded in terms of the fixed template.
In particular \(L\) and \(Z=Y\oplus I\) have equal nullity and equal rank by polar decomposition.

Write \(N_F(s)=\mathrm t(1_{(s,\infty)}(|F|))\).
The [C875 split](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) checked in [R832](Yin_R_A0832_v1.md#finding) gives \(N_L(Cs)\le N_Z(s)\) for \(C\ge\|U\|\|V\|\) by truncating \(Z\) at \(s\).
The error has range dimension at most \(N_Z(s)\), which also bounds the dimension of its initial support for rectangular matrices.
Subtracting from the common rank gives exactly the desired upper bound on the mass of \(Z\) in \((0,s]\), including atoms at the threshold.
Dropping the identity summand can only reduce that mass.
The enlarged input dimension gives a positive exponent and the same capped integration gives logarithmic dependence on \(D\).
The finite coefficient sum bounds the norm of \(Y\) directly.

### Time, signs and integrability

In [C637](../../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) each variable at a later time is the left increment times its earlier value, with initial marks \(\lambda_G(g_i)\).
At fixed time the individual Brownian algebras and the initial algebra remain free.
Restricting to the subalgebra they generate at that time preserves the traces used in (6) and (7).
For the angular path the principal angle of each Haar generator is uniform on \((-\pi,\pi]\).
Scaling by \(0<h\le1\) gives density \(1/h\) on the arc, with endpoints of measure zero.
The [C635](../../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) group automorphism fixing \(G\) and sending each free letter to \(x_i g_i\) has inverse given by \(x_i g_i^{-1}\).
This verifies the Haar identification at \(h=1\) and in C637 (8), consistently with [R584](Yin_R_A0584_v1.md#finding) and [R587](Yin_R_A0587_v1.md#finding).

The mixed centered-increment covariance in the doubled resolvent gives \(-(\mathrm i\epsilon)^2/2=+\epsilon^2/2\) in the fourth term.
In C884 the corresponding factors are \(W=D_{*,\epsilon}\) and \(V=D_\epsilon\), in that order.
The trace without the prefactor is the squared Hilbert–Schmidt norm of \(W^{1/2}J_n A_iJ_n^*V^{1/2}\).
Its rank is at most \(\operatorname{rank}A_i\), and its norm is at most \(2D_t/\epsilon\) by expanding the commutator.
This gives precisely (3) after summation.

For fixed \(\epsilon>0\), C637 (5)–(8) and the fundamental theorem of calculus give the integral as the final value minus the initial value, including the improper limit.
Put \(F_\epsilon(t)=\Psi_\epsilon(t)-\beta\log\epsilon\).
At both endpoints the same \(\beta\) applies, including the Haar endpoint.
For \(t\ge t_0\), \(F_\epsilon(t)\) lies between \(P(B(t))\ge-C_A(1+\log D_{t_0})\) and \((n-\beta)\log\sqrt{B^2+1}\) when \(0<\epsilon\le1\).
This gives the first line of (2).
The expression inside the absolute value in the second line is
\[
  \big(F_\epsilon(T)-P(B(T))\big)
       -\big(F_\epsilon(t_0)-P(B(t_0))\big).
\]
Each bracket is nonnegative and bounded by \(C_A(1+t_0^{-1/2})\epsilon^{2^{1-n}}\), also at infinity with Haar density one.
The angular estimate uses \(1/h\) in place of \(D_t\).
These estimates require no interchange of an improper integral with the limit in \(\epsilon\).

At matched nullity the uniformly bounded signed tail leaves the supremum test of C637 (11) unchanged when cut at \(t_0\).
For initial nullity \(\nu_G>\beta\), the integral starting at zero contains \((\beta-\nu_G)\log\epsilon\), positive for \(0<\epsilon<1\).
Neither this term nor the remaining group logarithm is controlled by (2).
The separate fourth-term majorant is of order \(1/t\) near zero and constant at large time, so it supplies no absolute integrability assertion on either end.

### Source coverage

I checked [Voi99, Proposition 1.6, printed p. 107](../../literature/pdf/Voi99.pdf#page=7) against [the source unit](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion).
The law has first moment \(e^{-t/2}\) as in C637, and the parameter \(1/2\) in the first density estimate gives \(\max(2,2\sqrt2\,t^{-1/2})\) relative to Haar probability.
I retain the source unit's accepted process construction and increment estimates without a new proof audit of its external references.
The [MSY23 sign convention](../literature/MSY23/Yin_U005.md#msy23-u005) agrees with the generator-first commutator here.
I found no missing source input at the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0885_v1.md#statement) | Both tracial spaces, arbitrary marks, affine and Laurent matrices, (1)–(3), Brownian and angular paths. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0885_v1.md#argument) | Whole proof, including terminal extension, right multiplication, elimination, singular comparison, endpoint subtraction and the use of (11). |
| [Finding](#finding) | [C884](../../claims/Yin_C_A0884_v1.md#statement) | Nullity, exponent, dependence on the dual norm, remainder and two-inverse estimate. |
| [Finding](#finding) | [C637](../../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift) | Left path, differentiability, fourth term, Haar limit and matched-nullity criterion. |
| [Finding](#finding) | [C635](../../claims/Yin_C_A0635_v1.md#left-multiplicative-free-unitary-liberation-and-the-regularized-determinant-deficit) | Angular functional calculus and Haar endpoint. |
| [Finding](#finding) | [Voi99](../literature/Voi99/Yin_U002.md#unitary-free-brownian-motion) | Proposition 1.6 and time normalization. |
| [Finding](#finding) | [C875](../../claims/Yin_C_A0875_v1.md#truncation-and-weights) | Norm and rank splitting for scaled upper tails. |
| [Finding](#finding) | [C408](../../claims/Yin_C_A0408_v1.md#all-matrices-and-the-two-closures) | Suffix equations for positive and inverse letters. |
