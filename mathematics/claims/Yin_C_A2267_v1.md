---
author: Yin
---

# Rank stability under virtually nilpotent tests of two free letters

I obtained this criterion for Yin on 29 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route), [S49](../strategies/Yin_S_A0049.md#route), [S10](../strategies/Yin_S_A0010.md#route) and [S13](../strategies/Yin_S_A0013.md#route).
It connects the exact rank problem to the rate in [C2263](Yin_C_A2263_v1.md#statement).
On the failure side one template gives exponentially many ranks in an interval of length \(O(1/L)\).
Only the two free letters are specialized to virtually nilpotent pairs, and the coefficient group stays fixed.

## Statement

### Universal questions

For each \(L\ge2\) take the pairs \(a,t\) in
\[
       G_{L,D}=G(L,2L,D),\quad D\subseteq\{L,\ldots,2L\},\qquad
       M=(4L+2)L
\]
from [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations).
Write \(F=F(a,t)\) for the free group.
Use the following scopes separately.

| Assertion | Coefficient group \(Q\) |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract), complex strong Atiyah for finitely presented torsion-free groups | The single universal finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) |
| [A0002](../tasks/Yin_T_A0002_v2.md#contract), the complex domain assertion for torsion-free amenable groups | Every finitely generated torsion-free amenable group |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), complex strong Atiyah for torsion-free groups | Every finitely generated torsion-free group |

In the last row one may equally use universal complete deletion in [A0003](../tasks/Yin_T_A0003_v3.md#contract) by [C2090 (1)](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion).

Fix an integral word matrix \(B\) with finitely many labels from \(Q\), an extra slot for \(u^d\) with \(u\in Q\) fixed, and the two letters \(a,t\) commuting with the coefficient group.
The slot may occur repeatedly.
For \(d\ge0\), let
\[
   \Delta_{L,D}(d)=
   \nu_{Q\times G_{L,D}}(B(d))-\nu_{Q\times F}(B(d))
\]
use regular kernel traces summed on the diagonal.
There is an unconditional bound
\[
                 0\le \Delta_{L,D}(d)\le K/(L+1)                     \tag{1}
\]
with \(K\) depending only on the format, even if all the coefficient group labels vary.

In each row the assertion on the left is equivalent to each of the following properties for the groups on the right and every such matrix.

1. For all sufficiently large \(L\), the difference is zero for every \(D,d\).
2. For \(D=\{L,\ldots,2L\}\) and \(d=\lfloor\log_2 L\rfloor\) the difference is \(o(1/L)\).
3. For that same \(d\), the number of distinct nullities over all \(D\) is less than \(2^{L+1}\) for infinitely many \(L\).

In the second row it suffices to test integral **scalar squares** \(z^*z\).
The comparison \(Q\times F\) there need not be amenable.
Property 3 tests only amenable groups in this row.

### The alternative under failure

If the assertion fails, there is one \(Q\), one matrix and one constant \(h\) such that for every \(d\ge0\) the free comparison has nullity \(h\), and
\[
 \begin{split}
      p&=2^{-d-2},\qquad q=1-p,\qquad
      E_D=\{0\}\cup D\cup(-D)\pmod M,\\
      \sigma_D(p)&=p^2\sum_{\substack{r\ge1\\r\bmod M\in E_D}}q^{r-1},\\
      \Delta_{L,D}(d)&=\rho\,\sigma_D(p).                              \tag{2}
 \end{split}
\]
For matrix tests take \(\rho=1\).
In the last row one may take \(h=0\) and a square matrix.
In the amenable row one may instead take a scalar square with \(h=1/2\) and a fixed \(\rho>0\).
The matrix tests can always use positive integral Grams.

For every fixed \(d,L\) all \(2^{L+1}\) values in (2) are distinct.
For \(d=\lfloor\log_2 L\rfloor\) the full set \(D\) gives \(\sigma_D(p)\ge c/L\) for an absolute \(c>0\).
Thus the order in (1) is sharp within each failure alternative.

For a positive shift \(s\) write \(J_s(B)=\tfrac12\mathrm t\log(B^*B+s I)\).
The same equivalences hold with each difference replaced by
\[
  \lim_{s\downarrow0}
   \frac{2(J_s(B(d))_{Q\times G_{L,D}}-J_s(B(d))_{Q\times F})}{\log s}.
                                                                         \tag{3}
\]
For property 3 count the resulting distinct limits.
This concerns slopes and requires no finite logarithms at zero.

## Argument

### The uniform estimate and its consequences

The two vertex groups \(Q\times\langle a\rangle,\ Q\times\langle t\rangle\) have vanishing centered alternating products through \(2L\) over the group von Neumann algebra of \(Q\).
Indeed the centered Fourier terms have nonzero exponent, and C2266 excludes nonempty alternating products of those powers from the identity.
Use separate normality to extend from centered group rings.
The comparison over \(F\) satisfies this at every order.

Apply [C2263 (2)](Yin_C_A2263_v1.md#statement) after writing the kernel equations as a stack of rows, one algebra per row.
Introduce one variable per intermediate multiplication in the words and use a last sum with scalar coefficients.
All witnesses are uniquely determined with bounded dependence for each evaluation, so projection gives the original kernel dimension.
This proves (1) with \(K\) the total number of variables.

In the first row the product groups are recursively presented and torsion-free.
Indeed C2266 gives the uniform word test and thus the list of relators for the second factors.
They and their products with \(U\) embed in \(U\) by C413, preserving all ranks by right coset decomposition.
Thus under A0004 both ranks are integers.
In the last row integrality applies directly.

In the amenable row under A0002, the group algebra on each \(Q\times G_{L,D}\) embeds in an affiliated division ring by [the argument of C2189](Yin_C_A2189_v1.md#the-scalar-case).
The groups are amenable by C2266 and the product assumption.
Elimination therefore gives integral regular ranks, since invertible row and column transformations over this division ring preserve affiliated image dimension.
For any **fixed** coefficient choice the free comparison rank is the limit of such integers by (1), so is itself integral.
This step requires no amenability assertion about \(F\).
In each row (1) now implies property 1 as soon as \(L+1>K\).
It gives properties 2 and 3 as well.

### A marker of changing probability

Under failure in each row start with a projection \(b\) of trace \(1/2\) given by one fixed expression over \(\mathbb Q H\) for a finitely generated torsion-free group \(H\).
Here and below the rational operations take place in the affiliated ring.

* In the first row use \(H=U\) and [C1093](Yin_C_A1093_v1.md#producing-the-half-projection), allowing relative inverses in this expression.
* In the second row use the support of a positive integral scalar \(c\) of rank \(1/2\) on an amenable \(H\) from [C1402 (2)](Yin_C_A1402_v1.md#the-amenable-question).
* In the last row use [C248 v2 (10)](Yin_C_A0248_v2.md#exact-projections-and-matrix-units), so only actual inverses of affiliated units are needed.

We recall the reading of a distance between marks in [C2196](Yin_C_A2196_v1.md#two-uses-of-the-next-marked-site) and [C2197](Yin_C_A2197_v1.md#two-independent-readings).
For a projection \(e\) of trace \(\eta>0\) in the origin group of a restricted wreath product by the integers with shift \(S\), write for a unitary group label \(g\) in an independent factor
\[
           W_g=e(1-Sg(1-e))^{-1} Sg e,\qquad
           V_g=W_1^* W_g .
\]
On the cylinder of a mark at zero and next mark at \(r\ge1\), \(V_g\) acts by \(g^r\).
The cylinder has trace \(\eta^2(1-\eta)^{r-1}\), by the product trace of the independent translates.
Those cylinders exhaust \(e\), and \(V_g\) is zero on its complement.
Indeed the inverse is the forward sum up to the next mark on each interval, yielding \(S^r g^r\) for the return and \(S^r\) for \(g=1\).
Every site lies almost surely on a finite interval, so this is an actual affiliated inverse.

Use \(e=b\) on \(H\wr\mathbb Z\).
Take the independent solvable group \(L_{\{0\}}\) of [C248 v2 (4)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths), with shift \(u\), origin labels \(y,z\) and central infinite cyclic label \(c_0\).
Thus \([u^i y u^{-i},z]=c_0^{\mathbf1_{\{i=0\}}}\), with \([x,z]=xzx^{-1}z^{-1}\).
Put
\[
      A_d=1-b+V_u u^{-1}u^{-d},\qquad
      P_d=b([A_d y A_d^*,z]-1)(c_0-1)^{-1}.
\]
The last inverse exists by the infinite cyclic Fourier transform.
On the \(r\)-th cylinder \(A_d\) acts by \(u^{r-1-d}\), and it is the identity off \(b\).
Consequently \(P_d\) is exactly the cylinder of distance \(d+1\), of trace \(p=2^{-d-2}\).
Only the single parameter slot \(u^d\) and its adjoint are needed.
Outside the fixed expression for \(b\) the operations use actual inverses only.

### The two free letters

Take the outer wreath product
\[
                  Q_0=((H\wr\mathbb Z)\times L_{\{0\}})\wr\mathbb Z .
\]
This is finitely generated and torsion-free, amenable in the second row.
In the first row it is recursively presented by listing the site relations, translations and commutations, and embeds in \(U\) by C413.
Use this inclusion on the coefficient side in that row.
In the outer product take \(e=P_d\) at zero and make a second reading \(V_v\) with \(v=ta\) in the independent factor \(G_{L,D}\) or \(F\).
Put
\[
           A=1-P_d+V_v,\qquad Z=[a,AaA^*],\qquad Y=1-P_d Z .          \tag{4}
\]
On a marked cylinder of length \(r\), \(Z\) acts by \([a,v^r a v^{-r}]\).
This is never the identity for \(r\ge1\) on the free basis \(a,v\).
By (1) in C2266 it is the identity in the other group exactly on the residues \(E_D\).
Every nonidentity value has infinite order, so its difference from the identity is injective by decomposition over its cyclic subgroup.
On \(1-P_d\) the operator \(Y\) is the identity.
The marked cylinder traces now give nullity zero in the free comparison and exactly \(\sigma_D(p)\) in the other group.

### An integral matrix with fixed auxiliary nullity

Use [the graph calculation in C1093](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system) on affiliated right modules, with adjoints pushed to the leaves.
Each occurrence of a multiplication by \(b\) has a system with a determined output and auxiliary freedom of one fixed dimension \(\gamma\ge0\), measured when its input is zero.
Indeed the graph of a relative inverse has equations \(y=T^*w,\ T^*(Ty-x)=0\), and sums and compositions concatenate graphs.
This freedom is independent of every parameter by right coset decomposition for the fixed coefficient subgroup.
In the last row it is zero since one can choose only actual inverses, swapping input and output in the system for each inverted expression.
In the amenable row realize each \(y'=b x'\) by
\[
                        c^2 w=c x',\qquad y'=c w                     \tag{5}
\]
as in [C2197 (9)](Yin_C_A2197_v1.md#charging-a-fixed-cost-for-the-singular-bits).
Then \(\gamma=1/2\) by invertibility on the support in the affiliated corner, with one new coordinate for the new equation.

In the rest of (4), including the calculation of \(P_d\), each gate has unique intermediate values, since the inversions are actual.
For an inverse gate, the old output is prescribed and the old input becomes an unknown.
Given the original input, the only choices remaining in the full graph are therefore the auxiliary choices inside the separate bit systems.
On setting the final output to zero the projection onto original inputs is surjective onto \(\ker Y\) on affiliated columns, and its kernel is the direct sum of those free systems on zero input.
Polar decomposition, or the support identities in C1093, give nullity \(h+\nu(Y)\) with \(h=m\gamma\) for the fixed number \(m\) of bit occurrences.
Clear fixed rational denominators.
This gives a single integral word matrix, since the words involving \(d\) used just the power slot.
One equation per extra variable suffices in the second and last rows, so there the matrix can be square.
Taking a Gram preserves nullity.

### A scalar in the amenable case

Use the square system before taking the Gram, of size \(s_0\) and free rank \(r_*=s_0-m/2>0\).
Indeed each of the \(m\) bit gates adds at least one coordinate besides the original input.
As in [C2202 (6)](Yin_C_A2202_v1.md#keeping-every-window-in-a-scalar-of-rank-one-half), put
\[
  \rho=4^{-s_0},\quad \alpha=1/2-\rho r_*.
\]
Then \(0<\alpha<1/2\).
Use C1402 again on an independent amenable torsion-free group \(H_1\) for pairwise orthogonal positive integral \(h_0,h_1,h_2\) of ranks \(1/4,1/4,\alpha\), since the sum is strictly below one.
Adjoin \(H_1^{s_0}\rtimes\langle g\rangle\) to \(Q_0\) by direct product, with the infinite cyclic generator rotating the copies.
Set
\[
       h_*=h_0\otimes h_1^{\otimes(s_0-1)},\qquad f=s(h_*),\qquad
       z=h_2^{[0]}+\sum_{0\le i,j<s_0}g^i h_* B(d)_{ij} h_* g^{-j},
\]
where \(B(d)\) here is that square system and the first term uses the first copy.
The projections \(g^i f g^{-i}\) are mutually orthogonal and orthogonal to the support of the first term, by the different positions of \(h_0\) and orthogonality at the first site.
The row of \(g^i f\)'s is a partial isometry with initial projection \(\operatorname{diag}(f,\ldots,f)\).
It identifies the sum on their total range with \(B(d)\otimes h_*^2\) on that initial space.
Since \(h_*^2\) is injective with dense range on its support of trace \(\rho\), the rank of \(z^*z\) is
\(\alpha+\rho\,\operatorname{rk} B(d)\).
This gives the claimed free nullity \(1/2\) and difference \(\rho\sigma_D(p)\).
All extra labels belong to one fixed finitely generated torsion-free amenable coefficient group.

### Separation of the ranks

For fixed \(p,L\) multiply \(\sigma_D(p)\) by \((1-q^M)/p^2\).
The result is the sum of \(q^{r-1}\) over the indicated residues with \(1\le r\le M\).
Distinct sets \(D\) give different residue sets since \(2L<M/2\).
Their difference polynomial has leading coefficient \(\pm1\), so cannot vanish at the rational noninteger \(q\), by clearing the denominator in lowest terms.
For \(d=\lfloor\log_2 L\rfloor\) one has \(1/(4L)\le p<1/(2L)\).
The contributions of \(L\le r\le2L\) alone give at least \(L p^2(1-1/(2L))^{2L}\ge c/L\) for the full set.
This proves the three converses.

Finally \(2J_s(B)/\log s\to\nu(B)\) by integrating \(\log(t^2+s)/\log s\) against the singular law.
On the bounded support the integrands are uniformly bounded for \(0<s<1/2\) and converge pointwise to the indicator of zero.
Subtracting the two limits proves (3).

## Current assessment

[Selected decision](#decision-reviewed-rank-stability)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:24 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three equivalent tests in each scope, sharp scale, distinct ranks, scalar squares and logarithmic slopes. |
| argument | [Argument](#argument) | Uniform rank estimate, two first returns, graph elimination, scalar realization and distinct geometric sums. |
| dependency | [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | The pairs, power tests, commutation set, torsion-freeness, amenability and word test. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Estimate (2) for stacks over the coefficient group. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing the recursive examples. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the last row to A0003. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Division ring under the amenable domain assertion. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Rational regular half projection in the first row and graph calculation. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Amenable half support and three orthogonal scalar positions. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Actual rational half projection in the last row and the solvable group testing one distance. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Reading powers by first returns. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Application to central commutators and singular bit pivots. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Scalar compression with a prescribed free rank. |

### Decision reviewed-rank-stability

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:29 |
| status | proved |
| reason | I accept the three equivalences after R2235. In the amenable row the comparison rank is a limit of integers with the coefficient labels held fixed. The auxiliary nullity is common, and the geometric sums distinguish every choice of distant commutations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three equivalent tests in each scope, sharp scale, distinct ranks, scalar squares and logarithmic slopes. |
| argument | [Argument](#argument) | Uniform rank estimate, two first returns, graph elimination, scalar realization and distinct geometric sums. |
| dependency | [C2266](Yin_C_A2266_v1.md#decision-reviewed-distant-commutations) | The pairs, power tests, commutation set, torsion-freeness, amenability and word test. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Estimate (2) for stacks over the coefficient group. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A fixed finitely presented torsion-free group containing the recursive examples. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the last row to A0003. |
| dependency | [C2189](Yin_C_A2189_v1.md#the-scalar-case) | Division ring under the amenable domain assertion. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Rational regular half projection in the first row and graph calculation. |
| dependency | [C1402](Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Amenable half support and three orthogonal scalar positions. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Actual rational half projection in the last row and the solvable group testing one distance. |
| dependency | [C2196](Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | Reading powers by first returns. |
| dependency | [C2197](Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Application to central commutators and singular bit pivots. |
| dependency | [C2202](Yin_C_A2202_v1.md#decision-reviewed-amenable-periods) | Scalar compression with a prescribed free rank. |
| review | [R2235](../audits/reviews/Yin_R_A2235_v1.md#finding) | Independent review of the entire proof in all three scopes, including both markers, scalar realization, slopes and eleven input interfaces. |
