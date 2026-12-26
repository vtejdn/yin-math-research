---
author: Yin
---

# Simultaneous logarithmic divergence for coefficients of three ordinary left fractions

A delegated researcher obtained these tests for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
They apply to the [three fractions of C1960](Yin_C_A1960_v1.md#statement) even when their smallest supporting groups coincide with the ambient group.
At least one numerator and a denominator of a different fraction must have a divergent logarithm **as a single column**, for every choice of representations of those two fractions.
A quantitative version compares that column with the coefficients of the third fraction.
A separate argument by similarity rules out six entries drawn from one additive translate of the basis of a torsion-free group ring, even with repetitions.

## Statement

### Setting

Use a finite von Neumann algebra \(M\) with a faithful normal tracial state \(\tau\), its affiliated algebra \(U=L^0(M)\) with closed sums and products, and the [logarithmic ring of C1959](Yin_C_A1959_v1.md#a-necessary-condition-on-finite-rows)
\[
                     \mathcal L=\{x\in U:\tau\log^+|x|<\infty\}.
\]
An affiliated unit belongs to \(\mathcal L^\times\) exactly when its absolute logarithmic integral is finite, by polar decomposition and inversion.
Suppose
\[
  P Q=\gamma^{-1} Q P,\qquad \gamma>1,\qquad
  X_1=P,\quad X_2=Q,\quad X_3=\nu(PQ)^{-1},\qquad \nu\in\mathbb C^\times
                                                               \tag{1}
\]
for affiliated units \(P,Q\).
The scalar \(\nu\) allows the three fractions to be rescaled independently.
All three pairs commute up to \(\gamma\) or \(\gamma^{-1}\), as follows by commuting the factors in (1).

The group case uses \(M=\mathcal N(G)\) with left convolution and the group trace, \(\gamma>1\) rational, \(\nu=1\) and
\[
                  X_i=a_i^{-1}b_i,\qquad
             a_i,b_i\in\mathbb ZG\ \text{injective}.                \tag{2}
\]
An ordinary left fraction for \(PQ\) gives the one in (2) for \(X_3\) by exchanging the two entries.
For the tests one may use any \(a_i,b_i\in M\cap U^\times\) satisfying (2) with the coefficient condition relaxed accordingly.

### Conclusions

For every pair in (1) there is one open half-plane in the exponent lattice with the obstruction (3) below.
In particular one fixed ordered pair \(i\ne j\) forces divergence of the negative logarithm on every finite nonempty stack of coefficients of the roles \(b_i,a_j\), allowing different representations.
With \(H_T\) as defined below the sum of the six overlaps in (4) has lower limit at least \(\log\gamma\).
In the common denominator case the three differences in (8) cannot all be units in the logarithmic ring.
For a torsion-free group this excludes all six coefficients in a single additive translate of nonzero scalar multiples of group elements, including the full supporting group examples below.

## Argument

### One open half-plane for every finite relation

For \(v=(r,s)\in\mathbb Z^2\) put \(W_v=P^r Q^s\).
There is a unit vector \(u\in\mathbb R^2\) with
\[
                    1\notin \sum_{u\cdot v>0}\mathcal L W_v,        \tag{3}
\]
where sums of modules use finite sums.
For this same \(u\), take any finite collection of relations \(\sum_v c_v W_v=0\) with coefficients in \(\mathcal L\).
In each relation keep the coefficient at the unique minimum of \(u\cdot v\) on its nonzero terms, when that minimum is unique.
Every such coefficient belongs to the right side of (3), by multiplying the relation on the right by the inverse of the minimizing monomial and using (1).
In particular, if the column of the selected coefficients is injective, its modulus has divergent negative logarithmic integral.

To prove (3), suppose that for every direction \(w\) there is a relation expressing \(1\) with all \(w\cdot v>0\).
Each finite relation works on an open neighborhood with all these inner products bounded below by a positive constant.
Compactness gives finitely many relations and constants \(\delta>0,\ K>0\) such that at every \(w\) one relation uses only \(w\cdot v\ge\delta,\ |v|\le K\), in the Euclidean norm.
For \(p\in\mathbb Z^2\) with \(|p|>K^2/(2\delta)\), use \(w=-p/|p|\) and multiply the relation on the right by \(W_p\).
All resulting indices satisfy
\[
                 |p+v|^2\le |p|^2-2\delta |p|+K^2<|p|^2 .
\]
The commutation factors are nonzero scalars.
Induction on the integer \(|p|^2\) therefore gives
\[
       I=\sum_{v\in\mathbb Z^2}\mathcal L W_v
         =\sum_{|v|\le K^2/(2\delta)}\mathcal L W_v=\mathcal L D,
        \qquad D=\left(\sum_{|v|\le K^2/(2\delta)} W_v^*W_v\right)^{1/2}.
\]
Indeed \(D\) is an affiliated unit and the \(W_v D^{-1}\) on this finite list form an isometric column.
The entries of that column are bounded, and its adjoint times the column of \(W_v\)'s recovers \(D\).
Right multiplication preserves \(I\) under \(P,Q\) and both inverses.
Hence \(DPD^{-1},DQD^{-1}\in\mathcal L^\times\), contradicting the [rectangle inequality C1328 (3)](Yin_C_A1328_v1.md#statement) applied to this conjugate pair.
For the column assertion, its modulus also belongs to the module in (3) by the same isometric column argument.
Its positive logarithm is integrable since it belongs to \(\mathcal L\).
An integrable negative logarithm would therefore put \(1\) in that module.

The exponent vectors \(v_1=(1,0),v_2=(0,1),v_3=(-1,-1)\) sum to zero and span the plane.
Thus \(u\cdot v_i>0>u\cdot v_j\) for some \(i\ne j\).
From \(b_i=a_i X_i\) and \(a_j=b_j X_j^{-1}\) we see that all such numerators and denominators belong to the same module in (3).
One may stack **any finite lists** of them, including different representations for the same fraction.
If all three inner products are nonzero this includes one coefficient role from each of the three letters at once.
A zero inner product gives no selection for that letter.
No power is assumed to be an ordinary fraction.

### A comparison using the third letter

For any bounded injective column \(V\) over \(M\) put
\[
 F_V(t)=\tau\mathbf1_{(0,e^{-t})}(|V|),\qquad
 H_T(V,W)=\int_0^T\min\{F_V(s),F_W(T-s)\}\,ds .
\]
The column has width one and the trace is on that input.
For every ordered pair \(i\ne j\) let \(k\) be the remaining index.
Take \(B_{ij}\) to be the column stacking a nonempty finite list of numerators \(b_i\) and a nonempty finite list of denominators \(a_j\) in (2).
Take \(C_{ij}\) to be a nonempty finite column of
\[
 \begin{cases}
     a_k &\text{if }(i,j,k)\text{ is a cyclic permutation of }(1,2,3),\\
     b_k &\text{otherwise}.
 \end{cases}
\]
All these choices can be made independently, using different representations.
Then
\[
                \boxed{\quad
       \liminf_{T\to\infty}\sum_{i\ne j}H_T(C_{ij},B_{ij})
                                    \ \ge\ \log\gamma .\quad}        \tag{4}
\]
In particular there is one ordered pair for which **every** choice of its two columns gives \(\limsup_{T\to\infty} H_T(C_{ij},B_{ij})\ge(\log\gamma)/6\).
Otherwise one could choose six contrary instances simultaneously.
For that pair both column moduli have divergent negative logarithm, since an integrable tail on either side would give \(H_T\to0\) by dominated convergence.
This pair need not be identified with the pair selected by (3).

#### Two triangular paths

For an affiliated unit \(Y\) write \(s_T(Y)\) for the trace of \(\log|Y|\) clipped to \([-T,T]\).
For injective contractions write \(J_T(Y)=-s_T(Y)\) and
\[
                \delta_T(A,D)=J_T(A)+J_T(D)-J_T(AD).
\]
By [C1327 (2)](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws),
\[
                       0\le\delta_T(A,D)\le H_T(A,D).              \tag{5}
\]
Use either of the following triples of edge operators in traversal order, acting on the left,
\[
    \Delta_+=(X_1,X_2,(\gamma\nu)^{-1}X_3),\qquad
    \Delta_-=(X_2,X_1,\nu^{-1}X_3).
\]
For \(Y_1,Y_2,Y_3\) in either list, \(Y_3Y_2Y_1=1\) by (1).
The sum of the three \(s_T(Y)\)'s for \(\Delta_-\) minus their sum for \(\Delta_+\) tends to \(\log\gamma\).
Indeed the first two contributions cancel exactly, and clipping two translates of the same logarithmic law gives the scalar difference in the limit by bounded convergence.

For one triangle take \(Z_0=1,Z_1=Y_1,Z_2=Y_2Y_1\) and
\[
        T_l=Z_l\left(\sum_{r=0}^2 Z_r^* Z_r\right)^{-1/2}.
\]
These are injective contractions with \(\sum T_l^*T_l=1\), and each edge \(Y\) from \(l\) to \(m\) satisfies \(T_m=Y T_l\).
For this edge set
\[
 D=(T_l^* T_l+T_m^* T_m)^{1/2},\qquad A=T_lD^{-1},\qquad B=T_mD^{-1}.
\]
Thus \(A^*A+B^*B=1,\ B=Y A\).
As in the [normalized column of C1959](Yin_C_A1959_v1.md#the-three-coordinates-after-normalizing-the-coefficients),
\[
 \begin{split}
 s_T(Y)&= J_T(A)-J_T(B)+o(1)\\
       &= J_T(T_l)-J_T(T_m)+\delta_T(A,D)-\delta_T(B,D)+o(1).
 \end{split}                                                       \tag{6}
\]
For the first line \(A=(1+Y^*Y)^{-1/2}V\) for a unitary \(V\), by the isometry identity and finiteness.
In the spectral variable \(h=\log|Y|\) the two negative logarithms are \(\frac12\log(1+e^{2h})\) and \(\frac12\log(1+e^{-2h})\), after removing \(V\).
They differ from \(h_+\) and \((-h)_+\) by at most \((\log 2)/2\) and their difference is exactly \(h\).
This gives a uniformly bounded clipping error tending pointwise to zero.
The second line is the definition of the two defects.

Sum (6) on each triangle.
The vertex terms telescope, so (5) gives
\[
  \log\gamma\le\liminf_{T\to\infty}
       \left(\sum_{\Delta_-} H_T(A,D)+\sum_{\Delta_+}H_T(B,D)\right), \tag{7}
\]
where the sums range over the three edges of their triangles.

#### Passing to the original entries

For an edge \(Y=\lambda X_k\) let \(r\) be the opposite vertex.
The edge out of \(r\) is a scalar times \(X_i\), and the edge into \(r\) is a scalar times \(X_j\).
Thus the cyclic edge order is \((i,k,j)\).
This gives the cyclic \((i,j,k)\) in (4) on \(\Delta_-\) and the other three orders on \(\Delta_+\).

We use the following elementary trace comparison.
Suppose \(L\) is an injective contraction and \(E\) is a contraction with \(E^*E=1-L^* L\).
If \(V\) is a bounded injective column with \((VE)^*VE\le c^2 L^*L\), then
\[
                        F_L(t)\le F_V(t-C)
\]
for all sufficiently large \(t\) and a fixed \(C\).
Indeed on the spectral subspace \(|L|<e^{-t}\), the operator \(E\) is bounded below by \(1/2\) for large \(t\).
Its image has the same trace by polar decomposition, and \(V\) has norm at most \(2c e^{-t}\) on this image.
Choose \(C\ge0\) with \(e^C>2c\).
If the image trace were larger than \(F_V(t-C)\), the image would meet the space \(|V|\ge e^{C-t}\) nontrivially, contradicting the norm bound.

Apply this first with \(L=D,\ E=T_r,\ V=B_{ij}\).
Each \(b_i T_r\) is a bounded left multiple of \(T_l\) by the outgoing edge equation and \(b_i=a_i X_i\).
Each \(a_j T_r\) is a bounded left multiple of \(T_m\) by the incoming edge equation and \(a_j=b_j X_j^{-1}\).
This gives the required bound on the Gram matrix even for a stack of different representations.
On \(\Delta_-\) apply the comparison with \(L=A,\ E=B,\ V=C_{ij}\), since \(a_k B=\lambda b_k A\).
On \(\Delta_+\) instead use \(L=B,\ E=A,\ V=C_{ij}\) and \(b_k A=\lambda^{-1}a_k B\).

These comparisons replace the terms in (7) by the corresponding upper bounds in (4), up to \(o(1)\).
A bounded initial interval contributes \(o(1)\) since the other tail tends to zero.
For a fixed shift \(C\ge0\), replacing \(F_V(s)\) by \(F_V(s-C)\) changes the integral of the minimum by \(o(1)\) as well.
Indeed the increase tends pointwise to zero in \(s\) and is bounded by the integrable difference \(F_V(s-C)-F_V(s)\), whose integral on the positive half-line is at most \(C\).
Use \(T-s\) as variable for the other shift.
This proves (4).

### Three entries with a common denominator

Here is a separate restriction for the case where a numerator of one letter equals a denominator of another.
Suppose that \(A,B,C\in\mathcal L\cap U^\times\) and
\[
              Y=A^{-1}B,\qquad Z=A^{-1}C,\qquad
                  Y Z=q Z Y,\qquad q>0,\quad q\ne1.                \tag{8}
\]
Suppose \(B-A\in\mathcal L^\times\).
Then
\[
        C-A\in\mathcal L^\times\ \Longrightarrow\ A\in\mathcal L^\times,
    \qquad
        C-B\in\mathcal L^\times\ \Longrightarrow\ B\in\mathcal L^\times.
\]
In particular **at least one of** \(B-A,C-A,C-B\) **fails to be a unit of** \(\mathcal L\), since otherwise \(Y\in\mathcal L^\times\).
This would contradict [C1328 (3)](Yin_C_A1328_v1.md#statement) for \(Y,Z\) or \(Y^{-1},Z\) since \(\tau\min(T,|\log |Z||)=o(T)\) by bounded convergence.

Indeed set
\[
    D=(Y-1)^{-1}=(B-A)^{-1}A,\qquad
    V=(Y-1)^{-1}(Z-1)=(B-A)^{-1}(C-A).
\]
Thus \(D,V\in\mathcal L\).
Take integers \(n\) tending to \(+\infty\) for \(q<1\) and to \(-\infty\) for \(q>1\), so \(q^n\rightarrow0\).
The exact conjugates are
\[
               V_n=Y^n V Y^{-n}=q^n V+(q^n-1)D .
\]
This follows from \(Y^n Z Y^{-n}=q^n Z\) and commutation of \(D\) with \(Y\).
All \(V_n\) are in \(\mathcal L\) and converge in measure to \(-D\).
For \(z=0,1\) their shifts \(V_n-z\) have uniformly integrable positive logarithms.
For instance their singular tails above \(3t\), for \(t\ge1\), are at most the sum of those of \(V,D\) above \(t\), by restricting to the intersection of the two low spaces.
By [similarity C1504 (1)](Yin_C_A1504_v1.md#statement) and [upper semicontinuity C1504 (2)](Yin_C_A1504_v1.md#truncating-the-positive-logarithm),
\[
                \tau\log|V-z|
          =\limsup_n\tau\log|V_n-z|\le\tau\log|D+z|.                \tag{9}
\]
The full logarithms here count a kernel with infinite negative cost.
If \(C-A\in\mathcal L^\times\), then \(V\in\mathcal L^\times\).
At zero (9) gives \(D\in\mathcal L^\times\), hence \(A=(B-A)D\in\mathcal L^\times\).
If \(C-B\in\mathcal L^\times\), then \(V-1=(B-A)^{-1}(C-B)\in\mathcal L^\times\).
At one (9) gives \(D+1\in\mathcal L^\times\), so \(B=(B-A)(D+1)\in\mathcal L^\times\).

Consequently, for the pair \(i,j\) of (3), suppose both letters have a scalar choice with
\[
  b_i-z_i a_i,\ b_j-z_j a_j\in\mathcal L^\times,
         \qquad z_i,z_j\in\mathbb C^\times .
\]
Then \(\mathcal L b_i\ne\mathcal L a_j\).
Indeed equality would give \(b_i=r a_j\) for \(r\in\mathcal L^\times\), since the reverse inclusion supplies \(r^{-1}\) by cancellation.
Use \(A=z_i a_i,\ B=b_i,\ C=z_j^{-1}r b_j\) in (8).
Now \(Y=z_i^{-1}X_i,\ Z=(z_i z_j)^{-1} X_i X_j\), which satisfy (8) by (1).
Both \(B-A\) and \(C-B=z_j^{-1}r(b_j-z_j a_j)\) are units of \(\mathcal L\).
This forces \(b_i\) to be a unit of \(\mathcal L\), contradicting its membership in the module in (3).

### A test with the entire group as support

There is no solution of (1) with all six entries \(a_i,b_i\) in any one subset of \(M\cap U^\times\) whose **distinct** elements have differences in \(\mathcal L^\times\).
Repetitions are allowed.
Indeed take the pair \(i,j\) of (3).
The elements \(b_i,a_j\) belong to the same module missing \(1\), so their difference cannot be a unit of \(\mathcal L\).
Thus \(b_i=a_j\).
Set
\[
                   A=a_i,\qquad B=b_i=a_j,\qquad C=b_j.
\]
Then \(Y=X_i=A^{-1}B,\ Z=X_i X_j=A^{-1}C\) satisfy (8) with \(q=\gamma\) or \(\gamma^{-1}\), by the commutation of \(X_i,X_j\).
Equality of any two of \(A,B,C\) would make \(Y=1,\ Z=1\) or \(Y=Z\), impossible in (8).
The three differences must therefore be units of \(\mathcal L\), the contradiction just proved.
The argument also works after separate nonzero scalar rescalings of the six entries, since (1) allows arbitrary \(\nu\).

For a torsion-free group \(G\) this excludes
\[
              a_i=p+\alpha_i s_i,\qquad b_i=p+\beta_i t_i,
       \qquad s_i,t_i\in G,\quad \alpha_i,\beta_i\in\mathbb C^\times
\]
with a common \(p\in M\), assuming all six entries are injective.
Indeed a nonzero difference is a scalar multiple of a group element or reduces, by multiplication by a unitary, to \(c-d g\) with \(g\ne e\).
The trace of \(g^n\) vanishes for every nonzero integer \(n\) by torsion-freeness.
The spectral law of \(g\) is uniform on the circle by trigonometric polynomial approximation.
The logarithm of \(|c-dz|\) is integrable there, including at a simple zero by integrability of \(\log|t|\) near zero.
No logarithmic hypothesis on \(p\) or on the individual entries is needed.

For a concrete family where the support tests cannot separate the groups, take any nontrivial finitely generated torsion-free \(G\) with a fixed finite symmetric marking.
Take \(p\in\mathbb ZG\) with support containing the ball of radius two and take \(\alpha_i=\beta_i=1\).
Choose \(s_i,t_i\) to be even powers of the same nonidentity element, outside \(\operatorname{supp}p\), with \(s_i\ne t_i\) for each \(i\).
For every such choice with injective entries, each \(X_i\) has smallest supporting subgroup \(G\).
In fact if \(X_i\) is affiliated to \(\mathcal N(H)\) for \(H\le G\), then
\[
                     a_i(X_i-1)=t_i-s_i
\]
and \(X_i-1\) is an affiliated unit by the binomial calculation.
Thus \(a_i=(t_i-s_i)(X_i-1)^{-1}\) has support in \(s_i H\cup t_i H\).
To see this directly, cut \((X_i-1)^{-1}\) on the right by its modulus projections up to increasing finite bounds over \(H\).
The resulting products lie in those two cosets and converge to \(a_i\) in trace square norm since \(a_i\) is bounded.
The radius-two ball can meet at most two left cosets only if \([G:H]\le2\).
Indeed the graph of left multiplication by the marking on \(G/H\) is connected and any connected graph with at least three vertices has at least three in the two-ball about every vertex.
At index two both even powers belong to \(H\), so the entire ball would lie in \(H\), which is impossible.
This proves the support assertion.
Injective examples of the entries exist by taking the coefficient of the identity strictly larger in absolute value than the sum of all the other absolute coefficients including the added label.

### Limits

These tests use the simultaneous coefficient equations on the original group.
The [free factors in C1972](Yin_C_A1972_v1.md#statement) prevent assuming any additional ordinary fractions in the generated division ring, and the [denominator selection in C1977](Yin_C_A1977_v1.md#changing-the-denominator) allows coefficients outside the group ring.
The argument for (3) uses only affiliated powers.
The common denominator in (8) is obtained in the last application from an actual equality of two original entries.
When both scalar choices above exist, the next case is a divergent column whose two entries generate distinct principal left ideals over \(\mathcal L\).
The half-plane argument alone only places both ideals in the same module missing \(1\).
It remains to exclude or realize such columns together with the other four entries satisfying (1) and (4), or deal with fractions for which an entire pencil lacks a unit of \(\mathcal L\).
The existence of a triple and both torsion-free determinant questions remain open.

## Current assessment

[Selected decision](#decision-reviewed-joint-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:51 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Setting, half-plane and joint columns, six quantitative comparisons, restrictions on common denominators and coefficient differences and the full support test as detailed below. |
| argument | [Argument](#argument) | All deductions from (3) through (9), including the triangular normalizations, passage to all representations and the examples. |
| dependency | [C1959](Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Closure of the logarithmic ring under the indicated operations and comparison with the normalized columns. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Divergent absolute logarithms of both members under scalar commutation, including after common similarity. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Upper and lower bounds on the clipped logarithmic defect in (5). |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity invariance under arbitrary affiliated units and upper semicontinuity under integrable positive logarithmic tails. |
| support | [C1960](Yin_C_A1960_v1.md#statement) | Origin of the three fractions and their normalization. |
| support | [C1972](Yin_C_A1972_v1.md#statement) | Limits of assuming extra ordinary fractions. |
| support | [C1977](Yin_C_A1977_v1.md#changing-the-denominator) | Scope of allowing subgroup division coefficients. |

### Decision reviewed-joint-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:56 |
| status | proved |
| reason | I accept the proof of the joint tests, including their quantification over different choices of representatives.
In the final comparison the restriction from C1972 is on additional ordinary fractions beyond the scalar and fractional linear possibilities there, in particular on powers.
It leaves those listed possibilities available. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Setting, half-plane and joint columns, six quantitative comparisons, restrictions on common denominators and coefficient differences and the full support test as detailed below. |
| argument | [Argument](#argument) | All deductions from (3) through (9), including the triangular normalizations, passage to all representations and the examples. |
| dependency | [C1959](Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Closure of the logarithmic ring under the indicated operations and comparison with the normalized columns. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Divergent absolute logarithms of both members under scalar commutation, including after common similarity. |
| dependency | [C1327](Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Upper and lower bounds on the clipped logarithmic defect in (5). |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Similarity invariance under arbitrary affiliated units and upper semicontinuity under integrable positive logarithmic tails. |
| support | [C1960](Yin_C_A1960_v1.md#statement) | Origin of the three fractions and their normalization. |
| support | [C1972](Yin_C_A1972_v1.md#statement) | Limits of assuming extra ordinary fractions. |
| support | [C1977](Yin_C_A1977_v1.md#changing-the-denominator) | Scope of allowing subgroup division coefficients. |
| review | [R1950](../audits/reviews/Yin_R_A1950_v1.md#finding) | Independent review of the half-plane, the six overlaps, the common denominator and full support cases and the explicit qualification of the comparison in Limits. |
