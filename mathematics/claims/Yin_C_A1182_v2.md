---
author: Yin
---
# Symmetric noncommutative spaces, bilateral valuations and tracial valuations

A matrix over a ring may be compared with other matrices sharing its column count or sharing its row count.
Carrying both preorders makes the underlying space symmetric between left and right operations without requiring an involution on the ring.
A bilateral valuation measures marked columns on one side and marked rows on the other, using matrices over the center to mix marks and one involution-free difference identity on square matrices to couple the two sides.
A tracial valuation assigns a single real potential to every matrix and satisfies both column and row comparisons.
We identify the resulting spectra in the two principal examples, prove the pairing rigidity of the scalar parameter \(e\in\{0,1\}\), and determine when a bilateral valuation comes from a tracial valuation.

## Statement

### Noncommutative spaces and the two principal examples

Let \(A\) be a unital associative ring, with center
\[
 Z(A):=\{z\in A\mid za=az\text{ for all }a\in A\}.
\]
For integers \(p,q\ge 0\), write \(M_{p,q}(A)\) for the set of \(p\times q\) matrices over \(A\), where for \(p=0\) or \(q=0\) the unique empty matrix in \(M_{p,q}(A)\) represents the zero map \(A^q\rightarrow A^p\), and put \(\operatorname{Mat}(A):=\bigsqcup_{p,q\ge 0} M_{p,q}(A)\).
Write \(M\oplus N\) for the block diagonal direct sum, \((M\ \,N)\in M_{p,q_1+q_2}(A)\) for horizontal block concatenation of matrices with \(p\) rows, \(\binom{M}{N}\in M_{p_1+p_2,q}(A)\) for vertical block concatenation of matrices with \(q\) columns, and \(I_n\in M_{n,n}(A)\) for the identity matrix.

**Definition 1.**
A **noncommutative space** is a quadruple \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) consisting of a unital associative ring \(A\), a scalar \(e\in\{0,1\}\subset A\), for each integer \(n\ge 0\) a preorder \(\preceq_{\mathrm{c}}\) on \(\bigsqcup_{p\ge 0} M_{p,n}(A)\), and for each integer \(p\ge 0\) a preorder \(\preceq_{\mathrm{r}}\) on \(\bigsqcup_{n\ge 0} M_{p,n}(A)\).

The two **principal examples** are defined as follows.

* **Example A (factorization at \(e=0\)).**
  For any unital associative ring \(A\), take \(e=0\), define \(\preceq_{\mathrm{c}}^{\mathrm{ex}}\) on \(\bigsqcup_{p\ge 0} M_{p,n}(A)\) by
  \[
   C\preceq_{\mathrm{c}}^{\mathrm{ex}} D
   \iff C=UD\text{ for some }U\in M_{p,r}(A)
   \qquad(C\in M_{p,n}(A),\ D\in M_{r,n}(A)),                           \tag{1}
  \]
  and define \(\preceq_{\mathrm{r}}^{\mathrm{ex}}\) on \(\bigsqcup_{n\ge 0} M_{p,n}(A)\) by
  \[
   C\preceq_{\mathrm{r}}^{\mathrm{ex}} D
   \iff C=DW\text{ for some }W\in M_{m,n}(A)
   \qquad(C\in M_{p,n}(A),\ D\in M_{p,m}(A)).                           \tag{2}
  \]
* **Example B (sums of Hermitian squares at \(e=1\)).**
  For any unital complex \(*\)-algebra \(A\), take \(e=1\), define \(\preceq_{\mathrm{c}}^{\mathrm{qu}}\) on \(\bigsqcup_{p\ge 0} M_{p,n}(A)\) by
  \[
   C\preceq_{\mathrm{c}}^{\mathrm{qu}} D
   \iff D^*D-C^*C=Z^*Z\text{ for some }s\ge 0\text{ and }Z\in M_{s,n}(A), \tag{3}
  \]
  and define \(\preceq_{\mathrm{r}}^{\mathrm{qu}}\) on \(\bigsqcup_{n\ge 0} M_{p,n}(A)\) by
  \[
   C\preceq_{\mathrm{r}}^{\mathrm{qu}} D
   \iff DD^*-CC^*=WW^*\text{ for some }s\ge 0\text{ and }W\in M_{p,s}(A). \tag{4}
  \]

### Bilateral valuations and the spectrum

Let \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) be a noncommutative space.
Set
\[
 \mathcal D_{\mathrm{L}}(A):=\bigsqcup_{p,n,k\ge 0}\bigl(M_{p,n}(A)\times M_{p,k}(A)\bigr),
 \qquad
 \mathcal D_{\mathrm{R}}(A):=\bigsqcup_{p,n,k\ge 0}\bigl(M_{n,p}(A)\times M_{k,p}(A)\bigr).
\]
For \((B,C)\in M_{p,n}(A)\times M_{p,k}(A)\) and \((B',C')\in M_{n,p}(A)\times M_{k,p}(A)\), define
\[
 D_{\mathrm{L}}(B,C):=\begin{pmatrix}-B&C\\ eI_n&0\end{pmatrix}\in M_{p+n,n+k}(A),
 \qquad
 D_{\mathrm{R}}(B',C'):=\begin{pmatrix}-B'&eI_n\\ C'&0\end{pmatrix}\in M_{n+k,p+n}(A). \tag{5}
\]

**Definition 2.**
A **valuation** on \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) is a pair \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) of functions \(V_{\mathrm{L}}\colon\mathcal D_{\mathrm{L}}(A)\rightarrow\mathbb R\) and \(V_{\mathrm{R}}\colon\mathcal D_{\mathrm{R}}(A)\rightarrow\mathbb R\) satisfying the following four conditions:

1. \(V_{\mathrm{L}}(\varnothing,1)=1\) for \(\varnothing\in M_{1,0}(A)\) and \(1\in M_{1,1}(A)\), and \(V_{\mathrm{R}}(\varnothing,1)=1\) for \(\varnothing\in M_{0,1}(A)\) and \(1\in M_{1,1}(A)\);
2. for all compatible matrices \(B,C,F,G,T,L\) over \(A\) and \(U\) over \(Z(A)\),
   \[
    D_{\mathrm{L}}(B,C)\begin{pmatrix}T&L\\0&I_k\end{pmatrix}
    \preceq_{\mathrm{c}}
    D_{\mathrm{L}}(F,G)\begin{pmatrix}I_m&0\\0&U\end{pmatrix}
    \quad\text{and}\quad U\preceq_{\mathrm{r}} I_\ell
    \quad\Longrightarrow\quad
    V_{\mathrm{L}}(B,C)\le V_{\mathrm{L}}(F,G),                         \tag{6}
   \]
   where \((B,C)\in M_{p,n}(A)\times M_{p,k}(A)\), \((F,G)\in M_{q,m}(A)\times M_{q,\ell}(A)\), \(T\in M_{n,m}(A)\), \(L\in M_{n,k}(A)\), and \(U\in M_{\ell,k}(Z(A))\), and
   \[
    \begin{pmatrix}T&0\\L&I_k\end{pmatrix}D_{\mathrm{R}}(B,C)
    \preceq_{\mathrm{r}}
    \begin{pmatrix}I_m&0\\0&U\end{pmatrix}D_{\mathrm{R}}(F,G)
    \quad\text{and}\quad U\preceq_{\mathrm{c}} I_\ell
    \quad\Longrightarrow\quad
    V_{\mathrm{R}}(B,C)\le V_{\mathrm{R}}(F,G),                         \tag{7}
   \]
   where \((B,C)\in M_{n,p}(A)\times M_{k,p}(A)\), \((F,G)\in M_{m,q}(A)\times M_{\ell,q}(A)\), \(T\in M_{m,n}(A)\), \(L\in M_{k,n}(A)\), and \(U\in M_{k,\ell}(Z(A))\);
3. for all integers \(p,n,k_1,k_2\ge 0\),
   \[
    V_{\mathrm{L}}\bigl(B,(C\ \,D)\bigr)
    =V_{\mathrm{L}}(B,C)+V_{\mathrm{L}}\bigl((B\ \,(1-e)C),D\bigr)
    \qquad\bigl(B\in M_{p,n}(A),\ C\in M_{p,k_1}(A),\ D\in M_{p,k_2}(A)\bigr), \tag{8}
   \]
   \[
    V_{\mathrm{R}}\Bigl(B,\binom{C}{D}\Bigr)
    =V_{\mathrm{R}}(B,C)+V_{\mathrm{R}}\Bigl(\binom{B}{(1-e)C},D\Bigr)
    \qquad\bigl(B\in M_{n,p}(A),\ C\in M_{k_1,p}(A),\ D\in M_{k_2,p}(A)\bigr); \tag{9}
   \]
