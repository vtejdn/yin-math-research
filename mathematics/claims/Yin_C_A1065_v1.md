---
author: Yin
---
# Measuring the infinite summand by one scalar equation

Does the geometry of a represented algebra see the finite part of its weak closure?
[C1061](Yin_C_A1061_v1.md#the-test-at-all-matrix-levels) tests all matrix sizes over that closure.
We show that scalar coefficients from the norm closure suffice, even for one prescribed sequence of scales.
The size of the possible oscillation recovers the central projection itself.

## Statement

### Definition of oscillation for a state

Let \(B\subseteq\mathcal B(H)\) be a unital \(C^*\)-algebra with weak operator closure \(\mathcal M\).
Let \(z_{\rm f}\) be the largest central projection of \(\mathcal M\) on which the algebra is finite, and put \(z_\infty=1-z_{\rm f}\).
Here finiteness means that the unit is not equivalent to a proper subprojection.
Fix **any** sequence \(u_j,v_j>0\) with \(u_j\rightarrow\infty\), \(v_j\rightarrow0\).
For \(S,C\in B\) and \(\eta\in H\) put
\[
   d_j(S,C;\eta)=\inf_{x\in H}
       \big(\|\eta-Cx\|^2+u_j\|Sx\|^2+v_j\|x\|^2\big),
   \qquad
   \operatorname{osc}(S,C;\eta)=\limsup_j d_j-\liminf_j d_j .
\]
Then
\[
 \boxed{\quad
     \sup_{0\le S\le I,\ \|C\|\le1,\ S,C\in B}
               \operatorname{osc}(S,C;\eta)=\|z_\infty\eta\|^2 .
       \quad}                                                       \tag{1}
\]
The same supremum results on restricting to \(C\ker S=0\).
No monotonicity of the two sequences or separability is required.
The coefficients in the lower bound may depend on the sequence and the vector.

If \(\Omega\) is a cyclic unit vector, convergence for this one vector and every such scalar pair along one prescribed sequence is equivalent to finiteness of \(\mathcal M\).
In that case all finite systems over \(\mathcal M\) have a joint limit, independent of relative rates.
From the right side of (1) on the dense set \(B\Omega\) one recovers \(z_\infty\) by polarization.
For any norm dense unital \(*\)-subalgebra \(A\), the same recovery uses only marks in \(A\Omega\) and coefficients given as norm limits from \(A\), taking the coefficient limit at each fixed \(j\) before measuring oscillation.

## Argument

### Finite projections and central cuts

We recall the projection facts used below, with the [source checks](#sources-and-scope) at the end.
In a finite von Neumann algebra the polar partial isometry of any element extends to a unitary.
Thus the invertibles are norm dense, by replacing the absolute value by its sum with \(\varepsilon I\).
They remain dense at all matrix sizes.
Indeed first perturb the top left entry to become invertible, then perturb the lower right block to make the Schur complement invertible by induction.
The second perturbation does not affect the pivot.
Every matrix isometry is consequently a unitary, since its approximating invertibles have uniformly bounded inverse norms and inversion remains possible within the reciprocal bound.
This proves stable finiteness.

Subprojections of finite projections are finite by extending partial isometries by the identity on the difference.
An orthogonal sum of two finite projections is finite.
For this, compare the two projections by central cuts.
On each piece the smaller in the comparison is equivalent to a subprojection of the other.
Their sum is thus equivalent in a matrix algebra to a subprojection of two copies of the larger one, finite by the preceding argument in its corner.
Finiteness on orthogonal central pieces gives finiteness on their sum, since any proper isometry in the sum would be proper on some piece.
In particular, for any projection \(r\in\mathcal M\) there is a largest central \(z\) for which \(zr\) is finite.
One can sum a maximal disjoint family of such central pieces.
This also gives the projection \(z_{\rm f}\) used in (1).

We need a supply of vectors inside a projection \(r\).
Suppose \(y\) is central and \(er\) is infinite for every nonzero central \(e\le y\).
Let \(p\) be the least projection in \(\mathcal M\) fixing \(y\eta\).
Inside \(yr\) we can place arbitrarily many mutually orthogonal copies of \(p\).

Indeed in the corner of \(yr\) there is an isometry whose defect \(d\) has central support \(y\) in \(\mathcal M\).
For each nonzero remaining central piece choose a proper isometry there and restrict to the central support of its nonzero defect.
A maximal family on disjoint pieces covers \(y\), and the sum of these isometries works.
Translating \(d\) by the successive powers of this isometry gives countably many mutually orthogonal copies, as the range of the first power is orthogonal to \(d\).
Now decompose \(p\le y\) into an orthogonal family of projections each equivalent to a subprojection of \(d\).
A maximal such family exhausts \(p\), since a nonzero remainder would have central support meeting that of \(d\) and so admit a further such subprojection.
Each nonzero member has positive weight on \(y\eta\) by minimality of \(p\).
Hence there are at most countably many.
Partition the copies of \(d\) into as many infinite sequences as required and place the pieces of \(p\) in each sequence, adding the corresponding partial isometries strongly.
This proves the assertion, including the trivial case \(p=0\).

### Orthogonal coefficients in the norm closed algebra

Fix \(\varepsilon>0\).
We construct pairwise orthogonal positive contractions \(f_n\in B\), contractions \(a_n\in B\), a central projection \(y\le z_\infty\) and vectors \(\xi_n\) with
\[
 \begin{split}
   &\|(z_\infty-y)\eta\|^2\le\varepsilon,\qquad
     \|\xi_n\|\le\|\eta\|,\qquad y\xi_n=\xi_n,\\
   & f_n\xi_n=\xi_n,\qquad  a_n\xi_n\rightarrow y\eta.              \tag{2}
 \end{split}
\]
The need for a small loss arises because a spectral cut made inside \(B\) can leave a finite remainder on some central piece.

Begin with \(D_1=B\), \(r_1=I\) and \(y_1=z_\infty\).
At step \(n\), \(D_n\) is a norm closed \(*\)-subalgebra of \(B\) weakly dense in \(r_n\mathcal M r_n\).
Every nonzero central \(e\le y_n\) has \(er_n\) infinite.
Choose \(m\ge2\) large enough that \(\|\eta\|^2/m\le2^{-n}\varepsilon\).
Use the preceding construction with \(r_n,y_n\) to obtain partial isometries \(W_i\), \(1\le i\le m\), with initial projection the least projection fixing \(y_n\eta\) and mutually orthogonal final projections under \(r_n y_n\).

Take distinct \(t_i\in(0,1)\) and continuous functions \(0\le g_i,h_i\le1\) on \([0,1]\) supported in disjoint open intervals about the respective \(t_i\), away from zero.
Choose \(g_i=1\) on a neighborhood of \(t_i\) and \(h_i=1\) on the support of \(g_i\).
By [Kaplansky density](../audits/literature/AP18/Yin_U001.md#ap18-u001) approximate \(\sum_i t_i W_iW_i^*\) strongly by positive contractions in \(D_n\), taking positive parts of selfadjoint contractions.
Continuous functional calculus on this bounded set preserves strong convergence by polynomial approximation.
Thus we can choose one such \(b\in D_n\) for which
\[
      \|(\pi_i-I)W_i y_n\eta\|<1/n,\qquad
                 \pi_i=1_{\{1\}}(g_i(b)),
                  \qquad 1\le i\le m.
\]
Indeed use continuous functions equal to one at \(t_i\) with support in the neighborhood where \(g_i=1\), whose values at \(b\) are supported under \(\pi_i\).

For each \(i\) let \(k_i=I-h_i(b)\) and let \(r'_i\) be the support of \(k_i r_n\).
The projections \(r_n-r'_i\), where \(h_i(b)=1\) on \(r_nH\), are mutually orthogonal.
Moreover \(\overline{k_i D_n k_i}^{\|\cdot\|}\) is a \(*\)-subalgebra of \(D_n\) weakly dense in \(r'_i\mathcal M r'_i\).
For multiplication use \(k_i^2\in\mathbb CI+D_n\).
For density its weak closure contains \(k_i r_n\mathcal M r_n k_i\) by the density of \(D_n\).
Cutting to the spectral projections \(1_{[1/l,1]}(k_i r_n)\) and inverting there gives each compressed corner in the closure, and these compressions converge strongly to the desired operators.

Let \(e_i\le y_n\) be the largest central projection there with \(e_i r'_i\) finite.
The \(e_i\) are disjoint.
Indeed on a common central piece for \(i\ne j\), both \(r'_i,r'_j\) would be finite after that cut.
Since \(r_n-r'_i\le r'_j\), their finiteness would imply that of \(r_n\) there, a contradiction on any nonzero piece.
Choose \(i\) with \(\|e_i\eta\|^2\le\|\eta\|^2/m\) and set
\[
   f_n=g_i(b),\qquad D_{n+1}=\overline{k_iD_n k_i}^{\|\cdot\|},
   \quad r_{n+1}=r'_i,\quad y_{n+1}=y_n-e_i.
\]
Then \(f_n k_i=0\), which ensures orthogonality to all future coefficients \(f_l\).
The defining conditions for the next step hold.
Choose a contraction \(a_n\in B\) with
\(\|(a_n-W_i^*)W_i y_n\eta\|<1/n\)
by Kaplansky density once more.

Let \(y=\bigwedge_n y_n\).
The removed central pieces have total vector weight at most \(\varepsilon\).
Use the selected \(i,W_i,\pi_i\) of each step to put \(\xi_n=y\pi_i W_i y_n\eta\).
Centrality and the two approximation estimates give \(\|a_n\xi_n-y\eta\|\le2/n\), proving (2).
No central cuts are needed in the coefficients of the test.

### A single pair for the prescribed sequence

Choose positive \(c_n,s_n\) and indices
\(j_1<l_1<j_2<l_2<\cdots\)
recursively.
First choose \(c_n\le 2^{-n}\) with \(c_n^2\le 2^{-n} v_{l_i}\) for \(i<n\).
Next choose \(j_n\) beyond the previous indices with \(v_{j_n}\le c_n^2/n^2\), and then \(s_n\le c_n/n\) with \(u_{j_n}s_n^2\le c_n^2/n^2\).
Finally choose \(l_n>j_n\) with
\[
                   \sum_{i\le n}\frac{c_i^2}{u_{l_n}s_i^2}\le1/n .
\]
The two limits of the prescribed scales give each choice.
Put
\[
                       S=\sum_n s_n f_n,\qquad
                       C=\sum_n c_n a_n f_n.
\]
The series converge in norm to contractions in \(B\) and \(S\ge0\).
Orthogonality gives \(\|Sx\|^2=\sum_i s_i^2\|f_i x\|^2\), so \(C\ker S=0\).
Testing \(x=\xi_n/c_n\) at \(j_n\) and using (2) gives
\[
                    \limsup_n d_{j_n}(S,C;\eta)\le\|(I-y)\eta\|^2.
\]
At \(l_n\), Cauchy–Schwarz and \(\sum_i\|f_i x\|^2\le\|x\|^2\) give
\[
 \begin{split}
 \|Cx\|^2
  &\le\left(\sum_{i\le n}\frac{c_i^2}{u_{l_n}s_i^2}
                   +\sum_{i>n}\frac{c_i^2}{v_{l_n}}\right)
        \big(u_{l_n}\|Sx\|^2+v_{l_n}\|x\|^2\big)\\
  &\le (1/n+2^{-n})\big(u_{l_n}\|Sx\|^2+v_{l_n}\|x\|^2\big).
 \end{split}
\]
The triangle inequality for \(\eta=(\eta-Cx)+Cx\) gives
\(d_{l_n}\ge\|\eta\|^2/(1+1/n+2^{-n})\).
The zero input bounds all values by \(\|\eta\|^2\).
It follows that the oscillation is at least \(\|y\eta\|^2\ge\|z_\infty\eta\|^2-\varepsilon\).

For the upper bound split the infimum over the two reducing summands of \(z_{\rm f},z_\infty\).
On \(z_{\rm f}H\) the joint limit exists by stable finiteness and [C1061](Yin_C_A1061_v1.md#what-stable-finiteness-forces).
This implication uses the two output subspaces and their polar supports for arbitrary vectors and requires no cyclicity.
The remaining infimum lies in \([0,\|z_\infty\eta\|^2]\).
This proves (1).

A central projection killing a cyclic vector vanishes, proving the criterion.
For norm limits from \(A\), the inverse of \(u_j S^*S+C^*C+v_j I\) varies continuously at each fixed \(j\) since \(v_j>0\).
Completing the square thus gives the asserted evaluation by limits.
Continuity of (1) in the vector and polarization on \(A\Omega\) give the final recovery.

## Sources and scope

For the order of the two limits and the method of choosing subsequences compare [C1061](Yin_C_A1061_v1.md#forcing-oscillation-on-any-prescribed-sequence).
Here spectral cutoffs inside \(B\) replace the translates of an isometry that may occur only in \(\mathcal M\).
The central estimate is needed to recover the full vector weight in (1).

On 21 December 2026 UTC I checked the following arguments in the [AP18 author draft](../audits/literature/AP18/readme.md#yin-edition).
[Lemmas 2.4.6–2.4.7 and Theorem 2.4.8, pp. 37–38](../literature/pdf/AP18.pdf#page=43) give central support, existence of equivalent nonzero subprojections on overlapping central supports, and comparison by central cuts.
The proofs use the range of the central support, polar decomposition of a nonzero corner and maximal disjoint families of equivalent pairs.
[Definitions 6.1.1–6.1.2 and Lemma 6.1.3, pp. 83–84](../literature/pdf/AP18.pdf#page=89) give finiteness and unitary extension by comparing the complements.
These statements apply in arbitrary von Neumann algebras with the indicated finiteness hypothesis for unitary extension.
We use no classification of factors or disintegration theorem.
The two applications of [Theorem 2.3.1](../audits/literature/AP18/Yin_U001.md#ap18-u001) concern unit balls, allowing a nonunital subalgebra and the selfadjoint version.

## Current assessment

[Selected decision](#decision-reviewed-scalar-oscillation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:35 |
| status | open |
| reason | The proposed formula tests a single vector with scalar coefficients from the norm closure. It uses successive central cuts and a system chosen for the prescribed sequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact supremum for arbitrary vectors and rates, scalar convergence criterion, recovery by norm limits and polarization. |
| argument | [Argument](#argument) | Stable finiteness, localization on central projections, orthogonal coefficients, construction of the two subsequences and the converse bound. |
| dependency | [C1061](Yin_C_A1061_v1.md#what-stable-finiteness-forces) | Equality of the two output subspaces and existence of a joint limit in the stably finite summand. |
| dependency | [AP18 density](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Strong approximation inside a unit ball and its selfadjoint part. |
| dependency | [Projection facts](#sources-and-scope) | AP18 on central support, comparison of projections, finiteness and extension of partial isometries. |

### Decision reviewed-scalar-oscillation

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:40 |
| status | proved |
| reason | Successive spectral cuts preserve all but arbitrarily small central weight. Two subsequences then give the lower bound matching the finite summand estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact supremum for arbitrary vectors and rates, scalar convergence criterion, recovery by norm limits and polarization. |
| argument | [Argument](#argument) | Stable finiteness, localization on central projections, orthogonal coefficients, construction of the two subsequences and the converse bound. |
| dependency | [C1061](Yin_C_A1061_v1.md#what-stable-finiteness-forces) | Equality of the two output subspaces and existence of a joint limit in the stably finite summand. |
| dependency | [AP18 density](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Strong approximation inside a unit ball and its selfadjoint part. |
| dependency | [Projection facts](#sources-and-scope) | AP18 on central support, comparison of projections, finiteness and extension of partial isometries. |
| review | [R1021](../audits/reviews/Yin_R_A1021_v1.md#finding) | The exact supremum for all vectors and sequences, scalar criterion, coefficient approximation, projection facts and all inputs. |
