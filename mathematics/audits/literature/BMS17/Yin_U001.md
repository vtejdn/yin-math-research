---
author: Yin
---

# BMS17: Fréchet-analytic operator-valued subordination, finite-dimensional base strictness, and Anderson's selfadjoint linearization

<a id="bms17-u001"></a>
## Source scope and inspection depth

The inspected source is the [arXiv v3 preprint edition](readme.md#arxiv-v3-edition) (`arXiv:1303.3196v3`, 31 August 2013 / title-page date September 3, 2013, 26 pages, printed and PDF pages equal).
All 26 pages of `arXiv:1303.3196v3` were read directly on 12 December 2026, including complete proof inspection of Theorem 2.2 (and its two local analytic claims and Lemma 2.3), Proposition 2.4, Proposition 3.2, Corollary 3.3, Proposition 3.4, Corollaries 3.5 and 3.6, and Theorem 4.1.
This is a direct source reading and self-checked proof/applicability inspection for Yin, not an independent project review or a collation with the 2017 *Crelle* journal text.
External theorems invoked inside Section 2---specifically lower-half-plane positivity \(\operatorname{Im}F_x(b)\ge\operatorname{Im}b\) (Belinschi--Popa--Vinnikov [5]), local existence and additivity of the Banach-algebra \(R\)-transform via \(\mathcal C_x\) (Dykema [18], Proposition 4.1 and Theorem 4.7), the Earle--Hamilton fixed-point theorem in the Carathéodory metric (Dineen [17], Theorem 11.1), and Gâteaux-plus-boundedness Fréchet analyticity on Banach spaces (Dineen [16])---are accepted at their stated interfaces rather than re-audited in those references.

<a id="operator-valued-transforms-and-subordination"></a>
## Non-tracial C*-operator-valued transforms and global Fréchet subordination

Section 2 (pp. 4--6) defines a *\(C^*\)-operator-valued noncommutative probability space* as a triple \((\mathcal M,\mathbb E,B)\) where \(\mathcal M\) is a unital \(C^*\)-algebra, \(B\subseteq\mathcal M\) is a unital \(C^*\)-subalgebra containing the unit \(\mathbf 1\) of \(\mathcal M\), and \(\mathbb E:\mathcal M\to B\) is a unit-preserving completely positive conditional expectation (\(\mathbb E[b_1 x b_2]=b_1\mathbb E[x]b_2\) for \(b_1,b_2\in B\) and \(\mathbb E[\mathbf 1]=\mathbf 1\)).
No tracial state (or any faithful scalar state) on \(\mathcal M\) or \(B\) is assumed in Theorem 2.2.
For \(a\in\mathcal M\), the real and imaginary parts are \(\operatorname{Re}a=\tfrac{1}{2}(a+a^*)\) and \(\operatorname{Im}a=\tfrac{1}{2\mathrm i}(a-a^*)\), strict positivity \(a>0\) means \(a\ge\varepsilon\mathbf 1\) for some real \(\varepsilon>0\) (equivalently \(a\ge 0\) and \(a\in\mathrm{GL}(\mathcal M)\)), and the operator upper and lower half-planes are
\[
 \mathbb H^+(B):=\{b\in B:\operatorname{Im}b>0\},
 \qquad
 \mathbb H^-(B):=-\mathbb H^+(B).
\]
For a fixed selfadjoint variable \(x=x^*\in\mathcal M\) and \(b\in\mathbb H^+(B)\), equations (1)--(5) and (7)--(9) on pp. 5--6 define:

- the operator-valued Cauchy--Stieltjes transform \(G_x(b):=\mathbb E[(b-x)^{-1}]\in\mathbb H^-(B)\), with fully matricial extension \(G_x^{(n)}(b)=(\mathbb E\otimes\mathrm{Id}_{M_n(\mathbb C)})[(b-x\otimes 1_n)^{-1}]\) on \(\mathbb H^+(M_n(B))\);
- the reciprocal Cauchy transform \(F_x(b):=G_x(b)^{-1}\) and the *\(h\)-transform* \(h_x(b):=F_x(b)-b=\mathbb E[(b-x)^{-1}]^{-1}-b\), which satisfy \(\operatorname{Im}F_x(b)\ge\operatorname{Im}b\) and \(h_x(\mathbb H^+(B))\subseteq\overline{\mathbb H^+(B)}\);
- Dykema's series \(\mathcal C_x(b):=\mathbb E[(\mathbf 1-bx)^{-1}]b=\sum_{n=0}^\infty\mathbb E[(bx)^n]b\) for \(\|b\|<\|x\|^{-1}\) (note that p. 9 bottom writes \(\mathcal C_x(w)=w\mathbb E[(\mathbf 1-xw)^{-1}]\), which equals \(\mathbb E[(\mathbf 1-wx)^{-1}]w\) term-by-term on \(\|w\|<\|x\|^{-1}\)), related to \(G_x\) by \(G_x(b)=\mathcal C_x(b^{-1})\) and to the operator-valued \(R\)-transform by \(\mathcal C_x^{\langle-1\rangle}(b)=(\mathbf 1+bR_x(b))^{-1}b\).

**Theorem 2.2 and Lemma 2.3 (pp. 7--14).**
Assume \((\mathcal M,\mathbb E,B)\) is a \(C^*\)-operator-valued noncommutative probability space and \(x,y\in\mathcal M\) are selfadjoint elements free with amalgamation over \(B\) with respect to \(\mathbb E\) (Definition 2.1, p. 4).
Then there exists a unique pair of Fréchet (and Gâteaux) analytic maps \(\omega_1,\omega_2:\mathbb H^+(B)\to\mathbb H^+(B)\) such that for all \(b\in\mathbb H^+(B)\):

1. \(\operatorname{Im}\omega_j(b)\ge\operatorname{Im}b\) for \(j\in\{1,2\}\);
2. \(F_x(\omega_1(b))+b=F_y(\omega_2(b))+b=\omega_1(b)+\omega_2(b)\);
3. \(G_x(\omega_1(b))=G_y(\omega_2(b))=G_{x+y}(b)\).

Moreover, for each fixed \(b\in\mathbb H^+(B)\), \(\omega_1(b)\) is the unique fixed point in \(\mathbb H^+(B)\) of the map
\[
 f_b:\mathbb H^+(B)\longrightarrow\mathbb H^+(B),
 \qquad
 f_b(w):=h_y\bigl(h_x(w)+b\bigr)+b,
\]
and \(\omega_1(b)=\lim_{n\to\infty}f_b^{\circ n}(w)\) in norm for every initial point \(w\in\mathbb H^+(B)\) (with the symmetric iteration \(w\mapsto h_x(h_y(w)+b)+b\) converging to \(\omega_2(b)\)).

*Checked proof mechanism and typo note.*
The proof splits into two checked stages (pp. 8--14).
First, near infinity (via \(o_1(b)=\mathcal C_x^{\langle-1\rangle}(\mathcal C_{x+y}(b))\) for small \(b\) with \(-\operatorname{Im}(b^{-1})>M\mathbf 1\), \(\|\operatorname{Re}(b^{-1})\|\in(0,1)\), and \(\|\operatorname{Im}(b^{-1})\|\in(M,2M)\) for sufficiently large \(M>1\)), additivity \(R_{x+y}=R_x+R_y\) yields equation (18) on p. 10 and strictly positive imaginary parts \(\operatorname{Im}o_1(b)>0\), \(\operatorname{Im}o_2(b)>0\) on a nonempty open subset of \(\mathbb H^+(B)\).
Second, Lemma 2.3 (pp. 11--12; note the harmless misprint `\|h_y(y)\|` in the lemma statement on p. 11, which is proved and restated as `\|h_y(w)\|` on p. 12) applies the scalar Nevanlinna integral representation to \(\varphi(h_y(u+zv))\) for positive functionals \(\varphi\in B^*_+\) and uses the four-part Jordan decomposition of \(B^*\) to establish the uniform bound
\[
 \|h_y(w)\|\le 4\|y\|\bigl(1+2\varepsilon^{-1}\|y\|\bigr)
 \qquad\bigl(\forall w\in\mathbb H^+(B)+\mathrm i\varepsilon\mathbf 1,\ \varepsilon>0\bigr).
\]
For any \(b\in\mathbb H^+(B)\) with \(\operatorname{Im}b\ge\varepsilon\mathbf 1\), setting \(m:=\|b\|+4\|y\|(1+4\varepsilon^{-1}\|y\|)\) confines \(f_b\) on \(D_{b,\varepsilon}:=B(0,2m)\cap(\mathbb H^+(B)+\mathrm i\tfrac{\varepsilon}{2}\mathbf 1)\) at norm distance at least \(\min\{m,\varepsilon/2\}>0\) from \(B\setminus D_{b,\varepsilon}\) (pp. 12--13), so the Earle--Hamilton theorem gives a unique attracting fixed point \(w_b\in\mathbb H^+(B)+b\) that is Fréchet analytic in \(b\) and agrees with \(o_1(b^{-1})^{-1}=\omega_1(b)\) on the first stage's open set, extending (1)--(3) to all of \(\mathbb H^+(B)\) by analytic continuation.

*Distinction from Markovian conditional-expectation subordination.*
Theorem 2.2 proves the \(B\)-valued expectation identity \(\mathbb E[(b-x-y)^{-1}]=\mathbb E[(\omega_1(b)-x)^{-1}]\) without traciality or von Neumann structure; the stronger algebra-level conditional expectation identity \(E_{B\langle x\rangle}[(b-x-y)^{-1}]=(\omega_1(b)-x)^{-1}\) requires a conditional expectation onto \(B\langle x\rangle\) (such as the trace-preserving \(W^*\)-expectation recorded in [BBL21-U001](../BBL21/Yin_U001.md), equation (3.7), following Voiculescu [45, 46]).

<a id="finite-dimensional-base-atom-criterion"></a>
## Finite-dimensional base strictness and the diffuse-base obstruction

**Proposition 2.4 (pp. 14--16).**
Let \((\mathcal M,\mathbb E,B)\) be a \(W^*\)-operator-valued noncommutative probability space with **\(B\) finite-dimensional**, \(\mathbb E\) faithful, and \(y=y^*\in\mathcal M\).
Then either \(\operatorname{Im}\mathbb E[(w-y)^{-1}]^{-1}>\operatorname{Im}w\) strictly for all \(w\in\mathbb H^+(B)\), or there exists a nonzero projection \(p\in B\setminus\{0\}\) such that \(py=p\mathbb E[y]\).
Moreover, \(\ker\operatorname{Im}(\mathbb E[(w-y)^{-1}]^{-1}-w)=\ker\operatorname{Im}h_y(w)\) is independent of \(w\in\mathbb H^+(B)\) and equals the largest projection \(p\in B\) satisfying \(py=p\mathbb E[y]\) and \(yp=\mathbb E[y]p\).

*Checked proof mechanism and diffuse-base boundary.*
In the Nevanlinna representation on p. 15, the total mass of the representing measure \(\rho_{\varphi,w}\) for \(z\mapsto\varphi(F_y(\operatorname{Re}w+z\operatorname{Im}w))\) under a state \(\varphi\) on \(B\) is \(\rho_{\varphi,w}(\mathbb R)=\varphi(\mathbb E[(y-\mathbb E[y])(\operatorname{Im}w)^{-1}(y-\mathbb E[y])])\).
When \(\dim B<\infty\), failure of strict positivity \(\operatorname{Im}F_y(w)>\operatorname{Im}w\) forces attainment of zero at a unit vector \(\xi\in L^2(B)\), yielding an extremal state \(\varphi(\cdot)=\langle\cdot\xi,\xi\rangle\) and, by faithfulness of \(\mathbb E\) and invertibility of \((\operatorname{Im}w)^{-1/2}\), a nonzero kernel projection \(p\in B\setminus\{0\}\) with \(p(y-\mathbb E[y])=(y-\mathbb E[y])p=0\).
When \(B\) is infinite-dimensional and diffuse (for instance \(B=M_N(\mathcal N(\mathbb Z))\) over an infinite cyclic edge subgroup), \(\operatorname{Im}h_y(w)\ge 0\) can fail to be bounded below (`\operatorname{Im}h_y(w)\not>0`) without having a nonzero kernel projection in \(B\), as the authors explicitly note on p. 14 ("When the dimension of \(B\) is infinite, the situation obviously becomes intractable").

<a id="anderson-selfadjoint-linearization"></a>
## Anderson's selfadjoint linearization trick and boundary diagonal regularization

Section 3 (pp. 16--20) formalizes selfadjoint polynomial linearization over \(M_N(\mathbb C)\) without requiring freeness or positivity in its algebraic steps:

<a id="definition-anderson-linearization"></a>
**Definition 3.1 (pp. 16--17).**
For a noncommutative polynomial \(p\in\mathbb C\langle X_1,\ldots,X_n\rangle\), a block matrix
\[
 L_p:=\begin{bmatrix}0&u\\ v&Q\end{bmatrix}
 =b_0\otimes 1+\sum_{j=1}^n b_j\otimes X_j
 \in M_N(\mathbb C)\otimes\mathbb C\langle X_1,\ldots,X_n\rangle
\]
(\(N\in\mathbb N\), \(b_0,\ldots,b_n\in M_N(\mathbb C)\)) is a *linearization* of \(p\) if \(Q\in M_{N-1}(\mathbb C)\otimes\mathbb C\langle X_1,\ldots,X_n\rangle\) is invertible in the polynomial matrix algebra \(M_{N-1}(\mathbb C)\otimes\mathbb C\langle X_1,\ldots,X_n\rangle\), \(u\) and \(v\) have size \(1\times(N-1)\) and \((N-1)\times 1\) with degree-\(\le 1\) entries, and \(p=-uQ^{-1}v\).

**Proposition 3.2, Corollaries 3.3, 3.5, 3.6, Proposition 3.4, and Theorem 4.1 (pp. 17--21).**
1. *Exact Schur-complement resolvent identity (Proposition 3.2 and Corollary 3.3, pp. 17--18):* For any complex unital algebra \(\mathcal A\), any tuple \(x_1,\ldots,x_n\in\mathcal A\) with \(P:=p(x_1,\ldots,x_n)\) and \(L_P:=b_0\otimes 1+\sum_{j=1}^n b_j\otimes x_j\in M_N(\mathbb C)\otimes\mathcal A\), and any \(z\in\mathbb C\), setting \(\Lambda(z):=ze_{1,1}\in M_N(\mathbb C)\), the element \(z-P\) is invertible in \(\mathcal A\) if and only if \(\Lambda(z)-L_P\) is invertible in \(M_N(\mathbb C)\otimes\mathcal A\), in which case
   \[
    \bigl[(\Lambda(z)-L_P)^{-1}\bigr]_{1,1}=(z-P)^{-1}.
   \]
2. *Universal existence and selfadjointness preservation (Proposition 3.4 and Corollary 3.5, pp. 18--19):* Every \(p\in\mathbb C\langle X_1,\ldots,X_n\rangle\) admits a linearization by nilpotent Jordan blocks for monomials and bordered block-diagonal sums for additions; when \(p=p^*\) in the \(*\)-algebra \(\mathbb C\langle X_1,\ldots,X_n\rangle\) (with \(X_j^*=X_j\)), taking a linearization \(\begin{bmatrix}0&u\\ v&Q\end{bmatrix}\in M_N(\mathbb C)\otimes\mathbb C\langle X_1,\ldots,X_n\rangle\) of \(q:=p/2\) produces a *selfadjoint* linearization
   \[
    L_p=\begin{bmatrix}0&u&v^*\\ u^*&0&Q^*\\ v&Q&0\end{bmatrix}
    \in M_{2N-1}(\mathbb C)_{\mathrm{sa}}\otimes\mathbb C\langle X_1,\ldots,X_n\rangle
   \]
   with \(b_0,\ldots,b_n\in M_{2N-1}(\mathbb C)_{\mathrm{sa}}\).
3. *Upper-half-plane diagonal shift and algorithmic convolution (Corollary 3.6 and Theorem 4.1, pp. 19--21):* In any \(C^*\)-probability space \((\mathcal A,\phi)\) with selfadjoint \(x_1,\ldots,x_n\in\mathcal A\) and \(\mathbb E:=\mathrm{id}_{M_N(\mathbb C)}\otimes\phi\), setting \(\Lambda_\epsilon(z):=\operatorname{diag}(z,\mathrm i\epsilon,\ldots,\mathrm i\epsilon)\in\mathbb H^+(M_N(\mathbb C))\) for \(z\in\mathbb C^+\) and \(\epsilon>0\) makes \(\Lambda_\epsilon(z)-L_P\) invertible for all sufficiently small \(\epsilon>0\) and yields
   \[
    G_P(z)=\lim_{\epsilon\downarrow 0}\Bigl[\mathbb E\bigl((\Lambda_\epsilon(z)-L_P)^{-1}\bigr)\Bigr]_{1,1}
    \qquad(\forall z\in\mathbb C^+).
   \]
   When \(x_1,\ldots,x_n\) are freely independent with respect to \(\phi\), Theorem 4.1 notes that \(b_1\otimes x_1,\ldots,b_n\otimes x_n\) are free over \(M_N(\mathbb C)\) with \(G_{b_j\otimes x_j}(b)=\int_{\mathbb R}(b-tb_j)^{-1}\,d\mu_{x_j}(t)\), so iterating Theorem 2.2 over \(B=M_N(\mathbb C)\) determines \(G_{L_P}(\Lambda_\epsilon(z))\) and hence \(G_P(z)\) (note the harmless typographical self-reference "Due to Step 3" at the beginning of Step 3 on p. 20, which refers to Step 2 and Theorem 2.2).

<a id="applicability-boundary-for-rational-layers"></a>
## Applicability boundary for rational inverse layers and A0003 linearizations

Comparing `BMS17` with [L94](../../../ledger/Yin_L_A0094_v1.md#bounded-additive-linearization-of-the-inverse-layer) and [BBL21-U001](../BBL21/Yin_U001.md) highlights three exact hypotheses that consumers must respect:

1. **Polynomial unimodularity versus rational/affiliated Schur blocks.**
   Definition 3.1 requires \(Q\) to be algebraically invertible in \(M_{N-1}(\mathbb C)\otimes\mathbb C\langle X_1,\ldots,X_n\rangle\) so that \(Q(x_1,\ldots,x_n)\) is automatically invertible in every evaluation algebra \(\mathcal A\).
   For a noncommutative rational or inverse-layer expression (such as the bounded diffuse-unitary additive linearization \(\widetilde H_Y\) in [L94](../../../ledger/Yin_L_A0094_v1.md#bounded-additive-linearization-of-the-inverse-layer)), Proposition 3.2's Schur-complement equivalence still holds once the evaluated lower-right block \(Q\) is verified to be invertible in the target ambient algebra (\(M_{N-1}(\mathcal N(G))\) or \(M_{N-1}(U_G)\)), which is an additional analytic/affiliated hypothesis not supplied by polynomial triangularity.
2. **Interior limit \(\epsilon\downarrow 0\) at \(z\in\mathbb C^+\) versus real kernel atoms at \(z=0\).**
   Corollary 3.6 takes \(\epsilon\downarrow 0\) at a fixed strict upper-half-plane point \(z\in\mathbb C^+\), where \(\Lambda(z)-L_P\) is already invertible by Corollary 3.3.
   At a real spectral parameter \(z=x_0\in\mathbb R\), sending \(z=x_0+\mathrm i\eta\) and \(\epsilon\downarrow 0\) to extract \(\tau(p_{\ker(x_0-P)})\) cannot simply commute \(\epsilon\downarrow 0\) past \(\eta\downarrow 0\) without controlling the \((N-1)\times(N-1)\) auxiliary block's contribution to the matrix trace \(\operatorname{tr}_N(p_{\ker(\Lambda(x_0)-L_P)})=N^{-1}\tau(p_{\ker(x_0-P)})\) (compare [BBL21-U001](../BBL21/Yin_U001.md#limits-of-the-sources-stated-doubling-conclusion) and [L58](../../../ledger/Yin_L_A0058_v1.md#linearization-must-preserve-the-spectral-observable)).
3. **Freeness over \(B\) is required for Theorem 2.2.**
   While Section 3's selfadjoint linearization and Proposition 2.4's finite-dimensional strictness criterion hold without freeness between generators, Step 3 of Theorem 4.1 requires \(b_1\otimes x_1,\ldots,b_n\otimes x_n\) to be free over \(M_N(\mathbb C)\); for non-free group generators or Cayley unitaries, additional structural or conditional subordination mechanisms beyond Theorem 2.2 are required.