4. for every integer \(n\ge 0\) and every \(M\in M_{n,n}(A)\),
   \[
    V_{\mathrm{L}}(\varnothing,I_n+M)-V_{\mathrm{L}}(\varnothing,M)
    =V_{\mathrm{R}}(\varnothing,I_n+M)-V_{\mathrm{R}}(\varnothing,M),   \tag{10}
   \]
   where \(\varnothing\) denotes the empty matrix in \(M_{n,0}(A)\) on the left-hand side and in \(M_{0,n}(A)\) on the right-hand side.

The **spectrum** \(\operatorname{Spec}(A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) is the set of all valuations on \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), equipped with the pointwise topology and pointwise partial order inherited from \(\mathbb R^{\mathcal D_{\mathrm{L}}(A)\sqcup\mathcal D_{\mathrm{R}}(A)}\).
Call a valuation **left bounded** if for every \(a\in A\) there is \(K_a<\infty\) such that \(V_{\mathrm{L}}(\varnothing,ax)\le K_a V_{\mathrm{L}}(\varnothing,x)\) for all \(x\in A\), and **right bounded** if for every \(a\in A\) there is \(K'_a<\infty\) such that \(V_{\mathrm{R}}(\varnothing,xa)\le K'_a V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in A\).

### Tracial valuations and the tracial spectrum

For any \(S\in M_{p,n}(A)\) over a noncommutative space \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), set
\[
 S_e^{\mathrm{c}}:=\binom{eI_n}{S}\in M_{n+p,n}(A),
 \qquad
 S_e^{\mathrm{r}}:=(eI_p\ \,S)\in M_{p,p+n}(A).                         \tag{11}
\]

**Definition 3.**
A **tracial valuation** on \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) is a function \(V\colon\operatorname{Mat}(A)\rightarrow\mathbb R\) satisfying the following four conditions:

1. \(V(M)=0\) for every zero matrix \(M\in\operatorname{Mat}(A)\), and \(V(1)=1\) for \(1\in M_{1,1}(A)\);
2. \(V(M\oplus N)=V(M)+V(N)\) for all \(M,N\in\operatorname{Mat}(A)\);
3. for all integers \(n,m\ge 0\), all \(S,C\in\bigsqcup_{p\ge 0} M_{p,n}(A)\), all \(T,D\in\bigsqcup_{r\ge 0} M_{r,m}(A)\), and every \(X\in M_{m,n}(A)\),
   \[
    C\preceq_{\mathrm{c}} DX\quad\text{and}\quad T_e^{\mathrm{c}} X\preceq_{\mathrm{c}} S_e^{\mathrm{c}}
    \quad\Longrightarrow\quad
    V\binom{S}{C}-V(S)\le V\binom{T}{D}-V(T);                           \tag{12}
   \]
4. for all integers \(p,q\ge 0\), all \(S,C\in\bigsqcup_{n\ge 0} M_{p,n}(A)\), all \(T,D\in\bigsqcup_{m\ge 0} M_{q,m}(A)\), and every \(Y\in M_{p,q}(A)\),
   \[
    C\preceq_{\mathrm{r}} YD\quad\text{and}\quad Y T_e^{\mathrm{r}}\preceq_{\mathrm{r}} S_e^{\mathrm{r}}
    \quad\Longrightarrow\quad
    V(S\ \,C)-V(S)\le V(T\ \,D)-V(T).                                   \tag{13}
   \]

