---
author: Yin
---
# Two finite section inequalities for regularized logarithms

Keeping all columns reached from a finite set of row cosets controls the regularized logarithm in both directions.
The two factors in the comparison count the starting cosets and the reached cosets.
In particular one can control the loss on a specified mass of the singular spectrum without a rank denominator, any order or an amenability assumption.
After scaling, the same comparison applies to a second Sylvester rank.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [finite section of C1438](Yin_C_A1438_v1.md#a-finite-compression-in-a-cyclic-quotient) and the [site coordinates of C1447](Yin_C_A1447_v1.md#rows-and-columns) with logarithmic compression at both ends of a matrix.

## Statement

### A whole row section

Use left convolution, regular traces summed on matrix diagonals, affiliated algebras \(U_G\) of discrete groups and
\[
           \Phi_G(X;t)=\mathrm t\log(I+tX^*X),\qquad t>0 .
\]
This can equal \(+\infty\).
Let \(K\le G\), and take an \(m\)-by-\(n\) matrix \(X\) with finitely many terms \(a_e g_e\) in each entry, with \(g_e\in G\).
Allow complex coefficients, or \(a_e\in U_K\) if \(K\) is normal.
Let \(S\) be the finite set of group displacements \(g_e\), with \(1\) added.
Choose a nonempty finite set \(P\subset K\backslash G\), write \(P S\) for the union of its right translates by \(S\), and take representatives \(u_x\) of all cosets used.
Form \(Y\) over \(U_K\) with \(m\)-by-\(n\) blocks
\[
          Y_{x,y}=\sum_{e:\,x g_e=y} u_x a_e g_e u_y^{-1},
                  \qquad x\in P,\quad y\in P S .                    \tag{1}
\]
The sum is taken in each original entry separately.
Use \(X[P]\) for the restriction of \(Y\) to \(y\in P\).
Then
\[
              |P|\,\Phi_G(X;t)\le\Phi_K(Y;t)
                                   \le |P S|\,\Phi_G(X;t).            \tag{2}
\]
Moreover
\[
  \Phi_K(X[P];t)\le\Phi_K(Y;t)\le
      \Phi_K(X[P];t)+\sum_{y\in P S\setminus P}\Phi_K(Y_{*,y};t).       \tag{3}
\]
For \(K\) normal, (1) can equivalently be indexed by the quotient, using the images of \(S\).

Suppose the terms have coefficients in the logarithmic ring, so all these matrices have finite \(L_+\).
Use \(r_X\) for regular rank, \(\mathcal P\) for the logarithmic integral omitting zero and [the partial negative logarithm \(L_{-,b}\) of C1473](Yin_C_A1473_v1.md#marked-quotients-and-the-spectral-estimate).
Then
\[
 \begin{split}
   |P|r_X\le r_Y&\le |P S|r_X,\\
   L_{-,r_Y/|P S|}(X)
        &\le L_+(X)+\tfrac12 n\log 2-\frac{\mathcal P_K(Y)}{|P S|}.
 \end{split}                                                         \tag{4}
\]
The bound permits infinite negative logarithms on the section.

### A second rank

Let \(a_i>0\) tend to infinity along an ultrafilter \(\omega\).
In a sequence of group affiliated algebras, take the ring of sequences \(z=(z_i)\) with finite positive logarithm at each site and \(L_+(z_i)/a_i\to0\) along \(\omega\).
On matrices of each fixed size over this ring put
\[
        h(Z)=\lim_\omega\frac{\Phi_{G_i}(Z_i;e^{2a_i})}{2a_i},
                  \qquad s(Z)=\lim_\omega r_{Z_i}.
\]
These are normalized Sylvester matrix ranks with \(h\le s\).
They need not be faithful.
If \(L_-(Z_i)/a_i\to0\) along \(\omega\), then \(h(Z)=s(Z)\).

Suppose for (1) that the sizes and the numbers of terms are uniformly bounded, all the displayed coefficients have \(L_+=o_\omega(a_i)\) and finite positive logarithms, and all coset patterns used are fixed along \(\omega\), up to a fixed identification of the finite lists.
The groups, subgroups, displacements and representatives may vary.
For \(f=h,s\) one has
\[
     |P| f(X)-n|P S\setminus P|\ \le\ f(X[P])\ \le\ |P S| f(X).        \tag{5}
\]
One may compute \(f\) on the section in the subgroup or the group.
In particular (5) holds on every fixed finite configuration used for [the moving cyclic quotients of C1438](Yin_C_A1438_v1.md#boxes-in-the-ordered-image) when the positive logarithms satisfy this growth condition.

## Argument

### Bounded sections

First take bounded coefficients.
The row sites selected are \(\ell^2(u_x^{-1}K)\) in each row type for \(x\in P\), and the column sites are \(\ell^2(u_y^{-1}K)\) for \(y\in P S\).
For a displacement \(g_e\), a column contributing to a selected row lies in the column coset indexed by \(xg_e\).
With bounded coefficients over the normal subgroup the same holds since the displacement may be left multiplied by elements of \(K\).
In fact \(u_x a_e u_x^{-1}\in\mathcal N(K)\) in that case, and the block after moving the sites to \(K\) by left translation is precisely the one in (1).
The scalar case uses only \(u_x g_e u_y^{-1}\in K\) for the indicated pair.

Write \(E\) for the row projection and \(F\) for the column projection on these sites, so \(EX=EXF\).
After the translations \(Y\) represents this section.
For a matrix operator over \(K\) on the selected sites, its trace is the sum of the diagonal entries at the vectors \(\delta_{u_x^{-1}}\) or \(\delta_{u_y^{-1}}\) in the respective types.
For a global convolution matrix each such diagonal in a given type is the same by right translation.

For the lower bound compress \(I+tXX^*\) to the row sites.
The logarithm of the compression dominates the compression of the logarithm.
This is the operator Jensen inequality for the negative logarithm, as in [Hansen and Pedersen, Theorem 2.1(ii), p. 3](../literature/pdf/HP03--arxiv-v1.pdf#page=3), using the two complementary projections and restricting to the first summand.
Indeed the inverse of the compression of a strictly positive bounded operator \(H\) with bounded inverse is at most the compression of \(H^{-1}\), by the Schur complement on the complementary subspace.
Apply this also to \(H+v I\) and integrate the resolvent formula
\[
                \log H=\int_0^\infty
                    \big((1+v)^{-1}I-(H+v I)^{-1}\big)\,dv .
\]
The integral converges in norm by the spectral bounds.
The compressed operator in question is \(I+tYY^*\) in the selected coordinates.
Taking diagonal sums as above proves the first inequality of (2), using polar decomposition for the two Gram matrices.

For the upper bound use \(X^*E X\le X^*X\) on the column space.
The logarithm preserves the order after adding the identity and scaling by \(t\), by the same resolvent formula and reversal of order under inversion.
The smaller logarithm is supported on \(F\) and there equals the logarithm for \(Y^*Y\).
Taking the diagonal sum on the column sites proves the second inequality of (2).

### Affiliated coefficients and the negative logarithm

Use the row projections \(E_j\) over \(K\) of [C1471](Yin_C_A1471_v2.md#equal-levels-with-arbitrary-affiliated-coefficients) to make all coefficients of \(E_j X\) bounded.
Their trace defects tend to zero.
For normal \(K\) the section (1) is then multiplied on its rows by the projections \(u_x E_j u_x^{-1}\), again over \(K\) with sum of defects tending to zero.
For any of these compressions, tails at every positive threshold are bounded above by the original tails and below by those tails minus the defect.
By the tail integral and Fatou's lemma as in C1471, \(\Phi\) therefore converges to the original \(\Phi\), even at infinity.
This proves (2).
For bounded coefficients (3) follows by adding the positive row Gram matrices of the column blocks and using [the trace logarithm inequality of C1425](Yin_C_A1425_v1.md#regularized-logarithms-of-affiliated-matrices).
The same projection limit applies to every block, proving (3).

Under the logarithmic hypothesis, division of (2) by \(\log t\) and passage to infinity give the rank inequalities by C1425.
For \(u\ge0\) put \(F_Z(u)=\tfrac12\Phi(Z;e^{2u})\) and
\[
            H_Z(u)=\int_{(0,\infty)}(u+\log s)_+\,d\mu_{|Z|}(s).
\]
Here the spectral measure uses the sum trace and \(0\le F_Z-H_Z\le \tfrac12 r_Z\log 2\).
Writing \(n_Z(s)\) for the trace of the spectral tail strictly above \(s\), integration gives
\[
     H_Z(u)=L_+(Z)+\int_0^u n_Z(e^{-v})\,dv,\qquad
     L_{-,b}(Z)=L_+(Z)+\sup_{u\ge0}\big(bu-H_Z(u)\big)
                                      \quad(0\le b\le r_Z).
\]
Indeed \(b-n_Z(e^{-v})\) is nonincreasing, so the supremum of its initial integrals is the integral of its positive part.
Now \(F_X(u)\ge F_Y(u)/|P S|\) by (2), and
\(F_Y(u)\ge r_Y u+\mathcal P_K(Y)\) pointwise after integration.
Substituting in the supremum proves (4).

### Verification of the Sylvester axioms

The positive logarithm condition on sequences is closed under the ring operations and passes to all fixed matrices by [the tail estimates of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
The bounds
\[
       a_i r_{Z_i}-L_-(Z_i)\ \le\ F_{Z_i}(a_i)
                    \ \le\ a_i r_{Z_i}+L_+(Z_i)+\tfrac12 r_{Z_i}\log 2
\]
give existence of the finite limit, domination and the stated equality case.
The ordinary rank \(s\) satisfies the axioms by taking limits.
For \(h\) the value on the identity and block diagonal additivity are immediate.

For compatible logarithmic matrices \(A,B\) we have
\[
                     \Phi(AB;t)\le\Phi(A;t)+\Phi(B;1).
\]
To see this put \(C=(I+tAA^*)^{-1/2}\).
Then \(C\sqrt t A\) is a contraction by polar decomposition.
The congruence by \(C\) sends \(I+tABB^*A^*\) to a positive matrix at most
\(I+(C\sqrt t A)BB^*(C\sqrt t A)^*\).
Its logarithmic trace is at most \(\Phi(B;1)\) by polar decomposition and the positive comparison of C1425.
The congruence on the left subtracts \(\Phi(A;t)\) by [logarithmic multiplicativity in C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), since \(C\) is a logarithmic unit.
The same inequality on adjoints exchanges the roles.
Since \(\Phi(Z_i;1)/(2a_i)\to0\) along the ultrafilter for matrices in use, the product axiom follows.

Finally for a block upper triangular matrix \(Z\) with rectangular diagonal blocks \(A,D\), one has \(\Phi(Z;t)\ge\Phi(A;t)+\Phi(D;t)\).
This is [C1425, (5)](Yin_C_A1425_v1.md#levels-and-ordered-cosets) with subgroup the whole group, using the lower constant level on the first row and column types and the higher one on the rest.
The diagonal terms alone remain at equality.
This proves the last rank axiom.

In (1) with a varying group, conjugation by group lifts and the finite matrix assembly preserve the positive logarithm bound.
Use (2) and (3) at \(t=e^{2a_i}\), then divide by \(2a_i\) and take the limit.
Each discarded block column contributes at most \(n\), giving (5) for \(h\).
For \(s\) use the ordinary rank limit of (2) and (3) first at each site and then take ultralimits.
Spectral calculus on subgroups has the same trace by the decomposition into right cosets.
In a cyclic quotient the representatives in (1) at \(a,b\) give \(g_a X_{b-a}g_b^{-1}\), so these are the precise sections of C1438.

## Current assessment

[Selected decision](#decision-reviewed-scaled-sections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:30 |
| status | open |
| reason | The section and scaled-rank comparisons await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided finite section bounds on regularized logarithms, a partial loss estimate and the compression law for logarithmically scaled ranks. |
| argument | [Argument](#argument) | Row compression of the logarithm, column comparison before tracing, spectral truncations, a supremum formula and verification of the rank axioms. |
| dependency | [C1471 v2](Yin_C_A1471_v2.md#decision-reviewed-projected-comparison) | Row projections for coefficients without integrability, and convergence of the regularized logarithm. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Positive comparison, trace logarithm of a sum, rank limit and block triangular comparison. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithms under matrix sums and products. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity under congruence. |
| support | [C1473](Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) | Partial negative logarithm convention. |
| support | [C1438](Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Finite section convention for moving cyclic quotients. |
| support | [C1447](Yin_C_A1447_v1.md#decision-reviewed-window-increments) | Row site convention in the scalar coefficient case. |

### Decision reviewed-scaled-sections

| Field | Value |
| --- | --- |
| date | 2026-12-23T20:34 |
| status | proved |
| reason | I accept the proof after R1431. The row and column traces give both constants without any order. The same estimates survive the logarithmic scaling and give the cyclic section inequalities. I checked the operator Jensen attribution in HP03. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided finite section bounds on regularized logarithms, a partial loss estimate and the compression law for logarithmically scaled ranks. |
| argument | [Argument](#argument) | Row compression of the logarithm, column comparison before tracing, spectral truncations, a supremum formula and verification of the rank axioms. |
| dependency | [C1471 v2](Yin_C_A1471_v2.md#decision-reviewed-projected-comparison) | Row projections for coefficients without integrability, and convergence of the regularized logarithm. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Positive comparison, trace logarithm of a sum, rank limit and block triangular comparison. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithms under matrix sums and products. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring and multiplicativity under congruence. |
| support | [C1473](Yin_C_A1473_v1.md#decision-reviewed-nearby-kernel-tests) | Partial negative logarithm convention. |
| support | [C1438](Yin_C_A1438_v1.md#decision-reviewed-moving-corners) | Finite section convention for moving cyclic quotients. |
| support | [C1447](Yin_C_A1447_v1.md#decision-reviewed-window-increments) | Row site convention in the scalar coefficient case. |
| support | [HP03, Theorem 2.1(ii)](../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Operator Jensen inequality for the bounded row compression, proved directly here by resolvents. |
| review | [R1431](../audits/reviews/Yin_R_A1431_v1.md#finding) | Independent inspection of both section bounds, the loss estimate, the scaled ranks and the stated cyclic configuration scope. |
