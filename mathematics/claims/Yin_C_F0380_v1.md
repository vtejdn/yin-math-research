---
author: Yin
---

# The critical single-edge polynomial has exactly one real root before reflection

<a id="statement"></a>
## Two simple real resonances at the imaginary unit

In the [critical integer-tail product at the prescribed point \(i\)](Yin_C_F0373_v12.md#statement), write \(p(t)=1+c_1t+c_2t^2+c_3t^3\) for the limiting rank-one pulse and \(Q(t)=p(t)p(-t)\) for a reflected physical edge.
The coefficients are real and satisfy
\[
  0.567<c_1<0.568,\qquad 0.261<c_2<0.263,\qquad 0.160<c_3<0.162.
\]
The polynomial \(p\) has strictly positive derivative on the whole real axis and exactly one real zero \(t_*\), with \(-1.72<t_*<-1.68\).
Consequently the finite set of real roots used in the [deterministic amplitude bands](Yin_C_F0373_v13.md#statement) is exactly \(\{t_*,-t_*\}\), and both roots of \(Q\) are simple.
In particular the exponent of the homogeneous lattice bound in the [square-size comparison](Yin_C_F0373_v12.md#square-size-phases) can be taken to be one.
The ordinary lower bound after putting back the actual band integers is still open.

<a id="argument"></a>
## Six affine coordinates and the represented feature block

Represent \(x,y,z\) by free standard semicirculars on the usual full Fock space over three letters, with vacuum trace.
Put \(A=2+x,\ B=xy+yx+zyz,\ R=(AB-i)^{-1},\ R'=(BA-i)^{-1}\).
On six channel coordinates form the affine operator
\[
 L=\begin{pmatrix}
 0&I&x&y&z&0\\
 iI&A&0&0&0&0\\
 x&0&0&-I&0&0\\
 y&0&-I&0&0&0\\
 z&0&0&0&0&-I\\
 0&0&0&0&-I&y
 \end{pmatrix}=L_0+\sum_{j=1}^3 A_j s_j .
\]
The lower-right four-coordinate pivot \(D\) is invertible: its first pair inverse is the same signed exchange, and its last pair inverse is \(\left(\begin{smallmatrix}-y&-I\\-I&0\end{smallmatrix}\right)\).
The Schur complement is precisely \(K=\left(\begin{smallmatrix}B&I\\ iI&A\end{smallmatrix}\right)\).
If \(M=(\operatorname{id}\otimes\tau)(L^{-1})\), the feature block \(G\) in the [one-edge formula](Yin_C_F0373_v12.md#edge) is the submatrix of \(M\) with both index lists \((1,3,2)\).
Indeed the inverse multipliers on the first auxiliary coordinate insert \(y\) on the corresponding left and right sides of the physical inverse, and \(D^{-1}_{11}=0\) in auxiliary indexing.
Equivalently varying \(x\) on a site increments this very triple by its two exchanged off-diagonal entries and the third diagonal entry.
Thus \(p(t)=\det(I+tJG)\) with \(J\) swapping the first two features and fixing the third, in the same normalization as the physical perturbation.

Here is an unconditional bound for this free inverse.
Each semicircular has norm two, \(0\le A\le4I\), and \(\|B\|\le16\).
With \(S=A^{1/2}\), the cyclic identity at \(i\) using \(SBS=(SBS)^*\) gives \(\|R\|,\|R'\|\le1+\|S\|\|SB\|\le65\).
For \(R'\) one may use the reversed products, or take the adjoint of the identity at \(-i\).
The four blocks of \(K^{-1}\) are \(RA,-R,-iR',BR\), so its norm is below \(1600\).
The connection from the pivot to the physical part has row norm at most \(\sqrt{12}<4\), and \(\|D^{-1}\|\le3\).
Both elimination multipliers have norm at most \(13\), whence \(\|L^{-1}\|<300000\).
These estimates do not require a spectral gap below \(A\).

<a id="certificate"></a>
## An exact residual bound on the free Fock space

Use the fixed rational complex matrices \(W,T\) in the [integer witness and its verifier](../computations/programs/Yin_J_F0011/verify.py).
Here \(W\) is the displayed integer witness divided by \(10^{12}\), and \(T\) the displayed Hermitian matrix divided by \(10\).
The actual integer entries and their realification order are specified by the function named witness there.
Write \(B_j=W A_j\) and \(D_W=L_0-\sum A_j W A_j\).
The exact checks give
\[
 \|W\|_{\rm HS}<2,\qquad \|D_WW-I\|_{\rm HS}<3\cdot10^{-12},
 \qquad 0<T,\quad \|T\|\le31,\quad T-\sum B_j^* T B_j\ge I,\quad
 \Big\|\sum A_j^*A_j\Big\|\le3 .
\]
All six matrices are represented in the [computation record](../computations/programs/Yin_J_F0011/readme.md) by real and imaginary integer blocks with the given denominators.
For the two Hilbert--Schmidt comparisons the squared norm in the doubled real representation is twice the original squared norm.
For the Hermitian inequalities the program uses strict diagonal dominance by rows after the stated identity is subtracted.
Only these rational comparisons, not the floating-point search for the witnesses, enter the following argument.

For a complex unit vector \(e\) on the six coordinates start with \(v_\varnothing=We\), and for each word \(w\) put \(v_{jw}=-W A_j v_w\).
The displayed inequality for \(T\) summed over each generation gives by telescoping
\[
         \sum_w\|v_w\|^2\le \langle v_\varnothing,T v_\varnothing\rangle
                       \le 31\cdot4 .
\]
Thus the full word sequence is a vector \(v\) in the Fock representation.
Each \(s_j\) prefixes the letter \(j\) or deletes it when it is already the first letter.
At the vacuum the residual of \(Lv-e\otimes\Omega\) is \((D_W W-I)e\).
At \(jw\) it is \(-(D_W W-I)A_j v_w\): the children contribute \(-\sum A_i W A_i v_{jw}\) and the parent contributes \(A_jv_w\).
It follows that \(\|Lv-e\otimes\Omega\|<3\cdot10^{-12}\sqrt{1+3\cdot31\cdot4}<6\cdot10^{-11}\).
Applying the unconditional bound on \(L^{-1}\) and restricting to the vacuum yields
\[
                            \|M-W\|<2\cdot10^{-5}.
\]
This test selects the actual inverse by its action on the vacuum even if a finite-dimensional algebraic Dyson equation has additional roots.

<a id="roots"></a>
## Coefficients and real roots

Compress \(W\) to the same three features and multiply on the left by \(J\), giving \(V\).
The three coefficients of \(\det(I+tV)\) are computed by Newton's identities from the exact traces of \(V,V^2,V^3\).
All three are real for this witness, as checked by the doubled integer representation.
For \(\varepsilon=2\cdot10^{-5}\) the \(k\)-th true coefficient differs by at most
\(\binom3k k(2+\varepsilon)^{k-1}\varepsilon\), since that coefficient is the trace of the \(k\)-th exterior power and the tensor-power difference telescopes.
Thus \(3\varepsilon,13\varepsilon,13\varepsilon\) suffice for \(k=1,2,3\).
The verifier bounds the resulting coefficient intervals strictly inside those in the statement, retaining the exact rational margins.
Reality of the true coefficients follows from the [physical cubic formula](Yin_C_F0373_v12.md#cubic).

The inequality \(263^2<3\cdot160\cdot567\) now implies that \(p'(t)=c_1+2c_2t+3c_3t^2\) is strictly positive.
At \(-1.72\) the coefficient intervals give a negative upper bound for \(p\); at \(-1.68\) they give a positive lower bound.
This proves the bracket and simplicity.
Reflection gives the two distinct simple real roots of \(Q\), with no other real roots.
Each permits the ordinary simple-root perturbation estimate for nearby coefficient vectors; these coefficient bounds alone do not quantify the perturbation from already restored integer edges.

## Current assessment
[Selected decision](#decision-pulse-certificate-reviewed)

## Assessment history

### Decision pulse-certificate-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:47 |
| status | open |
| reason | A rational word-energy witness and free inverse residual enclose the physical cubic coefficients tightly enough to identify all real resonances. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two simple reflected resonances](#statement) | The limiting free single-edge object of the critical integer model, its cubic coefficients, simple zeros and the homogeneous lattice exponent. |
| argument | [Free affine representation](#argument) | Exact compressed feature block, free operator inverse and unconditional norm estimate. |
| support | [Fock residual](#certificate) | Finite rational witness, summable word solution, physical vacuum and its error bound. |
| support | [Root intervals](#roots) | Exterior-power coefficient stability, rational interval tests and the derivative sign. |
| support | [Exact arithmetic verifier](../computations/programs/Yin_J_F0011/verify.py) | The two fixed rational matrices, residual, positivity tests and rational coefficient bounds. |

### Decision pulse-certificate-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:50 |
| status | proved |
| reason | The finite integer witness controls the true vacuum inverse and certifies strict monotonicity of the limiting pulse cubic and the simplicity of both reflected real roots. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exactly two simple reflected resonances](#statement) | The critical model at i, certified coefficients, negative root location, and the degree-one homogeneous lattice exponent. |
| argument | [Six-coordinate linearization](#argument) | Schur complement, actual feature block and unconditional norm estimate for the free inverse. |
| support | [Exact rational witness and Fock residual](#certificate) | Summability of all word layers, true vacuum inverse and a certified error below two times ten to the minus five. |
| support | [Independent integer check](../computations/programs/Yin_J_F0011/verify.py) | Exact finite matrices and bounds used in the coefficient and derivative inequalities. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v1.md#single-edge-cubic) | Analytic Fock residual and separate Gaussian-integer recomputation, enclosure, reflected roots and actual-model limitation. |