The **tracial spectrum** \(\operatorname{Spec}_{\mathrm{tr}}(A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) is the set of all tracial valuations on \((A,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), equipped with the pointwise topology and pointwise partial order inherited from \(\mathbb R^{\operatorname{Mat}(A)}\).

### Recognition, symmetry and parameter rigidity

1. **Recognition of valuations in Example A.**
   For every unital associative ring \(A\), the valuations \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) on \((A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) are all left and right bounded (with \(K_a=K'_a=1\)) and are in affine homeomorphism (with the pointwise topologies) with the normalized Sylvester matrix ranks \(r\) on \(A\) via
   \[
    V_{\mathrm{L}}(B,C)=r(B\ \,C)-r(B),
    \qquad
    V_{\mathrm{R}}(B',C')=r\binom{B'}{C'}-r(B'),                        \tag{14}
   \]
   with inverse \(r(M)=V_{\mathrm{L}}(\varnothing,M)=V_{\mathrm{R}}(\varnothing,M)\) for every \(M\in\operatorname{Mat}(A)\).
   Under this bijection, the pointwise partial order \(r_1\le r_2\) on normalized Sylvester matrix ranks is given by pointwise comparison \(V_{\mathrm{L}}^{(1)}(\varnothing,M)\le V_{\mathrm{L}}^{(2)}(\varnothing,M)\) (equivalently \(V_{\mathrm{R}}^{(1)}(\varnothing,M)\le V_{\mathrm{R}}^{(2)}(\varnothing,M)\)) on empty-fitting evaluations, whereas the full pointwise partial order on \(\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) is discrete.
2. **Recognition of valuations in Example B.**
   Let \(A\) be a unital complex \(*\)-algebra.
   Every valuation \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) on \((A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) induces a single state \(\varphi\colon A\rightarrow\mathbb C\) satisfying both
   \[
    \varphi(x^*x)=V_{\mathrm{L}}(\varnothing,x)
    \quad\text{and}\quad
    \varphi(xx^*)=V_{\mathrm{R}}(\varnothing,x)
    \qquad(x\in A),                                                     \tag{15}
   \]
   and every state \(\varphi\) on \(A\) arises from a valuation satisfying \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\).
   A valuation is left bounded if and only if it is right bounded (with \(K'_a=K_{a^*}\)).
   The bounded valuations are in bijection with the states \(\varphi\) on \(A\) whose left GNS action is bounded for every element of \(A\); every bounded valuation satisfies \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\) and is uniquely given in the GNS cyclic representation \((H_\varphi,\pi_\varphi,\Omega_\varphi)\) of \(\varphi\) (with \(\langle\pi_\varphi(x)\Omega_\varphi,\pi_\varphi(y)\Omega_\varphi\rangle=\varphi(y^*x)\)) by
   \[
    V_{\mathrm{L}}(B,C)
    =\sum_{j=1}^k\bigl\langle\pi_\varphi(c_j)\Omega_\varphi,
      (I+\pi_\varphi(B)\pi_\varphi(B)^*)^{-1}\pi_\varphi(c_j)\Omega_\varphi\bigr\rangle, \tag{16}
   \]
   where \(c_1,\dots,c_k\in A^p\) are the columns of \(C\in M_{p,k}(A)\).
   At any fixed family of bounds \((K_a)_{a\in A}\) this bijection is an affine homeomorphism onto the corresponding space of states with the pointwise topology.
3. **Recognition of tracial valuations and equivalence with unilateral comparisons.**
   In Example A over any unital associative ring \(A\), conditions 1–3, conditions 1, 2 and 4, and conditions 1–4 of Definition 3 are equivalent, and \(\operatorname{Spec}_{\mathrm{tr}}(A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) is the space of all normalized Sylvester matrix ranks on \(A\).
   In Example B over any unital complex \(*\)-algebra \(A\):
   * a function \(V\colon\operatorname{Mat}(A)\rightarrow\mathbb R\) satisfies conditions 1–3 with a left bound \(V(ab)\le V(R_a b)\) (\(b\in A\)) for each \(a\in A\) and some \(R_a>0\) if and only if it satisfies conditions 1, 2 and 4 with a right bound \(V(ba)\le V(R'_a b)\) (\(b\in A\)) for each \(a\in A\) and some \(R'_a>0\), and in either case \(V(M^*)=V(M)\) for all \(M\in\operatorname{Mat}(A)\), so \(V\) is a tracial valuation corresponding bijectively as in [C1059](Yin_C_A1059_v1.md#recognition) to a tracial state \(\tau\) with bounded GNS action via \(V(C)=\mathrm t_n\log(I_n+C^*C)/\log 2=\mathrm t_p\log(I_p+CC^*)/\log 2\) for \(C\in M_{p,n}(A)\);
   * a function \(V\colon\operatorname{Mat}(A)\rightarrow\mathbb R\) satisfies conditions 1–3 and zero-scale continuity \(\lim_{s\downarrow 0}V(sM)=0\) (\(M\in\operatorname{Mat}(A)\)) if and only if it satisfies conditions 1, 2 and 4 and zero-scale continuity, and in either case \(V(M^*)=V(M)\) for all \(M\in\operatorname{Mat}(A)\), so \(V\) is a zero-scale-continuous tracial valuation corresponding bijectively (via [C1064](Yin_C_A1064_v1.md#the-extension-theorem) and [C1062](Yin_C_A1062_v1.md#recognition-with-inverses-of-positive-forms)) to a generated tracial affiliated representation \(\pi\colon A\rightarrow L^0(\mathcal M,\tau)\) with \(\tau\log^+|\pi(x)|<\infty\) for all \(x\in A\).
4. **Traciality criterion and non-tracial scalar obstruction.**
   For any valuation \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) in Example B, the induced state \(\varphi\) is tracial if and only if \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in M_{1,1}(A)\).
   Whenever \(\varphi\) is non-tracial, \(V_{\mathrm{L}}(\varnothing,x)\ne V_{\mathrm{R}}(\varnothing,x)\) for some \(x\in M_{1,1}(A)\), so no single real-valued function on \(M_{1,1}(A)\) agrees with both \(V_{\mathrm{L}}(\varnothing,\cdot)\) and \(V_{\mathrm{R}}(\varnothing,\cdot)\).
   Among bounded valuations in Example B, the condition \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in A\) holds if and only if \(V\) integrates to a bounded tracial valuation \(V_{\mathrm{tr}}\) (satisfying \(V_{\mathrm{tr}}(ab)\le V_{\mathrm{tr}}(R_a b)\) for each \(a\in A\) and some \(R_a>0\)) by
   \[
    V_{\mathrm{tr}}(C)=\frac{1}{\log 2}\int_0^1 V_{\mathrm{L}}(\sqrt t\,C,C)\,dt
    =\frac{1}{\log 2}\int_0^1 V_{\mathrm{R}}(\sqrt t\,C,C)\,dt,          \tag{17}
   \]
   which establishes an affine bijection between bounded valuations satisfying \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) (\(x\in A\)) and bounded tracial valuations.
5. **Pairing and scale rigidity.**
   * Over every unital associative ring \(A\), pairing \(e=1\) with the factorization preorders makes both spectra empty:
     \[
      \operatorname{Spec}(A,1,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})=\varnothing,
      \qquad
      \operatorname{Spec}_{\mathrm{tr}}(A,1,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})=\varnothing. \tag{18}
     \]
   * Over every unital complex \(*\)-algebra \(A\), pairing \(e=0\) with the Hermitian-square preorders forces scale invariance under nonzero complex scalars: every \(V\in\operatorname{Spec}_{\mathrm{tr}}(A,0,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) satisfies \(V(\lambda M)=V(M)\), and every \((V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) satisfies \(V_{\mathrm{L}}(\varnothing,\lambda M)=V_{\mathrm{L}}(\varnothing,M)\) and \(V_{\mathrm{R}}(\varnothing,\lambda M)=V_{\mathrm{R}}(\varnothing,M)\), for all \(\lambda\in\mathbb C\setminus\{0\}\) and \(M\in\operatorname{Mat}(A)\).
   * Replacing \(e=1\) in Example B by any positive real scalar \(e_0>0\) in (11)–(13), or in (5)–(7) and (10) while keeping the quadratic splitting rules \(V_{\mathrm{L}}(B,(C\ \,D))=V_{\mathrm{L}}(B,C)+V_{\mathrm{L}}(B,D)\) and \(V_{\mathrm{R}}(B,\binom{C}{D})=V_{\mathrm{R}}(B,C)+V_{\mathrm{R}}(B,D)\), produces spaces of tracial valuations and bilateral valuations that are affinely order-homeomorphic to those at \(e=1\) via \(W(M)=\frac{\log 2}{\log(1+e_0^{-2})}V(e_0^{-1}M)\) and \(W_{\mathrm{L}/\mathrm{R}}(B,C)=V_{\mathrm{L}/\mathrm{R}}(e_0^{-1}B,C)\).

## Argument

### Exact bilateral valuations over an arbitrary unital ring

Let \(A\) be any unital associative ring and take Example A (\(e=0\)).
Every \(U\in M_{\ell,k}(Z(A))\) satisfies \(U=I_\ell U\) and hence \(U\preceq_{\mathrm{r}}^{\mathrm{ex}} I_\ell\), while every \(U\in M_{k,\ell}(Z(A))\) satisfies \(U=U I_\ell\) and hence \(U\preceq_{\mathrm{c}}^{\mathrm{ex}} I_\ell\).
At \(e=0\) the bottom block rows of \(D_{\mathrm{L}}(B,C)\) and \(D_{\mathrm{L}}(F,G)\) vanish, so the column factorization in (6) holds if and only if there exists \(K_1\in M_{p,q}(A)\) such that
\[
 BT=K_1 F\quad\text{and}\quad C=BL+K_1 G U.                             \tag{19}
\]
Let \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) be a valuation on \((A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), and put \(r_{\mathrm{L}}(C):=V_{\mathrm{L}}(\varnothing,C)\) for \(C\in M_{p,k}(A)\) with \(\varnothing\in M_{p,0}(A)\).

Taking \(C=D=\varnothing\in M_{p,0}(A)\) in (8) gives \(V_{\mathrm{L}}(B,\varnothing)=0\) for every \(B\in M_{p,n}(A)\).
Comparing \((B,\varnothing)\) (\(k=0\)) on the left with any \((F,G)\) on the right via \(T=0_{n,m}\), \(L=\varnothing\in M_{n,0}(A)\), \(K_1=0_{p,q}\), and \(U=\varnothing\in M_{\ell,0}(Z(A))\) in (19) yields \(0\le V_{\mathrm{L}}(F,G)\).
Comparing \((B,0_{p,k})\) on the left with \((B,\varnothing)\) (\(\ell=0\)) on the right via \(T=I_n\), \(L=0_{n,k}\), \(K_1=I_p\), and \(U=\varnothing\in M_{0,k}(Z(A))\) in (19) yields \(V_{\mathrm{L}}(B,0_{p,k})\le 0\), hence \(V_{\mathrm{L}}(B,0_{p,k})=0\) and in particular \(r_{\mathrm{L}}(0_{p,k})=0\) for every zero or empty matrix.
Note that if \(A\) is the zero ring (\(1=0\) in \(M_{1,1}(A)\)), this contradicts condition 1 (\(r_{\mathrm{L}}(1)=1\)), matching the absence of normalized Sylvester ranks on the zero ring.

With \(B=\varnothing\in M_{p,0}(A)\), (8) at \(e=0\) gives \(r_{\mathrm{L}}(C\ \,D)=r_{\mathrm{L}}(C)+V_{\mathrm{L}}(C,D)\), so \(V_{\mathrm{L}}(B,C)=r_{\mathrm{L}}(B\ \,C)-r_{\mathrm{L}}(B)\) for all \((B,C)\in\mathcal D_{\mathrm{L}}(A)\).
Every permutation matrix \(U\in M_{k,k}(A)\) has entries in \(\{0,1\}\subseteq Z(A)\) and inverse in \(M_{k,k}(Z(A))\), so (19) with \(B=F=\varnothing\) and \(K_1=I_p\) gives \(r_{\mathrm{L}}(GU)=r_{\mathrm{L}}(G)\).
For any \(C\in M_{q,k}(A)\) and \(K_1\in M_{p,q}(A)\), taking \(B=\varnothing\), \(F=\varnothing\), \(G=C\), and \(U=I_k\in M_{k,k}(Z(A))\) in (19) gives \(r_{\mathrm{L}}(K_1 C)\le r_{\mathrm{L}}(C)\).
For any \(B\in M_{p,n}(A)\) and \(X\in M_{n,k}(A)\), comparing \((B,BX)\) with \((B,\varnothing)\) in (19) via \(T=I_n\), \(L=X\), \(K_1=I_p\), and \(U=\varnothing\in M_{0,k}(Z(A))\) gives \(V_{\mathrm{L}}(B,BX)\le 0\) and therefore \(V_{\mathrm{L}}(B,BX)=0\).
Thus \(r_{\mathrm{L}}(B)=r_{\mathrm{L}}(B\ \,BX)=r_{\mathrm{L}}(BX\ \,B)=r_{\mathrm{L}}(BX)+V_{\mathrm{L}}(BX,B)\ge r_{\mathrm{L}}(BX)\), which in particular proves left boundedness with \(K_a=1\).

Now let \(C_1\in M_{p_1,k_1}(A)\), \(C_2\in M_{p_2,k_2}(A)\), and \(H\in M_{p_1,k_2}(A)\).
By (8),
\[
 r_{\mathrm{L}}\begin{pmatrix}C_1&H\\0&C_2\end{pmatrix}
 =r_{\mathrm{L}}\binom{C_1}{0}+V_{\mathrm{L}}\Bigl(\binom{C_1}{0},\binom{H}{C_2}\Bigr).
\]
Since \(\binom{C_1}{0}=\binom{I_{p_1}}{0}C_1\) and \(C_1=(I_{p_1}\ \,0)\binom{C_1}{0}\), the left product bound gives \(r_{\mathrm{L}}\binom{C_1}{0}=r_{\mathrm{L}}(C_1)\).
Comparing \((\varnothing,C_2)\) on the left with \(\bigl(\binom{C_1}{0},\binom{H}{C_2}\bigr)\) on the right in (19) via \(T=\varnothing\in M_{0,k_1}(A)\), \(L=\varnothing\in M_{0,k_2}(A)\), \(K_1=(0_{p_2,p_1}\ \,I_{p_2})\), and \(U=I_{k_2}\) gives \(r_{\mathrm{L}}(C_2)\le V_{\mathrm{L}}\bigl(\binom{C_1}{0},\binom{H}{C_2}\bigr)\), proving the triangular inequality \(r_{\mathrm{L}}\begin{pmatrix}C_1&H\\0&C_2\end{pmatrix}\ge r_{\mathrm{L}}(C_1)+r_{\mathrm{L}}(C_2)\).
When \(H=0\), reversing the comparison via \(T=\varnothing\in M_{k_1,0}(A)\), \(L=0_{k_1,k_2}\), \(K_1=\binom{0_{p_1,p_2}}{I_{p_2}}\), and \(U=I_{k_2}\) gives \(V_{\mathrm{L}}\bigl(\binom{C_1}{0},\binom{0}{C_2}\bigr)\le r_{\mathrm{L}}(C_2)\), so \(r_{\mathrm{L}}(C_1\oplus C_2)=r_{\mathrm{L}}(C_1)+r_{\mathrm{L}}(C_2)\).
For \(X_1,X_2\in M_{p,k}(A)\), the factorization \(X_1+X_2=(I_p\ \,I_p)(X_1\oplus X_2)\binom{I_k}{I_k}\) gives \(r_{\mathrm{L}}(X_1+X_2)\le r_{\mathrm{L}}(X_1)+r_{\mathrm{L}}(X_2)\).
Together with \(r_{\mathrm{L}}(1)=1\), these are the [normalized Sylvester matrix rank axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) on \(A\).

Formal transposition \(M\mapsto M^{\mathsf T}\in M_{q,p}(A^{\mathrm{op}})\) identifies \(Z(A^{\mathrm{op}})\) with \(Z(A)\), swaps \(\preceq_{\mathrm{c}}^{\mathrm{ex}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{ex}}\), sends \(D_{\mathrm{R}}(B',C')^{\mathsf T}\) to \(D_{\mathrm{L}}((B')^{\mathsf T},(C')^{\mathsf T})\) over \(A^{\mathrm{op}}\), and turns (7) and (9) for \(V_{\mathrm{R}}\) into (6) and (8) over \(A^{\mathrm{op}}\).
Because the Sylvester axioms are invariant under transposition between \(A\) and \(A^{\mathrm{op}}\) (for the triangular inequality, \(\begin{pmatrix}X&H\\0&Y\end{pmatrix}^{\mathsf T}\) is conjugate by block-reversal permutation matrices over \(A\) to \(\begin{pmatrix}Y^{\mathsf T}&H^{\mathsf T}\\0&X^{\mathsf T}\end{pmatrix}\)), it follows that \(V_{\mathrm{R}}(B',C')=r_{\mathrm{R}}\binom{B'}{C'}-r_{\mathrm{R}}(B')\) for a unique normalized Sylvester rank \(r_{\mathrm{R}}\) on \(A\), with \(K'_a=1\).

To identify \(r_{\mathrm{L}}\) and \(r_{\mathrm{R}}\), let \(X\in M_{p,q}(A)\) be any matrix and put
\[
 M:=\begin{pmatrix}0_{p,p}&X\\0_{q,p}&0_{q,q}\end{pmatrix}\in M_{p+q,p+q}(A).
\]
Over \(A\), the unitriangular matrix \(I_{p+q}+M=\begin{pmatrix}I_p&X\\0&I_q\end{pmatrix}\) has two-sided inverse \(\begin{pmatrix}I_p&-X\\0&I_q\end{pmatrix}\), so every normalized Sylvester rank \(r\) on \(A\) satisfies \(r(I_{p+q}+M)=r(I_{p+q})=p+q\).
Moreover \(M=\binom{I_p}{0}X(0\ \,I_q)\) and \(X=(I_p\ \,0)M\binom{0}{I_q}\), so \(r(M)=r(X)\).
Applying (10) to \(M\) yields \((p+q)-r_{\mathrm{L}}(X)=(p+q)-r_{\mathrm{R}}(X)\), hence \(r_{\mathrm{L}}(X)=r_{\mathrm{R}}(X)\) for every \(X\in\operatorname{Mat}(A)\).

Conversely, let \(r\) be any normalized Sylvester matrix rank on \(A\) and define \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) by (14).
Conditions 1, 3, and 4 hold directly, both sides of (10) being \(r(I_n+M)-r(M)\).
Condition (6) follows from (19) by the exact block calculation in [C1068](Yin_C_A1068_v1.md#exact-observation), which uses only the Sylvester axioms over \(A\) and holds for every compatible rectangular \(U\) over \(A\), hence in particular for \(U\) over \(Z(A)\); transposition to \(A^{\mathrm{op}}\) gives (7).
Affineness and bicontinuity in the pointwise topologies follow immediately from (14) and \(r(M)=V_{\mathrm{L}}(\varnothing,M)=V_{\mathrm{R}}(\varnothing,M)\), which also identifies \(r_1\le r_2\) with pointwise order on empty-fitting evaluations.
For any \(M\in M_{p,n}(A)\), the factorizations \(I_p=(M\ \,I_p)\binom{0_{n,p}}{I_p}\) and \((M\ \,I_p)=I_p(M\ \,I_p)\) give \(r(M\ \,I_p)=r(I_p)=p\) and hence \(V_{\mathrm{L}}(M,I_p)=p-r(M)\); therefore \(V^{(1)}\le V^{(2)}\) pointwise on \(\mathcal D_{\mathrm{L}}(A)\sqcup\mathcal D_{\mathrm{R}}(A)\) forces both \(r_1(M)\le r_2(M)\) and \(p-r_1(M)\le p-r_2(M)\) for every \(M\in\operatorname{Mat}(A)\), so \(r_1=r_2\) and the pointwise partial order on \(\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) is discrete.

### Quadratic bilateral valuations and central contractions

Let \(A\) be a unital complex \(*\)-algebra and take Example B (\(e=1\)).
First let \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) be any valuation on \((A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\).
Let us check that zero fitting columns do not affect \(V_{\mathrm{L}}\): for \(B\in M_{p,n}(A)\), \(D\in M_{p,k_2}(A)\), and \(k_1\ge 0\), comparing \(((B\ \,0_{p,k_1}),D)\) with \((B,D)\) via \(T=\binom{I_n}{0_{k_1,n}}\), \(L=0\), and \(U=I_{k_2}\) gives equal Gram matrices on the two sides of (6), while reversing the comparison via \(T=(I_n\ \,0_{n,k_1})\), \(L=0\), and \(U=I_{k_2}\) leaves the Hermitian square \(Z^*Z\) with \(Z=(0_{k_1,n}\ \,I_{k_1}\ \,0_{k_1,k_2})\).
Thus \(V_{\mathrm{L}}((B\ \,0_{p,k_1}),D)=V_{\mathrm{L}}(B,D)\), so (8) at \(e=1\) becomes \(V_{\mathrm{L}}(B,(C\ \,D))=V_{\mathrm{L}}(B,C)+V_{\mathrm{L}}(B,D)\).
If \(U_0\in M_{\ell,k}(\mathbb C)\) has operator norm at most \(1\), then \(I_\ell-U_0 U_0^*=W_0 W_0^*\) for \(W_0=(I_\ell-U_0 U_0^*)^{1/2}\in M_{\ell,\ell}(\mathbb C)\), so its image \(U\in M_{\ell,k}(\mathbb C\cdot 1_A)\subseteq M_{\ell,k}(Z(A))\) satisfies \(U\preceq_{\mathrm{r}}^{\mathrm{qu}} I_\ell\).
If \(A\) is the zero algebra (\(1_A=0_A\)), then \(V_{\mathrm{L}}(\varnothing,(0\ \,0))=2V_{\mathrm{L}}(\varnothing,0)\) by splitting, whereas comparing \((\varnothing,(0\ \,0))\) with \((\varnothing,0)\) via \(U=(0\ \,0)\in M_{1,2}(Z(A))\) and comparing \((\varnothing,0)\) with \((\varnothing,(0\ \,0))\) via \(U=\binom{1}{0}\in M_{2,1}(Z(A))\) (with \(I_2-UU^*=\binom{0}{1}\binom{0}{1}^*\)) gives \(V_{\mathrm{L}}(\varnothing,(0\ \,0))=V_{\mathrm{L}}(\varnothing,0)\) and hence \(V_{\mathrm{L}}(\varnothing,0)=0\ne 1\), contradicting condition 1; thus we may assume \(1_A\ne 0_A\), so \(\mathbb C\hookrightarrow Z(A)\).

Observe also that \(Z(A)\) is \(*\)-invariant (\(u^*a=(a^*u)^*=(ua^*)^*=au^*\) for \(u\in Z(A)\) and \(a\in A\)), that \(X\preceq_{\mathrm{c}}^{\mathrm{qu}} Y\) holds if and only if \(X^*\preceq_{\mathrm{r}}^{\mathrm{qu}} Y^*\), and that \(D_{\mathrm{L}}(B,C)^*=D_{\mathrm{R}}(B^*,C^*)\).
Hence \(\widetilde V_{\mathrm{L}}(B,C):=V_{\mathrm{R}}(B^*,C^*)\) satisfies the exact same left conditions (1), (6), and (8) as \(V_{\mathrm{L}}\).
By [C1068](Yin_C_A1068_v1.md#quadratic-observation) (using state recovery in [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost), which requires no boundedness assumption), there exist unique states \(\varphi_{\mathrm{L}}\) and \(\varphi_{\mathrm{R}}\) on \(A\) such that \(\varphi_{\mathrm{L}}(x^*x)=V_{\mathrm{L}}(\varnothing,x)\) and \(\varphi_{\mathrm{R}}(y^*y)=\widetilde V_{\mathrm{L}}(\varnothing,y)=V_{\mathrm{R}}(\varnothing,y^*)\) for all \(x,y\in A\); setting \(y=x^*\) gives \(\varphi_{\mathrm{R}}(xx^*)=V_{\mathrm{R}}(\varnothing,x)\).
Evaluating (10) at \(n=1\) on \(M\in A\) gives
\[
 \bigl(1+\varphi_{\mathrm{L}}(M)+\varphi_{\mathrm{L}}(M^*)\bigr)
 =V_{\mathrm{L}}(\varnothing,1+M)-V_{\mathrm{L}}(\varnothing,M)
 =V_{\mathrm{R}}(\varnothing,1+M)-V_{\mathrm{R}}(\varnothing,M)
 =\bigl(1+\varphi_{\mathrm{R}}(M)+\varphi_{\mathrm{R}}(M^*)\bigr).
\]
Testing selfadjoint elements \(M=a=a^*\) shows that \(\varphi_{\mathrm{L}}\) and \(\varphi_{\mathrm{R}}\) agree on the selfadjoint part of \(A\), hence \(\varphi_{\mathrm{L}}=\varphi_{\mathrm{R}}=:\varphi\) on all of \(A\) by complex linearity, establishing (15).

Using (15), the left bound \(V_{\mathrm{L}}(\varnothing,ax)\le K_a V_{\mathrm{L}}(\varnothing,x)\) reads \(\varphi(x^*a^*ax)\le K_a\varphi(x^*x)\) (\(x\in A\)), whereas the right bound \(V_{\mathrm{R}}(\varnothing,yb)\le K'_b V_{\mathrm{R}}(\varnothing,y)\) reads \(\varphi(ybb^*y^*)\le K'_b\varphi(yy^*)\) (\(y\in A\)).
Substituting \(y=x^*\) and \(b=a^*\) shows that left boundedness and right boundedness are equivalent, with \(K'_b=K_{b^*}\).
When this bound holds, [C1068](Yin_C_A1068_v1.md#recognition) shows that \(V_{\mathrm{L}}\) is uniquely determined by \(\varphi\) through (16), and the same uniqueness applied to \(\widetilde V_{\mathrm{L}}\) (which has the same state \(\varphi\)) forces \(\widetilde V_{\mathrm{L}}=V_{\mathrm{L}}\), that is, \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\).

Conversely, let \(\varphi\) be an arbitrary state on \(A\).
Form the GNS Hilbert space \(H_\varphi\) by completing \(A/N_\varphi\), where \(N_\varphi:=\{x\in A\mid\varphi(x^*x)=0\}\) is a left ideal of \(A\) by Cauchy–Schwarz, with inner product \(\langle[x],[y]\rangle:=\varphi(y^*x)\) and cyclic vector \(\Omega_\varphi:=[1]\).
Following [C1068 (7)](Yin_C_A1068_v1.md#quadratic-observation), define \(V_{\mathrm{L}}\colon\mathcal D_{\mathrm{L}}(A)\rightarrow\mathbb R\) for \(B\in M_{p,n}(A)\) and \(C=(c_1\ \,\cdots\ \,c_k)\in M_{p,k}(A)\) by
\[
 V_{\mathrm{L}}(B,C)
 :=\sum_{r=1}^k\inf_{z\in A^n}\bigl(\|(c_r-Bz)\Omega_\varphi\|_{H_\varphi^p}^2+\|z\Omega_\varphi\|_{H_\varphi^n}^2\bigr), \tag{20}
\]
and set \(V_{\mathrm{R}}(B',C'):=V_{\mathrm{L}}((B')^*,(C')^*)\) for \((B',C')\in\mathcal D_{\mathrm{R}}(A)\).
Condition 1 and the splitting rules (8)–(9) hold immediately.
For (10), when the fitting matrix is empty (\(n=0\) fitting columns in \(V_{\mathrm{L}}(\varnothing,K)\) for \(K=(k_{ij})\in M_{m,m}(A)\)), \(A^0=\{0\}\) reduces (20) to \(\sum_{i,j=1}^m\varphi(k_{ij}^*k_{ij})=(\operatorname{Tr}_m\otimes\varphi)(K^*K)\), while \(V_{\mathrm{R}}(\varnothing,K)=(\operatorname{Tr}_m\otimes\varphi)(KK^*)\).
For any \(M\in M_{m,m}(A)\),
\[
 (I_m+M^*)(I_m+M)-M^*M = I_m+M+M^* = (I_m+M)(I_m+M^*)-MM^*,
\]
so applying \(\operatorname{Tr}_m\otimes\varphi\) gives equality in (10) for every \(m\ge 0\) and every state \(\varphi\).

It remains to verify (6) (and hence (7) by applying \(*\)) for all \(U=(U_{sr})\in M_{\ell,k}(Z(A))\) satisfying \(U\preceq_{\mathrm{r}}^{\mathrm{qu}} I_\ell\), meaning \(I_\ell-UU^*=WW^*\) for some \(W=(W_{sj})\in M_{\ell,s_0}(A)\), without assuming boundedness of \(\varphi\) on \(A\).
Because \(U_{sr}\in Z(A)\) and \(Z(A)\) is \(*\)-invariant, \(U_{sr}\) and \(U_{sr}^*\) commute with every element of \(A\); in particular \(U_{sr}U_{sr}^*=U_{sr}^*U_{sr}\).
For each \(1\le s\le\ell\) and any \(y\in A\), multiplying the \((s,s)\) entry \(1-\sum_{r=1}^k U_{sr}U_{sr}^*=\sum_{j=1}^{s_0} W_{sj}W_{sj}^*\) on the left by \(y^*\) and on the right by \(y\) gives
\[
 y^*y-\sum_{r=1}^k(U_{sr}y)^*(U_{sr}y)
 =\sum_{j=1}^{s_0}(W_{sj}^*y)^*(W_{sj}^*y),
\]
and applying \(\varphi\) yields \(\|[U_{sr}y]\|_{H_\varphi}^2\le\|[y]\|_{H_\varphi}^2\) (and likewise \(\|[U_{sr}^*y]\|_{H_\varphi}^2\le\|[y]\|_{H_\varphi}^2\)).
Hence left multiplication by each \(U_{sr}\) induces a bounded normal contraction \(\pi(U_{sr})\in\mathcal B(H_\varphi)\) with \(\pi(U_{sr})^*=\pi(U_{sr}^*)\), and the commuting family \(\{I_{H_\varphi},\pi(U_{sr}),\pi(U_{sr})^*\}\) generates a commutative unital \(C^*\)-subalgebra \(\mathcal Z\subseteq\mathcal B(H_\varphi)\).
For any \(\xi=([y_1],\dots,[y_\ell])^{\mathsf T}\in(A/N_\varphi)^\ell\), centrality of \(U_{sr}\) gives
\[
 \|\xi\|_{H_\varphi^\ell}^2-\|\pi(U)^*\xi\|_{H_\varphi^k}^2
 =\sum_{s,s'=1}^\ell\varphi\bigl(y_s^*(I_\ell-UU^*)_{s,s'}y_{s'}\bigr)
 =\sum_{j=1}^{s_0}\Bigl\|\sum_{s=1}^\ell[W_{sj}^*y_s]\Bigr\|_{H_\varphi}^2\ge 0.
\]
By density of \((A/N_\varphi)^\ell\) in \(H_\varphi^\ell\), the operator \(X:=\pi(U)\pi(U)^*\in M_\ell(\mathcal Z)\subseteq\mathcal B(H_\varphi^\ell)\) satisfies \(0\le X\le I_\ell\).
The scalar binomial series \((1-t)^{1/2}=1-\sum_{d=1}^\infty|\binom{1/2}{d}|t^d\) converges uniformly on \([0,1]\), so evaluating it on \(X\) yields \(R=(R_{ms})_{m,s=1}^\ell\in M_\ell(\mathcal Z)\) with \(I_\ell-\pi(U)\pi(U)^*=R^*R\).
Because the entries of \(R\) lie in the commutative algebra \(\mathcal Z\), setting \((\widetilde R)_{m,s}:=R_{ms}^*\in\mathcal Z\) gives
\[
 \delta_{s,s'}I_{H_\varphi}-\sum_{r=1}^k\pi(U_{sr})^*\pi(U_{s'r})
 =(R^*R)_{s',s}
 =\sum_{m=1}^\ell R_{ms'}^* R_{ms}
 =\sum_{m=1}^\ell R_{ms}R_{ms'}^*
 =(\widetilde R^*\widetilde R)_{s,s'}.                                  \tag{21}
\]
Now assume the premise of (6), with \(D_{\mathrm{L}}(F,G)\begin{pmatrix}I_m&0\\0&U\end{pmatrix}\) dominating \(D_{\mathrm{L}}(B,C)\begin{pmatrix}T&L\\0&I_k\end{pmatrix}\) in \(\preceq_{\mathrm{c}}^{\mathrm{qu}}\).
Testing the Hermitian-square difference on \(\binom{y}{e_r}\in A^{m+k}\) for each standard basis vector \(e_r\in A^k\) and arbitrary \(y\in A^m\) (which produces the left fitting vector \(z_r:=Ty+L_r\in A^n\)) and applying \(\varphi\) gives
\[
 V_{\mathrm{L}}(B,C)
 \le\sum_{r=1}^k\inf_{y\in A^m}\bigl(\|((GU)_r-Fy)\Omega_\varphi\|_{H_\varphi^q}^2+\|y\Omega_\varphi\|_{H_\varphi^m}^2\bigr)
 =\sum_{r=1}^k\bigl\|P_F^\perp\bigl(((GU)_r\Omega_\varphi,0)\bigr)\bigr\|_{H_\varphi^{q+m}}^2,
\]
where \(P_F^\perp\in\mathcal B(H_\varphi^{q+m})\) is the orthogonal projection onto the orthogonal complement of the closure \(\mathcal S_F\) of \(\{(Fy\Omega_\varphi,y\Omega_\varphi)\mid y\in A^m\}\).
Because \(u\in Z(A)\) commutes with every entry of \(F\), \((\pi(u)\otimes I_{q+m})(Fy\Omega_\varphi,y\Omega_\varphi)=(F(uy)\Omega_\varphi,(uy)\Omega_\varphi)\) for all \(y\in A^m\); applying this to \(u=U_{sr}\) and \(u=U_{sr}^*\) shows that \(\pi(U_{sr})\otimes I_{q+m}\) commutes with \(P_F^\perp\).
Putting \(\eta_s:=P_F^\perp(g_s\Omega_\varphi,0)\in H_\varphi^{q+m}\) for the columns \(g_1,\dots,g_\ell\) of \(G\), we obtain \(P_F^\perp(((GU)_r\Omega_\varphi,0))=\sum_{s=1}^\ell(\pi(U_{sr})\otimes I_{q+m})\eta_s\), and applying (21) tensored with \(I_{q+m}\) to \(\eta=(\eta_1,\dots,\eta_\ell)^{\mathsf T}\) yields
\[
 V_{\mathrm{L}}(B,C)
 \le\sum_{r=1}^k\Bigl\|\sum_{s=1}^\ell(\pi(U_{sr})\otimes I_{q+m})\eta_s\Bigr\|_{H_\varphi^{q+m}}^2
 =\sum_{s=1}^\ell\|\eta_s\|_{H_\varphi^{q+m}}^2-\bigl\|(\widetilde R\otimes I_{q+m})\eta\bigr\|^2
 \le\sum_{s=1}^\ell\|\eta_s\|_{H_\varphi^{q+m}}^2
 =V_{\mathrm{L}}(F,G).
\]
This proves (6) for every state \(\varphi\); when \(\varphi\) has bounded left GNS action, (20) reduces to (16) by density, and fixed-bound affineness and bicontinuity follow from [C1068](Yin_C_A1068_v1.md#recognition) since \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\) is continuous in \(V_{\mathrm{L}}\).

### Tracial valuations and unilateral equivalence

In Example A over any unital associative ring \(A\), conditions 1–3 of Definition 3 are verbatim the exact axioms of [C1059](Yin_C_A1059_v1.md#recognition), which hold if and only if \(V\) is a normalized Sylvester matrix rank on \(A\).
Under formal transposition \(M\mapsto M^{\mathsf T}\) between \(A\) and \(A^{\mathrm{op}}\), \((S_0^{\mathrm{r}})^{\mathsf T}=(S^{\mathsf T})_0^{\mathrm{c}}\), \((YT_0^{\mathrm{r}})^{\mathsf T}=(T^{\mathsf T})_0^{\mathrm{c}}\cdot_{\mathrm{op}} Y^{\mathsf T}\), and \(C\preceq_{\mathrm{r}}^{\mathrm{ex}} YD\) over \(A\) is equivalent to \(C^{\mathsf T}\preceq_{\mathrm{c}}^{\mathrm{ex}} D^{\mathsf T}\cdot_{\mathrm{op}} Y^{\mathsf T}\) over \(A^{\mathrm{op}}\).
Thus \(V\) satisfies conditions 1, 2, and 4 on \(A\) if and only if \(M'\mapsto V((M')^{\mathsf T})\) satisfies conditions 1–3 on \(A^{\mathrm{op}}\), that is, if and only if \(V\) is a normalized Sylvester rank on \(A\).

In Example B over any unital complex \(*\)-algebra \(A\), matrix adjoint \(M\mapsto M^*\) satisfies \((S_1^{\mathrm{r}})^*=(S^*)_1^{\mathrm{c}}\), \((YT_1^{\mathrm{r}})^*=(T^*)_1^{\mathrm{c}}Y^*\), \((S\ \,C)^*=\binom{S^*}{C^*}\), and \(C\preceq_{\mathrm{r}}^{\mathrm{qu}} YD\iff C^*\preceq_{\mathrm{c}}^{\mathrm{qu}} D^*Y^*\).
Consequently \(V\colon\operatorname{Mat}(A)\rightarrow\mathbb R\) satisfies conditions 1, 2, and 4 if and only if \(V^*(M):=V(M^*)\) satisfies conditions 1–3; moreover, since \(V(ba)=V((a^*b^*)^*)=V^*(a^*b^*)\) and \(V(R'_a b)=V^*(R'_a b^*)\) for real \(R'_a>0\), \(V\) satisfies a right bound \(V(ba)\le V(R'_a b)\) (\(b\in A\)) for each \(a\in A\) if and only if \(V^*\) satisfies the left bound \(V^*(a^*b^*)\le V^*(R'_a b^*)\) (taking \(R_{a^*}=R'_a\) as \(b^*\) ranges over \(A\)), and \(V\) is continuous at scale zero if and only if \(V^*\) is.
It therefore suffices to check that \(V(C^*)=V(C)\) for every \(C\in M_{p,n}(A)\) whenever \(V\) satisfies conditions 1–3 together with either left boundedness or zero-scale continuity.

In the left-bounded case, [C1059](Yin_C_A1059_v1.md#recognition) gives \(V(C)=\mathrm t_n\log(I_n+\pi(C)^*\pi(C))/\log 2\) in the generated tracial von Neumann algebra \((\mathcal M,\tau)\); in the zero-scale-continuous case, [C1064](Yin_C_A1064_v1.md#the-extension-theorem) extends \(V\) uniquely to a zero-scale-continuous point \(\widetilde V\) on the universal localization \(A_\infty\) where every \(I+Y^*Y\) is invertible, and [C1062](Yin_C_A1062_v1.md#recognition-with-inverses-of-positive-forms) gives the same formula for affiliated images.
In fact, directly on \(A_\infty\) for any zero-scale-continuous point \(\widetilde V\) (which includes every bounded point since \(\lim_{s\downarrow 0}V(sC)=0\)), the algebraic selfadjoint idempotent \(\Pi=\binom{I_n}{\sqrt s\,C}J_s(I_n\ \,\sqrt s\,C^*)\in M_{n+p}(B)\) of [C1062](Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph) over the bounded subalgebra \(B\subseteq A_\infty\), with \(J_s=(I_n+sC^*C)^{-1}\) and \(K_s=(I_p+sCC^*)^{-1}\), has upper-left block \(J_s\) and lower-right block \(I_p-K_s\), and satisfies \(\theta_{n+p}(\Pi)=n\) for the summed tracial functional \(\theta_{n+p}=\mathrm t_{n+p}\circ\pi_B\).
Hence \(n=\theta_n(J_s)+p-\theta_p(K_s)\), so \((n-\theta_n(J_s))/s=(p-\theta_p(K_s))/s\) for all \(s>0\).
Integrating over \(s\) as in [C1062 (5)–(6)](Yin_C_A1062_v1.md#the-spectral-measure-at-the-denominator) yields \(\widetilde V(C)=\widetilde V(C^*)\) and therefore \(V(C)=V(C^*)\).

### Traciality test and non-tracial obstruction

Let \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) be a valuation in Example B with induced state \(\varphi\) satisfying (15).
If \(\varphi\) is tracial, \(\varphi(x^*x)=\varphi(xx^*)\) and hence \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in A\).
Conversely, assume \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\), so \(\varphi(x^*x)=\varphi(xx^*)\), for all \(x\in A\).
For any \(u,v\in A\), the polarization identities
\[
 \sum_{r=0}^3\mathrm i^r(u+\mathrm i^r v)^*(u+\mathrm i^r v)=4v^*u,
 \qquad
 \sum_{r=0}^3\mathrm i^r(u+\mathrm i^r v)(u+\mathrm i^r v)^*=4uv^*
\]
imply \(\varphi(v^*u)=\varphi(uv^*)\); setting \(b=v^*\) gives \(\varphi(bu)=\varphi(ub)\) for all \(b,u\in A\), so \(\varphi\) is tracial.
In particular, when \(\varphi\) is non-tracial there exists \(x\in A\) with \(V_{\mathrm{L}}(\varnothing,x)=\varphi(x^*x)\ne\varphi(xx^*)=V_{\mathrm{R}}(\varnothing,x)\).

Now let \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) be a bounded valuation in Example B with induced bounded-GNS state \(\varphi\).
If \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in A\), then \(\varphi\) is a bounded-GNS tracial state, so [C1068 (5)](Yin_C_A1068_v1.md#when-a-single-potential-suffices) shows that the first integral in (17) defines the unique bounded tracial valuation \(V_{\mathrm{tr}}(C)=\mathrm t_p\log(I_p+CC^*)/\log 2=\mathrm t_n\log(I_n+C^*C)/\log 2\) (which satisfies \(V_{\mathrm{tr}}(ab)\le V_{\mathrm{tr}}(R_a b)\) with \(R_a=\|\pi_\varphi(a)\|\) and recovers \(V_{\mathrm{L}}\) by differentiation at zero); since \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\) and \(V_{\mathrm{tr}}(C^*)=V_{\mathrm{tr}}(C)\), the second integral in (17) equals \(V_{\mathrm{tr}}(C^*)=V_{\mathrm{tr}}(C)\) as well.
Conversely, suppose \(V_{\mathrm{tr}}\) in (17) is a bounded tracial valuation, with associated bounded-GNS tracial state \(\tau\) from [C1059 (4)](Yin_C_A1059_v1.md#recognition).
For any \(x\in A\) and \(h>0\), (16) gives
\[
 \frac{\log 2}{h}\,V_{\mathrm{tr}}(\sqrt h\,x)
 =\frac{1}{h}\int_0^1 V_{\mathrm{L}}(\sqrt{th}\,x,\sqrt h\,x)\,dt
 =\int_0^1\bigl\langle\pi_\varphi(x)\Omega_\varphi,(I+th\,\pi_\varphi(x)\pi_\varphi(x)^*)^{-1}\pi_\varphi(x)\Omega_\varphi\bigr\rangle\,dt.
\]
Because \(\pi_\varphi(x)\in\mathcal B(H_\varphi)\) is bounded, \((I+th\,\pi_\varphi(x)\pi_\varphi(x)^*)^{-1}\rightarrow I\) in operator norm uniformly on \(t\in[0,1]\) as \(h\downarrow 0\), so the right-hand side converges to \(\langle\pi_\varphi(x)\Omega_\varphi,\pi_\varphi(x)\Omega_\varphi\rangle=\varphi(x^*x)\), while the left-hand side converges to \(\tau(x^*x)\) by [C1059 (4)](Yin_C_A1059_v1.md#recognition) (and the same differentiation applied to the second integral in (17) via \(V_{\mathrm{R}}(B',C')=V_{\mathrm{L}}((B')^*,(C')^*)\) converges to \(\varphi(xx^*)\)).
Thus \(\varphi(x^*x)=\tau(x^*x)=\varphi(xx^*)\) for every \(x\in A\), whence \(V_{\mathrm{L}}(\varnothing,x)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in A\) and \(\varphi=\tau\) is tracial, completing the affine bijection.

### Pairing and scale rigidity

First let \(A\) be any unital associative ring and pair \(e=1\) with \((\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\).
Suppose \(V\in\operatorname{Spec}_{\mathrm{tr}}(A,1,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\).
In (12) at \(n=m=1\), taking \(S=\varnothing\in M_{0,1}(A)\), \(C=T=D=X=1\in M_{1,1}(A)\) gives \(C=1\cdot DX\) and \(T_1^{\mathrm{c}}X=\binom{1}{1}=\binom{1}{1}S_1^{\mathrm{c}}\) (as \(S_1^{\mathrm{c}}=(1)\)), so \(1=V(1)-V(\varnothing)\le V\binom{1}{1}-V(1)\), whence \(V\binom{1}{1}\ge 2\); taking instead \(S=T=\varnothing\in M_{0,1}(A)\), \(C=\binom{1}{1}\), and \(D=X=1\) gives \(C=\binom{1}{1}DX\) and \(T_1^{\mathrm{c}}X=(1)=S_1^{\mathrm{c}}\), so \(V\binom{1}{1}\le V(1)=1\), a contradiction.
Suppose instead \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(A,1,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\).
By condition 1 and (8) at \(e=1\) (\(1-e=0\)) applied to \(B=\varnothing\in M_{1,0}(A)\) and \(C=D=1\in M_{1,1}(A)\),
\[
 V_{\mathrm{L}}\bigl(\varnothing,(1\ \,1)\bigr)
 =V_{\mathrm{L}}(\varnothing,1)+V_{\mathrm{L}}(0_{1,1},1)
 =1+V_{\mathrm{L}}(0_{1,1},1).
\]
In (6), comparing \((\varnothing,1)\) (\(n=0,k=1\)) on the left with \((0_{1,1},1)\) (\(m=1,\ell=1\)) on the right via \(T=\varnothing\in M_{0,1}(A)\), \(L=\varnothing\in M_{0,1}(A)\), and \(U=1\in M_{1,1}(Z(A))\) gives left product \((0\ \,1)=(1\ \,0)\begin{pmatrix}0&1\\1&0\end{pmatrix}\) factoring through \(D_{\mathrm{L}}(0_{1,1},1)\), so \(1=V_{\mathrm{L}}(\varnothing,1)\le V_{\mathrm{L}}(0_{1,1},1)\) and hence \(V_{\mathrm{L}}(\varnothing,(1\ \,1))\ge 2\).
On the other hand, comparing \((\varnothing,(1\ \,1))\) (\(n=0,k=2\)) on the left with \((\varnothing,1)\) (\(m=0,\ell=1\)) on the right via \(T=\varnothing\in M_{0,0}(A)\), \(L=\varnothing\in M_{0,2}(A)\), and \(U=(1\ \,1)\in M_{1,2}(Z(A))\) (which satisfies \(U=I_1 U\preceq_{\mathrm{r}}^{\mathrm{ex}} I_1\)) gives identical products \((1\ \,1)\in M_{1,2}(A)\) on both sides, so \(V_{\mathrm{L}}(\varnothing,(1\ \,1))\le V_{\mathrm{L}}(\varnothing,1)=1\), again a contradiction.
This proves (18).

Next let \(A\) be any unital complex \(*\)-algebra and pair \(e=0\) with \((\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\).
For any \(V\in\operatorname{Spec}_{\mathrm{tr}}(A,0,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), \(M\in M_{p,n}(A)\), and \(\lambda\in\mathbb C\setminus\{0\}\), taking \(S=T=\varnothing\in M_{0,n}(A)\), \(C=\lambda M\), \(D=M\), and \(X=\lambda I_n\) in (12) gives \(C=DX\) and \(T_0^{\mathrm{c}}X=0_{n,n}=S_0^{\mathrm{c}}\), so \(V(\lambda M)\le V(M)\); replacing \((M,\lambda)\) by \((\lambda M,\lambda^{-1})\) gives \(V(\lambda M)=V(M)\).
For any \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), splitting an empty mark gives \(V_{\mathrm{L}}(B,\varnothing)=0\), and comparing \((B,\varnothing)\) (\(k=0\)) with \((F,G)\) via \(T=0_{n,m}\), \(L=\varnothing\), and \(U=\varnothing\in M_{\ell,0}(Z(A))\) gives \(0\le V_{\mathrm{L}}(F,G)\).
Comparing \((\lambda M,M)\) on the left with \((\varnothing,\varnothing)\) (\(q=m=\ell=0\)) on the right via \(T=\varnothing\in M_{n,0}(A)\), \(L=\lambda^{-1}I_n\), and \(U=\varnothing\in M_{0,n}(Z(A))\) produces \(0_{p+n,n}\) on the left and \(\varnothing\in M_{0,n}(A)\) on the right, both having Gram matrix \(0_{n,n}\), so \(0\le V_{\mathrm{L}}(\lambda M,M)\le 0\); replacing \((M,\lambda)\) by \((\lambda M,\lambda^{-1})\) likewise gives \(V_{\mathrm{L}}(M,\lambda M)=0\).
By (8) at \(e=0\) (\(1-e=1\)) and invariance under the unitary block-swap matrix \(U=\begin{pmatrix}0&I_n\\ I_n&0\end{pmatrix}\in M_{2n,2n}(Z(A))\),
\[
 V_{\mathrm{L}}(\varnothing,\lambda M)
 =V_{\mathrm{L}}(\varnothing,\lambda M)+V_{\mathrm{L}}(\lambda M,M)
 =V_{\mathrm{L}}\bigl(\varnothing,(\lambda M\ \,M)\bigr)
 =V_{\mathrm{L}}\bigl(\varnothing,(M\ \,\lambda M)\bigr)
 =V_{\mathrm{L}}(\varnothing,M)+V_{\mathrm{L}}(M,\lambda M)
 =V_{\mathrm{L}}(\varnothing,M),
\]
and applying \(*\) gives \(V_{\mathrm{R}}(\varnothing,\lambda M)=V_{\mathrm{R}}(\varnothing,M)\).

Finally, let \(e_0>0\) be a positive real scalar in Example B.
Because \(C\preceq_{\mathrm{c}}^{\mathrm{qu}} D\iff e_0^{-1}C\preceq_{\mathrm{c}}^{\mathrm{qu}} e_0^{-1}D\) and \(\binom{e_0 I_n}{S}=e_0\binom{I_n}{e_0^{-1}S}\) (and similarly for \(\preceq_{\mathrm{r}}^{\mathrm{qu}}\)), a function \(W\colon\operatorname{Mat}(A)\rightarrow\mathbb R\) satisfies zero on zero maps, direct-sum additivity, and (12)–(13) with \(e_0\) in place of \(e=1\) if and only if \(W_1(M):=W(e_0 M)\) satisfies zero on zero maps, direct-sum additivity, and (12)–(13) at \(e=1\) with normalization \(\alpha:=W_1(1)=W(e_0\cdot 1)\).
By [C1064](Yin_C_A1064_v1.md#comparison-on-forms-bounded-below), any such \(W_1\) satisfies \(W_1(s\cdot 1)=\alpha\log(1+s^2)/\log 2\) for all \(s\ge 0\); testing \(s=e_0^{-1}\) and imposing \(W(1)=1\) fixes \(\alpha=\log 2/\log(1+e_0^{-2})>0\) and yields the affine order-homeomorphism \(V\mapsto W(M)=\alpha V(e_0^{-1}M)\) from \(e=1\) to \(e_0\) (since \(\alpha>0\) and \(M\mapsto e_0^{-1}M\) bijects \(\operatorname{Mat}(A)\)).
Similarly, for bilateral valuations at \(e_0>0\) with quadratic splitting, denoting by \(D_{\mathrm{L}}^{(e_0)}\) and \(D_{\mathrm{R}}^{(e_0)}\) the matrices in (5) with \(e_0\) in place of \(e\), the identities
\[
 D_{\mathrm{L}}^{(1)}(e_0^{-1}B,C)\begin{pmatrix}T&e_0 L\\0&I_k\end{pmatrix}\begin{pmatrix}e_0 I_m&0\\0&I_k\end{pmatrix}
 =D_{\mathrm{L}}^{(e_0)}(B,C)\begin{pmatrix}T&L\\0&I_k\end{pmatrix},
 \qquad
 D_{\mathrm{L}}^{(1)}(e_0^{-1}F,G)\begin{pmatrix}I_m&0\\0&U\end{pmatrix}\begin{pmatrix}e_0 I_m&0\\0&I_k\end{pmatrix}
 =D_{\mathrm{L}}^{(e_0)}(F,G)\begin{pmatrix}I_m&0\\0&U\end{pmatrix}
\]
(and their adjoints on the left for \(D_{\mathrm{R}}^{(e_0)}\)), together with invariance of \(\preceq_{\mathrm{c}}^{\mathrm{qu}}\) under invertible right multiplication by \(\begin{pmatrix}e_0 I_m&0\\0&I_k\end{pmatrix}\), show that \((V_{\mathrm{L}},V_{\mathrm{R}})\mapsto\bigl((B,C)\mapsto V_{\mathrm{L}}(e_0^{-1}B,C),\,(B',C')\mapsto V_{\mathrm{R}}(e_0^{-1}B',C')\bigr)\) preserves normalization at \((\varnothing,1)\), comparisons (6)–(7), quadratic splitting, (10) (where the fitting matrix is empty), and the pointwise partial order and topology in both directions, with inverse obtained by replacing \(e_0\) by \(e_0^{-1}\).

## Current assessment

[Selected decision](#decision-reviewed-symmetric-spaces-and-valuations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T00:03 |
| status | open |
| reason | Repairs C1182 v1 in response to R1133 v1 by replacing false full-domain order preservation in Item 1 with affine homeomorphism plus discreteness of the full pointwise partial order on \(\operatorname{Spec}(A,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), supplying the small-scale differentiation converse for (17) in Item 4, and making scalar-bound quantifiers and the adjoint translation explicit in Item 3. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Symmetric noncommutative spaces, bilateral and tracial valuations and spectra, recognition in Examples A and B, traciality criterion and pairing rigidity. |
| argument | [Argument](#argument) | Arbitrary-ring exact recognition and discrete full pointwise order, central contractions and state coupling without boundedness, unilateral equivalence for tracial valuations, polarization and small-scale differentiation for (17), and parameter rigidity. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester matrix rank on a unital ring in Section 2.4. |
| dependency | [C1059](Yin_C_A1059_v1.md#decision-reviewed-comparison) | Exact and bounded quadratic unmarked recognition, positive-form scaling and trace recovery at scale zero. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery without boundedness from single-column quadratic comparison. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | Affiliated tracial recognition and graph-idempotent trace derivative at positive scale. |
| dependency | [C1064](Yin_C_A1064_v1.md#decision-reviewed-extension) | Universal localization extension for zero-scale-continuous quadratic points and arbitrary-normalization scaling. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked exact sufficiency, bounded quadratic recognition, quadratic homogeneity and integral criterion for a potential. |

### Decision reviewed-symmetric-spaces-and-valuations

| Field | Value |
| --- | --- |
| date | 2026-12-22T00:08 |
| status | proved |
| reason | Symmetric column and row preorders, central mark mixing and the square-matrix difference coupling identify Sylvester ranks at \(e=0\) over arbitrary unital rings and states at \(e=1\) over complex \(*\)-algebras, establish unilateral equivalence for tracial valuations, and enforce pairing rigidity of \(e\in\{0,1\}\). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Symmetric noncommutative spaces, bilateral and tracial valuations and spectra, recognition in Examples A and B, traciality criterion and pairing rigidity. |
| argument | [Argument](#argument) | Arbitrary-ring exact recognition and discrete full pointwise order, central contractions and state coupling without boundedness, unilateral equivalence for tracial valuations, polarization and small-scale differentiation for (17), and parameter rigidity. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester matrix rank on a unital ring in Section 2.4. |
| dependency | [C1059](Yin_C_A1059_v1.md#decision-reviewed-comparison) | Exact and bounded quadratic unmarked recognition, positive-form scaling and trace recovery at scale zero. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery without boundedness from single-column quadratic comparison. |
| dependency | [C1062](Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | Affiliated tracial recognition and graph-idempotent trace derivative at positive scale. |
| dependency | [C1064](Yin_C_A1064_v1.md#decision-reviewed-extension) | Universal localization extension for zero-scale-continuous quadratic points and arbitrary-normalization scaling. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked exact sufficiency, bounded quadratic recognition, quadratic homogeneity and integral criterion for a potential. |
| review | [R1133 v2](../audits/reviews/Yin_R_A1133_v2.md#finding) | Whole-argument independent coverage combining R1133 v1 with the targeted gap-repair recheck of C1182 v2 across all definitions, recognition theorems, boundary cases and six declared dependencies. |
