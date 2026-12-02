---
author: Yin
---

# Separating free-subgroup words in the congruence double by three-adic twists

This statement concerns a specified family of homomorphisms from the original group in [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The coordinating and assigned research agents developed the argument for Yin.
The [independent whole-proof review](../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness) covers the exact free-word, image-group, degree and common-kernel conclusions.

## Statement

Let
\[
 V=\ker(\mathrm{SL}_3(\mathbb Z)\to\mathrm{SL}_3(\mathbb F_3)),
 \qquad G=V_1*_{\langle b\rangle}V_2,\qquad
 b=I+3E_{12},\quad a=I+9E_{13}.
\]
Write \(a_i\) for the copy of \(a\) in \(V_i\).
The subgroup \(F=\langle a_1,a_2\rangle\) is free on these generators.

For \(k\ge1\), let \(W_k=\operatorname{Sym}^k(\mathbb Q_3^3)\), with integral monomial basis \(x^iy^jz^\ell\), \(i+j+\ell=k\).
Write \(\rho_k\) for the symmetric-power representation and \(n_k=(k+1)(k+2)/2\) for its dimension.
Any \(T\in\mathrm{GL}(W_k)\) commuting with \(\rho_k(b)\) defines the whole-group homomorphism
\[
 \phi_{k,T}:G\longrightarrow\mathrm{GL}(W_k),\qquad
 v_1\longmapsto\rho_k(v),\quad v_2\longmapsto T\rho_k(v)T^{-1}.       \tag{1}
\]

For each nonidentity \(w\in F\), write its reduced alternating-block form
\[
 w=g_1^{m_1}\cdots g_r^{m_r},\qquad
 g_i\in\{a_1,a_2\},\quad g_i\ne g_{i+1},\quad
 m_i\in\mathbb Z\setminus\{0\}.                                  \tag{2}
\]
There are \(\tau_1,\ldots,\tau_r\in\{1,4\}\) such that the following diagonal matrix on \(W_r\) detects \(w\):
\[
 d_r=1,\quad d_j=\prod_{i=j+1}^{r}\tau_i\ (0\le j<r),\qquad
 T(x^iy^jz^\ell)=d_\ell x^iy^jz^\ell.                            \tag{3}
\]
In particular,
\[
 T\equiv I\pmod3,\quad T\rho_r(b)=\rho_r(b)T,\quad
 \phi_{r,T}(w)\ne I,\quad
 \phi_{r,T}(G)\subset K_{n_r}:=I+3M_{n_r}(\mathbb Z_3).            \tag{4}
\]
The image group in (4), viewed as a discrete group, satisfies the complex-coefficient strong Atiyah conjecture.
For any finite subset of \(F\setminus\{1\}\), one block-diagonal product of these homomorphisms detects every selected element.

There is a sharp fixed-degree limitation.
For every \(k\ge1\) and every \(T\in\mathrm{GL}(W_k)\) commuting with \(\rho_k(b)\), without an integrality restriction on \(T\), the subgroup
\[
                  \langle\rho_k(a),T\rho_k(a)T^{-1}\rangle
\]
is nilpotent of class at most \(k\).
Consequently every twist of degrees \(k\le4\) kills
\[
                           w_1=[[a_1,a_2],[a_1^2,a_2]].          \tag{5}
\]
Group commutators mean \([g,h]=ghg^{-1}h^{-1}\).

Degree five detects (5).
On \(W_5\), define
\[
 U(x^iy^jz^\ell)=
 \begin{cases}
 jx^iy^{j-1}z,&\ell=0,\\
 0,&\ell>0,
 \end{cases}
 \qquad T_*=I+3U.                                               \tag{6}
\]
For monomials \(u,v\), let \(E_{u,v}\) send \(v\) to \(u\) and all other basis monomials to zero.
Then
\[
 \phi_{5,T_*}(w_1)
 =I-459165024E_{x^5,y^4z}
      +57395628E_{x^5,y^3z^2}
      +12754584E_{x^5,y^2z^3}.                                 \tag{7}
\]
Thus five is the least symmetric-power degree detecting \(w_1\) among all centralizer twists (1).
This is not a minimal-dimension assertion among all representations.

The entire diagonal family (3), including all degrees and finite block products, kills the fixed nonidentity element
\[
                         s_1s_2^{-1},\qquad s=I+3E_{21}\in V,   \tag{8}
\]
where \(s_i\) denotes the copy of this particular matrix in \(V_i\).
It therefore does not separate the whole double.
No single faithful representation of \(F\), all-word separation for the full centralizer family on \(G\), or strong Atiyah assertion for \(G\) is claimed.

## Argument

### The free subgroup and the whole-group map

Every nonzero power of \(a\) has a nonzero \(E_{13}\) entry and cannot belong to \(\langle b\rangle\).
A nonempty reduced alternating word in powers of \(a_1,a_2\) is thus an amalgam normal form of positive length.
This proves the assertion about \(F\), using the actual vertex embeddings of the [congruence double](Yin_C_A0121_v1.md#statement).

The action of \(b\) substitutes \(y+3x\) for \(y\) and preserves the \(z\)-degree.
The diagonal operator (3) commutes with \(\rho_r(b)\).
For any admissible \(T\), the assignments (1) agree on every power of the edge generator and hence on the entire edge subgroup.
The universal property of the amalgam supplies (1) on the whole group.

### A nonzero alternating coefficient

In the formal associative power-series algebra on noncommuting letters \(X,Y\) over \(\mathbb Q\), consider
\[
                         \prod_{i=1}^{r}\exp(9m_iZ_i),          \tag{9}
\]
with \(Z_i=X\) or \(Y\) according to (2).
The coefficient of the alternating monomial \(Z_1\cdots Z_r\) is
\[
                              9^r\prod_{i=1}^{r}m_i\ne0.        \tag{10}
\]
A contribution of degree at least two from one exponential has adjacent equal letters and cannot give that alternating monomial.
Each block must contribute degree at most one.
To obtain total degree \(r\), all \(r\) blocks must contribute their linear term.
This remains true for negative exponents \(m_i\).

The formal-series method is classical.
[AD07, Theorem 2.11 and historical remarks 2.12](https://mat.uab.cat/~dicks/PowerSeries.pdf#page=6), in the author version dated 31 March 2006, give the Magnus--Fox embedding and distinguish Magnus's group embedding from Fox's group-ring assertion.
That source provides attribution; (10) is proved directly here.
The original Mag35 proof was not read for this use.

### A weighted chain separates the degree-r coefficients

The \(y\)-degree-zero subspace of \(W_r\) has basis \(e_j=x^{r-j}z^j\), \(0\le j\le r\).
Let \(L=x\partial_z\) on this subspace.
Then
\[
 \rho_r(a)=\exp(9L),\qquad Le_j=je_{j-1},\qquad
 L_Te_j=j\tau_j e_{j-1},\quad L_T=TLT^{-1},                      \tag{11}
\]
since \(d_{j-1}/d_j=\tau_j\).
Both operators preserve this subspace and lower the index by one.

For a length-\(r\) operator word \(S_1\cdots S_r\) in \(L,L_T\), written in multiplication order, its \(e_r\)-to-\(e_0\) entry is
\[
                          r!\prod_{\{i:S_i=L_T\}}\tau_i.        \tag{12}
\]
The rightmost position \(i=r\) acts at index \(r\); continuing leftward proves the formula with exactly these indices.
Distinct words give distinct squarefree monomials.

Terms of degree smaller than \(r\) in (9) cannot reach \(e_0\) from \(e_r\); terms of larger degree vanish on \(W_r\).
Therefore the \(e_r\)-to-\(e_0\) entry of the image of \(w\) is
\[
 P_w(\tau)=r!\sum_{\epsilon\in\{X,Y\}^{r}}
                    c_\epsilon\prod_{\{i:\epsilon_i=Y\}}\tau_i, \tag{13}
\]
where \(c_\epsilon\) is the corresponding coefficient of (9).
Equations (10) and (12) make this multiaffine polynomial nonzero.
The corresponding identity-matrix entry is zero because \(r\ge1\).

A multiaffine polynomial over \(\mathbb Q\) is determined by its values on \(\{1,4\}^r\): interpolate at the two distinct values in the last variable and induct on \(r\).
Some grid value in (13) is nonzero.
This proves the claimed finite choice (3), with its dependence on the complete word explicit.

### Three-adic integrality and actual regular ranks of the image

Each \(d_j\) is an integer congruent to one modulo three; its inverse belongs to \(\mathbb Z_3\).
Thus \(T,T^{-1}\in K_{n_r}\).
An integral symmetric-power representation preserves congruence to the identity modulo three.
Both vertex images and therefore the whole image in (1) lie in \(K_{n_r}\).

For every \(d\), the group \(K_d=I+3M_d(\mathbb Z_3)\) is a compact open analytic subgroup of \(\mathrm{GL}_d(\mathbb Q_3)\).
Its successive congruence quotients are additive matrix groups over \(\mathbb F_3\); completeness makes it pro-three.
For \(g=I+3^jQ\ne I\), with at least one entry of \(Q\) a three-adic unit,
\[
 g^3-I=3^{j+1}(Q+3^jQ^2+3^{2j-1}Q^3).
\]
Cubing raises the minimum valuation exactly by one, while taking a positive power prime to three leaves it unchanged.
No positive power is the identity.
Hence \(K_d\) is torsion-free.

[JZ19, Corollary 1.2(4)](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups), journal printed p. 468 / PDF p. 5, applies to the underlying discrete group of \(K_d\).
Its subgroup convention applies to the image in (1), with least common multiple of finite-subgroup orders one.
The actual complex regular ranks of that image group are therefore integers.
This concerns its group von Neumann algebra, not the normalized rank of the finite three-adic matrices.

For finitely many selected words, take the block-diagonal sums of their representations and twists.
Their common whole-group image is a subgroup of another \(K_D\), and every selected word survives in at least one block.
No bound on the number or size of blocks independent of the selected words is asserted.

### The complete fixed-degree obstruction

On \(W_k\), put \(N=x\partial_y\).
Since \(\rho_k(b)=\exp(3N)\) and \(N\) is nilpotent, the finite logarithm gives \(3N=\log(\rho_k(b))\).
Every admissible \(T\) commutes with \(N\) and preserves
\[
 W_k^{(j)}=\operatorname{im}N^j
   =\operatorname{span}_{\mathbb Q_3}
      \{x^iy^\ell z^m:i+\ell+m=k,\ i\ge j\}.                     \tag{14}
\]
The equality follows by differentiating \(x^{i-j}y^{\ell+j}z^m\) \(j\) times, obtaining a nonzero scalar multiple of the indicated monomial.
These spaces vanish for \(j=k+1\).

The substitution \(z\mapsto z+9x\) shows that \(\rho_k(a)-I\) sends each \(W_k^{(j)}\) into \(W_k^{(j+1)}\).
Its conjugate by \(T\) has the same property.
If \(\mathcal E_j\) denotes endomorphisms sending every \(W_k^{(\ell)}\) into \(W_k^{(\ell+j)}\), then, for \(p,q\ge1\),
\[
 \mathcal E_p\mathcal E_q\subseteq\mathcal E_{p+q},\qquad
 \mathcal E_{k+1}=0,\qquad
 [I+\mathcal E_p,I+\mathcal E_q]\subseteq I+\mathcal E_{p+q}.
\]
For the last inclusion subtract the two products to obtain \(RS-SR\), then multiply by the finite inverse series; the filtration order cannot decrease.
Both generators are in \(I+\mathcal E_1\), proving the full-centralizer nilpotence bound.

In the free group, put \(c=[x_1,x_2]\).
The exact identities
\[
 [x_1^2,x_2]=x_1cx_1^{-1}c=[x_1,c]c^2,\qquad
 [[x_1,x_2],[x_1^2,x_2]]=[c,[x_1,c]]
\]
place \(w_1\) in the fifth lower-central subgroup.
Thus it is killed for all \(k\le4\).
It is nontrivial: writing \(x=a_1,y=a_2,X=a_1^{-1},Y=a_2^{-1}\), its reduced spelling is
\[
                              xyXYxxyXYXyxxYXX.
\]

### The exact fifth-degree witness

In (6), \(U=z\partial_yP_0\), where \(P_0\) is the linear projection onto \(z\)-degree zero.
Use the same formula on the full polynomial algebra; it preserves every homogeneous degree and restricts to (6) on \(W_5\).
It commutes with \(N=x\partial_y\) and has \(U^2=0\).
Thus \(T_t=I+tU\) commutes with the edge and has inverse \(I-tU\); \(t=3\) gives (6).

On polynomials put \(D=\partial_z\) and \(Q=T_tDT_t^{-1}\).
They commute with multiplication by \(x\), and the two generator images are \(\exp(9xD)\) and \(\exp(9xQ)\).
Direct multiplication gives
\[
 Q(y^rz^s)=
 \begin{cases}
 -tr\,y^{r-1}-t^2r(r-1)y^{r-2}z,&s=0,\\
 y^r+tr\,y^{r-1}z,&s=1,\\
 s\,y^rz^{s-1},&s\ge2.
 \end{cases}                                                    \tag{15}
\]
Zero prefactors give zero terms, so negative exponents are never used.

For additive operator commutators write \(C=DQ-QD\), \(E=DC-CD\), and \(J=CE-EC\).
The exact group identity \(w_1=[c,[x_1,c]]\) and multiplication modulo endomorphisms increasing \(x\)-degree by six give, on \(W_5\),
\[
                         \phi_{5,T_t}(w_1)=I+9^5x^5J.           \tag{16}
\]
The leading terms of \(c-I\) and \([x_1,c]-I\) are \(9^2x^2C\) and \(9^3x^3E\).
Their additive commutator is \(9^5x^5J\).
Every other term has filtration order at least six and is zero on \(W_5\).

Formula (15) gives the complete remaining table:
\[
\begin{array}{c|rrrrrr}
v&y^5&y^4z&y^3z^2&y^2z^3&yz^4&z^5\\ \hline
J(v)&0&-96t^4&36t^3&24t^2&0&0 .
\end{array}                                                       \tag{17}
\]
On \(y^4z\), the terms \(CE\) and \(EC\) are \(-48t^4\) and \(48t^4\).
On \(y^3z^2\) they are \(12t^3\) and \(-24t^3\); on \(y^2z^3\) they are \(24t^2\) and zero.
Positive original \(x\)-degree leaves \(y,z\)-degree less than five and gives zero under \(J\).
Equations (16)--(17), with \(t=3\), prove (7).

The [retained certificate](../computations/programs/Yin_J_A0013/inputs/word_w1.json) records the integral 21-by-21 twist and the three nonidentity entries.
The [standalone verifier](../computations/programs/Yin_J_A0013/verify.py) reconstructs the matrices from monomial substitutions and checks every entry by integer arithmetic without importing the search.
This is a separate implementation by the proof developer, not an independent review.
The [bounded search](../computations/programs/Yin_J_A0013/readme.md) found the witness in twelve trials at degree five.
Neither all-word separation nor the full \(k\le4\) exclusion relies on unsuccessful finite samples.

### A fixed kernel for every diagonal twist

The action of \(s=I+3E_{21}\) substitutes \(x+3y\) for \(x\) and preserves \(z\)-degree.
Every \(T\) in (3) therefore commutes with \(\rho_r(s)\), so (1) sends \(s_1\) and \(s_2\) to the same matrix.
Their quotient (8) is nonidentity by amalgam normal form, since \(s\notin\langle b\rangle\).
The same word remains in the kernel of every finite block-diagonal product.
This is an actual obstruction to whole-double separation by the diagonal family, not merely an unchecked faithfulness claim.

## Source and scope boundary

The formal-series separation principle is classical; the project argument explicitly realizes it through the integral symmetric-power twists of the whole congruence double.
The finite grid, the full-centralizer degree bound and the sharp witness are proved above.
AD07's embedding statement and attribution were inspected in its author version; the original Mag35 proof was not inspected.
JZ19 supplies the known analytic group class with its retained proof-inspection limits.

These constructions separate every nontrivial word in \(F\), but the entire diagonal family has the common kernel (8).
Separation of general double words by a larger full-centralizer family is a distinct unresolved question.
No rank conclusion for an arbitrary matrix over \(G\) follows from the present nonfaithful quotient images.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T05:47 |
| status | open |
| reason | The free-subgroup separation argument, complete centralizer degree bound, sharp witness and common-kernel limitation await independent mathematical and native-certificate inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All nonidentity free-subgroup words and explicit whole-double image maps, finite-set separation, fixed-degree nilpotence, sharp witness and the diagonal family's common kernel. |
| argument | [Argument](#argument) | Amalgam normal forms, alternating coefficient, weighted-chain interpolation, analytic image class, full filtration bound and exact fifth-degree calculation. |
| dependency | [Actual congruence double](Yin_C_A0121_v1.md#decision-property-t-bending-test) | Same actual vertex and edge embeddings and amalgam normal form; no earlier rank certificate is used. |
| dependency | [Complex analytic pro-p input](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | JZ19 journal Corollary 1.2(4), printed p. 468, discrete-group rank convention and torsion-free subgroup restriction, as specified in the source supplement. |
| support | [Exact computation scope](../computations/programs/Yin_J_A0013/readme.md#results-and-limits) | Retained fifth-degree certificate and separate integer reconstruction; the finite search does not establish any all-parameter statement. |

### Decision reviewed-free-word-separation

| Field | Value |
| --- | --- |
| date | 2026-12-02T06:06 |
| status | proved |
| reason | Independent complete mathematical and native review verifies every free word and finite selected set, the actual whole-double maps and known image class, the full-centralizer degree bound, the sharp witness and the diagonal family's common kernel. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All nonidentity free-subgroup words and explicit whole-double image maps, finite-set separation, fixed-degree nilpotence, sharp witness and the diagonal family's common kernel. |
| argument | [Argument](#argument) | Amalgam normal forms, alternating coefficient, weighted-chain interpolation, analytic image class, full filtration bound and exact fifth-degree calculation. |
| dependency | [Actual congruence double](Yin_C_A0121_v1.md#decision-property-t-bending-test) | Same actual vertex and edge embeddings and amalgam normal form; no earlier rank certificate is used. |
| dependency | [Complex analytic pro-p input](../audits/literature/JZ19/Yin_U001.md#jz19-u001) | JZ19 journal Corollary 1.2(4), printed p. 468, discrete-group rank convention and torsion-free subgroup restriction, as specified in the source supplement. |
| support | [Exact computation scope](../computations/programs/Yin_J_A0013/readme.md#results-and-limits) | Retained fifth-degree certificate and separate integer reconstruction; the finite search does not establish any all-parameter statement. |
| review | [Independent complete review](../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness) | Whole fixed statement and argument, exact declared source and project interfaces, all four J13 input files, full native identity and all limits on the general double. |

## Current assessment

[Selected decision](#decision-reviewed-free-word-separation)
