---
author: Yin
---
# Sparse determinant tests with uniform leakage through every coset window

Can a large negative logarithmic determinant always be detected by cutting some of the small spectral subspace to finitely many cosets of subgroups satisfying the determinant inequality?
Even if the subgroups and cuts can vary from one part of the subspace to another, the answer for growing sizes is negative on a fixed torsion-free group.
One can prescribe the rescaled negative logarithms there and still have a fixed positive lower bound on leakage at every sufficiently small scale.
In fact both determinant questions for torsion-free groups reduce to matrices with such a lower bound.

The construction adds equations for sums and differences of a variable and its translates.
A cut separating a variable from its translate leaves a large residual in at least one of the two equations, even when the cut can choose independently where to retain each new variable.
Including all the labels of the original sparse matrix in these equations gives a linear bound in the enlarged size for the integral in [C1381, (2)](Yin_C_A1381_v1.md#a-uniform-bound-with-different-windows-for-different-weights).

A delegated researcher for Yin developed this project deduction on 23 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
The main researcher asked whether the exponential dependence on the number of row patterns could be reduced and what the examples with large losses imply for that estimate.

## Statement

### Comparing arbitrary windows with the uncut spectrum

Use left convolution over a countable discrete group \(G\), the group trace summed on matrix diagonals and the [omitted-zero logarithmic determinant](../tasks/Yin_T_A0006_v2.md#contract) \(\mathcal P_G\).
Write \(D(H)\) for nonnegativity of \(\mathcal P_H\) on all square integral group-ring matrices over \(H\).
For a finite rectangular integral matrix \(B\) with \(K\ge1\) columns, let \(M\ge2\) bound the absolute coefficient sums in each row and column, and let \(m\ge1\) bound the number of terms in each row.
Put
\[
  \pi=\mathbf1_{(0,\infty)}(|B|),\qquad
  E_y=\mathbf1_{(0,y]}(|B|),\qquad b_B(y)=\mathrm t_G(E_y).
\]

Use the [windows and lists of C1381](Yin_C_A1381_v1.md#a-uniform-bound-with-different-windows-for-different-weights).
A window \(F\) chooses \(H\le G\) satisfying \(D(H)\) and finite sets \(F_i\subseteq G/H\) of left cosets for the different input coordinates.
Write \(J_F\) for the corresponding inclusion, \(B_F=BJ_F\) in coset coordinates, and \(Q_F(h)=J_F^*hJ_F\).
For a positive \(h\) in \(M_K(\mathcal N(G))\) use \(p(h)=\mathrm t_G(h)\) and for a finite list \(\mathcal W\) with weights \(\lambda_F\ge0\) put
\[
 \begin{split}
 a_i&=\sum_F\lambda_F|F_i|,\qquad
 p_{\mathcal W}(h)=\sum_F\lambda_F\mathrm t_H(Q_F(h)),\\
 x_{\mathcal W}(h)&=
     \frac{\sum_F\lambda_F\mathrm t_H(Q_F(h)B_F^*B_F)}{M^2p_{\mathcal W}(h)}
                  \qquad(p_{\mathcal W}(h)>0).
 \end{split}
\]
For \(0<\rho\le1\) let \(N_\rho(x)\) be the supremum of \(\sum_j p(h_j)\) over finite families of nonzero positive weights with \(\sum_j h_j\le\pi\), allowing the empty family.
Each \(h_j\) must have its own list with all \(a_i\le1\), \(p_{\mathcal W}(h_j)\ge\rho p(h_j)\) and \(x_{\mathcal W}(h_j)\le x\).
For **every** \(B\) as above,
\[
       N_\rho(x)\le\frac4\rho\, b_B\!\left(2M\sqrt{mx/\rho}\right)
                        \qquad (0<x\le1).                             \tag{1}
\]
Thus when \(D(G)\) holds, the integral of \(N_\rho(x)\,dx/x\) on \((0,1]\) is at most \(K\log(4m/\rho)+(8K/\rho)\log M\).

### Adding sparse equations

Fix any list \(S=(s_1,\ldots,s_d)\) in \(G\), \(d\ge1\), and set
\[
 \kappa(G,S)=
  \inf_{\substack{H\le G,\ D(H)\\ \varnothing\ne T\subseteq G/H,\ |T|<\infty}}
       \frac1{|T|}\sum_{j=1}^d |s_jT\setminus T| .                   \tag{2}
\]
Then \(\kappa(G,S)=0\) exactly when \(D(\langle S\rangle)\) holds.
The finite presentation of [the group \(P_0\) in C1359 v2](Yin_C_A1359_v2.md#one-presentation-and-its-quotients) gives a computable rational lower bound \(\kappa_*>0\) in (2) whenever \(S\) is the image of its six generators under a nontrivial homomorphism to \(G\).

Let \(A\) be any \(n\)-square matrix over \(\mathbb ZG\), \(n\ge1\), with at most three signed group elements in each row and column, counting multiplicity.
There is an explicit square integral matrix \(B\) of size \(K=(4+6d)n\) with the same sparsity bound.
It has the same kernel dimension as \(A\), preserves bounded invertibility in both directions and satisfies
\[
   b_B(y)\ge b_A(y)\quad(y>0),\qquad
   \mathcal P_G(B)=\mathcal P_G(A)\quad\text{for injective } A.        \tag{3}
\]
With \(M=3\), \(q=3+4d\) and \(\gamma=\kappa(G,S)/(450q^3)\), we have
\[
     x_{\mathcal W}(h)\ge\gamma,\qquad
     d_{\mathcal W,y}(h)\ge\gamma-(y/3)^2\quad(0<h\le E_y,\ 0<y\le3). \tag{4}
\]
Here \(0<h\) means nonzero and positive.
The first bound holds for every positive \(h\), even without \(h\le\pi\).
Both bounds require only \(p_{\mathcal W}(h)>0\) on the list.
The [relative leakage \(d_{\mathcal W,y}(h)\) of C1381](Yin_C_A1381_v1.md#leakage-at-all-depths) uses the same denominator \(p_{\mathcal W}(h)\) and numerator \(\sum_F\lambda_F\mathrm t_H(Q_F(h)(I-Q_F(E_y)))\).
For the positive Gram matrix \(B^*B\) with \(M=9\), (4) holds with \(\gamma^2\) and \(y/9\) in place of \(\gamma\) and \(y/3\), using its own spectral projections and \(0<y\le9\).

If every label of \(A\) belongs to \(\{e\}\cup S\cup S^{-1}\), then uniformly in \(d,G,S,A\) the matrix \(B\) satisfies
\[
 \sum_j p(h_j)\log\frac1{x_{\mathcal W_j}(h_j)}
       \ \le\ \int_0^1 N_\rho(x)\,\frac{dx}{x}
       \ \le\ \frac{40K}{\rho}.                                     \tag{5}
\]
The sum allows countable families with \(\sum_j h_j\le\pi\) and the coverage conditions defining \(N_\rho\).
For fixed \(\rho\) linear growth in \(K\) is necessary.
When \(\gamma>0\), even with arbitrary labels in \(A\), the integral is at most \(K\log(1/\gamma)\).

### Consequences for torsion-free groups and divergence

* Consider individual finiteness and existence of finite bounds at bounded size and coefficient sum in [A0006](../tasks/Yin_T_A0006_v2.md#contract), for all groups or just torsion-free groups.
  It suffices to test the constructed \(B\) on nontrivial quotients of \(P_0\) in the respective class, with \(S\) the six marked generators.
  The labels of \(A\) are unrestricted.
  Thus all tests have a common positive lower bound in (4) for \(x_{\mathcal W}\), and use at most three signed terms per row and column.
  An original integral matrix of size \(k\) and total absolute coefficient sum \(r\) needs size at most \(40(5k+3r)\).
  The corresponding positive Gram matrices suffice as well.
  For the uniform question on torsion-free groups one can restrict further to the single finitely presented group \(P_{\rm fp}\) of C1359 v2.
* The [pencil restrictions and full approximation in C1222, (2)–(3)](Yin_C_A1222_v1.md#a-list-measured-in-units-of-trace) hold with \(x_{\mathcal W}(h)\ge c>0\) simultaneously for every list and every positive \(h\) of positive list mass.
  For either fixed torsion-free group there, \(c\) can be fixed from the group and its chosen generating list, independently of the profile, size and depth.
  The same step function error rate holds.
* There is a single injective positive integral Gram matrix on the finitely presented group of [C1114](Yin_C_A1114_v1.md#statement) with
  \[
               b_{B^*B}(e^{-t})\ge a t^{-1+10^{-10}}
                          \qquad(t\ \text{sufficiently large})
  \]
  for some \(a>0\), and with the uniform positive lower bound on \(x_{\mathcal W}(h)\) just described.
  Under failure of complex strong Atiyah for torsion-free groups, the same holds on a finitely generated torsion-free group.

In particular the large losses in C1222 can coexist with a linear bound in (5), even with no mass at all below a fixed threshold for \(x_{\mathcal W}\).
This does not settle a polynomial estimate for arbitrary unmodified matrices in C1381 or either determinant question on torsion-free groups.

## Argument

### Recovering an uncut spectral component

Write \(v_i\) for the \(i\)-th row of \(h^{1/2}\) in the Hilbert space of square-integrable rows with squared norm \(\|v\|_2^2=\tau_G(vv^*)\).
For a window put \(U_i(c)=\mathbf1_{F_i}(c)v_i\), \(c\in G/H\), and use the square-sum norm over cosets.
A group element acts on these functions by \(gU(c)=g\,U(g^{-1}c)\).
If \(B_{ai}=\sum_g b_{aig}g\), then
\[
 \mathrm t_H(Q_F(h))=\sum_i\|U_i\|_2^2,\qquad
 \mathrm t_H(Q_F(h)B_F^*B_F)
               =\sum_a\left\|\sum_{i,g} b_{aig}gU_i\right\|_2^2 .     \tag{6}
\]
Indeed at an output coset the retained terms are exactly those with \(g^{-1}c\in F_i\).
Right translation gives the same diagonal inner product as at the identity for this restricted row, as in [C1381, (12)](Yin_C_A1381_v1.md#finitely-many-row-patterns-for-all-choices).

For a list in the definition of \(N_\rho(x)\) set \(D_{\mathcal W}=\operatorname{diag}(a_i)\) and \(p'=p_{\mathcal W}(h)\).
Summing the row vectors in (6) over the output cosets and then with weights \(\lambda_F\) gives the corresponding row of \(BD_{\mathcal W} h^{1/2}\).
In each row the total weighted count of incident output cosets is at most \(m\), since a term in column \(i\) contributes \(a_i\le1\).
Cauchy–Schwarz therefore gives
\[
      \|BD_{\mathcal W} h^{1/2}\|_2^2\le m M^2 p' x,\qquad
      \|D_{\mathcal W} h^{1/2}\|_2^2\le\mathrm t_G(hD_{\mathcal W})=p'.
\]
Here the matrix norm with subscript two uses the summed trace.
Put \(y=2M\sqrt{mx/\rho}\).
Since \(\pi h^{1/2}=h^{1/2}\), split the inner product of \(h^{1/2}\) and \(D_{\mathcal W} h^{1/2}\) at \(E_y\) and \(\pi-E_y\).
This gives
\[
 p'\le \sqrt{\mathrm t_G(E_yh)p'}+
          \sqrt{p(h)}\,\frac{\|BD_{\mathcal W} h^{1/2}\|_2}{y}
      \le\sqrt{\mathrm t_G(E_yh)p'}+p'/2 .
\]
In particular \(\mathrm t_G(E_yh)\ge\rho p(h)/4\).
The same \(E_y\) works for all the lists, so summing proves (1).

If \(N_\rho(x)=0\) for \(0<x<\gamma\) with \(0\le\gamma\le1\), use \(N_\rho\le K\) for \(x\ge\rho/(4m)\) and (1) below that threshold.
Changing variables to \(y\) as above, and enlarging the range at its lower end, gives
\[
 \int_0^1N_\rho(x)\,\frac{dx}{x}
       \le K\log(4m/\rho)+\frac8\rho
                 \int_{M\sqrt{\gamma}}^M b_B(y)\,\frac{dy}{y}.       \tag{7}
\]
At \(\gamma=0\) the last integral equals
\(\mathrm t_G(\pi)\log M-\mathcal P_G(B)\) by nonnegative integration, proving the assertion under \(D(G)\).
The first inequality of (5) follows by integrating the mass of terms with \(x_{\mathcal W_j}(h_j)\le x\), using finite subsums.

### A uniform lower bound on the coset boundary

If \(D(\langle S\rangle)\) holds, choose \(H=\langle S\rangle\) and \(T=\{H\}\).
For the converse use the [rational polynomial tests of C466, (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
If \(D(\langle S\rangle)\) fails, there is a square integral word matrix \(W\) of size \(l\) in the letters of \(S\) and a test polynomial \(p\) such that
\[
             \mathrm t_G\big(p(W^*W)\big)=-\epsilon<0.
\]
The trace agrees with that on \(\langle S\rangle\) by restriction.
The rational polynomial majorizes the logarithm with value zero at zero on \([0,M_0]\), where \(M_0\ge1\) bounds the square of the sum of absolute values of the formal coefficients of \(W\).
Fix a rational \(C\ge1\) bounding \(|p|\) there, for instance by absolute coefficients at \(M_0\) plus one.

Take any \(H,T\) in (2), put \(w=|T|\) and write \(\delta\) for the ratio in (2) at this choice.
Cut \(W\) to \(T\) in every input coordinate, retaining every incident output.
The resulting \(W_T\) is integral over \(H\) and has norm at most \(\sqrt{M_0}\), by the [coset matrix formula](Yin_C_A1381_v1.md#positive-singular-values-in-one-window).
Thus \(w^{-1}\mathrm t_H(p(W_T^*W_T))\ge0\), by padding for \(D(H)\).

Let \(L\) bound the word lengths in \(W\), and let \(R\) consist of all formal words of length at most \(2L\deg p\) in the generators and their inverses.
On any \(c\in T\) with \(Rc\subseteq T\), all the diagonal terms of the polynomial evaluation agree with their uncut values by right translation.
Indeed every intermediate input in each product path stays in \(T\).
For a word of length \(a\), at most \(aw\delta\) starting cosets in \(T\) have endpoint outside \(T\), by telescoping the translated sets and using \(|s^{-1}T\setminus T|=|sT\setminus T|\).
Hence with \(D_R=1+\sum_{v\in R}|v|\) at most \(w\delta D_R\) cosets can fail the test.
Each of their \(l\) diagonal entries changes by at most \(2C\).
Consequently
\[
                   \delta\ge\frac{\epsilon}{2ClD_R}.                \tag{8}
\]

For \(P_0\), no nontrivial quotient satisfies \(D\) by [C1359 v2, part 1](Yin_C_A1359_v2.md#one-presentation-and-its-quotients).
Apply [effective compactness in C466](Yin_C_A0466_v1.md#effective-compactness-and-radicals) with the presentation relations and the finite condition that some generator is nonidentity.
A search finds finitely many normal subgroup axioms and polynomial tests inconsistent with these requirements.
As in C466, one enumerates finite subsystems and checks all assignments to their finitely many word bits.
Every genuine nontrivial quotient must violate one of those polynomial tests.
For each such test its trace takes only finitely many computable rational values as the bits vary.
Taking the minimum in (8) over the finite tests and all their negative values gives a positive rational \(\kappa_*\).
This procedure needs no word problem oracle and also applies when the image is contained in a larger \(G\).

### The sparse matrix

For each input \(i\) take variables \(u_{i,0},\ldots,u_{i,q}\) and impose the \(q\) rows \(u_{i,k}-u_{i,k-1}\), \(1\le k\le q\).
Use \(u_{i,1},u_{i,2},u_{i,3}\) once each at most for the occurrences of input \(i\) in \(A\).
For each \(1\le j\le d\) and \(\sigma\in\{1,-1\}\) allocate a distinct pair \(a,b\) of the remaining \(4d\) copy indices and introduce one variable \(z_{i,j,\sigma}\) with row
\[
                       s_j u_{i,a}+\sigma u_{i,b}-z_{i,j,\sigma}.
                                                                         \tag{9}
\]
Use disjoint pairs over all \(j,\sigma\).
These rows, the copy equations and the modified rows of \(A\) form \(B\).
Each copy occurs at most twice in the chain and once outside it, and every row has at most three terms.
The auxiliary pivot \(J\) on the copies with \(k\ge1\) and all the \(z\)'s is triangular with diagonal entries \(\pm1\), with Schur complement \(A\).
The [elimination comparison of C482, (4)](Yin_C_A0482_v1.md#positive-singular-values-under-elimination) gives kernel equality in dimension and the spectral inequality in (3).
The bounded invertible eliminations give the equivalence of bounded invertibility.
For injective matrices the ordinary and omitted-zero logarithms agree, including at \(-\infty\).
Thus [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [the triangular formula with summed traces](../audits/literature/HS07/Yin_U001.md#block-trace-weights) give (3), since the shears and \(J\) have logarithm zero.

### Energy lost by separating translates

Fix one window and use (6), writing \(U_{i,k}\) and \(Z_{i,j,\sigma}\) for the functions associated with the variables.
Let \(E\) denote the squared output in (6), and let \(E_0,E_1\) be its contributions from the copy equations and (9).
By summing along each chain and applying Cauchy–Schwarz,
\[
           \sum_{i,k}\|U_{i,k}-U_{i,0}\|_2^2\le q^2 E_0 .
\]
Replace the two copies in each row (9) by their root \(U_{i,0}\).
Since the pairs are disjoint, the total squared norm of the resulting rows satisfies
\[
    \sum_{i,j,\sigma}\|s_j U_{i,0}+\sigma U_{i,0}-Z_{i,j,\sigma}\|_2^2
                         \le 3(E_1+q^2 E_0)\le3q^2 E.                \tag{10}
\]

Fix \(i,j\) and write \(U_{i,0}=\mathbf1_T v\).
Pair the cosets of \(s_jT\setminus T\) bijectively with those of \(T\setminus s_jT\).
On each such pair, the two values before subtraction of \(Z_{i,j,\sigma}\) are \(s_jv\) and \(\sigma v\).
If for either sign the corresponding \(Z\) is absent at either coset, that term alone costs \(\|v\|_2^2\).
Otherwise for each sign one subtracts the same vector at both cosets.
This costs at least \(\tfrac12\|s_jv-\sigma v\|_2^2\), and these two lower bounds sum to \(2\|v\|_2^2\).
Thus (2) and (10) imply, with \(\kappa=\kappa(G,S)\),
\[
                   \kappa\sum_i\|U_{i,0}\|_2^2\le3q^2 E.
\]
Empty root sets contribute zero.

For \(V=\sum_{i,k}\|U_{i,k}\|_2^2\) including the roots, the chain estimate gives
\[
 V\le (2q+1)\sum_i\|U_{i,0}\|_2^2+2q^2 E,\qquad
 \sum_{i,j,\sigma}\|Z_{i,j,\sigma}\|_2^2\le3E+3V .
\]
The latter inequality uses (9) and the disjoint pairs again.
Since \(\kappa\le d\le q\), these estimates give
\(\kappa\,\mathrm t_H(Q_F(h))\le50q^3 E\).
Summing over windows proves the first inequality of (4).
The [spectral comparison of C1381, (4)](Yin_C_A1381_v1.md#leakage-at-all-depths) gives the second, since its proof by compression only needs positive list mass.

For \(T=B^*B\), \(J_F^*TJ_F=B_F^*B_F\) and \(J_F^*T^2J_F\ge(J_F^*TJ_F)^2\).
Cauchy–Schwarz in the positive functional \(\mathrm t_H(Q_F(h)\,\cdot\,)\) gives the squared lower bound in each window of positive mass, hence also for the list.
The row and column sums are bounded by nine, giving the asserted normalization and leakage estimate.

### The linear estimate without a lower bound fixed in advance

Suppose now that all labels of \(A\) belong to \(\{e\}\cup S\cup S^{-1}\).
Use (7) for \(B\) at \(M=m=3\) and \(\gamma\) from (4).
For \(0<u<3\) the [crossing estimate of C584, (6)](Yin_C_A0584_v1.md#the-logarithm-on-finite-sets-of-cosets) gives
\[
             \int_u^3 b_B(y)\,\frac{dy}{y}
                    \le K\log3+10n\kappa\log(3/u).                 \tag{11}
\]
Indeed take the same set \(T\) in each input and output coordinate, using inverse cosets for the right coset notation there.
A term with label \(s_j^{\pm1}\) contributes at most \(|s_jT\setminus T|\) to each of the two crossing ranks, by counting the cosets it sends across the boundary.
For labels repeated in the list, count (9) at its own index and assign each nonidentity occurrence from \(A\) to one matching index.
There are at most \(3n\) occurrences from \(A\) altogether and \(2n\) further ones for each \(j\) in (9).
Scalar terms stay on the same coset.
Divide by \(|T|\), take the infimum in (2) and use nonnegative integration on the left of C584, (6).

At \(\kappa=0\) let \(u\downarrow0\) in (11).
For \(\kappa>0\) put \(v=\min(1,\sqrt\kappa)\).
Between \(3v\) and \(3\) the integral is at most \(K\log3+5n/e\), by (11) and \(\kappa\log(1/\kappa)\le1/e\) when \(\kappa<1\).
Below \(3v\) use
\[
                    b_B(y)\le n+b_J(y).
\]
Indeed intersect the small spectral subspace with the subspace on which all \(n\) roots vanish.
This loses dimension at most \(n\), and on the intersection the auxiliary output \(J\) has norm ratio at most \(y\).
Use [C448, (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) and invertibility of \(J\).
Since \(J\) has norm at most three and logarithm zero, this yields
\[
 \int_{3\sqrt\gamma}^{3v} b_B(y)\,\frac{dy}{y}
        \le (K-n)\log3+\frac n2\log(450q^3).
\]
Together the two integrals are at most \(4K\), using \(q\ge7\), \(K\ge nq\) and \(5/e+\tfrac12\log(450q^3)\le 1.5q\).
Equation (7) gives (5).
For sharpness of the order take \(A=I_n\) and \(h=I_K\), admissible since \(B\) is invertible.
Use a singleton coset of the trivial subgroup in each coordinate with weight one.
Every nonzero term of the constructed matrix occupies a separate position within its row, so the trace of \(B_F^*B_F\) is at most \(3K\).
Hence \(N_\rho(x)=K\) for \(x\ge1/3\), giving at least \(K\log3\).
For arbitrary labels and \(\gamma>0\) the final bound after (5) follows from (4) and \(N_\rho\le K\).

### The determinant questions and the examples

Given an integral \(k\)-square matrix \(X\) of total coefficient sum \(r\) in absolute value, pass first to its finitely generated support group.
If that group is trivial one may embed it in \(P_0\).
Otherwise embed it in a nontrivial quotient of \(P_0\) by [C1359 v2, parts 2 and 3](Yin_C_A1359_v2.md#one-presentation-and-its-quotients), retaining torsion-freeness when applicable.
These embeddings preserve the spectral measure by right coset decomposition.
Summing signed translates one term at a time and using zero gates for empty rows needs at most \(k+r\) gates.
By the [signed circuit reduction of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) before padding, there is a sparse \(A\) with \(n\le5k+3r\) and \(b_A(y)\ge b_X(y)\).
Its auxiliary pivots are invertible, so injectivity is preserved.
Apply the construction with the six marked generators, giving \(K=40n\) and \(\gamma\ge\kappa_* /(450\cdot27^3)>0\).

By (3),
\[
 \mathcal P_G(X)\ \ge\ -\int_0^1 b_X(y)\,\frac{dy}{y}
         \ \ge\ \mathcal P_G(B)-K\log3 ,
\]
where the determinants are computed in the overgroup.
Indeed the positive logarithms for \(B\) sum to at most \(K\log3\).
Also \(\mathcal P_G(B^*B)=2\mathcal P_G(B)\) by spectral calculus.
The coefficient sums of \(B\) and \(B^*B\) are at most \(3K\) and \(9K\).
This gives the individual and uniform implications, with the reverse implications by restriction of the questions.
For a fixed word template one may use the same formal circuit for all substitutions, adding six letters for the marked generators.
Alternatively bounded size and coefficient sum allow only finitely many templates up to assigning a letter to each supported group element.
For the uniform torsion-free question the [fixed-group test in C1359 v2](Yin_C_A1359_v2.md#consequences) allows starting on \(P_{\rm fp}\) itself.

For [C1222](Yin_C_A1222_v1.md#statement) take the given pencil as \(A\) and its generating list as \(S\).
The group fails \(D\) by the negative determinants there, so \(\gamma>0\) independently of the size.
Each labelled term of \(A\) has positive sign and occupies a different row from the others.
In (9) the labelled terms likewise have positive sign, and all labelled occurrences in \(B\) use distinct columns and rows.
Independent row and column permutations place them on disjoint diagonals and only permute the window choices and coordinates.
The commuting determinant is still a signed monomial, by elimination with the same unit triangular pivot up to signs.

Use the depth \(L\) and trace unit \(D\) of C1222.
The decreasing list \(w_{B,L,D}\) dominates \(w_{A,L,D}\) almost everywhere by (3), taking thresholds from below for open intervals.
Their integral difference is at most \(K\log3/(DL)\) since their logarithmic determinants are equal and the positive logarithms for \(B\) cost at most \(K\log3\).
This is \(O(L^{-10^{-10}})\) by C1222, (3), since the size factor is fixed.
Thus the approximation of the whole list and the step function rate persist.

Finally use the injective \(X\) of [C1114, (1)](Yin_C_A1114_v1.md#statement) in its own finitely generated group.
It forces failure of \(D\) by integration.
Take a finite generating list there and apply the same circuit reduction and sparse construction, so \(\gamma>0\).
Since \(b_{B^*B}(e^{-t})=b_B(e^{-t/2})\ge b_X(e^{-t/2})\), the stated tail follows.
This applies also to the conditional torsion-free example.
No preservation of absolute continuity is asserted.

## Current assessment

[Selected decision](#decision-reviewed-sparse-leakage)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:02 |
| status | open |
| reason | The proposed linear estimate, uniform leakage and reductions require independent checking of the coset, spectral and determinant comparisons. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), effective expansion, both determinant tests and the examples. |
| argument | [Argument](#argument) | Overlap, finite tests, copy and translation equations, bounds through (11), transfer and applications. |
| dependency | [C1381](Yin_C_A1381_v1.md#decision-reviewed-moving-windows) | Windows, row trace calculation (12), coset matrices and the spectral leakage inequality (4). |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational polynomial tests (2)–(3) and finite inconsistency for marked determinant conditions. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | Six marked generators, exclusion of nontrivial images satisfying the determinant bound, embeddings, torsion-free quotients and the fixed uniform test. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Elimination (4), signed circuit size, sparse conversion and comparison of positive spectral masses. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant products, including zero determinant, in the injective case of (3). |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and the signed triangular pivot with summed traces. |
| dependency | [C584](Yin_C_A0584_v1.md#decision-reviewed-coset-losses) | Truncated logarithm and the two crossing ranks in (6) there for (11). |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral dimension comparison (4) there for the auxiliary pivot. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Either fixed torsion-free group, negative determinants, sparse pencils, trace units, sizes, profiles and rates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The unconditional and conditional injective inputs with lower bound (1) there. |

### Decision reviewed-sparse-leakage

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:11 |
| status | proved |
| reason | The two signs force a cost on every separated pair of cosets. The auxiliary equations preserve the input through a triangular elimination, giving the fixed boundary test and the quantitative determinant consequences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), effective expansion, both determinant tests and the examples. |
| argument | [Argument](#argument) | Overlap, finite tests, copy and translation equations, bounds through (11), transfer and applications. |
| dependency | [C1381](Yin_C_A1381_v1.md#decision-reviewed-moving-windows) | Windows, row trace calculation (12), coset matrices and the spectral leakage inequality (4). |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Rational polynomial tests (2)–(3) and finite inconsistency for marked determinant conditions. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | Six marked generators, exclusion of nontrivial images satisfying the determinant bound, embeddings, torsion-free quotients and the fixed uniform test. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Elimination (4), signed circuit size, sparse conversion and comparison of positive spectral masses. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded determinant products, including zero determinant, in the injective case of (3). |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#block-trace-weights) | Unit shears and the signed triangular pivot with summed traces. |
| dependency | [C584](Yin_C_A0584_v1.md#decision-reviewed-coset-losses) | Truncated logarithm and the two crossing ranks in (6) there for (11). |
| dependency | [C448](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral dimension comparison (4) there for the auxiliary pivot. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Either fixed torsion-free group, negative determinants, sparse pencils, trace units, sizes, profiles and rates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | The unconditional and conditional injective inputs with lower bound (1) there. |
| review | [R1347](../audits/reviews/Yin_R_A1347_v1.md#finding) | Independent review of the uncut comparison, boundary test, sparse construction, estimates, examples and both reductions. |
