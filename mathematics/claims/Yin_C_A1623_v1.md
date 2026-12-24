---
author: Yin
---
# Unimodular augmentation and inverse convergence on expanding sets of representations

We can impose the exact commuting determinant of [C1222](Yin_C_A1222_v1.md#statement) on the superlinear losses with weighted inverses in [C1620](Yin_C_A1620_v1.md#statement) if we allow a finite range of weights growing as a power of the matrix size.
Thus even with unimodular augmentation, the matrices can be invertible in every unitary representation and eventually invertible in any fixed Banach algebra representation.
The size and inverse norm estimates still hold, as does approximation of arbitrary logarithmic profiles.

I developed this construction for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I use the [perfect virtually abelian group of C1622](Yin_C_A1622_v1.md#statement) to keep the arithmetic calculation exactly on the kernel of one matrix.
Off that kernel a large integral term protects the small output, while a high power in the pivot block makes the error in elimination small enough at the origin.

## Statement

Take the two choices of a fixed torsion-free group \(J\) and any fixed generating list \(s_1,\ldots,s_b\) as in [C1620](Yin_C_A1620_v1.md#statement).
In particular \(J\) may be the two-generator finitely presented \(V_*\).
Use the same summed trace, logarithm \(\mathcal P\), regular operator norm \(\|\cdot\|\) and exponential coefficient norms \(\|\cdot\|_\rho\).
Use pencils of size \(M\) with at most three terms in each row and column,
\[
        B=A+\sum_j s_j P_j,\qquad
        A\in\{0,1,-1\}^{M\times M},\qquad
        \det\left(A+\sum_j X_j P_j\right)=\pm\prod_j X_j^{l_j},       \tag{1}
\]
where the \(P_j\) are disjoint diagonal zero-one projections and the \(X_j\) commute, with \(l_j\ge0\) integral.

For every \(0<\theta<1\), put
\[
             \alpha=7\cdot10^{-7},\qquad
             \beta=\min\{\theta,(1-\theta)/203.45\}.
\]
For every sufficiently large integer \(M\) there is such a pencil with an inverse absolutely summable at weight \(\rho=M^{\beta/200}\), satisfying
\[
 \begin{split}
   \mathrm t \mathbf1_{(0,\exp(-cM^\theta)]}(|B|)
           &\ge c M^{1-\theta+\alpha\beta},\\
   -\infty<\mathcal P(B)&\le -c M^{1+\alpha\beta},\\
   c M^\theta\le \log\|B^{-1}\|_\rho &\le C_\rho M^\theta
                     \qquad\text{for each fixed }\rho\ge0
                     \text{ and all sufficiently large } M.          \tag{2}
 \end{split}
\]
Constants may depend on the list and \(\theta\), with \(c>0\).
The inverse works simultaneously for every homomorphism of \(J\) to invertibles in any unital real or complex Banach algebra sending the listed generators and their inverses to elements of norm at most \(\exp(M^{\beta/200})\).
This follows by absolute convergence, since the inverse has real coefficients.

With the same pencils one can also achieve [C1620 (3)](Yin_C_A1620_v1.md#prescribed-lists-and-cubic-covers) for every nonnegative decreasing integrable function, including the asserted step function rate, regular inverse limit and every fixed weighted inverse bound for bounded functions as \(L\) tends to infinity.
In the list assertion the inverse is absolutely summable up to weight \(L^{1/250}\).
These examples leave open the lower bound at fixed size and coefficient sum.
They do not give absolute summability for all exponential weights at a single size with (1).

## Argument

### Data before the sparse equations

Use [C1620 (6)–(8)](Yin_C_A1620_v1.md#arithmetic-input-repetitions-and-circuit-depth), with parameter \(P\), depth \(\ell=\log Q\asymp P\), exponent \(\epsilon=10^{-9}\) and \(P\le n=O(P^{203.441})\).
Take the integral block over its countably marked group \(G\),
\[
             T=\begin{pmatrix}B_0&V\\ U&Z\end{pmatrix},\qquad
          H=Z-U B_0^{-1}V
            =\bigoplus_{i=1}^n D_0\big((1-\delta_i)S_0+16\delta_i I_2\big).
                                                                    \tag{3}
\]
Here \(S_0\) is the fixed Promislow matrix of C1620 with kernel trace one and \(1\le D_0=P^{O(1)}\).
We have
\[
           e^{-\ell}\le\delta_i\le\exp(-\ell+O(P^{1-\epsilon})).
\]
The positive integral diagonal \(B_0\) has size \(k=O(nP^{0.1})\) and logarithm \(O(nP^{1-\epsilon})\).
The size bound follows from [the matrix size in C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) with four sets of pivots.
The signed circuit has size \(O(nP^{1-\alpha})\) and depth \(P^{0.9+o(1)}\), allowing the word and copy costs of C1620.

Take the direct product of \(G\) with the fixed \(K'\) of [C1622](Yin_C_A1622_v1.md#a-nullity-of-one).
It is torsion-free, recursively presentable with a decidable word problem, by the two factors.
Apply the [countable coding and embeddings of C1620](Yin_C_A1620_v1.md#fixed-generators-serial-connection-and-inverse-estimates) to this product, including the fixed generators of \(K'\) first.
All original circuit labels up to \(P\) still have balanced words of length \(O(\log P)\) in the chosen list for \(J\), and the fixed generators have bounded lengths.
Regular laws are preserved by the right coset decomposition.
Use the word length of \(J\) on \(G\) and its exponential weights, taking the maximum over rows of the weighted coefficient sums for matrices.
For \(0\le \rho\le P^{1/100}\), each of the four blocks of \(T\) then has weighted row norm at most
\[
                            \exp(P^{0.92}).                          \tag{4}
\]
Indeed each path through the signed circuit has length \(P^{0.9+o(1)}\) including the words, and fan-in at most two gives at most \(2^h\) terms per output at depth \(h\).
We may increase the threshold on \(P\) depending on the list.

### Perturbing the two diagonal blocks at different orders

Let \(S\) be the matrix on \(K\) of C1622 and fix \(b_0>\max(2,\|S\|)\).
For \(|t|\le b_0\) real, set
\[
 \begin{split}
       a&=\lceil P^{0.02}\rceil,\qquad
       R=2^{\lceil P^{0.96}\rceil},\qquad q=(1-t)^2,\\
       d&=t^2(1+R q),\qquad
       B_t=qB_0+t^{2a}I,\qquad
       T(t)=\begin{pmatrix} B_t&q V\\ q U&qZ+d I\end{pmatrix}.
 \end{split}
\]
Thus \(T(0)=T\) and \(T(1)=I\).
One has \(B_t\ge c a^{-2}I\), by using \(q\) when \(|1-t|\ge1/(2a)\) and \(t^{2a}\) otherwise.
Its Schur complement equals
\[
               Y_t=Y_t^0+E_t,\qquad
               Y_t^0=qH+d I,\qquad
               E_t=q t^{2a} U B_0^{-1}B_t^{-1}V .                   \tag{5}
\]
This follows from \(B_0^{-1}-qB_t^{-1}=t^{2a}B_0^{-1}B_t^{-1}\).

We bound \((Y_t^0)^{-1}E_t\) by \(1/2\) in weighted row norm simultaneously for \(0\le\rho\le P^{1/100}\).
A diagonal block of \(Y_t^0\) is
\[
              x S_0+y I,\qquad
              x=qD_0(1-\delta_i),\qquad y=16qD_0\delta_i+d.
\]
For \(x\ge0\), \(y>0\), the inverse has weighted row norm at most
\[
             \exp(C(1+\rho)\log(2+\rho))\,y^{-1}(1+x/y)^{C(1+\rho)}.
                                                                    \tag{6}
\]
Indeed divide by \(h=y+c_0x\) with \(c_0>\max(1,\|S_0\|)\).
The series of powers of \(I-(x S_0+y I)/h\) divided by \(h\) gives the inverse.
As in [C1620 (5)](Yin_C_A1620_v1.md#a-fixed-kernel-and-the-inverse-on-its-group), the \(j\)-th power has regular norm at most \(e^{-jy/h}\), with \(O((2+j)^3)\) coefficients per entry at lengths at most \(C\log(2+j)\).
Its weighted row norm is at most \(C(2+j)^{3/2+C\rho}e^{-jy/h}\) by Cauchy–Schwarz.
With \(s=3/2+C\rho\), the maximum of \((2+j)^s e^{-jy/(2h)}\) is bounded by \((C(1+s)h/y)^s\).
Summing the remaining geometric series costs \(O(h/y)\), proving (6) after division by \(h\).

For \(t\ne0\) we have \(q/y\le1/(Rt^2)\) and \(x/y\le D_0/(Rt^2)\).
Hence (4) and (6) bound the product norm in question by
\[
           \frac{\exp(3P^{0.92})}{R}\,
            |t|^{2a-2}(1+|t|^{-2})^{C(1+\rho)} .
\]
Here \(D_0\le R\) and the exponential absorbs the polynomial inverse bound for \(B_t\).
For \(0<|t|\le1\) the last two factors together are bounded by \(2^{C(1+\rho)}\) since \(a-1>C(1+\rho)\) for large \(P\).
For \(1\le |t|\le b_0\) their product is at most \(\exp(O(a))\).
The claimed bound follows since \(\log R\asymp P^{0.96}\) and \(E_0=0\).

Thus \(Y_t\) and \(T(t)\) are invertible in all these weighted algebras.
For every fixed \(\rho\) their inverse row norms are at most \(\exp(O_\rho(P))\), since \(y\ge c e^{-\ell}\) by \(q+t^2\ge1/2\), and (4)–(6) and block elimination apply.
In regular norm the product bound \(1/2\) for the error also holds for large \(P\).
Indeed the displayed weighted estimate at zero weight decreases faster than any power of \(P\), and summing the polynomial number of rows bounds operator norm.
Consequently
\[
           \|Y_t^{-1}\|\le C e^\ell,\qquad
           \|Y_t^{-1}\|\le 2/t^2\quad(t\ne0),\qquad
           \|T(t)^{-1}\|\le\exp(\ell+O(P^{0.92})).
                                                                    \tag{7}
\]
The second bound uses \(Y_t^0\ge t^2 I\).
The last uses (4) at zero weight and the dimensions of the blocks.

### Substituting the matrix and connecting copies

Substitute \(S\) for \(t\).
Apply [C1622 (3)](Yin_C_A1622_v1.md#weighted-substitution) with coefficient algebra the weighted matrices over \(G\) used in (4), at weight \(\rho\le P^{1/100}\).
Use weight \(C'\rho\) on \(K\) for a fixed \(C'\) dominating the lengths in \(J\) of the generators of \(K'\).
The resulting norm controls the weighted row norm after embedding, by the word triangle inequality.
Thus \(T(S)\) has an inverse at every indicated weight.
For each fixed weight its row norm is at most \(\exp(O_\rho(P))\).
Indeed at any fixed derivative order the polynomial \(T(t)\) has derivatives bounded by \(\exp(O_\rho(P^{0.96}))\) on this fixed interval by (4) and its explicit formula.
Differentiating \(T(t)^{-1}T(t)=I\) inductively gives the asserted exponential bound for all the finitely many derivatives needed.
By the spectral theorem the regular inverse bound in (7) persists under substitution.

Form the serial system of \(r\ge1\) copies of \(T(S)\), replacing the output on \((y_i,x_{i-1})\) by
\[
              T(S)\binom{y_i}{x_{i-1}}-\binom{0}{q(S)x_i},
                         \qquad 1\le i\le r,\qquad x_r=0 .
\]
Here \(q(S)\) acts on each outer coordinate.
This system is block triangular and has identity augmentation in its natural ordering.
Solving backwards uses the inverse of \(T(S)\) once per stage, with \(q(S)\) of bounded weighted norm at each fixed weight.
The inverse has weighted row norm at most \(\exp(O_\rho(rP))\) for fixed \(\rho\) and regular norm at most \(\exp(r\ell+O(rP^{0.92}))\).
For the latter bound the sums over \(r\) stages cost at most an extra polynomial in \(r\) by estimating each output block with the full output norm and summing the recovered input norms.

At \(t=0\) the entire serial system agrees with that of C1620, with multiplicity one in the trace by C1622 (2).
It therefore gives
\[
           -rn\ell+O(rnP^{1-\epsilon})
\]
as the contribution to the logarithm and a graph of dimension \(n\) with norm ratio at most \(\exp(-r\ell+O(rP^{1-\epsilon}))\).
For \(t>0\), the logarithm per stage is bounded below by
\[
                -O(k\log(2a))-O(n(1+\log^-t))
\]
by the lower bound on \(B_t\) and (7) for \(Y_t\).
Here and for the serial calculation we use [multiplicativity and unit shears](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) to sum the logarithms.
The integral of this lower estimate over the positive spectrum of \(S\) is at least \(-O(nP^{1-\epsilon})\) by (2) of C1622 and the bound on \(k\).
The inverse bounds at each fixed \(P,r\) justify the spectral integral with no truncation.

### The cost at the sparse stage

Use one signed circuit per stage and the [sparse word equations of C1620](Yin_C_A1620_v1.md#fixed-generators-serial-connection-and-inverse-estimates).
Multiplication by \(S\) has bounded cost and depth per coordinate since \(S\) is fixed.
There are a fixed number of copies of the old circuit for the tensor coordinates.
The additional costs of \(S^{2a}\) and \(R\) are respectively \(O(ka)\) and \(O(nP^{0.96})\) per stage by repeated application and binary doublings.
All other operations use \(O(k+n)\) more gates before copying.
The number of wires is linear in the gates and coordinates.
These costs fit in \(O(nP^{1-\alpha})\), also after allowing logarithmic factors on the added operations for writing words.
The depth including words and binary copying is at most \(P^{0.96+o(1)}\).
All stages are computed in parallel on their original variables, so the depth bound is independent of \(r\).

The auxiliary pivots for the sparse equations are signed group elements.
They contribute zero regular logarithm, preserve the small graph by lifting its inputs and have triangular inverse of weighted row norm at most \(\exp(O_\rho(P^{0.97}))\) at each fixed weight.
This follows as in C1620 by summing powers up to the depth after normalizing the pivots.
The same regular norm estimate holds at zero weight by polynomial size within one stage and a direct sum over stages.
The couplings to original variables have bounded norms for each fixed weight by the row and column bounds.
Thus the inverse estimates for the serial system persist with an added \(O_\rho(P^{0.97})\) in the upper logarithms, by block substitution.
For the growing weights the auxiliary factors and their inverses have finite support.
Word balance and the identity at augmentation leave only the signed monomial from the auxiliary pivots, with nonnegative exponents as in C1620.
This proves (1).

Denote this pencil by \(B_{P,r}\) and its size by \(m_{P,r}\).
On the positive part of the spectrum of \(S\), the cost of \(B_t\) in the upper logarithm is at most
\[
            \log\det B_0 + O(k(1+a))
\]
since \(B_0\ge I\) and \(t\) is bounded.
The Schur block has regular norm at most \(\exp(O(P^{0.96}))\) by (4)–(5) and the formulas for \(d,B_t\).
These estimates bound the integrated upper logarithm by \(O(rnP^{1-\epsilon})\).

Combining both parts of the spectrum now gives
\[
  \begin{split}
       m_{P,r}&=O(rnP^{1-\alpha}),\\
       \mathcal P(B_{P,r})&=-rn\ell+O(rnP^{1-\epsilon}),\\
       \mathrm t\mathbf1_{(0,\exp(-r\ell+C rP^{1-\epsilon})]}(|B_{P,r}|)
                             &\ge n,\\
       \log\|B_{P,r}^{-1}\|&=r\ell+O(rP^{1-\epsilon}),\qquad
       \log\|B_{P,r}^{-1}\|_\rho\le O_\rho(rP)
                    \quad\text{for each fixed }\rho .
  \end{split}                                                       \tag{8}
\]
The graph estimate gives the count by intersection with the larger spectral subspace, and hence the lower bound on the regular inverse.
Summing row norms costs only \(O(\log(2rP))\) in the logarithm.

### Choosing the parameters

These are precisely [the estimates (9)–(11) used in C1620](Yin_C_A1620_v1.md#choosing-the-size) with the added condition that at every weight at most \(P^{1/100}\) the inverse exists for large \(P\).
For (2) take the largest permitted \(P\le M^\beta\), so \(P\asymp M^\beta\), and \(r=\lceil M^\theta/P\rceil\).
Then \(m_{P,r}=O(M^\theta P^{203.441-\alpha})=o(M)\).
Repeating the pencil as many times as fit and padding with an identity gives a count of at least \(c M n/m_{P,r}\ge c' M^{1-\theta+\alpha\beta}\) at the indicated depth and loss at least \(c M P^\alpha\).
Here \(M^{\beta/200}\le P^{1/100}\) for large \(M\), and summing the inverse norms costs \(O(\log M)\) in logarithms.

For the lists use [the successive means and the repetition counts of C1620](Yin_C_A1620_v1.md#choosing-all-depths-and-passing-to-graphs) with \(P\asymp\sqrt L\).
All blocks use the same \(P\), so \(P^{1/100}\ge L^{1/250}\) eventually.
The proof there uses the count in (8) for the lower step approximation, the logarithm and size in (8) for the integral, and the two inverse estimates in (8) for the largest repetition.
Thus it gives all the asserted limits and errors here as well.

## Current assessment

[Selected decision](#decision-reviewed-unimodular-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:36 |
| status | open |
| reason | The change in the Schur complement, estimates uniform on the expanding range and preservation of the size and inverse exponents await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse pencils with a signed commuting monomial, explicit superlinear losses, inverses on growing exponential weights, norm bounds and arbitrary limiting lists. |
| argument | [Argument](#argument) | Change the diagonal blocks at different orders, estimate the error in the weighted algebra, substitute a rank-deficient matrix with identity augmentation and bound the sparse cost and both spectral contributions. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Arithmetic blocks and dimensions, short words, weighted inverses, sparse realization, serial calculation, parameter choices and proof of profile convergence. |
| dependency | [C1622](Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) | Additional group, unit augmentation, kernel trace, logarithmic integrability and weighted substitution. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Size of the pivot blocks before the sparse equations. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and unit shears. |
| support | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Comparison with the commuting monomial and the prescribed profile result. |

### Decision reviewed-unimodular-weights

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:40 |
| status | proved |
| reason | I accept the proof after verifying the two orders of perturbation, weighted inverse estimates, trace on the zero atom, integrated error off that atom and size estimates against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sparse pencils with a signed commuting monomial, explicit superlinear losses, inverses on growing exponential weights, norm bounds and arbitrary limiting lists. |
| argument | [Argument](#argument) | Change the diagonal blocks at different orders, estimate the error in the weighted algebra, substitute a rank-deficient matrix with identity augmentation and bound the sparse cost and both spectral contributions. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Arithmetic blocks and dimensions, short words, weighted inverses, sparse realization, serial calculation, parameter choices and proof of profile convergence. |
| dependency | [C1622](Yin_C_A1622_v1.md#decision-reviewed-weighted-substitution) | Additional group, unit augmentation, kernel trace, logarithmic integrability and weighted substitution. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Size of the pivot blocks before the sparse equations. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic multiplicativity and unit shears. |
| support | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Comparison with the commuting monomial and the prescribed profile result. |
| review | [R1583](../audits/reviews/Yin_R_A1583_v1.md#finding) | Independent inspection of both group choices, the weighted Schur calculation and substitution, circuit realization, exponents, Banach algebra evaluations and profile limits. |
