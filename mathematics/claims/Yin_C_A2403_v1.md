---
author: Yin
---

# Extreme ranks and finite matrix levels with both orientations of a letter

The analytic realization in [C2402](Yin_C_A2402_v1.md#statement) allows us to ask for a rank on the whole algebra of star polynomials.
Now a loop contributes both a letter and its inverse.
On 29 December 2026 UTC I tested this change for [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) on [S116](../strategies/Yin_S_A0116.md#route).
In one part of the proof adding a new variable can cost no dimension.
If this happens, the next cost must be zero or at least two.

## Statement

### Two rings with the same ranks on a rational chart

Use \(J,\mu,U,T\) and the factorial models of [C2402](Yin_C_A2402_v1.md#the-model).
Put
\[
  R=\mathbb C\langle u,u^{-1},x,y\rangle,\qquad
  H=\mathbb C F(u,v,w),
\]
where the only relations displayed implicitly in the first ring are the two inverse relations for \(u\), and the second ring is the group algebra on three free generators.
Use \(u^*=u^{-1}\), \(x^*=y\) on \(R\) and the group involution on \(H\), both conjugating scalars.
Use the ranks of
\[
 \begin{split}
 R&:\quad (u,x,y)\mapsto (U,T,T^*),\\
 H&:\quad (u,v,w)\mapsto(U,Y,Z)
      =\big(U,\gamma(\operatorname{Re}T),\gamma(\operatorname{Im}T)\big),\\
 \gamma(a)&=(1+\mathrm i a)(1-\mathrm i a)^{-1},\qquad
 \eta(t)=\frac{1}{\mathrm i}(t-1)(t+1)^{-1}.
 \end{split}
 \tag{1}
\]
Thus \(\eta(Y)+\mathrm i\eta(Z)=T\).
For a matrix \(M\) on either ring denote this normalized Sylvester rank by \(r_\mu(M)\) and put \(g_j=r_{\delta_j}\), \(g=g_\infty\) on the ring in question.

1. For both rings \(g\) is the greatest rank and is integral.
   On \(H\) it is the ordinary free group trace rank.
   All \(g_j\) are integral.
   Every \(r_\mu\) is extreme among **all** normalized Sylvester ranks.
   It is a division point exactly for a point mass.
2. On each ring \(\mu\mapsto r_\mu\) is a topological embedding in the pointwise topology.
   Each matrix value is the minimum of finitely many affine functions with integer coefficients in finitely many initial masses.
   The same representations give weak star continuous embeddings into the extreme tracial states of the respective universal \(C^*\)-algebras, with the generator bound of C2402 for \(R\).
3. For every integer \(q\ge1\),
   \[
        \mu\{j\ge q+2\}=1
         \quad\Longrightarrow\quad
        r_\mu(M)=g(M)\quad\text{for all }M\text{ with }g(M)\le q.
   \tag{2}
   \]
   In particular the ranks for such measures are faithful.
   The estimate \(q+2\) is sufficient, without an assertion of optimality.
   At every fixed \(q\), even agreement on these matrices leaves a compact space of extreme ranks parametrized by all probabilities on the indicated tail.
   These conclusions for \(H\) concern ranks from the traces in (1), which need not be the free group trace.

### A bound for the pencil itself

For a square matrix of any size \(l\) over \(R\) of the form
\[
                        L=P(u)+Qx+D y ,
 \tag{3}
\]
where \(P\) is Laurent polynomial and \(Q,D\) are constant, assume \(g(L)=l\).
If \(P\) has nullity \(n\) over \(\mathbb C(u)\), then \(g_j(L)=l\) for every \(j\ge n+2\).

## Argument

### Greatest ranks and the two charts

By [C2402](Yin_C_A2402_v1.md#continuity-through-the-last-loop), \(g\) on \(R\) is given by the free circular model with the stated scale and a free Haar \(U\).
The two polynomial letters are an invertible linear change from two semicircular letters.
By [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) this gives the greatest rank with the Laurent coefficient rank fixed.
This coefficient rank is itself greatest, by diagonal reduction over the one-variable Laurent polynomial ring.
To see that no competitor with smaller coefficient rank can do better, use [C982](Yin_C_A0982_v1.md#the-extension) over scalars.
The greatest coproduct rank with the two given restrictions is monotone in both.
On the polynomial factor the two semicirculars already give the greatest rank by C977 with scalar coefficients.
Hence \(g\) on \(R\) is greatest, and integral by the same results.
It is faithful, since as a bare ring \(R\) embeds in \(H\) using \(v,w\) for the two polynomial letters by reduced words, and the group trace gives a faithful rank there.

For any finite list of elements of rank one, the ranks extending a given rank across their inverses are unique and exist, by [the border argument of C2398](Yin_C_A2398_v1.md#rank-conventions-and-one-loop).
Every matrix on that localization has rank computed by a polynomial border minus its pivot size.
Comparison, convex mixtures and identities of ranks pass through common full pivots.
In particular, extremality passes in both directions between a rank and its extension.
In a decomposition of a restriction all the pivots are still full in each component, and in the opposite direction uniqueness applies.

Write \(a=(x+y)/2,\ c=(x-y)/(2\mathrm i)\).
Invert \(1\pm \mathrm i a,1\pm \mathrm i c\) on the first ring and \(1+v,1+w\) on the second.
The resulting rings are isomorphic by \(\gamma,\eta\) in (1), since \(1+\gamma(a)=2(1-\mathrm i a)^{-1}\) and \(1\pm\mathrm i\eta(v)\) equal \(2v(1+v)^{-1}\) and \(2(1+v)^{-1}\) respectively.
All these denominators are invertible in (1).
The free group trace gives the greatest rank on \(H\) by C977 with scalar coefficients, and its denominators have full rank, since each free generator is Haar.
This rank extends across the isomorphism.
Comparing on \(R\) with its greatest rank, then back on \(H\), proves that \(g\) on \(H\) equals that greatest rank.

The tracial states for \(H\) vary continuously because (1) uses continuous functional calculus on a fixed bounded interval.
The two triples generate the same von Neumann algebra, by the bounded inverse formulas.
Thus the same factoriality and tracial extremality conclusions hold as in C2402.
The Hankel values there are read on \(H\) by borders and recover the probabilities on either ring.
In particular both trace maps are embeddings by compactness.
All rank statements other than (2) will also transfer by borders once proved on \(R\).

### The two ends of a trial

Consider (3) at a finite point mass.
In the model without the last loop the commuting vertex variables are \(u,v_1,\ldots,v_j\), algebraically independent, and
\[
           x=\lambda\sum_{b=1}^j s_b,\qquad
           y=\lambda\sum_{b=1}^j s_b^{-1},
           \qquad\lambda=(4\sqrt j)^{-1}.
\]
All ranks there on \(R\) are the greatest compatible graph ranks at these expressions by [C2400](Yin_C_A2400_v1.md#a-consequence-for-graphs), in particular integral.
Absorb \(\lambda\) temporarily into \(Q,D\), writing \(Q_0=\lambda Q,D_0=\lambda D\).

Take the original input \(z\) full on an identity leaf.
On loop \(b\) use the pair of inputs \(p_b,r_b\) with constraints
\[
                       p_b=z,\qquad s_b r_b=z.
\]
Use the output \(P z+\sum_b (Q_0 s_b p_b+D_0 r_b)\).
The pivot blocks on these added inputs are invertible.
Thus the defect of (3) is the same as the defect of this incidence matrix.
For a rational trial \(V_b\le\mathbb C(t)^{2l}\) the two contributions to the vertex join are the subspaces
\[
    (Q_0 p,0,r)\quad ((p,r)\in V_b(u)),\qquad
    (D_0 r,p,0)\quad ((p,r)\in V_b(v_b)),
 \tag{4}
\]
where the second and third slots are the private constraint outputs for loop \(b\).
They are added to the image of \(z\mapsto(Pz,(-z,-z)_b)\).
Use ordinary dimensions over the joint rational function field.
The defect is the maximum of \(l+\sum_b\dim V_b\) minus the dimension of this entire sum, by the two graph formulas of C2400 with the leaf full.
There is a largest maximizing family by supermodularity.
Permuting \(v_b\) and the corresponding loops preserves the problem, so all its trials are the same \(V\).

Write \(A,B\) for the two projections of \(V\), and \(A_0,B_0\) for the horizontal and vertical kernels, so \(A_0=\{p:(p,0)\in V\}\) and \(B_0=\{r:(0,r)\in V\}\).
The common quotient dimension
\[
          e=\dim A-\dim A_0=\dim B-\dim B_0
            =\dim A+\dim B-\dim V
\]
comes from the isomorphism \(A/A_0\to B/B_0\) defined by \(V\).
Choose rational linear maps \(F:B\to A,\ G:A\to B\) with \((F r,r),(p,Gp)\in V\), of rank \(e\) each.
These are lifts via fixed complements in the projections and can be extended to the full input with the same ranks.

Put
\[
 \begin{split}
      Y_j&=B(u)\cap\bigcap_{b\le j} A(v_b),\\
      Z_j&=Q_0 A_0(u)+\sum_{b\le j}D_0 B_0(v_b),\\
      P_j&=P+j Q_0 F(u)+\sum_{b\le j}D_0 G(v_b).
 \end{split}
\]
For this common trial the defect is
\[
                 \dim Y_j-\dim(P_jY_j+Z_j)-j e .
 \tag{5}
\]
Indeed the images in the two constraint outputs of all loops in (4) together have dimension \(j(\dim A+\dim B)\), with remaining output \(Z_j\) on their kernel.
The leaf input can meet those constraints precisely on \(Y_j\), and after cancellation its residual output there is \(P_j z\) modulo \(Z_j\).
This gives (5) by subtracting the join dimension.

Suppose \(e>0\).
Specialize all \(v_b\) to one indeterminate \(v\) independent of \(u\).
The trial dimensions stay fixed and the dimension of the original concatenation (4) with the leaf image can only decrease by specialization, since its columns use rational bases in one variable at a time.
Formula (5) still applies to these specialized data.
Now \(P_j\) differs from \(P\) by rank at most \(2e\).
Thus the original defect is at most \(n+2e-j e\), nonpositive for \(j\ge n+2\).

### Two successive equalities or a double drop

It remains to consider \(e=0\), so \(A_0=A,\ B_0=B,\ P_j=P\).
Use the same \(A,B,Q_0,D_0\) for the first \(m\) conditions and put
\[
           f_m=\dim Y_m-\dim(PY_m+Z_m)
                \qquad(0\le m\le j),
\]
with \(Y_0=B(u),\ Z_0=Q_0 A(u)\).
The integers \(f_m\) are nonincreasing, starting at most at \(n\).
Indeed shrinking \(Y_m\) with \(Z_m\) fixed decreases \(f_m\) by the dimension lost from \(Y_m\cap P^{-1}Z_m\), and enlarging \(Z_m\) cannot increase \(f_m\).

Suppose \(f_{m+1}=f_m\) and there is room for another step.
Write \(Y=Y_m,\ Z=Z_m,\ K=Y\cap P^{-1}Z\) and take the next two independent arguments \(a,b\).
Use scalar extensions throughout.
Set
\[
             Y_a'=Y\cap A(a),\qquad Z_a'=D_0 B(a)
\]
and likewise for \(b\).
For either one alone, equality implies \(K\subseteq Y_a'\) and \(Z_a'\subseteq P Y_a'+Z\).
Identify \(Y/K\) with \((P Y+Z)/Z\) via \(P\).
Let \(E_a=Y_a'/K\), and let \(L_a\) be the subspace corresponding to \((Z_a'+Z)/Z\).
Thus \(L_a\subseteq E_a\), and likewise \(L_b\subseteq E_b\).
The loss from \(f_m\) to \(f_{m+2}\) is exactly the dimension of the image of
\[
                      L_a+L_b\quad\text{modulo }E_a\cap E_b .
\]
Indeed the two domain restrictions together preserve \(K\), and the rest of the loss comes from enlarging the output.
The two images of \(L_a,L_b\) in this quotient have zero intersection, since \(L_a\subseteq E_a\), \(L_b\subseteq E_b\).
Their dimensions agree by interchange of the two arguments.
This proves that a zero drop is followed by a zero or by a drop of at least two.

Suppose two successive drops are zero.
Put \(A_{\rm c}=A\cap\mathbb C^l\) and let \(B_{\rm s}\) be the smallest complex subspace whose scalar extension contains \(B\).
Then
\[
 \begin{split}
 K&\subseteq Y\cap\operatorname{span} A_{\rm c}=Y',\\
 D_0 B_{\rm s}&\subseteq P Y'+Z.
 \end{split}
 \tag{6}
\]
For the first inclusion use \(K\subseteq A(a)\), with \(K\) defined over the old field.
Apply polynomial rows defining \(A\) and compare coefficients of the independent \(a\).
Their coefficient rows at all powers define \(A_{\rm c}\).
For the second, \(Y_a'\cap P^{-1}(Z+Z_a')\) is contained in \(A(b)\) by the second equality.
It too is therefore contained in the span of \(A_{\rm c}\).
Since \(Z_a'\subseteq P Y_a'+Z\), we have \(D_0 B(a)\subseteq P Y'+Z\).
This last target is defined over the old field, so compare coefficients of polynomial spanning columns of \(B(a)\), after clearing denominators.
Those constant columns span \(B_{\rm s}\), proving (6).

Consequently replacing \(Y\) by \(Y'\) and \(Z\) by
\[
                        Z'=Q_0 A(u)+D_0\operatorname{span} B_{\rm s}
\]
does not change \(f_m\).
The first replacement keeps \(K\) and the second adds nothing modulo \(P Y'+Z\).
These new spaces are defined already over \(\mathbb C(u)\).
If \(f_m>0\), then
\[
                         \dim(Y'\cap P^{-1}Z')>\dim Z' .
\]
Compute \(g\) in its division stalk as in [C2398](Yin_C_A2398_v1.md#rank-conventions-and-one-loop).
The field \(\mathbb C(u)\) embeds there and elimination preserves the indicated dimensions on extending to right spans.
The subspace on the left lies in the span of \(A_{\rm c}\) and in that of \(B_{\rm s}\).
These constant spans are invariant under entrywise left multiplication by \(x\) and \(y\).
Therefore the \(Qx\) and \(D y\) terms send it into the span of \(Z'\), since the scale is nonzero.
The \(P\) term does too, contradicting fullness of (3).

If \(f_j>0\), two consecutive zero drops are now impossible.
Each zero drop other than a possible final one pairs with a subsequent drop of at least two.
The total decrease is at least \(j-1\).
This is incompatible with \(f_0\le n\) when \(j\ge n+1\).
Together with (5) this proves the pencil assertion.

### Passing to arbitrary matrices of low rank

For either ring a full square of size \(h\) for \(g\) reduces to (3) by adding auxiliary variables with invertible pivots.
In \(H\) first write every group generator using the chart (1).
Evaluate the words on input vectors from right to left, using separate coordinates and defining rows for the intervening results.
For a factor \((1\pm\mathrm i a)^{-1}\), for example, use the row \((1\pm\mathrm i a)z'-z=0\) for output \(z'\) on input \(z\).
The analogous construction works for \(c\), and the other factors are linear combinations of \(1,x,y\) or single powers of \(u\).
Use linear combinations only at the final outputs or insert identity pivots for intermediate sums.
Thus each entry is of the form required by (3), and on the auxiliary coordinates one has a triangular pivot block invertible at all the indicated models and still invertible over \(\mathbb C(u)\) at \(x=y=0\).
The same construction needs only identity pivots on \(R\).
The enlarged square is full at \(g\), and its constant part has nullity at most \(h\).
The pencil assertion proves (2) for full squares and point masses.

For \(g(M)=h\le q\), a full square submatrix of size \(h\) exists by selecting columns and rows over the division stalk.
Thus \(g_j(M)\ge h\) on the indicated tail, and the reverse holds by maximality.
For mixtures use [C2402, (2)](Yin_C_A2402_v1.md#from-the-tracial-spectrum-to-the-rank-spectrum) on \(R\), and on \(H\) apply that inequality to a common border on \(R\) with all pivot sizes fixed.
This proves (2), including faithfulness because \(g\) is faithful on nonzero elements.

### Which extension realizes the star rank?

Work on \(R\) with \(x\) inverted.
All these ranks extend since \(T\) has full rank by C2402.
Put \(b=x^{-1}u x,\ h=y x\).
The resulting ring has the presentation
\[
           B_0=\mathbb C\langle u,u^{-1},b,b^{-1},h\rangle,\qquad
           \text{adjoin } x,x^{-1}\text{ with }u x=x b.
\]
There are only the displayed inverse relations in \(B_0\).
The inverse change uses \(y=h x^{-1}\).
In the vertex of the outer loop of C2402 the three letters \(u,b,h\) have values
\[
                           U,\quad X^{-1} U X,\quad X^* X .
\]
This follows from \(T=W X\) and \(UW=WU\).
Write \(\sigma_j\) for their ranks in \(B_j\), so the vertex rank is \(\sigma=\sum_j\mu_j\sigma_j\).
On \(u,b\) these coincide with the corresponding restrictions in [C2398](Yin_C_A2398_v1.md#a-common-two-letter-vertex), by the marginal rank calculation in C2402 and uniqueness across \(x^{-1}\).
Thus \(\sigma\) dominates evaluation at a commuting independent pair on the indicated two polynomial variables.

We will prove that the actual rank on this loop is its greatest extension of \(\sigma\).
For an arbitrary matrix, adding auxiliary coordinates as before gives a rectangular pencil
\[
                          A(xI_d)+D
\]
with \(p\) rows and \(d\) columns, \(A,D\) over \(B_0\).
For an \(x^{-1}\) step use \(xz'-z=0\).
All rank shifts are common since \(x\) is a unit.
In the model multiply the pencil on the right by the diagonal copy of \(X^{-1}\).
Use [C981](Yin_C_A0981_v1.md#statement) for the resulting pencil in \(W\) with affiliated vertex coefficients.
Its rank is
\[
       \inf_V\left\{d-\mathbb E\dim V+\sum_j \mu_j L_j(V)\right\},
       \quad L_j(V)=\operatorname{rk}_{B_j}
         \big([\,A_j\quad D_j X_j^{-1}\,]\operatorname{diag}(F,F)\big).
 \tag{7}
\]
Here \(A_j,D_j\) are the vertex evaluations, \(F\) is projection onto \(V(U)\), and \(V\) varies over measurable subspaces in \(d\) coordinates.
Only the trial \(V\) must be common to all indices.

### Descent with arbitrary coefficients in the loop

First take finite support of \(\mu\).
Use one fixed presentation
\[
           [\,A\quad D x^{-1}\,]=M_0+M_1 L^{-1}M_2
 \tag{8}
\]
over \(R\) after writing the vertex coefficients in \(u,x,y\).
In this display the expression is to be evaluated on the inner model \(x=X_j,\ y=X_j^*\).
The triangular block pivot \(L\) uses only copies of \(x\) and identities on its diagonal, by the sum and product border rules or auxiliary coordinates for \(x^{-1}\).
Write \(\ell\) for its size.
At each index use the matrix
\[
          \begin{pmatrix}
             L & M_2\operatorname{diag}(F,F)\\
            -M_1 & M_0\operatorname{diag}(F,F)
          \end{pmatrix}.
 \tag{9}
\]
Its rank is \(L_j(V)+\ell\).
To express this by incidence, evaluate the polynomial entries from right to left, starting the two variable input blocks with the map \(F\).
Concretely add coordinates \(z_1',z_2'\) and equations \(z_i'-F z_i=0\) on the original variable inputs.
Only these two initial rows now use \(F\).
All other polynomial operations can be carried out by auxiliary coordinates with identity pivots.
For a stable letter step use an input on that loop with one end equated to the previous result, the other defining the new result, as in (4), reversing the ends for the inverse.
Independent steps on a loop use distinct columns in its one input block.
The free auxiliary and original columns at the vertex go on a full input leaf.

At finite \(j\) this gives exactly one join at the main vertex of fixed rational columns, fixed inclusions of the two copies of \(V(U)\), and rational images of the loop trials at \(u,v_b\).
The \(F z_i\) terms contribute their own images because no other row uses \(z_i\).
The overall rank subtracts the trial dimensions and adds constants from column counts, the leaf and the pivots.
All joint variables here have product Haar law.

At infinity use the two vertices \(C\) and the algebra of the two semicirculars, joined over scalars.
The same initial equations are placed at \(C\).
To multiply by a letter at the other vertex, copy its input to that vertex by an identity step along the tree edge, apply the letter there and copy the result back by the same edge with another column.
This is elimination with identity pivots and leaves only fixed coefficient columns and edge-trial images at that other vertex.
Equivalently one can use the leaf reduction of C983 rooted at \(C\), keeping the two initial columns on the leaf.
The trial on the scalar edge is an ordinary complex subspace.
For each fixed such subspace the cost at the semicircular vertex is a number independent of \(V\).
The cost at \(C\) is again the dimension of a join of rational images, allowing constant complex columns.
All leaf assertions follow as in C2402 by taking the leaf input full.

It follows from [C2400](Yin_C_A2400_v1.md#a-finite-problem-with-common-choices) that the joint infimum is unchanged by requiring rational \(V\).
Indeed after fixing the scalar trial at infinity, negate the sum of costs with their nonnegative weights and apply the theorem with \(k=\mathbb C\), then take the remaining infimum.
For general \(\mu\) use the bound \(0\le L_j(V)\le p\) and total variation approximation by finite supports, uniformly for the optimized costs in (7).

For rational \(V\) take polynomial basis columns \(C_1(t)\) of size \(d\times s\) in place of \(F\).
The column images over the affiliated algebra agree almost everywhere on the edge.
Since \(X_j^{-1} C_1(U)= C_1(X_j^{-1}U X_j) (X_j^{-1}I_s)\) with diagonal copies understood, (7) now gives
\[
       \inf_{C_1}
          \left\{d-s+\sum_j\mu_j
             \sigma_j([\,A C_1(u)\quad D C_1(b)\,])\right\}.
 \tag{10}
\]
This is the greatest extension by [C2398, (4)](Yin_C_A2398_v1.md#rank-conventions-and-one-loop).
Its [one-loop criterion](Yin_C_A2398_v1.md#one-loop-producing-an-extreme-extension) proves extremality, which descends to \(R\) and transfers to \(H\) as shown above.

Finally use (9) with \(C_1(u)\) in place of \(F\).
The matrix has \(\ell+p\) rows independent of the trial.
By (2) already proved on \(R\), its rank is independent of \(j\) for all \(j\ge \ell+p+2\), including infinity.
The values on all point masses are integers, bounded uniformly after subtracting the pivot by \(p\).
Thus (10) is a minimum of finitely many integer affine functions of the initial masses.
This passes through the fixed shifts and borders.
It proves continuity in the weak star topology of the parameter and hence the asserted embeddings.
A non-point mass has some tail probability strictly between zero and one, so two consecutive Hankel ranks cannot both be integral.
These values transfer by integer shifts to \(H\), proving the division assertion.

## Current assessment

[Selected decision](#decision-reviewed-star-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:10 |
| status | open |
| reason | The full star rank calculation and the bound with both orientations await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Star ranks and group ranks on three generators, extremality, piecewise affine values, embeddings and a uniform bound using pencil nullity. |
| argument | [Argument](#argument) | Charts, paired inputs, dimension drops, highest possible extension of the vertex rank and descent with independent input columns. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest ranks at the semicircular and free group models. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Tracial formula over a scalar tree, inner loops and the last loop with affiliated coefficients. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Monotonicity of the greatest extension at fixed scalar rank. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Incidence elimination and full input leaf reduction. |
| dependency | [C2398](Yin_C_A2398_v1.md#decision-reviewed-unbounded-matrix-tests) | Localization, division stalk calculation, domination on the two-letter vertex and extremality of the greatest loop extension. |
| dependency | [C2400](Yin_C_A2400_v1.md#decision-reviewed-rational-optimizers) | Measurable descent for a finite set of costs, and the graph equality on Haar variables. |
| dependency | [C2402](Yin_C_A2402_v1.md#decision-reviewed-factorial-realization) | All three conclusions and their models, including removal of the final loop at point masses. |

### Decision reviewed-star-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:17 |
| status | proved |
| reason | I accept the statements for star polynomials and the group ring with the sufficient bounds from the paired trial calculation. Optimality of the bounds is outside these statements. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Star ranks and group ranks on three generators, extremality, piecewise affine values, embeddings and a uniform bound using pencil nullity. |
| argument | [Argument](#argument) | Charts, paired inputs, dimension drops, highest possible extension of the vertex rank and descent with independent input columns. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Greatest ranks at the semicircular and free group models. |
| dependency | [C981](Yin_C_A0981_v1.md#decision-reviewed-incidence) | Tracial formula over a scalar tree, inner loops and the last loop with affiliated coefficients. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Monotonicity of the greatest extension at fixed scalar rank. |
| dependency | [C983](Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Incidence elimination and full input leaf reduction. |
| dependency | [C2398](Yin_C_A2398_v1.md#decision-reviewed-unbounded-matrix-tests) | Localization, division stalk calculation, domination on the two-letter vertex and extremality of the greatest loop extension. |
| dependency | [C2400](Yin_C_A2400_v1.md#decision-reviewed-rational-optimizers) | Measurable descent for a finite set of costs, and the graph equality on Haar variables. |
| dependency | [C2402](Yin_C_A2402_v1.md#decision-reviewed-factorial-realization) | All three conclusions and their models, including removal of the final loop at point masses. |
| review | [R2374](../audits/reviews/Yin_R_A2374_v1.md#finding) | Full independent verification on both rings, including the coupled trial, the double drop, rank transfer, continuity and extremality. |
