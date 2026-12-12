---
author: Yin
---

# Shl00: CP-map correspondences, relative free Fisher information, absolute continuity, and relative free entropy

<a id="shl00-u001"></a>
## Source scope and inspection depth

The inspected source is the [published journal edition](readme.md#yin-journal-edition) (*American Journal of Mathematics* 122 (2000), no. 1, 45--81, JSTOR PDF of 38 pages, where printed page equals PDF page plus 43).
All 38 pages of `Shl00.pdf` (printed pp. 45--81, PDF pp. 1--38) were read directly on 12 December 2026, with line-by-line checking of Sections 2--8, including Lemma 2.6, Corollary 2.7, Lemma 3.2, Propositions 3.4, 3.7, 3.8, 3.10--3.12, 4.2--4.7, Lemma 4.8, Corollaries 4.9--4.11, Proposition 5.1, Corollary 5.3, Lemma 5.7, Propositions 5.8, 5.10, 6.2, Corollary 6.3, Propositions 6.4--6.5, 7.2, 7.4--7.5, 7.8--7.11, 7.14, Corollary 7.15, Propositions 8.3--8.5, Corollary 8.6, and Proposition 8.7.
This is a direct source reading and self-checked proof and applicability inspection for Yin, not an independent project review.
Foundational external inputs cited by the author---correspondences and relative tensor products (Popa [6], Connes [1, 2], Sauvageot [8]), standard form of von Neumann algebras (Haagerup [4]), Jones' basic construction and index (Jones [5], Popa [7]), operator-valued semicircular systems and commutants on full Fock space (Voiculescu [15, 20], Speicher [12], Shlyakhtenko [10, 11]), and Voiculescu's scalar free Fisher information and entropy framework (Voiculescu [16, 18])---are accepted at their stated interfaces rather than re-audited in their primary papers.

<a id="cp-map-bimodule-and-derivation"></a>
## Standing hypotheses, inner-product conventions, and CP-map conjugate variables

Throughout Sections 1--8 (printed pp. 46--48, PDF pp. 3--5), \((M,\tau)\) is a tracial von Neumann probability space, \(B\subset M\) is a unital von Neumann subalgebra with trace-preserving conditional expectation \(E_B:M\to B\), and \(X=X^*\in M\) is a selfadjoint element.
A standing hypothesis of the entire paper (explicitly emphasized in Section 1, p. 46 / PDF p. 3, and Section 2.1, pp. 46--47 / PDF pp. 3--4) is that every completely positive map \(\eta:B\to B\) is **normal and self-adjoint with respect to \(\tau\)**:
\[
 \tau(b_1\eta(b_2))=\tau(\eta(b_1)b_2)
 \qquad(\forall b_1,b_2\in B).
\]
Section 1 (p. 46) explicitly notes that non-self-adjoint completely positive maps are not treated.
For \(X=X^*\in M\), Section 2.1 (p. 47 / PDF p. 4) extends \(\eta\) to a self-adjoint completely positive map \(\eta_X:B[X]\to B[X]\) by \(\eta_X(y):=\eta(E_B(y))\) and forms the \(B[X],B[X]\)-correspondence \(H(B[X],\eta_X)\) by separating and completing the algebraic tensor product \(H^f(B[X],\eta_X)=B[X]\otimes_{\mathbb C}B[X]\) with respect to the inner products
\[
 \langle x_1\otimes x_2,y_1\otimes y_2\rangle_{B[X]}=x_2^*\eta_X(x_1^*y_1)y_2,
 \qquad
 \langle\cdot,\cdot\rangle=\tau(\langle\cdot,\cdot\rangle_{B[X]})
\]
(printed p. 47 writes \(\eta\) for \(\eta_X\) inside the \(B[X]\)-valued formula).
**Inner-product linearity convention:** Both \(\langle\cdot,\cdot\rangle_{B[X]}\) and \(\langle\cdot,\cdot\rangle\) on \(L^2(M,\tau)\) and \(H(B[X],\eta_X)\) are **conjugate-linear in the first argument and linear in the second argument** (\(\langle x,y\rangle=\tau(x^*y)\)), matching [Shl06-U001](../Shl06/Yin_U001.md) and opposite to [Mai15-U001](../Mai15/Yin_U001.md).
Specializations in Section 2.3 (p. 47 / PDF p. 4): when \(\eta(b)=\tau(b)1\), \(H(B[X],\eta_X)=L^2(B[X])\bar\otimes_{\mathbb C}L^2(B[X])\) is the coarse bimodule (recovering Voiculescu's \(\Phi^*(X:B)\)); when \(\eta=\mathrm{id}_B\), \(H(B[X],\eta_X)=L^2(B[X])\otimes_B L^2(B[X])\) is \(L^2\) of the basic construction for \(B\subset W^*(B,X)\).

Section 2.4 (p. 48 / PDF p. 5) recalls the full Fock space \(F_\eta(B)=L^2(B)\oplus\bigoplus_{n\ge 1}H(B,\eta)^{\otimes_B n}\) (printed pp. 48, 54, and 72 mistakenly print \(\bigoplus_{n\ge 0}\), duplicating \(L^2(B)\)), the creation operator \(L\zeta=(1\otimes 1)\otimes\zeta\) satisfying \(L^*bL=\eta(b)\), and the \(\eta\)-semicircular element \(X=L+L^*\) over \(B\) satisfying \(E(XbX)=\eta(b)\) (p. 48 prints \(\eta(x)\)), with \(\tau\circ E\) a normal trace on \(W^*(X,B)\) because \(\eta\) is self-adjoint.
Lemma 2.6 and Corollary 2.7 (pp. 48--49 / PDF pp. 5--6) verify directly from centered alternating moments that if \(D\subset B\), \(D\subset C\), and \(B[X]\) is free from \(C\) with amalgamation over \(D\), then \(X\) is free from \(C\) with amalgamation over \(B\).

<a id="eta-derivation-and-conjugate-variable"></a>
**\(\eta\)-derivation and \(\eta\)-conjugate variable (Section 3.1, Lemma 3.2, and Definition 3.3, pp. 49--50 / PDF pp. 6--7).**
When \(X\) and \(B\) are algebraically free, \(\partial_X:B[X]\to H(B[X],\eta_X)\) is the \(B\)-bilinear bimodule derivation uniquely determined by
\[
 \partial_X(b)=0\quad(\forall b\in B),
 \qquad
 \partial_X(X)=1\otimes 1\in H(B[X],\eta_X),
 \qquad
 \partial_X(m_1m_2)=m_1\cdot\partial_X(m_2)+\partial_X(m_1)\cdot m_2.
\]
To drop algebraic freeness between \(X\) and \(B\), Lemma 3.2 (pp. 49--50 / PDF pp. 6--7) embeds \((M,\tau)\) into the algebraic free product \(\hat M=M*(\mathbb C\oplus\mathbb C)\) equipped with the free-product trace \(\hat\tau=\tau*\tau_C\) where \(\tau_C(p)=0\) for \(p=(0,1)\in\mathbb C\oplus\mathbb C\), and replaces \(X\) by \(\hat X=X+p\), which is algebraically free from \(B\) while having the same joint distribution with \(B\).
**Algebraic-relation caveat in Lemma 3.2:** Because \(\hat\tau\) is non-faithful (\(\hat\tau(p)=0\)), the GNS Hilbert space \(L^2(B[\hat X],\hat\tau)\) coincides with \(L^2(B[X],\tau)\), so a polynomial relation \(Q(X,B)=0\) holding in \(M\) becomes a non-zero element \(Q(\hat X,B)\in B[\hat X]\) of zero \(L^2\)-norm; consequently, Definition 3.3 requires \(\langle 1\otimes 1,\partial_{\hat X}(Q(\hat X,B))\rangle_{H(B[\hat X],\eta_{\hat X})}=\langle J,Q(\hat X,B)\rangle=0\) for every such relation, and any relation with non-zero pairing forces \(J(X:B,\eta)\) not to exist and \(\Phi^*(X:B,\eta)=+\infty\).
By Definition 3.3 (p. 50 / PDF p. 7), an element \(J(X:B,\eta)\in L^2(B[X],\tau)\) is *(1st order) conjugate to \(X\) with respect to \((B,\eta)\)* if \(1\otimes 1\in\operatorname{Dom}(\partial_X^*)\) and \(J(X:B,\eta)=\partial_X^*(1\otimes 1)\), meaning that
\[
 \langle J(X:B,\eta),w\rangle_{L^2(B[X])}=\langle 1\otimes 1,\partial_X w\rangle_{H(B[X],\eta_X)}
 \qquad(\forall w\in B\langle X\rangle).
\]
For \(\eta=\tau\), \(J(X:B,\tau)\) coincides with Voiculescu's \(J(X:B)\) ([Voi98-U002](../Voi98/Yin_U002.md#conjugate-variables)).

*Checked Section 3 propositions (pp. 50--55 / PDF pp. 7--12).*
Proposition 3.4 and Corollaries 3.5--3.6 (p. 50) show that if \(B\subset A\subset M\) and \(\eta(B)\subset B\), then \(J(X:B,\eta|_B)=E_{B[X]}(J(X:A,\eta))\) (and if \(\eta(1)=1\), \(J(X:\mathbb C)=E_{\mathbb C[X]}(J(X:B,\eta))\)).
Proposition 3.7 (pp. 50--52) verifies that when \(J(X:B,\eta)\in W^*(B[X])\), perturbing \(X\) by \(\frac{\varepsilon}{2}J(X:B,\eta)\) agrees to order \(O(\varepsilon^2)\) in all \(B\)-alternating moments with adding \(\varepsilon^{1/2}S\) for a \(B\)-amalgamated-free \(\eta\)-semicircular \(S\) (minor index typo on p. 51 line 9 printing \(b_{k+1}\) for \(b_{k-1}\)).
Proposition 3.8 (pp. 52--53) proves amalgamation-freeness invariance: if \(X\) and \(C\) are free over \(B\), then \(J(X:B,\eta)\) exists if and only if \(J(X:B\vee C,\eta\circ E_B)\) exists, and they coincide in \(L^2(B[X])\subset L^2(B\vee C[X])\) (p. 52 prints \(L^2(B)\subset L^2(B\vee C)\) and p. 53 prints \(y\in C[X]\) for \(y\in B[X]\)).
Proposition 3.10 (p. 54) proves \(J(X:B,\eta)=X\) for an \(\eta\)-semicircular \(X\) over \(B\).
Proposition 3.11 (pp. 54--55) proves that if \(D\subset B,C\) and \(X_1\) is free from \(C[Y_1,\dots,Y_n]\) over \(B[X_2,\dots,X_n]\) (extending \(\eta:D\to D\) via \(E_D\); p. 54 prints \(E_B\)), then \(J(X_1+Y_1:B\vee C[X_2+Y_2,\dots,X_n+Y_n],\eta)=E_{B\vee C[X_1+Y_1,\dots,X_n+Y_n]}(J(X_1:B[X_2,\dots,X_n],\eta))\), reducing to \(E_{B\vee C[X_1+Y_1,\dots,X_n+Y_n]}(J(X_1:D,\eta))\) when \(X_1\) is also free from \(B[X_2,\dots,X_n]\) over \(D\).

<a id="relative-fisher-and-scaling-corrections"></a>
## Relative free Fisher information and confirmed scaling corrections

By Definition 4.1 (pp. 55--56 / PDF pp. 12--13), for selfadjoint \(X_1,\dots,X_n\in M\) and normal self-adjoint completely positive \(\eta:B\to B\), the *relative free Fisher information* is
\[
 \Phi^*(X_1,\dots,X_n:B,\eta)
 :=\sum_{j=1}^n\|J(X_j:B[X_1,\dots,\widehat{X_j},\dots,X_n],\eta\circ E_B)\|_2^2
\]
when all \(n\) conjugate variables exist in \(L^2(M,\tau)\), and \(+\infty\) otherwise.
Propositions 4.2--4.7, Lemma 4.8, and Corollaries 4.9--4.10 (pp. 56--63 / PDF pp. 13--20) were checked in full and hold as stated (up to harmless typos such as \(X_2^{(k)}\) for \(X_n^{(k)}\) in Proposition 4.7 on p. 60 and "Proposition 4" for Proposition 4.5 or 4.6 on pp. 63, 70, 75, and 79):
- Scaling \(\Phi^*(\lambda X_1,\dots,\lambda X_n:B,\eta)=\lambda^{-2}\Phi^*(X_1,\dots,X_n:B,\eta)\) for \(0\ne\lambda\in\mathbb R\), monotonicity in \(B\), \(\eta(1)=1\implies\Phi^*(X_1,\dots,X_n:B,\eta)\ge\Phi^*(X_1,\dots,X_n)\), and amalgamation-freeness invariance (Proposition 4.2, pp. 56--57).
- Additivity under freeness over \(D\) (Proposition 4.3, p. 57) and general superadditivity (Proposition 4.4, p. 57).
- Free Stam inequality \(\Phi^*(X_1+Y_1,\dots,X_n+Y_n:B\vee C,\eta\circ E_D)^{-1}\ge\Phi^*(X_1,\dots,X_n:B,\eta\circ E_D)^{-1}+\Phi^*(Y_1,\dots,Y_n:C,\eta\circ E_D)^{-1}\) under freeness of \(B[X_1,\dots,X_n]\) and \(C[Y_1,\dots,Y_n]\) over \(D\) (Proposition 4.5, pp. 57--59, verified via \(E_1E_2=E_2E_1=E_0\); note p. 59 prints \(\|h_3\|_2^3\) for \(\|h_3\|_2^4\) in an intermediate expansion).
- Free Cramér--Rao inequality \(\Phi^*(X_1,\dots,X_n:B,\eta)\tau(X_1^2+\dots+X_n^2)\ge n^2\tau(\eta(1))^2\), with equality if and only if \(X_1,\dots,X_n\) are free over \(B\) and distributed over \(B\) as \(\kappa\eta\)-semicirculars for some \(\kappa\in(0,\infty)\) (Proposition 4.6, pp. 59--60).
- Strong-limit lower semicontinuity under uniform operator-norm bounds (Proposition 4.7 and Lemma 4.8, pp. 60--62) and norm-vanishing amalgamated-free perturbation continuity for \(\Phi^*\) and \(J\) (Corollaries 4.9--4.10, pp. 62--63).

**Confirmed scaling errors in the published text (do not copy verbatim without correction):**
1. **Proposition 3.12 (p. 55 / PDF p. 12):** For \(D\subset B\subset M\), \(\eta:D\to D\), and \(S\) \(\eta\)-semicircular over \(D\) free from \(X\) over \(D\), the printed statement gives \(J(X+\sqrt\varepsilon S:B,\eta)=\sqrt\varepsilon\,E_{B[X+\sqrt\varepsilon S]}(S)\), the bounds \(\le 2\sqrt\varepsilon\|\eta(1)\|^{1/2}\) and \(\le\sqrt\varepsilon\tau(\eta(1))^{1/2}\), and \(\tau(S^2)=\tau(\eta(1))^{1/2}\) in the proof.
   Because \(J(\lambda X:D,\eta)=\lambda^{-1}J(X:D,\eta)\) (Proposition 4.2(b), p. 56), one actually has \(J(\sqrt\varepsilon S:D,\eta)=\varepsilon^{-1/2}S\) and \(\tau(S^2)=\tau(E_D(S^2))=\tau(\eta(1))\), so the corrected formula and bounds are
   \[
    J(X+\sqrt\varepsilon S:B,\eta)=\varepsilon^{-1/2}E_{B[X+\sqrt\varepsilon S]}(S),
    \quad
    \|J\|\le 2\varepsilon^{-1/2}\|\eta(1)\|^{1/2},
    \quad
    \|J\|_2\le\varepsilon^{-1/2}\tau(\eta(1))^{1/2}.
   \]
2. **Corollary 4.11 (p. 63 / PDF p. 20):** With \(C:=\tau(X_1^2)+\dots+\tau(X_n^2)\) and \(f(t):=\Phi^*(X_1+\sqrt t S_1,\dots,X_n+\sqrt t S_n:B,\eta)\), the printed estimate writes \(n^2\tau(\eta(1))^2(C^2+nt)^{-1}\le f(t)\le n t^{-1}\tau(\eta(1))^2\).
   Since \(\tau(\sum_{j=1}^n(X_j+\sqrt t S_j)^2)=C+nt\tau(\eta(1))\) and \(\Phi^*(\sqrt t S_1,\dots,\sqrt t S_n:B,\eta)=t^{-1}\sum_{j=1}^n\|S_j\|_2^2=nt^{-1}\tau(\eta(1))\), the Free Cramér--Rao and Free Stam inequalities actually yield
   \[
    n^2\tau(\eta(1))^2\bigl(C+nt\tau(\eta(1))\bigr)^{-1}
    \le f(t)
    \le nt^{-1}\tau(\eta(1)),
   \]
   which agrees with the printed upper bound only when \(\tau(\eta(1))=1\).
3. **Proposition 6.4(b) (p. 69 / PDF p. 26) and Proposition 7.11(a),(e) (p. 75 / PDF p. 32):**
   - In Proposition 6.4(b) and 7.11(e), \(J(X:B,b'\eta(b\,\cdot))=b^*J(X:B,\eta)(b')^*\) is exact, so taking squared \(L^2\)-norms gives \(\Phi^*(X:B,b'\eta(b\,\cdot))\le\Phi^*(X:B,\eta)\|b\|^2\|b'\|^2\) rather than the printed \(\Phi^*(X:B,\eta)\|b\|\|b'\|\).
   - In Proposition 7.11(a), a \(\lambda\mu\)-semicircular is \(\sqrt\lambda X_\mu\) (since \(E_B((\sqrt\lambda X_\mu)b(\sqrt\lambda X_\mu))=\lambda\mu(b)\)), so Proposition 4.2(b) gives \(\Phi^*(\lambda\mu:\eta)=\lambda^{-1}\Phi^*(\mu:\eta)\) rather than the printed \(\lambda^{-2}\Phi^*(\mu:\eta)\) (matching Proposition 7.4 and equality in Proposition 7.11(b) at \(\mu=\nu\)).

<a id="absolute-continuity-and-jones-index"></a>
## Absolute continuity, bimodule embedding, CP-map Fisher information, and Jones index

**Bimodule inclusion and absolute continuity (Section 5, pp. 64--67 / PDF pp. 21--24).**
For \(X=X^*\in M\) with covariance \(\mu(b):=E_B(XbX)\), the \(B,B\)-bimodule \(\overline{BXB}^{\|\cdot\|_2}\subset L^2(B[X],\tau)\) is naturally isomorphic to \(H(B,\mu)\) via \(X\leftrightarrow 1\otimes 1\) (Section 5.6, p. 65).
Proposition 5.1 (p. 64) proves that if \(\Phi^*(X:B,\eta)<\infty\), the orthogonal projection \(\xi\) of \(J(X:B,\eta)\) onto \(\overline{BXB}^{\|\cdot\|_2}\) satisfies \(\langle\xi,aXb\rangle=\tau(\eta(a)b)\) for all \(a,b\in B\) (equivalently \(\langle\xi,aX\rangle_B=\eta(a)\)).
For commutative separable \(B=L^\infty(\mathfrak X,\nu)\), Corollary 5.3 and Section 5.4 (pp. 64--65) deduce that \(\Phi^*(X:B,\eta)<\infty\) forces the measure associated to \(\eta\) on \(\mathfrak X\times\mathfrak X\) to be absolutely continuous with respect to the measure associated to \(\mu\); in particular, if \(X\) is singular with respect to \(B\) (\(\mu\perp\nu\times\nu\)), then Voiculescu's \(\Phi^*(X:B)=\Phi^*(X:B,\tau)=+\infty\).
For general (possibly noncommutative) \(B\), Lemma 5.7, Proposition 5.8, and Proposition 5.10 (pp. 65--67, using Haagerup's standard form [4]) prove that \(\Phi^*(X:B,\eta)<\infty\) yields a vector \(\zeta\in\overline{BXB}^{\|\cdot\|_2}\) with \(\langle\zeta,a\zeta b\rangle=\langle 1\otimes 1,a(1\otimes 1)b\rangle_{H(B,\eta)}\) and therefore an isometric \(B,B\)-bimodule embedding \(H(B,\eta)\hookrightarrow\overline{BXB}^{\|\cdot\|_2}\cong H(B,\mu)\subset L^2(B[X],\tau)\) (printed p. 67 lines 4--10 contain a harmless typo writing \(H(B,\eta)\) where \(H(B,\mu)\) is meant).

**\(B\)-valued semicirculars, \(\Phi^*(\mu:\eta)\), and Jones index (Sections 6--7, pp. 67--78 / PDF pp. 24--35).**
Proposition 6.2 and Corollary 6.3 (pp. 67--69) prove that for a \(\mu\)-semicircular \(X\) over \(B\), \(J(X:B,\eta)\) exists if and only if there is a vector \(\xi\in H(B,\mu)=\overline{BXB}^{\|\cdot\|_2}\) satisfying \(\langle\xi,bXb'\rangle=\tau(\eta(b)b')\) for all \(b,b'\in B\), in which case \(J(X:B,\eta)=\xi\) and \(\Phi^*(X:B,\eta)=\|\xi\|_2^2\).
Proposition 6.5 (Relative Free Cramér--Rao Inequality, p. 70) shows that for any \(X=X^*\in M\) with covariance \(\mu(b)=E_B(XbX)\) and a \(\mu\)-semicircular \(Y\) over \(B\), \(\Phi^*(X:B,\eta)\ge\Phi^*(Y:B,\eta)\), with finite equality if and only if \(X\) is \(\mu\)-semicircular over \(B\).
Definition 7.1 (p. 71 / PDF p. 28) sets \(\Phi^*(\mu:\eta):=\Phi^*(X_\mu:B,\eta)\) for normal self-adjoint completely positive maps \(\mu,\eta:B\to B\), and when finite defines the *Radon--Nikodym derivative* \(J(\mu:\eta):=J(X_\mu:B,\eta)\in H(B,\mu)\).
Section 7.3 and Proposition 7.4 (pp. 71--72) show for \(B=L^\infty([0,1])\) that \(\Phi^*(\mu_1:\mu_2)=\|d\mu_2/d\mu_1\|_{L^2(\mu_1)}^2\) when \(\mu_2\ll\mu_1\) and \(+\infty\) whenever \(\mu_2\) fails to be absolutely continuous with respect to \(\mu_1\) (note printed p. 72 states the infinite branch as "\(\mu_2\) is singular with respect to \(\mu_1\)", which is slightly too narrow whenever \(\mu_2\) has a nonzero singular part alongside an absolutely continuous part; Corollary 5.3 requires full absolute continuity \(\mu_2\ll\mu_1\)), and Section 7.3 exhibits \(g(x,y)=|x-y|^{-1/2}\in L^1\setminus L^2\) to show that bimodule inclusion \(H(B,\nu)\hookrightarrow H(B,\mu)\) does not imply \(\Phi^*(\mu:\nu)<\infty\).
Proposition 7.5 (pp. 72--74) uses Proposition 5.8 and the Fock-space commutant description from Shlyakhtenko [11, Proposition 5.2] to construct a \(B\)-fixing von Neumann embedding \(W^*(Y_\eta,B)\hookrightarrow W^*(X_\mu,B)\) whenever \(\Phi^*(\mu:\eta)<\infty\) (p. 73 prints \(H(B,\eta)\) for \(H(B,\mu)\) during the verification that \(U\) is an isometry); Section 7.6 (p. 74) shows this condition is not necessary for isomorphism.
Propositions 7.8--7.11 (pp. 74--75) record domination (\(\mu\ge\varepsilon\eta\implies\Phi^*(\mu:\eta)<\infty\)), expectation invariance, subalgebra monotonicity, and Stam/subadditivity laws (subject to the scaling and norm-square corrections to Proposition 7.11(a),(e) noted above).
Proposition 7.14 and Corollary 7.15 (pp. 75--77) prove that for a finite-index subfactor \(A\subset B\) of a \(\mathrm{II}_1\) factor \(B\) with conditional expectation \(E\), \(\Phi^*(E:B,\mathrm{id})=[B:A]\) (and \(\Phi^*(E_A^C:E_B^C)=[B:A]\) for \(A\subset B\subset C\)), constructing the Pimsner--Popa basis vector \(\xi=[B:A]^{1/2}\sum_i m_ie_1m_i^*\in L^2(B_1)\cong H(B,E)\) explicitly (printed pp. 76--77 mis-cite "Proposition 7.8" where Proposition 6.2 is used).
Section 7.16 (pp. 77--78) shows that for two subfactors \(B_1,B_2\subset A\), \(\Phi^*(E_{B_1}:E_{B_2})=\infty\) unless \(B_1\subset B_2\).

<a id="relative-free-entropy-and-applicability-boundaries"></a>
## Relative free entropy and applicability boundaries for scaling HNN groups

**Relative free entropy \(\chi^*(\cdot:B,\eta)\) (Section 8, pp. 78--80 / PDF pp. 35--37).**
Definition 8.1 (p. 78 / PDF p. 35) defines, for selfadjoint \(X_1,\dots,X_n\in M\) and amalgamated-free \(\eta\)-semicirculars \(Y_1,\dots,Y_n\) over \(B\),
\[
 \chi^*(X_1,\dots,X_n:B,\eta)
 :=\frac{1}{2}\int_0^\infty\left(\frac{n\tau(\eta(1))}{1+t}-\Phi^*(X_1+t^{1/2}Y_1,\dots,X_n+t^{1/2}Y_n:B,\eta)\right)\,dt
 +\frac{n}{2}\log 2\pi e,
\]
recovering Voiculescu's \(\chi^*(X_1,\dots,X_n:B)\) when \(\eta=\tau\).
**Normalization qualification in Propositions 8.3(a) and 8.4 (pp. 78--79 / PDF pp. 35--36):** Integrating the Free Cramér--Rao lower bound \(\Phi^*(X_1+t^{1/2}Y_1,\dots,X_n+t^{1/2}Y_n:B,\eta)\ge n\tau(\eta(1))\bigl(n^{-1}C^2\tau(\eta(1))^{-1}+t\bigr)^{-1}\) (with \(C^2=\sum_i\tau(X_i^2)\)) yields
\[
 \chi^*(X_1,\dots,X_n:B,\eta)
 \le\frac{n\tau(\eta(1))}{2}\log\bigl(n^{-1}C^2\tau(\eta(1))^{-1}\bigr)+\frac{n}{2}\log 2\pi e,
\]
which simplifies to the printed \(\frac{n}{2}\log(2\pi en^{-1}C^2\tau(\eta(1))^{-1})\) in Proposition 8.3(a) only when \(\tau(\eta(1))=1\); likewise, Proposition 8.4's upper bound \(\chi^*(X_1,\dots,X_n:B,\eta)\le\chi^*(Y_1,\dots,Y_n:B,\eta)=\frac{n}{2}\log 2\pi e\) requires \(\sum_i\tau(X_i^2)\le n\tau(\eta(1))\) (matching the printed \(\sum\tau(X_i^2)\le n\) when \(\tau(\eta(1))=1\)).
Propositions 8.3(b)--(h) and 8.5 (using Proposition 6.5; p. 79 prints "Proposition 6.1") follow directly from the properties of \(\Phi^*\).
Corollary 8.6 (pp. 79--80) proves that if \(B\) is commutative and some \(X_i\) is singular with respect to \(B\), then \(\chi^*(X_1,\dots,X_n:B)=-\infty\) (the proof on p. 79 writes \(X+sS\) with covariance \(\mu+s\tau\) where \(X+s^{1/2}S\) or \(\mu+s^2\tau\) is intended, matching \(\|\xi\|_2^2=s^{-2}=t^{-1}\) on p. 80).
Proposition 8.7 (p. 80) computes, for \(B=L^\infty([0,1])\) and \(\mu_1\)-semicircular \(X\), \(\chi^*(X:B,\mu_2)=\frac{1}{2}\iint_{[0,1]^2}\log\frac{d\mu_1}{d\mu_2}\,d\mu_2+\frac{1}{2}\log 2\pi e\) when \(\mu_2\ll\mu_1\) and \(-\infty\) when \(\mu_2\) is not absolutely continuous with respect to \(\mu_1\) (again refining the printed "singular" wording whenever \(\mu_2\) has a nonzero singular component).

**Applicability boundaries for `A0003` and the scaling HNN test group \(G_{\mathrm{sc}}=\langle V,t\mid tbt^{-1}=b^2\rangle\) ([L94](../../../ledger/Yin_L_A0094_v1.md#abstract-semifir-versus-affiliated-closure)):**
1. **Self-adjointness of \(\eta\) excludes the bare scaling endomorphism.**
   On the diffuse commutative edge algebra \(B=\mathcal N(\langle b\rangle)\cong L^\infty(\mathbb T)\), the HNN conjugation \(\theta(b^k)=b^{2k}\) is a trace-preserving endomorphism that is *not* self-adjoint with respect to \(\tau\) (its adjoint is the conditional-inverse map \(\theta^{-1}(b^{2k})=b^k\), \(\theta^{-1}(b^{2k+1})=0\)).
   Applying `Shl00` directly requires a selfadjoint variable such as \(X=t+t^*\), whose covariance \(\mu(a)=E_B(XaX)=\theta(a)+\theta^{-1}(a)\) is normal and self-adjoint.
2. **Singularity obstruction against both \(\tau\) and \(\mathrm{id}_B\).**
   On \(B=L^\infty(\mathbb T)\), the covariance measure \(\mu\) of \(X=t+t^*\) is supported on the one-dimensional symmetric graph \(\{(z,z^2),(z^2,z):z\in\mathbb T\}\subset\mathbb T^2\), which is singular with respect to both Lebesgue product measure \(\tau\otimes\tau\) and the diagonal measure of \(\mathrm{id}_B\).
   By Corollary 5.3, Section 5.4, and Corollary 8.6, both Voiculescu's \(\Phi^*(X:B,\tau)=+\infty\) (\(\chi^*(X:B)=-\infty\)) and the basic-construction \(\Phi^*(X:B,\mathrm{id}_B)=+\infty\); any finite relative Fisher information \(\Phi^*(X:B,\eta)<\infty\) requires choosing \(\eta\ll\mu\) (for instance \(\eta=\mu\)), so `Shl00` does not supply a finite coarse-bimodule or \(\mathrm{id}_B\)-bimodule conjugate variable for \(X=t+t^*\).
3. **Algebraic relations and absence of a direct atomlessness or dual-system theorem.**
   Unlike [Shl06-U001](../Shl06/Yin_U001.md) and [Mai15-U001](../Mai15/Yin_U001.md), `Shl00` constructs neither bounded/unbounded dual operators \([X_j,D_i]=\delta_{ij}P_\Omega\) nor a no-atoms theorem for noncommutative polynomials.
   Moreover, Lemma 3.2's non-faithful free-product lift only forces \(\Phi^*(X:B,\eta)<\infty\) when every algebraic relation \(Q(X,B)=0\) holding in \(M\) satisfies \(\langle 1\otimes 1,\partial_{\hat X}(Q)\rangle_{H(B[\hat X],\eta_{\hat X})}=0\), which must be checked explicitly for any group relation (such as the scaling relation \(tbt^{-1}=b^2\)) before claiming finiteness of CP-map conjugate variables.
