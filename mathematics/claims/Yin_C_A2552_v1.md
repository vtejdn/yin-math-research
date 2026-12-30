---
author: Yin
---

# Integral row subtraction and a sign character on the group of the rational lift

At 2026-12-30T13:44 UTC a research delegate for Yin developed this test for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route).
I checked the estimates on augmentation, the least correction and the simultaneous subtraction.

## Statement

It concerns the candidate in [C2550 after (7)](Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample).
On the actual HNN group, no sequence of row subtractions and allowed changes of variables gives bounded determinant at the identity.
This includes the least positive-definiteness correction, with any of the prescribed coordinate partitions.
In a variant with one independent free group factor, a simultaneous subtraction at that least integer preserves the prescribed low eigenvalue and decreases the determinant by an exponential factor in the size.
The obstruction still applies.

## Argument

### Inertia under specializations

Suppose \(X\) is a positive injective integral group matrix over a torsion-free group, with positivity in its regular representation.
Allow identity summands, integral congruences by matrices with group-ring inverses, and arbitrary subtractions of integral row squares that leave positive injective matrices.
Write \(Y\) for any final matrix and \(D(Y)=\det Y_e\).
For every unitary representation \(\rho\) of the ambient group of dimension \(a\),
\[
                n_-(\rho(X))\le 4a(D(Y)-1),                         \tag{1}
\]
where \(n_-\) counts strictly negative eigenvalues.
Indeed the negative index cannot decrease on subtracting a Gram matrix, since a negative subspace remains negative.
The other changes preserve the negative index.
The primitive restriction of [C2550 (2), (5)](Yin_C_A2550_v1.md#a-stronger-estimate-on-consecutive-powers) gives a positive definite constant restriction of \(Y\) of codimension at most \(4(D(Y)-1)\).
After applying \(\rho\) its codimension is multiplied by \(a\), proving (1).
The argument uses only finite matrix evaluations of integral identities away from the regular representation.

### The stable letter

Take the scalar data \(r=1,\ Q=2^m,\ A=2^{-m},\ C=1,\ \delta=1/4,\ j=J\) of [C2495 (6)–(11)](Yin_C_A2495_v1.md#a-large-kernel-with-an-invertible-coordinate-map), \(m\ge1\).
Work first on the finitely presented torsion-free multiple HNN extension there, before embedding in \(U\).
Write \(\lambda=2^{-m}\), \(l=m+1\), \(q=2^e\) for the field size of C2495 and \(s=\lfloor q/20\rfloor\).
By [C2484 (1)](Yin_C_A2484_v1.md#statement) there are \(t=eq(sl)^5\) copies of the fixed matrix \(S\) of size \(d=16\), so \(k=dt\).
There is just one prime, with no truncation of the modular factorization.
Use \(b\) for the middle width of C2495 (7), reserving \(\beta\) for the coefficient of \(H_J\).
Here \(a\) in C2495 (7) is the fixed number of summands of \(I-S\).
Thus \(q\asymp m\) by its minimal choice in C2495, \(e\asymp\log(2+m)\) and
\[
 b=81 a e q^5 l^6,\qquad
 b/l\asymp k/m,\quad b\asymp k,\quad k\asymp m^{11}\log(2+m)
\]
for large \(m\), since \(s\asymp q\).
The constants in the proportion \(b/k\) can be small.
With the digit shift \(N\) and \(P=2I-N\), write
\[
  D_0=D(1-2^m)=I+N^m,\qquad M=P^{-1}D_0,\qquad
  L=L_0+m_0 W_1^*P,\qquad R=R_0+m_0 PW_2 .
\]
Here \(L_0,R_0\) precede (9) of C2495, and the digit identity uses the representative \(1+2^m\) modulo \(2^{m+1}\).
Put \(\bar L=\varepsilon L,\ \bar R=\varepsilon R\), use bars similarly for \(L_0,R_0\), and set \(\operatorname{sym}(B)=B+B^*\).
For the single scalar numerator \(1-2^m\), the formula for \(Y(x)\) in C2495 gives
\[
 \begin{split}
 A_0=I+Z_1
    &=\lambda I+(1-\lambda)S_*
       -\operatorname{sym}(LMR)+S_*\operatorname{sym}(\bar L M\bar R)S_*,\\
 X_\beta&=A_0+\beta H_J .
 \end{split}                                                        \tag{2}
\]

In the expansion of \(I-S\) of C2495 choose a term \(\alpha\) with \(j_\alpha=1\).
Such a term exists since the off-diagonal entry \(S_{21}\) has augmentation zero and is invertible by the tensor construction from [C2013 (1)](Yin_C_A2013_v1.md#statement).
Let \(\chi\) be trivial on the base group, equal to \(-1\) on this stable letter and \(1\) on the other letters.
It respects the conjugation relations.
Write \(E_\alpha\) for the coordinate projection selecting this term at every digit.
Then \(\chi(L_0)=\bar L_0(I-2E_\alpha)\) and \(\chi(R_0)=(I-2E_\alpha)\bar R_0\), since the two outside multipliers are the stable letter and its inverse.
Moreover \(\chi(S_*)=I,\ \chi(F)=0\), so the entire correction \(H_J\) disappears.
The sign matrix commutes with \(M,P\), and the quadratic and constant terms in \(m_0\) cancel in the difference of the two symmetrizations in (2).
Hence
\[
 \chi(X_\beta)=I+2m_0\operatorname{sym}
           \big(W_1^*D_0 E_\alpha\bar R_0+\bar L_0 E_\alpha D_0 W_2\big).
\]

Choose a single field block \(v\) among the \(q\) column blocks of C2484 and let \(J_v\) embed its \(r_0=e(sl)^5\) coordinates at the first positions of the corresponding copies of \(S\).
Compression to the mutually orthogonal columns of \(W_1^*,J_v\) gives
\[
                 \begin{pmatrix} I&2m_0 B\\ 2m_0 B^*&I\end{pmatrix},
                 \qquad B=D_0 E_\alpha\bar R_0 J_v .                 \tag{3}
\]
Indeed \(W_2\) vanishes on both spaces and the right factor for \(\alpha\) uses only first positions, disjoint from \(W_1^*\).

The integral matrix \(B\) has full column rank modulo two.
The matrix \(D_0\) is unimodular, and the least significant digit of the augmented right factor modulo two is the augmentation of the right modular factor modulo two.
For the latter use [C2484 (7)–(9)](Yin_C_A2484_v1.md#a-nonsingular-contribution-from-the-marked-grid) and [the pointwise factorization](Yin_C_A2484_v1.md#the-dimension-at-a-point) at precision \(l\).
Over the residue field, the right factor is stacked over points \(z\), with its group labels removed by augmentation.
The final normalization in C2484 takes place entirely on the left.
If the right factor on block \(v\) kills \(c\), every \(K_{z,v,v}\) kills \(c\).
For marked \(z\) these matrices are \(E_{z,v,v}^{\mathsf T}J_t E_{z,v,v}\) in the notation of C2484.
Each evaluation is onto because the stacked evaluation (8) there is bijective, and the pairing \(J_t\) is perfect.
Thus each such evaluation kills \(c\), so \(c=0\) by the same bijectivity.
Restriction of scalars to the prime field multiplies the dimension by \(e\), giving the asserted rank.

Let \(B_0=\max(1,\|B\|)\), polynomially bounded in \(m\) by C2495.
The product of all \(r_0\) singular values is at least one by an integral nonzero maximal minor.
If \(p\) singular values exceed \(1/(2m_0)\), then \(1\le B_0^p(2m_0)^{p-r_0}\).
By (3),
\[
        n_-(\chi(X_\beta))\ge p\ge
          \frac{r_0\log(2m_0)}{\log(2m_0 B_0)}
          \ge \frac{r_0\log 2}{\log(2 B_0)}\ \longrightarrow\ \infty .    \tag{4}
\]
This holds for every \(\beta\), including the least integer making (2) strictly positive with bounded inverse.
The ordinary augmentation is the identity.

By (1) the desired bounded \(D\) is impossible on this group, or on the subgroup generated by the coefficients of \(X_\beta\) by restricting \(\chi\).
It remains impossible in overgroups where this character extends, or where a fixed positive fraction of some finite dimensional unitary representation restricts to copies of this character.
For example at bounded index one can induce the character, since the original coset supplies one copy.
This argument gives no such representation for arbitrary torsion-free overgroups.

### Size of the least correction

Here is a choice within C2495 (7)–(10) for which the size of the least integer can be estimated on the regular representation.
Choose \(W_1,W_2\) at the second positions in \(2b\) distinct copies, possible by (7) there.
Take the polynomially bounded \(m_0\) large enough for the inverse estimate in C2495 and with
\[
              m_0/(1+\|L_0\|_{\ell^1}+\|R_0\|_{\ell^1})
                    \longrightarrow\infty .
\]
Let \(T=\binom{L^*}{R},\ V=\binom{S_*}{T},\ G=V^*V\).
We have \(H_J=V^* (F I)V\) and \(\ker G=E_J\), identifying a projection with its range.
For fixed \(F\) as there, let \(\beta_*\) be the least integer with \(X_{\beta_*}\) positive and boundedly invertible.
Then
\[
                            \beta_*\asymp m_0^2.                       \tag{5}
\]
Indeed \(\|P^{-1}\|\le1,\ \|D_0\|,\|D_0^{-1}\|\le2\).
Consequently \(\|\operatorname{sym}(\bar L M\bar R)\|=O(m_0^2)\), and the quadratic form of \(\operatorname{sym}(LMR)\) is bounded in absolute value by \(2 T^*T\) in form order.
As \(H_J\ge cG\) for fixed \(c>0\), (2) gives the upper bound.

For the other direction put \(D_1=D_0P\) and take a unit vector \(z\) in the \(b\)-coordinate space.
Using only first positions in the chosen copies and the bounded inverse of \(S_{21}\), take \(y\) of uniformly bounded norm with
\[
                      W_1 S_*y=-D_1 z,\qquad W_2 S_*y=z .
\]
There is \(u\in\ker S_*\) with \(Tu=-Ty\) and \(\|u\|=O(\|Ty\|/m_0)\).
Indeed the inverse on \(\ker S_*\) for the rescaled stack in C2495 has bounded norm since \(S\) is fixed.
Apply it to the data \((-m_0^{-1}(P^*)^{-1} L^*y,-m_0^{-1}P^{-1}Ry,0)\).
Also \(W_1 y=W_2y=0\), hence \(\|Ty\|=o(m_0)\).
For \(w=y+u\) we have \(Tw=0,\ S_*w=S_*y\), and \(\langle w,H_Jw\rangle=O(1)\).
Expanding the last term of (2) gives
\[
              \bar L M\bar R=m_0^2 W_1^* D_1 W_2+o(m_0^2)
\]
in operator norm, since \(P M P=D_0P\).
Thus \(\langle w,A_0w\rangle=-2m_0^2\|D_1z\|^2+o(m_0^2)\).
As \(\|D_1^{-1}\|\le2\), this proves (5).

### A simultaneous subtraction at the least integer

For this part only, take the direct product of the HNN group with a free group on \(a,c\) and use
\[
                      F=4-a-a^{-1}-c-c^{-1}
\]
from the new factor in (10) of C2495.
This changes the original placement of \(F\).
The factor is torsion-free, \(F\) has augmentation zero, and all other entries of \(A_0,V\) lie on the original factor.
In particular \(H_J=G\otimes F\), and (4) still holds by the trivial character on the new factor.

The lower spectral endpoint of \(F\) is \(f=4-2\sqrt3\).
For the lower bound see [the tree estimate in C2012](Yin_C_A2012_v1.md#a-bounded-inverse-and-independent-central-parameters).
For equality use the vector equal to \(3^{-j/2}\) on words of length \(0\le j\le n\) and zero elsewhere.
Its squared norm is \(1+4n/3\), and its adjacency quadratic form is \(8n/\sqrt3\), counting \(4\cdot 3^{j-1}\) edges entering level \(j\).
The ratio tends to \(2\sqrt3\).

For every \(\beta\ge0\), strict positivity with bounded inverse of \(X_\beta\) is equivalent to that of \(A_0+\beta f G\).
One direction uses \(F\ge f\), and the other follows by testing simple tensors with normalized vectors just described.
In particular for all large \(m\),
\[
 \beta_*=\left\lfloor
    f^{-1}\sup_{0\ne v\perp E_J}
       \frac{-\langle v,A_0v\rangle}{\langle v,Gv\rangle}
                  \right\rfloor+1 .
\]
Here (5) ensures positivity of the threshold for large \(m\), and \(G\) has a gap on \(E_J^\perp\) by C2495 (10).
The quotient supremum at equality precludes a positive lower bound even when it is not attained, since \(G\) is bounded.
On \(E_J\) the matrix is always \(\lambda I\).

Set \(Q_0=F(F^2-8F+4)\), an integral scalar of augmentation zero.
On \([f,8]\) the factorization \(x(x-f)(x-4-2\sqrt3)\) gives \(Q_0^*Q_0\le 8^5(F-f)\) by functional calculus.
Write \(N_0=\lfloor\beta_*/8^5\rfloor\) and subtract \(N_0\) copies of the stack \(V\otimes Q_0\).
The resulting integral matrix \(Y\) satisfies
\[
          Y=X_{\beta_*}-N_0G\otimes Q_0^*Q_0
                    \ \ge\ (A_0+\beta_* fG)\otimes I>0              \tag{6}
\]
with bounded inverse.
Every partial subtraction is admissible by the same lower bound.
The prescribed subspace \(E_J\) tensored with the free group space retains eigenvalue \(2^{-m}\), and augmentation stays the identity.

In fact there is an \(\eta>0\) independent of \(m\) with
\[
                       D(Y)\le (1-\eta)^k D(X_{\beta_*})
\]
for all sufficiently large \(m\).
The gap on the nonzero spectrum of the fixed \(S\) gives \(S_*\le C S_*^2\).
Thus (2) and (5) give \(X_{\beta_*}\le\lambda I+C'\beta_* G\otimes I\).
The matrix \(G_e\) dominates a fixed positive multiple of \(I\) since \((S^*S)_e\) is positive definite by \(\varepsilon S=I\), and the copies are identical.
Hence \((X_{\beta_*})_e\le C''\beta_* G_e\).
The identity coefficient subtracted in (6) is \(N_0\tau(Q_0^*Q_0)G_e\), with \(N_0\) comparable to \(\beta_*\) by (5).
The trace factor is positive since the coefficient of \(a^3\) in \(Q_0\) is \(-1\).
This gives the determinant inequality by conjugating by \((X_{\beta_*})_e^{-1/2}\).
In particular \(\eta\) can be any sufficiently small fixed positive number below \(\tau(Q_0^*Q_0)/(2\cdot8^5 C'')\), taking \(m\) sufficiently large.

The least integer therefore allows many rows in this variant even while ordinary augmentation stays fixed.
By (1)–(4) neither this subtraction nor any further admissible operations on the same group can achieve bounded \(D\).
An approach using the same HNN lift must evade the character by a change of ambient group or change the lift itself.
This does not decide the unrestricted minima in C2550 or either torsion-free question of A0006.

## Current assessment

[Selected decision](#decision-reviewed-character)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inertia, sign evaluation, size of the least correction for the stated placement and simultaneous row subtraction on the independent free group variant. |
| argument | [Argument](#argument) | Constant positive restriction, digit evaluation at a stable letter, rank on one field block, regular threshold and the shared polynomial in the independent factor. |
| dependency | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Constant restriction and codimension bound by the determinant of the identity coefficient, and the proposed sequence. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | The auxiliary choices, digit matrices, projections, gaps and lifts through (11). |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Precision and field dimensions, polynomial evaluations and the pointwise rank factorization of (7)–(9). |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The fixed rank-one block with invertible entries. |
| dependency | [C2012](Yin_C_A2012_v1.md#decision-reviewed-integral-shells) | The free group adjacency estimate by orientation toward the root or away from it. |

### Decision reviewed-character

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:58 |
| status | proved |
| reason | I checked the rank estimate for the augmented field block, the uniform inverse on the kernel and the estimate for all partial subtractions. I accept R2531. I checked the requested attribution in Kesten at (4.5)–(4.6) for two generators with equal probabilities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inertia, sign evaluation, size of the least correction for the stated placement and simultaneous row subtraction on the independent free group variant. |
| argument | [Argument](#argument) | Constant positive restriction, digit evaluation at a stable letter, rank on one field block, regular threshold and the shared polynomial in the independent factor. |
| dependency | [C2550](Yin_C_A2550_v1.md#decision-reviewed-identity-determinant) | Constant restriction and codimension bound by the determinant of the identity coefficient, and the proposed sequence. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | The auxiliary choices, digit matrices, projections, gaps and lifts through (11). |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Precision and field dimensions, polynomial evaluations and the pointwise rank factorization of (7)–(9). |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | The fixed rank-one block with invertible entries. |
| dependency | [C2012](Yin_C_A2012_v1.md#decision-reviewed-integral-shells) | The free group adjacency estimate by orientation toward the root or away from it. |
| support | [Kes59, Theorem 3, p. 347](../literature/pdf/Kes59.pdf#page=12) | The equal-step transition operator has spectral maximum \(\sqrt3/2\) by (4.5)–(4.6) with \(h=2\). Multiplying by four gives the adjacency maximum \(2\sqrt3\), also proved directly in the argument. |
| review | [R2531](../audits/reviews/Yin_R_A2531_v1.md#finding) | Independent check of (1)–(6), the two placements, the determinant decrease and the limitation on extending a character. |
