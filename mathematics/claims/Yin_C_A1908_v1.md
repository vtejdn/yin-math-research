---
author: Yin
---

# Three heights with a two-point middle coefficient and two terms at each end

A positive scalar with a uniformly invertible middle coefficient can have divergent negative logarithm even when its two extreme coefficients are half differences of group elements.
For the same collected terms **every** lift to a torsion-free group has full logarithm at least \(-\log 2\).
A path of just three vertices gives the determinant identity and identifies the kernel projection in the original division closure.

I obtained the construction on 26 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The finite path uses three nontrivial characters of the Klein four group.
The projections at the two ends carry the dependence on the input group.

## Statement

Let \(J\) be a countable discrete group and \(P,Q\in\mathbb CJ\) projections of equal trace.
Write \(\tau\) for the group trace, \(\nu\) for the trace of the kernel projection, \(\ell\) for the full logarithmic determinant, \(\mathcal P\) for the logarithmic integral off zero and \(D_J\) for the division closure of \(\mathbb CJ\) in the affiliated algebra.
Set
\[
                            C=1-P+PQP .
\]
Let \(K\) be the semidirect product of the Klein four group \(F\) by an infinite cyclic group with generator \(t\), cycling the three nonidentity elements.
Work in \(J'=J\times K\) and fix \(1\ne r\in F\).
Put
\[
 \begin{aligned}
           p&=(1-r)/2,\qquad d=t p t^{-1},\qquad V=p t^{-1},\\
           \Pi&=p(1-d)P+d(1-p)(1-Q),\\
           H_\alpha&=2-\alpha\Pi-V-V^*,\qquad 0\le\alpha\le1,\qquad H=H_1 .
 \end{aligned}                                                       \tag{1}
\]
The coefficient of height zero for \(t\) in \(H\) is \(2-\Pi\), with masses \(1/4,3/4\) at \(1,2\), respectively.
The other heights are \(\pm1\), each with exactly two terms.
All \(H_\alpha\) are positive and
\[
                      H_\alpha\ge (1-\alpha)(2-\sqrt2) .
\]

### The endpoint and regularization

For \(s>0\) set
\[
        f_2=(2+s)^2-1,\qquad f_3=(2+s)^3-2(2+s),\qquad
        a=f_3-\alpha f_2.
\]
There is the exact identity
\[
  \boxed{\quad
     4\tau\log(H_\alpha+s)
       =\log(2+s)-\log a+
           \tau\log\big((a^2-\alpha^2)+\alpha^2 C\big) .\quad}        \tag{2}
\]
It holds also at \(s=0\) with the full logarithm, allowing \(-\infty\).
In particular
\[
 \begin{aligned}
               4\nu(H)&=\nu(C),\\
         4\mathcal P(H)&=\log 2+\mathcal P(C)+\nu(C)\log12,\\
        p_{\ker H}\in D_{J'}&\quad\Longleftrightarrow\quad
                                  p_{\ker C}\in D_J .                \tag{3}
 \end{aligned}
\]
For \(0<u<1\) the positive spectral masses satisfy
\[
          4\tau\mathbf1_{(0,u/3]}(H)\ge\tau\mathbf1_{(0,u]}(C).       \tag{4}
\]

### Individual lifts of collected terms

For any group homomorphism \(\pi:\Lambda\to J'\) whose image contains the support of \(H_\alpha\), replace each distinct group element in this support by an arbitrary one of its preimages, keeping its coefficient.
Denote the result by \(\widetilde H_\alpha\).
If \(\Lambda\) is torsion-free, then
\[
                   \ell(\widetilde H_\alpha)\ge-\log 2 .             \tag{5}
\]
This implies injectivity, without requiring the lifts to preserve selfadjointness.
The estimate only needs the ratio of the two lifted terms at one extreme height to have infinite order.
In particular the same estimate holds for arbitrary choices at the middle height even if their multiplication relations change.
If \(q\ge2\) is an integer clearing the rational coefficients when they are rational, the integral lift of \(qH_\alpha\) has full logarithm at least \(\log(q/2)\).

### Matrix inputs

Every \(k\)-square \(X\) over \(\mathbb CG\) on a countable discrete group gives a choice in (1), with \(J=G\times L\) and \(D,m,\lambda,L\) as in [C1907](Yin_C_A1907_v1.md#statement), such that
\[
 \begin{aligned}
           4D\nu(H)&=\nu(X),\\
     4D\mathcal P(H)&=D\log2+
                 2\big(\mathcal P(X)-(k-\nu(X))\log\lambda\big)
                       +\nu(X)\log12,\\
          p_{\ker H}\in D_{J'}&\quad\Longleftrightarrow\quad
                                  p_{\ker X}\in M_k(D_G).            \tag{7}
 \end{aligned}
\]
Input traces here are summed on the matrix diagonal.
If \(G\) is torsion-free, all torsion in \(J'\) lies in a normal elementary abelian group of order \(4D\), realizing the denominator in (7).
For integral inputs \(q=4Dm^2\) gives \(qH\in\mathbb ZJ'\) and
\[
                      \|H\|_{\ell^1}\le6+k(1+m^2).
\]
In particular a fixed size and row and column coefficient bound give a fixed output bound and fixed positive slope in the logarithmic identity, including after clearing denominators.

There is an injective \(qH\) of this form on a finitely presented group whose finite subgroups are elementary abelian of exponent dividing two, with
\[
               \tau\mathbf1_{(0,e^{-v}]}(qH)\ge c v^{-1+10^{-10}}
\]
for some \(c>0\) and all large \(v\).
Thus its logarithmic integral diverges although (5) holds for every torsion-free lift of its support after rescaling.

## Argument

### Three characters

Write
\[
             e_0=p(1-d),\quad e_1=pd,\quad e_2=d(1-p),
                    \qquad e_*=(1-p)(1-d).
\]
Since \(r\) and \(trt^{-1}\) generate \(F\), these are its four character projections.
Each has trace \(1/4\).
The shift fixes \(e_*\) and cycles \(e_0,e_1,e_2\) in that order.
Indeed the third nontrivial group element is the product of the first two, so its sign is the product of their signs.
It follows that \(e_{ij}=t^i e_0 t^{-j}\), \(0\le i,j\le2\), are matrix units with \(e_{ii}=e_i\), and \(V=e_{01}+e_{12}\).
The two summands of \(\Pi\) are projections on disjoint character spaces, so \(\tau\Pi=1/4\) by equality of the traces of \(P,Q\).

The remaining projection \(e_*\) gives the constant \(2\) for \(H_\alpha\).
In the matrix units the other part of \(H_\alpha\) is
\[
                B_\alpha=\begin{pmatrix}
                    2-\alpha P&-1&0\\
                    -1&2&-1\\
                    0&-1&2-\alpha(1-Q)
                \end{pmatrix},                                      \tag{6}
\]
with trace one fourth of the sum of the three diagonal traces.
At \(\alpha=1\) its quadratic form on \((x,y,z)\) is
\[
            \|x-y\|^2+\|y-z\|^2+\|(1-P)x\|^2+\|Qz\|^2 .
\]
This proves positivity.
The scalar tridiagonal matrix \(B_0\) has eigenvalues \(2-\sqrt2,2,2+\sqrt2\) by its characteristic polynomial.
Taking the convex combination gives the lower bound in the statement.

### The two ends

Let \(E_0=p_{\ker C}\), the projection onto the intersection of the range of \(P\) and the kernel of \(Q\).
This follows from the form of \(C\).
The kernel in (6) at one consists precisely of \((x,x,x)\) for \(x\) in the range of \(E_0\).
Consequently
\[
                     p_{\ker H}=\tfrac13\sum_{i,j=0}^2 E_0 e_{ij} .
\]
This proves the nullity formula and one implication for the division closures by subgroup inclusion.
For the other implication compress by \(e_0\) to obtain \(E_0 e_0\in D_{J'}\).
Take the normal finite-index subgroup \(J\times\langle t^3\rangle\).
The identity coset coefficient is \(E_0/4\), so lies in the division closure of this subgroup by the [finite-index argument of C1900](Yin_C_A1900_v1.md#a-minimal-set-of-cosets).
By [C132](Yin_C_A0132_v1.md#argument) the intersection of that closure with the original affiliated algebra is \(D_J\).
For (4) take \(x\) in the spectral space of \(C\) for \([0,u]\), which is contained in the range of \(P\) for \(u<1\).
The Rayleigh quotient on \((x,x,x)\) is at most \(u/3\).
Projection onto the spectral space of \(B_1\) for \([0,u/3]\) is injective there, since a nonzero vector in the complementary spectral space has strictly larger quotient.
Taking traces by polar decomposition, scaling by \(1/4\) and subtracting the equal kernel contributions gives (4).

### Determinant of the path

Use the summed trace for matrices and its restriction on a corner, without renormalizing.
The positive scalar matrix \(B_0+sI\) has determinant \(f_3\) and its inverse restricted to the two endpoints has diagonal entries \(f_2/f_3\) and off-diagonal entries \(1/f_3\), by cofactors.
Put \(R_0=1-Q\).
Writing \(B_\alpha+sI\) as this scalar matrix minus \(\alpha\) times the projection onto the two endpoint spaces \(P,R_0\), its logarithmic determinant is
\[
       \log f_3+
          \ell\left(\frac1{f_3}
           \begin{pmatrix}
                  aP&-\alpha P R_0\\
                  -\alpha R_0 P&aR_0
           \end{pmatrix}_{P\oplus R_0}\right).
\]
Indeed for the inclusion \(L_0\) of those two spaces, eliminate either diagonal block in the matrix with diagonal \(B_0+sI,I\) and upper right block \(\sqrt\alpha L_0\) and its adjoint below.
Both Schur complements are positive invertible for \(s>0\).
The eliminations use shears of full logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Since \(\tau P+\tau R_0=1\), the two terms in \(\log f_3\) cancel.
Now \(a>\alpha\) for \(s>0\), by the formulas for \(f_2,f_3\).
Eliminating \(a R_0\) gives
\[
       (\tau R_0-\tau P)\log a+
           \tau_P\log\big((a^2-\alpha^2)P+\alpha^2 P Q P\big),
\]
where \(\tau_P\) is the restricted trace.
The complementary block of \((a^2-\alpha^2)+\alpha^2 C\) equals \(a^2(1-P)\).
Thus the last display equals the full trace logarithm of this element minus \(\log a\), proving (2) after insertion of \(e_*\).

At \(s=0\) one has \(a=4-3\alpha\).
The limit follows from monotone convergence after subtracting a constant upper bound.
For \(\alpha=1\) we have
\[
                   a=1+6s+5s^2+s^3,\qquad
                   a^2-1=12s+O(s^2).
\]
Subtract \(\nu(C)\log s\) on both sides of (2) before taking the limit.
The left side tends to \(4\mathcal P(H)\) by the nullity formula, and the zero eigenspace on the right contributes \(\nu(C)\log12\).
This proves (3), including the case of divergent omitted-zero logarithms.

### The lift

The \(t\)-height composed with \(\pi\) is onto because the two negative extreme terms of \(H_\alpha\) are \(-t^{-1}/2\) and \(r t^{-1}/2\).
Multiply the lifted element on the right by the inverse of the lift of \(t^{-1}\).
It has only nonnegative heights now, and its coefficient at zero is \((w-1)/2\) for the ratio \(w\) of the two lifted terms in the height kernel.
Since \(\pi(w)=r\ne1\), the element \(w\) has infinite order in a torsion-free group.
Its regular law in the cyclic subgroup is Haar, so this coefficient has full logarithm \(-\log2\).
Apply [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) to deduce (5), since the right multiplication was unitary.
The positive extreme can be used instead by reversing the height.

### Realizing the input

Use [C1907 (1)–(4)](Yin_C_A1907_v1.md#statement), keeping its matrix units \(\Phi\), corner \(f_0\) and selfadjoint unitary \(U\).
Write \(P_{\rm old}=(1+g)/2\) and let \(R=P_{\rm old}(1+h)/2\) be the smaller projection there.
Use \(P=R\) here.
On the matrix corner let \(S\) exchange the first and second blocks of \(k\) coordinates and fix the remaining ones, extending it by the identity off \(f_0\).
Take \(Q=U S R S U\).
It is a projection of the required trace.

To check the compression, \(R\) selects the second block of \(k\) coordinates on \(f_0\), while \(S R S\) selects the first.
The compression of \(U\) to their sum has zero diagonal blocks by [C1907 (5)](Yin_C_A1907_v1.md#writing-a-contraction-as-a-corner).
Thus \(R Q R\) is unchanged there if \(S R S\) between the two copies of \(U\) is replaced by \(P_{\rm old}\).
Off \(f_0\), both \(S\) and \(U\) are the identity and \(R\le P_{\rm old}\).
So \(C\) is precisely the scalar \(C\) of C1907.
Combining (3) with the identities there gives (7).
The finite normal group in C1907 times \(F\) gives the asserted torsion bound, since the quotient is \(G\times\mathbb Z^2\).

For integral input \(Q\) differs from \(P\) by the matrix-unit copy of the conjugate of the first \(k\)-coordinate projection by the matrix \(B\) of C1907 minus the second \(k\)-coordinate projection.
As in that proof, this difference costs at most \(k(m^2+1)\) in coefficient norm and a denominator \(Dm^2\).
Both \(P\) and \(1-P\) have bounded coefficient norm, with \(\|P\|_{\ell^1}=1\).
In fact \(1-P\) need not have coefficient norm one, so we first bound \(\Pi\) directly.
Writing \(Q=P+(Q-P)\), its fixed part is
\[
                   e_0 P+e_2(1-P)
                   = e_2+(e_0-e_2)P .
\]
Here \(e_0-e_2=p-d\) has norm one in the coefficient sum, as do the character projections.
Thus \(\|\Pi\|_{\ell^1}\le2+k(m^2+1)\).
The remaining terms of \(H\) cost at most four, proving the bound.
Since \(e_i\) have denominator four and \(D\) is divisible by four, the displayed scaling clears all coefficients.

Use the positive scalar of [C1114 (1)](Yin_C_A1114_v1.md#statement) for \(X\).
The input has no kernel, so neither does \(H\).
By [C1907 (1)](Yin_C_A1907_v1.md#statement), its small positive spectral mass passes to \(C\) with the squared and rescaled threshold and weight \(1/D\).
Apply (4) and scale by \(q\).
For example at large \(v\), values of \(X\) in \((0,e^{-v}]\) contribute to \(qH\) below \(e^{-v}\) since \(q e^{-2v}/(3\lambda^2)\le e^{-v}\).
This gives the stated bound with a fixed factor \(1/(4D)\).
Both new direct factors have finite presentations by adjoining one acting generator to a finite group with its conjugation relations.
Projections onto the factors show that the finite subgroups still have exponent dividing two, which implies commutativity.

The simultaneous use of (5) and (7) locates the obstruction for this construction.
The middle coefficient stays uniformly positive, and the original kernel and logarithmic loss are recovered at the endpoint of (1).
The two terms at an extreme height already rule out transporting that loss by lifting collected terms to a torsion-free group.
This does not rule out constructions that change the extreme coefficients or have no such height.

## Current assessment

[Selected decision](#decision-reviewed-three-heights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three heights, exact determinant, endpoint recovery and tail, all collected support lifts, the original matrix tests and the example. |
| argument | [Argument](#argument) | The three character corner, the two ends of the path, the regularized and omitted logarithms, the extremal coefficient and the matrix specialization. |
| dependency | [C1907](Yin_C_A1907_v1.md#decision-reviewed-conjugate-involutions) | Scalar compression, the conjugating matrix, exact laws, lattice and recovery and coefficient estimates. |
| dependency | [C1900](Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | Descent of the coefficient at the identity coset to the actual division closure. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Division closure in the constant subgroup of a central cyclic extension. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic determinant of shears and inequality (2) at the extreme height. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional positive injective input, tail estimate (1) and finite presentation with the torsion restriction. |

### Decision reviewed-three-heights

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:00 |
| status | proved |
| reason | I accept (1)–(7) after R1873 checked the determinant and kernel computations, the input reduction and the lift at an extreme height. The two summands of the middle projection may include zero, as now clarified. The proof uses their orthogonality and combined trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three heights, exact determinant, endpoint recovery and tail, all collected support lifts, the original matrix tests and the example. |
| argument | [Argument](#argument) | The three character corner, the two ends of the path, the regularized and omitted logarithms, the extremal coefficient and the matrix specialization. |
| dependency | [C1907](Yin_C_A1907_v1.md#decision-reviewed-conjugate-involutions) | Scalar compression, the conjugating matrix, exact laws, lattice and recovery and coefficient estimates. |
| dependency | [C1900](Yin_C_A1900_v1.md#decision-reviewed-finite-joins) | Descent of the coefficient at the identity coset to the actual division closure. |
| dependency | [C132](Yin_C_A0132_v1.md#decision-maximal-fiber) | Division closure in the constant subgroup of a central cyclic extension. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic determinant of shears and inequality (2) at the extreme height. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Unconditional positive injective input, tail estimate (1) and finite presentation with the torsion restriction. |
| review | [R1873](../audits/reviews/Yin_R_A1873_v1.md#finding) | Independent review of the entire statement and argument, including the zero endpoint spaces and the exact scaling of the tail. |
