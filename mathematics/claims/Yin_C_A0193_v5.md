---
author: Yin
---

# Actual conjugation coefficients and a failure of one-step repeated-label elimination

## Statement

Let \(G\) be torsion-free, \(H=\langle h\rangle\) with \(h\ne e\), and \(B=\mathbb C(h)\).
The actual coefficient field \(C_g=B\cap gBg^{-1}\) in the legal changes of [C193 v4](Yin_C_A0193_v4.md#statement) is \(\mathbb C\) when \(H\cap gHg^{-1}\) is trivial.
Otherwise, writing
\[
 H\cap gHg^{-1}=\langle h^m\rangle,\qquad
 h^m=gh^ng^{-1},\qquad m>0,\ n\ne0,
\]
one has \(C_g=\mathbb C(h^m)\) and
\(\sigma_g(f(h^m))=f(h^n)\).
This is a direct application of the retained subgroup-intersection and cyclic invariant-field arguments, not a general intersection theorem for division closures.

There is an actual bounded original witness in the canonical regular representation of
\(G=\mathbb Z^2=\langle h,x\rangle\), with detected element \(u=(x^3+2)^{-1}\), external complex rank exactly three at the repeated label \(x\), and rank at most two at \(h\).
It satisfies both binomial-unit hypotheses and both four-dimensional complementary-plane configurations of C193 v2.
For every choice of an original pair \(i\ne j\) and every \(c\in C_x=B\), the single legal change
\[
 l_i\mapsto l_i+l_jc,\qquad r_j\mapsto r_j-cr_i
\]
still leaves both endpoint triples pairwise complementary.
Thus no immediately successful pairwise shear, and no root of the corresponding graph-matrix equation for an original base pair, is forced by those hypotheses.
Two successive constant shears on the same witness do yield an intersection.
All coefficients, the original complex tensor identity and an exact graph matrix are given below.

The detected element is explicitly in \(D_G\).
The example refutes only the one-step assertion on such original witnesses; it does not refute recovery under \(u\notin D_G\), an eventual sequence of legal changes, or A0003.

## Argument

### The actual coefficient field

Let \(G\) be torsion-free, \(H=\langle h\rangle\) with \(h\ne e\), and \(B=\mathbb C(h)\subset U_G\).
For \(g\notin H\), set
\[
 C_g=B\cap gBg^{-1},\qquad \sigma_g(c)=g^{-1}cg.
\]
The [affiliated subgroup intersection](../claims/Yin_C_A0188_v1.md#regular-fourier-support-of-the-cut) and the [cyclic rational invariant-field calculation](../claims/Yin_C_A0240_v1.md#the-common-rational-matrix-on-neighboring-cyclic-groups) determine this field exactly.
If \(H\cap gHg^{-1}=\{e\}\), then
\[
                              C_g=\mathbb C.
\]
Otherwise there are \(m>0\) and \(n\in\mathbb Z\setminus\{0\}\) such that
\[
 H\cap gHg^{-1}=\langle h^m\rangle
              =\langle gh^ng^{-1}\rangle,
 \qquad h^m=gh^ng^{-1}.
\]
The sign of \(n\) is chosen to obtain the displayed equality.
In this case
\[
 C_g=\mathbb C(h^m),\qquad
 \sigma_g\big(f(h^m)\big)=f(h^n)
               \quad\big(f\in\mathbb C(z)\big).             \tag{1}
\]
Indeed an element of the two rational fields is affiliated over the subgroup intersection.
A rational function in \(h\) affiliated over \(\langle h^m\rangle\) is invariant under every \(m\)-th root rotation on the Fourier circle.
Its rational-function identity therefore lies in the fixed field \(\mathbb C(h^m)\), as in the cited calculation.
Conversely every rational function in the common generator lies in both fields.
This argument uses the canonical subgroup affiliated algebras and does not infer a rational intersection theorem for arbitrary division closures.

For an actual graph matrix \(\mathsf T=(t_{ij})\) from C193 v4, the nontrivial-intersection case of its sufficient equation is consequently
\[
 \big(t_{11}-f(h^m)\big)\big(t_{22}-f(h^n)\big)
                    -t_{12}t_{21}=0,
                 \qquad f\in\mathbb C(z).                  \tag{2}
\]
Neither \(m=n\) nor surjectivity of \(\sigma_g:C_g\to B\) is automatic.
The trivial-intersection case permits constants only.
Formula (2) identifies the true rational functional equation, but supplies no general solution.

### An actual witness with three repeated labels

Use the canonical regular representation of
\[
                G=\mathbb Z^2=\langle h,x\rangle,
                  H=\langle h\rangle,\qquad B=\mathbb C(h).
\]
The commuting variables \(h,x\) are algebraically independent, and \(C_x=B\) with \(\sigma_x\) the identity.
Set
\[
 q=x^3+2,\qquad u=q^{-1},\qquad A=B+xB,
\]
and define three polynomials on each side:
\[
\begin{array}{lll}
 P_1=x^2-h,&P_2=x^2+x-h-1,&P_3=x^2+2x-h-3,\\
 N_1=x^2+2x+h-1,&N_2=-2x^2-3x-2h,&N_3=x^2+x+h.
\end{array}                                                   \tag{3}
\]
Put \(l_i=P_i/q\) and \(r_i=N_i/q\).
Since \(|x^3+2|\ge1\) on the Fourier torus, all these elements and \(u\) are bounded.
Every nonzero element of \(B+xB=B+Bx\) is an affiliated unit.
After clearing a rational denominator in \(h\), its zero equation has at most one value of the independent Haar variable \(x\) outside a null set of \(h\)-values.
This verifies the original binomial-unit assumptions, with the canonical trace and actual group elements.

Write \(\delta v=v\otimes1-1\otimes v\) and
\(\Psi_g(a,b)=ag\otimes b-a\otimes gb\) in the complex algebraic tensor product.
The exact identity is
\[
 \delta u=\sum_{i=1}^{3}\Psi_x(l_i,r_i)
        -\Psi_h(x/q,1/q)+\Psi_h(1/q,x/q).                   \tag{4}
\]
In particular only three complex rank-one terms occur at the external label \(x\), and two terms suffice at \(h\).

Here is a direct verification before balancing.
Expansion of (3) gives
\[
 \sum_i P_i\otimes N_i
       =-x^2\otimes1-x\otimes x-1\otimes x^2+\delta h.      \tag{5}
\]
For example \(\sum_iN_i=-1\), \(P_2-P_1=x-1\), and \(P_3-P_1=2x-3\); these three equalities give (5) term by term, without moving \(h\) between the tensor factors.
Applying \(\Psi_x\), equivalently multiplying the first factor by \(x\) and subtracting right multiplication of the second factor by \(x\), sends the first three terms of (5) to \(-\delta q\).
It sends \(\delta h\) to \(x\delta h-(\delta h)x\), using outer tensor multiplication.
Multiplication by \(q^{-1}\) on both outer sides and the identity
\(\delta(q^{-1})=-q^{-1}(\delta q)q^{-1}\) give (4).

The [finite-rank identification](../claims/Yin_C_A0189_v1.md#endpoint-spaces) now yields an original witness directly, without a new denominator clearing.
With \(\Theta(a,b)\xi=a\tau(b\xi)\), take
\[
 \begin{split}
  &s=t=1,\qquad a=b=u,\\
  &T_x=-\sum_i\Theta(l_i,r_i),\\
  &T_h=\Theta(x/q,1/q)-\Theta(1/q,x/q).
 \end{split}                                                \tag{6}
\]
Equation (4) gives
\[
           [\rho_x,T_x]+[\rho_h,T_h]=P_eu-uP_e.
\]
Both lists \((P_i)\) and \((N_i)\) are linearly independent over \(B\), as checked below, and hence over \(\mathbb C\).
Their common bounded unit denominator preserves that independence.
Thus \(T_x\) has actual complex rank three, rather than merely a displayed decomposition of length three; \(T_h\) has rank at most two.
The element \(u\) is nonconstant in \(x\), so \(u\notin B\), but its displayed inverse puts it in \(D_G\).

### Both sides have the full complementary-plane configuration

The coefficient matrices of \((P_i)\) and \((N_i)\), with rows in increasing powers \(1,x,x^2\), are
\[
 \begin{pmatrix}-h&-h-1&-h-3\\0&1&2\\1&1&1\end{pmatrix},
 \qquad
 \begin{pmatrix}h-1&-2h&h\\2&-3&1\\1&-2&1\end{pmatrix}.
                                                               \tag{7}
\]
Both determinants equal one.
Hence each list is a \(B\)-basis of the polynomials of degree at most two.
Each of the six polynomials is irreducible in \(B[x]\).
Their discriminants, in the order in (3), are
\[
 4h,\quad4h+5,\quad4h+16,
 \qquad 8-4h,\quad9-16h,\quad1-4h.                         \tag{8}
\]
Every displayed rational function has a simple zero and therefore is not a square in \(\mathbb C(h)\).
The quadratic criterion in characteristic zero proves irreducibility.
Within each list no two polynomials are associates: after making them monic their coefficients of \(x\) are distinct.

Let
\[
                       E_i=l_iA,\qquad F_i=Ar_i.
\]
Each plane has dimension two over \(B\).
Each total endpoint space is contained in \(q^{-1}B[x]_{\le3}\), of dimension four.
For distinct \(i,j\), an intersection of \(P_iA\) and \(P_jA\) would give
\[
              P_i(a_0+a_1x)=P_j(b_0+b_1x).
\]
Coprimality forces \(P_i\) to divide the linear polynomial on the right, which is zero; the whole vector is therefore zero.
The same argument applies to the \(N_i\).
Every pair of planes on either side is thus disjoint, and their sum has dimension four.
Consequently both sides realize exactly the necessary four-dimensional, pairwise complementary configuration of [C193 v2](../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration).
This is not only a set of abstract graph matrices or an unlifted balanced tensor.

### No single pairwise shear reaches an intersection

For any distinct \(i,j\), any \(c\in B=C_x\), and the remaining index \(k\), consider the permitted change
\[
                 l_i\longmapsto l_i+l_jc,
          \qquad r_j\longmapsto r_j-cr_i.                  \tag{9}
\]
All three pairs retain label \(x\); any necessary subgroup compensation is the finite \(h\)-boundary correction of C193 v4.
The new first polynomial is \(P_i+cP_j\), which is nonzero and is not a scalar multiple of \(P_k\), by the basis property in (7).
Since \(P_k\) is irreducible of degree two, the polynomials \(P_i+cP_j\) and \(P_k\) are coprime, even if the degree of the former drops.
If
\[
        (P_i+cP_j)(a_0+a_1x)=P_k(b_0+b_1x),
\]
coprimality forces \(P_k\mid(a_0+a_1x)\), so the intersection vector is zero.
The changed plane is also disjoint from \(P_jA\), by reducing the first polynomial modulo \(P_j\).
The other first-plane pair is unchanged.
The same proof for \(N_j-cN_i\), \(N_i\), and \(N_k\) shows that the second planes remain pairwise disjoint as well.
Thus no single change of the form (9), for any original pair, produces the plane intersection used by the sufficient elimination procedure.

In particular the graph-matrix equation of C193 v4 has no solution in \(C_x\), for every choice of two of the original first planes as the complementary base and the third as graph.
For one explicit choice, use \(E_1,E_2\) as the base and \(E_3\) as graph, with \((1,x)\) as the basis of \(A\).
Projection of the ordered generators \((P_3,xP_3)\) gives the coefficient matrices
\[
 X=\frac1{h-1}\begin{pmatrix}3-h&h+1\\1&2-h\end{pmatrix},
 \qquad
 Y=\frac1{h-1}\begin{pmatrix}2h-3&-h\\-1&2h-3\end{pmatrix}.
\]
Their determinants are \((h-5)/(h-1)\) and \((4h-9)/(h-1)\), respectively.
Consequently the actual graph matrix is
\[
 \mathsf T=YX^{-1}
     =\frac1{h-5}
        \begin{pmatrix}
          6-2h&-h-3\\-1&8-2h
        \end{pmatrix}.                                    \tag{10}
\]
Its characteristic discriminant equals
\[
           \frac{4(h+4)}{(h-5)^2},
\]
which is not a square in \(B\).
Thus (10) has no \(B\)-eigenvalue, in agreement with the polynomial argument for all three choices.

### Two legal changes do remove this example

The obstruction just proved is explicitly limited to one shear on the original three pairs.
It does not survive all sequences of legal changes.
Apply the two constant changes
\[
           l_2\longmapsto l_2-l_1,\qquad
           l_3\longmapsto l_3-l_1,
\]
with the compensating updates to \(r_1\).
Their resulting pairs are
\[
 \left(\frac{P_1}{q},-\frac1q\right),\qquad
 \left(\frac{x-1}{q},\frac{N_2}{q}\right),\qquad
 \left(\frac{2x-3}{q},\frac{N_3}{q}\right),                  \tag{11}
\]
since \(N_1+N_2+N_3=-1\).
The changes use constants, so they preserve the original complex external tensor exactly and require no additional \(h\)-boundaries.
The second and third new first planes meet in the nonzero vector
\[
                       \frac{(x-1)(2x-3)}q.
\]
Indeed each other linear factor lies in \(A=B+xB\).
The intersecting-plane argument of C193 v2 therefore recovers the already rational \(u\) on this changed witness.

This example excludes a proof that the original witness, the canonical regular trace, the binomial-unit assumptions, and the two complementary-plane configurations force an immediately successful pairwise shear.
The obstruction already occurs when the conjugation coefficient field is the whole \(B\), so merely identifying or enlarging that field does not repair the one-step assertion.
It does not exclude a sequence that first changes the plane configuration without creating an intersection and succeeds later.
Nor does it show failure under the extra assumption \(u\notin D_G\), since here \(u\in D_G\) explicitly.
The next substantive issue is whether an admissible sequence, with its original finite complex rank budget and permitted \(h\)-corrections, must reach an intersecting configuration, or whether the actual noncommutative group constraints supply a different argument.
No such general sequence or a uniform bound on its length has been proved here.

The displayed identities, ranks, irreducibility and exact scope have been checked in this development context.
They await independent inspection before use as an accepted new fixed result.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:53 |
| status | open |
| reason | The actual rank-three witness, one-step obstruction and two-step recovery await independent whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual conjugation coefficients and a canonical regular-group witness separating single and successive legal changes, with its precise rationality boundary. |
| argument | [Argument](#argument) | Complete tensor construction, bounded original witnesses, exact ranks, both plane configurations, all single shears and the successful two-step change. |

### Decision reviewed-canonical-shear-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:03 |
| status | proved |
| reason | Independent review verifies the actual bounded witness, failure of every single original-pair shear and the successful two-step change. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Actual coefficient fields, exact rank-three canonical witness, both plane configurations and the one-step versus two-step distinction. |
| argument | [Argument](#argument) | Entire tensor, rank, irreducibility, universal single-shear and graph-matrix argument, retaining that the displayed element is rational. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0262_v1.md#actual-coefficients-and-the-canonical-one-step-obstruction) | Complete statement and argument with the exact dependency interfaces and scope limitations. |

## Current assessment

[Selected decision](#decision-reviewed-canonical-shear-obstruction)
