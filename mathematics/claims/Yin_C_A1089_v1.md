---
author: Yin
---

# Modular factorizations at the characters of a central p-group

For [A0008](../tasks/Yin_T_A0008_v2.md#contract) on 21 December 2026 UTC, I tested the inverse requirement separately on the central characters of the groups in [C756](Yin_C_A0756_v1.md#statement).
On a character of order \(p^j\), reduction modulo \(p\) retains the first \(\varphi(p^j)\) coefficients in the difference from one.
Each nonzero diagonal entry after elimination in this truncated ring allows a row of an integral matrix to be tested.
The resulting dimension deficits can be realized together.
An independent calculation gives negative logarithms even with rational group-ring inverses.

## Statement

Let \(G\) be a discrete group with a finite central \(p\)-subgroup \(C\).
Use the group von Neumann algebra of the left regular representation, its affiliated algebra and the group trace \(\tau\), summed on matrix diagonals.
Use rank for the trace of the range projection and \(\nu\) for the trace of the kernel projection.
Write \(\mathcal P_G\) for the logarithmic determinant with zero omitted as in [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
Put \(k=\mathbb F_{p^a}\).
Suppose that
\[
           F=UV,\qquad
           F\in M_{r,s}(k C),\quad
           U\in M_{r,m}(k G),\quad V\in M_{m,s}(k G).             \tag{1}
\]
Set \(N=\min(r,s)\ge1\).

For each character \(\chi:C\rightarrow\mathbb T\) with image of order \(l=p^j\), put \(d=\varphi(l)\), including \(d=1\) for \(l=1\).
Choose a primitive \(l\)-th root \(\zeta\).
Send \(c\in C\) to \((1-x)^{i(c)}\) in \(k[x]/x^d\), where \(\chi(c)=\zeta^{i(c)}\).
Write \(b_\chi\) for the number of nonzero entries in a diagonal reduction of the resulting matrix by invertible rows and columns over that ring.
For instance a single nonzero entry \(x^h\), \(h<d\), counts once even if it is nilpotent.
Let \(e_\chi\) be the spectral projection for \(\chi\) and use \(\tau_\chi=|C|\tau\) on this central summand, with \(\nu_\chi\) the corresponding nullity.

There is **one** \(S\in M_{aN}(\mathbb ZG)\) such that
\[
 \begin{split}
       S&\equiv I\pmod p,\\
       \nu_\chi(S)&\ge a(b_\chi-m)_+
                         \qquad(\chi\in\widehat C),\\
       \nu(S)&\ge \frac a{|C|}\sum_\chi (b_\chi-m)_+ .             \tag{2}
 \end{split}
\]
Here \(t_+=\max(t,0)\).
In particular, the inverse requirement of \(\mathrm{EF}_p(G)\) alone forces \(b_\chi\le m\) for **each** character.
The same is true under \(D(G)\) by [C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).
Equivalently the deficits in (2) give lower bounds for the multiplicities of \(1/p\) in the respective traces of the selfadjoint integral matrix \((I-S^*S)/p\).
They also bound from below the upper left graph trace for \(S/t\) for every \(t>0\).

### The finite quotients in C756

Take \(C=\langle z\rangle\) of order \(l=p^b\), \(b\ge1\), and assume
\[
                  (1-z)I_n=UV\quad\text{over }kG                  \tag{3}
\]
with inner width \(m<n\).
If \(l>2\), the matrix \(S\) of size \(an\) can be taken with
\[
       \operatorname{rk}_G S\le am+
            \frac{a(n-m)}{l}
                \begin{cases}
                      1 & p>2,\\
                      2 & p=2 .
                 \end{cases}                                      \tag{4}
\]
For \(l=2\), both characters give \(b_\chi=0\) in this test.

For any \(j\ge1\) there is also a matrix \(A_j\) over \(\mathbb ZG\) of size \(a(m+n)\), invertible over \(\mathbb QG\), with
\[
       \mathcal P_G(A_j)
        = a\left((m-n)j+\frac n{p^b}\big(j+(j+1)b\big)\right)
                      \log p.                                     \tag{5}
\]
In particular, this is strictly negative for \(n\ge32m,\ l>2,\ j\ge3\).

Thus the finitely presented word-hyperbolic groups \(H_{p^b}\) of [C756](Yin_C_A0756_v1.md#statement) with \(p^b>2\) fail the inverse requirement and admit (5) with strictly negative logarithm.
In characteristic \(p\) their group rings are stably finite on every direct power.
The ratio of the rank in (4) to the matrix size can be made arbitrarily small at each fixed \(p\) by choosing the incidence parameters and \(b\).
For \(H_l\) of C756 with \(l\) not a power of \(p\), that claim already supplies a failure of the inverse requirement.
These conclusions do not decide the order two case at \(p=2\), other residue characteristics on the \(p\)-power quotients or the evaluation question on the infinite cyclic extension.

## Argument

### Diagonal reduction and its lift

Since \((1-x)^{p^j}=1\) in \(k[x]/x^d\), the map used for a character is well defined.
Changing the chosen primitive root changes the parameter by an automorphism \(x\mapsto1-(1-x)^u\) with \(u\) prime to \(p\) for \(l>1\).
For a nonzero matrix over this ring choose an entry of smallest order in \(x\).
Move it to the upper left and remove its unit factor.
It divides all the other entries, so row and column additions clear its column and row off the pivot.
Iteration gives a diagonal with nonzero entries \(x^{h_i}\), \(0\le h_i<d\).
Their number equals the dimension over \(k\) of the image module modulo \(x\) times that module, by the direct sum of the ideals \(x^{h_i}k[x]/x^d\).
This also proves independence of the operations and the primitive root.

Restrict scalars by the multiplication matrices in a basis of \(k\) over \(\mathbb F_p\).
The resulting equation has every matrix size multiplied by \(a\).
Applying the same restriction to the reducing operations shows that each nonzero diagonal power is repeated \(a\) times, up to permutations.
We may therefore prove (2) over \(\mathbb F_p\).

Fix a character with \(b_\chi>m\) and put \(b'=b_\chi\).
Choose \(c\in C\) with \(\chi(c)=\zeta\), using \(c=1\) for the trivial character.
The map \(\mathbb F_p C\rightarrow\mathbb F_p[x]/x^d\) is onto since \(1-c\) maps to \(x\).
Lift the reducing matrices, keeping only the first \(b'\) rows and columns respectively, and apply them to (1).
This gives a factorization \(\widetilde F=\widetilde U\widetilde V\) in size \(b'\) with the same inner width.
The character reduction of \(\widetilde F\) is \(\operatorname{diag}(x^{h_i})\).

There is an integral lift \(F_0\) of \(\widetilde F\) over \(\mathbb Z C\) such that
\[
                   F_0 e_\chi =
                  \operatorname{diag}((1-\zeta)^{h_i})e_\chi .      \tag{6}
\]
Indeed for \(l>1\) the polynomial \(\Phi_l(X)=1+X^{l/p}+\cdots+X^{(p-1)l/p}\) reduces to \((X-1)^d\) modulo \(p\).
Use \(\Phi_1=X-1\) for the trivial character.
In any integral lift replace \(c'\in C\) by \(X^{i(c')}\), using nonnegative representatives.
Subtract the target diagonal with \(1-X\) in place of \(x\).
The difference is divisible by \(\Phi_l(X)\) modulo \(p\), so over \(\mathbb Z[X]\) it has the form \(\Phi_l(X)D(X)+pE(X)\).
Subtracting \(pE(c)\) from the original lift gives (6).

For every exponent \(h_i<d\) there is a polynomial \(T_i(X)\) over \(\mathbb Z\) with
\[
             T_i(1)\equiv0\pmod p,\qquad
             T_i(\zeta)(1-\zeta)^{h_i}=p .                        \tag{7}
\]
At \(l=1\) take the constant \(p\) and use exponent zero.
For \(l>1\) start with \(\prod_{1\le u\le l,\ (u,p)=1}(1-X^u)\), which at \(\zeta\) equals \(\Phi_l(1)=p\).
Divide this polynomial by \((1-X)^{h_i}\).
At least one factor \(1-X\) remains.
This is the integral form of the root difference valuation used in [C597](Yin_C_A0597_v1.md#valuations-and-distributed-zeros).

### Simultaneous spectral bounds

Take integral group-ring lifts \(U_0,V_0\) of the two new factors.
Set
\[
          T=\operatorname{diag}(T_i(c)),\quad
          B=(U_0V_0-F_0)/p,\qquad S_\chi=I_{b'}+TB .
\]
All entries are integral.
By (7), the entries of \(TB\) modulo \(p\) belong to the ideal generated by \(1-c\).
This ideal has zero \(|C|\)-th power since \(c\) is central of order dividing \(|C|\).
Thus \(S_\chi^{|C|}\equiv I\pmod p\) by the binomial identity in characteristic \(p\).
On the other hand
\[
                       S_\chi e_\chi =
                         p^{-1}T U_0 V_0 e_\chi
\]
by (6) and (7).
With the normalized trace on this summand the last product has rank at most \(m\).
This uses the centrality of \(e_\chi\) to restrict both factors.
In fact \(e_\chi=|C|^{-1}\sum_{g\in C}\overline{\chi(g)}g\) has group trace \(1/|C|\).

Enlarge the power of \(S_\chi\) by an identity block to size \(N\).
Multiply these matrices for the finitely many contributing characters in any order, with the empty product equal to the identity.
On each central summand the rank of the product is at most that of any factor, which in turn is no greater than the rank before taking the power.
This proves (2), restoring the factor \(a\).
The eigenspace at \(1/p\) in the statement is exactly \(\ker S\).
Also \((I+t^{-2}S^*S)^{-1}\) dominates the kernel projection and decreases to it as \(t\downarrow0\).
Its trace is the upper left graph trace in question, as in [C1083](Yin_C_A1083_v1.md#spectral-data-and-the-kernel-projection).

In (3) the image of \(1-z\) has order one in \(x\) when the order of the character is greater than two.
Indeed \(z\) maps to a generator of the character image and we can choose \(\zeta=\chi(z)\).
For a trivial character or one of order two at \(p=2\), the image of \(1-z\) is zero.
Counting these characters gives (4).
Since \(S\) is the identity modulo \(p\), its nonzero kernel contradicts the required affiliated inverse even before comparing any other rational expression.

### A higher congruence for the determinant

Use scalar restriction in (3) and integral lifts \(U_1,V_1\) of the resulting factors of sizes \(an\) by \(am\) and \(am\) by \(an\).
Write
\[
           f=1-z,\qquad B=(U_1V_1-fI_{an})/p,\qquad
           L=1+z+\cdots+z^{l-1}.
\]
As \(f\) is central, for \(j\ge1\) the matrix
\[
       V_j'=V_1\sum_{i=0}^{j-1}f^{j-1-i}(-pB)^i
\]
satisfies \(U_1V_j'=f^j I_{an}-(-pB)^j\).
Consequently with \(Y=f^j+p^jL\) the matrix
\[
      A_j=\begin{pmatrix}
           p^j I_{am} & V_j'\\
           U_1 & (U_1V_j'-Y I_{an})/p^j
          \end{pmatrix}
\]
is integral.
At the trivial character \(Y\) has value \(p^j l\), and at all the other characters its values are \((1-\chi(z))^j\).
It is a unit of \(\mathbb Q C\), by the invertibility of its rational multiplication matrix after extension to \(\mathbb C\).
The Schur complement is \(-Y I_{an}/p^j\), so \(A_j^{-1}\) is over \(\mathbb QG\).
As in [C753](Yin_C_A0753_v1.md#the-integral-logarithm), the triangular eliminations have zero logarithm and the diagonal blocks contribute the sum of their logarithms.
The product of \(1-\chi(z)\) over the nontrivial characters equals \(l\) by evaluating \(1+X+\cdots+X^{l-1}\) at one.
Hence the logarithm of \(Y\) is \((j\log p+(j+1)\log l)/l\), which gives (5).
For \(j\ge3\) and \(p^b>2\), the ratio \((1+(1+1/j)b)/p^b\) is at most \(11/12\).
Indeed the bound with \(1+1/j\) replaced by \(4/3\) decreases for \(b\ge1\), and the starting cases are \(p=2,b=2\) and \(p\ge3,b=1\).
Since \(1/32+11/12<1\), the claimed sign follows.

[C756](Yin_C_A0756_v1.md#statement) supplies the indicated groups, the parameters in (3), the orders of the central subgroups used for the calculation and the separate stable finiteness statement.
No use is made of stable finiteness at other primes.

## Current assessment

[Selected decision](#decision-reviewed-central-modular)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:04 |
| status | open |
| reason | The simultaneous character comparison, inverse failures and higher congruence for the logarithm await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Modular matrix comparison for a finite central p-subgroup, the cyclic case, the integral logarithm and the consequences for C756. |
| argument | [Argument](#argument) | Reduction, compensation by a root difference, summation of kernel bounds, powers and Schur complements. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The inverse requirement under the integral determinant bound. |
| dependency | [C1083](Yin_C_A1083_v1.md#decision-reviewed-critical-graphs) | Graph projection and trace of its upper left block. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Scalar restriction and the triangular and product calculation for the summed logarithm. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Group examples, parameters, central element and modular identities, stable finiteness and the inverse failure for orders not powers of the prime. |
| support | [C597](Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) | Valuation at a root difference, used to identify the relevant length. The integral polynomial calculation here proves the needed identity directly. |

### Decision reviewed-central-modular

| Field | Value |
| --- | --- |
| date | 2026-12-21T13:08 |
| status | proved |
| reason | One integral pivot realizes the deficits over all characters. In the cited finite central examples the inverse test fails at every order greater than two that is a power of the construction prime. The separate determinant construction has a rational group-ring inverse. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Modular matrix comparison for a finite central p-subgroup, the cyclic case, the integral logarithm and the consequences for C756. |
| argument | [Argument](#argument) | Reduction, compensation by a root difference, summation of kernel bounds, powers and Schur complements. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | The inverse requirement under the integral determinant bound. |
| dependency | [C1083](Yin_C_A1083_v1.md#decision-reviewed-critical-graphs) | Graph projection and trace of its upper left block. |
| dependency | [C753](Yin_C_A0753_v1.md#decision-reviewed-stable-counterexample) | Scalar restriction and the triangular and product calculation for the summed logarithm. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Group examples, parameters, central element and modular identities, stable finiteness and the inverse failure for orders not powers of the prime. |
| support | [C597](Yin_C_A0597_v1.md#decision-reviewed-sparse-fourier) | Valuation at a root difference, used to identify the relevant length. The integral polynomial calculation here proves the needed identity directly. |
| review | [R1046](../audits/reviews/Yin_R_A1046_v1.md#finding) | The reduction, all stated dimensions and spectral tests, the logarithm and the exact scope of the applications. |
