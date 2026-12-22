---
author: Yin
---
# Compatible noncommutative spaces, minimal valuation axioms, complementarity and monoid states

When column and row preorders on matrices over a unital associative ring satisfy multiplication compatibility, direct-sum preservation, and contraction under \(\{0,1\}\) partial permutation matrices, several defining requirements of bilateral and tracial valuations in [C1186 v2](Yin_C_A1186_v2.md#statement) become provable consequences, the seven-matrix bilateral comparison splits into affine variable substitution and central mark contraction, and at scale \(e=0\) even the minimal \(\{0,1\}\)-partial-permutation preorders recover both the bilateral and the tracial exact Sylvester rank spectra.
We prove these equivalences, establish three sharpness counterexamples against further axiom removal, characterize rank–nullity and Pythagorean complementarity across bounded and unbounded points (including an exact orthogonal defect formula and essential selfadjointness of multiplication on \(\mathbb C[x]\)), record the self-regularized share transform and universal no-cloning dichotomy at \(e=1\), and represent the bilateral spectrum as the normalized state space of an intrinsic partially ordered commutative monoid.

## Statement

### Compatible spaces, examples and streamlined valuations

Let \(\mathcal R\) be a unital associative ring with center \(Z(\mathcal R)\), and retain the matrix conventions \(\operatorname{Mat}(\mathcal R)=\bigsqcup_{p,n\ge 0} M_{p,n}(\mathcal R)\), \(A\oplus B\), \((A\ \,B)\), \(\binom{A}{B}\), and \(I_n\) of [C1186 v2](Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples).
A **partial permutation matrix** in \(M_{p,q}(\mathcal R)\) is a matrix \(\Pi=(\pi_{ij})\in M_{p,q}(\mathcal R)\) determined by a subset \(S\subseteq\{1,\dots,p\}\times\{1,\dots,q\}\) containing at most one pair in each row and at most one pair in each column via \(\pi_{ij}:=1\) for \((i,j)\in S\) and \(\pi_{ij}:=0\) otherwise.

**Definition 1 (compatible noncommutative space and opposite space).**
A **compatible noncommutative space** is a quadruple \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) consisting of a unital associative ring \(\mathcal R\), a scalar \(e\in\{0,1\}\subset\mathcal R\), for each integer \(n\ge 0\) a preorder \(\preceq_{\mathrm{c}}\) on \(\bigsqcup_{p\ge 0} M_{p,n}(\mathcal R)\), and for each integer \(p\ge 0\) a preorder \(\preceq_{\mathrm{r}}\) on \(\bigsqcup_{n\ge 0} M_{p,n}(\mathcal R)\), satisfying:

1. (**multiplication compatibility**) for all integers \(p,q,n,m\ge 0\), \(A\preceq_{\mathrm{c}} B\) (\(A\in M_{p,n}(\mathcal R)\), \(B\in M_{q,n}(\mathcal R)\)) implies \(AX\preceq_{\mathrm{c}} BX\) for every \(X\in M_{n,m}(\mathcal R)\), and \(A\preceq_{\mathrm{r}} B\) (\(A\in M_{p,n}(\mathcal R)\), \(B\in M_{p,m}(\mathcal R)\)) implies \(YA\preceq_{\mathrm{r}} YB\) for every \(Y\in M_{q,p}(\mathcal R)\);
2. (**direct-sum and partial-permutation compatibility**) for all compatible block sizes, \(A_1\preceq_{\mathrm{c}} B_1\) and \(A_2\preceq_{\mathrm{c}} B_2\) imply \(A_1\oplus A_2\preceq_{\mathrm{c}} B_1\oplus B_2\), \(C_1\preceq_{\mathrm{r}} D_1\) and \(C_2\preceq_{\mathrm{r}} D_2\) imply \(C_1\oplus C_2\preceq_{\mathrm{r}} D_1\oplus D_2\), \(\Pi\preceq_{\mathrm{c}} I_q\) for every partial permutation matrix \(\Pi\in M_{p,q}(\mathcal R)\) (\(p,q\ge 0\)), and \(\Pi\preceq_{\mathrm{r}} I_p\) for every partial permutation matrix \(\Pi\in M_{p,n}(\mathcal R)\) (\(p,n\ge 0\)).

Let \(\mathcal R^{\mathrm{op}}\) denote the opposite unital ring (with the same underlying additive group as \(\mathcal R\) and multiplication \(a\cdot_{\mathrm{op}} b:=ba\)), write \(A^{\mathsf T}\in M_{n,p}(\mathcal R^{\mathrm{op}})\) with \((A^{\mathsf T})_{ji}:=a_{ij}\) for the formal transpose of \(A=(a_{ij})\in M_{p,n}(\mathcal R)\), and define the **opposite space** \(\mathcal X^{\mathrm{op}}:=(\mathcal R^{\mathrm{op}},e,\preceq_{\mathrm{r}}^{\mathsf T},\preceq_{\mathrm{c}}^{\mathsf T})\) by setting \(A'\preceq_{\mathrm{r}}^{\mathsf T} B'\iff (A')^{\mathsf T}\preceq_{\mathrm{r}} (B')^{\mathsf T}\) and \(A'\preceq_{\mathrm{c}}^{\mathsf T} B'\iff (A')^{\mathsf T}\preceq_{\mathrm{c}} (B')^{\mathsf T}\).

