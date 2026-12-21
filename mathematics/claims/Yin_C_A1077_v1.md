---
author: Yin
---
# Bounded transforms, tightness and matrix approximation of tracial laws

A single contraction for each generator suffices to describe the topology of tracial laws without any moment bounds on the generators.
This also gives a test for convergence of ranks along a given approximation.
An irrational rotation shows how the rank test can distinguish two approximations which approach each other in operator norm.

## Statement

### Coordinates on the generators

Let \(\mathcal P_I\) be the free unital complex \(*\)-algebra on generators \(x_i\) indexed by any set \(I\), with formal adjoints.
Write \(A=\mathcal P_I/\mathcal J\) for a quotient by a two-sided \(*\)-ideal.
Use [the points for quadratic cost](Yin_C_A1072_v1.md#definition-by-comparison-and-splitting) with the condition at zero and the topology of pointwise convergence.
Use [C1074](Yin_C_A1074_v1.md#representation-and-topology) to realize a point by images \(X_i\in L^0(\mathcal M)\) of the generators, with a faithful normal tracial state \(\tau\) on \(\mathcal M\).
All sums and products of affiliated operators use closures.
The matrix trace \(\mathrm t_n=\operatorname{Tr}_n\otimes\tau\) sums the diagonal traces.

Let \(K_I\) consist of all joint laws of contractions \(b_i\) in such tracial von Neumann algebras.
Its coordinates are the tracial moments \(\varphi(w)=\tau(w(b))\) of all words in the generators and their adjoints, with pointwise convergence.
Then \(K_I\) is compact convex, and
\[
 \mathcal D_I=\{\varphi\in K_I:
       \lim_{m\rightarrow\infty}\tau((b_i^*b_i)^m)=0
                         \ \text{for every }i\}
\]
is a dense face.
Equivalently each \(|b_i|\) has no spectral mass at \(1\).

The two transformations
\[
 \boxed{\quad b_i=X_i(1+X_i^*X_i)^{-1/2},\qquad
             X_i=b_i(1-b_i^*b_i)^{-1/2}\quad}                       \tag{1}
\]
give mutually inverse affine homeomorphisms on laws between the points of \(\mathcal P_I\) and \(\mathcal D_I\).
The points of \(A\) correspond to the relatively closed face
\[
     \mathcal D_A=\{\varphi\in\mathcal D_I:
                 R(X)=0\text{ for every }R\in\mathcal J\},
\]
where \(X\) is obtained from the second formula in (1).
For countable \(I\) the resulting spaces of points are Polish.

A nonempty family of points of \(A\) is relatively compact in that space exactly when for each \(i\)
\[
      \sup_{\text{laws in the family}}
            \tau(1_{(R,\infty)}(|X_i|))
                      \longrightarrow 0\quad (R\rightarrow\infty). \tag{2}
\]
On the free algebra every law is a limit of laws of bounded tuples in the same tracial algebra with simultaneous convergence of all polynomial matrix ranks.
The [sharp estimate (4)](#an-estimate-by-the-rank-of-the-change) bounds the change in a single form coordinate \(W\) at fixed scalar lower bound by the tracial rank of the change in its stacked matrix of coefficients.

### Approximation by matrices

A point on the free algebra is a limit of normalized matrix laws if and only if its law of \(b\) lies in the closure in \(K_I\) of normalized matrix laws of contractions.
Thus the test asks only for approximation on each finite list of ordinary mixed moments to each positive accuracy.
Nets suffice in general and sequences suffice for countable \(I\).
For a point on \(A\) this test on the underlying free law gives models whose relation errors tend to zero in measure.
For approximation by exact matrix laws of \(A\), the equivalent moment test uses matrix tuples \((b_i)\) with \(\|b_i\|<1\) for each index and with inverse transforms satisfying the relations exactly.

Suppose a net of points converges to a point, and let \(T\) be any fixed rectangular matrix over the algebra.
Let \(\mu_{\alpha,T}\) be the spectral measure of \(T^*T\) at point \(\alpha\) for the summed matrix trace.
For the [tracial rank](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) we have
\[
 r_\alpha(T)\longrightarrow r(T)
 \quad\Longleftrightarrow\quad
 \lim_{\delta\downarrow0}\limsup_\alpha
             \mu_{\alpha,T}((0,\delta])=0.                          \tag{3}
\]
At a matrix law of size \(N\) this rank is the complex rank divided by \(N\).
There are two sequences of pairs of unitary matrices, approaching one another in norm and converging to the same point on the free algebra, for which the vanishing condition in (3) holds for every polynomial matrix along the first sequence and fails for one scalar polynomial along the second.
The limit satisfies relations admitting no exact finite-dimensional unital representation.
For the first sequence the ordinary rank differs from the size times the limiting tracial rank by a bounded amount for each fixed polynomial matrix.

## Argument

### Contractions and affiliated operators

Use formal variables \(y_i\) for the contractions.
The laws in \(K_I\) are exactly the unital tracial functionals on the corresponding free algebra satisfying
\[
 \varphi(p^*p)\ge0,\quad
 \varphi(p^*(1-y_i^*y_i)p)\ge0,\quad
 \varphi(p^*(1-y_i y_i^*)p)\ge0
\]
for all polynomials \(p\) and all relevant indices.
Indeed the last two inequalities give contractive left actions by the generator and its adjoint in the [tracial GNS construction](Yin_C_A1059_v1.md#why-the-state-is-tracial).
Bounded right actions make the trace vector separating, and the vector state extends to a faithful normal trace by separate weak continuity.
The generated realization is unique up to trace-preserving normal isomorphism by matching polynomial vectors in the two tracial Hilbert spaces.
Their closed spans reduce the respective generated algebras and contain the trace vectors, so they are the full spaces.
The matching unitary intertwines the generators.

The conditions are closed and convex in the [compact product](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) of closed unit discs indexed by words.
Here the word bound follows from contractivity.
The limiting moments in the definition of \(\mathcal D_I\) are the nonnegative affine masses of the spectral atoms at \(1\), by spectral calculus.
Their common zero set is a face.
Scaling all contractions by \(s\) with \(0<s<1\) and taking \(s\rightarrow1\) proves density.

In (1) the polar partial isometry is preserved and the absolute value changes by the bijection \(t\mapsto t/\sqrt{1+t^2}\) from \([0,\infty)\) onto \([0,1)\).
The condition on the atom and faithfulness make \(J_i=1-b_i^*b_i\) injective.
Hence the inverse formula is defined by [affiliated spectral calculus](../audits/literature/Miy26/Yin_U004.md#miy26-u004) even for a contraction of norm one.
The generated von Neumann algebras coincide, since the absolute values determine each other's spectral projections.
Consequently (1) gives a bijection on laws by C1074.
It respects convex combinations by functional calculus on weighted direct sums followed by passage to the generated von Neumann algebra.

### Continuity of the bounded transform

The [graph calculation](Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph) puts
\[
          J_i=(1+X_i^*X_i)^{-1},\qquad Y_i=X_iJ_i
\]
among the images of the algebraically bounded elements in the iterated Gram localization.
By C1074 all joint moments of \(J_i,Y_i\) vary continuously with the point.
For \(\delta>0\) the contractions
\[
    b_{i,\delta}=Y_i(J_i+\delta)^{-1/2}
                =b_i\sqrt{J_i/(J_i+\delta)}
\]
also have continuous joint moments, by uniform polynomial approximation on \([0,1]\).
The same reasoning gives continuity of the right side of
\[
 \|b_i-b_{i,\delta}\|_2^2
       \le \tau\!\left((1-\sqrt{J_i/(J_i+\delta)})^2\right).
\]
At any fixed point this bound tends to zero as \(\delta\downarrow0\) by injectivity of \(J_i\).
In a word, changing one contraction or its adjoint changes the trace by at most the \(L^2\) norm of the change, by Cauchy-Schwarz.
Sum over the finitely many letters.
Choosing \(\delta\) first at the given point gives a small error throughout a neighborhood, proving continuity.

### An estimate by the rank of the change

For a fixed \(\gamma>0\) and matrices \(S,C\) with \(n\) columns in a single affiliated algebra put
\[
  w(S,C)=W(\gamma I+S^*S,C^*C)
        =\mathrm t_p(C(\gamma I+S^*S+C^*C)^{-1}C^*),
\]
where \(p\) is the number of rows of \(C\).
In the original notation \(F(C\mid S)=2w(S,C)\) when \(\gamma=1\).
For \(S',C'\) of the same sizes one has
\[
       |w(S,C)-w(S',C')|
          \le r\begin{pmatrix}S-S'\\ C-C'\end{pmatrix}.            \tag{4}
\]
The constant is optimal, as seen by taking \(C=t\) scalar with \(t\rightarrow\infty\) and all other entries zero.

Use the [equality of support traces](../audits/literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) and the [rank bound for products](../audits/literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof), padding by zeros for rectangular matrices and using the summed trace.
In particular \(r(HK)\le\min(r(H),r(K))\).
Subadditivity follows by factoring a sum through a block diagonal matrix.
Set
\[
    Y=\begin{pmatrix}\sqrt\gamma I\\ S\\ C\end{pmatrix},
    \qquad \pi=Y(Y^*Y)^{-1}Y^*
\]
and form \(Y',\pi'\) similarly.
The selfadjoint idempotent \(\pi\) in the affiliated algebra is a bounded projection by spectral calculus.
Its trace is \(n\) since \(Y\) has a left inverse, \(\pi Y=Y\), and \(\pi\) factors through \(Y\).
Its bottom diagonal block has trace \(w(S,C)\).

Let \(e\) project onto the kernel of \(Y-Y'\).
The range projection \(q\) of \(Ye=Y'e\) is dominated by both \(\pi\) and \(\pi'\).
Indeed multiplication on the left by either projection fixes the product, so the closure of its range lies in the range of each projection.
The trace of \(q\) is \(r(Ye)=r(e)=n-r(Y-Y')\) by the left inverse.
Each of \(\pi-q,\pi'-q\) is therefore positive of trace \(r(Y-Y')\).
Their bottom block traces belong to the same interval \([0,r(Y-Y')]\), giving (4).

### Continuity of the inverse and the relations

For \(0<\delta<1\) set
\[
     X_i^{(\delta)}=b_i\max(J_i,\delta)^{-1/2},\qquad
     \rho_{i,\delta}=\tau(1_{[0,\delta)}(J_i)).
\]
These bounded approximations have norm at most \(\delta^{-1/2}\), and
\[
 r(X_i-X_i^{(\delta)})\le\rho_{i,\delta}
              \le 2\tau(\delta(J_i+\delta)^{-1}).
\]
The difference vanishes on the complementary spectral projection.
The last bound is continuous on \(K_I\) at fixed \(\delta\) and tends to zero at each point of \(\mathcal D_I\).

For any fixed polynomial matrix \(T\), write \(N_i(T)\) for the total number of occurrences of \(x_i,x_i^*\) in its entries expanded into words.
Telescoping each word, using the product and sum bounds and placing each changed entry in its matrix position, gives
\[
  |r(T(X))-r(T(X^{(\delta)}))|
       \le r(T(X)-T(X^{(\delta)}))
       \le\sum_i N_i(T)\rho_{i,\delta}.                             \tag{5}
\]
Only finitely many indices occur.
Apply (4) and (5) with \(T\) the vertical stack of the polynomial matrices \(S,C\).
For fixed \(\delta\) the value \(w(S(X^{(\delta)}),C(X^{(\delta)}))\) is continuous on \(K_I\).
Indeed the truncating functions of \(J_i\) admit uniform polynomial approximation, and the positive matrix being inverted has spectrum in a fixed compact interval with left endpoint \(\gamma>0\) by the uniform bounds on the inputs.
Uniform polynomial approximation to the reciprocal on this interval proves continuity of the trace.
The estimates give arbitrarily small error locally in \(\mathcal D_I\) by first choosing a fixed small \(\delta\).
This gives continuity of every [form coordinate](Yin_C_A1072_v1.md#quadratic-forms) and hence of the inverse in (1).
The same approximants give the simultaneous rank assertion by (5).

The relation \(R(X)=0\) is equivalent by faithfulness to \(W(I,R^*R)=0\).
Thus the laws factoring through \(A\) form a relatively closed face of \(\mathcal D_I\), being a common zero set of nonnegative continuous affine functions.
The induced topology is exactly that on points of \(A\), since all free coordinates descend by evaluation and each coordinate over \(A\) lifts by taking polynomial representatives for \(S,C\) in \(\gamma I+S^*S,C^*C\).
Truncation was performed in the free algebra and need not preserve the relations.

### Compactness and metrizability

For a nonempty family in \(\mathcal D_A\) let \(K\) be its closure in \(K_I\).
Relative compactness in \(\mathcal D_A\) is equivalent to \(K\subseteq\mathcal D_I\) by relative closedness.
This holds exactly when, for each \(i\), the moments \(\tau(|b_i|^{2m})\) tend uniformly to zero on the family.
Indeed a uniform bound passes to the closure by continuity at fixed \(m\).
Conversely on \(K\subseteq\mathcal D_I\) the open sets where the moments are below any given positive tolerance form an increasing cover and one of them covers \(K\).
For \(u=R/\sqrt{1+R^2}\) with \(R>0\),
\[
  u^{2m}\tau(1_{(R,\infty)}(|X_i|))
          \le \tau(|b_i|^{2m})
          \le u^{2m}+\tau(1_{(R,\infty)}(|X_i|)).
\]
In the first inequality choose \(m\) before \(R\), and in the second choose \(R\) before \(m\).
This proves (2).

If \(I\) is countable, \(K_I\) is compact metrizable by its countably many coordinates.
For integers \(k\ge1\) define the continuous functions
\[
   s_{ik}(\varphi)=\sum_{m\ge1}2^{-m}
              \max(0,k^{-1}-\tau(|b_i|^{2m})).
\]
Their simultaneous strict positivity defines \(\mathcal D_I\) by monotonicity of the moments.
Adjoining the coordinates \(z_{ik}=1/s_{ik}\) realizes \(\mathcal D_I\) homeomorphically as the closed set \(z_{ik}s_{ik}=1\) in \(K_I\times\mathbb R^{I\times\mathbb N_{>0}}\).
The product has a countable base and a complete metric obtained by summing the coordinate metrics truncated at one with positive summable weights.
Completeness follows from coordinatewise completeness and the summable tail bound.
The closed subspace and its relatively closed subspace corresponding to \(\mathcal D_A\) are therefore completely metrizable and second countable, hence Polish.
These arguments also apply to the empty generating family.

### Matrix laws and small positive singular values

A normalized matrix law uses \(\operatorname{Tr}_N/N\) on \(M_N(\mathbb C)\).
In finite dimension the absence of the atom at one is equivalent to strict contractivity for each \(b_i\).
For a free tuple of matrix contractions the simultaneous replacement \(b_i\mapsto(1-\eta)b_i\), \(0<\eta<1\), changes each word moment by at most its length times \(\eta\).
Thus the closure of the strict matrix laws equals the closure of all matrix contraction laws in \(K_I\).
Intersecting with \(\mathcal D_I\) and using (1) proves the free approximation criterion.
For exact models of \(A\) apply the homeomorphism directly to the subset of strict matrix tuples satisfying the relations after inversion.
In either criterion finite mixtures of normalized matrix laws give the same closure, since repetitions of blocks of sizes \(d_j\) with weights \(\lambda_j\) can be taken with multiplicities \(\lfloor L\lambda_j/d_j\rfloor\) as \(L\rightarrow\infty\).

If the limit free law factors through \(A\), the estimate
\[
  \tau_\alpha(1_{(\epsilon^2,\infty)}(|R(X_\alpha)|^2))
       \le(1+\epsilon^{-2})W_\alpha(I,R^*R)
       \longrightarrow0
\]
for each \(R\in\mathcal J\) and \(\epsilon>0\) gives the asserted relation control.
It follows by integrating the scalar bound with \(x/(1+x)\) on \(x>\epsilon^2\).

For (3) let \(n\) be the number of columns of \(T\).
For \(s,\delta>0\),
\[
 \begin{aligned}
 \tfrac12\mu_{\alpha,T}((0,1/s])
 &\le r_\alpha(T)-W_\alpha(I,sT^*T)\\
 &=\int_{(0,\infty)}(1+sx)^{-1}\,d\mu_{\alpha,T}(x)\\
 &\le \mu_{\alpha,T}((0,\delta])+n/(1+s\delta).
 \end{aligned}
\]
For fixed \(s\) the observation converges to \(W(I,sT^*T)\), which increases to \(r(T)\) as \(s\rightarrow\infty\) by [C1074 (4)](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations).
Rank convergence therefore implies the vanishing condition by the first inequality.
Conversely the lower limit of the ranks is at least \(r(T)\).
For the upper limit use the last inequality, first letting \(s\rightarrow\infty\) at fixed \(\delta\) after taking the upper limit over \(\alpha\), then letting \(\delta\downarrow0\).

### Two approximations of an irrational rotation

Fix an irrational real \(\theta\) and set \(a=\exp(2\pi\mathrm i\theta)\).
Take a sequence of positive integers \(N\rightarrow\infty\) and integers \(k_N\) with \(|N\theta-k_N|\rightarrow0\).
Indeed two of the fractional parts of \(j\theta\) for \(0\le j\le Q\) belong to the same one of \(Q\) equal half-open intervals in \([0,1)\).
The differences of their indices give unbounded denominators as \(Q\rightarrow\infty\) by irrationality.
Put \(a_N=\exp(2\pi\mathrm i k_N/N)\) and on the basis indexed by \(0\le j<N\) set
\[
 U_N e_j=e_{j+1\bmod N},\qquad
 V_N e_j=a^j e_j,\qquad V'_N e_j=a_N^j e_j.
\]
Then \(\|V_N-V'_N\|\le 2\pi|N\theta-k_N|\rightarrow0\).
For \(R(U,V)=VU-aUV\), the matrix \(R(U_N,V_N)\) has rank one, with a single entry \(1-a^N\) at the wrap of the shift.
For the second pair,
\[
            R(U_N,V'_N)=(a_N-a)U_NV'_N
\]
has rank \(N\) and norm tending to zero.

Both pairs have the same limiting moments, those of unitaries \(U,V\) with
\[
       VU=aUV,\qquad
       \tau(U^iV^j)=1_{\{i=j=0\}}\quad (i,j\in\mathbb Z).            \tag{6}
\]
Indeed each fixed word reduces to a scalar multiple of \(U_N^iV_N^j\) up to an error of rank bounded independently of \(N\), by interchanging adjacent letters.
The interchange errors with inverse letters follow by multiplying the basic relation on either side by unitaries.
These bounded rank errors have bounded norm, so their normalized traces tend to zero.
The power \(U_N^i\) has zero diagonal for fixed \(i\ne0\) and large \(N\), and for \(i=0,j\ne0\) a geometric sum gives trace tending to zero.
Norm proximity gives the same moments for the second pair.
Compactness of the contraction laws realizes the limit, and faithfulness applied to the squared relation errors gives unitarity and (6).
The bounded transforms of the unitaries simply divide them by \(\sqrt2\), so both sequences converge as points of the free algebra.
No finite-dimensional unitary pair satisfies the commutation relation in (6), since determinants would give \(a^N=1\).
Thus the quotient imposing unitarity and that relation has a law approximable on the free algebra but no exact matrix law.
The second approximation fails rank convergence for \(R\).

### Simultaneous rank convergence for the first approximation

We show more precisely that for every fixed rectangular \(*\)-polynomial matrix \(T\)
\[
      \operatorname{rank}_{\mathbb C} T(U_N,V_N)
                    =N r(T(U,V))+O_T(1).                            \tag{7}
\]
Let \(\mathcal R\) be the span of \(U^i V^j\) in (6).
These monomials form an orthonormal basis of this span in tracial \(L^2\).
They multiply by adding exponents and inserting a nonzero phase.
The lexicographically largest exponent in a product of two nonzero elements comes uniquely from the two largest exponents, so \(\mathcal R\) is a domain.

Let \(E_m\) be the span of the monomials with both exponents of absolute value at most \(m\).
For \(0\ne f\in E_d\), its range projection \(\pi_f\) acts as the identity on \(fE_m\subseteq E_{m+d}\).
The ordinary trace of its compression to \(E_{m+d}\) in tracial \(L^2\) equals \((2m+2d+1)^2 r(f)\) because each basis monomial is unitary.
The trace is at least \(\dim fE_m=(2m+1)^2\).
Letting \(m\rightarrow\infty\) gives \(r(f)=1\), so \(f\) is [invertible in the affiliated algebra](../audits/literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness).

Any nonzero \(f,g\in E_d\) have a common nonzero left multiple by a [finite support dimension argument](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization).
The map \(E_m^2\rightarrow E_{m+d}\), \((h,k)\mapsto hf-kg\), has a nonzero kernel for large \(m\) by dimensions.
The domain property gives \(hf=kg\ne0\) for a nonzero kernel vector.
The same proof in reversed order gives common right multiples.

For \(f\in\mathcal R\) write \([f]_N\) for evaluation of its unique linear combination of ordered monomials at \(U_N,V_N\).
The interchange argument shows that evaluation respects products up to errors of rank \(O(1)\) for any fixed factors.
It also shows that evaluation of any fixed polynomial differs from evaluation of its ordered form by an error of rank \(O(1)\).
The same bounds hold entrywise and hence for each fixed matrix.

Every nonzero \(f=\sum_{i=l}^{h}U^i p_i(V)\), with Laurent polynomial coefficients and \(p_h\ne0\), satisfies
\[
             \operatorname{rank}_{\mathbb C}[f]_N=N-O_f(1).
\]
Discard the \(O_f(1)\) columns \(j\) where \(j+l<0\) or \(j+h\ge N\), and those with \(p_h(a^j)=0\).
The latter number is bounded since the \(a^j\) are distinct and \(p_h\) has finitely many nonzero roots.
Each remaining column has last nonzero row \(j+h\).
The rows so obtained are distinct, proving independence of those columns.

Finally reduce the matrix over \(\mathcal R\) to echelon form using row and column permutations and clearing entries below successive nonzero pivots.
For a pivot \(f\) and nonzero entry \(g\) below it use \(kg=hf\ne0\) to replace the lower row by \(k\) times itself minus \(h\) times the pivot row.
This is invertible over \(L^0(\mathcal M)\).
On the \(N\)-dimensional models multiplication of the row by \([k]_N\) changes the total rank by at most the nullity of \([k]_N\), which is bounded.
Subtracting the multiple of the pivot row preserves rank, and replacing the result by evaluation of the new ordered entries changes rank by \(O(1)\).
Only a fixed finite number of steps is needed.
If there are \(q\) pivots, the final matrix has \(q\) nonzero rows with an upper triangular pivot block invertible over \(L^0(\mathcal M)\), so its tracial rank is \(q\).
The evaluated block has rank at least \(qN-O_T(1)\) since a block upper triangular matrix has nullity at most the sum of the diagonal nullities, by solving from the bottom row.
The row count gives the upper bound \(qN\).
This proves (7) for the original matrix.

## Current assessment

[Selected decision](#decision-reviewed-bounded-transforms)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:35 |
| status | open |
| reason | The bounded transform controls the tails of each generator. Removing a common subprojection from two graph projections bounds the change of an observation by the remaining rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coordinates, topology, compactness, matrix approximation, the rank criterion and the two sequences of unitary pairs. |
| argument | [Argument](#argument) | Polar calculus, rank control of truncation, moment approximation and finite elimination for the irrational rotation. |
| dependency | [C1072](Yin_C_A1072_v1.md#quadratic-forms) | Point definition and coordinates in terms of positive forms. |
| dependency | [C1074](Yin_C_A1074_v1.md#representation-and-topology) | Recognition of affiliated laws, trace formula for observations and topology on the bounded subalgebra. |
| dependency | [C1074 ranks](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) | Spectral integral and recovery of rank by increasing observations. |
| dependency | [C1062](Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph) | Algebraic boundedness of the graph entries. |
| dependency | [C1059](Yin_C_A1059_v1.md#why-the-state-is-tracial) | Bounded left and right tracial GNS actions and faithful normal realization. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Theorem 1.22 for products of compact discs. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Section 7.2 on polar decomposition and the affiliated algebra over a finite tracial von Neumann algebra, including its matrix amplifications. |
| dependency | [MSY23 support](../audits/literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) | Support traces and invertibility at full square rank. |
| dependency | [MSY23 product](../audits/literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) | Rank bounds for affiliated products. |
| dependency | [Lin06 dimension argument](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Finite support argument for common multiples, proved here for the twisted Laurent algebra. |

### Decision reviewed-bounded-transforms

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:40 |
| status | proved |
| reason | The graph compression estimate controls every cutoff error. The two rotation models have the same limit law but only one has convergence of all polynomial matrix ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Coordinates, topology, compactness, matrix approximation, the rank criterion and the two sequences of unitary pairs. |
| argument | [Argument](#argument) | Polar calculus, rank control of truncation, moment approximation and finite elimination for the irrational rotation. |
| dependency | [C1072](Yin_C_A1072_v1.md#quadratic-forms) | Point definition and coordinates in terms of positive forms. |
| dependency | [C1074](Yin_C_A1074_v1.md#representation-and-topology) | Recognition of affiliated laws, trace formula for observations and topology on the bounded subalgebra. |
| dependency | [C1074 ranks](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) | Spectral integral and recovery of rank by increasing observations. |
| dependency | [C1062](Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph) | Algebraic boundedness of the graph entries. |
| dependency | [C1059](Yin_C_A1059_v1.md#why-the-state-is-tracial) | Bounded left and right tracial GNS actions and faithful normal realization. |
| dependency | [Keh25](../audits/literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Theorem 1.22 for products of compact discs. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Section 7.2 on polar decomposition and the affiliated algebra over a finite tracial von Neumann algebra, including its matrix amplifications. |
| dependency | [MSY23 support](../audits/literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) | Support traces and invertibility at full square rank. |
| dependency | [MSY23 product](../audits/literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) | Rank bounds for affiliated products. |
| dependency | [Lin06 dimension argument](../audits/literature/Lin06/Yin_U001.md#amenable-domain-localization) | Finite support argument for common multiples, proved here for the twisted Laurent algebra. |
| review | [R1034](../audits/reviews/Yin_R_A1034_v1.md#finding) | Both directions of the bounded transform, relative compactness, matrix approximation, the two rotation models, all rank estimates and the inputs. |
