---
author: Yin
---

<a id="kar26-u001"></a>
# Kar26: shifted matrix semicircles, full-source audit

## Source, scope and checking arrangement

The inspected source is Vladislav Kargin, *Fuglede–Kadison Determinants of Shifted Matrix Semicircles*, arXiv:2610.15180v1, submitted 10 October 2026, 56 pages.
The [arXiv record](https://arxiv.org/abs/2610.15180) listed only v1 when checked on 6 December 2026.
The inspection used the [complete original HTML](<../../../literature/pdf/Kar26/source.html>) and its [complete supplied contents](<../../../literature/contents/Kar26/source.html.md>), not an abstract or an independently generated reconstruction of the paper.
Public passage links below refer to the [fixed v1 HTML](https://arxiv.org/html/2610.15180v1).

The responsible agent read Sections 1–12, Appendices A–B and the references, rederived the substantive internal implications, and checked the necessary external interfaces at the depths stated below.
Two separate-context readers, neither involved in developing Kar26, inspected Sections 5–8 and Sections 9–11/Appendices A–B, respectively, using the exact source before receiving the responsible agent's mathematical conclusions.
Their initial findings therefore did not derive from agreement with those conclusions.
Subsequent source pointers and bounded follow-up questions were shared; the responsible agent rechecked their findings rather than treating agreement as proof.
The second reader independently checked the centered-versus-affine algebraicity issue before seeing the responsible agent's proposed extension or the existing local argument located afterward.
The first reader also checked the fixed public comparison with Yin26 and the Hall–Ho contextual theorem.
A later read-only integration check by that reader had access to this draft and the responsible agent's findings; it is not an independent review of the draft.
Neither reader edited this source unit or the mathematical materials it cites.
This is an agent mathematical inspection, not formal verification or a claim that the human author has personally checked the arguments.

The main regularized and real-axis variational argument checks at the stated normalization.
The inspection identified the [algebraicity citation-scope omission](#affine-algebraicity-interface), the [ordered-kernel typo](#ordered-kernel-typo), and the [ambient faithfulness qualification](#faithful-setting).
No further substantive error was identified in the inspected chains, with the external inputs and attribution limits recorded below.
The public Yin26 version used for comparison is not the evolving local manuscript and was not itself subjected to a whole-paper proof audit here.

<a id="faithful-setting"></a>
## Setting and the faithfulness qualification

For operator, kernel and spectrum assertions, use a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state, and free variance-one semicircular elements \(s_1,\ldots,s_r\in\mathcal M\).
Let \(a,A_1,\ldots,A_r\in M_m(\mathbb C)\) be Hermitian and put

\[
S_a:=a\otimes1+\sum_j A_j\otimes s_j,
\qquad
\eta(X):=\sum_j A_jXA_j,
\qquad
\operatorname{tr}_m:=m^{-1}\operatorname{Tr}.
\]

The trace on \(M_m(\mathcal M)\) is \(\operatorname{tr}_m\otimes\tau\), and the conditional expectation is \(E:=\mathrm{id}_{M_m}\otimes\tau\).
The ordinary Fuglede–Kadison determinant includes zero spectral mass; its precise convention is retained in [MS24-U001](<../MS24/Yin_U001.md#determinant-convention>).
In particular, it is not the determinant with the kernel removed.
For real \(z\), write \(a_z:=a-zI\) and

\[
G(w):=E[(wI-S_a)^{-1}],\qquad \operatorname{Im}w>0.
\]

The physical solution satisfies \(G^{-1}+\eta(G)=wI-a\), \(-\operatorname{Im}G\succ0\), and \(G(w)\sim w^{-1}I\).
The covariance is completely positive and selfadjoint for the normalized Hilbert–Schmidt pairing \(\langle X,Y\rangle:=\operatorname{tr}_m(X^*Y)\).
It need not be a positive operator on that Hilbert space.

The opening [setting paragraph](https://arxiv.org/html/2610.15180v1#S1.p1.2) says only “tracial non-commutative probability space,” while later kernel and spectrum statements use a represented operator-algebra setting.
These statements should explicitly use the faithful setting above, or the faithful tracial GNS representation.
For example, take \(\mathcal A=L^\infty(\mu_{\mathrm{sc}})\oplus\mathbb C\), \(\tau(f,c)=\int f\,d\mu_{\mathrm{sc}}\), and \(s=(t,0)\).
Then \(s\) has the standard semicircular law and \(\log\Delta_\tau(s)=-1/2\), but its kernel contains the nonzero zero-trace projection \((0,1)\).
Thus a nonzero kernel in an arbitrary nonfaithful representation is not equivalent to a spectral atom or determinant zero.
This is an ambient-convention qualification, not a counterexample in the intended faithful model.

<a id="kar26-feasible-functional"></a>
## Feasible set, objective and exact conclusions

For \(b\succ0\), define the Hilbert–Schmidt operators

\[
\mathcal C_b(X):=bXb,\qquad
L_b^\pm:=\mathcal C_b\pm\eta,\qquad
\widehat\eta_b:=\mathcal C_{b^{-1/2}}\eta\mathcal C_{b^{-1/2}}.
\]

The closed-relative-to-the-positive-cone feasible set and extended-valued objective are

\[
\mathcal F:=\{b\succ0:L_b^-\succeq_{\mathrm{HS}}0\},
\]

\[
F_z(b):=\operatorname{tr}_m\log b+
\sup_{u=u^*}\left\{
\langle a_z,u\rangle-\frac12\langle u,L_b^+u\rangle
\right\},\qquad b\in\mathcal F.
\]

Set \(F_z=+\infty\) outside \(\mathcal F\).
The supremum is essential at a feasible boundary point: \(L_b^+\) can be singular, and its linear term can make the value \(+\infty\).
Only in \(\mathcal F^\circ\) may it automatically be replaced by \(\frac12\langle a_z,(L_b^+)^{-1}a_z\rangle\).
Every feasible value is at least \(\operatorname{tr}_m\log b> -\infty\); sufficiently large scalar matrices give finite values.

[Theorems 1.1 and 8.1](https://arxiv.org/html/2610.15180v1#S8.Thmtheo1) assert, for every real \(z\),

\[
\log\Delta(S_a-zI)=-\frac12+\inf_{b\in\mathcal F}F_z(b),
\]

with the possible value \(-\infty\).
The value is \(-\infty\) exactly at a scalar spectral atom, using Appendix B and the affine algebraicity input qualified below.
The regularized Dyson scales form a minimizing family; convergence of those scales is not needed for this identity.
Attainment is proved at the nondegenerate regular points specified in Definition 1.2: a finite boundary value of \(G\) with strictly negative imaginary part, or a point outside the spectral support.
The paper does not prove attainment at every nonatomic point or a general Brown-support/spectrum equality.

## Sections 2–4: scalar control and the determinant primitive

For scalar covariance \(\eta(x)=\sigma^2x\), \(\sigma>0\), and \(d:=|a-z|\), Section 2 gives

\[
\mathcal F=[\sigma,\infty),\qquad
F_z(b)=\log b+\frac{d^2}{2(b^2+\sigma^2)}.
\]

Its derivative has the sign of \((b+\sigma^2/b)^2-d^2\).
Consequently the minimizer is \(\sigma\) for \(d\le2\sigma\), and \((d+\sqrt{d^2-4\sigma^2})/2\) otherwise.
The resulting logarithmic potentials are \(\log\sigma-1/2+d^2/(4\sigma^2)\) inside the band and \(\log b_*+\sigma^2/(2b_*^2)\) outside it.
The edge values and large-\(d\) normalization agree, including the constant \(-1/2\).
Zero covariance is allowed in the general results, although this scalar calculation assumes \(\sigma>0\).

For [Theorem 3.1](https://arxiv.org/html/2610.15180v1#S3), choose any holomorphic branch of \(\log\det G\) in the upper half-plane and set

\[
H(w):=-\frac1m\log\det G(w)
 +\frac12\operatorname{tr}_m(G(w)\eta(G(w))).
\]

Differentiation of the Dyson equation gives \(\eta(G')=I+G^{-1}G'G^{-1}\).
Trace selfadjointness of \(\eta\) then gives \(H'(w)=\operatorname{tr}_mG(w)\), with the displayed noncommutative order.
Comparison with \(\int\log(w-t)\,d\mu(t)\) at infinity fixes the real constant and proves \(\operatorname{Re}H(w)=\log\Delta(S_a-wI)\).
Branch changes affect only the imaginary constant.
The real boundary limit uses monotone convergence after subtraction from a uniform upper bound on the compact spectral support, and permits \(-\infty\).
A finite invertible boundary value of \(G\) also permits direct substitution in the finite-matrix expression.

Section 4's holomorphic action is

\[
\mathcal A_w(M):=-\frac1m\log\det M
 -\frac12\operatorname{tr}_m(M\eta(M))
 +\operatorname{tr}_m((wI-a)M)-1.
\]

Its derivative vanishes precisely at the Dyson equation, and \(\mathcal A_w(G)=H(w)\).
For \(M=-u-i\gamma=b^{-1/2}Ub^{-1/2}\) with \(U\) unitary, normalization gives \(b^{-1}=ubu+\gamma b\gamma\).
The three-variable function

\[
K_z(b,u,\gamma):=\operatorname{tr}_m\log b+\langle a_z,u\rangle
 -\frac12\langle u,L_b^+u\rangle
 -\frac12\langle\gamma,L_b^-\gamma\rangle
\]

therefore equals \(\operatorname{Re}\mathcal A_z(M)+1/2\) on that normalization locus.
The corresponding regularized identity adds \(\varepsilon\operatorname{tr}_m\gamma\).
These identities do not justify interchanging a minimum and a maximum: at fixed \(u,\gamma\), taking \(b=tI\downarrow0\) sends \(K_z\) to \(-\infty\).
The local elimination discussion is used only where the eliminated equations have the stated smooth uniquely determined solution, not as a global extremum principle for the holomorphic action.

## Section 5: positivity and geodesic geometry

The congruence \(\mathcal C_{b^{-1/2}}L_b^\pm\mathcal C_{b^{-1/2}}=I\pm\widehat\eta_b\) is correct.
For a cone-preserving Hilbert–Schmidt-selfadjoint map \(\Phi\), the needed finite-dimensional Perron–Frobenius fact is \(r(\Phi)=\|\Phi\|=\lambda_{\max}(\Phi)\), with a nonzero positive semidefinite eigenmatrix at that eigenvalue.
It does not assert that every eigenvalue is nonnegative.
For completeness, choose a Hermitian extremal eigenmatrix \(H\), write \(H=H_+-H_-\), and use the nonnegative pairings \(\langle H_\alpha,\Phi(H_\beta)\rangle\) to obtain

\[
\|\Phi\|\,\|H\|_2^2
=|\langle H,\Phi H\rangle|
\le\langle|H|,\Phi|H|\rangle
\le\lambda_{\max}(\Phi)\|H\|_2^2
\le\|\Phi\|\,\|H\|_2^2.
\]

Equality gives \(\Phi|H|=\|\Phi\|\,|H|\); the zero-map case is immediate.
Consequently \(b\in\mathcal F\) iff \(\|\widehat\eta_b\|\le1\), and \(b\in\mathcal F^\circ\) iff the inequality is strict.
In particular, both \(L_b^-\) and \(L_b^+\) are Hilbert–Schmidt-positive at feasible points.
Outside \(\mathcal F\), the positive Perron eigenmatrix supplies an allowed \(\gamma\succeq0\) with negative \(L_b^-\)-quadratic form, so the \(\gamma\)-supremum really diverges.
The precise original theorem locator in Evans–Høegh-Krohn [3] was not inspected because the accessible publisher routes refused full text; the complete argument above checks the mathematical fact needed here independently of that attribution.

Radial approximation is valid even when the boundary objective is infinite, since

\[
L_{\lambda b}^+=L_b^++(\lambda^2-1)\mathcal C_b,
\qquad \lambda>1,
\]

and the penalized quadratic suprema increase to the boundary supremum as \(\lambda\downarrow1\).
The logarithmic term converges separately.
As an essential boundary control, let \(A=\operatorname{diag}(1,-1)\), \(\eta(X)=AXA\), \(b=I\), and \(a_z=\begin{pmatrix}0&1\\1&0\end{pmatrix}\).
Then \(\eta(a_z)=-a_z\), \(b\) is feasible, and \(L_b^+a_z=0\), so \(F_z(I)=+\infty\), exactly as the supremum convention requires.

For \(b_t=b^{1/2}e^{tX}b^{1/2}\), \(X=X^*\), write \(D_X(Y):=XY+YX\) and \(P:=\mathcal C_{b^{1/2}}\).
Then \(\mathcal C_{b_t}=Pe^{tD_X}P\) and \(\mathcal C_t''=\mathcal C_t'\mathcal C_t^{-1}\mathcal C_t'\).
Lemma 5.5's weighted-norm representation and the three-lines argument give log-convexity of \(\|\widehat\eta_{b_t}\|\); the strip boundary factors are two-sided unitaries, not necessarily a unitary conjugation.
This proves geodesic convexity of both feasible sets.
For a fixed selfadjoint \(\Theta\), write \(\widehat\Theta:=\mathcal C^{-1/2}\Theta\mathcal C^{-1/2}\) along the positive geodesic operator \(\mathcal C=\mathcal C_t\).
When \(\mathcal C+\Theta\succ0\) and \(\Theta\preceq\mathcal C\), the inverse \(R:=(\mathcal C+\Theta)^{-1}\) satisfies

\[
R''=R\mathcal C'(2R-\mathcal C^{-1})\mathcal C'R
=K^*(I-\widehat\Theta)(I+\widehat\Theta)^{-1}K,
\qquad K:=\mathcal C^{-1/2}\mathcal C'R.
\]

Its hypotheses hold for \(\Theta=\eta\) and \(\Theta=-\eta\) in the strict feasible set.
No positivity-preserving property of \(-\eta\) is asserted or needed.
Proposition 5.8's Hessian, including its factor \(1/2\), follows with \(u=(L_b^+)^{-1}a_z\) and \(\widetilde u=b^{1/2}ub^{1/2}\):

\[
\left.\frac{d^2}{dt^2}F_z(b_t)\right|_{t=0}
=\frac12\left\langle
X\widetilde u+\widetilde uX,
(I-\widehat\eta_b)(I+\widehat\eta_b)^{-1}
(X\widetilde u+\widetilde uX)
\right\rangle\ge0.
\]

Common radial scaling of both endpoints and the preceding extended-valued limit extend geodesic convexity to \(\mathcal F\).

<a id="kar26-unitary-normalizer"></a>
## Section 6 and Appendix A: the unitary normalizer

A unitary normalizer of an invertible matrix \(G\) is a positive definite matrix \(b\) such that \(U:=b^{1/2}Gb^{1/2}\) is unitary.
Equivalent identities are \(G^*bG=GbG^*=b^{-1}\) and \(G^{-1}=bG^*b\).
For \(G=X-iY\), \(Y\succ0\), Lemma 6.2 constructs its unique normalizer by

\[
T:=Y^{-1/2}XY^{-1/2},\qquad
b^{-1}=Y^{1/2}(I+T^2)^{1/2}Y^{1/2}.
\]

Factoring \(T-iI=A U_0A\), \(A=(I+T^2)^{1/4}\), and polar-decomposing \(Y^{1/2}A\) proves the symmetric \(pUp\) factorization without commutation of \(X\) and \(Y\).
Uniqueness follows from the positive equation \(bYb=\operatorname{Im}G^{-1}\).
The normalizer is generally not the inverse ordinary modulus of a nonnormal \(G\).
With \(G=-u-i\gamma\), the Dyson and normalization equations give

\[
L_b^+u=a_z,\qquad L_b^-\gamma=\varepsilon I,
\qquad b^{-1}=ubu+\gamma b\gamma,
\qquad w=z+i\varepsilon.
\]

All signs agree with the chosen \((w-S_a)^{-1}\) convention.

Appendix A also checks the nontrivial gap limit.
For \(z\notin\operatorname{supp}\mu\), \(G=G(z)=G(z)^*\) is invertible and \(D:=-G'(z)\succ0\).
Reflection and resolvent differentiation give \(X_\varepsilon=G+O(\varepsilon^2)\) and \(Y_\varepsilon=\varepsilon D+O(\varepsilon^3)\).
Writing \(D_\varepsilon=Y_\varepsilon/\varepsilon\) in the preceding formula yields

\[
b_\varepsilon^{-1}\longrightarrow
D^{1/2}\left|D^{-1/2}GD^{-1/2}\right|D^{1/2}\succ0.
\]

The displayed limit is the inverse of the regularization-selected normalizer of the real boundary matrix and need not equal \(|G|\).
This inverse reduces to \(|G|\) when \(G\) is definite, in particular in the unbounded gaps.
The paper does not replace this derivative-dependent limit by an unjustified ordinary polar decomposition.

<a id="balanced-polar-literature"></a>
### Balanced polar decomposition and conditional real-linearity

This bounded comparison inspects the earlier balanced-polar formulas, not the full proofs or quantitative stability theorems of the earlier papers, and makes no earliest-priority claim.
It is separate from the independent Kar26 readings described above.
For a fixed positive normalizer, the identity \(G^{-1}=bG^*b\) replaces inversion by a real-linear operation on the ambient matrix space.
The equivalence with the Dyson equation still requires the nonlinear compatibility \(G^*bG=b^{-1}\); fixing an arbitrary positive matrix and solving the resulting linear equations does not establish that compatibility or invertibility of the coefficient operators.
Kar26 itself relates its factorization to the balanced polar decomposition in [Section 6.1](https://arxiv.org/html/2610.15180v1#S6.SS1), citing AEK19 as reference [1].

**AEK19.**
The inspected source is the [arXiv v5 edition](<../../../literature/pdf/AEK19--arxiv-v5.pdf#page=18>) identified in its [source notes](../AEK19/readme.md), with printed pages equal to PDF positions in the selected pp. 18–20.
Its native convention is \(-M^{-1}=\zeta I-A+\mathcal S[M]\), with \(\operatorname{Im}M>0\), selfadjoint \(A\), and positivity-preserving, Hilbert–Schmidt-selfadjoint \(\mathcal S\).
Definition 4.5, (4.21), defines the saturated self-energy operator; (4.29)–(4.30) and the following paragraph explicitly give and name the balanced polar decomposition.
Writing \(T=(\operatorname{Im}M)^{-1/2}(\operatorname{Re}M)(\operatorname{Im}M)^{-1/2}\), these native formulas read

\[
W=(I+T^2)^{1/4},\qquad U=(T-iI)(I+T^2)^{-1/2},
\qquad Q=W\sqrt{\operatorname{Im}M},\qquad M=Q^*U^*Q.
\]

Here \(U\) has negative imaginary part and \(Q\) is generally not positive or selfadjoint.
In the notation of those passages, \(\mathcal F[X]=Q\mathcal S[Q^*XQ]Q^*\) and \(-\operatorname{Im}U=W^{-2}\).
Their printed (4.32), p. 20, is equivalent to

\[
(\mathrm{Id}-\mathcal F)[-\operatorname{Im}U]
 =(\operatorname{Im}\zeta)QQ^*.
\]

The complete transformed MDE and the real-part plus-operator equation are immediate algebraic consequences of the displayed definitions, but were not located as printed formulas in the selected passages.
This is not a claim that they occur nowhere else in the paper.

**AEK20.**
The [publisher edition](<../../../literature/pdf/AEK20--published.pdf#page=16>), [source explanation](../AEK20/readme.md), works in a unital von Neumann algebra with a faithful normal tracial state; the matrix specialization uses the normalized matrix trace.
Its Dyson equation is

\[
-m(z)^{-1}=zI-a+S[m(z)],\qquad \operatorname{Im}m(z)>0,
\]

with selfadjoint \(a\) and a positivity-preserving linear \(S\) symmetric for the trace inner product.
For the matching matrix model \(S=\eta\), its convention is \(m=-G\).
Use AEK20's native notation here: \(z\) is the upper-half-plane spectral parameter and \(w\) is an auxiliary algebra element, not Kar26's scalar spectral parameter.
For \(Y=\operatorname{Im}m>0\), its (3.1), printed p. 1436 / PDF p. 16, defines

\[
w=Y^{-1/2}(\operatorname{Re}m)Y^{-1/2}+iI,
\qquad q=|w|^{1/2}Y^{1/2},\qquad u=w|w|^{-1}.
\]

Equations (3.2)–(3.4), printed p. 1437 / PDF p. 17, explicitly state

\[
m=q^*uq,\qquad
-u^*=q(zI-a)q^*+F[u],\qquad
F[X]=qS[q^*Xq]q^*.
\]

They call \(m=q^*uq\) the balanced polar decomposition and \(F\) the saturated self-energy operator, and explicitly credit the matrix-algebra decomposition to AEK19.
In contrast to AEK19's native \(U\), the unitary \(u\) here has positive imaginary part.
For \(z=\tau+i\varepsilon\), taking real and imaginary parts gives the local algebraic translation

\[
(\mathrm{Id}+F)[\operatorname{Re}u]
 =q(a-\tau I)q^*,\qquad
(\mathrm{Id}-F)[\operatorname{Im}u]
 =\varepsilon qq^*.
\]

The imaginary equation is explicitly printed, unnumbered, on p. 1438 / PDF p. 18; (5.5), p. 1449 / PDF p. 29, also writes it for \(f_u=\rho^{-1}\operatorname{Im}u\).
The real-part equation above is a direct consequence of printed (3.3) or (3.8), not a quotation of a separately located display.
No estimates attached to (5.5) under the paper's additional assumptions are imported here.

**Positive-normalizer convention.**
The following is a direct polar-decomposition and sign conversion, not the assertion that the papers' \(q\) or \(Q\) is positive.
Write \(q=Vp\), where \(V\) is unitary and \(p=(q^*q)^{1/2}>0\), and set \(v=V^*uV\).
Then \(m=pvp\), and the convention of this Kar26 unit is

\[
b=(q^*q)^{-1}=p^{-2},\qquad
G=-m=b^{-1/2}(-v)b^{-1/2},\qquad G^{-1}=bG^*b.
\]

Thus \(b\) is the inverse of \(q^*q\), not \(q^*q\) itself.
For \(S=\eta\), the corresponding balanced operators satisfy

\[
F[X]=V\widehat\eta_b(V^*XV)V^*.
\]

These identities explain the same conditional real-linearity and the two plus/minus operators already used in the earlier MDE literature.
They do not by themselves supply a variational principle over freely chosen scales, nor justify attributing the exact phrase “linear after fixing b” to either inspected paper.

## Sections 7–8: regularization and passage to the real axis

For \(\varepsilon>0\), the regularized supremum over \(u=u^*\), \(\gamma\succeq0\) has exact effective domain \(\mathcal F^\circ\), and there

\[
F_{z,\varepsilon}(b)=F_z(b)+
\frac{\varepsilon^2}{2}\langle I,(L_b^-)^{-1}I\rangle,
\qquad
u_b:=(L_b^+)^{-1}a_z,\quad
\gamma_b:=\varepsilon(L_b^-)^{-1}I.
\]

Cone positivity of the optimizing \(\gamma_b\) is separately justified by the norm-convergent Neumann series of positive maps, which gives \((L_b^-)^{-1}I\succeq b^{-2}\succ0\).
It is not inferred from Hilbert–Schmidt positivity alone.
Outside the strict feasible set the Perron direction gives divergence; at spectral radius one the positive linear term \(\varepsilon\operatorname{tr}_m\gamma\) is decisive.

Let \(b_\varepsilon\) be the normalizer of the physical \(G(z+i\varepsilon)\).
With \(Q=b_\varepsilon^{1/2}\gamma_\varepsilon b_\varepsilon^{1/2}\succ0\) and a nonzero positive Perron eigenmatrix \(P_0\), the balanced equation gives

\[
(1-r)\langle P_0,Q\rangle
=\varepsilon\langle P_0,b_\varepsilon^{-1}\rangle>0.
\]

Thus \(r<1\), establishing strict feasibility without irreducibility or flatness.
Differentiating the two inverse quadratic terms gives exactly

\[
DF_{z,\varepsilon}(b)[h]
=\operatorname{tr}_m\bigl[(b^{-1}-u_bbu_b-\gamma_b b\gamma_b)h\bigr].
\]

The normalization identity makes this vanish at \(b_\varepsilon\), and the two inverse-Hessian identities prove geodesic convexity of \(F_{z,\varepsilon}\).
Stationarity therefore gives global minimality, with no coercivity or compactness assumption.
Taking the trace of the Dyson equation gives

\[
\langle a_z,u_\varepsilon\rangle
 +\varepsilon\operatorname{tr}_m\gamma_\varepsilon
=1+\operatorname{Re}\operatorname{tr}_m(G\eta(G)).
\]

Together with \(\operatorname{tr}_m\log b_\varepsilon=-m^{-1}\log|\det G|\), this proves [Theorem 7.5](https://arxiv.org/html/2610.15180v1#S7.Thmtheo5):

\[
\min_b F_{z,\varepsilon}(b)-\frac12
=\log\Delta(S_a-zI-i\varepsilon I).
\]

For \(m_\varepsilon:=\inf F_{z,\varepsilon}\) and \(m_0:=\inf_{\mathcal F}F_z\), one has \(m_\varepsilon\ge m_0\).
For every fixed \(b\in\mathcal F^\circ\), the bound \(m_\varepsilon\le F_{z,\varepsilon}(b)\) gives \(\lim m_\varepsilon\le F_z(b)\).
Taking the infimum over these fixed trials and using radial approximation proves \(m_\varepsilon\downarrow m_0\), even if \(m_0=-\infty\).
The spectral logarithms decrease to the ordinary real-axis logarithm, and subtraction from a uniform upper bound permits monotone convergence in the same extended-real case.
No limit of optimizers is exchanged with an infimum.
Moreover, \(m_0\le F_z(b_\varepsilon)\le m_\varepsilon\), so the unregularized values form a minimizing family.

<a id="affine-algebraicity-interface"></a>
## Appendix B: citation-scope omission and the checked regularity chain

The [opening algebraicity invocation](https://arxiv.org/html/2610.15180v1#A2.p2.1) cites [12, Proposition 2.4] for every matrix entry of the shifted \(G\).
The actual [Kar26c v1, Definition 2.1 and Proposition 2.4, p. 12](<../Kar26c/readme.md>) concerns the centered element \(\sum_jA_j\otimes s_j\).
Its Appendix A, pp. 69–71, uses the centered polynomial equation \(zW-I-\eta(W)W=0\).
Thus the cited statement does not literally supply entrywise algebraicity for a general non-scalar deterministic mean \(a\).
This is a citation/proof-scope omission, not a counterexample to affine algebraicity.

An adequate complete affine argument already exists in the repository's [fixed algebraicity argument](<../../../claims/Yin_C_F0356_v8.md#algebraic>), with the [corresponding independent review](<../../reviews/Yin_R_F0364_v8.md#finite-exception-whole-proof>).
Only its coefficient-only Dyson argument is reused, not that claim's random-matrix theorem or its additional probabilistic hypotheses.
Its convention is \(T(z)=E[(H_\infty-zI)^{-1}]=-G(z)\), with \(A_0=a\) and covariance \(\mathcal S=\eta\).
Under this substitution its polynomial equation is precisely

\[
P_a(z,W):=(zI-a)W-I-\eta(W)W=0.
\]

At \(W_0=G(it)\), \(\|W_0\|\le t^{-1}\), and

\[
D_WP_a(it,W_0)[H]
=itH-aH-\eta(H)W_0-\eta(W_0)H.
\]

The perturbation of \(it\,\mathrm{id}\) has norm at most \(\|a\|+2\|\eta\|/t<t\) for large \(t\), so the Jacobian is invertible.
The linked proof then uses derivations of the finitely generated meromorphic-germ field over \(\mathbb C(z)\): invertibility forces every such derivation to kill every entry, contradicting positive transcendence degree in characteristic zero.
The resulting polynomial identities continue through the upper half-plane by the identity theorem.
This argument needs only the fixed Hermitian coefficients and the physical infinity branch, not flatness, irreducibility, Wigner moment assumptions or a positive diagonal support difference.
The responsible agent rechecked this exact interface, and the separate-context reader independently obtained the same affine conclusion by the local algebraic-curve/implicit-function argument before seeing this reuse choice.
Accordingly, the affine input needed below is supplied, while the original citation-scope omission remains recorded.
No new duplicate project claim is issued here.

<a id="convergent-puiseux-input"></a>
### Exact convergent finite-root input

The precise Walker [20] passage was not inspected.
An adequate alternative primary statement was checked in [AZ08, Section 2.8 and Lemma 2.9.1(i)–(ii)](https://arxiv.org/html/math/0609364v2#S2.SS9.SSS1), arXiv v2, 21 October 2007; the [source notes](<../AZ08/readme.md>) distinguish this preprint from the later journal metadata.
For a compactly supported probability measure with algebraic Stieltjes transform \(f(z)=\int(z-t)^{-1}\,d\nu(t)\), choose an annihilating polynomial whose leading coefficient and discriminant have a finite zero set \(A\).
The lemma gives analytic continuation from the upper half-plane to a thin strip with downward slits from \(A\cap\mathbb R\), and, at every such real \(x\), an integer \(N\ge1\) for which \((z-x)^Nf(z)\) has a convergent power series in an analytic \(N\)th root of \(z-x\) cut downwards.
At other real points the continuation is analytic.
An irreducible polynomial has nonzero discriminant in characteristic zero, so that hypothesis adds no restriction to the present algebraic functions.

This statement applies to the matrix entries by finite polarization, not by misreading a scalar theorem as an entrywise one.
For every unit vector \(v\), the function \(f_v(z):=v^*G(z)v\) is the Stieltjes transform of the compactly supported positive probability measure \(\nu_v(B):=v^*E[1_B(S_a)]v\).
The supplied affine entrywise algebraicity makes each \(f_v\) algebraic.
The diagonal entries use \(v=e_p\), and for \(p\ne q\),

\[
G_{pq}(z)=\frac12\sum_{k=0}^3i^{-k}
 f_{(e_p+i^k e_q)/\sqrt2}(z).
\]

Applying the lemma to this finite family, taking a common multiple of the ramification indices and shrinking the radius gives convergent entrywise Puiseux expansions with one finite denominator and compatible downward cuts.
This is the exact real-point interface needed in Appendix B, not a claim that the lemma states the unrestricted Newton–Puiseux theorem for arbitrary complex germs.
The lemma is accepted at statement-and-hypothesis depth, not recursively proved through its Ahlfors dependencies.
Its subsequent density proof prints a positive \(\pi^{-1}\operatorname{Im}f\) despite the stated \((z-t)^{-1}\) convention; that sign is not imported here, and the Poisson density used below is \(-\pi^{-1}\operatorname{Im}f\).
The independent scalar interface [SS15, Theorem 1.1(6), p. 2](<../SS15/Yin_U001.md>) also directly includes deterministic polynomial constant terms and states convergent finite-root expansions, but is not by itself an entrywise theorem.

### Internal regularity and atom argument

With these inputs, Appendix B's internal implications check as follows.
The convergent entrywise expansions give a common ramification denominator and a finite leading exponent near any real \(x\).
On the upper half-disc, write \(G(x+\zeta)=\zeta^{-\theta}(C+o(1))\), \(C\ne0\), so \(\|G(x+\zeta)\|\le C_0|\zeta|^{-\theta}\).
The vertical resolvent bound forces \(\theta\le1\), while \(\theta<0\) would force \(G\to0\) and contradict the bounded inverse supplied by the Dyson equation.
If \(\theta=1\), the residue identity

\[
\lim_{\varepsilon\downarrow0}i\varepsilon G(x+i\varepsilon)
=E[1_{\{x\}}(S_a)]
\]

identifies the nonzero leading matrix with a positive semidefinite matrix of positive normalized trace, so there is an atom and no trace cancellation.
Conversely, a positive atom gives a \(1/\varepsilon\) lower bound and hence \(\theta=1\).
At a nonatom, \(0\le\theta<1\), and the Poisson densities are bounded by \(C_1|t-x|^{-\theta}\) on a sufficiently small interval.
Testing against nonnegative compactly supported continuous functions and passing the Poisson approximations to the actual measure proves absolute continuity and this domination, rather than assuming either in advance.
It gives local \(L^p\) density for \(1<p<1/\theta\), or local boundedness when \(\theta=0\).
Hölder's inequality with the locally integrable powers of \(|\log|t-x||\) then proves finite logarithmic potential at every nonatom.
Atoms give potential \(-\infty\) directly.

This checks Theorem B.3 and the interface used by Corollary 8.2 after supplying the affine algebraicity argument and the inspected convergent finite-root input.
The all-real variational identity of Theorem 8.1 does not depend on Appendix B; the atom characterization and the Appendix B regularity conclusions do.

## Section 9: attainment and its boundaries

Proposition 9.1 uses lower semicontinuity of the supremum representation, not inversion of a potentially singular \(L_b^+\).
If a subsequence \(b_{\varepsilon_k}\to b_*\succ0\), continuity gives feasibility and

\[
F_z(b_*)\le\liminf_kF_z(b_{\varepsilon_k})=m_0.
\]

The opposite inequality is the definition of \(m_0\), while \(F_z(b_*)\ge\operatorname{tr}_m\log b_*>-\infty\) proves finiteness.
The normalizer continuity for \(-\operatorname{Im}G(z+i0)\succ0\), and the derivative-dependent Appendix A formula in gaps, supply the positive limits used in Corollary 9.3.
If a positive scale limit exists and \(\gamma=-\operatorname{Im}G(z+i0)\ne0\), its balanced equation gives a nonzero fixed positive semidefinite matrix for \(\widehat\eta_b\), placing the limit on the feasible boundary.
In a gap, division of \(L_{b_\varepsilon}^-\gamma_\varepsilon=\varepsilon I\) by \(\varepsilon\) gives \(L_b^-D=I\); Perron pairing then gives \(\|\widehat\eta_b\|<1\), so the limit lies in the interior.
These arguments do not assert that every point of the spectral support has a strictly positive matrix density.

Lemma 9.6 correctly proves that a finite boundary value of \(G\) is invertible by passing both matrix-product identities to the limit in the Dyson equation.
The determinant identity \(\det b_\varepsilon=|\det G_\varepsilon|^{-1}\) shows that an upper norm bound along a subsequence then gives a lower eigenvalue bound and a positive cluster point.
If \(\|G_\varepsilon\|\to\infty\), normalization instead forces a small eigenvalue of \(b_\varepsilon\); escape of this particular family does not exclude a different minimizer.
At an atom the value is \(-\infty\), so it cannot be attained by any positive definite trial.
The nonatomic singular case is deliberately left open.
Example 9.8 correctly gives rank-one, rather than strictly positive, matrix densities throughout band interiors for \(A_1=E_{11}\) and \(a=\begin{pmatrix}0&c\\c&d\end{pmatrix}\), \(c\ne0\).
Its two eigenvalue branches are strictly increasing and lie on opposite sides of \(d\), so it is not a missing isolated-edge exception to the definition of nondegeneracy.

<a id="ordered-kernel-typo"></a>
## Section 10: hermitization and the ordered-kernel typo

For arbitrary complex coefficients, set \(T=S-zI\) and \(H_z:=\begin{pmatrix}0&T\\T^*&0\end{pmatrix}\) in size \(2m\).
Then \(|H_z|=\operatorname{diag}(|T^*|,|T|)\), and the normalized \(2m\)-trace gives

\[
\log\Delta(H_z)=\frac12\log\Delta(T^*)+\frac12\log\Delta(T)
=\log\Delta(T),
\]

also at \(-\infty\).
Thus the size doubling introduces no missing factor in the Brown logarithmic potential.
The zero-determinant/atom assertion uses Corollary 8.2 for the selfadjoint hermitization; it is not an assertion that every injective operator in a finite von Neumann algebra has positive determinant.
For invertible \(T\), zero is in a gap of \(H_z\), so the stated variational infimum is attained.
The Brown measure is the distributional \((2\pi)^{-1}\) Laplacian of the potential, with the ordinary determinant convention.

The [paragraph following Corollary 10.1](https://arxiv.org/html/2610.15180v1#S10.p3.1) prints the two kernel summands in the wrong order.
For the displayed block matrix the correct identity is

\[
\ker H_z=\ker T^*\oplus\ker T,
\]

not \(\ker T\oplus\ker T^*\) in that fixed order.
For instance, \(T=E_{12}\in M_2(\mathbb C)\) has \(\ker T=\mathbb Ce_1\) and \(\ker T^*=\mathbb Ce_2\), so the two ordered subspaces differ.
The criterion of a nonzero kernel and the traced determinant conclusion are unaffected; the two kernel projections also have equal trace in the finite tracial setting.
This is a local subspace-equality typo, not a failure of Corollary 10.1.

## Section 11: capacity and symmetric scaling

At \(a=z=0\), the inner quadratic supremum is zero even if \(L_b^+\) is singular, so \(F_0(b)=\operatorname{tr}_m\log b\).
Use the existing [capacity and scaling conventions](<../MS24/Yin_U001.md#capacity-and-scaling>) and put \(\Delta_m(b):=(\det b)^{1/m}\) for \(b\succ0\).
The scaling identity is \(\operatorname{Cap}(\widehat\eta_b)=\det(b)^{-2}\operatorname{Cap}(\eta)\).
For feasible \(b\), Hilbert–Schmidt order gives \(\operatorname{tr}_m\widehat\eta_b(I)\le1\), not necessarily the matrix inequality \(\widehat\eta_b(I)\preceq I\).
Hence

\[
\operatorname{Cap}(\widehat\eta_b)
\le\det\widehat\eta_b(I)
\le\bigl(\operatorname{tr}_m\widehat\eta_b(I)\bigr)^m\le1,
\]

which proves \(\inf_{\mathcal F}\Delta_m(b)\ge\operatorname{Cap}(\eta)^{1/(2m)}\).
If \(\eta(C)=C^{-1}\) for \(C\succ0\), then \(b=C^{-1}\) makes \(\widehat\eta_b\) unital and trace-preserving.
Unital operator Jensen for \(-\log\) gives capacity one, and Kadison–Schwarz plus trace preservation gives Hilbert–Schmidt norm at most one.
The exact Jensen input is available in [HP03-U001](<../HP03/Yin_U001.md>); the older Hansen–Pedersen [9] passage was not independently inspected.

The perturbation \(\eta_\delta:=\eta+\delta\operatorname{tr}_m(\cdot)I\), \(\delta>0\), is completely positive, Hilbert–Schmidt-selfadjoint and strictly positive, with \(\eta_\delta(B)\succeq(\delta/m)\operatorname{Tr}(B)I\) for \(B\succeq0\).
For \(m\ge2\), it therefore satisfies the indecomposability hypothesis of [Kar26b v1, Definition 2.21, p. 14, and Lemma 3.4, p. 24](<../Kar26b/readme.md>), giving a symmetric scaler \(C_\delta\succ0\).
For \(m=1\), the same conclusion is the direct positive-scalar calculation, avoiding the vacuous deficient-rank definition.
This checks the exact external hypothesis used in Section 11, without recursively auditing all of Gurvits' capacity theory.
The established two-sided capacity-minimizer input is retained separately in [MS24-U006](<../MS24/Yin_U006.md>); two-sided scalability alone must not be silently identified with symmetric scalability.

The increment \(\eta_\delta-\eta=\delta\operatorname{tr}_m(\cdot)I\) is positive both as a cone map and as a Hilbert–Schmidt operator, giving the required feasible-set inclusion and determinant monotonicity.
This does not assert Hilbert–Schmidt positivity of \(\eta_\delta\) itself.
A fixed near-minimizing determinant-one trial proves \(\operatorname{Cap}(\eta_\delta)\downarrow\operatorname{Cap}(\eta)\), including capacity zero, without interchanging a moving minimizer and a limit.
This yields

\[
\inf_{b\in\mathcal F}\Delta_m(b)=\operatorname{Cap}(\eta)^{1/(2m)},
\qquad
\log\Delta(S_0)=-\frac12+\frac1{2m}\log\operatorname{Cap}(\eta).
\]

If the infimum is attained, equality in the preceding capacity/AM–GM chain forces \(\widehat\eta_b(I)=I\), equivalently \(\eta(b^{-1})=b\).
Conversely a symmetric scaler gives an attaining trial.
The zero-covariance and zero-capacity branches respect these extended-value and nonattainment conventions.

<a id="external-inputs-and-comparisons"></a>
## External inputs and Section 12 comparisons

The physical matrix-Dyson solution is the established operator-valued resolvent solution.
The exact [HRFS07, Section 2.1, Theorem 2.1 and Remark 2.2](https://arxiv.org/html/math/0703510v1#S2) was checked rather than assuming that its printed strict-half-plane hypothesis automatically covers a degenerate covariance.
Set \(W=iG\), \(V=-i(wI-a)\), and replace \((V,\eta)\) by \((V-\delta I,\eta(\cdot)+\delta I)\), \(0<\delta<\operatorname{Im}w\).
The equation \(VW+\eta(W)W=I\) is unchanged, the shifted parameter has strictly positive real part, and the affine analytic map now preserves the strict right half-plane and is bounded on bounded sets.
Thus the exact theorem applies without a flatness or irreducibility assumption.
Strict negativity of the physical resolvent's imaginary part also follows directly from \(-\operatorname{Im}G=\operatorname{Im}w\,E[((\operatorname{Re}w-S_a)^2+(\operatorname{Im}w)^2)^{-1}]\succ0\).
The [existing source notes](<../HRFS07/readme.md>) retain the edition and convention interface; no quantitative AEK stability theorem is required by the proof checked here.

Section 12 distinguishes questions from consequences of the proved formula.
General degenerate/edge attainment, a complete active-set description, Brown support versus spectrum, escape rates, Haar analogues and global duality remain questions, not conclusions supplied by Theorem 8.1.
The discussion of random-matrix logarithmic determinants explicitly leaves smallest-singular-value control as an additional requirement.
Weak spectral convergence by itself is not used to pass an unbounded logarithm.
The Lehner/Kunisky context concerns other spectral/optimization descriptions and is not a hidden input to the determinant proof; the retained [Kun26 source scope](<../Kun26/readme.md>) was reused, not a new proof audit of those results.

For the R-diagonal comparison, the actual HL00 author preprint, Theorem 4.4, p. 14, and Proposition 4.6, p. 20, were inspected at statement and hypothesis depth.
For \(uh\), with \(u\) Haar free from bounded \(h\succeq0\) in the faithful tracial setting, the Brown annulus has radii \(\|h^{-1}\|_2^{-1}\) and \(\|h\|_2\), with the usual infinite-inverse convention.
Proposition 4.6 gives a full spectral disk when \(h\) is not invertible and identifies strict Brown-support inclusion exactly when also \(\|h^{-1}\|_2<\infty\).
This supports the contrast drawn in Kar26; the complete HL00 proof was not reaudited.
The [HL00 source notes](<../HL00/readme.md>) identify the retained author-preprint edition, not a newly compared journal edition.

For rational functions in free semicirculars, the precise accepted result is \(D(s)\cap L^2(\mathcal M,\tau)\subset\mathcal M\), not arbitrary \(L^2\)-boundedness.
The full previously checked interface is retained in [Miy26-U002](<../Miy26/Yin_U002.md>), with its [resolvent consequence](<../Miy26/Yin_U003.md>) and [MSY23 free-field/rational-closure hypotheses](<../Miy26/Yin_U004.md>).
Once a matrix pencil has an affiliated inverse, its entries are rational by that closure result; a matrix \(L^2\) inverse has all entries in \(L^2\), hence all entries bounded, hence a bounded matrix inverse.
This justifies the stated \(L^2\)-resolvent comparison but does not prove Brown-support/spectrum equality.

The Hall–Ho contextual claim is supported by [HH25, Theorem 3.1](https://ar5iv.labs.arxiv.org/html/2510.03382v5#S3.Thmtheorem1), read with the faithful normal tracial setting of Section 2.1.
For a selfadjoint \(x\) free from an elliptic element \(g_{t,\gamma}\), \(t>0\), \(|\gamma|\le t\), the theorem states \(\sigma(x+g_{t,\gamma})=\operatorname{supp}\mathrm{Br}_{x+g_{t,\gamma}}\).
The complex parameter and degenerate boundary are included; an unrestricted arbitrary \(x\) is not asserted in this statement.
The retained [primary rendering and edition qualification](<../HH25/readme.md>) were inspected at theorem-statement/applicability depth, not at whole-proof depth.

<a id="yin26-comparison"></a>
### Fixed public Yin26 comparison and the regularizing constant

The exact comparison source is [Yin26, hexagon:2610.00180v1](https://hexagonmath.org/2610.00180v1), 10 October 2026, 36 pages.
The primary TeX passages inspected were `introduction.tex`, `imaginary-hs.tex`, and `main-proof.tex` from that fixed public version; the [source notes](<../Yin26/readme.md>) retain the links.
The disclosures about AI generation in either paper were not used as mathematical evidence for or against either result.
For the selfadjoint coefficients relevant here, put

\[
D_B:=I+\eta(B),\qquad
T_B(Z):=D_BZB^{-1}+\eta(Z^*),\qquad
Z_B:=T_B^{-1}(a_z),\qquad B\succ0.
\]

The real-linear equation, its positive quadratic form, and the source's trace normalization were checked.
In Kar26's notation the unconstrained objective is

\[
\Phi_z(B)=\frac12\{\operatorname{tr}_m\log D_B-
\operatorname{tr}_m\log B+\operatorname{tr}_m(a_z\operatorname{Re}Z_B)\}.
\]

The positive coordinate \(c_B\), defined by \(c_BBc_B=D_B\), is a bijective coordinate for \(\mathcal F^\circ\), with inverse \(B=(\mathcal C_{c_B}-\eta)^{-1}I\).
The source's labels `lem:hs-coordinates` and `prop:hs-comparison` give \(\Phi_z(B)\ge F_z(c_B)\), after adding the same \(1/2\) to both source-normalized potentials.
The comparison proof was checked through its real-Hilbert–Schmidt Hermitian/skew-Hermitian block decomposition: if \(K=\begin{pmatrix}A&B_0\\B_0^*&D\end{pmatrix}\), then \(B_0(D+I)^{-1}B_0^*=A-I\), and the positive Schur complement

\[
\mathcal S=A+\Psi_+-B_0(D-\Psi_-)^{-1}B_0^*
\preceq I+\Psi_+
\]

gives the required inverse-quadratic inequality.
Here \(\Psi=\widehat\eta_{c_B}\), \(\|\Psi\|<1\); it is not assumed Hilbert–Schmidt-positive.
For \(\eta=0\), \(a_z=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), and \(B=\operatorname{diag}(1,4)\), the ordinary-trace quadratic terms are \(5\) and \(4\), and their normalized-trace values are \(5/2\) and \(2\).
Thus \(\Phi_z(B)-F_z(c_B)=1/4\), so the comparison need not be equality away from a minimizing point.

At the regularized physical point \(B_\varepsilon=\gamma_\varepsilon/\varepsilon\), unitarity gives \(u_\varepsilon b_\varepsilon\gamma_\varepsilon=\gamma_\varepsilon b_\varepsilon u_\varepsilon\), which proves \(Z_{B_\varepsilon}=u_\varepsilon\) without pairwise commutation.
The exact identity is

\[
\Phi_z(B_\varepsilon)
=F_{z,\varepsilon}(b_\varepsilon)
 -\frac\varepsilon2\operatorname{tr}_m\gamma_\varepsilon.
\]

Yin26's regularized unconstrained objective, from `eq:scaled-minimum`, is \(\Phi_z(B)+(\varepsilon^2/2)\operatorname{tr}_m B\).
It is this regularized objective whose value equals \(F_{z,\varepsilon}(b_\varepsilon)\); the unregularized \(\Phi_z\) only gives the inequality printed in Kar26.
Thus the two formulas' \(m\), \(2m\), and \(1/2\) normalizations and the regularizing shift match.
The comparison does not import a whole-paper validity verdict for Yin26 or its bounded-invertibility/attainment theorem into the Kar26 proof.

## Remaining inspection limits and reuse

All substantive internal proof obligations of Kar26 were inspected, but this is not a recursive proof audit of every cited work.
The accepted external interfaces are the physical Dyson solution, the indicated symmetric-scaling lemma, operator Jensen, classical algebraic/complex-analytic tools and the specifically delimited contextual results above.
The original Evans–Høegh-Krohn, older Hansen–Pedersen and Walker passages were not inspected; the respective mathematical inputs are supplied by the complete elementary Perron–Frobenius argument, HP03's exact Jensen theorem and AZ08's exact finite-root lemma above.
Their original attribution passages remain outside this inspection.
No unsupported random-matrix convergence, all-point attainment, Brown-support equality, algorithmic convergence or formal-verification claim is inferred.
For reuse of the main formula, preserve the Hilbert–Schmidt order, normalized trace, extended-valued boundary supremum and faithful operator setting, and include the corrected affine algebraicity input when using the atom/log-integrability refinement.

The [concept index](<../../../definitions/index.md#capacity-and-affine-determinants>) locates the closed-domain objective and unitary-normalizer definitions retained here.

<a id="v2-edition-comparison"></a>
## ArXiv v2 edition comparison (11 December 2026)

The retained v2 edition is [arXiv:2610.15180v2](https://arxiv.org/abs/2610.15180v2), revised 11 December 2026, 58 pages, saved locally as [Kar26--arxiv-v2.pdf](../../../literature/pdf/Kar26--arxiv-v2.pdf) with [searchable contents](../../../literature/contents/Kar26--arxiv-v2.md); printed and one-based PDF page numbers agree throughout.
This targeted inspection read Section 1 (pp. 3–9), Section 8.2 (pp. 35–37), Sections 9–11 (pp. 37–48), Appendix B (pp. 51–55), Appendix C (pp. 55–57), and the references (pp. 57–58) of v2; Sections 2–8.1 and Appendix A of v2 were not re-audited line by line from scratch, so the full-proof inspection above remains tied to v1 except where explicitly checked below.

The main statements and numbering in v2 are as follows:

- Theorem 1.1 and Theorem 8.1 (pp. 5, 33) state the real-axis variational formula \(\log\Delta(S_a-z)=-\tfrac12+\inf_{b\in\mathcal F}F_z(b)\) in \([-\infty,\infty)\) for every \(z\in\mathbb R\), with value \(-\infty\) if and only if \(z\) is an atom of \(\mu_{S_a}\) and with the regularized scales \(b_\varepsilon\) forming a minimizing sequence.
- Definition 1.2, Theorem 1.3, Proposition 9.1, Proposition 9.2, Proposition 9.3, Corollary 9.4, Proposition 9.5, Example 9.8, and Remark 9.9 (pp. 6, 37–43) treat attainment at nondegenerate regular points and feasible unitary normalizers, noting non-uniqueness in indefinite spectral gaps; Corollary 9.4 corresponds to v1 Corollary 9.3 after the insertion of Proposition 9.2.
- Theorem 1.4, Theorem 11.3, and Corollary 11.4 (pp. 6, 46–48) give the centered capacity identity \(\inf_{b\in\mathcal F}\Delta(b)=\operatorname{Cap}(\eta)^{1/(2m)}\) and recover the Mai–Speicher formula; Lemma 11.2 (pp. 45–46) now supplies a self-contained proof of symmetric scalability \(\eta(C)=C^{-1}\) for strictly positive Hilbert–Schmidt selfadjoint maps by minimizing \(g(C):=\operatorname{tr}(C\eta(C))-2\log\det C\), removing v1's external reliance on Kar26b.
- Corollary 1.5 and Corollary 10.1 (pp. 7, 43–44) apply hermitization \(H_z\in M_{2m}(\mathbb C)\otimes\mathcal A\) to arbitrary complex-coefficient matrix semicirculars \(S=a_0\otimes 1+\sum_i a_i\otimes s_i\), giving \(\log\Delta(S-z)=-\tfrac12+\inf_{b\in\mathcal F^h}F_z^h(b)\) and recovering the Brown measure as \((2\pi)^{-1}\nabla_z^2\) of the right-hand side.

Three substantive additions and repairs distinguish v2 from v1:

- Section 8.2 (pp. 35–37, Corollary 8.3 and Lemma 8.4) and Appendix C (pp. 55–57) derive the selfadjoint case of Yin's unconstrained variational formula (citing Hexagon v1 `2610.00180v1`, Theorem 1.3 and Proposition 4.7) from Theorem 8.1, proving the quadratic comparison Lemma 8.4 via the Sylvester-equation trial matrix and proving \(\Phi(q_\varepsilon)=F_z(b_\varepsilon)\) along \(q_\varepsilon:=-\operatorname{Im}G(z+i\varepsilon)/\varepsilon\), which converges to \(-G'(z)\) when \(S_a-z\) is invertible.
- Remark 10.3 (p. 44; see also p. 7) records the relation to CKMYZ26 (citing arXiv:2611.12785), noting that CKMYZ26 obtains the hermitized form of Theorem 3.1, proves support-spectrum equality for scalar semicircular polynomials, and proves \(L^1_{\mathrm{loc}}\) convergence in expectation of GUE polynomial potentials while leaving the pointwise \(z=0\) Mai–Speicher conjecture open.
- Appendix B (pp. 51–55) explicitly repairs the v1 affine-algebraicity citation-scope omission by applying the holomorphic implicit function theorem at \((0,I)\) to the affine polynomial system \(\widetilde G(t)-I-ta\widetilde G(t)-t^2\eta(\widetilde G(t))\widetilde G(t)=0\) for \(\widetilde G(t)=(\mathrm{id}\otimes\tau)[(I-tS_a)^{-1}]\), and cites Brieskorn–Knörrer (Section 8.3, Theorem 1) for convergent Puiseux expansions in Lemma B.1.

The former v1 Section 12 is removed in v2, with its Yin26 and CKMYZ26 discussions reorganized into Section 8.2, Remark 10.3, and Appendix C.
Two minor v1 qualifications remain in v2: Section 1 (p. 4) still writes "tracial noncommutative probability space" without explicitly stating faithfulness, and the proof of Corollary 10.1 (p. 44) still prints \(\ker H_z=\ker(S-z)\oplus\ker((S-z)^*)\) with the two summands reversed (harmless to the trace and conclusion).
