---
author: Yin
---

# Direct comparison of the C_F0124 and C_F0126 affine determinant objectives

Date of the original comparison: 2026-10-10.
Continuation: 2026-12-06.
Authoring agent: root.
This draft records the attempts through 6 December 2026.
The [later common parent](../claims/Yin_C_E0008_v1.md#a-single-action) resolves the question in [F0018](../tasks/Yin_T_F0018_v2.md#decision-reviewed-common-parent).
Sections 1–7 use the retained 2026-10-10 deduction, not an adopted Claim or a new independent proof of the full C_F0124 determinant theorem.
Sections 9–10 received a fresh-agent local proof check against the Dyson and certificate inputs, without using either earlier optimization equality.
That first-round check covered only (P5)–(P14) and left the common elimination unresolved.
The additional round under [Task F0018](../tasks/Yin_T_F0018_v1.md#contract) is retained in Sections 14–18; its fixed mathematical extractions own their actual assessments and review scope.

## Question and scope

The original user question asked how far C_F0126 implies the Speicher-type formula in C_F0124, and whether the formulas have a direct mathematical connection.
This material develops that comparison without reopening the completed Task or altering fixed Claims or source provenance.

Start in the selfadjoint coefficient setting of [C_F0124](../claims/Yin_C_F0124_v1.md).
Reuse the normalized positive-certificate bijection in [C_F0164](../claims/Yin_C_F0164_v1.md#argument), whose complete retained argument has the actual [internal self-review](../audits/reviews/Yin_R_F0175_v1.md#positive-cone-finding).
Compare its resulting objective with [C_F0126](../claims/Yin_C_F0126_v1.md).
Arbitrary complex coefficients can subsequently be treated by selfadjoint hermitization; no unsupported identification of the original-size complex trial domains is intended.

The established starting link is the bijection R > 0 to b > 0 defined by b R b = I + eta(R).
It identifies the determinant factors exactly.
The remaining question is the relation between the two different inverse quadratic forms in the deterministic mean.
A valid general implication must account for both infimum inequalities, not just a common determinant value or a formal substitution.

## 1. Exact common coordinates in the selfadjoint setting

Let all coefficients of
\[
 S=a+\sum_j a_j\otimes s_j
\]
be selfadjoint matrices in size \(m\), and let \(\eta(X)=\sum_j a_jXa_j\).
Finite traces in this material are unnormalized.
Put
\[
 \mathcal B_\eta=\{b>0:\mathcal C_b-\eta\succ0
       \text{ on Hilbert--Schmidt space}\},\qquad
 \mathcal C_b(X)=bXb.
\]
For every \(R>0\), define
\[
 H_R=I+\eta(R),\qquad
 b_R=R^{-1/2}\bigl(R^{1/2}H_RR^{1/2}\bigr)^{1/2}R^{-1/2}.
 \tag{1}
\]
Then
\[
 b_RRb_R-\eta(R)=I.                                      \tag{2}
\]
The map \(R\mapsto b_R\) is a bijection onto \(\mathcal B_\eta\), with inverse
\[
 R_b=(\mathcal C_b-\eta)^{-1}(I)>0.                       \tag{3}
\]
This is the existing L_F0031 construction, rather than a new parameterization claim.
Here is its finite-matrix justification.
For any positive \(b\), let
\[
 \Psi=\mathcal C_{b^{-1/2}}\eta\mathcal C_{b^{-1/2}}.
\]
It is completely positive and Hilbert--Schmidt selfadjoint.
Strict feasibility gives \(I-\Psi\succ0\), and hence \(\|\Psi\|_{2\to2}<1\): for a completely positive selfadjoint map, the largest eigenvalue dominates the absolute value of its negative eigenvalues.
In the present selfadjoint Kraus representation this follows by applying \( |\langle x,\Psi(x)\rangle|\le\langle |x|,\Psi(|x|)\rangle\) to Hermitian eigenvectors.
Thus the Neumann series for \((I-\Psi)^{-1}\) is completely positive and its identity term makes (3) strictly positive.

Conversely, a certificate \(bRb-\eta(R)=I\) gives, with \(P=b^{1/2}Rb^{1/2}>0\),
\[
 P-\Psi(P)=b^{-1}>0.
\]
Conjugating \(\Psi\) by \(\mathcal C_{P^{1/2}}\) produces a strictly subunital completely positive map, whose operator norm and spectral radius are less than one.
Similarity preserves spectral radius, and selfadjointness of \(\Psi\) gives strict Hilbert--Schmidt feasibility.
Uniqueness of the positive square root in (1) proves both compositions.
This argument uses no determinant equality from C_F0124.

Taking determinants in (2) yields
\[
 2\log\det b_R=\log\det H_R-\log\det R.                  \tag{4}
\]
Consequently the determinant/capacity factors coincide exactly, before taking any infimum.

## Fixed comparison of the quadratic corrections

The complete [energy-order argument](../claims/Yin_C_F0182_v1.md#quadratic-energy-order) and its [strict example and coincidence cases](../claims/Yin_C_F0182_v1.md#strict-example-and-coincidence-cases) are retained at their fixed mathematical home with the original author self-check scope.
Use q_HS, q_gen, Phi_HS and Phi_gen as defined there; the following remaining implication question uses the same functions.

## 5. Exactly which implication follows from C_F0126

By bijectivity and the [fixed energy order (6)](../claims/Yin_C_F0182_v1.md#quadratic-energy-order), C_F0126 alone, together with the finite lemmas proved here, gives
\[
 \inf_{b\in\mathcal B_\eta}\Phi_{\rm HS}(b)
 =\inf_{R>0}\Phi_{\rm HS}(b_R)
 \le\inf_{R>0}\Phi_{\rm gen}(R)
 =\log\Delta(S).                                        \tag{10}
\]
If \(\Delta(S)=0\), (10) forces the left infimum to be \(-\infty\), so the full C_F0124 equality follows in that case as well.

For general nonzero determinant and noncommuting data, the missing direction in this route is
\[
 \Phi_{\rm HS}(b)\ge\log\Delta(S)
       \quad\text{for every }b\in\mathcal B_\eta.          \tag{11}
\]
This is precisely C_F0124's universal comparison.
In normalized coordinates it is
\[
 \log\Delta(c+T_\Psi)
 \le-\frac12+\frac1{2m}
       \operatorname{Tr}\bigl(c(I+\Psi)^{-1}(c)\bigr),
 \qquad \|\Psi\|_{2\to2}<1,\quad c=c^*.
\]
The existing C_F0124 proof establishes it by a separate global argument.
Reusing that lemma together with (10) proves the entire formula without reusing C_F0124's physical approximating-sequence step.
It is not a proof solely by changing variables in C_F0126.
The comparison (6) has the wrong direction to prove (11), so it cannot silently substitute for that lemma.

This is a precise boundary for the derivation supplied here, not a theorem that C_F0126 cannot imply C_F0124 through some additional argument.
Once both existing determinant theorems are admitted, the two objectives in (5) have the same infimum, although the first is pointwise no larger.

## 6. Complex coefficients and relation to the earlier two-scale comparison

For arbitrary complex coefficients, apply this discussion to the selfadjoint hermitization
\[
 \mathscr H_S=\begin{pmatrix}0&S\\S^*&0\end{pmatrix},
 \qquad \Delta_{2m}(\mathscr H_S)=\Delta_m(S).
\]
This gives the same finite comparison and one-sided derivation for the size-\(2m\) strict-domain formula stated in C_F0124.
It does not identify the original size-\(m\) variable of C_F0126 with every variable of a two-positive-scale complex representation.
In particular, the formal pair \((I+\eta(R),R^{-1})\) from the earlier comparison need not satisfy its strict Hilbert--Schmidt norm condition.
The positive balanced matrix (1) is a different construction.

## 7. Remaining scope of the 2026-10-10 comparison

The preceding comparison does not supply a general direct proof of (11) from C_F0126.
It makes no geodesic convexity assertion, original-size complex-domain equivalence, or new literature-priority conclusion.

## 8. A parent-action attempt, 2026-12-06

The additional target is one parent functional from which both objectives follow by rigorous variable elimination, rather than agreement of stationary equations or reuse of their already known infimum values.
This is a bounded continuation of the user-directed comparison, not a reopening of the completed Task.
The construction below has two exact reductions and a remaining gap between their extremum structures.
It is working mathematics, developed by the main agent with bounded algebraic assistance, and is not an independently reviewed Claim or a manuscript revision.

In this continuation, use the manuscript's names: \(b>0\) is the unrestricted trial, and \(c\in\mathcal B_\eta\) is the strict Hilbert--Schmidt trial.
Write \(a=a_0\), and first allow arbitrary complex coefficients, with
\[
 \eta(X)=\sum_j a_jXa_j^*,\qquad
 \rho(X)=\sum_j a_jXa_j,\qquad H_b=I+\eta(b).
\]
For \(t\ge0\), \(A,b>0\), and arbitrary complex \(Z\), define
\[
\begin{aligned}
 \mathfrak S_t(A,b,Z)={}&-\log\det A-\log\det b
       +\operatorname{Tr}(H_bA)+t\operatorname{Tr}b-2m\\
 &+2\operatorname{Re}\operatorname{Tr}(a^*Z)
       -\operatorname{Tr}(Z^*H_bZb^{-1})
       -\operatorname{Re}\operatorname{Tr}(Z^*\rho(Z^*)).
 \tag{P1}
\end{aligned}
\]
This reuses the [signed Schur action of C_F0126](../claims/Yin_C_F0126_v1.md#the-signed-schur-action-and-its-extremum-order), after the determinant-one rescaling implicit in (23) there.
It is not an action invented using the target determinant value.
Indeed, put
\[
 Q=\begin{pmatrix}P&Z\\ Z^*&-b\end{pmatrix},\qquad
 P=A-Zb^{-1}Z^*,\qquad
 K_t=\begin{pmatrix}I&a\\a^*&-tI\end{pmatrix},\qquad
 \Theta(X)=\sum_j B_jXB_j,\quad
 B_j=\begin{pmatrix}0&a_j\\a_j^*&0\end{pmatrix}.
\]
Block inversion and trace cyclicity give the exact identity
\[
 \mathfrak S_t=-\log|\det Q|+\operatorname{Tr}(K_tQ)
                  -\tfrac12\operatorname{Tr}(Q\Theta(Q))-2m.
 \tag{P2}
\]
Here \(Q\) has inertia \((m,m)\), because its negative Schur block is \(-b\) and its positive Schur complement is \(A\).
No condition \(P>0\) is imposed on these trial matrices.

For fixed \(b,Z\), the unique minimum in \(A\) is \(A=H_b^{-1}\), with value \(\log\det H_b+m\) for its two \(A\)-terms.
For fixed \(b,A\), the unique maximum in \(Z\) is \(Z_b=\mathcal T_b^{-1}(a)\), where
\[
 \mathcal T_b(Z)=H_bZb^{-1}+\rho(Z^*).
\]
The strict positive real quadratic form needed here is the finite Cauchy--Schwarz estimate in [C_F0126](../claims/Yin_C_F0126_v1.md#the-inner-quadratic-form-is-positive-for-every-trial-matrix).
The two eliminations commute at fixed \(b\), because their variables occur in separate summands.
They give
\[
 \inf_{A>0}\sup_Z\mathfrak S_t(A,b,Z)
 =\sup_Z\inf_{A>0}\mathfrak S_t(A,b,Z)
 =V(b)+t\operatorname{Tr}b,
 \tag{P3}
\]
where
\[
 V(b)=\log\det H_b-\log\det b-m
              +\operatorname{Re}\operatorname{Tr}(a^*Z_b).
\]
Thus the unrestricted formula is an exact ordered reduction of (P1).
For \(t=\varepsilon^2>0\), the existing regularized general theorem gives
\[
 \inf_{b>0}\inf_{A>0}\sup_Z\mathfrak S_{\varepsilon^2}(A,b,Z)
 =2m\log\Delta_\varepsilon(S).
 \tag{P4}
\]
Only \(A\) and \(Z\) have been exchanged; no exchange involving the outer \(b\)-infimum is asserted.

## 9. A polar entropy identity and a quadratic parent

Now assume every coefficient, including \(a\), is selfadjoint, so that \(\rho=\eta\).
For \(h=h^*\), \(q>0\), and \(R=h+iq\), the exact finite-matrix identity is
\[
 -2\log|\det R|
 =\max_{c>0}\{2\log\det c+m
            -\operatorname{Tr}(hchc+qcqc)\}.
 \tag{P5}
\]
For a direct bound, apply the scalar arithmetic--geometric mean inequality to the squared singular values of \(c^{1/2}Rc^{1/2}\), followed by \(x-1\ge\log x\).
The squared Hilbert--Schmidt norm is \(\operatorname{Tr}(hchc+qcqc)\), since the mixed trace terms cancel, and the absolute determinant is \(\det c\,|\det R|\).
Equality is attained at
\[
 K=q^{-1/2}hq^{-1/2},\qquad
 c=q^{-1/2}(I+K^2)^{-1/2}q^{-1/2},
 \tag{P6}
\]
which satisfies \(RcR^*=c^{-1}\).
The maximizer is unique.
To verify uniqueness and the implication from stationarity, negate the maximized expression in (P5) and use paths \(c(s)=c_0^{1/2}e^{sX}c_0^{1/2}\), \(X=X^*\).
In a basis diagonalizing \(X\), each quadratic trace is a sum of nonnegative coefficients times \(e^{s(x_k+x_l)}\).
For the \(q\)-term, \(c_0^{1/2}qc_0^{1/2}>0\), so its diagonal coefficients are strictly positive, and the second derivative is strictly positive whenever \(X\ne0\).
The logarithmic term is affine on these paths.
Thus the negative expression is strictly geodesically convex, and any critical point is its unique global minimum.
Its critical equation is
\[
 c^{-1}=hch+qcq.
 \tag{P7}
\]
In particular, (P7) forces (P6) and \(R^{-1}=cR^*c\); it is not merely a necessary condition left without global justification.
There is also a shorter algebraic check of this potentially delicate implication.
Set \(D=c^{1/2}hc^{1/2}\) and \(E=c^{1/2}qc^{1/2}>0\); then (P7) says \(D^2+E^2=I\), so \(E=(I-D^2)^{1/2}\) commutes with \(D\).
It follows that \(hcq=qch\), which supplies the missing imaginary part in \(RcR^*=c^{-1}\).
Taking imaginary parts of \(R^{-1}=cR^*c\) then fixes \(cqc=-\operatorname{Im}R^{-1}>0\), whose positive congruence solution is unique and is exactly (P6).

For \(\varepsilon>0\), define the quadratic functional
\[
\begin{aligned}
 \mathfrak M_\varepsilon(c,h,q)={}&2\log\det c-m
          +2\operatorname{Tr}(ah)+2\varepsilon\operatorname{Tr}q\\
 &-\operatorname{Tr}\bigl(h(\mathcal C_c+\eta)(h)\bigr)
          -\operatorname{Tr}\bigl(q(\mathcal C_c-\eta)(q)\bigr),
 \quad h=h^*,\ q>0.
 \tag{P8}
\end{aligned}
\]
For \(c\in\mathcal B_\eta\), both quadratic forms being subtracted are strictly positive on the Hermitian space.
Square completion gives the exact unique maximizers
\[
 h_c=(\mathcal C_c+\eta)^{-1}(a),\qquad
 q_c=\varepsilon b_c,\qquad
 b_c=(\mathcal C_c-\eta)^{-1}(I)>0.
 \tag{P9}
\]
The positivity of \(b_c\) follows from the completely positive Neumann series after the usual normalized congruence.
Consequently
\[
 \sup_{h=h^*,\ q>0}\mathfrak M_\varepsilon(c,h,q)
 =W(c)+\varepsilon^2\operatorname{Tr}b_c,
 \quad
 W(c)=2\log\det c-m+\operatorname{Tr}(a h_c).
 \tag{P10}
\]
This eliminates the two quadratic variables exactly, with their order fixed before the outer infimum.

## 10. A regularized strict-Hilbert--Schmidt minimum

There is a direct global proof, within this working argument, that
\[
 \min_{c\in\mathcal B_\eta}
     \{W(c)+\varepsilon^2\operatorname{Tr}b_c\}
 =2m\log\Delta_\varepsilon(S),\qquad\varepsilon>0.
 \tag{P11}
\]
It does not use the separate universal upper bound from C_F0124.
Here \(\log\Delta_\varepsilon(S)=\tfrac12\varphi_m\log(S^2+\varepsilon^2I)\).

For existence, use the already justified smooth bijection \(b\mapsto c_b=b^{-1}\#(I+\eta(b))\), with inverse \(c\mapsto b_c\).
In these coordinates the objective in (P11) is bounded below by
\[
 -\log\det b+\varepsilon^2\operatorname{Tr}b-m,
 \tag{P12}
\]
because \(\log\det(I+\eta(b))\ge0\) and the inverse quadratic energy is nonnegative.
The scalar function \(-\log\lambda+\varepsilon^2\lambda\) diverges at both ends of \((0,\infty)\).
Thus every sublevel is contained in a compact subset of the positive \(b\)-cone, and a minimum exists.
This coordinate argument also controls approach to the boundary of the strict Hilbert--Schmidt domain.

At any critical \(c\), differentiation of (P8) with the unique maximizers in (P9) held fixed gives (P7).
By the proved polar identity and uniqueness, \(R=h_c+iq_c\) therefore satisfies
\[
 R^{-1}=cR^*c=a-i\varepsilon I-\eta(R),\qquad\operatorname{Im}R=q_c>0.
 \tag{P13}
\]
The uniqueness of the physical Dyson solution in this half-plane identifies \(R=E((S-i\varepsilon I)^{-1})\).
It also identifies \(c\) uniquely by (P6), so the minimum in (P11) is unique.

For its value, multiply (P7) by \(c\) and trace to obtain
\[
 m=\operatorname{Tr}(h_c c h_c c)+\operatorname{Tr}(q_c c q_c c).
\]
Equations (P9), (P5) and this trace identity turn the value in (P10) into
\[
 -2\log|\det R|+\operatorname{Tr}(h_c\eta(h_c))
                         -\operatorname{Tr}(q_c\eta(q_c)).
 \tag{P14}
\]
The physical logarithmic primitive in [C_F0119](../claims/Yin_C_F0119_v1.md#yin_c_f0119) identifies (P14) with \(2m\log\Delta_\varepsilon(S)\).
This proves (P11) using actual global existence and uniqueness, not stationarity alone.
Letting \(\varepsilon\downarrow0\), testing any fixed \(c\) proves that the infima in (P11) decrease to \(\inf_c W(c)\), including \(-\infty\).
Spectral calculus gives the same decreasing limit for the physical logarithmic determinants.
Thus this argument supplies a candidate alternative proof of the strict-domain formula, with no assertion about attainment at zero regularization.

## 11. The unresolved common-elimination step

The two exact reductions (P3) and (P10) do not yet make (P1) and (P8) two eliminations of one fixed extremum problem.
An explicit enlarged algebraic parent makes the precise issue visible.
For every invertible Hermitian matrix \(Q\) of size \(2m\),
\[
 -\log|\det Q|
 =\max_{C>0}\{\log\det C+m-\tfrac12\operatorname{Tr}(QCQC)\}.
 \tag{P15a}
\]
This follows from the arithmetic--geometric mean bound on the squared singular values of \(C^{1/2}QC^{1/2}\), with equality at \(C=|Q|^{-1}\).
No uniqueness of this maximizer is asserted for indefinite \(Q\).
With \(K_\varepsilon=\begin{pmatrix}\varepsilon I&a\\a&-\varepsilon I\end{pmatrix}\), put
\[
 \mathfrak P_\varepsilon(C,Q)
 =\log\det C-m+\operatorname{Tr}(K_\varepsilon Q)
       -\tfrac12\operatorname{Tr}(Q\Theta(Q))
       -\tfrac12\operatorname{Tr}(QCQC).
 \tag{P15b}
\]
Maximizing in \(C\) gives the signed action (P2) in balanced coordinates.
The determinant-one congruence \(D=\operatorname{diag}(\sqrt\varepsilon I,\varepsilon^{-1/2}I)\), \(K_\varepsilon=DK_{\varepsilon^2}D\), \(Q_{\rm bal}=D^{-1}QD^{-1}\), leaves the off-diagonal noise blocks and the action invariant, and hence connects this action exactly to (P1).
On the other hand, setting \(C=\operatorname{diag}(c,c)\) and \(Q=\begin{pmatrix}q&h\\h&-q\end{pmatrix}\) in (P15b) gives exactly \(\mathfrak M_\varepsilon(c,h,q)\).
These are algebraic identities, not yet a common fixed-order global extremum theorem.

For clarity, (P5) gives
\[
 \sup_{c>0}\mathfrak M_\varepsilon(c,h,q)
 =-2\log|\det(h+iq)|+2\operatorname{Tr}(ah)
   -\operatorname{Tr}(h\eta(h))+\operatorname{Tr}(q\eta(q))
   +2\varepsilon\operatorname{Tr}q-2m.
 \tag{P15}
\]
This is a maximum in \(c\), whereas (P11) is an infimum in \(c\) after maximizing the quadratic variables.
For example, for deterministic scalar data \(\eta=0\), \(a=\varepsilon=1\),
\[
 \inf_{c>0}\sup_{h\in\mathbb R,q>0}\mathfrak M_1(c,h,q)=\log2,
 \qquad
 \sup_{h\in\mathbb R,q>0}\inf_{c>0}\mathfrak M_1(c,h,q)=-\infty.
 \tag{P16}
\]
Indeed, the first reduced objective is \(2\log c-1+2/c^2\), while for every fixed \(h,q\) the term \(-c^2(h^2+q^2)\) forces the second inner infimum to \(-\infty\).
Hence a minimax exchange cannot supply the missing bridge.

The signed action in balanced coordinates also restricts to (P15): with constant block \(\begin{pmatrix}\varepsilon I&a\\a&-\varepsilon I\end{pmatrix}\), set \(Q=\begin{pmatrix}q&h\\h&-q\end{pmatrix}\).
Its determinant has absolute value \(|\det(h+iq)|^2\), and its trace and covariance terms give (P15).
But imposing equal diagonal blocks and Hermitian off-diagonal block is a restriction of trial matrices, not an already justified partial optimization over their asymmetric parts.

There is also a pointwise obstruction to the simpler proposed identification.
Under \(b\leftrightarrow c_b\), (P3) and (P10) differ by exactly \(q_{\rm gen}(b)-q_{\rm HS}(b)\), independent of \(\varepsilon\).
The strict zero-noise example in [C_F0182](../claims/Yin_C_F0182_v1.md#strict-example-and-coincidence-cases) has this difference equal to one, so the two reductions cannot be declared the same objective after the positive-certificate substitution.
This rules out those specific shortcuts, not the existence of an enlarged parent with some different valid elimination.

The remaining target is an exact repolarization or partial-duality theorem for one specified enlarged functional, with all trial domains and extremum orders proved.
The signed Schur action, the polar identity and the global regularized minimum are established substeps of this attempt, but they do not by themselves prove that target.
No claim of such a two-elimination unification is made here.

## 12. Two further exact failures of natural Schur eliminations

These finite checks came from the bounded parent-action test and were recomputed by the main agent.
They concern the specified candidate and its stated fibers, not every possible enlarged functional.
For scalar, zero-noise, selfadjoint data, (P1) becomes
\[
 F_t(A,b,z)=-\log A-\log b+A+tb-2
                  +2a\operatorname{Re}z-|z|^2/b.
 \tag{P17}
\]
For \(a^2+t>0\), square completion gives
\[
 \inf_{A,b>0}\sup_z F_t=\log(a^2+t),\qquad
 \sup_z\inf_{A,b>0}F_t=
 \begin{cases}\log t,&t>0,\\-\infty,&t=0.\end{cases}
 \tag{P18}
\]
For every fixed \(z\ne0\), the second inner infimum is \(-\infty\) by \(b\downarrow0\); for \(z=0\), minimize the two remaining scalar entropy terms.
Thus this exchange of the outer positive scale with the complex maximum loses the deterministic mean entirely.

A different natural trial coordinate fixes the full determinant modulus before eliminating the Schur scales:
\[
 c=(Ab)^{-1/2},\qquad A=(c^2b)^{-1}.
\]
At fixed \(c\), (P17) is
\[
 2\log c-2+(c^{-2}-|z|^2)/b+tb+2a\operatorname{Re}z.
\]
Writing \(\lambda=\sqrt{a^2+t}\), its exact \(\inf_b\sup_z\) is
\[
 L_t(c)=2\log c-2+2\lambda/c.
 \tag{P19}
\]
Indeed, maximizing \(z\) leaves \(c^{-2}/b+\lambda^2b\), whose infimum is \(2\lambda/c\).
The regularized HS objective is instead
\[
 H_t(c)=2\log c-1+\lambda^2/c^2,\qquad
 H_t(c)-L_t(c)=(\lambda/c-1)^2.
 \tag{P20}
\]
Equality and tangency at the optimizer do not identify these functions away from it.
There is no contradiction with scalar coincidence of the original formulas: eliminating \(A\) first sets \(A=1\), whereas fixing \(c=(Ab)^{-1/2}\) first uses different fibers.

For completeness, the same zero-noise elimination in matrix size \(m\), with \(cbc=A^{-1}\), gives
\[
 \inf_{b>0}\sup_Z\mathfrak S_t
 =2\log\det c-2m
   +2\operatorname{Tr}\sqrt{c^{-1}(a^*a+tI)c^{-1}}.
 \tag{P21}
\]
Here one first maximizes \(Z=ab\), and then minimizes
\(\operatorname{Tr}(b^{-1}c^{-2})+\operatorname{Tr}(b(a^*a+tI))\).
This is an actual alternative reduction, but its square-root trace is not the HS inverse-quadratic correction.

## 13. A local curvature calculation, not used in (P11)

A further self-checked calculation may be useful for a later repolarization argument.
Fix \(c_0\in\mathcal B_\eta\), let \(X=X^*\), and use the path \(c(s)=c_0^{1/2}e^{sX}c_0^{1/2}\), which is feasible for sufficiently small \(|s|\).
Put
\[
 \Psi=\mathcal C_{c_0^{-1/2}}\eta\mathcal C_{c_0^{-1/2}},\quad
 \alpha=c_0^{-1/2}ac_0^{-1/2},\quad \delta=c_0^{-1},\quad
 D_X(Y)=XY+YX.
\]
The two inverse-quadratic terms in the regularized HS objective become
\[
 Q_+(s)=\langle\alpha,(e^{sD_X}+\Psi)^{-1}\alpha\rangle,\qquad
 Q_-(s)=\langle\delta,(e^{sD_X}-\Psi)^{-1}\delta\rangle.
\]
With \(u_+=(I+\Psi)^{-1}\alpha\), \(u_-=(I-\Psi)^{-1}\delta>0\), direct inverse differentiation gives
\[
 Q_\pm''(0)
 =\left\langle D_Xu_\pm,
      (I\mp\Psi)(I\pm\Psi)^{-1}D_Xu_\pm\right\rangle\ge0.
 \tag{P22}
\]
Both middle operators are strictly positive because \(\|\Psi\|_{2\to2}<1\).
The logarithmic determinant term is affine along this path.
For \(\varepsilon>0\) and \(X\ne0\), the \(\varepsilon^2Q_-\) contribution is strictly positive, since anticommutation with \(u_->0\) has no nonzero Hermitian kernel.
This verifies local strict geodesic curvature of the regularized objective, not a global domain-convexity theorem or the missing extremum exchange.
No interpolation or global convexity result is needed by the proof of (P11).

## 14. Source recognition and the additional authorized round

The subsequent round is [Task F0018](../tasks/Yin_T_F0018_v1.md#contract), with the [positive-cone and auxiliary-metric route](../strategies/Yin_S_F0038.md).
It does not reopen the completed Task F0008.
The common-parent contract concerns the original unregularized formulas; a common regularization would be sufficient but is not an additional required target.

The global geometry contemplated after (P22) is already established in Kargin [Kar26, Lemmas 5.5–5.6, Corollary 5.7 and Proposition 5.8], with the regularized extension in Corollary 7.4.
The applicable [original source passages](../literature/pdf/Kar26/source.html#S5.Thmtheo5) were checked in this round, rather than treating the geometry as a new project result.
With that source's normalized trace, the objective in (P10) is \(2mF_{0,\varepsilon}(c)-m\).
The polar normalizer and regularized HS construction in Sections 9–10 likewise have direct source precedents in Kar26 Sections 6–7.
The earlier independently developed calculation and its actual local check remain recorded, but they supply no claim of novelty over that source.
The strictness consequence in (P22) follows globally after combining the feasible-geodesic theorem with the positive anticommutator argument; there is no separate Claim merely re-proving the known geometry.

## 15. An exact one-sided elimination, not just a symmetric slice

The first fixed extraction of this round is the [Pauli-fiber elimination theorem](../claims/Yin_C_F0389_v1.md#statement).
For the unregularized enlarged parent in (P15), give \(C\) the strict full-stability domain \(\mathcal B_\Theta\) and allow every Hermitian \(Q\), without an inertia restriction.
Its quadratic envelope is geodesically convex by the checked Kar26 geometry.
Two finite geometric midpoint averages define the explicit retraction

\[
 D(C)=C\#(U_zCU_z^*),\qquad
 \mathcal R(C)=D(C)\#(U_xD(C)U_x^*)=I_2\otimes c(C),
 \tag{P23}
\]

where \(U_s=\sigma_s\otimes I\).
Both adjoint actions preserve the unregularized quadratic envelope, including the source term after quadratic maximization.
This gives the exact ordered fiber value

\[
 W(c)=\min_{\substack{C\in\mathcal B_\Theta\\
                  \mathcal R(C)=I_2\otimes c}}
                \max_{Q=Q^*}\mathfrak P_0(C,Q),
 \qquad c\in\mathcal B_\eta.
 \tag{P24}
\]

The full reconstructible proof and source interfaces belong to the fixed extraction.
The minimum is attained at \(I_2\otimes c\); neither the target determinant nor equality of global infima enters this proof.
Thus the earlier unproved symmetry restriction has become an actual asymmetric-variable elimination for this one stable envelope.
It has not become an elimination of the signed-Schur problem, whose domains and outer operation are different.

## 16. A sharp obstruction to positive-reference elimination

The second fixed extraction is the [positive-reference metric-fiber counterexample](../claims/Yin_C_F0390_v1.md#statement).
It tests the enlargement \(H=L+\eta(b)\), \(L>0\), of the general Schur response, followed by optimization over the remaining positive reference on \(cbc=H\).
At \(c=I\), this fiber is exactly \(b-\eta(b)>0\), not the whole positive cone.
For

\[
 F=I+\tfrac12\sigma_x,\qquad
 \eta(X)=\tfrac38\operatorname{Tr}(FX)F,\qquad
 a=\sigma_z,
 \tag{P25}
\]

one has \(\|\eta\|_{2\to2}=15/16\), a finite selfadjoint Kraus representation, and \(W(I)=0\).
Nevertheless, with \(\mathcal L_b(Z)=bZb^{-1}+\eta(Z^*)\), the exact optimized gap is

\[
 \inf_{\substack{b>0\\b-\eta(b)>0}}
 \{-2+\operatorname{ReTr}(a\mathcal L_b^{-1}a)\}
 =\frac{16}{45}>W(I).
 \tag{P26}
\]

This excludes the entire tested positive-reference fiber, including every admissible approaching sequence, rather than merely exhibiting a gap at one trial matrix.
The fixed extraction supplies the complete real-linear inverse calculation and sharp approaching sequence, without reliance on numerical evidence.

## 17. Further exact domain and gauge obstructions

The following direct calculations are retained as local checks of the remaining bridge candidates, not as an assertion that every possible common parent is impossible.
Their scope is separate from the fixed extractions and the reviews selected by those Claims.

### 17.1 Restricting the entropy maximum changes its value

A failed canonical entropy maximizer alone would not settle this issue, because indefinite \(Q\) can have nonunique entropy maximizers.
There is instead an exact scalar value obstruction.
Take \(m=1\), \(\eta(x)=\beta x\), \(B=\sqrt\beta\,\sigma_x\), \(\Theta(X)=BXB\), and \(Q=q\sigma_z\), where \(\beta>0\), \(q>0\) and \(q^2\beta>1\).
For \(C>0\), full stability is equivalent to \(C+B>0\) and \(C-B>0\): normalize the single-Kraus map and require every eigenvalue of \(C^{-1/2}BC^{-1/2}\) to lie strictly between \(-1\) and \(1\).
Writing \(d=\det C\), these two conditions imply \(d>\beta\), and

\[
 \tfrac12\operatorname{Tr}(QCQC)
 =q^2\bigl(d+\tfrac12(C_{11}-C_{22})^2\bigr)\ge q^2d.
\]

Since \(\log d+1-q^2d\) is decreasing for \(d\ge\beta\), and \(C=\sqrt d I\) is stable for \(d>\beta\),

\[
 \sup_{C\in\mathcal B_\Theta}
 \{\log\det C+1-\tfrac12\operatorname{Tr}(QCQC)\}
 =\log\beta+1-q^2\beta.
 \tag{P27}
\]

The unrestricted positive-cone value in the entropy identity is \(-2\log q\).
The loss is \(q^2\beta-1-\log(q^2\beta)>0\).
Thus the stable domain needed in (P24) cannot simply replace the full positive cone in (P15a), even for a symmetric invertible \(Q\) of balanced inertia with a negative bottom block.

### 17.2 The canonical general trials can be fully unstable

For \(C=\operatorname{diag}(u,v)\), \(u,v>0\), the exact full-stability criterion is

\[
 \mathcal C_C-\Theta>0
 \quad\Longleftrightarrow\quad
 \|\mathcal C_{u^{-1/2}}\eta\mathcal C_{v^{-1/2}}\|_{2\to2}<1
 \quad\Longleftrightarrow\quad
 \mathcal C_C+\Theta>0.
 \tag{P28}
\]

To check the criterion, normalize \(\Theta\) by \(\mathcal C_{C^{-1/2}}\).
On block-diagonal matrices it has operator matrix \(\begin{pmatrix}0&M\\M^*&0\end{pmatrix}\), with \(M=\mathcal C_{u^{-1/2}}\eta\mathcal C_{v^{-1/2}}\).
A positive Perron eigenmatrix for the normalized CP, HS-selfadjoint map can be averaged under \(\operatorname{diag}(I,-I)\) to a nonzero block-diagonal eigenmatrix.
Its largest eigenvalue is therefore \(\|M\|\), and the positive/negative-part norm argument used in the fixed geometry proof bounds the absolute value of every eigenvalue by the same number.
The block-diagonal restriction also has eigenvalue \(-\|M\|\), which proves (P28).

For \(\eta(X)=\gamma\operatorname{Tr}(X)I_m\) with \(\gamma>0\), put \(\tau=\operatorname{Tr}b\), \(h=1+\gamma\tau\), and \(C_b=\operatorname{diag}(hI,b^{-1})\).
Criterion (P28) becomes exactly

\[
 \gamma^2m\operatorname{Tr}(b^2)<(1+\gamma\operatorname{Tr}b)^2.
 \tag{P29}
\]

Every nonscalar positive ray eventually fails (P29), although the real-linear general response stays strictly positive for all \(b>0\).
Indeed, \(|\operatorname{Tr}Z|^2\le\tau\operatorname{Tr}(Z^*Zb^{-1})\) gives its quadratic lower bound \(\operatorname{Tr}(Z^*Zb^{-1})\).
In size two, take \(\gamma=1\), \(b=\operatorname{diag}(5,1)\), \(h=7\), and mean \(a=I\).
The map has selfadjoint Kraus coefficients \(\sigma_\mu/\sqrt2\), including \(\sigma_0=I\), and \(\|M\|=\sqrt{52}/7>1\).
The off-diagonal response is the finite \(Z_b=b/13\), with

\[
 V(b)=2\log7-\log5-2+\frac6{13}.
\]

But \(X=\operatorname{diag}(I,-2b^2)\) has balanced inertia and negative bottom block, while

\[
 \langle X,(\mathcal C_{C_b}+\Theta)X\rangle
 =98+104-208=-6.
\]

Consequently \(\mathfrak P_0(C_b,sX)=2\log7-\log5-2+3s^2\) diverges to \(+\infty\).
The finite off-diagonal inverse energy is not a full quadratic maximum at this trial, even after imposing that inertia and bottom-block condition.
Moreover, a genuine congruence symmetry \(Q\mapsto GQG^*\), \(C\mapsto G^{-*}CG^{-1}\) preserving \(\operatorname{Tr}(Q\Theta Q)\) preserves the inertia of \(\mathcal C_C\pm\Theta\) by trace cyclicity.
Such a symmetry cannot repair this unstable canonical embedding.

### 17.3 A scalar gauge-orbit invariant, including zero regularization

There is also a direct obstruction to mapping each Schur inner optimizer to the symmetric slice by a genuine noncompact congruence gauge.
Take zero noise, scalar mean \(a=1\), regularization parameter \(\varepsilon\ge0\), and \(t=\varepsilon^2\).
The general signed source and the inner Schur optimizers at fixed \(b>0\) are

\[
 K_t=\begin{pmatrix}1&1\\1&-t\end{pmatrix},\qquad
 Q_b=\begin{pmatrix}1-b&b\\b&-b\end{pmatrix},\qquad
 K_tQ_b=\begin{pmatrix}1&0\\1-(1+t)b&(1+t)b\end{pmatrix}.
 \tag{P30}
\]

Their spectral discriminant is \((1-(1+t)b)^2\), positive except at the global optimum \(b=(1+t)^{-1}\).
The balanced source is \(K_\varepsilon=\begin{pmatrix}\varepsilon&1\\1&-\varepsilon\end{pmatrix}\).
For \(\varepsilon>0\), the determinant-one congruence \(T_\varepsilon=\operatorname{diag}(\sqrt\varepsilon,\varepsilon^{-1/2})\) satisfies \(T_\varepsilon^*K_tT_\varepsilon=K_\varepsilon\).
For \(\varepsilon=0\), the same assertion holds with \(T_0=\begin{pmatrix}1&0\\-1/2&1\end{pmatrix}\).
Transforming \(Q_b\) contragrediently preserves the spectrum of the source-response product.
Every matrix on the entire real symmetric trace-zero slice, even without a sign restriction on \(q\), has the form

\[
 Q(q,h)=\begin{pmatrix}q&h\\h&-q\end{pmatrix},\qquad
 \operatorname{spec}(K_\varepsilon Q(q,h))
 =\{\varepsilon q+h\pm i(\varepsilon h-q)\}.
 \tag{P31}
\]

Its discriminant is nonpositive, so it cannot equal the strictly positive discriminant in (P30) away from the optimizer.
The full fixed-source congruence group \(G^*K_\varepsilon G=K_\varepsilon\) preserves this spectrum, since \(K_\varepsilon GQG^*=G^{-*}(K_\varepsilon Q)G^*\).
Continuity of the characteristic polynomial also excludes an orbit-closure limit on that slice.
Thus genuine gauge normalization cannot supply the missing pointwise reduction, already with no noise and including the unregularized target.
The agreement at the global optimum does not extend to all trial matrices.

## 18. Actual outcome and remaining scope

Equation (P24) proves a genuine HS-side elimination of asymmetric positive variables for one stable quadratic envelope.
Equation (P26) refutes elimination through the tested positive-reference metric fiber, and (P27)–(P31) explain independent failures of stable-domain substitution and symmetry-only repair.
At the end of the 6 December round the signed-Schur and stable-envelope problems still lacked a common elimination on their actual domains.
[R393](../audits/reviews/Yin_R_F0393_v1.md#pauli-fiber-finding) verifies the [one-sided elimination](../claims/Yin_C_F0389_v1.md#statement) and [separately checks](../audits/reviews/Yin_R_F0393_v1.md#metric-fiber-finding) the [positive-reference obstruction](../claims/Yin_C_F0390_v1.md#statement).
The further calculations in Section 17 retain their local scope.

On 29 December 2026 [E8](../claims/Yin_C_E0008_v1.md#argument) resolved the common-parent question by letting the second response depend on the adjoint choice in one order and requiring a common response in the other.
This yields the two exact objectives while allowing them to differ before global minimization.
The [F0018 completion decision](../tasks/Yin_T_F0018_v2.md#decision-reviewed-common-parent) records the independent reviews of this construction.