Alongside the exact factorization preorders \((\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) on any unital associative ring \(\mathcal R\) and the Hermitian-square preorders \((\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) on any unital complex \(*\)-algebra \(\mathcal A\) from [C1186 v2](Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples), we define three further families of preorders and one boundedness class:

* **Minimal partial-permutation preorders** \((\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\) on any unital associative ring \(\mathcal R\):
  \[
   A\preceq_{\mathrm{c}}^0 B \iff A=\Pi B\text{ for some partial permutation matrix }\Pi\in M_{p,q}(\mathcal R)
   \qquad(A\in M_{p,n}(\mathcal R),\ B\in M_{q,n}(\mathcal R)),         \tag{1}
  \]
  \[
   A\preceq_{\mathrm{r}}^0 B \iff A=B\Pi\text{ for some partial permutation matrix }\Pi\in M_{m,n}(\mathcal R)
   \qquad(A\in M_{p,n}(\mathcal R),\ B\in M_{p,m}(\mathcal R)).         \tag{2}
  \]
* **Complex-scalar contraction preorders** \((\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) on any unital complex algebra \(\mathcal A\) (with \(\lambda a=(\lambda 1)a=a(\lambda 1)\) for \(\lambda\in\mathbb C\), \(a\in\mathcal A\), and conjugate transpose \(U^*\) on complex matrices):
  \[
   A\preceq_{\mathrm{c}}^{\mathrm{sc}} B
   \iff A=UB\text{ for some }U\in M_{p,q}(\mathbb C),\ s\ge 0,\text{ and }Z\in M_{s,q}(\mathbb C)\text{ with }I_q-U^*U=Z^*Z, \tag{3}
  \]
  \[
   A\preceq_{\mathrm{r}}^{\mathrm{sc}} B
   \iff A=BW\text{ for some }W\in M_{m,n}(\mathbb C),\ s\ge 0,\text{ and }Z\in M_{m,s}(\mathbb C)\text{ with }I_m-WW^*=ZZ^*, \tag{4}
  \]
  where \(A\in M_{p,n}(\mathcal A)\), \(B\in M_{q,n}(\mathcal A)\) in (3) and \(A\in M_{p,n}(\mathcal A)\), \(B\in M_{p,m}(\mathcal A)\) in (4).
* **Stabilized multiplier-norm preorders** \((\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) on any **matrix-normed algebra** \(\mathcal A\), defined here as a unital complex algebra \(\mathcal A\) equipped for every pair of integers \(p,n\ge 0\) with a complex vector-space norm \(\|\cdot\|\) on \(M_{p,n}(\mathcal A)\) (so \(\|0_{p,n}\|=0\) in particular when \(p=0\) or \(n=0\)) satisfying \(\|1\|=1\) for \(1\in M_{1,1}(\mathcal A)\), \(\|\Pi\|\le 1\) for every partial permutation matrix \(\Pi\in\operatorname{Mat}(\mathcal A)\), and rectangular submultiplicativity \(\|MN\|\le\|M\|\,\|N\|\) for all \(p,k,n\ge 0\), \(M\in M_{p,k}(\mathcal A)\), and \(N\in M_{k,n}(\mathcal A)\):
  \[
   A\preceq_{\mathrm{c}}^{\mathrm{nm}} B
   \iff \|(A\oplus I_r)X\|\le\|(B\oplus I_r)X\|\quad\text{for all }r,k\ge 0\text{ and }X\in M_{n+r,k}(\mathcal A)
   \qquad(A\in M_{p,n}(\mathcal A),\ B\in M_{q,n}(\mathcal A)),         \tag{5}
  \]
  \[
   A\preceq_{\mathrm{r}}^{\mathrm{nm}} B
   \iff \|Y(A\oplus I_r)\|\le\|Y(B\oplus I_r)\|\quad\text{for all }r,k\ge 0\text{ and }Y\in M_{k,p+r}(\mathcal A)
   \qquad(A\in M_{p,n}(\mathcal A),\ B\in M_{p,m}(\mathcal A)).         \tag{6}
  \]
* Call a unital complex \(*\)-algebra \(\mathcal A\) **algebraically bounded** if for every \(a\in\mathcal A\) there exist a real scalar \(R_a\ge 0\), an integer \(s\ge 0\), and elements \(z_1,\dots,z_s\in\mathcal A\) such that \(R_a^2 1-a^*a=\sum_{j=1}^s z_j^*z_j\).

For a compatible noncommutative space \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), keep \(\mathcal D_{\mathrm{L}}(\mathcal R)=\bigsqcup_{p,n,k\ge 0}(M_{p,n}(\mathcal R)\times M_{p,k}(\mathcal R))\) and set \(\mathcal D_{\mathrm{R}}(\mathcal R):=\bigsqcup_{p,n,k\ge 0}(M_{p,n}(\mathcal R)\times M_{k,n}(\mathcal R))\) (identifying \((A',B')\in M_{p,n}(\mathcal R)\times M_{k,n}(\mathcal R)\) with the notation of [C1186 v2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) by renaming row count \(p\) and column count \(n\)).
Define the sign-free augmented pencils and unmarked regularizations
\[
 S_{\mathrm{L}}(A,B):=\begin{pmatrix}eI_n&0\\ A&B\end{pmatrix}\in M_{n+p,n+k}(\mathcal R),
 \qquad
 S_{\mathrm{R}}(A',B'):=\begin{pmatrix}eI_p&A'\\ 0&B'\end{pmatrix}\in M_{p+k,p+n}(\mathcal R), \tag{7}
\]
\[
 A_e^{\mathrm{c}}:=\binom{eI_n}{A}=S_{\mathrm{L}}(A,\varnothing)\in M_{n+p,n}(\mathcal R),
 \qquad
 A_e^{\mathrm{r}}:=(eI_p\ \,A)=S_{\mathrm{R}}(A,\varnothing)\in M_{p,p+n}(\mathcal R). \tag{8}
\]

**Definition 2 (streamlined bilateral valuation).**
A **streamlined valuation** on \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) is a pair \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) of functions \(V_{\mathrm{L}}\colon\mathcal D_{\mathrm{L}}(\mathcal R)\rightarrow\mathbb R\) and \(V_{\mathrm{R}}\colon\mathcal D_{\mathrm{R}}(\mathcal R)\rightarrow\mathbb R\) satisfying:

1. \(V_{\mathrm{L}}(\varnothing,1)=1\) for \(\varnothing\in M_{1,0}(\mathcal R)\) and \(1\in M_{1,1}(\mathcal R)\);
2. (**affine substitution and central mark contraction**) for all integers \(p,q,n,m,k,\ell\ge 0\),
   \[
    S_{\mathrm{L}}(A,B)\begin{pmatrix}T&L\\0&I_k\end{pmatrix}\preceq_{\mathrm{c}} S_{\mathrm{L}}(C,D)
    \ \Longrightarrow\ V_{\mathrm{L}}(A,B)\le V_{\mathrm{L}}(C,D),
    \qquad
    U\preceq_{\mathrm{r}} I_k
    \ \Longrightarrow\ V_{\mathrm{L}}(A,BU)\le V_{\mathrm{L}}(A,B)     \tag{9}
   \]
   whenever \((A,B)\in M_{p,n}(\mathcal R)\times M_{p,k}(\mathcal R)\), \((C,D)\in M_{q,m}(\mathcal R)\times M_{q,k}(\mathcal R)\), \(T\in M_{n,m}(\mathcal R)\), \(L\in M_{n,k}(\mathcal R)\), and \(U\in M_{k,\ell}(Z(\mathcal R))\), and symmetrically
   \[
    \begin{pmatrix}T'&0\\L'&I_k\end{pmatrix}S_{\mathrm{R}}(A',B')\preceq_{\mathrm{r}} S_{\mathrm{R}}(C',D')
    \ \Longrightarrow\ V_{\mathrm{R}}(A',B')\le V_{\mathrm{R}}(C',D'),
    \qquad
    W\preceq_{\mathrm{c}} I_k
    \ \Longrightarrow\ V_{\mathrm{R}}(A',WB')\le V_{\mathrm{R}}(A',B') \tag{10}
   \]
   whenever \((A',B')\in M_{p,n}(\mathcal R)\times M_{k,n}(\mathcal R)\), \((C',D')\in M_{q,m}(\mathcal R)\times M_{k,m}(\mathcal R)\), \(T'\in M_{q,p}(\mathcal R)\), \(L'\in M_{k,p}(\mathcal R)\), and \(W\in M_{\ell,k}(Z(\mathcal R))\);
3. (**splitting**) for all compatible block sizes,
   \[
    V_{\mathrm{L}}\bigl(A,(B\ \,C)\bigr)=V_{\mathrm{L}}(A,B)+V_{\mathrm{L}}\bigl((A\ \,(1-e)B),C\bigr),
    \qquad
    V_{\mathrm{R}}\Bigl(A',\binom{B'}{C'}\Bigr)=V_{\mathrm{R}}(A',B')+V_{\mathrm{R}}\Bigl(\binom{A'}{(1-e)B'},C'\Bigr); \tag{11}
   \]
4. (**square-matrix difference coupling**) for every integer \(n\ge 0\) and every \(A\in M_{n,n}(\mathcal R)\),
   \[
    V_{\mathrm{L}}(\varnothing,I_n+A)-V_{\mathrm{L}}(\varnothing,A)
    =V_{\mathrm{R}}(\varnothing,I_n+A)-V_{\mathrm{R}}(\varnothing,A). \tag{12}
   \]

**Definition 3 (streamlined tracial valuation).**
A **streamlined tracial valuation** on \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) is a function \(V\colon\operatorname{Mat}(\mathcal R)\rightarrow\mathbb R\) satisfying:

1. \(V(\varnothing)=0\) for the empty matrix \(\varnothing\in M_{0,0}(\mathcal R)\), and \(V(1)=1\) for \(1\in M_{1,1}(\mathcal R)\);
2. for all integers \(n,m\ge 0\), all \(A,B\in\bigsqcup_{p\ge 0} M_{p,n}(\mathcal R)\), all \(C,D\in\bigsqcup_{q\ge 0} M_{q,m}(\mathcal R)\), and every \(X\in M_{m,n}(\mathcal R)\),
   \[
    B\preceq_{\mathrm{c}} DX\quad\text{and}\quad C_e^{\mathrm{c}}X\preceq_{\mathrm{c}} A_e^{\mathrm{c}}
    \quad\Longrightarrow\quad
    V\binom{A}{B}-V(A)\le V\binom{C}{D}-V(C),                          \tag{13}
   \]
   and for all integers \(p,q\ge 0\), all \(A,B\in\bigsqcup_{n\ge 0} M_{p,n}(\mathcal R)\), all \(C,D\in\bigsqcup_{m\ge 0} M_{q,m}(\mathcal R)\), and every \(Y\in M_{p,q}(\mathcal R)\),
   \[
    B\preceq_{\mathrm{r}} YD\quad\text{and}\quad YC_e^{\mathrm{r}}\preceq_{\mathrm{r}} A_e^{\mathrm{r}}
    \quad\Longrightarrow\quad
    V(A\ \,B)-V(A)\le V(C\ \,D)-V(C).                                  \tag{14}
   \]

Write \(\operatorname{Spec}(\mathcal X)\) and \(\operatorname{Spec}_{\mathrm{tr}}(\mathcal X)\) for the spaces of streamlined valuations and streamlined tracial valuations on \(\mathcal X\), equipped with the pointwise topologies and pointwise partial orders.

### Equivalence, bootstrap, complementarity, sharpness and monoid duality

1. **Space compatibility, opposite duality and equivalence with C1186 v2.**
   * Under condition 1 of Definition 1, the partial-permutation clauses \(\Pi\preceq_{\mathrm{c}} I_q\) and \(\Pi\preceq_{\mathrm{r}} I_p\) are equivalent to \(\Pi B\preceq_{\mathrm{c}} B\) (\(B\in M_{q,n}(\mathcal R)\)) and \(B\Pi\preceq_{\mathrm{r}} B\) (\(B\in M_{p,n}(\mathcal R)\)) for all partial permutation matrices \(\Pi\).
     For every compatible noncommutative space \(\mathcal X\), its opposite \(\mathcal X^{\mathrm{op}}\) is a compatible noncommutative space with \((\mathcal X^{\mathrm{op}})^{\mathrm{op}}=\mathcal X\); condition (10) is condition (9) on \(\mathcal X^{\mathrm{op}}\) composed with transposition \((A',B')\mapsto((A')^{\mathsf T},(B')^{\mathsf T})\), and condition (14) is condition (13) on \(\mathcal X^{\mathrm{op}}\) composed with \(M\mapsto M^{\mathsf T}\).
   * For every unital associative ring \(\mathcal R\) and \(e\in\{0,1\}\), \((\mathcal R,e,\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\) is the coarsest compatible noncommutative space on \(\mathcal R\) at scale \(e\).
     The exact factorization space \((\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), the Hermitian-square space \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), the complex-scalar contraction space \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\), and the stabilized multiplier-norm space \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) on any matrix-normed algebra \(\mathcal A\) are all compatible noncommutative spaces.
   * On every compatible noncommutative space \(\mathcal X\):
     * a function \(V\colon\operatorname{Mat}(\mathcal R)\rightarrow\mathbb R\) satisfies Definition 3 if and only if it is a tracial valuation in the sense of [C1186 v2, Definition 3](Yin_C_A1186_v2.md#tracial-valuations-and-the-tracial-spectrum), and every such \(V\) automatically satisfies \(V(A\oplus B)=V(A)+V(B)\), \(V(0_{p,n})=0\), and \(V(A)\ge 0\) for all \(A,B\in\operatorname{Mat}(\mathcal R)\);
     * the decomposition of the combined bilateral comparisons of [C1186 v2, (6)–(7)](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) into (9)–(10) holds unconditionally by reflexivity of \(\preceq_{\mathrm{c}},\preceq_{\mathrm{r}}\), conditions 2–3 of Definition 2 imply \(V_{\mathrm{L}}(A,0_{p,k})=0\), \(V_{\mathrm{R}}(A',0_{k,n})=0\), and \(0\le V_{\mathrm{L}}(A,B)\le V_{\mathrm{L}}(\varnothing_{p,0},B)\), \(0\le V_{\mathrm{R}}(A',B')\le V_{\mathrm{R}}(\varnothing_{0,n},B')\), and conditions 1 and 4 then force \(V_{\mathrm{R}}(\varnothing,1)=1\);
     * the involution \(\iota(A,B):=(-A,B)\), \(\iota(A',B'):=(-A',B')\) induces an affine order-homeomorphism \(V\mapsto V\circ\iota\) from \(\operatorname{Spec}(\mathcal X)\) onto the bilateral valuation spectrum of [C1186 v2, Definition 2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum).
       Whenever either \(e=0\) or \(-1\preceq_{\mathrm{c}} 1\) and \(-1\preceq_{\mathrm{r}} 1\), every individual \(V\in\operatorname{Spec}(\mathcal X)\) satisfies \(V\circ\iota=V\) pointwise, so Definition 2 and [C1186 v2, Definition 2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum) define the exact same set of functions; this holds in particular on \((\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\), and on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) whenever \(\|(-1)\oplus I_r\|\le 1\) for all \(r\ge 0\) (whereas \(\{0,1\}\) partial-permutation contractivity alone does not force \(-1\preceq_{\mathrm{c}}^{\mathrm{nm}} 1\) or \(-1\preceq_{\mathrm{r}}^{\mathrm{nm}} 1\) on a general matrix-normed algebra).
2. **Minimal-preorder bootstrap at scale zero.**
   For every unital associative ring \(\mathcal R\) and every compatible noncommutative space \((\mathcal R,0,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) satisfying \(\preceq_{\mathrm{c}}^0\subseteq\preceq_{\mathrm{c}}\subseteq\preceq_{\mathrm{c}}^{\mathrm{ex}}\) and \(\preceq_{\mathrm{r}}^0\subseteq\preceq_{\mathrm{r}}\subseteq\preceq_{\mathrm{r}}^{\mathrm{ex}}\),
   \[
    \operatorname{Spec}(\mathcal R,0,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})
    =\operatorname{Spec}(\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}}),
    \qquad
    \operatorname{Spec}_{\mathrm{tr}}(\mathcal R,0,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})
    =\operatorname{Spec}_{\mathrm{tr}}(\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}}). \tag{15}
   \]
   In particular, for every unital complex algebra \(\mathcal A\), pairing the scalar-contraction preorders \((\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) with \(e=0\) recovers both the bilateral and the tracial Sylvester rank spectra of \(\mathcal A\).
3. **Rank–nullity and Pythagorean complementarity, and the essential-selfadjointness defect.**
   For a pair \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) on a compatible noncommutative space \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), consider the **complementarity identities**
   \[
    V_{\mathrm{L}}(A,I_p)+V_{\mathrm{R}}(eA,A)=p,
    \qquad
    V_{\mathrm{R}}(A,I_n)+V_{\mathrm{L}}(eA,A)=n
    \qquad\bigl(p,n\ge 0,\ A\in M_{p,n}(\mathcal R)\bigr).             \tag{16}
   \]
   * On every compatible space \(\mathcal X\), conditions 2–3 of Definition 2 together with (16) imply both \(V_{\mathrm{L}}(\varnothing,1)=1\) and \(V_{\mathrm{R}}(\varnothing,1)=1\).
   * At \(e=0\), on every compatible space \((\mathcal R,0,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) with \(\preceq^0\subseteq\preceq\subseteq\preceq^{\mathrm{ex}}\), conditions 2–3 together with (16) are strictly equivalent to Definition 2.
   * At \(e=1\), on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) for any unital complex \(*\)-algebra \(\mathcal A\):
     * every pair \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) satisfying conditions 2–3 and (16) induces a single state \(\varphi\colon\mathcal A\rightarrow\mathbb C\) satisfying \(\varphi(x^*x)=V_{\mathrm{L}}(\varnothing,x)\) and \(\varphi(xx^*)=V_{\mathrm{R}}(\varnothing,x)\) for all \(x\in\mathcal A\), without any boundedness assumption;
     * a pair satisfying conditions 2–3 and (16) is left bounded if and only if it is right bounded, and the bounded pairs satisfying conditions 2–3 and (16) coincide identically with the bounded valuations of Definition 2 (with unmarked shares \(\Sigma_{\mathrm{L}}(A):=V_{\mathrm{L}}(A,A)\) and \(\Sigma_{\mathrm{R}}(A):=V_{\mathrm{R}}(A,A)\) satisfying \(\Sigma_{\mathrm{L}}=\Sigma_{\mathrm{R}}\) if and only if \(\varphi\) is tracial);
     * for an arbitrary state \(\varphi\) on \(\mathcal A\) (\(\mathcal A\ne\{0\}\)) and its canonical valuation \(V^{(\varphi)}\) defined by [C1186 v2, (20)](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions), every \(A\in M_{p,n}(\mathcal A)\) satisfies the orthogonal defect identity
       \[
        V_{\mathrm{L}}^{(\varphi)}(A,I_p)+V_{\mathrm{R}}^{(\varphi)}(A,A)
        =p+\sum_{i=1}^p\bigl\|P_{\mathcal D_A}(0,e_i\Omega_\varphi)\bigr\|_{H_\varphi^n\oplus H_\varphi^p}^2, \tag{17}
       \]
       where \(\mathcal G_A:=\overline{\{(z\Omega_\varphi,-(Az)\Omega_\varphi)\mid z\in\mathcal A^n\}}\) and \(J_{p,n}(\mathcal G_{A^*}):=\overline{\{((A^*w)\Omega_\varphi,w\Omega_\varphi)\mid w\in\mathcal A^p\}}\) are orthogonal closed subspaces of \(H_\varphi^n\oplus H_\varphi^p\) and \(\mathcal D_A:=\mathcal G_A^\perp\cap J_{p,n}(\mathcal G_{A^*})^\perp\); in particular, on \(\mathcal A=\mathbb C[x]\) (\(x=x^*\)), \(V_{\mathrm{L}}^{(\varphi)}(x,1)+V_{\mathrm{R}}^{(\varphi)}(x,x)=1\) holds if and only if multiplication by \(x\) on \(\mathbb C[x]\Omega_\varphi\subseteq H_\varphi\) is essentially selfadjoint.
