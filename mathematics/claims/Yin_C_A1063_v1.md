---
author: Yin
---
# Which singular limits can be tested before completion?

In [A0009](../tasks/Yin_T_A0009_v2.md#contract), the [test for stable finiteness](Yin_C_A1061_v1.md#the-test-at-all-matrix-levels) permits coefficients in the generated von Neumann algebra.
Restricting them to the original algebra changes the answer.
We give two examples on the same cyclic Hilbert space.
In one, every finite system has a joint limit even though the weak closure contains a proper isometry.
In the other, a single sequence of scales recovers the squared distance to the closure of the exact outputs for every system, yet the order of the two limits matters.

## Statement

### Definition of the coefficient tests

For a unital \(*\)-subalgebra \(\mathcal A\subseteq\mathcal B(H)\) with cyclic unit vector \(\Omega\), use the [two spaces and penalties of C1061](Yin_C_A1061_v1.md#definition-of-the-two-limits).
For \(S\) of size \(p\times n\), \(C\) of size \(\ell\times n\) and \(\eta\in H^\ell\), these are
\[
  E:=\overline{C\ker S},\qquad
  F:=\left\{y:(0,y)\in\overline{\operatorname{ran}\binom{S}{C}}\right\},
  \qquad
  d_{u,v}(\eta):=\inf_{z\in H^n}
  \big(\|\eta-Cz\|^2+u\|Sz\|^2+v\|z\|^2\big).
\]

**Definition.**
In the test on the original algebra take all finite \(S,C\) over \(\mathcal A\).
In the tests on its norm closure or weak operator closure allow \(S,C\) over the respective closure.
In every test use marks \(\eta=b\Omega\) with \(b\in\mathcal A^\ell\).
A joint limit means convergence as \(u\rightarrow\infty\), \(v\downarrow0\) through positive values with arbitrary relative rates.
Convergence along one sequence means that the same \(u_j\rightarrow\infty\), \(v_j\rightarrow0\) gives a limit for each fixed system and mark, without a uniformity requirement.

### Two original algebras and their closures

Let \(H:=\ell^2(\{1,2,\ldots\})\), let \(e_i\) be the standard vectors, and write \(e_{ik}\) for the corresponding matrix units.
Put \(\Omega:=e_1\) and let \(V e_i:=e_{i+1}\).
Consider the two unital \(*\)-algebras
\[
  \mathcal A_0:=\mathbb C I+\operatorname{span}_{\mathbb C}\{e_{ik}:i,k\ge1\},
  \qquad
  \mathcal A_1:=\mathbb C\langle V,V^*\rangle
\]
where the second algebra consists of finite polynomials.
Both have cyclic vector \(\Omega\) and weak operator closure \(\mathcal B(H)\).

1. Over \(\mathcal A_0\) every finite system has \(E=F\) and hence a joint limit at every mark.
   This persists under adjoining the inverses of invertible square matrices at all sizes.
2. Over \(\mathcal A_1\) the function \((u,v)\mapsto d_{u,v}(b\Omega)\) on the positive quadrant is semialgebraic for each system and mark.
   For every such system and even for arbitrary \(\eta\in H^\ell\),
   \[
     \lim_{j\rightarrow\infty}d_{2^j,1/j}(\eta)=\operatorname{dist}(\eta,E)^2,\qquad
     \lim_{j\rightarrow\infty}d_{j,2^{-j}}(\eta)=\operatorname{dist}(\eta,F)^2 .       \tag{1}
   \]
   There is also convergence along \((j^\alpha,j^{-\beta})\) for any \(\alpha,\beta>0\).
   Already for the \(1\times1\) matrices \(S=I-V^*\), \(C=I-VV^*\) and \(b=1\), the two limits in (1) are \(1\) and \(0\), while \((j,1/j)\) gives \(1/2\).
3. In the norm closure of \(\mathcal A_0\), for each prescribed sequence of scales there are \(1\times1\) matrices \(S,C\) and the mark \(b=1\) for which the observations fail to converge along that sequence.
   This norm closure is itself stably finite in the [matrix isometry sense](Yin_C_A1061_v1.md#the-test-at-all-matrix-levels).
   The same failure of convergence occurs in the norm closure of \(\mathcal A_1\) and in both weak closures.

## Argument

### Finite matrices and the weak closure

Put \(P:=I-VV^*=e_{11}\).
Since \(e_{ik}=V^{i-1}P(V^*)^{k-1}\), we have \(\mathcal A_0\subseteq\mathcal A_1\).
Each algebra sends \(e_1\) onto the set of finitely supported vectors.
For the coordinate projection \(P_N:=\sum_{i=1}^N e_{ii}\) and \(X\in\mathcal B(H)\), the matrices \(P_N X P_N\) lie in \(\mathcal A_0\) and converge strongly to \(X\).
Thus the common weak closure contains the proper isometry \(V\).

For any given \(S,C\) over \(\mathcal A_0\), choose \(N\) containing all the finitely supported parts of their entries.
Each matrix is a direct sum of a finite matrix on the first \(N\) sites and identical copies of a fixed scalar matrix on the remaining sites.
The range of \(\binom{S}{C}\) is closed.
Indeed, on each copy of the range of the scalar matrix one can use the same bounded right inverse into the orthogonal complement of its kernel, so every square summable sequence in these ranges has a square summable preimage.
Taking the first component equal to zero gives \(F=C\ker S=E\).
The same decomposition of an invertible square matrix gives an inverse over \(\mathcal A_0\), by inverting the finite part and the fixed scalar block separately.
The joint limit follows from [C1061, (3)](Yin_C_A1061_v1.md#the-two-spaces-of-outputs).

### Reducing the shift algebra to finite matrices

Fix \(S,C,b\) over \(\mathcal A_1\) and set \(\eta:=b\Omega\).
There is nothing to show if \(n=0\), so assume \(n\ge1\).
Put
\[
  G:=uS^*S+C^*C+vI,\qquad f:=C^*\eta .
\]
The objective is \(\|\eta\|^2-2\Re\langle f,z\rangle+\langle z,Gz\rangle\), and \(G\ge vI\).
The vector \(f\) has finite support.
Each word in \(V,V^*\) sends \(e_i\) to \(e_{i+k}\) with a fixed integer \(k\) once \(i\) exceeds the length of the word.
At smaller indices it either acts by that shift or sends the vector to zero.
Thus \(G\), indexed by sites with \(n\) coordinates per site, has finite bandwidth and constant diagonals beyond a finite initial segment.
Both bounds can be chosen independently of \(u,v\) by using all the words in the three summands.

Choose an initial segment containing the support of \(f\) and all exceptional sites.
Group the remaining consecutive sites into blocks of the same positive length at least the bandwidth.
In this decomposition
\[
  G=\begin{pmatrix}
    H_0 & J & 0 & 0 &\cdots\\
    J^* & A & B & 0 &\cdots\\
    0 & B^* & A & B &\cdots\\
    0 & 0 & B^* & A &\ddots\\
    \vdots&\vdots&\vdots&\ddots&\ddots
  \end{pmatrix},
\]
where all displayed blocks have entries affine in the two real parameters.
Denote by \(T\) the compression after the initial segment.
It has identical diagonal blocks \(A\), identical upper neighboring blocks \(B\), and \(T\ge vI\).

For a first block \(x\), minimize \(\langle w,Tw\rangle\) with \(w_1=x\).
The minimum is \(\langle x,Xx\rangle\) for a Hermitian matrix \(X\).
Indeed the compression \(T'\) to the remaining sites satisfies \(T'\ge vI\), so if \(J'\) denotes the row \((B,0,\ldots)\), the minimizing remainder is \(-(T')^{-1}(J')^*x\).
The following finite condition determines \(X\) uniquely.
It is the largest Hermitian \(Y\) in the order of quadratic forms satisfying
\[
          \begin{pmatrix} A-Y&B\\ B^*&Y\end{pmatrix}\ge0 .          \tag{2}
\]
To see that \(X\) satisfies (2), fix the first two blocks \(x,y\) and minimize over all later ones.
The tail starting at the second block has the same matrix as \(T\), so the answer is
\(\langle x,Ax\rangle+2\Re\langle x,By\rangle+\langle y,Xy\rangle\).
It is at least \(\langle x,Xx\rangle\).
Conversely, evaluate (2) at each consecutive pair \(w_i,w_{i+1}\) of a finitely supported \(w\) and sum over \(i\ge1\).
The \(Y\) terms telescope and give \(\langle w,Tw\rangle\ge\langle w_1,Yw_1\rangle\).
By continuity this holds for every square summable \(w\), whence \(Y\le X\).

Write \(f_0\) for the initial segment of \(f\).
Minimizing over the remainder after the first tail block leaves
\[
 d_{u,v}(\eta)=\|\eta\|^2+
 \min_{h,x}\left(
   \left\langle \binom{h}{x},
     \begin{pmatrix}H_0&J\\J^*&X\end{pmatrix}\binom{h}{x}\right\rangle
   -2\Re\langle f_0,h\rangle\right).                              \tag{3}
\]
The reduced matrix is bounded below by \(vI\), by taking the same infimum in the lower bound for \(G\).
In particular the finite minimum is attained.

In real and imaginary coordinates, the requirement that \(X\) satisfy (2) and dominate all Hermitian solutions \(Y\) is first-order in the ordered real field with fixed real parameters.
The same is true of (3).
For example positive semidefiniteness can be tested by quantifying over the vectors of the finite block space, and the minimum is an attained value bounding every value from below.
The [Tarski–Seidenberg theorem in Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) therefore makes the graph of \(d_{u,v}(\eta)\) semialgebraic.

### Selecting the order of the limits

For fixed \(\lambda\in\mathbb R\), each of the conditions \(d_{u,v}(\eta)>\lambda\) and \(d_{u,v}(\eta)<\lambda\) is consequently a Boolean combination of signs of finitely many real polynomials in \(u,v\).
For a nonzero polynomial \(\sum a_{rs}u^r v^s\), first taking \(u\rightarrow\infty\) at fixed sufficiently small \(v>0\) selects the largest \(r\), and then taking \(v\downarrow0\) selects the smallest \(s\) among those terms.
The eventual sign is the sign of that coefficient.
The same term dominates on \((2^j,1/j)\) since any smaller \(r\) costs an exponential factor against at most a fixed power of \(j\).
In the reverse order one selects the smallest \(s\) and then the largest \(r\) for that \(s\), exactly as on \((j,2^{-j})\).
Identically zero polynomials have constant sign throughout.

These comparisons of eventual signs apply to each Boolean condition.
Use thresholds \(\lambda\) strictly below and strictly above each of the two iterated limits in [C1061, (3)](Yin_C_A1061_v1.md#the-two-spaces-of-outputs).
The corresponding strict inequalities hold eventually in the indicated order, hence along the designated sequence, proving (1).
Along \((j^\alpha,j^{-\beta})\), collect equal powers \(j^{\alpha r-\beta s}\).
The largest exponent with nonzero combined coefficient decides the sign eventually, or the expression vanishes identically.
Thus each threshold condition stabilizes and the values converge, since they lie in \([0,\|\eta\|^2]\) and a threshold strictly between distinct lower and upper limits could not stabilize.

Finally \(\sqrt{d_{u,v}(\eta)}\) is the distance from \((\eta,0,0)\) to the range of \(z\mapsto(Cz,\sqrt u\,Sz,\sqrt v\,z)\).
These distances are 1-Lipschitz in \(\eta\) uniformly in both scales.
The original marks include every finitely supported vector, so approximation gives convergence for arbitrary \(\eta\) on each sequence and extends both distance identities by continuity.

### Three limits in one scalar system

Take \(S:=I-V^*\), \(C:=P\), \(\eta:=e_1\).
The kernel of \(S\) consists of square summable constant sequences and hence is zero.
The sequence \(z^{(N)}_k:=\max(1-(k-1)/N,0)\) satisfies \(Cz^{(N)}=e_1\) and \(\|Sz^{(N)}\|^2=1/N\).
Thus \(F=\mathbb C e_1\) and (1) gives the two endpoints.

To verify the intermediate value, let \(a\) be the infimum of
\[
    u\sum_{k\ge1}|z_k-z_{k+1}|^2+v\sum_{k\ge1}|z_k|^2
\]
at \(z_1=1\).
For \(z_1=x\) the corresponding infimum is \(a|x|^2\) by homogeneity.
Fixing the second coordinate \(y\) therefore gives
\[
   a=v+\inf_{y\in\mathbb C}\{u|1-y|^2+a|y|^2\}
     =v+\frac{ua}{u+a}.
\]
It follows from \(a\ge v>0\) that
\[
    a=\frac{v+\sqrt{v^2+4uv}}2,\qquad
    d_{u,v}(e_1)=\inf_{x\in\mathbb C}\{|1-x|^2+a|x|^2\}=\frac a{1+a}.
\]
At \(u=j,\ v=1/j\), \(a\rightarrow1\), proving the claim.

### What changes in norm closure

Apply [the oscillation construction of C1061](Yin_C_A1061_v1.md#forcing-oscillation-on-any-prescribed-sequence) to \(V\) on \(H\).
Here \(P=e_{11}\), \(W_n=e_{n1}\), \(P_n=e_{nn}\) in that construction.
For any prescribed sequence it gives
\[
      S=\sum_{n\ge1}s_n e_{nn},\qquad C=\sum_{n\ge1}c_n e_{1n}
\]
with both series converging in norm.
All partial sums belong to \(\mathcal A_0\).
The mark \(b=1\) satisfies \(Pb\Omega=e_1\), so the observations have subsequential limits \(0\) and \(1\).
This also proves the assertion for both larger closures.

To check stable finiteness of the norm closure of \(\mathcal A_0\), let \(W\) be any isometry over this closure at matrix size \(m\).
Approximate it in norm by \(W_k\in M_m(\mathcal A_0)\), using entrywise approximation at fixed size.
Then \(W_k^*W_k\rightarrow I\), so for large \(k\) these operators are bounded below by \(I/2\).
The finite and repeated scalar blocks of \(W_k\) are square and bounded below in norm by \(1/\sqrt 2\).
They are therefore invertible with inverse norms at most \(\sqrt2\), giving the same bound on \(W_k^{-1}\).
Now \(W_kW_k^*-I=W_k(W_k^*W_k-I)W_k^{-1}\rightarrow0\), so \(WW^*=I\).
The limiting obstruction concerns the represented weak closure.

## Sources and scope

On 21 December 2026 UTC a delegated researcher for Yin investigated the restriction of [C1061](Yin_C_A1061_v1.md#decision-reviewed-singular-limits) to original coefficients.
The two examples and the selection of sequences are project deductions.
The [description of a resolvent in Yin_C_F0195](Yin_C_F0195_v2.md#argument) suggested reducing the shift calculation to a first-order condition in finitely many variables.
Here (2) selects a largest matrix.

For that reduction I checked [Dritschel and Rovnyak, §3, pp. 7–8](../literature/pdf/DR10--author-survey.pdf#page=7) in the [author survey](../audits/literature/DR10/readme.md).
Definition 3.1 gives the maximality description of the Schur complement and Lemma 3.3 describes its successive blocks for a positive Toeplitz operator.
For a tridiagonal tail, minimizing over the remainder leaves the \(2\times2\) block matrix with first row \((A,B)\) and last diagonal block \(X\).
The survey omits the proof of that lemma.
The argument here proves the needed finite test directly by minimization and telescoping.

I checked [Coste, Theorem 2.6, printed p. 28, PDF p. 29](../literature/pdf/Cos00--october-2002.pdf#page=29) in the October 2002 text.
The theorem permits all fixed real coefficients, so the real and imaginary parts of the system entries and the threshold need no algebraicity assumption.
I accept it for the first-order conditions above.
I read its deduction by projection and complementation without independently reviewing the underlying projection theorem.

## Current assessment

[Selected decision](#decision-reviewed-original-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:30 |
| status | open |
| reason | The two counterexamples, finite characterization of the tail and choice of common sequences await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two original algebras, the fixed sequences, the norm closure obstruction and stable finiteness of the smaller norm closure. |
| argument | [Argument](#argument) | Finite blocks, a largest Schur complement, polynomial signs, the scalar model and oscillating coefficients. |
| dependency | [C1061](Yin_C_A1061_v1.md#decision-reviewed-singular-limits) | The two iterated distances, their joint criterion and the construction of oscillation for each prescribed sequence. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order descriptions over the reals imply semialgebraicity of (3) and its threshold sets. |
| support | [Schur complements](#sources-and-scope) | The Toeplitz Schur complement method and its direct finite test here. |

### Decision reviewed-original-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:40 |
| status | proved |
| reason | The finite blocks and the shift give different behavior before completion. A largest Schur complement reduces each shift test to real polynomial conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two original algebras, the fixed sequences, the norm closure obstruction and stable finiteness of the smaller norm closure. |
| argument | [Argument](#argument) | Finite blocks, a largest Schur complement, polynomial signs, the scalar model and oscillating coefficients. |
| dependency | [C1061](Yin_C_A1061_v1.md#decision-reviewed-singular-limits) | The two iterated distances, their joint criterion and the construction of oscillation for each prescribed sequence. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | First-order descriptions over the reals imply semialgebraicity of (3) and its threshold sets. |
| support | [Schur complements](#sources-and-scope) | The Toeplitz Schur complement method and its direct finite test here. |
| review | [R1021](../audits/reviews/Yin_R_A1021_v1.md#finding) | Both examples, inverse closure, first-order reduction, three path limits, norm closure and all cited inputs. |
