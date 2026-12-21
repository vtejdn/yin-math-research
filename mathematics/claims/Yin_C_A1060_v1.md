---
author: Yin
---
# Recognizing states from affine least squares

For [A0009](../tasks/Yin_T_A0009_v2.md#contract), suppose we can compare the costs of fitting a single marked column by a finite linear system.
The comparison below uses only substitutions and sums of squares in the original algebra.
It determines a state, including in the absence of a trace.
Traciality has a separate geometric meaning.
It says that integrating these costs as new columns are added gives the same answer in either order.

## Statement

### Definition of the comparison

Let \(\mathcal A\) be a unital complex \(*\)-algebra.
For \(p,n\ge 0\), \(B\in M_{p,n}(\mathcal A)\) and \(b\in\mathcal A^p\) a column, put
\[
  |u|^2:=u^*u,\qquad
  F_{B,b}(z):=|b-Bz|^2+|z|^2,\qquad
  D_{B,b}:=\begin{pmatrix}-B&b\\ I_n&0\end{pmatrix}.
\]
Thus the augmented matrix of the form in \((z,1)\) is \(D_{B,b}^*D_{B,b}\).
Write \(\varnothing\) for the matrix with no columns and the required number of rows.

**Definition.**
Consider a finite nonnegative real number \(Q(B,b)\) for every such pair and put \(q(b):=Q(\varnothing,b)\).
Require the following properties.

1. \(q(1)=1\) and
   \[
     Q(B_1\oplus B_2,\tbinom{b_1}{b_2})
       =Q(B_1,b_1)+Q(B_2,b_2).
   \]
2. \(Q(B_1,b_1)\le Q(B_2,b_2)\) whenever substituting \(Tz+c\) in the first form makes the second form minus the first a sum of squares of affine rows.
   Precisely, with \(D_i:=D_{B_i,b_i}\), the test is the existence of \(T\in M_{n_1,n_2}(\mathcal A)\), \(c\in\mathcal A^{n_1}\) and a rectangular \(R\) over \(\mathcal A\) such that
   \[
      D_2^*D_2=(D_1W)^*D_1W+R^*R,\qquad
      W:=\begin{pmatrix}T&c\\0&1\end{pmatrix}.                 \tag{1}
   \]
3. For each \(a\in\mathcal A\) there is a finite \(r_a\ge0\) with \(q(ax)\le r_a^2 q(x)\) for all \(x\in\mathcal A\).

### Representation

These families correspond bijectively to states \(\varphi\) on \(\mathcal A\) whose GNS representation acts by bounded operators.
Here a state is a complex linear functional with \(\varphi(1)=1\) and \(\varphi(x^*x)\ge0\) for every \(x\).
Neither faithfulness nor traciality is assumed.
In the cyclic representation on \(H\) with unit vector \(\Omega\), write \(B\) for its represented operator from \(H^n\) to \(H^p\), and \(b\Omega\) for the column of represented vectors.
Then
\[
  q(b)=\varphi(b^*b),\qquad
  Q(B,b)=\inf_{z\in\mathcal A^n}\{q(b-Bz)+q(z)\}
        =\langle b\Omega,(I_p+BB^*)^{-1}b\Omega\rangle .        \tag{2}
\]
The inner product is linear in its second variable.
The correspondence commutes with pullback by unital \(*\)-homomorphisms.
For the state \((\operatorname{Tr}_m/m)\otimes\varphi\) on \(M_m(\mathcal A)\), \(m\ge1\), the observation is the average of the \(m\) observations obtained by expanding all blocks and taking each column of the expanded mark.

### Integrating the observations

**Definition.**
For \(b,c\in\mathcal A^p\) write \([B,b]\) for adjoining the column \(b\) and put
\[
   J(B,b):=\int_0^1 Q([B,\sqrt t\,b],b)\,dt .
\]
Call the observations integrable if they admit a real potential \(V\) on finite matrices, invariant under all column permutations, with
\[
  V(\varnothing)=0,\qquad V([B,b])-V(B)=J(B,b).
\]
Equivalently it suffices to have the square identity
\[
    J(B,b)+J([B,b],c)=J(B,c)+J([B,c],b)                         \tag{3}
\]
for all \(B,b,c\).

The observations are integrable exactly when \(\varphi\) is tracial.
In fact it suffices to check (3) at \(p=1\), \(B=\varnothing\) with \(b=\sqrt s\,x\), \(c=\sqrt t\,1\) for each \(x\in\mathcal A\) and all small \(s,t>0\).
The unique potential in the tracial case is
\[
    V(B)=(\operatorname{Tr}_p\otimes\varphi)\log(I_p+BB^*)       \tag{4}
\]
with natural logarithm, summed matrix trace and the vector state on the generated \(C^*\)-algebra.
The zero row space contributes zero.

## Argument

### Recovering the state

With no variables, (1) identifies the values of any two columns whose squared lengths agree.
Hence \(f(b^*b):=q(b)\) is well defined on the cone of finite sums of hermitian squares in \(\mathcal A\).
Stacking columns makes \(f\) additive, so \(f(0)=0\).
On each ray \(t\mapsto f(th)\), \(t\ge0\), additivity and nonnegativity give monotonicity and equality with \(t f(h)\) first for rational \(t\), then for every \(t\ge0\).
Every selfadjoint \(h\) is a difference of two members of the cone since \(4h=(h+1)^2-(h-1)^2\).
Consequently \(f\) extends uniquely by differences to a real linear functional on the selfadjoint part.
Indeed, two expressions for the same difference give equal sums after moving their negative terms to the other side.
Complexification gives the desired state \(\varphi\).

For completeness, the form \(\langle x,y\rangle:=\varphi(x^*y)\) is positive semidefinite, and its null space is its radical by Cauchy–Schwarz.
Condition 3 makes the radical a left ideal and bounds each left multiplication on the quotient by \(r_a\).
The identity \(\varphi((ax)^*y)=\varphi(x^*a^*y)\) gives the adjoints.
On the Hilbert space completion the class \(\Omega\) of \(1\) is a cyclic unit vector realizing \(\varphi\).
The map from \(x\Omega\) to the corresponding vector in any other cyclic realization preserves the inner products and extends to an intertwining unitary.
In general the null space is only a left ideal.
The kernel of the representation consists of those \(a\) with \(q(ax)=0\) for every \(x\).

### Two bounds from affine substitutions

Taking the variable in the first system to be a constant \(z\in\mathcal A^n\) and the second system to have no variables gives
\[
    Q(B,b)\le q(b-Bz)+q(z).
\]
For \(d\in\mathcal A^p\), expansion gives the augmented form identity
\[
  F_{B,b}(z)+|b-d|^2+|B^*d|^2
     =|b|^2+|b-Bz-d|^2+|z-B^*d|^2.                             \tag{5}
\]
On the left the last two summands are systems without variables.
Use the constant system \(b\) as the first system of (1) and the left side of (5) as the second.
The last two squares on the right supply \(R\), so
\[
   Q(B,b)\ge q(b)-q(b-d)-q(B^*d).
\]
Both bounds extend in their vector arguments from \((\mathcal A\Omega)^n\) and \((\mathcal A\Omega)^p\) to the full Hilbert spaces by density and boundedness.
Put \(\eta:=b\Omega\), \(d_0:=(I_p+BB^*)^{-1}\eta\) and \(z_0:=B^*d_0\).
The inverse exists since \(I_p+BB^*\ge I_p\).
At these vectors the last two squares in the Hilbert space version of (5) vanish.
The bounds therefore meet at
\[
   \|d_0\|^2+\|B^*d_0\|^2=\langle\eta,d_0\rangle .
\]
Approximating \(z_0\) by columns from \(\mathcal A\Omega\) proves the infimum in (2), even if the minimizing column has no representative in the algebra.

Conversely, given a state with bounded GNS action, define \(Q\) by the infimum in (2) with \(q(b):=\varphi(b^*b)\).
The same Hilbert space identity proves the inverse formula.
Independent variables give the direct sum rule and the operator bounds give condition 3.
Apply \(\varphi\) to (1) evaluated on \((z,1)\) and take the infimum in the second system.
The infimum over all first variables is at most the infimum over the substituted ones, proving comparison.
This proves both directions and uniqueness.

For a unital \(*\)-homomorphism into \(\mathcal A\), the cyclic subspace generated by its image reduces the image since it is closed under the actions of both the image and its adjoints.
The inverse in (2) thus restricts to the inverse for the pulled back state.
For amplification, the direct sum of \(m\) copies of the matrix representation on \(H^m\) realizes the amplified state at the unit vector with components \(m^{-1/2}e_j\otimes\Omega\), \(1\le j\le m\).
Here \(e_j\) are the standard vectors of \(\mathbb C^m\).
Restricting to its cyclic subspace leaves (2) unchanged, and summing the \(m\) quadratic forms gives the asserted average.

### The square identity

Formula (2) makes the integrand continuous and invariant under permutations of the background columns.
A potential gives (3) by subtraction.
Conversely sum \(J\) over successive columns starting from the empty matrix.
An adjacent interchange preserves the two affected summands together by (3), and all later summands by background permutation invariance.
This gives a permutation invariant potential and the increment formula makes it unique.

For \(p=1\) use the two columns in the restricted test and put \(G(u,v):=1+u xx^*+v\) in the representation.
Write \(\varphi\) also for the vector state there.
Rescaling the two integrals in (3) gives
\[
 \int_0^s \varphi\big(x^*(G(u,0)^{-1}-G(u,t)^{-1})x\big)\,du
   =\int_0^t \varphi\big(G(0,v)^{-1}-G(s,v)^{-1}\big)\,dv .
\]
Divide by \(st\) and let \(s,t\downarrow0\).
In operator norm, uniformly for \(0\le u\le s\) and \(0\le v\le t\), the inverse difference identity gives
\[
   \frac{G(u,0)^{-1}-G(u,t)^{-1}}{t}
       =G(u,0)^{-1}G(u,t)^{-1}\rightarrow 1,\qquad
   \frac{G(0,v)^{-1}-G(s,v)^{-1}}{s}
       =G(0,v)^{-1}xx^*G(s,v)^{-1}\rightarrow xx^* .
\]
Thus \(\varphi(x^*x)=\varphi(xx^*)\).
Polarization of the two Hermitian forms \(\varphi(x^*y)\) and \(\varphi(yx^*)\) now gives traciality.

Conversely a trace on the algebra induces a trace on its represented image and hence, by norm continuity of the vector state, on the generated \(C^*\)-algebra.
Put \(G_t:=I_p+BB^*+tbb^*\) and \(\mathrm t_p:=\operatorname{Tr}_p\otimes\varphi\).
The positive logarithm derivative of [C832](Yin_C_A0832_v1.md#relative-logarithms) applies here by the same norm series argument.
Indeed, choose \(L>\sup_{0\le t\le1}\|G_t\|\) with \(L>1\).
In \(\log G_t=(\log L)I_p-\sum_{j\ge1}(I_p-G_t/L)^j/j\) the powers have base norm at most \(1-1/L\).
The derivative series converges uniformly, and cyclicity combines its \(j\) terms at each order.
Summing the geometric series gives
\[
   \frac{d}{dt}\mathrm t_p\log G_t
     =\mathrm t_p(G_t^{-1}bb^*)
     =\varphi(b^*G_t^{-1}b)
     =Q([B,\sqrt t\,b],b).
\]
Here the middle identity follows by summing the entries and using the trace on the coefficient algebra.
Integration proves (4), which depends only on \(BB^*\).

### A two-dimensional obstruction

Take \(\mathcal A=M_2(\mathbb C)\), \(\varphi(a):=\langle e_1,ae_1\rangle\) and \(x:=e_{12}\).
The column \(x\) has zero cost in every background since \(xe_1=0\).
Adjoining it first changes the cost of the column \(1\) because \(xx^*=e_{11}\).
Specifically,
\[
   J(\varnothing,x)+J([x],1)=\int_0^1\frac{dt}{2+t}=\log(3/2),
   \qquad
   J(\varnothing,1)+J([1],x)=\log 2 .
\]
The two orders already differ in one row.

## Sources and scope

On 21 December 2026 UTC a delegated researcher for Yin developed this project deduction for the comparison in [S100](../strategies/Yin_S_A0100.md#route).
[C844](Yin_C_A0844_v1.md#which-germs-occur) reconstructs a tracial state from prescribed coefficients and bounds.
Here comparison supplies the state on the given algebra and the affine upper bound together with (5) determines the observations.
For the GNS construction I checked [AP18, §2.6.1, pp. 45–46](../literature/pdf/AP18.pdf#page=51) in the [undated author draft](../audits/literature/AP18/readme.md#yin-edition).
That passage treats positive functionals on unital \(C^*\)-algebras, including the quotient, the norm estimate and the cyclic vector.
The argument above supplies the estimate on an abstract algebra by condition 3.
For the represented positive operators I use the continuous functional calculus recalled in [AP18, §2.2, p. 31](../literature/pdf/AP18.pdf#page=37).
I checked the statement for bounded selfadjoints and accept it here without a separate review of its foundations.

## Current assessment

[Selected decision](#decision-reviewed-affine-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:08 |
| status | open |
| reason | The affine comparison, representation and integrability argument await review on abstract algebras with possibly nonfaithful states. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition of bounded GNS states, naturality, amplification and the trace criterion for integrability. |
| argument | [Argument](#argument) | Extension from sums of squares, upper and lower bounds by substitution, and the two orders of integration. |
| support | [GNS construction](#sources-and-scope) | The checked source construction and its bounded algebraic variant. |
| dependency | [Continuous functional calculus](#sources-and-scope) | Inverses and logarithms of bounded positive operators with spectrum bounded away from zero. |
| support | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Norm series method for differentiating a trace logarithm, applied here directly in the represented norm closure. |

### Decision reviewed-affine-cost

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:24 |
| status | proved |
| reason | The two affine substitutions force the common least squares value. Its column integrals agree in both orders precisely when the state is tracial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition of bounded GNS states, naturality, amplification and the trace criterion for integrability. |
| argument | [Argument](#argument) | Extension from sums of squares, upper and lower bounds by substitution, and the two orders of integration. |
| support | [GNS construction](#sources-and-scope) | The checked source construction and its bounded algebraic variant. |
| dependency | [Continuous functional calculus](#sources-and-scope) | Inverses and logarithms of bounded positive operators with spectrum bounded away from zero. |
| support | [C832](Yin_C_A0832_v1.md#relative-logarithms) | Norm series method for differentiating a trace logarithm, applied here directly in the represented norm closure. |
| review | [R1019](../audits/reviews/Yin_R_A1019_v1.md#finding) | Both directions, cyclic realizations, the integral, matrix amplification, the example and the sources. |