4. **Three sharpness counterexamples against further axiom removal.**
   * **Coupled \(2\times 2\) pencil in (9)–(10).**
     On \((\mathbb C,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), for every real \(\alpha>0\) with \(\alpha\ne 1\), the functions \(V_{\mathrm{L}}^{(\alpha)}(A,B):=\operatorname{Tr}_k(B^*(I_p+\alpha AA^*)^{-1}B)\) and \(V_{\mathrm{R}}^{(\alpha)}(A',B'):=\operatorname{Tr}_k(B'(I_n+\alpha(A')^*A')^{-1}(B')^*)\) satisfy conditions 1, 3, and 4 of Definition 2, central mark contraction, background anti-monotonicity \(A_1\preceq_{\mathrm{r}}^{\mathrm{qu}} A_2\implies V_{\mathrm{L}}^{(\alpha)}(A_2,B)\le V_{\mathrm{L}}^{(\alpha)}(A_1,B)\), and row-mark monotonicity \(B_1\preceq_{\mathrm{r}}^{\mathrm{qu}} B_2\implies V_{\mathrm{L}}^{(\alpha)}(A,B_1)\le V_{\mathrm{L}}^{(\alpha)}(A,B_2)\), while the singular-limit pair \(V_{\mathrm{L}}^{(\infty)}(A,B):=\operatorname{Tr}_k(B^*P_{\operatorname{im}A}^\perp B)\) and \(V_{\mathrm{R}}^{(\infty)}(A',B'):=V_{\mathrm{L}}^{(\infty)}((A')^*,(B')^*)\) satisfies all of those properties together with residual translation invariance \(V_{\mathrm{L}}^{(\infty)}(A,B+AL)=V_{\mathrm{L}}^{(\infty)}(A,B)\), yet every \(\alpha\in(0,\infty]\setminus\{1\}\) violates coupled affine fitting substitution in (9).
   * **Multi-column marks (\(k\ge 2\)) at \(e=0\).**
     On \((M_2(\mathbb C),0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), restricting \(\mathcal D_{\mathrm{L}}\) and \(\mathcal D_{\mathrm{R}}\) to marks of width \(k\in\{0,1\}\) admits \(V_{\mathrm{L}}^\flat(A,b):=\mathbf 1_{b\notin A\cdot(M_2(\mathbb C))^n}\) (\(k=1\)) and \(V_{\mathrm{R}}^\flat(A',b'):=\mathbf 1_{b'\notin(M_2(\mathbb C))^p\cdot A'}\) (\(k=1\)), with value \(0\) at \(k=0\), which satisfy normalization, all \(k,\ell\in\{0,1\}\) comparisons in (9)–(10), empty-mark splitting, and \(1\times 1\) coupling in (12), yet assign value \(1\ne 1/2\) to \(E_{11}\in M_2(\mathbb C)\) and do not restrict from any valuation on \(\mathcal D_{\mathrm{L}}\sqcup\mathcal D_{\mathrm{R}}\).
   * **Higher-size square-matrix coupling (\(n\ge 2\)) in (12) at \(e=0\).**
     On the \(3\)-dimensional commutative algebra \(\mathcal R:=\mathbb C[u,v]/(u^2,uv,v^2)\) at \(e=0\), let \(\pi_1\colon\mathcal R\rightarrow M_3(\mathbb C)\) be the left regular representation and \(\pi_2(a):=\pi_1(a)^{\mathsf T}\in M_3(\mathbb C)\) its transpose representation, with normalized Sylvester matrix ranks \(r_i(M):=\frac{1}{3}\operatorname{rk}_{\mathbb C}(\pi_i(M))\) (\(i=1,2\)).
     Setting \(V_{\mathrm{L}}(A,B):=r_1(A\ \,B)-r_1(A)\) and \(V_{\mathrm{R}}(A',B'):=r_2\binom{A'}{B'}-r_2(A')\) satisfies conditions 1, 2, and 3 of Definition 2 together with \(V_{\mathrm{R}}(\varnothing,1)=1\) and satisfies (12) identically at \(n=1\) for every \(a\in M_{1,1}(\mathcal R)\), yet \(r_1(u\ \,v)=2/3\ne 1/3=r_2(u\ \,v)\) violates (12) at \(n=2\) on \(A=\bigl(\begin{smallmatrix}u&v\\0&0\end{smallmatrix}\bigr)\).
5. **Self-regularized share transform and universal no-cloning dichotomy.**
   * For any \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(\mathcal X)\) on a compatible space \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), the **self-regularized shares**
     \[
      W_{\mathrm{L}}(A,B):=V_{\mathrm{L}}\bigl((A\ \,eB),B\bigr),
      \qquad
      W_{\mathrm{R}}(A',B'):=V_{\mathrm{R}}\Bigl(\binom{A'}{eB'},B'\Bigr) \tag{18}
     \]
     eliminate \((1-e)\) from splitting, satisfying for all compatible block sizes
     \[
      W_{\mathrm{L}}\bigl(A,(B\ \,C)\bigr)=W_{\mathrm{L}}\bigl((A\ \,eC),B\bigr)+W_{\mathrm{L}}\bigl((A\ \,B),C\bigr),
      \qquad
      W_{\mathrm{R}}\Bigl(A',\binom{B'}{C'}\Bigr)=W_{\mathrm{R}}\Bigl(\binom{A'}{eC'},B'\Bigr)+W_{\mathrm{R}}\Bigl(\binom{A'}{B'},C'\Bigr), \tag{19}
     \]
     and satisfy the uniform bound \(0\le W_{\mathrm{L}}(A,B)\le k\) and \(0\le W_{\mathrm{R}}(A',B')\le k\) across all matrix entries whenever either \(e=0\) with \(\preceq^0\subseteq\preceq\subseteq\preceq^{\mathrm{ex}}\) or \(e=1\) with \(-1\preceq_{\mathrm{c}} 1\) and \(-1\preceq_{\mathrm{r}} 1\).
   * (**Universal no-cloning obstruction at \(e=1\)**) On every compatible noncommutative space \(\mathcal X=(\mathcal R,1,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) at scale \(e=1\), if \(\binom{1}{1}\preceq_{\mathrm{c}} 1\) or \((1\ \,1)\preceq_{\mathrm{r}} 1\), then \(\operatorname{Spec}(\mathcal X)=\varnothing\) and \(\operatorname{Spec}_{\mathrm{tr}}(\mathcal X)=\varnothing\).
6. **Intrinsic partially ordered monoid representation and Goodearl–Handelman state duality.**
   For any compatible noncommutative space \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\), let \(\mathcal F(\mathcal X):=\mathbb N^{(\mathcal D_{\mathrm{L}}(\mathcal R)\sqcup\mathcal D_{\mathrm{R}}(\mathcal R))}\) be the free commutative monoid on symbols \([A,B]_{\mathrm{L}}\) and \([A',B']_{\mathrm{R}}\), let \(\precsim\) be the smallest translation-invariant preorder on \(\mathcal F(\mathcal X)\) (\(x\precsim y\implies x+z\precsim y+z\)) enforcing the inequalities of (9)–(10) on generators, the equivalences \([A,\varnothing_{p,0}]_{\mathrm{L}}\sim 0\sim[A',\varnothing_{0,n}]_{\mathrm{R}}\), the splitting equivalences of (11), and the cross-added coupling equivalences \([\varnothing,I_n+A]_{\mathrm{L}}+[\varnothing,A]_{\mathrm{R}}\sim[\varnothing,A]_{\mathrm{L}}+[\varnothing,I_n+A]_{\mathrm{R}}\) (\(n\ge 0\), \(A\in M_{n,n}(\mathcal R)\)), and set \(\mathcal K(\mathcal X):=\mathcal F(\mathcal X)/{\sim}\) with induced partial order \(\le\) and distinguished element \(u:=[\varnothing_{1,0},1]_{\mathrm{L}}=[\varnothing_{0,1},1]_{\mathrm{R}}\).
   * Restriction to generators gives an affine order-homeomorphism
     \[
      \operatorname{Spec}(\mathcal X)
      \;\cong\;
      \operatorname{Hom}_{\mathsf{OrdMon}}\bigl((\mathcal K(\mathcal X),+,0,\le,u),\,(\mathbb R,+,0,\le,1)\bigr), \tag{20}
     \]
     where the right-hand side is the space of monoid homomorphisms \(f\colon\mathcal K(\mathcal X)\rightarrow\mathbb R\) satisfying \(x\le y\implies f(x)\le f(y)\) and \(f(u)=1\), with the pointwise topology and pointwise partial order.
   * Let \(\mathcal K_{\mathrm{b}}(\mathcal X):=\{x\in\mathcal K(\mathcal X)\mid x\le mu\text{ for some }m\in\mathbb N\}\) be the order-unit submonoid (which satisfies \(\mathcal K_{\mathrm{b}}(\mathcal X)=\mathcal K(\mathcal X)\) whenever \(\mathcal X=(\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) or \(\mathcal X=(\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) for an algebraically bounded unital complex \(*\)-algebra \(\mathcal A\), in particular any unital \(C^*\)-algebra or group \(*\)-algebra \(\mathbb C[G]\)).
     Then \(\operatorname{Hom}_{\mathsf{OrdMon}}((\mathcal K_{\mathrm{b}}(\mathcal X),+,0,\le,u),(\mathbb R,+,0,\le,1))\) is nonempty if and only if \((M+1)u\not\le Mu\) in \(\mathcal K(\mathcal X)\) for every \(M\in\mathbb N\); when nonempty, the set of state values \(\{f(x)\}\) at any \(x\in\mathcal K_{\mathrm{b}}(\mathcal X)\) is the nonempty closed interval
     \[
      \Bigl[\sup\bigl\{\tfrac{a}{k}\mid a\in\mathbb N,\ k\in\mathbb Z_{\ge 1},\ au+z\le kx+z\text{ for some }z\in\mathcal K_{\mathrm{b}}(\mathcal X)\bigr\},\;
            \inf\bigl\{\tfrac{c}{k'}\mid c\in\mathbb N,\ k'\in\mathbb Z_{\ge 1},\ k'x+z\le cu+z\text{ for some }z\in\mathcal K_{\mathrm{b}}(\mathcal X)\bigr\}\Bigr]. \tag{21}
     \]

## Argument

### Compatibility, opposite duality and axiom reductions

Under condition 1 of Definition 1, if \(\Pi\in M_{p,q}(\mathcal R)\) is a partial permutation matrix and \(\Pi\preceq_{\mathrm{c}} I_q\), right multiplication by any \(B\in M_{q,n}(\mathcal R)\) (including \(q=0\) or \(n=0\), where \(I_0=\varnothing_{0,0}\) and \(\varnothing_{p,0}\varnothing_{0,n}=0_{p,n}\)) gives \(\Pi B\preceq_{\mathrm{c}} I_q B=B\); conversely, taking \(B=I_q\) in \(\Pi B\preceq_{\mathrm{c}} B\) gives \(\Pi\preceq_{\mathrm{c}} I_q\), and symmetrically \(\Pi\preceq_{\mathrm{r}} I_p\iff B\Pi\preceq_{\mathrm{r}} B\) for all \(B\in M_{p,n}(\mathcal R)\).
Formal transposition \(A\mapsto A^{\mathsf T}\in M_{n,p}(\mathcal R^{\mathrm{op}})\) reverses multiplication (\((AX)^{\mathsf T}=X^{\mathsf T}\cdot_{\mathrm{op}} A^{\mathsf T}\)), preserves \(0\), \(1\), \(I_n\), direct sums, and partial permutation matrices, identifies \(Z(\mathcal R^{\mathrm{op}})=Z(\mathcal R)\), swaps horizontal and vertical block concatenations, and satisfies \(S_{\mathrm{R}}(A',B')^{\mathsf T}=S_{\mathrm{L}}^{\mathrm{op}}((A')^{\mathsf T},(B')^{\mathsf T})\) and \((A_e^{\mathrm{r}})^{\mathsf T}=(A^{\mathsf T})_e^{\mathrm{c}}\) over \(\mathcal R^{\mathrm{op}}\).
Hence \(\mathcal X^{\mathrm{op}}\) is a compatible noncommutative space with \((\mathcal X^{\mathrm{op}})^{\mathrm{op}}=\mathcal X\), and (10) and (14) are exact transpose images of (9) and (13) on \(\mathcal X^{\mathrm{op}}\).

For the minimal preorders \((\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\), the product of two partial permutation matrices \(\Pi_1\in M_{p,q}(\mathcal R)\) and \(\Pi_2\in M_{q,r}(\mathcal R)\) with index sets \(S_1,S_2\) is the partial permutation matrix determined by \(S_1\circ S_2:=\{(i,l)\mid\exists j\text{ with }(i,j)\in S_1\text{ and }(j,l)\in S_2\}\) (at most one \(j\) can match either \(i\) or \(l\)), and the direct sum of two partial permutation matrices is again a partial permutation matrix.
Thus \((\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\) are preorders satisfying Definition 1, and every compatible space satisfies \(\Pi B\preceq_{\mathrm{c}} B\) and \(B\Pi\preceq_{\mathrm{r}} B\), so \(\preceq_{\mathrm{c}}^0\subseteq\preceq_{\mathrm{c}}\) and \(\preceq_{\mathrm{r}}^0\subseteq\preceq_{\mathrm{r}}\).
Compatibility of \((\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) and \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) is immediate from \((UB)X=U(BX)\), \((U_1\oplus U_2)(B_1\oplus B_2)=U_1 B_1\oplus U_2 B_2\), \((BX)^*(BX)-(AX)^*(AX)=(ZX)^*(ZX)\), \((Z_1\oplus Z_2)^*(Z_1\oplus Z_2)=Z_1^*Z_1\oplus Z_2^*Z_2\), and \(I_q-\Pi^*\Pi=(I_q-\Pi^*\Pi)^*(I_q-\Pi^*\Pi)\) for any partial permutation matrix \(\Pi\).
On any unital complex algebra \(\mathcal A\), \((\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) in (3)–(4) is reflexive (\(U=I_p,s=0\)), transitive (since \(I_r-(U_1 U_2)^*(U_1 U_2)=Z_2^*Z_2+(Z_1 U_2)^*(Z_1 U_2)\)), and satisfies multiplication compatibility, direct-sum preservation via \(U_1\oplus U_2\) and \(Z_1\oplus Z_2\), and partial-permutation contraction via \(I_q-\Pi_0^*\Pi_0=(I_q-\Pi_0^*\Pi_0)^*(I_q-\Pi_0^*\Pi_0)\) for \(\Pi_0\in M_{p,q}(\{0,1\})\subseteq M_{p,q}(\mathbb C)\), so \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\) is a compatible noncommutative space.
For any matrix-normed algebra \(\mathcal A\) and its stabilized preorders \((\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) in (5)–(6), reflexivity and transitivity follow from those of \(\le\) on \(\mathbb R\), multiplication compatibility follows from \((AZ\oplus I_r)X=(A\oplus I_r)((Z\oplus I_r)X)\), and partial-permutation contraction follows from \(\Pi\oplus I_r\) being a partial permutation matrix so \(\|(\Pi\oplus I_r)X\|\le\|\Pi\oplus I_r\|\,\|X\|\le\|X\|\) by rectangular submultiplicativity.
Moreover, every square permutation matrix \(P\) and its inverse \(P^{\mathsf T}\) satisfy \(\|P\|\le 1\) and \(\|P^{\mathsf T}\|\le 1\), so \(\|PM\|=\|M\|=\|MP\|\) for all matrices \(M\in\operatorname{Mat}(\mathcal A)\); hence if \(A_1\preceq_{\mathrm{c}}^{\mathrm{nm}} B_1\) and \(A_2\preceq_{\mathrm{c}}^{\mathrm{nm}} B_2\), then for any \(X=(X_1^{\mathsf T},X_2^{\mathsf T},X_3^{\mathsf T})^{\mathsf T}\in M_{n_1+n_2+r,k}(\mathcal A)\),
\[
 \bigl\|(A_1\oplus A_2\oplus I_r)X\bigr\|
 =\left\|(A_1\oplus I_{p_2+r})\begin{pmatrix}X_1\\ A_2 X_2\\ X_3\end{pmatrix}\right\|
 \le\left\|\begin{pmatrix}B_1 X_1\\ A_2 X_2\\ X_3\end{pmatrix}\right\|
 =\left\|(A_2\oplus I_{q_1+r})\begin{pmatrix}X_2\\ B_1 X_1\\ X_3\end{pmatrix}\right\|
 \le\left\|\begin{pmatrix}B_2 X_2\\ B_1 X_1\\ X_3\end{pmatrix}\right\|
 =\bigl\|(B_1\oplus B_2\oplus I_r)X\bigr\|,
\]
using the permutation swapping the first two block rows, and symmetrically on columns for \(\preceq_{\mathrm{r}}^{\mathrm{nm}}\).

Next let \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) be any compatible noncommutative space and let \(V\colon\operatorname{Mat}(\mathcal R)\rightarrow\mathbb R\) satisfy Definition 3.
For any \(A_1\in M_{p_1,n_1}(\mathcal R)\) and \(A_2\in M_{p_2,n_2}(\mathcal R)\), write \(\widetilde A_1:=(A_1\ \,0_{p_1,n_2})\in M_{p_1,n_1+n_2}(\mathcal R)\) and \(\widetilde A_2:=(0_{p_2,n_1}\ \,A_2)\in M_{p_2,n_1+n_2}(\mathcal R)\), so \(A_1\oplus A_2=\binom{\widetilde A_1}{\widetilde A_2}\).
In (13), comparing \((A,B)=(\widetilde A_1,\widetilde A_2)\) with \((C,D)=(\varnothing_{0,n_2},A_2)\) via \(X:=(0_{n_2,n_1}\ \,I_{n_2})\) satisfies \(B=DX\) and \(C_e^{\mathrm{c}}X=(0_{n_2,n_1}\ \,eI_{n_2})=\Pi_1(\widetilde A_1)_e^{\mathrm{c}}\preceq_{\mathrm{c}}(\widetilde A_1)_e^{\mathrm{c}}\) for the partial permutation matrix \(\Pi_1:=(0_{n_2,n_1}\ \,I_{n_2}\ \,0_{n_2,p_1})\); reversing the comparison via \(X':=\binom{0_{n_1,n_2}}{I_{n_2}}\) satisfies \(A_2=\widetilde A_2 X'\) and \((\widetilde A_1)_e^{\mathrm{c}}X'=(0_{n_2,n_1}\ \,I_{n_2}\ \,0_{n_2,p_1})^{\mathsf T} C_e^{\mathrm{c}}\preceq_{\mathrm{c}} C_e^{\mathrm{c}}\), yielding
\[
 V(A_1\oplus A_2)-V(A_1\ \,0_{p_1,n_2})=V(A_2)-V(\varnothing_{0,n_2}).
\]
In (14), comparing \((A_1,0_{p_1,n_2})\) with \((\varnothing_{0,0},\varnothing_{0,n_2})\) via \(Y:=\varnothing_{p_1,0}\) (using \(\varnothing_{p_1,0}=(A_1)_e^{\mathrm{r}}\varnothing_{p_1+n_1,0}\preceq_{\mathrm{r}}(A_1)_e^{\mathrm{r}}\)) and in reverse via \(Y':=\varnothing_{0,p_1}\) (using \(\varnothing_{0,p_1+n_1}=\varnothing_{0,0}\varnothing_{0,p_1+n_1}\preceq_{\mathrm{r}}(\varnothing_{0,0})_e^{\mathrm{r}}\)) yields
\[
 V(A_1\ \,0_{p_1,n_2})-V(A_1)=V(\varnothing_{0,n_2})-V(\varnothing_{0,0}).
\]
Adding the two identities and applying \(V(\varnothing_{0,0})=0\) gives \(V(A_1\oplus A_2)=V(A_1)+V(A_2)\) for all \(A_1,A_2\in\operatorname{Mat}(\mathcal R)\).
Comparing \((\varnothing_{0,0},\varnothing_{p,0})\) with \((\varnothing_{0,0},\varnothing_{0,0})\) via \(X=\varnothing_{0,0}\) in (13) gives \(V(\varnothing_{p,0})=V(\varnothing_{0,0})=0\), comparing \((\varnothing_{0,0},\varnothing_{0,n})\) with \((\varnothing_{0,0},\varnothing_{0,0})\) via \(Y=\varnothing_{0,0}\) in (14) gives \(V(\varnothing_{0,n})=0\), and \(0_{p,n}=\varnothing_{p,0}\oplus\varnothing_{0,n}\) gives \(V(0_{p,n})=0\) for every zero matrix.
Finally, comparing \((\varnothing_{0,n},\varnothing_{0,n})\) with \((\varnothing_{0,n},M)\) (\(M\in M_{p,n}(\mathcal R)\)) via \(X=I_n\) and \(\varnothing_{0,n}=\varnothing_{0,p}M\preceq_{\mathrm{c}} M\) in (13) gives \(0\le V(M)\).

For bilateral valuations, note the exact block identity
\[
 S_{\mathrm{L}}(C,D_0)\begin{pmatrix}I_m&0\\0&U\end{pmatrix}
 =\begin{pmatrix}eI_m&0\\ C&D_0 U\end{pmatrix}
 =S_{\mathrm{L}}(C,D_0 U)                                               \tag{22}
\]
for \(C\in M_{q,m}(\mathcal R)\), \(D_0\in M_{q,\ell_0}(\mathcal R)\), and \(U\in M_{\ell_0,k}(Z(\mathcal R))\).
Setting \(\ell_0=k\) and \(U=I_k\) (\(I_k\preceq_{\mathrm{r}} I_k\) by reflexivity) recovers the first implication of (9) from the combined comparison \(S_{\mathrm{L}}(A,B)\bigl(\begin{smallmatrix}T&L\\0&I_k\end{smallmatrix}\bigr)\preceq_{\mathrm{c}} S_{\mathrm{L}}(C,D_0)\bigl(\begin{smallmatrix}I_m&0\\0&U\end{smallmatrix}\bigr)\implies V_{\mathrm{L}}(A,B)\le V_{\mathrm{L}}(C,D_0)\), setting \((C,D_0)=(A,B)\) with \(T=I_n,L=0\) and renaming \((k,\ell)\) recovers the second implication by reflexivity of \(\preceq_{\mathrm{c}}\), and composing the first implication at \(D=D_0 U\) with the second implication on \((C,D_0,U)\) recovers the combined comparison unconditionally; transposition gives the same equivalence for (10).
On any compatible space \(\mathcal X\), taking \(B=C=\varnothing_{p,0}\) in (11) gives \(V_{\mathrm{L}}(A,\varnothing_{p,0})=0\).
Because \(\varnothing_{0,\ell}\in M_{0,\ell}(Z(\mathcal R))\) and \(\varnothing_{k,0}\in M_{k,0}(Z(\mathcal R))\) are partial permutation matrices, Definition 1 gives \(\varnothing_{0,\ell}\preceq_{\mathrm{r}} I_0\) and \(\varnothing_{k,0}\preceq_{\mathrm{r}} I_k\).
Applying central mark contraction in (9) to \((A,\varnothing_{p,0})\) with \(U=\varnothing_{0,\ell}\) (\(\varnothing_{p,0}U=0_{p,\ell}\)) gives \(V_{\mathrm{L}}(A,0_{p,\ell})\le V_{\mathrm{L}}(A,\varnothing_{p,0})=0\), while applying it to arbitrary \((A,B)\) (\(B\in M_{p,k}(\mathcal R)\)) with \(U=\varnothing_{k,0}\) (\(BU=\varnothing_{p,0}\)) gives \(0=V_{\mathrm{L}}(A,\varnothing_{p,0})\le V_{\mathrm{L}}(A,B)\); in particular \(V_{\mathrm{L}}(A,0_{p,k})=0\).
Comparing \((A,B)\) with \((\varnothing_{p,0},B)\) (\(m=0\), \(S_{\mathrm{L}}(\varnothing_{p,0},B)=B\)) via \(T=\varnothing_{n,0}\) and \(L=0_{n,k}\) gives \(S_{\mathrm{L}}(A,B)\binom{0_{n,k}}{I_k}=\binom{0_{n,p}}{I_p}B\preceq_{\mathrm{c}} B=S_{\mathrm{L}}(\varnothing_{p,0},B)\), so \(V_{\mathrm{L}}(A,B)\le V_{\mathrm{L}}(\varnothing_{p,0},B)\), and transposition to \(\mathcal X^{\mathrm{op}}\) gives \(V_{\mathrm{R}}(A',0_{k,n})=0\) and \(0\le V_{\mathrm{R}}(A',B')\le V_{\mathrm{R}}(\varnothing_{0,n},B')\).
Evaluating (12) at \(n=1\) and \(A=0_{1,1}\) now yields \(V_{\mathrm{R}}(\varnothing_{0,1},1)=V_{\mathrm{L}}(\varnothing_{1,0},1)=1\).

To compare Definition 2 with [C1186 v2, Definition 2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum), where \(D_{\mathrm{L}}(A,B)=\bigl(\begin{smallmatrix}-A&B\\ eI_n&0\end{smallmatrix}\bigr)\), let \(\Pi_{n,p}:=\bigl(\begin{smallmatrix}0&I_n\\ I_p&0\end{smallmatrix}\bigr)\in M_{n+p,p+n}(\mathcal R)\).
Both \(\Pi_{n,p}\) and \(\Pi_{n,p}^{\mathsf T}\) are partial permutation matrices with \(\Pi_{n,p}^{\mathsf T}\Pi_{n,p}=I_{p+n}\) and \(S_{\mathrm{L}}(-A,B)=\Pi_{n,p}D_{\mathrm{L}}(A,B)\), so multiplication and partial-permutation compatibility give
\[
 S_{\mathrm{L}}(-A,B)\begin{pmatrix}T&L\\0&I_k\end{pmatrix}\preceq_{\mathrm{c}} S_{\mathrm{L}}(-C,D_0 U)
 \iff
 D_{\mathrm{L}}(A,B)\begin{pmatrix}T&L\\0&I_k\end{pmatrix}\preceq_{\mathrm{c}} D_{\mathrm{L}}(C,D_0)\begin{pmatrix}I_m&0\\0&U\end{pmatrix}.
\]
At empty fitting background \(-\varnothing=\varnothing\), normalization and (12) are unaffected by \(\iota(A,B)=(-A,B)\).
For splitting (11), at \(e=1\) we have \(1-e=0\) and \(-(A\ \,0)=(-A\ \,0)\), while at \(e=0\) (\(eI=0\)) the involutive multiplier \(T=\operatorname{diag}(I_n,-I_{k_1})\) and \(L=0\) give the exact matrix equality \(S_{\mathrm{L}}((-A\ \,B),C)\operatorname{diag}(T,I_{k_2})=S_{\mathrm{L}}((-A\ \,-B),C)\) (and \(S_{\mathrm{L}}(-A,B)\operatorname{diag}(-I_n,I_k)=S_{\mathrm{L}}(A,B)\), with the transpose identity on \(\mathcal X^{\mathrm{op}}\)), so \(V\mapsto V\circ\iota\) is an affine order-homeomorphism on every compatible space and every \(V\in\operatorname{Spec}(\mathcal X)\) at \(e=0\) already satisfies \(V\circ\iota=V\) pointwise.
Whenever \(-1\preceq_{\mathrm{c}} 1\) and \(-1\preceq_{\mathrm{r}} 1\), direct-sum compatibility gives \(\Sigma_{n,p}:=(-I_n)\oplus I_p=(-1)^{\oplus n}\oplus 1^{\oplus p}\preceq_{\mathrm{c}} I_{n+p}\), so for any \((A,B)\in M_{p,n}(\mathcal R)\times M_{p,k}(\mathcal R)\) setting \((C,D)=(A,B)\), \(T=-I_n\), and \(L=0_{n,k}\) in (9) yields
\[
 S_{\mathrm{L}}(-A,B)\begin{pmatrix}-I_n&0\\0&I_k\end{pmatrix}
 =\begin{pmatrix}-eI_n&0\\ A&B\end{pmatrix}
 =\Sigma_{n,p}S_{\mathrm{L}}(A,B)
 \preceq_{\mathrm{c}} S_{\mathrm{L}}(A,B)
 \quad\Longrightarrow\quad V_{\mathrm{L}}(-A,B)\le V_{\mathrm{L}}(A,B),
\]
and replacing \(A\) by \(-A\) gives \(V_{\mathrm{L}}(-A,B)=V_{\mathrm{L}}(A,B)\) (and dually \(V_{\mathrm{R}}(-A',B')=V_{\mathrm{R}}(A',B')\) on \(\mathcal X^{\mathrm{op}}\)) pointwise for every individual \(V\in\operatorname{Spec}(\mathcal X)\).
Notice \(-1\preceq_{\mathrm{c}} 1\) and \(-1\preceq_{\mathrm{r}} 1\) hold on \((\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\), and on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) whenever \(\|(-1)\oplus I_r\|\le 1\) for all \(r\ge 0\); by contrast, equipping \(\mathbb C^m\) (\(m\ge 0\)) with \(\|v\|_{(m)}:=\sum_{i=1}^m|v_i|+\frac{1}{2}|\sum_{i=1}^m v_i|\) and \(M_{p,q}(\mathbb C)\) with the induced operator norm (\(\|0_{p,q}\|:=0\) for \(p=0\) or \(q=0\)) defines a matrix-normed algebra on \(\mathcal A=\mathbb C\) with \(\|\Pi\|\le 1\) on all \(\{0,1\}\) partial permutation matrices (as \(\sum_{j\in J}|v_j|+\frac{1}{2}|\sum_{j\in J}v_j|\le\sum_{j\in J}|v_j|+\frac{1}{2}\sum_{j\notin J}|v_j|+\frac{1}{2}|\sum_{j=1}^q v_j|\le\|v\|_{(q)}\)), yet at \(r=1\) one has \(\|((-1)\oplus I_1)\binom{1}{-1}\|=2>\frac{4}{3}=\|(1\oplus I_1)\binom{1}{-1}\|\) and \(\|(1\ \,1)((-1)\oplus I_1)\|=\frac{3}{2}>1=\|(1\ \,1)(1\oplus I_1)\|\), so \(-1\not\preceq_{\mathrm{c}}^{\mathrm{nm}} 1\) and \(-1\not\preceq_{\mathrm{r}}^{\mathrm{nm}} 1\).

### Minimal-preorder bootstrap at scale zero

Let \(\mathcal R\) be any unital associative ring and let \(\mathcal X=(\mathcal R,0,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) satisfy \(\preceq^0\subseteq\preceq\subseteq\preceq^{\mathrm{ex}}\).
Because every valuation (resp. tracial valuation) on \((\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\) restricts to one on \(\mathcal X\), it suffices by [C1186 v2, Items 1 and 3](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity) to take \(V\in\operatorname{Spec}(\mathcal R,0,\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\) (resp. \(V_{\mathrm{tr}}\in\operatorname{Spec}_{\mathrm{tr}}(\mathcal R,0,\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\)) and prove that it comes from a normalized Sylvester matrix rank on \(\mathcal R\).

First let \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(\mathcal R,0,\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\), and put \(r_{\mathrm{L}}(B):=V_{\mathrm{L}}(\varnothing_{p,0},B)\) and \(r_{\mathrm{R}}(B):=V_{\mathrm{R}}(\varnothing_{0,k},B)\) for \(B\in M_{p,k}(\mathcal R)\).
We already have \(r_{\mathrm{L}}(0_{p,k})=r_{\mathrm{R}}(0_{p,k})=0\), \(r_{\mathrm{L}}(1)=r_{\mathrm{R}}(1)=1\), \(V_{\mathrm{L}}(A,B)=r_{\mathrm{L}}(A\ \,B)-r_{\mathrm{L}}(A)\ge 0\), and \(V_{\mathrm{R}}(A',B')=r_{\mathrm{R}}\binom{A'}{B'}-r_{\mathrm{R}}(A')\ge 0\).
Every permutation matrix \(P\in M_{k,k}(\mathcal R)\) lies in \(M_{k,k}(Z(\mathcal R))\) with \(P\preceq_{\mathrm{r}}^0 I_k\) and \(P^{\mathsf T}\preceq_{\mathrm{r}}^0 I_k\), so central mark contraction in (9) gives \(r_{\mathrm{L}}(BP)=r_{\mathrm{L}}(B)\).
For any \(B\in M_{p,n}(\mathcal R)\) and any \(X\in M_{n,k}(\mathcal R)\), comparing \((B,BX)\) with \((B,0_{p,k})\) in (9) via \(T=I_n\) and \(L=-X\in M_{n,k}(\mathcal R)\) produces the exact matrix equality \(S_{\mathrm{L}}(B,BX)\bigl(\begin{smallmatrix}I_n&-X\\0&I_k\end{smallmatrix}\bigr)=S_{\mathrm{L}}(B,0_{p,k})\) at \(e=0\), so \(0\le V_{\mathrm{L}}(B,BX)\le V_{\mathrm{L}}(B,0_{p,k})=0\).
Hence \(r_{\mathrm{L}}(B)=r_{\mathrm{L}}(B)+V_{\mathrm{L}}(B,BX)=r_{\mathrm{L}}(B\ \,BX)=r_{\mathrm{L}}(BX\ \,B)=r_{\mathrm{L}}(BX)+V_{\mathrm{L}}(BX,B)\ge r_{\mathrm{L}}(BX)\), establishing **right-factor monotonicity** \(r_{\mathrm{L}}(BX)\le r_{\mathrm{L}}(B)\) for arbitrary \(X\in M_{n,k}(\mathcal R)\) using internal variable substitution alone.
Transposition to \(\mathcal X^{\mathrm{op}}\) establishes **left-factor monotonicity** \(r_{\mathrm{R}}(YB)\le r_{\mathrm{R}}(B)\) for arbitrary \(Y\in M_{q,p}(\mathcal R)\).

Next, for any partial permutation matrix \(\Pi\in M_{p,q}(\mathcal R)\) and \(C\in M_{q,k}(\mathcal R)\), \(S_{\mathrm{L}}(\varnothing_{p,0},\Pi C)=\Pi C\preceq_{\mathrm{c}}^0 C=S_{\mathrm{L}}(\varnothing_{q,0},C)\) gives \(r_{\mathrm{L}}(\Pi C)\le r_{\mathrm{L}}(C)\) (and dually \(r_{\mathrm{R}}(C\Pi)\le r_{\mathrm{R}}(C)\)).
In particular, for any \(X\in M_{p,q}(\mathcal R)\), \(M:=\bigl(\begin{smallmatrix}0_{p,p}&X\\0_{q,p}&0_{q,q}\end{smallmatrix}\bigr)\in M_{p+q,p+q}(\mathcal R)\) satisfies \(M=\binom{I_p}{0}X(0\ \,I_q)\) and \(X=(I_p\ \,0)M\binom{0}{I_q}\) where all four outer factors are partial permutation matrices (and right/left multipliers in \(\operatorname{Mat}(\mathcal R)\)), so both \(r_{\mathrm{L}}(M)=r_{\mathrm{L}}(X)\) and \(r_{\mathrm{R}}(M)=r_{\mathrm{R}}(X)\) hold under \(\preceq^0\).
Furthermore, \(I_{p+q}+M=\bigl(\begin{smallmatrix}I_p&X\\0&I_q\end{smallmatrix}\bigr)\) has two-sided inverse \(\bigl(\begin{smallmatrix}I_p&-X\\0&I_q\end{smallmatrix}\bigr)\) over \(\mathcal R\), so right-factor monotonicity of \(r_{\mathrm{L}}\) gives \(r_{\mathrm{L}}(I_{p+q}+M)=r_{\mathrm{L}}(I_{p+q})\) and left-factor monotonicity of \(r_{\mathrm{R}}\) gives \(r_{\mathrm{R}}(I_{p+q}+M)=r_{\mathrm{R}}(I_{p+q})\).
By splitting and zero-padding invariance \(r_{\mathrm{L}}\binom{C_1}{0}=r_{\mathrm{L}}(C_1)\) (both \(\binom{I}{0}\) and \((I\ \,0)\) are partial permutation matrices), \(r_{\mathrm{L}}(I_{n+1})=r_{\mathrm{L}}\binom{I_n}{0}+V_{\mathrm{L}}\bigl(\binom{I_n}{0},\binom{0}{1}\bigr)\), and comparing \((\varnothing_{1,0},1)\) with \(\bigl(\binom{I_n}{0_{1,n}},\binom{0_{n,1}}{1}\bigr)\) (whose augmented pencil in \(M_{2n+1,n+1}(\mathcal R)\) has \(2n\) rows above \((0_{1,n}\ \,1)\)) via \(T=\varnothing_{0,n}\), \(L=\varnothing_{0,1}\), \(\Pi=(0_{1,2n}\ \,1)\) and in reverse via \(T=\varnothing_{n,0}\), \(L=0_{n,1}\), \(\Pi'=\binom{0_{2n,1}}{1}\) gives \(V_{\mathrm{L}}\bigl(\binom{I_n}{0},\binom{0}{1}\bigr)=1\), so \(r_{\mathrm{L}}(I_d)=d\) and dually \(r_{\mathrm{R}}(I_d)=d\) for all \(d\ge 0\).
Applying (12) to \(M\) therefore yields \((p+q)-r_{\mathrm{L}}(X)=(p+q)-r_{\mathrm{R}}(X)\), so \(r_{\mathrm{L}}=r_{\mathrm{R}}=:r\) on all of \(\operatorname{Mat}(\mathcal R)\).
Consequently \(r\) simultaneously inherits right-factor monotonicity from \(r_{\mathrm{L}}\) and left-factor monotonicity from \(r_{\mathrm{R}}\): \(r(YBX)\le r(BX)\le r(B)\) for all compatible matrices \(Y,B,X\) over \(\mathcal R\).
The triangular inequality \(r\bigl(\begin{smallmatrix}C_1&H\\0&C_2\end{smallmatrix}\bigr)\ge r(C_1)+r(C_2)\) and direct-sum additivity \(r(C_1\oplus C_2)=r(C_1)+r(C_2)\) in [C1186 v2](Yin_C_A1186_v2.md#exact-bilateral-valuations-over-an-arbitrary-unital-ring) use only the partial permutation matrices \(K_1=(0_{p_2,p_1}\ \,I_{p_2})\) and \(K_1=\binom{0_{p_1,p_2}}{I_{p_2}}\), and subadditivity \(r(X_1+X_2)\le r(X_1)+r(X_2)\) follows from \(X_1+X_2=(I_p\ \,I_p)(X_1\oplus X_2)\binom{I_k}{I_k}\) via full two-sided factor monotonicity.
Hence \(r\) is a normalized Sylvester matrix rank on \(\mathcal R\), proving the first equality of (15).

Similarly, let \(V\in\operatorname{Spec}_{\mathrm{tr}}(\mathcal R,0,\preceq_{\mathrm{c}}^0,\preceq_{\mathrm{r}}^0)\).
By Item 1, \(V(0_{p,n})=0\), \(V(1)=1\), and \(V(A_1\oplus A_2)=V(A_1)+V(A_2)\).
At \(e=0\), for any \(D\in M_{q,m}(\mathcal R)\) and \(X\in M_{m,n}(\mathcal R)\), taking \(A=\varnothing_{0,n}\) and \(C=\varnothing_{0,m}\) in (13) gives \(A_0^{\mathrm{c}}=0_{n,n}\), \(C_0^{\mathrm{c}}X=0_{m,n}=\Pi A_0^{\mathrm{c}}\preceq_{\mathrm{c}}^0 A_0^{\mathrm{c}}\) (for the partial permutation matrix \(\Pi=0_{m,n}\)), and \(DX\preceq_{\mathrm{c}}^0 DX\) by reflexivity, so \(V(DX)\le V(D)\); symmetrically, taking \(A=\varnothing_{p,0}\) and \(C=\varnothing_{q,0}\) in (14) gives \(V(YD)\le V(D)\) for every \(Y\in M_{p,q}(\mathcal R)\).
Now let \(C_1\in M_{p_1,n_1}(\mathcal R)\), \(C_2\in M_{p_2,n_2}(\mathcal R)\), and \(H\in M_{p_1,n_2}(\mathcal R)\) (\(p_1,p_2,n_1,n_2\ge 0\)).
The block-swap permutation matrices \(P_{\mathrm{row}}:=\bigl(\begin{smallmatrix}0_{p_2,p_1}&I_{p_2}\\ I_{p_1}&0_{p_1,p_2}\end{smallmatrix}\bigr)\) and \(P_{\mathrm{col}}:=\bigl(\begin{smallmatrix}0_{n_1,n_2}&I_{n_1}\\ I_{n_2}&0_{n_2,n_1}\end{smallmatrix}\bigr)\) satisfy \(P_{\mathrm{row}}P_{\mathrm{row}}^{\mathsf T}=I_{p_2+p_1}\), \(P_{\mathrm{col}}P_{\mathrm{col}}^{\mathsf T}=I_{n_1+n_2}\), and \(P_{\mathrm{row}}\bigl(\begin{smallmatrix}C_1&H\\ 0_{p_2,n_1}&C_2\end{smallmatrix}\bigr)P_{\mathrm{col}}=\bigl(\begin{smallmatrix}C_2&0_{p_2,n_1}\\ H&C_1\end{smallmatrix}\bigr)\), so two-sided factor monotonicity gives \(V\bigl(\begin{smallmatrix}C_1&H\\ 0_{p_2,n_1}&C_2\end{smallmatrix}\bigr)=V\bigl(\begin{smallmatrix}C_2&0_{p_2,n_1}\\ H&C_1\end{smallmatrix}\bigr)\).
Apply (13) at \(e=0\) with \(A:=\varnothing_{0,n_1}\in M_{0,n_1}(\mathcal R)\), \(B:=C_1\in M_{p_1,n_1}(\mathcal R)\), \(C:=(C_2\ \,0_{p_2,n_1})\in M_{p_2,n_2+n_1}(\mathcal R)\), \(D:=(H\ \,C_1)\in M_{p_1,n_2+n_1}(\mathcal R)\), and \(X:=\binom{0_{n_2,n_1}}{I_{n_1}}\in M_{n_2+n_1,n_1}(\mathcal R)\): then \(DX=C_1=B\) (so \(B\preceq_{\mathrm{c}}^0 DX\) by reflexivity) and \(C_0^{\mathrm{c}}X=\binom{0_{n_2+n_1,n_2+n_1}}{(C_2\ \,0_{p_2,n_1})}\binom{0_{n_2,n_1}}{I_{n_1}}=0_{n_2+n_1+p_2,n_1}=\Pi_0 A_0^{\mathrm{c}}\preceq_{\mathrm{c}}^0 A_0^{\mathrm{c}}\) for the zero partial permutation matrix \(\Pi_0:=0_{n_2+n_1+p_2,n_1}\) and \(A_0^{\mathrm{c}}=0_{n_1,n_1}\).
Hence (13) gives \(V(C_1)-V(\varnothing_{0,n_1})\le V\bigl(\begin{smallmatrix}C_2&0_{p_2,n_1}\\ H&C_1\end{smallmatrix}\bigr)-V(C_2\ \,0_{p_2,n_1})\); because \(V(\varnothing_{0,n_1})=0\) and \(V(C_2\ \,0_{p_2,n_1})=V(C_2\oplus\varnothing_{0,n_1})=V(C_2)\), it follows that \(V\bigl(\begin{smallmatrix}C_1&H\\ 0_{p_2,n_1}&C_2\end{smallmatrix}\bigr)\ge V(C_1)+V(C_2)\).
Thus \(V\) satisfies all normalized Sylvester matrix rank axioms of [JZLA20, Section 2.4](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures), proving the second equality of (15).
On any unital complex algebra \(\mathcal A\), Item 1 established \(\preceq_{\mathrm{c}}^0\subseteq\preceq_{\mathrm{c}}^{\mathrm{sc}}\) and \(\preceq_{\mathrm{r}}^0\subseteq\preceq_{\mathrm{r}}^{\mathrm{sc}}\), while every \(U\in M_{p,q}(\mathbb C)\) and \(W\in M_{m,n}(\mathbb C)\) act on \(\operatorname{Mat}(\mathcal A)\) as \((U\cdot 1_{\mathcal A})\in M_{p,q}(\mathcal A)\) and \((W\cdot 1_{\mathcal A})\in M_{m,n}(\mathcal A)\), so \(\preceq_{\mathrm{c}}^{\mathrm{sc}}\subseteq\preceq_{\mathrm{c}}^{\mathrm{ex}}\) and \(\preceq_{\mathrm{r}}^{\mathrm{sc}}\subseteq\preceq_{\mathrm{r}}^{\mathrm{ex}}\), giving the scalar-contraction corollary at \(e=0\).

### Complementarity and the essential-selfadjointness defect

Let \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) be a compatible noncommutative space and assume \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) satisfies conditions 2–3 of Definition 2 together with (16).
By Item 1, \(V_{\mathrm{L}}(A,0_{p,k})=0\) and \(V_{\mathrm{R}}(A',0_{k,n})=0\).
Evaluating the first equation of (16) at \(p=1,n=0\) (\(A=\varnothing_{1,0}\), so \(eA=\varnothing_{1,0}\) and \(V_{\mathrm{R}}(\varnothing_{1,0},\varnothing_{1,0})=0\)) yields \(V_{\mathrm{L}}(\varnothing_{1,0},1)=1\); evaluating the second equation of (16) at \(p=0,n=1\) (\(A=\varnothing_{0,1}\)) yields \(V_{\mathrm{R}}(\varnothing_{0,1},1)=1\).

At \(e=0\) on \((\mathcal R,0,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) with \(\preceq^0\subseteq\preceq\subseteq\preceq^{\mathrm{ex}}\), every valuation \(V\) of Definition 2 comes by Item 2 from a normalized Sylvester rank \(r\) via \(V_{\mathrm{L}}(A,B)=r(A\ \,B)-r(A)\) and \(V_{\mathrm{R}}(A',B')=r\binom{A'}{B'}-r(A')\), and since \(I_p=(A\ \,I_p)\binom{0_{n,p}}{I_p}\) and \((A\ \,I_p)=I_p(A\ \,I_p)\) give \(r(A\ \,I_p)=r(I_p)=p\), one has \(V_{\mathrm{L}}(A,I_p)+V_{\mathrm{R}}(0_{p,n},A)=(p-r(A))+r(A)=p\) and dually \(V_{\mathrm{R}}(A,I_n)+V_{\mathrm{L}}(0_{p,n},A)=(n-r(A))+r(A)=n\).
Conversely, if \(V\) satisfies conditions 2–3 and (16) at \(e=0\), the proof of Item 2 up to \(r_{\mathrm{L}}(I_p)=p\) and \(r_{\mathrm{R}}(I_n)=n\) uses only conditions 2–3 and the two normalizations \(V_{\mathrm{L}}(\varnothing,1)=V_{\mathrm{R}}(\varnothing,1)=1\).
Comparing \((I_p,A)\) with \((I_p,0_{p,n})\) in (9) via \(T=I_p\) and \(L=-A\) gives \(0\le V_{\mathrm{L}}(I_p,A)\le V_{\mathrm{L}}(I_p,0_{p,n})=0\), and permuting the two block columns of \((A\ \,I_p)\) by a permutation matrix over \(Z(\mathcal R)\) gives \(r_{\mathrm{L}}(A\ \,I_p)=r_{\mathrm{L}}(I_p\ \,A)=r_{\mathrm{L}}(I_p)+V_{\mathrm{L}}(I_p,A)=p\).
Hence \(V_{\mathrm{L}}(A,I_p)=r_{\mathrm{L}}(A\ \,I_p)-r_{\mathrm{L}}(A)=p-r_{\mathrm{L}}(A)\), while \(V_{\mathrm{R}}(0_{p,n},A)=V_{\mathrm{R}}(\varnothing_{0,n},A)=r_{\mathrm{R}}(A)\) (comparing \((0_{p,n},A)\) and \((\varnothing_{0,n},A)\) in (10) via \(T'=\varnothing_{0,p},L'=0\) and \(T'=\varnothing_{p,0},L'=0\)), so (16) gives \((p-r_{\mathrm{L}}(A))+r_{\mathrm{R}}(A)=p\), that is, \(r_{\mathrm{L}}(A)=r_{\mathrm{R}}(A)\) for every \(A\in M_{p,n}(\mathcal R)\), from which (12) follows immediately.

Now take \(e=1\) and \(\mathcal X=(\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) over a unital complex \(*\)-algebra \(\mathcal A\).
Suppose \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\) satisfies conditions 2–3 and (16).
If \(\mathcal A=\{0\}\), \(V_{\mathrm{L}}(\varnothing,1)=1\) and \(V_{\mathrm{L}}(\varnothing,0)=0\) already contradict \(1=0\), so \(\mathcal A\ne\{0\}\).
Because \(V_{\mathrm{L}}\) and \(\widetilde V_{\mathrm{L}}(A,B):=V_{\mathrm{R}}(A^*,B^*)\) satisfy left normalization, comparison, and splitting on \((\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), [C1068](Yin_C_A1068_v1.md#quadratic-observation) and [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) yield unique states \(\varphi_{\mathrm{L}}\) and \(\varphi_{\mathrm{R}}\) on \(\mathcal A\) such that \(\varphi_{\mathrm{L}}(y^*y)=V_{\mathrm{L}}(\varnothing,y)\) and \(\varphi_{\mathrm{R}}(yy^*)=V_{\mathrm{R}}(\varnothing,y)\) for all \(y\in\mathcal A\) (and more generally \(V_{\mathrm{L}}(\varnothing,b)=\sum_{i=1}^q\varphi_{\mathrm{L}}(b_i^*b_i)\) for \(b\in\mathcal A^q\)).
Fix \(x\in\mathcal A\) and \(t>0\), and test the first identity of (16) at \(p=n=1\) on \(A=\sqrt t\,x\in M_{1,1}(\mathcal A)\):
\[
 1-V_{\mathrm{L}}(\sqrt t\,x,1)=V_{\mathrm{R}}(\sqrt t\,x,\sqrt t\,x).  \tag{23}
\]
On the right-hand side of (23), Item 1 gives \(V_{\mathrm{R}}(\sqrt t\,x,\sqrt t\,x)\le V_{\mathrm{R}}(\varnothing_{0,1},\sqrt t\,x)=t\,\varphi_{\mathrm{R}}(xx^*)\).
On the left-hand side of (23), set \(b_t:=\binom{-\sqrt t\,x^*}{1-txx^*}\in M_{2,1}(\mathcal A)\) and compare \((\sqrt t\,x,1)\) with \((\varnothing_{2,0},b_t)\) in (9) via \(T:=\varnothing_{1,0}\in M_{1,0}(\mathcal A)\) and \(L:=-\sqrt t\,x^*\in M_{1,1}(\mathcal A)\).
Because \(S_{\mathrm{L}}(\sqrt t\,x,1)\binom{-\sqrt t\,x^*}{1}=b_t=S_{\mathrm{L}}(\varnothing_{2,0},b_t)\), (9) and splitting give
\[
 V_{\mathrm{L}}(\sqrt t\,x,1)\le V_{\mathrm{L}}(\varnothing_{2,0},b_t)
 =t\,\varphi_{\mathrm{L}}(xx^*)+\varphi_{\mathrm{L}}\bigl((1-txx^*)^2\bigr)
 =1-t\,\varphi_{\mathrm{L}}(xx^*)+t^2\varphi_{\mathrm{L}}\bigl((xx^*)^2\bigr).
\]
Substituting both bounds into (23) gives
\[
 t\,\varphi_{\mathrm{L}}(xx^*)-t^2\varphi_{\mathrm{L}}\bigl((xx^*)^2\bigr)
 \le 1-V_{\mathrm{L}}(\sqrt t\,x,1)
 =V_{\mathrm{R}}(\sqrt t\,x,\sqrt t\,x)
 \le t\,\varphi_{\mathrm{R}}(xx^*)
\]
for every \(t>0\).
Dividing by \(t>0\) and letting \(t\downarrow 0\) yields \(\varphi_{\mathrm{L}}(xx^*)\le\varphi_{\mathrm{R}}(xx^*)\) for every \(x\in\mathcal A\); applying the second identity of (16) on \(A=\sqrt t\,x^*\) symmetrically yields \(\varphi_{\mathrm{R}}(xx^*)\le\varphi_{\mathrm{L}}(xx^*)\).
Thus \(\varphi_{\mathrm{L}}(xx^*)=\varphi_{\mathrm{R}}(xx^*)\) for all \(x\in\mathcal A\), and polarization gives \(\varphi_{\mathrm{L}}=\varphi_{\mathrm{R}}=:\varphi\) on all of \(\mathcal A\).

Equivalence of left and right boundedness now follows from \(\varphi(x^*a^*ax)\le K_a\varphi(x^*x)\) and \(\varphi(ybb^*y^*)\le K'_b\varphi(yy^*)\) exactly as in [C1186 v2](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions), and when bounded, [C1068](Yin_C_A1068_v1.md#recognition) identifies both \(V_{\mathrm{L}}\) and \(\widetilde V_{\mathrm{L}}\) uniquely with formula (16) of [C1186 v2](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity).
Conversely, for any bounded valuation \(V\) of Definition 2 with bounded-GNS state \(\varphi\) and \(T:=\pi_\varphi(A)\in\mathcal B(H_\varphi^n,H_\varphi^p)\), the resolvent operator identity \((I_p+TT^*)^{-1}+T(I_n+T^*T)^{-1}T^*=I_p\) in \(\mathcal B(H_\varphi^p)\), evaluated against \((e_i\Omega_\varphi)_{i=1}^p\) and summed over \(i=1,\dots,p\) via \(V_{\mathrm{R}}(A,A)=V_{\mathrm{L}}(A^*,A^*)\), establishes both equations of (16).
For bounded \(V\), if \(\varphi\) is tracial then \(V_{\mathrm{R}}(A,A)=V_{\mathrm{L}}(A^*,A^*)=\sum_{i=1}^p\langle e_i\Omega_\varphi,T(I_n+T^*T)^{-1}T^*e_i\Omega_\varphi\rangle=(\operatorname{Tr}_p\otimes\varphi)(T(I_n+T^*T)^{-1}T^*)=(\operatorname{Tr}_n\otimes\varphi)(T^*(I_p+TT^*)^{-1}T)=V_{\mathrm{L}}(A,A)\); conversely, if \(V_{\mathrm{L}}(A,A)=V_{\mathrm{R}}(A,A)\) for all \(A\in M_{1,1}(\mathcal A)\), testing \(A=\sqrt t\,x\) and dividing by \(t\downarrow 0\) gives \(\varphi(x^*x)=\varphi(xx^*)\) for all \(x\in\mathcal A\), so \(\varphi\) is tracial by [C1186 v2, Item 4](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity).

For an arbitrary (possibly unbounded) state \(\varphi\) on \(\mathcal A\ne\{0\}\) and its canonical valuation \(V^{(\varphi)}\) in [C1186 v2, (20)](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions) with \(V_{\mathrm{R}}^{(\varphi)}(A',B')=V_{\mathrm{L}}^{(\varphi)}((A')^*,(B')^*)\), fix \(A\in M_{p,n}(\mathcal A)\) and define the closed subspaces \(\mathcal G_A:=\overline{\{(z\Omega_\varphi,-(Az)\Omega_\varphi)\mid z\in\mathcal A^n\}}\) and \(J_{p,n}(\mathcal G_{A^*}):=\overline{\{((A^*w)\Omega_\varphi,w\Omega_\varphi)\mid w\in\mathcal A^p\}}\) inside \(H_\varphi^n\oplus H_\varphi^p\).
For every \(z\in\mathcal A^n\) and \(w\in\mathcal A^p\),
\[
 \bigl\langle(z\Omega_\varphi,-(Az)\Omega_\varphi),\,((A^*w)\Omega_\varphi,w\Omega_\varphi)\bigr\rangle_{H_\varphi^n\oplus H_\varphi^p}
 =\varphi\bigl((A^*w)^*z\bigr)-\varphi\bigl(w^*(Az)\bigr)
 =\varphi(w^*Az)-\varphi(w^*Az)=0,
\]
so \(\mathcal G_A\perp J_{p,n}(\mathcal G_{A^*})\) and \(H_\varphi^n\oplus H_\varphi^p=\mathcal G_A\oplus\mathcal D_A\oplus J_{p,n}(\mathcal G_{A^*})\) orthogonally.
Putting \(\xi_i:=(0,e_i\Omega_\varphi)\in H_\varphi^n\oplus H_\varphi^p\) (\(\|\xi_i\|^2=1\)) for \(1\le i\le p\), the \(i\)-th summand of \(V_{\mathrm{L}}^{(\varphi)}(A,I_p)\) is \(\inf_{z\in\mathcal A^n}(\|(e_i-Az)\Omega_\varphi\|^2+\|z\Omega_\varphi\|^2)=\operatorname{dist}(\xi_i,\mathcal G_A)^2=1-\|P_{\mathcal G_A}\xi_i\|^2\).
Similarly, the \(i\)-th column of \(A^*\) is \(A^*e_i\), so substituting \(r:=e_i-w\in\mathcal A^p\) as \(w\) ranges over \(\mathcal A^p\) rewrites the \(i\)-th summand of \(V_{\mathrm{R}}^{(\varphi)}(A,A)=V_{\mathrm{L}}^{(\varphi)}(A^*,A^*)\) as
\[
 \inf_{w\in\mathcal A^p}\bigl(\|(A^*e_i-A^*w)\Omega_\varphi\|_{H_\varphi^n}^2+\|w\Omega_\varphi\|_{H_\varphi^p}^2\bigr)
 =\inf_{r\in\mathcal A^p}\bigl\|((A^*r)\Omega_\varphi,r\Omega_\varphi)-(0,e_i\Omega_\varphi)\bigr\|_{H_\varphi^n\oplus H_\varphi^p}^2
 =\operatorname{dist}\bigl(\xi_i,J_{p,n}(\mathcal G_{A^*})\bigr)^2
 =1-\bigl\|P_{J_{p,n}(\mathcal G_{A^*})}\xi_i\bigr\|^2.
\]
Summing over \(i=1,\dots,p\) and using \(1=\|P_{\mathcal G_A}\xi_i\|^2+\|P_{\mathcal D_A}\xi_i\|^2+\|P_{J_{p,n}(\mathcal G_{A^*})}\xi_i\|^2\) proves (17) (including \(p=0\), where both sides vanish).
On \(\mathcal A=\mathbb C[x]\) (\(x=x^*\)), Cauchy–Schwarz on \(\varphi(p^*xq)=\varphi((xp)^*q)\) shows that \(z\Omega_\varphi=0\implies(xz)\Omega_\varphi=0\), so multiplication by \(x\) defines a densely defined symmetric operator \(T_x^\circ\) on \(\mathbb C[x]\Omega_\varphi\subseteq H_\varphi\) with closure \(S:=\overline{T_x^\circ}\), adjoint \(S^*=(T_x^\circ)^*\), and \(\mathcal G_x=\{(u,-Su)\mid u\in\operatorname{dom}(S)\}\).
Explicitly, \((\eta,\xi)\in\mathcal D_x=\mathcal G_x^\perp\cap J_{1,1}(\mathcal G_x)^\perp\) holds if and only if \(\xi\in\operatorname{dom}(S^*)\), \(\eta=S^*\xi\in\operatorname{dom}(S^*)\), and \(S^*\eta=-\xi\).
If \(S=S^*\), then \(\mathcal G_x^\perp=\{(S^*w,w)\mid w\in\operatorname{dom}(S^*)\}=J_{1,1}(\mathcal G_x)\), so \(\mathcal D_x=\{0\}\) and \(V_{\mathrm{L}}^{(\varphi)}(x,1)+V_{\mathrm{R}}^{(\varphi)}(x,x)=1\).
Conversely, suppose \(S\ne S^*\).
Because \(S\) is symmetric and closed, \(\|(S\pm\mathrm i I)u\|^2=\|Su\|^2+\|u\|^2\) for all \(u\in\operatorname{dom}(S)\), so \(\operatorname{im}(S\pm\mathrm i I)\) are closed subspaces of \(H_\varphi\) with \((\operatorname{im}(S\pm\mathrm i I))^\perp=\ker(S^*\mp\mathrm i I)\).
At least one of \(\ker(S^*-\mathrm i I)\) or \(\ker(S^*+\mathrm i I)\) is nonzero: otherwise \(\operatorname{im}(S+\mathrm i I)=H_\varphi\), so every \(v\in\operatorname{dom}(S^*)\) would admit \(u\in\operatorname{dom}(S)\) with \((S+\mathrm i I)u=(S^*+\mathrm i I)v\), giving \(v-u\in\ker(S^*+\mathrm i I)=\{0\}\) and hence \(S^*=S\).
Choosing a nonzero \(\xi_\pm\in\ker(S^*\mp\mathrm i I)\) and setting \(\eta:=\pm\mathrm i\xi_\pm=S^*\xi_\pm\) gives \((\eta,\xi_\pm)\in\mathcal D_x\), and for every polynomial \(p\in\mathbb C[x]\), under the inner product \(\langle[u],[v]\rangle=\varphi(v^*u)\) (conjugate-linear in the second slot), \(\langle p(x)\Omega_\varphi,\xi_\pm\rangle=\langle\Omega_\varphi,\bar p(S^*)\xi_\pm\rangle=p(\mp\mathrm i)\langle\Omega_\varphi,\xi_\pm\rangle\).
Density of \(\mathbb C[x]\Omega_\varphi\) in \(H_\varphi\) forces \(\langle(0,\Omega_\varphi),(\eta,\xi_\pm)\rangle=\langle\Omega_\varphi,\xi_\pm\rangle\ne 0\), so \(\|P_{\mathcal D_x}(0,\Omega_\varphi)\|^2>0\) and \(V_{\mathrm{L}}^{(\varphi)}(x,1)+V_{\mathrm{R}}^{(\varphi)}(x,x)>1\).

### Verification of the three sharpness counterexamples

1. On \((\mathbb C,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\), let \(R_\alpha(A):=(I_p+\alpha AA^*)^{-1}\in M_{p,p}(\mathbb C)\) for finite \(\alpha>0\) (\(\alpha\ne 1\)) and \(R_\infty(A):=P_{\operatorname{im}A}^\perp\in M_{p,p}(\mathbb C)\) (with \(P_{\operatorname{im}\varnothing_{p,0}}^\perp=I_p\)), so \(V_{\mathrm{L}}^{(\alpha)}(A,B)=\operatorname{Tr}_k(B^*R_\alpha(A)B)=\operatorname{Tr}_p(R_\alpha(A)^{1/2}BB^*R_\alpha(A)^{1/2})\) for every \(\alpha\in(0,\infty]\setminus\{1\}\).
   Each pair \((V_{\mathrm{L}}^{(\alpha)},V_{\mathrm{R}}^{(\alpha)})\) satisfies \(V_{\mathrm{L}}^{(\alpha)}(\varnothing,1)=1\), additive splitting in \(B\) (since \(R_\alpha((A\ \,0))=R_\alpha(A)\)), empty-background identity \(V_{\mathrm{L}}^{(\alpha)}(\varnothing,M)=\operatorname{Tr}(M^*M)=\operatorname{Tr}(MM^*)=V_{\mathrm{R}}^{(\alpha)}(\varnothing,M)\) (hence (12)), and central contraction \(\operatorname{Tr}_\ell(U^*B^*R_\alpha(A)BU)=\operatorname{Tr}_k((R_\alpha(A)^{1/2}B)^*(R_\alpha(A)^{1/2}B)UU^*)\le V_{\mathrm{L}}^{(\alpha)}(A,B)\) whenever \(UU^*\le I_k\).
   Moreover, \(A_1\preceq_{\mathrm{r}}^{\mathrm{qu}} A_2\) means \(A_1 A_1^*\le A_2 A_2^*\), which implies \(R_\alpha(A_2)\le R_\alpha(A_1)\) for both finite \(\alpha>0\) and \(\alpha=\infty\) (\(\operatorname{im}A_1\subseteq\operatorname{im}A_2\)) and hence \(V_{\mathrm{L}}^{(\alpha)}(A_2,B)\le V_{\mathrm{L}}^{(\alpha)}(A_1,B)\); similarly \(B_1\preceq_{\mathrm{r}}^{\mathrm{qu}} B_2\) means \(B_1 B_1^*\le B_2 B_2^*\) and implies \(V_{\mathrm{L}}^{(\alpha)}(A,B_1)\le V_{\mathrm{L}}^{(\alpha)}(A,B_2)\), while at \(\alpha=\infty\) one also has \(P_{\operatorname{im}A}^\perp(B+AL)=P_{\operatorname{im}A}^\perp B\) and hence \(V_{\mathrm{L}}^{(\infty)}(A,B+AL)=V_{\mathrm{L}}^{(\infty)}(A,B)\).
   Yet the unique valuation on \((\mathbb C,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) evaluates on \((1,1)\) to \(1/2\), whereas \(V_{\mathrm{L}}^{(\alpha)}(1,1)=(1+\alpha)^{-1}\ne 1/2\) for \(\alpha\in(0,\infty)\setminus\{1\}\) and \(V_{\mathrm{L}}^{(\infty)}(1,1)=0\ne 1/2\), so coupled affine substitution in (9) fails for every \(\alpha\in(0,\infty]\setminus\{1\}\).
2. On \(\mathcal R=M_2(\mathbb C)\) at \(e=0\), for \(k\in\{0,1\}\) define \(V_{\mathrm{L}}^\flat(A,\varnothing):=0\), \(V_{\mathrm{L}}^\flat(A,b):=\mathbf 1_{b\notin A\mathcal R^n}\) (\(b\in\mathcal R^p\)), and \(V_{\mathrm{R}}^\flat(A',\varnothing):=0\), \(V_{\mathrm{R}}^\flat(A',b'):=\mathbf 1_{b'\notin\mathcal R^p A'}\) (\(b'\in M_{1,n}(\mathcal R)\)).
   Clearly \(V_{\mathrm{L}}^\flat(\varnothing,I_2)=1=V_{\mathrm{R}}^\flat(\varnothing,I_2)\), splitting when \(k_1+k_2\le 1\) holds trivially because one summand has width \(0\), and at \(n=1\) every \(M\in\mathcal R\) satisfies \(V_{\mathrm{L}}^\flat(\varnothing,M)=\mathbf 1_{M\ne 0}=V_{\mathrm{R}}^\flat(\varnothing,M)\), giving (12) at \(n=1\).
   If \((A,b)\) and \((C,d)\) satisfy the \(k=1\) affine substitution in (9) at \(e=0\), then \(AT=K_1 C\) and \(AL+b=K_1 d\), so whenever \(d\in C\mathcal R^m\), say \(d=Cy\), one has \(b=K_1 Cy-AL=A(Ty-L)\in A\mathcal R^n\), proving \(V_{\mathrm{L}}^\flat(A,b)\le V_{\mathrm{L}}^\flat(C,d)\); for central contraction with \(k,\ell\in\{0,1\}\) and \(u\in M_{k,\ell}(Z(\mathcal R))\) (\(Z(\mathcal R)=\mathbb C\cdot I_2\)), \(k=1,\ell=0\) gives \(bu=\varnothing\) (\(0\le V_{\mathrm{L}}^\flat(A,b)\)), \(k=0,\ell=1\) gives \(\varnothing u=0\in A\mathcal R^n\) (\(0\le 0\)), and \(k=\ell=1\) with \(b=Ay\) gives \(bu=A(yu)\in A\mathcal R^n\), with the right rules dual.
   Nevertheless \(E_{11}=\bigl(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\bigr)\ne 0\) gives \(V_{\mathrm{L}}^\flat(\varnothing,E_{11})=1\), whereas the unique normalized Sylvester matrix rank on \(M_2(\mathbb C)\) is \(r(M)=\frac{1}{2}\operatorname{rk}_{\mathbb C}(M)\) with \(r(E_{11})=1/2\).
3. On \(\mathcal R=\mathbb C[u,v]/(u^2,uv,v^2)\) at \(e=0\), commutativity of \(\mathcal R\) makes both \(\pi_1\colon\mathcal R\rightarrow M_3(\mathbb C)\) (left multiplication in basis \(\{1,u,v\}\)) and \(\pi_2(a):=\pi_1(a)^{\mathsf T}\in M_3(\mathbb C)\) unital algebra homomorphisms, so \(r_1(M)=\frac{1}{3}\operatorname{rk}_{\mathbb C}(\pi_1(M))\) and \(r_2(M)=\frac{1}{3}\operatorname{rk}_{\mathbb C}(\pi_2(M))\) are normalized Sylvester matrix ranks on \(\mathcal R\).
   By [C1186 v2, Item 1](Yin_C_A1186_v2.md#recognition-symmetry-and-parameter-rigidity), \(V_{\mathrm{L}}(A,B):=r_1(A\ \,B)-r_1(A)\) satisfies conditions 1–3 on the left and \(V_{\mathrm{R}}(A',B'):=r_2\binom{A'}{B'}-r_2(A')\) satisfies \(V_{\mathrm{R}}(\varnothing,1)=1\) and conditions 2–3 on the right.
   For every \(a\in M_{1,1}(\mathcal R)\), \(\operatorname{rk}_{\mathbb C}(\pi_1(a))=\operatorname{rk}_{\mathbb C}(\pi_1(a)^{\mathsf T})\) gives \(r_1(a)=r_2(a)\) and hence equality in (12) at \(n=1\).
   In the basis \(\{1,u,v\}\), \(\pi_1(u)=E_{21}\) and \(\pi_1(v)=E_{31}\), so \(\pi_1(u\ \,v)=(E_{21}\ \,E_{31})\in M_{3,6}(\mathbb C)\) has rank \(2\) (\(r_1(u\ \,v)=2/3\)), whereas \(\pi_2(u\ \,v)=(E_{12}\ \,E_{13})\in M_{3,6}(\mathbb C)\) has rank \(1\) (\(r_2(u\ \,v)=1/3\)).
   For \(A=\bigl(\begin{smallmatrix}u&v\\0&0\end{smallmatrix}\bigr)\in M_{2,2}(\mathcal R)\), \(I_2+A=\bigl(\begin{smallmatrix}1+u&v\\0&1\end{smallmatrix}\bigr)\) has inverse \(\bigl(\begin{smallmatrix}1-u&-(1-u)v\\0&1\end{smallmatrix}\bigr)\) over \(\mathcal R\), so \(r_1(I_2+A)=2=r_2(I_2+A)\) while \(r_1(A)=2/3\ne 1/3=r_2(A)\), violating (12) at \(n=2\).

### Self-regularized shares and universal no-cloning at scale one

Let \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) be any compatible noncommutative space and \(V\in\operatorname{Spec}(\mathcal X)\).
First verify that zero fitting columns and fitting-column permutations leave \(V_{\mathrm{L}}\) invariant: for \(A\in M_{p,n}(\mathcal R)\), \(D\in M_{p,k}(\mathcal R)\), and \(m\ge 0\), taking \(T=\binom{I_n}{0_{m,n}}\), \(L=0\) gives \(S_{\mathrm{L}}((A\ \,0_{p,m}),D)\operatorname{diag}(T,I_k)=\Pi_1 S_{\mathrm{L}}(A,D)\preceq_{\mathrm{c}} S_{\mathrm{L}}(A,D)\), and taking \(T'=(I_n\ \,0_{n,m})\), \(L'=0\) gives \(S_{\mathrm{L}}(A,D)\operatorname{diag}(T',I_k)=\Pi_2 S_{\mathrm{L}}((A\ \,0_{p,m}),D)\preceq_{\mathrm{c}} S_{\mathrm{L}}((A\ \,0_{p,m}),D)\) for partial permutation matrices \(\Pi_1,\Pi_2\), so \(V_{\mathrm{L}}((A\ \,0_{p,m}),D)=V_{\mathrm{L}}(A,D)\); similarly, for any permutation matrix \(P\in M_{n,n}(\mathcal R)\), \(S_{\mathrm{L}}(AP,D)\operatorname{diag}(P^{\mathsf T},I_k)=(P^{\mathsf T}\oplus I_p)S_{\mathrm{L}}(A,D)\) gives \(V_{\mathrm{L}}(AP,D)=V_{\mathrm{L}}(A,D)\).
Applying (11) to \(W_{\mathrm{L}}(A,(B\ \,C))=V_{\mathrm{L}}((A\ \,eB\ \,eC),(B\ \,C))\) gives
\[
 W_{\mathrm{L}}\bigl(A,(B\ \,C)\bigr)
 =V_{\mathrm{L}}\bigl((A\ \,eB\ \,eC),B\bigr)+V_{\mathrm{L}}\bigl((A\ \,eB\ \,eC\ \,(1-e)B),C\bigr).
\]
At \(e=1\) (\(1-e=0\)), permuting \(B\) and \(C\) in the first fitting matrix gives \(V_{\mathrm{L}}((A\ \,C\ \,B),B)=W_{\mathrm{L}}((A\ \,C),B)\) and deleting the trailing zero block in the second gives \(V_{\mathrm{L}}((A\ \,B\ \,C),C)=W_{\mathrm{L}}((A\ \,B),C)\); at \(e=0\) (\(1-e=1\), \(eB=0\), \(eC=0\)), deleting zero fitting blocks gives \(V_{\mathrm{L}}(A,B)=W_{\mathrm{L}}((A\ \,0\cdot C),B)\) and \(V_{\mathrm{L}}((A\ \,B),C)=W_{\mathrm{L}}((A\ \,B),C)\), proving (19) (and dually on \(\mathcal X^{\mathrm{op}}\)).
When \(e=0\) with \(\preceq^0\subseteq\preceq\subseteq\preceq^{\mathrm{ex}}\), Item 2 gives \(W_{\mathrm{L}}(A,B)=r(A\ \,B)-r(A)\in[0,k]\).
When \(e=1\) with \(-1\preceq_{\mathrm{c}} 1\) and \(-1\preceq_{\mathrm{r}} 1\), direct-sum compatibility gives \(-I_k\preceq_{\mathrm{c}} I_k\), so comparing \(((A\ \,B),B)\) with \((\varnothing_{k,0},I_k)\) in (9) via \(T=\varnothing_{n+k,0}\) and \(L=\binom{0_{n,k}}{-I_k}\) yields \(S_{\mathrm{L}}((A\ \,B),B)\binom{L}{I_k}=(0_{k,n}\ \,-I_k\ \,0_{k,p})^{\mathsf T}\preceq_{\mathrm{c}} I_k=S_{\mathrm{L}}(\varnothing_{k,0},I_k)\), hence \(0\le W_{\mathrm{L}}(A,B)\le V_{\mathrm{L}}(\varnothing_{k,0},I_k)=k V_{\mathrm{L}}(\varnothing_{1,0},1)=k\), and dually \(0\le W_{\mathrm{R}}(A',B')\le k\).

Now let \(\mathcal X=(\mathcal R,1,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) be any compatible space at \(e=1\).
Suppose \((1\ \,1)\preceq_{\mathrm{r}} 1\).
If \(V\in\operatorname{Spec}(\mathcal X)\), splitting and zero-column deletion give \(V_{\mathrm{L}}(\varnothing_{1,0},(1\ \,1))=V_{\mathrm{L}}(\varnothing_{1,0},1)+V_{\mathrm{L}}(0_{1,1},1)=2V_{\mathrm{L}}(\varnothing_{1,0},1)=2\), whereas \(U:=(1\ \,1)\in M_{1,2}(Z(\mathcal R))\) satisfies \(U\preceq_{\mathrm{r}} I_1\), so central mark contraction in (9) gives \(2=V_{\mathrm{L}}(\varnothing_{1,0},1\cdot U)\le V_{\mathrm{L}}(\varnothing_{1,0},1)=1\), a contradiction; if instead \(\binom{1}{1}\preceq_{\mathrm{c}} 1\), the transpose argument on \(V_{\mathrm{R}}(\varnothing_{0,1},\binom{1}{1})\) gives \(2\le 1\).
If \(V\in\operatorname{Spec}_{\mathrm{tr}}(\mathcal X)\) and \(\binom{1}{1}\preceq_{\mathrm{c}} 1\), then in (13) at \(n=m=1\), taking \(A=\varnothing_{0,1},B=1,C=1,D=1,X=1\) gives \(B\preceq_{\mathrm{c}} DX\) and \(C_1^{\mathrm{c}}X=\binom{1}{1}\preceq_{\mathrm{c}} 1=A_1^{\mathrm{c}}\), so \(1=V(1)-V(\varnothing_{0,1})\le V\binom{1}{1}-V(1)\) and \(V\binom{1}{1}\ge 2\), whereas taking \(A=\varnothing_{0,1},B=\binom{1}{1},C=\varnothing_{0,1},D=1,X=1\) gives \(B=\binom{1}{1}\preceq_{\mathrm{c}} 1=DX\) and \(C_1^{\mathrm{c}}X=1=A_1^{\mathrm{c}}\), so \(V\binom{1}{1}\le V(1)=1\), a contradiction; \((1\ \,1)\preceq_{\mathrm{r}} 1\) likewise contradicts (14).

### Intrinsic partially ordered monoid and Goodearl–Handelman state duality

Let \(\mathcal X=(\mathcal R,e,\preceq_{\mathrm{c}},\preceq_{\mathrm{r}})\) be any compatible noncommutative space and construct \((\mathcal K(\mathcal X),+,0,\le,u)\) as in Item 6.
Because \(\varnothing_{0,k}\preceq_{\mathrm{r}} I_0\) and \(\varnothing_{k,0}\preceq_{\mathrm{r}} I_k\) in \(Z(\mathcal R)\), the generator relations give \(0=[A,\varnothing_{p,0}]_{\mathrm{L}}=[A,B\varnothing_{k,0}]_{\mathrm{L}}\le[A,B]_{\mathrm{L}}\) and \([A,0_{p,k}]_{\mathrm{L}}=[A,\varnothing_{p,0}\varnothing_{0,k}]_{\mathrm{L}}\le[A,\varnothing_{p,0}]_{\mathrm{L}}=0\), so \(0\le x\) for every \(x\in\mathcal K(\mathcal X)\), \([\varnothing_{1,0},0_{1,1}]_{\mathrm{L}}=0=[\varnothing_{0,1},0_{1,1}]_{\mathrm{R}}\), and the \(n=1,A=0\) coupling relation yields \([\varnothing_{1,0},1]_{\mathrm{L}}=[\varnothing_{0,1},1]_{\mathrm{R}}=u\).
Because \((\mathbb R,+,0,\le)\) is a cancellative totally ordered abelian group in which \(a-b=c-d\iff a+d=b+c\), every \(V=(V_{\mathrm{L}},V_{\mathrm{R}})\in\operatorname{Spec}(\mathcal X)\) extends uniquely to an additive map \(\widehat V\colon\mathcal F(\mathcal X)\rightarrow\mathbb R\) respecting \(\precsim\) and normalizing \(u\) to \(1\), hence factors uniquely through an element of \(\operatorname{Hom}_{\mathsf{OrdMon}}((\mathcal K(\mathcal X),+,0,\le,u),(\mathbb R,+,0,\le,1))\); conversely, restricting any such monoid homomorphism to the generators \([A,B]_{\mathrm{L}}\) and \([A',B']_{\mathrm{R}}\) satisfies Definition 2.
Both restriction and \(\mathbb N\)-linear extension are affine, order-preserving, and continuous for the pointwise topologies, proving (20).

Whenever \(\mathcal X=(\mathcal R,0,\preceq_{\mathrm{c}}^{\mathrm{ex}},\preceq_{\mathrm{r}}^{\mathrm{ex}})\), \(B=BI_k\) gives \([A,B]_{\mathrm{L}}\le[\varnothing_{p,0},B]_{\mathrm{L}}\le[\varnothing_{k,0},I_k]_{\mathrm{L}}=ku\) and \([A',B']_{\mathrm{R}}\le ku\), so \(\mathcal K_{\mathrm{b}}(\mathcal X)=\mathcal K(\mathcal X)\).
Whenever \(\mathcal X=(\mathcal A,1,\preceq_{\mathrm{c}}^{\mathrm{qu}},\preceq_{\mathrm{r}}^{\mathrm{qu}})\) over an algebraically bounded unital complex \(*\)-algebra \(\mathcal A\) (which includes every unital \(C^*\)-algebra with \(R_a=\|a\|\) via \((R_a^2 1-a^*a)^{1/2}\) and every group \(*\)-algebra \(\mathbb C[G]\) with \(R_{\sum c_g g}=\sum|c_g|\) via \((\sum|c_g|)^2 1-(\sum c_g g)^*(\sum c_g g)=\sum_{g<h}|c_g c_h|(\mathrm e^{\mathrm i\theta_{gh}}g-h)^*(\mathrm e^{\mathrm i\theta_{gh}}g-h)\) for \(\theta_{gh}=\arg(\bar c_g c_h)\)), writing any \(B=(b_{ir})\in M_{p,k}(\mathcal A)\) as \(\sum_{i,r} b_{ir}E_{ir}\) gives \(pk\sum_{i,r} E_{ir}^* b_{ir}^* b_{ir} E_{ir}-B^*B=\sum_{(i,r)<(i',r')}(b_{ir}E_{ir}-b_{i'r'}E_{i'r'})^*(b_{ir}E_{ir}-b_{i'r'}E_{i'r'})\), where \(E_{ir}^* b_{ir}^* b_{ir} E_{ir}\) sits in diagonal entry \((r,r)\), so choosing an integer \(m\ge 1+pk\sum_{i,r}R_{b_{ir}}^2\) yields \(mI_k-B^*B=Z^*Z\) over \(\mathcal A\).
Then \(B\preceq_{\mathrm{c}}^{\mathrm{qu}}\sqrt m\,I_k\), while for \(E:=(1,\dots,1)\in M_{1,m}(\mathcal A)\) and \(U:=\frac{1}{\sqrt m}(1,\dots,1)^{\mathsf T}\in M_{m,1}(\mathbb C\cdot 1)\subseteq M_{m,1}(Z(\mathcal A))\) the rank-\(1\) projection \(UU^*\) satisfies \(I_m-UU^*=(I_m-UU^*)^*(I_m-UU^*)\), so \(U\preceq_{\mathrm{r}}^{\mathrm{qu}} I_m\) and \(EU=\sqrt m\cdot 1\), whence \([A,B]_{\mathrm{L}}\le[\varnothing_{p,0},B]_{\mathrm{L}}\le[\varnothing_{k,0},\sqrt m\,I_k]_{\mathrm{L}}=k[\varnothing_{1,0},\sqrt m]_{\mathrm{L}}\le k[\varnothing_{1,0},E]_{\mathrm{L}}=mku\) (and symmetrically on the right via \(B^*\)), proving \(\mathcal K_{\mathrm{b}}(\mathcal X)=\mathcal K(\mathcal X)\).

Finally, we establish the state-existence criterion and evaluation-interval formula (21) on \(\mathcal K_{\mathrm{b}}(\mathcal X)\), following the ordered-group allowable-interval extension method of Goodearl and Handelman ([GH76, Lemma 3.1, Theorem 3.2, Corollary 3.3 and Lemma 4.1, printed pp. 201–204](../audits/literature/GH76/Yin_U001.md#state-extension-and-intervals); cited here as checked source attribution for the established ordered-group mechanism, proved directly below on \(\mathcal K_{\mathrm{b}}(\mathcal X)\)).
If \((M+1)u\le Mu\) for some \(M\in\mathbb N\), any state \(f\) on \(\mathcal K_{\mathrm{b}}(\mathcal X)\) would satisfy \(M+1\le M\), so the state space is empty.
Conversely, assume \((M+1)u\not\le Mu\) for every \(M\in\mathbb N\).
Form the Grothendieck abelian group \(G_0:=\mathcal K_{\mathrm{b}}(\mathcal X)-\mathcal K_{\mathrm{b}}(\mathcal X)\) of formal differences \([y]-[x]\) modulo \([y_1]-[x_1]=[y_2]-[x_2]\iff y_1+x_2+z=y_2+x_1+z\) for some \(z\in\mathcal K_{\mathrm{b}}(\mathcal X)\), with submonoid
\[
 G_0^+:=\bigl\{[y]-[x]\in G_0\mid x+z\le y+z\text{ in }\mathcal K_{\mathrm{b}}(\mathcal X)\text{ for some }z\in\mathcal K_{\mathrm{b}}(\mathcal X)\bigr\}
\]
(\(0\in G_0^+\), \(G_0^++G_0^+\subseteq G_0^+\) by translation invariance of \(\le\)), quotient by the subgroup \(I:=G_0^+\cap(-G_0^+)\) to obtain the antisymmetric partially ordered abelian group \(G:=G_0/I\) with positive cone \(G^+:=G_0^+/I\), and set \(v_0:=([u]-[0])+I\in G^+\).
Every \(g=([y]-[x])+I\in G\) with \(x\le m_1 u\) and \(y\le m_2 u\) satisfies \((m_1+m_2)v_0\pm g\in G^+\) because \(0\le x,y\), and homomorphisms \((\mathcal K_{\mathrm{b}}(\mathcal X),+,0,\le,u)\rightarrow(\mathbb R,+,0,\le,1)\) correspond bijectively to group homomorphisms \(F\colon G\rightarrow\mathbb R\) with \(F(G^+)\subseteq[0,\infty)\) and \(F(v_0)=1\) (as every monotone homomorphism into \(\mathbb R\) vanishes on \(I\)).
For any integer \(k\ge 1\), \(-kv_0\notin G^+\): otherwise \(ku+z\le z\) for some \(z\in\mathcal K_{\mathrm{b}}(\mathcal X)\) with \(0\le z\le Mu\) (\(M\in\mathbb N\)), and iterating \(M+1\) times gives \((M+1)u\le(M+1)ku+z\le z\le Mu\), contradicting the hypothesis.
In particular \(v_0>0\) is a strong unit of the directed partially ordered abelian group \(G\), and \(H_0:=\mathbb Z v_0\subseteq G\) carries the well-defined functional \(F_0(av_0):=a\) (\(a\in\mathbb Z\)) satisfying \(F_0(H_0\cap G^+)\subseteq[0,\infty)\) and \(F_0(v_0)=1\).
Whenever \(H\subseteq G\) is a subgroup containing \(v_0\), \(F\colon H\rightarrow\mathbb R\) is a group homomorphism with \(F(H\cap G^+)\subseteq[0,\infty)\) and \(F(v_0)=1\), and \(g\in G\), set
\[
 p(g;H,F):=\sup\Bigl\{\tfrac{F(h)}{k}\;\Big|\;h\in H,\ k\in\mathbb Z_{\ge 1},\ kg-h\in G^+\Bigr\},
 \qquad
 q(g;H,F):=\inf\Bigl\{\tfrac{F(h')}{k'}\;\Big|\;h'\in H,\ k'\in\mathbb Z_{\ge 1},\ h'-k'g\in G^+\Bigr\}.
\]
Strong-unit bounds on \(g\) ensure \(p(g;H,F)>-\infty\) and \(q(g;H,F)<+\infty\), and whenever \(kg-h\in G^+\) and \(h'-k'g\in G^+\), \(kh'-k'h=k(h'-k'g)+k'(kg-h)\in H\cap G^+\) gives \(kF(h')-k'F(h)\ge 0\), so \(p(g;H,F)\le q(g;H,F)\).
For any chosen \(r\in[p(g;H,F),q(g;H,F)]\), setting \(\widetilde F(h+ng):=F(h)+nr\) (\(h\in H,n\in\mathbb Z\)) is well-defined (if \(h+ng=0\) with \(n>0\), \(ng-(-h)=0\in G^+\) and \((-h)-ng=0\in G^+\) force \(r=F(-h)/n\)) and satisfies \(\widetilde F((H+\mathbb Z g)\cap G^+)\subseteq[0,\infty)\).
Applying this one-element step first from \((H_0,F_0)\) to \(g=([x]-[0])+I\) (\(x\in\mathcal K_{\mathrm{b}}(\mathcal X)\)) for any \(r\in[p(g;H_0,F_0),q(g;H_0,F_0)]\) and then extending to a maximal pair on \(G\) by Zorn's lemma produces a state \(f\) on \(\mathcal K_{\mathrm{b}}(\mathcal X)\) with \(f(x)=r\); conversely every state \(f\) satisfies \(p(g;H_0,F_0)\le f(x)\le q(g;H_0,F_0)\).
Since \(0\le x\) implies \(p(g;H_0,F_0)\ge 0\) (taking \(h=0,k=1\)), nonpositive multiples \(av_0\) (\(a\le 0\)) may be omitted from the supremum and \(q(g;H_0,F_0)\ge 0\) together with \(-cv_0\notin G^+\) (\(c>0\)) restricts the infimum to \(c\in\mathbb N\), which translates \([p(g;H_0,F_0),q(g;H_0,F_0)]\) directly into (21).
\(\square\)

## Current assessment

[Selected decision](#decision-reviewed-compatible-spaces-and-minimal-valuations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:12 |
| status | open |
| reason | Repairs C1258 v1 in response to R1209 v1 by defining \((\preceq_{\mathrm{c}}^{\mathrm{sc}},\preceq_{\mathrm{r}}^{\mathrm{sc}})\), matrix-normed algebras, \((\preceq_{\mathrm{c}}^{\mathrm{nm}},\preceq_{\mathrm{r}}^{\mathrm{nm}})\) and algebraically bounded \(*\)-algebras explicitly in `## Statement`, qualifying \(-1\preceq 1\) on matrix-normed algebras and proving pointwise fixedness \(V\circ\iota=V\) directly via \(T=-I_n\), proving the tracial scale-zero triangular inequality by block-swap to lower-triangular form, replacing the undefined Hamburger clause with a self-contained Hilbert-space proof of von Neumann's deficiency-subspace step on \(\mathbb C[x]\), linking the audited source unit GH76/Yin_U001, and correcting the four minor index/sign slips; targeted independent recheck in R1209 v2 pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compatible noncommutative spaces, opposite spaces, example preorders, streamlined valuation and tracial valuation definitions, and Items 1–6. |
| argument | [Argument](#argument) | Complete proofs of Items 1–6 including pointwise \(\iota\)-invariance, lower-triangular tracial scale-zero bootstrap, self-contained deficiency-subspace proof on \(\mathbb C[x]\), sharpness counterexamples, and ordered-monoid state duality. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester matrix rank on a unital ring in Section 2.4. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery on the Hermitian-square cone without boundedness. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked quadratic state recovery, bounded GNS uniqueness, and exact marked rank sufficiency. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Symmetric noncommutative space definitions, exact and quadratic recognition theorems, and scalar traciality test. |
| support | [GH76](../audits/literature/GH76/Yin_U001.md#state-extension-and-intervals) | Audited source statements of Goodearl and Handelman's Lemma 3.1, Theorem 3.2, Corollary 3.3 and Lemma 4.1 (printed pp. 201–204) for attribution of the self-contained monoid state-extension and interval proof in Item 6. |

### Decision reviewed-compatible-spaces-and-minimal-valuations

| Field | Value |
| --- | --- |
| date | 2026-12-22T09:24 |
| status | proved |
| reason | Adopts the complete statement and argument of C1258 v2 following the isolated targeted gap-repair independent review in R1209 v2, which verified all repaired definitions, proofs and boundary cases together with unchanged independent coverage from R1209 v1 and confirmed source completeness across all dependencies and GH76/Yin_U001. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compatible noncommutative spaces, opposite spaces, example preorders, streamlined valuation and tracial valuation definitions, and Items 1–6. |
| argument | [Argument](#argument) | Complete proofs of Items 1–6 including pointwise \(\iota\)-invariance, lower-triangular tracial scale-zero bootstrap, self-contained deficiency-subspace proof on \(\mathbb C[x]\), sharpness counterexamples, and ordered-monoid state duality. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) | Definition of normalized Sylvester matrix rank on a unital ring in Section 2.4. |
| dependency | [C1060](Yin_C_A1060_v1.md#decision-reviewed-affine-cost) | State recovery on the Hermitian-square cone without boundedness. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked quadratic state recovery, bounded GNS uniqueness, and exact marked rank sufficiency. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Symmetric noncommutative space definitions, exact and quadratic recognition theorems, and scalar traciality test. |
| support | [GH76](../audits/literature/GH76/Yin_U001.md#state-extension-and-intervals) | Audited source statements of Goodearl and Handelman's Lemma 3.1, Theorem 3.2, Corollary 3.3 and Lemma 4.1 (printed pp. 201–204) for attribution of the self-contained monoid state-extension and interval proof in Item 6. |
| review | [R1209 v2](../audits/reviews/Yin_R_A1209_v2.md#finding) | Whole-argument independent review of C1258 v2 (combining targeted recheck of all changed passages at blob `6064ce0f27accceb7044352f8908aff0b74474f3` with unchanged independent coverage from R1209 v1) and verification of all four mathematical dependencies and GH76/Yin_U001. |
